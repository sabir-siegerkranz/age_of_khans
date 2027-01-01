'use strict';
// ===================== SCENE, CAMERA, PICKING =====================
const GFX = { on: false, q: 1, anim: true };
const QUAL = [{ n: 'Light', dpr: 1, shadow: 0, trees: .45 }, { n: 'Balanced', dpr: 1.5, shadow: 2048, trees: .75 }, { n: 'Rich', dpr: 2, shadow: 4096, trees: 1 }];
const SUN_DIR = new THREE.Vector3(-.62, .5, .44).normalize();
// Chance numbers for every pattern reckoned in a shader (plaster, brick, ruts, furrows, leaves, waves), written once by the card into a table of 256 by 256 and read from there. The clouds and the fog of the last pass keep their own small table (post.js): the card mixes that one itself, in one cheap reading, and there is nothing in them for its steps to spoil.
// Each point of the table holds the four corners of one square of the pattern, so that one reading serves where sixteen products and four sines did; a pattern in space takes two, the storey above lying (37, 17) aside.
// The corners are read whole and mixed here: were the card to mix them itself, it would do so in 256 steps, and the slope of a wave would come out in stairs.
const NOISE = { t: null, glsl2: name => `float ${name}(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); vec4 q = texelFetch(tNoise, ivec2(i) & 255, 0); return mix(mix(q.r, q.g, f.x), mix(q.b, q.a, f.x), f.y); }\n`,
  glsl3: name => `float ${name}(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); ivec2 o = ivec2(i.xy) + ivec2(37, 17) * int(i.z); vec4 q = mix(texelFetch(tNoise, o & 255, 0), texelFetch(tNoise, (o + ivec2(37, 17)) & 255, 0), f.z); return mix(mix(q.r, q.g, f.x), mix(q.b, q.a, f.x), f.y); }\n` };
