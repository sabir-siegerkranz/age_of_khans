'use strict';
// ===================== ONE PASS OVER THE FINISHED FRAME: cloud shadows, haze, glow, colour, vignette =====================
// The scene is drawn in open-range light into an off-screen frame; this pass reads its colour and depth,
// lays drifting cloud shadows and valley haze over everything alike (land, towns, people), adds the glow
// of sunlit white and water, and only then brings it to the screen's range.
const POST = { on: false, cloud: .5, haze: 1, k: 1, ks: [1, .875, .75, .65], ki: 0, slow: 0, fast: 0, hold: 300, last: 0 };
// The scene may be drawn a little smaller than the screen and enlarged in the last pass (labels and panels stay sharp:
// they are not part of it). The size steps down when frames start arriving late and carefully back up when there is room.
function postPace(now) {
  if (POST.fix != null) { if (POST.k !== POST.fix) { POST.k = POST.fix; postResize(POST.fw, POST.fh); } return; }
  const dt = now - POST.last; POST.last = now; if (dt > 120 || dt <= 0) return; // not animating: nothing to learn
  if (dt > 41) { POST.slow++; POST.fast = 0; } else { POST.fast++; if (POST.slow > 0 && POST.fast % 3 === 0) POST.slow--; }
  if (POST.slow >= 12 && POST.ki < POST.ks.length - 1) { POST.ki++; POST.slow = 0; POST.fast = 0; POST.hold = Math.min(POST.hold * 2, 4800); }
  else if (POST.fast >= POST.hold && POST.ki > 0) { POST.ki--; POST.slow = 0; POST.fast = 0; }
  else return;
  POST.k = POST.ks[POST.ki]; postResize(POST.fw, POST.fh);
}
function postInit() {
  if (GFX.q < 1) return; const r = GFX.r, gl = r.getContext(); if (!r.capabilities.isWebGL2 || !gl.getExtension('EXT_color_buffer_float')) return;
  const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); quad.frustumCulled = false; POST.scene = new THREE.Scene(); POST.scene.add(quad); POST.quad = quad; POST.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  const vs = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }', mk = (fs, u) => new THREE.ShaderMaterial({ vertexShader: vs, fragmentShader: fs, uniforms: u, depthTest: false, depthWrite: false, toneMapped: false });
  POST.mBright = mk('uniform sampler2D tS; uniform vec2 uPx; varying vec2 vUv; void main() { vec3 c = (texture2D(tS, vUv + uPx * vec2(-1., -1.)).rgb + texture2D(tS, vUv + uPx * vec2(1., -1.)).rgb + texture2D(tS, vUv + uPx * vec2(-1., 1.)).rgb + texture2D(tS, vUv + uPx * vec2(1., 1.)).rgb) * .25; c = min(c, vec3(12.)); float l = dot(c, vec3(.2126, .7152, .0722)); gl_FragColor = vec4(c * smoothstep(.95, 1.9, l), 1.); }', { tS: { value: null }, uPx: { value: new THREE.Vector2() } });
  POST.mBlur = mk('uniform sampler2D tS; uniform vec2 uDir; varying vec2 vUv; void main() { vec3 c = texture2D(tS, vUv).rgb * .2270; c += (texture2D(tS, vUv + uDir * 1.3846).rgb + texture2D(tS, vUv - uDir * 1.3846).rgb) * .3162; c += (texture2D(tS, vUv + uDir * 3.2308).rgb + texture2D(tS, vUv - uDir * 3.2308).rgb) * .0703; gl_FragColor = vec4(c, 1.); }', { tS: { value: null }, uDir: { value: new THREE.Vector2() } });
  // the chance numbers under the clouds and the fog, reckoned once into a small table by the card itself: reckoned anew for every point of every frame (forty sines to a point under fog) they were the dearest part of the whole last pass
  { POST.nz = new THREE.WebGLRenderTarget(256, 256, { type: THREE.HalfFloatType, format: THREE.RedFormat, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping });
    const nm = mk('void main() { vec2 p = floor(gl_FragCoord.xy); gl_FragColor = vec4(fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453), 0., 0., 1.); }', {}); drawnOnce(r, () => { quad.material = nm; r.setRenderTarget(POST.nz); r.render(POST.scene, POST.cam); r.setRenderTarget(null); }); }
  POST.mOut = mk(`uniform sampler2D tS, tB, tZ, tN; uniform mat4 uInv; uniform vec3 uCam, uSun, uHaze, uTone; uniform float uT, uCloud, uHz, uExp, uGlow, uDepth; uniform vec2 uPx; varying vec2 vUv;
float lum(vec3 c) { c = c / (1. + c); return dot(c, vec3(.299, .587, .114)); }
float h2(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float n2(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return textureLod(tN, (i + f + .5) / 256., 0.).r; }
float fbm(vec2 p) { return n2(p) * .5 + n2(p * 2.03 + 7.1) * .27 + n2(p * 4.1 + 3.3) * .15 + n2(p * 8.3 + 1.7) * .08; }
vec3 aces(vec3 v) { v *= uExp / .6; const mat3 A = mat3(.59719, .07600, .02840, .35458, .90834, .13383, .04823, .01566, .83777); const mat3 B = mat3(1.60475, -.10208, -.00327, -.53108, 1.10813, -.07276, -.07367, -.00605, 1.07602); v = A * v; v = (v * (v + .0245786) - .000090537) / (v * (.983729 * v + .4329510) + .238081); return clamp(B * v, 0., 1.); }
${FOG_GLSL}
void main() {
  vec3 fwp = vec3(0.); float ffar = -1.; vec3 c = texture2D(tS, vUv).rgb; float z = uDepth > .5 ? texture2D(tZ, vUv).x : 1.;
  { // edge smoothing: where brightness steps sharply, blend along the edge
    float lM = lum(c), lNW = lum(texture2D(tS, vUv + uPx * vec2(-.5, -.5)).rgb), lNE = lum(texture2D(tS, vUv + uPx * vec2(.5, -.5)).rgb), lSW = lum(texture2D(tS, vUv + uPx * vec2(-.5, .5)).rgb), lSE = lum(texture2D(tS, vUv + uPx * vec2(.5, .5)).rgb);
    float lMin = min(lM, min(min(lNW, lNE), min(lSW, lSE))), lMax = max(lM, max(max(lNW, lNE), max(lSW, lSE)));
    if (lMax - lMin > max(.03, lMax * .1)) {
      vec2 dir = vec2(-((lNW + lNE) - (lSW + lSE)), (lNW + lSW) - (lNE + lSE)); float rd = 1. / (min(abs(dir.x), abs(dir.y)) + max((lNW + lNE + lSW + lSE) * .03, .008)); dir = clamp(dir * rd, -8., 8.) * uPx;
      vec3 a = .5 * (texture2D(tS, vUv + dir * (1. / 3. - .5)).rgb + texture2D(tS, vUv + dir * (2. / 3. - .5)).rgb), b = a * .5 + .25 * (texture2D(tS, vUv - dir * .5).rgb + texture2D(tS, vUv + dir * .5).rgb); float lB = lum(b); c = (lB < lMin || lB > lMax) ? a : b;
    }
  }
  if (z < .99999) {
    vec4 w = uInv * vec4(vUv * 2. - 1., z * 2. - 1., 1.); vec3 wp = w.xyz / w.w; float far = distance(wp, uCam); fwp = wp; ffar = far;
    vec2 cp = (wp.xz + uSun.xz * (max(wp.y, 0.) / uSun.y)) * .0042 + uT * vec2(.011, .0045);
    float cl = uCloud * smoothstep(60., 260., far); if (cl > 0.) cl *= smoothstep(.5, .72, fbm(cp));
    c *= mix(vec3(1.), vec3(.6, .66, .78), cl);
    float low = exp(-max(wp.y, 0.) * .055), hz = (1. - exp(-far * .00022)) * low * uHz; c = mix(c, uHaze, clamp(hz, 0., .4));
  }
  c += texture2D(tB, vUv).rgb * uGlow; if (ffar > 0.) c = fogOver(c, fwp, ffar);
  c = aces(c);
  float l = dot(c, vec3(.2126, .7152, .0722)); c = mix(vec3(l), c, 1.05);
  c *= mix(vec3(.93, .97, 1.06), uTone, smoothstep(.08, .7, l));
  c = c * c * (3. - 2. * c) * .35 + c * .65;
  vec2 q = vUv - .5; c *= 1. - dot(q, q) * .45;
  c = mix(c * 12.92, 1.055 * pow(c, vec3(1. / 2.4)) - .055, step(.0031308, c));
  gl_FragColor = vec4(c + (h2(vUv * 913. + uT) - .5) / 255., 1.);
}`, { tS: { value: null }, tB: { value: null }, tZ: { value: null }, tN: { value: POST.nz.texture }, uInv: { value: new THREE.Matrix4() }, uCam: { value: new THREE.Vector3() }, uSun: { value: SUN_DIR.clone() }, uHaze: { value: new THREE.Vector3(.62, .7, .8) }, uTone: { value: new THREE.Vector3(1.05, 1, .93) }, uFogT: { value: null }, uFogS: { value: new THREE.Vector2(1, 1) }, uFogOn: { value: 0 }, uFogW: { value: 0 }, uT: { value: 0 }, uCloud: { value: .5 }, uHz: { value: 1 }, uExp: { value: 1.22 }, uGlow: { value: .55 }, uDepth: { value: 1 }, uPx: { value: new THREE.Vector2() } });
  POST.on = true; r.info.autoReset = false;
}
function postResize(w, h) {
  POST.fw = w; POST.fh = h; if (!POST.on) return; w = Math.max(8, Math.round(w * POST.k)); h = Math.max(8, Math.round(h * POST.k)); for (const k of ['rt', 'a', 'b']) if (POST[k]) POST[k].dispose(); if (POST.rt && POST.rt.depthTexture) POST.rt.depthTexture.dispose();
  const dt = new THREE.DepthTexture(w, h); dt.type = THREE.UnsignedIntType; dt.minFilter = dt.magFilter = THREE.NearestFilter;
  POST.rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, samples: 0, depthTexture: dt, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter });
  const bw = Math.max(2, w >> 2), bh = Math.max(2, h >> 2), o = { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter };
  POST.a = new THREE.WebGLRenderTarget(bw, bh, o); POST.b = new THREE.WebGLRenderTarget(bw, bh, o); POST.w = w; POST.h = h; POST.bw = bw; POST.bh = bh;
}
function postRender(now) {
  const r = GFX.r; r.info.reset();
  if (!POST.on || !POST.rt) { r.render(GFX.scene, GFX.cam); return; }
  postPace(now); r.setRenderTarget(POST.rt); r.render(GFX.scene, GFX.cam); const tri = r.info.render.triangles, calls = r.info.render.calls;
  const pass = (m, to) => { POST.quad.material = m; r.setRenderTarget(to); r.render(POST.scene, POST.cam); };
  POST.mBright.uniforms.tS.value = POST.rt.texture; POST.mBright.uniforms.uPx.value.set(1 / POST.w, 1 / POST.h); pass(POST.mBright, POST.a);
  const bu = POST.mBlur.uniforms;
  for (let i = 0; i < 2; i++) { bu.tS.value = POST.a.texture; bu.uDir.value.set((1 + i) / POST.bw, 0); pass(POST.mBlur, POST.b); bu.tS.value = POST.b.texture; bu.uDir.value.set(0, (1 + i) / POST.bh); pass(POST.mBlur, POST.a); }
  const u = POST.mOut.uniforms, cam = GFX.cam; u.tS.value = POST.rt.texture; u.tB.value = POST.a.texture; u.tZ.value = POST.rt.depthTexture; u.uPx.value.set(1 / POST.w, 1 / POST.h); u.uInv.value.multiplyMatrices(cam.matrixWorld, cam.projectionMatrixInverse); u.uCam.value.copy(cam.position); u.uT.value = GFX.anim ? now / 1000 : 0; u.uCloud.value = POST.cloud; u.uFogOn.value = FOG.want ? 1 : 0; u.uFogW.value = TR.uni.uSnow.value; if (FOG.tex) { u.uFogT.value = FOG.tex; u.uFogS.value.set(1 / (FOG.w * FOG.S), 1 / (FOG.h * FOG.S)); } u.uHz.value = POST.haze; u.uExp.value = r.toneMappingExposure;
  pass(POST.mOut, null); r.info.render.triangles = tri; r.info.render.calls = calls + 6;
}