// What the card itself has drawn once and for all is lost when the browser takes the card away (a laptop asleep, a driver started anew): pictures and models are sent to it again by themselves, such a table must be drawn again, and what we changed in the painter itself must be changed again
function drawnOnce(r, draw) { draw(); r.domElement.addEventListener('webglcontextrestored', () => { draw(); reqDraw(); }); }
// The cold gleam of the sky along the shaded edge of men, horses and camels (#8fa6d0, a quarter): it parts a figure from the ground behind it. Goes before the light is written out, in any lit material
const RIM_GLSL = k => `
#if NUM_DIR_LIGHTS > 0 && NUM_HEMI_LIGHTS > 0
      { vec3 rn = normalize(normal); float rv = 1.0 - clamp(abs(dot(rn, normalize(vViewPosition))), 0.0, 1.0); float sky = dot(hemisphereLights[0].skyColor, vec3(0.333)) * 0.77; outgoingLight += vec3(0.275, 0.381, 0.631) * (0.25 * min(sky, 1.0) * smoothstep(0.42, 0.95, rv) * smoothstep(0.25, -0.35, dot(rn, directionalLights[0].direction)) * (${k})); }
#endif
`;
function noiseTable(r) {
  const half = !!r.getContext().getExtension('EXT_color_buffer_float'), T = new THREE.WebGLRenderTarget(256, 256, { type: half ? THREE.HalfFloatType : THREE.UnsignedByteType, depthBuffer: false, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
  const m = new THREE.ShaderMaterial({ vertexShader: 'void main() { gl_Position = vec4(position.xy, 0., 1.); }', fragmentShader: 'float h(vec2 p) { p = mod(p, 256.); return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); } void main() { vec2 p = floor(gl_FragCoord.xy); gl_FragColor = vec4(h(p), h(p + vec2(1., 0.)), h(p + vec2(0., 1.)), h(p + 1.)); }', depthTest: false, depthWrite: false, toneMapped: false, blending: THREE.NoBlending }), q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m), s = new THREE.Scene(); q.frustumCulled = false; s.add(q);
  const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); drawnOnce(r, () => { r.setRenderTarget(T); r.render(s, cam); r.setRenderTarget(null); }); NOISE.t = T.texture;
}
// A shadow's edge is softened over sixteen points of the shadow map, and three.js reads them all for every point of the picture. Nearly everywhere all sixteen say the same:
// so the four corners and the four in the middle are asked first, and the other eight only where those disagree.
// the shadow of a mountain is lighter than that of a house, a tree or a man: the open sky lights it from all sides. Otherwise the forests and villages at the foot of the mountains would sink into black.
// The land signs its shadow in the lowest byte of the depth, which is too fine to matter there (landShadow); a tree on a distant ridge goes with the ridge it stands on
const SUN_NEAR = 200, SUN_FAR = 2600, LAND_SHADE = '.45';
function landShadow() { const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }); m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace(/gl_FragColor = packDepthToRGBA\( ?fragCoordZ ?\);/, '$& gl_FragColor.r = 1.;'); }; m.customProgramCacheKey = () => 'landshadow'; return m; }
function softShadow() {
  const C = THREE.ShaderChunk, s = C.shadowmap_pars_fragment, i = s.indexOf('shadow = (', s.indexOf('defined( SHADOWMAP_TYPE_PCF_SOFT )')), end = '* ( 1.0 / 9.0 );', j = s.indexOf(end, i); if (i < 0 || j < 0) return false;
  C.packing = C.packing.replace('return r * PackUpscale;', 'r *= PackUpscale; r.x = 0.; return r;');
  C.shadowmap_pars_fragment = s.slice(0, i) + `
#define SQ(X, Y) texture2DCompare(shadowMap, uv + vec2(X, Y) * texelSize, shadowCoord.z)
      float sIn = SQ(0., 0.) + SQ(1., 0.) + SQ(0., 1.) + SQ(1., 1.), s00 = SQ(-1., -1.), s10 = SQ(2., -1.), s01 = SQ(-1., 2.), s11 = SQ(2., 2.), sAll = sIn + s00 + s10 + s01 + s11;
      if (sAll < .5) shadow = 0.; else if (sAll > 7.5) shadow = 1.;
      else shadow = (sIn + mix(SQ(-1., 0.), SQ(2., 0.), f.x) + mix(SQ(-1., 1.), SQ(2., 1.), f.x) + mix(SQ(0., -1.), SQ(0., 2.), f.y) + mix(SQ(1., -1.), SQ(1., 2.), f.y) + mix(mix(s00, s10, f.x), mix(s01, s11, f.x), f.y)) / 9.;
      if (shadow < 1.) { vec2 far = vec2(0.); ${[[-1, -1], [2, -1], [-1, 2], [2, 2]].map(q => `{ vec4 c = texture2D(shadowMap, uv + vec2(${q[0]}., ${q[1]}.) * texelSize); float d = (shadowCoord.z - unpackRGBAToDepth(c)) * ${SUN_FAR - SUN_NEAR}.; if (d > 0.) far += vec2(max(step(.5, c.r), smoothstep(20., 45., d)), 1.); }`).join(' ')}
        shadow = mix(shadow, 1., ${LAND_SHADE} * far.x / max(far.y, 1.)); }
` + s.slice(j + end.length); return true;
}
function gfxInit(canvas) {
  softShadow();
  try { const q = +localStorage.getItem('kh_q'); if (q >= 0 && q <= 2 && localStorage.getItem('kh_q') != null) GFX.q = q; GFX.anim = localStorage.getItem('kh_anim') !== '0'; } catch (e) { }
  const Q = QUAL[GFX.q];
  const r = GFX.r = new THREE.WebGLRenderer({ canvas, antialias: GFX.q < 1, powerPreference: 'default' }); // with the last pass on, edges are smoothed there: four samples to every point of the canvas were only carried about
  noiseTable(r);
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.22; r.shadowMap.enabled = Q.shadow > 0; r.shadowMap.type = THREE.PCFSoftShadowMap; r.shadowMap.autoUpdate = false;
  const scene = GFX.scene = new THREE.Scene(); scene.background = new THREE.Color(0xa9c4dc); scene.fog = new THREE.Fog(0xa9c4dc, 600, 3000);
  GFX.cam = new THREE.PerspectiveCamera(36, 1.6, 1.5, 9000);
  GFX.hemi = new THREE.HemisphereLight(0xdfeeff, 0x8a7458, 1.5); scene.add(GFX.hemi);
  const sun = GFX.sun = new THREE.DirectionalLight(0xfff0d8, 3.1); scene.add(sun); scene.add(sun.target);
  if (Q.shadow) { sun.castShadow = true; sun.shadow.mapSize.set(Q.shadow, Q.shadow); sun.shadow.bias = -.0006; sun.shadow.normalBias = .6; }
  GFX.pmat = townMaterial(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }));
  shadowPass(r); postInit(); GFX.cast = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false, shadowSide: THREE.FrontSide, visible: false }); /* by default the far faces throw the shadow: a gatehouse then left the wall beside it lit and ribbed */ GFX.fmat = rigMaterial(); GFX.fdepth = rigDepthMaterial(); if (GFX.q > 0) rigTextures(); dustInit();
  buildTerrain(scene); buildProps(scene); townFloor(TR.uni.tTown.value); initCities(scene); initArmies(scene);
  GFX.on = true; gfxSeason(0); gfxAnim();
}
// things that are there only to throw a shadow (GFX.cast, the coarse land) are kept out of the picture itself, where they were drawn in full to no effect; and the near trees outside the view are counted in only while the shadows are drawn. What throws its shadow wholly outside the picture is left out too
function shadowPass(r) { const fr = GFX.sun.shadow.getFrustum(), vf = new THREE.Frustum(), vm = new THREE.Matrix4(), bs = new THREE.Sphere(); fr.intersectsObject = o => { const b = o.boundingSphere || o.geometry.boundingSphere || (o.geometry.computeBoundingSphere(), o.geometry.boundingSphere); bs.copy(b).applyMatrix4(o.matrixWorld); return fr.intersectsSphere(bs) && shadowIn(vf, bs.center, bs.radius); };
  drawnOnce(r, () => { const sm = r.shadowMap, f0 = sm.render; sm.render = function (lights, scene, cam) { if (!lights.length) return f0.call(sm, lights, scene, cam); vf.setFromProjectionMatrix(vm.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)); const M = [GFX.cast, TR.shadeMat]; for (const m of M) if (m) m.visible = true; for (const t of PR.treeHi || []) if (t.userData.nS != null) t.count = t.userData.nS; f0.call(sm, lights, scene, cam); for (const m of M) if (m) m.visible = false; for (const t of PR.treeHi || []) if (t.userData.nV != null) t.count = t.userData.nV; }; }); }
function gfxAnim() { clearInterval(GFX.timer); if (GFX.anim) GFX.timer = setInterval(() => { if (typeof started !== 'undefined' && started && !document.hidden) reqDraw(); }, 34); }
function gfxSeason(s) { // 0 spring 1 summer 2 autumn 3 winter
  if (!GFX.on) return; const u = TR.uni; u.uSnow.value = s === 3 ? 1 : 0; if (s === 0 && G) townFloor(u.tTown.value); u.uDry.value = s === 2 ? .55 : s === 1 ? .2 : 0;
  const sky = [0xa9c4dc, 0xb4cde0, 0xc9c4b4, 0xc6d0da][s]; GFX.scene.background.setHex(sky); GFX.scene.fog.color.setHex(sky);
  GFX.sun.intensity = [5.3, 5.6, 5.1, 3.9][s]; GFX.sun.color.setHex([0xffe8c4, 0xffecc8, 0xffd9a4, 0xf4f0f4][s]); GFX.hemi.intensity = [1.15, 1.1, 1.1, 1.6][s]; GFX.hemi.color.setHex([0xcfe2ff, 0xd4e4ff, 0xd8dcec, 0xdfe8ff][s]);
  if (POST.on) { const u = POST.mOut.uniforms; u.uHaze.value.set(...[[.62, .7, .8], [.72, .72, .7], [.74, .66, .56], [.76, .8, .86]][s]); u.uTone.value.set(...[[1.05, 1, .93], [1.07, 1, .9], [1.06, .99, .92], [1, 1, 1.02]][s]); POST.cloud = [.5, .3, .55, .6][s]; }
  TR.waterU.uTint.value.set(...(s === 3 ? [.8, .88, .95] : s === 2 ? [.95, .95, .92] : [1, 1, 1])); if (PR.riverU) { PR.riverU.uTint.value.copy(TR.waterU.uTint.value); PR.riverU.uIce.value = s === 3 ? 1 : 0; } if (typeof propsSeason === 'function') propsSeason(s);
  { const hz = [[.62, .7, .8], [.72, .72, .7], [.74, .66, .56], [.76, .8, .86]][s], tn = [[1.05, 1, .93], [1.07, 1, .9], [1.06, .99, .92], [1, 1, 1.02]][s], w = TR.waterU.uTint.value; GFX.base = { si: GFX.sun.intensity, sc: GFX.sun.color.clone(), hi: GFX.hemi.intensity, hc: GFX.hemi.color.clone(), sky: GFX.scene.background.clone(), haze: hz, tone: tn, wt: [w.x, w.y, w.z] }; } // what the season gives; the hour of the day is laid over it (day.js)
}
// ground height averaged over a wide ring: the camera rides this, so it glides over ridges instead of jumping
function hSmooth(x, y, r) { let t = Math.max(gAt(x, y), 0) * 2; for (let i = 0; i < 8; i++) { const a = i * .7854; t += gAt(clamp(x + Math.cos(a) * r, 0, MAP.W - 1), clamp(y + Math.sin(a) * r, 0, MAP.H - 1)) + gAt(clamp(x + Math.cos(a + .39) * r * .5, 0, MAP.W - 1), clamp(y + Math.sin(a + .39) * r * .5, 0, MAP.H - 1)); } return t / 18; }
// 0 at the usual heights, 1 when the camera has come right up to a man
const nearK = d => { const t = clamp((30 - d) / 20, 0, 1); return t * t * (3 - 2 * t); };
// how high the eye must be to clear the houses and walls it would otherwise pass through: rises gradually as one comes near
function camClear(x, y) { let top = -9; const c = OCC.cs || 8, R = 3.2; for (let j = Math.floor((y - 7) / c); j <= Math.floor((y + 7) / c); j++) for (let i = Math.floor((x - 7) / c); i <= Math.floor((x + 7) / c); i++) { const a = OCC.map && OCC.map.get(j * 4096 + i); if (!a) continue; for (const o of a) { if (!(o.k & (OK_.bld | OK_.wall))) continue; const gap = Math.hypot(o.x - x, o.y - y) - o.r; if (gap > R) continue; const h = o.k & OK_.wall ? 4.6 : typeof o.tag === 'string' && o.tag[0] === 't' ? Math.min(9, 2.6 + o.r * 2.2) : 4, t = clamp((R - gap) / R, 0, 1); top = Math.max(top, gAt(o.x, o.y) + h * t * (2 - t)); } } return top; }
// how far a point is moved toward the sun before it is asked whether it lies in shade: off its surface and along the ray, in units of the map. It goes by the size of one dot of the shadow map (t): a fixed shift was taller than a man, and nobody threw a shadow
const shadeShift = t => [clamp(t * 2.5, .1, .6), clamp(t * 3, .12, 1.44)];
// the light follows the eye by whole dots of the shadow map (t): moved by parts of a dot, the edge of every shade crept along the walls as the eye went. While the eye stands the light stands
const LIGHT_AT = new THREE.Vector3(NaN, 0, 0), _lx = new THREE.Vector3(), _ly = new THREE.Vector3(), _ld = new THREE.Vector3();
function lightStep(x, y, z, t) { _ld.set(x, y, z).sub(LIGHT_AT); if (!(_ld.length() < 300) || LIGHT_AT.t !== t) { LIGHT_AT.t = t; return LIGHT_AT.set(x, y, z); } _lx.set(SUN_DIR.z, 0, -SUN_DIR.x).normalize(); _ly.crossVectors(SUN_DIR, _lx); const a = Math.round(_ld.dot(_lx) / t) * t, b = Math.round(_ld.dot(_ly) / t) * t; return LIGHT_AT.addScaledVector(SUN_DIR, _ld.dot(SUN_DIR)).addScaledVector(_lx, a).addScaledVector(_ly, b); }
function camUpdate() {
  const cam = GFX.cam, d = V.dist, nr = nearK(d), p = clamp(.74 + (d - 60) / 1500 * .44, .7, 1.2) * (1 - nr) + .36 * nr, ty = hSmooth(V.tx, V.tz, 30 + d * .25) * (1 - nr) + (nr ? (hSmooth(V.tx, V.tz, 2) + 2.7) * nr : 0); V.pitch = p; V.ty = ty; // coming close it bends down from above to the height of a rider's breast
  const ex = V.tx + Math.sin(V.yaw) * Math.cos(p) * d, ez = V.tz + Math.cos(V.yaw) * Math.cos(p) * d; let ey = ty + Math.sin(p) * d;
  const cxx = clamp(ex, 0, MAP.W - 1), czz = clamp(ez, 0, MAP.H - 1), gh = (hSmooth(cxx, czz, 14) + 6) * (1 - nr) + (nr ? (Math.max(hSmooth(cxx, czz, 3), gAt(cxx, czz)) + 1.6) * nr : 0); if (ey < gh) ey += (gh - ey) * .9; if (nr) ey = Math.max(ey, camClear(ex, ez) * nr + ey * (1 - nr));
  const np = clamp(d * .05, .4, 1.5); if (Math.abs(np - cam.near) > .01) { cam.near = np; cam.updateProjectionMatrix(); }
  cam.position.set(ex, ey, ez); cam.lookAt(V.tx, ty, V.tz); cam.updateMatrixWorld();
  const f = GFX.scene.fog; f.near = d * 1.25 + 120; f.far = d * 4.4 + 900;
  const sun = GFX.sun, L = lightStep(V.tx - Math.sin(V.yaw) * d * .16, ty, V.tz - Math.cos(V.yaw) * d * .16, 2 * clamp(d * .86, 80, 1500) / sun.shadow.mapSize.x); sun.position.copy(L).addScaledVector(SUN_DIR, 1200); sun.target.position.copy(L); sun.target.updateMatrixWorld();
  if (sun.castShadow) { const s2 = clamp(d * .86, 80, 1500), sc = sun.shadow.camera; sc.left = -s2; sc.right = s2; sc.top = s2; sc.bottom = -s2; sc.near = SUN_NEAR; sc.far = SUN_FAR; sc.updateProjectionMatrix(); const [n, z] = shadeShift(2 * s2 / sun.shadow.mapSize.x); sun.shadow.normalBias = n; sun.shadow.bias = -z / (SUN_FAR - SUN_NEAR); }
}
function gfxResize(w, h, dprCap) {
  const pr = Math.min(QUAL[GFX.q].dpr, dprCap); GFX.r.setPixelRatio(pr); GFX.r.setSize(w, h, false); GFX.cam.aspect = w / h; GFX.cam.updateProjectionMatrix(); GFX.w = w; GFX.h = h; postResize(Math.round(w * pr), Math.round(h * pr));
}
const _v3 = new THREE.Vector3();
function proj(x, y, z) { _v3.set(x, y, z).project(GFX.cam); if (_v3.z > 1 || _v3.z < -1) return null; return [(_v3.x * .5 + .5) * GFX.w, (-_v3.y * .5 + .5) * GFX.h, _v3.z]; }
// pixels per world unit at a world point (for sizing labels and hit areas)
function pxPerUnit(x, y, z) { const d = GFX.cam.position.distanceTo(_v3.set(x, y, z)); return GFX.h / (2 * Math.tan(GFX.cam.fov * Math.PI / 360) * d); }
// screen point -> point on the ground (map x,y)
function pickGround(sx, sy) {
  const cam = GFX.cam, o = cam.position, dir = _v3.set(sx / GFX.w * 2 - 1, -(sy / GFX.h) * 2 + 1, .5).unproject(cam).sub(o).normalize(), dx = dir.x, dy = dir.y, dz = dir.z;
  if (dy > -.01) return null; let t0 = 0, t1 = 0, hit = false; const tmax = Math.min(9000, (o.y + 12) / -dy);
  for (let t = Math.max(0, (o.y - 95) / -dy); t <= tmax; t += 3) { const px = o.x + dx * t, py = o.y + dy * t, pz = o.z + dz * t; if (py <= gAt(px, pz)) { t1 = t; hit = true; break; } t0 = t; }
  if (!hit) return null;
  for (let i = 0; i < 7; i++) { const tm = (t0 + t1) / 2, py = o.y + dy * tm; if (py <= gAt(o.x + dx * tm, o.z + dz * tm)) t1 = tm; else t0 = tm; }
  return [o.x + dx * t1, o.z + dz * t1];
}
// ray against a horizontal plane (used to drag the ground under the cursor)
function pickPlane(sx, sy, y) { const cam = GFX.cam, o = cam.position, dir = _v3.set(sx / GFX.w * 2 - 1, -(sy / GFX.h) * 2 + 1, .5).unproject(cam).sub(o).normalize(); if (dir.y > -.02) return null; const t = (y - o.y) / dir.y; return [o.x + dir.x * t, o.z + dir.z * t]; }
// what throws a shadow depends on how high the view is: from far above only the land does, nearer the towns join, close to the ground everything
function shadowLOD() {
  if (!GFX.sun.castShadow) return; const lv = V.dist < 185 ? 0 : V.dist < 400 ? 1 : 2; GFX.slN = (GFX.slN || 0) + 1; if (lv === GFX.sl && (lv === 0 || GFX.slN % 90)) return; GFX.sl = lv; if (RG.blobMat) RG.blobMat.visible = lv > 0;
  GFX.scene.traverse(o => { if (!o.isMesh) return; const u = o.userData; if (u.cs === undefined) u.cs = o.castShadow; if (u.cs) o.castShadow = lv === 0 || !!u.land || (lv === 1 && !u.tree && o.material !== GFX.fmat); });
}
// Is the shadow map to be drawn anew for this picture? Always, unless GFX.shHalf is set (MAP-48): then, while the eye moves higher than SH_HALF, every second picture keeps the map of the one before. A map left standing is laid on the land by the matrix it was drawn with, so the shades stay where they are; the shift off the surface must be the one of that map too, or the edges would jump to and fro. Never two pictures running; never when the eye has leapt, the sun has moved on, or other things have begun to throw shadows; and with the eye at rest each picture has its own, for the sake of those who walk
const SH_HALF = 100;
function shadowDue() {
  const sh = GFX.sun.shadow, h = GFX.shH || (GFX.shH = { at: new THREE.Vector3(), sun: new THREE.Vector3(), d: NaN }), eye = V.tx + ' ' + V.tz + ' ' + V.dist + ' ' + V.yaw, rest = eye === h.eye, near = .08 * h.d; h.eye = eye;
  if (GFX.shHalf && V.dist > SH_HALF && !rest && !h.kept && h.sl === GFX.sl && Math.abs(V.dist - h.d) < near && h.at.distanceTo(LIGHT_AT) < near && h.sun.dot(SUN_DIR) > .999999) { h.kept = 1; sh.normalBias = h.n; sh.bias = h.b; return false; }
  h.kept = 0; h.d = V.dist; h.sl = GFX.sl; h.n = sh.normalBias; h.b = sh.bias; h.at.copy(LIGHT_AT); h.sun.copy(SUN_DIR); return true;
}
// from high above, towns and villages are drawn with only their larger faces
function houseLOD() { const lv = V.dist > 220 ? 1 : 0; if (lv === GFX.hl) return; GFX.hl = lv; if (CT.fins) CT.fins.visible = lv === 0; }
function farLOD() { const far = V.dist > 470 ? 1 : 0; if (far === GFX.far) { if (far && Object.keys(CT.farDirty).length) citiesFar(1); return; } GFX.far = far; citiesFar(far); if (PR.yards) for (const m of PR.yards) m.visible = !far; }
function gfxRender(now) {
  if (!GFX.on) return; dayUpdate(now); camUpdate(); LIT.copy(GFX.sun.position).sub(GFX.sun.target.position).normalize(); fogUpdate(now); updateArmies(now); updateCities(now); lifeUpdate(now); caravanDraw(now); dustUpdate(now); clutterUpdate(); treesUpdate(now); TR.waterU.uTime.value = now / 1000; if (PR.riverU) PR.riverU.uTime.value = now / 1000; TR.uni.uBord.value = clamp((V.dist - 60) / 200, .1, 1); FLAGU.uT.value = GFX.anim ? now / 1000 : 0;
  landOrder(); farLOD(); houseLOD(); housesCull(); townsLOD(); shadowLOD(); if (GFX.sun.castShadow) GFX.r.shadowMap.needsUpdate = shadowDue();
  postRender(now);
}
