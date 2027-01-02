'use strict';
// ===================== TERRAIN, WATER, GROUND SHADER =====================
const TR = { uni: null, chunks: [], seas: { value: 0 } }; // seas: 0 spring .. 3 winter, set by gfxSeason
// what of that picture never changes, painted once: the roads, and the villages as soon as their size is known
function townPaths(w, h) {
  const ext = !!(W.vill.length && W.vill[0].ext); if (TR.still && TR.stillV === ext) return; const first = !TR.still, d = TR.still || (TR.still = new Uint8Array(w * h * 4)); TR.stillV = ext;
  // villages: the ground between the houses, and a path trodden to the nearest road
  const spot = (cx, cy, R, k, sd) => { const E = Math.ceil(R * 1.4); for (let y = Math.max(0, (cy | 0) - E); y <= Math.min(h - 1, (cy | 0) + E); y++) for (let x = Math.max(0, (cx | 0) - E); x <= Math.min(w - 1, (cx | 0) + E); x++) { const an = Math.atan2(y - cy, x - cx), q = Math.hypot(x + .5 - cx, y + .5 - cy) / R * (sd == null ? 1 : 1 + .16 * Math.sin(an * 3 + sd) + .1 * Math.sin(an * 5 + sd * 2.3)), o = (y * w + x) * 4, r = 255 * k * clamp((1.25 - q) / .6, 0, 1); if (r > d[o]) d[o] = r; } };
  if (ext) { if (!TR.paths) { TR.paths = []; const pts = []; for (let ri = 0; ri < W.roads.length; ri++) { const L = roadLine(ri); for (let i = 0; i < L.length; i += 2) pts.push(L[i]); }
      for (const v of W.vill) { let b = null, bd = 32; for (const q of pts) { if (Math.abs(q[0] - v.x) > bd || Math.abs(q[1] - v.y) > bd) continue; const dd = Math.hypot(q[0] - v.x, q[1] - v.y); if (dd < bd) { bd = dd; b = q; } } if (!b || bd < 3) continue; const n = Math.ceil(bd / .8), L = []; let ok = true; for (let i = 0; i <= n && ok; i++) { const t = i / n, sw = Math.sin(t * 3.14) * bd * .09 * Math.sin(v.x * 7.1), x = v.x + (b[0] - v.x) * t - (b[1] - v.y) / bd * sw, y = v.y + (b[1] - v.y) * t + (b[0] - v.x) / bd * sw; if (riverD(x, y) < .5 || hAt(x, y) < .6) ok = false; else L.push([x, y]); } if (ok) TR.paths.push(L); } }
    W.vill.forEach((v, i) => spot(v.x, v.y, v.ext * .95 + .4, styleOf(W.P[v.p]) === 'yurt' ? .45 : .72, i * 1.3)); for (const L of TR.paths) for (const q of L) spot(q[0], q[1], 1.0, .62); }
  // a: how near a road is, 1 upon it and nothing five steps away
  if (first) for (let ri = 0; ri < W.roads.length; ri++) for (const q of roadLine(ri)) for (let y = Math.max(0, (q[1] | 0) - 5); y <= Math.min(h - 1, (q[1] | 0) + 5); y++) for (let x = Math.max(0, (q[0] | 0) - 5); x <= Math.min(w - 1, (q[0] | 0) + 5); x++) { const dx = x + .5 - q[0], dy = y + .5 - q[1], dd = dx * dx + dy * dy; if (dd >= 25) continue; const v = 255 * (1 - Math.sqrt(dd) / 5), o = (y * w + x) * 4 + 3; if (v > d[o]) d[o] = v; }
}
// where towns stand: r, how trodden the ground is; g, where it is cobbled; b, where a road leaves no ruts: on the cobbles, and in a paved walled town from the gate inwards
function townFloor(old) { // with a texture given, the same one is painted anew: towns grow
  const w = MAP.W, h = MAP.H, d = old ? old.image.data : new Uint8Array(w * h * 4);
  townPaths(w, h); d.set(TR.still); // the villages and the roads stay as they are; only the towns are painted anew, and everywhere the stronger mark holds, in whatever order they come
  for (const P of W.P) { const st = styleOf(P), pop = G ? G.prov[P.id].pop : 6, walled = !!(G && G.prov[P.id].b.fort), R = townReach(P) * (walled ? 1 : pop >= 9 ? .95 : pop >= 5 ? .82 : .7), rag = walled ? 0 : 1, cob = st !== 'yurt' && st !== 'aul' && pop >= 5 ? (pop >= 9 ? .62 : .5) : 0, k = st === 'yurt' ? .55 : 1, E = Math.ceil(R * 1.3), gate = 1 - 2.8 * OS / R; /* where the wall stands */
    for (let y = Math.max(0, (P.y | 0) - E); y <= Math.min(h - 1, (P.y | 0) + E); y++) for (let x = Math.max(0, (P.x | 0) - E); x <= Math.min(w - 1, (P.x | 0) + E); x++) { const an = Math.atan2(y - P.y, x - P.x), q = Math.hypot(x + .5 - P.x, y + .5 - P.y) / R * (1 + rag * (.17 * Math.sin(an * 3 + P.id) + .11 * Math.sin(an * 5 + P.id * 2.3) + .07 * Math.sin(an * 11 + P.id * 4.1))), o = (y * w + x) * 4, r = 255 * k * clamp((1.22 - q) / .4, 0, 1), g = cob ? 255 * clamp((cob - q) / .3 + .5, 0, 1) : 0, b = cob && walled ? Math.max(g, 255 * clamp((gate + .02 - q) / .12, 0, 1)) : g; if (r > d[o]) d[o] = r; if (g > d[o + 1]) d[o + 1] = g; if (b > d[o + 2]) d[o + 2] = b; } }
  if (old) { old.needsUpdate = true; return old; } const t = new THREE.DataTexture(d, w, h, THREE.RGBAFormat); t.magFilter = t.minFilter = THREE.LinearFilter; t.unpackAlignment = 1; t.needsUpdate = true; return t;
}
// heights of a coarse net that lies as close under the land as it can: it starts on the land, and wherever a piece of it would stand above, its three corners are let down by their share of the excess; the last round lets them down by the whole of it
function landUnder(H, hw, hh, st, sw, sh) {
  const L = new Float32Array(sw * sh), D = new Float32Array(sw * sh); for (let j = 0; j < sh; j++) for (let i = 0; i < sw; i++) L[j * sw + i] = H[j * st * hw + i * st] - .1;
  for (let n = 0; n < 7; n++) { D.fill(0); let any = 0; for (let j = 0; j + 1 < sh; j++) for (let i = 0; i + 1 < sw; i++) { const q = j * sw + i, A = L[q], B = L[q + 1], C = L[q + sw], E = L[q + sw + 1];
      for (let b = 0; b <= st; b++) for (let a = 0; a <= st; a++) { const u = a / st, v = b / st, up = u + v <= 1, w0 = up ? 1 - u - v : u + v - 1, w1 = up ? u : 1 - v, w2 = up ? v : 1 - u, e = (up ? A : E) * w0 + B * w1 + C * w2 - H[(j * st + b) * hw + i * st + a] + .1; if (e <= 1e-4) continue; any = 1;
        const k = n === 6 ? 0 : 1 / (w0 * w0 + w1 * w1 + w2 * w2), o = up ? q : q + sw + 1; if (w0) D[o] = Math.max(D[o], k ? e * w0 * k : e); if (w1) D[q + 1] = Math.max(D[q + 1], k ? e * w1 * k : e); if (w2) D[q + sw] = Math.max(D[q + sw], k ? e * w2 * k : e); } }
    if (!any) break; for (let k = 0; k < L.length; k++) L[k] -= D[k]; }
  return L;
}
// What lies on the land is drawn once by the card itself and only looked up afterwards: reckoned anew for every dot of every frame it cost a third of the frames their time.
// tSoil, the whole map: rgb, how the soil changes its colour (half of it, so that it may also lighten); a, where the grass stands in patches.
// tDet, a square of land that joins on to itself: r, tufts as light and shade; g, grit; b and a, stones (their light, and how much of the ground they and their shadow hide)
const DET = 41.6;
function bakeGround(r) {
  const u = TR.uni; if (GFX.q === 0) return; const size = Math.min(2048, r.capabilities.maxTextureSize), D = GFX.q === 2 ? size : Math.min(size, 1024);
  const rt = (w, h, wrap) => { const t = new THREE.WebGLRenderTarget(w, h, { depthBuffer: false, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, wrapS: wrap, wrapT: wrap }); return t; };
  const A = rt(Math.min(size, MAP.W), Math.min(size, MAP.H), THREE.ClampToEdgeWrapping), B = rt(D, D, THREE.RepeatWrapping), az = typeof DAY_AZ === 'number' ? DAY_AZ : 2.5;
  const mk = (body, head) => new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, blending: THREE.NoBlending, uniforms: { tGrain: u.tGrain, uSize: u.uSize, uSun: { value: new THREE.Vector2(Math.cos(az), Math.sin(az)) } }, vertexShader: 'varying vec2 vU; void main() { vU = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }', fragmentShader: 'uniform sampler2D tGrain; uniform vec2 uSize, uSun; varying vec2 vU;\n' + (head || '') + 'void main() {' + body + '}' });
  const soil = mk(`
  vec2 p = vU * uSize, tp = mat2(0.79, 0.61, -0.61, 0.79) * p, tq = mat2(0.33, -0.94, 0.94, 0.33) * p; // nets turned against one another, so that nothing comes round again within a view
  float gr1 = texture2D(tGrain, p * 0.07).r, gr2 = texture2D(tGrain, p * 0.015).g, gr3 = texture2D(tGrain, p * 0.0035).b, gr4 = texture2D(tGrain, tp * 0.0107).g, gr5 = texture2D(tGrain, tq * 0.0063 + 0.3).g, hue = texture2D(tGrain, tp * 0.017 + 0.6).g;
  float q = gr4 * 0.5 + gr5 * 0.5, w = gr3 * 0.5 + gr5 * 0.5, cl = texture2D(tGrain, tq * 0.023).g * 0.7 + texture2D(tGrain, tp * 0.061).g * 0.3, lush = smoothstep(0.5, 0.57, cl) * smoothstep(0.62, 0.5, gr5 * 0.5 + gr1 * 0.5); vec3 c = vec3(1.0);
  c *= mix(vec3(1.0), vec3(1.06, 1.01, 1.0), smoothstep(0.54, 0.63, gr4 * 0.6 + gr1 * 0.15 + gr2 * 0.25)); c *= mix(vec3(1.0), vec3(0.85, 0.93, 0.84), smoothstep(0.47, 0.38, gr4 * 0.45 + gr1 * 0.25 + gr5 * 0.3)); // worn places and damp ones
  c *= mix(vec3(1.0), vec3(1.07, 0.99, 0.92), smoothstep(0.51, 0.62, q)); c *= mix(vec3(1.0), vec3(0.9, 1.014, 0.86), smoothstep(0.49, 0.38, q)); c *= mix(vec3(1.0), vec3(1.03, 1.0, 1.08), smoothstep(0.53, 0.66, w)); // red earth, damp green, grey clay
  c *= mix(vec3(1.0), hue < 0.5 ? mix(vec3(0.98, 1.0, 0.9), vec3(0.72, 0.91, 0.6), smoothstep(0.5, 0.43, hue)) : mix(vec3(0.98, 1.0, 0.9), vec3(1.26, 1.13, 0.84), smoothstep(0.5, 0.57, hue)), lush * 0.95); // this patch of grass green, that one gone to straw
  gl_FragColor = vec4(c * 0.5, lush);`);
  const det = mk(`
  vec2 p = vU; float L = 1.0; vec2 S = vec2(0.0); vec2 sun = mat2(0.79, 0.61, -0.61, 0.79) * uSun;
  speck(L, S, p, 32.0, 0.8, 0.1, 0.42, 0.0, sun); speck(L, S, p, 10.0, 0.45, 0.05, 0.23, 0.0, sun);
  speck(L, S, p, 20.0, 0.6, 0.06, 0.19, 1.0, sun); speck(L, S, p, 6.0, 0.4, 0.05, 0.15, 1.0, sun); speck(L, S, p, 38.0, 0.6, 0.08, 0.2, 1.0, sun);
  float gt = 1.0 + (texture2D(tGrain, p * 5.0).r - 0.5) * 0.6 + (texture2D(tGrain, p.yx * 2.0 + 0.3).r - 0.5) * 0.4;
  gl_FragColor = vec4(L * 0.5, gt * 0.5, S.x, S.y);`, `
// one thing to a cell of a net of n by n: k = 0 a tuft of grass, 1 a stone; r0..r1 its size in parts of the cell, small ones far more often than great. Each has its lit side, its dark side and its shadow
void speck(inout float L, inout vec2 S, vec2 p, float n, float dens, float r0, float r1, float k, vec2 s) {
  vec2 q = p * n + k * 0.37, id = mod(floor(q), n) + n * 3.0; vec3 h = fract(sin(vec3(dot(id, vec2(127.1, 311.7)), dot(id, vec2(269.5, 183.3)), dot(id, vec2(419.2, 371.9))) + k * 3.7) * 43758.5453); if (h.x > dens) return;
  float z = fract(h.x * 917.3 + h.y * 7.1), r = mix(r0, r1, z * z); vec2 d = fract(q) - 0.5 - (h.yz - 0.5) * 2.0 * max(0.0, 0.5 - r * 1.75);
  if (k < 0.5) { float t = h.y * 6.28, ct = cos(t), st = sin(t); vec2 w = vec2(d.x * ct + d.y * st, d.y * ct - d.x * st); w.y *= 1.25 + h.z; w.y += w.x * w.x * 2.0 * (h.x / dens - 0.5) / r; d = vec2(w.x * ct - w.y * st, w.x * st + w.y * ct); } // a tuft is a ragged drift longer than it is wide, each lying its own way: round ones looked like pits
  float an = atan(d.y, d.x), l = length(d), R = r * (k > 0.5 ? 0.86 + 0.12 * sin(an * 2.0 + h.y * 6.3) + 0.08 * sin(an * 5.0 + h.z * 6.3) : 0.78 + 0.13 * sin(an * 5.0 + h.y * 6.3) + 0.12 * sin(an * 11.0 + h.z * 6.3)), e = r * 0.14;
  float sh = smoothstep(r * 1.05 + e, r * 0.5, length(d + s * r * 0.62)), body = smoothstep(R + e, R - e, l), lit = 0.5 + 0.5 * clamp(dot(d, s) / r * 1.3, -1.0, 1.0);
  if (k > 0.5) { float a = 0.5 * sh; S = S * (1.0 - a) + vec2(0.0, a); a = body * 0.95; S = S * (1.0 - a) + vec2(mix(0.45, 0.6, h.z) * (0.55 + 0.85 * lit), 1.0) * a; }
  else { L *= 1.0 - 0.2 * sh; L = mix(L, L * mix(0.65, mix(1.16, 1.32, step(0.6, h.z)), lit), body * (0.5 + 0.4 * h.y)); } }
`);
  const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), sc = new THREE.Scene(), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); q.frustumCulled = false; sc.add(q);
  drawnOnce(r, () => { for (const [m, t] of [[soil, A], [det, B]]) { q.material = m; r.setRenderTarget(t); r.render(sc, cam); } const w = Math.round(MAP.W / 3), h = Math.round(MAP.H / 3), c = new THREE.WebGLRenderTarget(w, h, { depthBuffer: false }), d = new Uint8Array(w * h * 4); q.material = soil; r.setRenderTarget(c); r.render(sc, cam); r.readRenderTargetPixels(c, 0, 0, w, h, d); c.dispose(); TR.soilCPU = { w, h, d }; /* the same map small, for what is planted by it (scrubTile) */ r.setRenderTarget(null); });
  u.tSoil.value = A.texture; u.tDet.value = B.texture;
}
function buildTerrain(scene) {
  const hw = HT.hw, hh = HT.hh, H = HT.H, CH = 8;
  const gt = new THREE.CanvasTexture(groundCanvas()); gt.flipY = false; gt.colorSpace = THREE.SRGBColorSpace; gt.anisotropy = 8; gt.generateMipmaps = true; gt.minFilter = THREE.LinearMipmapLinearFilter;
  const gr = new THREE.CanvasTexture(grainCanvas()); gr.wrapS = gr.wrapT = THREE.RepeatWrapping; gr.anisotropy = 4;
  TR.polData = new Uint8Array(MAP.W * MAP.H * 4);
  const pol = TR.pol = new THREE.DataTexture(TR.polData, MAP.W, MAP.H, THREE.RGBAFormat); pol.colorSpace = THREE.SRGBColorSpace; pol.magFilter = pol.minFilter = THREE.LinearFilter; pol.needsUpdate = true;
  TR.reachData = new Uint8Array(MV.cw * MV.ch * 4);
  const rch = TR.reach = new THREE.DataTexture(TR.reachData, MV.cw, MV.ch, THREE.RGBAFormat); rch.magFilter = rch.minFilter = THREE.LinearFilter; rch.needsUpdate = true;
  const uni = TR.uni = { tGround: { value: gt }, tGrain: { value: gr }, tPol: { value: pol }, uBord: { value: 1 }, tReach: { value: rch }, uSize: { value: new THREE.Vector2(MAP.W, MAP.H) }, uCell: { value: new THREE.Vector2(MV.cw * CS, MV.ch * CS) }, uSnow: { value: 0 }, uTint: { value: 0 }, uDry: { value: 0 }, uGT: { value: 0 }, tSoil: { value: null }, tDet: { value: null }, tTown: { value: townFloor() }, uGM: { value: [0, 1, 2].map(() => new THREE.Vector3(.5, .5, .5)) } };
  { const P = W.P.find(P => P.key === 'Shusha'); uni.uCrag = { value: P ? new THREE.Vector3(P.x, P.y, townReach(P) + 9) : new THREE.Vector3(-999, -999, 0) }; } // the scarp under Shusha is bare rock even where it is not steep
  // photographed ground (CC0, Poly Haven): meadow, steppe, bare earth, rock, sand, crag — they give the map's own colours a real surface
  { const names = ['meadow', 'steppe', 'dirt', 'rock', 'sand', 'crag'], blank = new THREE.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); blank.needsUpdate = true; let left = 0; for (const nm of names) { uni['tG_' + nm] = { value: blank }; const src = typeof TEXS !== 'undefined' && GFX.q > 0 && TEXS['g_' + nm]; if (!src) continue; left++; const im = new Image(); im.onload = () => { const t = new THREE.Texture(im); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 4; t.needsUpdate = true; uni['tG_' + nm].value = t; { const mi = ['meadow', 'steppe', 'dirt'].indexOf(nm); if (mi >= 0) { const c = document.createElement('canvas'); c.width = c.height = 8; const x = c.getContext('2d'); x.drawImage(im, 0, 0, 8, 8); const d = x.getImageData(0, 0, 8, 8).data; let r = 0, g = 0, b = 0; for (let k = 0; k < 256; k += 4) { r += Math.pow(d[k] / 255, 2.2); g += Math.pow(d[k + 1] / 255, 2.2); b += Math.pow(d[k + 2] / 255, 2.2); } uni.uGM.value[mi].set(r / 64 + .004, g / 64 + .004, b / 64 + .004); } } if (--left === 0) { uni.uGT.value = 1; if (typeof reqDraw === 'function') reqDraw(); } }; im.src = src; } }
  const mat = TR.mat = new THREE.MeshLambertMaterial({ color: 0xffffff });
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, uni, { uSeas: TR.seas });
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp; varying vec3 vWn;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvWp = position; vWn = normal;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vWp; varying vec3 vWn;
uniform sampler2D tTown, tGround, tGrain, tPol, tReach, tG_meadow, tG_steppe, tG_dirt, tG_rock, tG_sand, tG_crag; uniform vec2 uSize, uCell; uniform float uSnow, uTint, uDry, uBord, uGT, uSeas; uniform vec3 uCrag; uniform sampler2D tSoil, tDet; uniform vec3 uGM[3];
// a photographed surface at two sizes (fine near the eye, broad far off), as light and shade about its own mean colour
vec3 gWash(vec3 a, vec3 b, float k) { return pow(mix(pow(max(a, vec3(0.0)), vec3(0.4545)), pow(b, vec3(0.4545)), k), vec3(2.2)); } // a wash of so many parts in a hundred as the eye sees it: laid on in the light's own numbers a pale colour over dark grass comes out half as strong again
vec3 gSurf(sampler2D t, vec2 p, vec2 dx, vec2 dy, float far, vec3 mean) { vec3 a = vec3(0.0), b = vec3(0.0); if (far < 0.995) a = textureGrad(t, p * 0.19, dx * 0.19, dy * 0.19).rgb; if (far > 0.005) b = textureGrad(t, p * 0.043 + 0.37, dx * 0.043, dy * 0.043).rgb; return mix(a, b, far) / mean; }
vec3 gTri(sampler2D t, vec3 p, vec3 dx, vec3 dy, vec3 n, float k) { vec3 w = pow(abs(n), vec3(5.0)); w /= (w.x + w.y + w.z); return textureGrad(t, p.zy * k, dx.zy * k, dy.zy * k).rgb * w.x + textureGrad(t, p.xz * k, dx.xz * k, dy.xz * k).rgb * w.y + textureGrad(t, p.xy * k, dx.xy * k, dy.xy * k).rgb * w.z; }`).replace('#include <map_fragment>', `
  vec2 guv = vec2(vWp.x / uSize.x, vWp.z / uSize.y); float beyond = length(max(max(-guv, guv - 1.0), 0.0) * uSize); // how far past the edge of the map
  vec4 gdx = vec4(dFdx(guv), dFdy(guv)); // taken before the turn, or the edge would show as a seam
  if (beyond > 0.0) { // there the ground is that of the map seen as in a mirror, bent and softened the farther it goes: the last points of the map, drawn out, made stripes to the horizon
    vec2 wp = (vec2(textureLod(tGrain, vWp.xz * 0.0021, 0.0).g, textureLod(tGrain, vWp.zx * 0.0021 + 0.41, 0.0).g) - 0.5) * min(beyond * 1.1, 130.0); guv = abs(mod(guv + wp / uSize + 1.0, 2.0) - 1.0); gdx *= 1.0 + min(beyond * 0.12, 24.0); }
  vec3 g = textureGrad(tGround, guv, gdx.xy, gdx.zw).rgb, g0 = g; float cdist = distance(cameraPosition, vWp), far = smoothstep(40.0, 110.0, cdist); // past that one size of the surface is read, not two: the grit comes from tDet
  float gr1 = texture2D(tGrain, vWp.xz * 0.07).r, gr2 = texture2D(tGrain, vWp.xz * 0.015).g, gr3 = texture2D(tGrain, vWp.xz * 0.0035).b;
  vec4 twn = beyond > 0.0 ? vec4(0.0) : texture2D(tTown, guv); vec4 soil = textureGrad(tSoil, guv, gdx.xy, gdx.zw);
  vec3 wn = normalize(vWn); float slope = 1.0 - wn.y; vec3 wdx = dFdx(vWp), wdy = dFdy(vWp);
  float crg = 1.0 - smoothstep(uCrag.z, uCrag.z + 8.0, distance(vWp.xz, uCrag.xy)), rockW = smoothstep(mix(0.17, 0.05, crg), mix(0.42, 0.17, crg), slope + (gr2 - 0.5) * 0.08), sandW = smoothstep(1.5, 0.45, vWp.y) * 0.85;
  if (uGT > 0.5) { // the land's own colour, carried by a real surface chosen by what the map says grows there; each surface is read only where it shows
    float green = clamp((g0.g - max(g0.r, g0.b)) * 9.0 + 0.3, 0.0, 1.0), arid = clamp((g0.r - g0.g) * 7.0 + 0.15, 0.0, 1.0) * 0.8;
    if (rockW < 0.995) {
      vec3 det = vec3(1.0);
      if (green < 0.995) { det = gSurf(tG_steppe, vWp.xz, wdx.xz, wdy.xz, far, uGM[1]); if (arid > 0.005) det = mix(det, gSurf(tG_dirt, vWp.xz, wdx.xz, wdy.xz, far, uGM[2]), arid); }
      if (green > 0.005) { vec3 md = gSurf(tG_meadow, vWp.xz, wdx.xz, wdy.xz, far, uGM[0]); det = mix(det, md, green); }
      g = g0 * (0.9 + 0.2 * gr2) * (0.88 + 0.24 * gr3) * mix(vec3(1.0), det, 0.82 - 0.25 * far);
      if (green > 0.005 && far < 0.7) g = mix(g, textureGrad(tG_meadow, vWp.xz * 0.19, wdx.xz * 0.19, wdy.xz * 0.19).rgb * 1.2, green * 0.16 * (1.0 - far / 0.7));
      g = mix(vec3(dot(g, vec3(0.3, 0.59, 0.11))), g, mix(0.8, 0.94, green)) * 1.03;
      { float dry = (1.0 - green) * (1.0 - arid * 0.55), lay = gr2 * 0.62 + gr3 * 0.38 + (gr1 - 0.5) * 0.22; g = mix(g, g * vec3(0.7, 0.86, 0.62), smoothstep(0.5, 0.58, lay) * 0.8 * dry); g = mix(g, g * vec3(1.12, 1.13, 1.2), smoothstep(0.48, 0.4, lay) * 0.8 * dry); } /* the steppe is not one yellow sheet: wormwood and damp hollows, and between them pale feather grass */ g *= mix(vec3(1.0), vec3(1.08, 0.9, 0.98), green); /* meadow, not lime */ { float dl = dot(g, vec3(0.3, 0.59, 0.11)); g = mix(g, mix(g * vec3(1.12, 0.96, 0.84), vec3(dl) * vec3(1.24, 1.0, 0.7), 0.3 + 0.5 * smoothstep(0.35, 0.65, gr2)), min(1.0, uDry * 1.4)); }
      // a hillside is greener than the plain at its foot, and stone comes through the turf where it is steep
      { float hill = smoothstep(0.015, 0.09, slope) * (1.0 - green) * (1.0 - min(1.0, uDry * 1.4)); g *= mix(vec3(1.0), vec3(0.97, 1.05, 0.95), (0.35 + 0.65 * hill) * (1.0 - green));
        float stn = smoothstep(0.03, 0.12, slope) * smoothstep(0.53, 0.62, gr1 * 0.55 + gr2 * 0.45) * 0.7 * (1.0 - smoothstep(110.0, 150.0, cdist)); if (stn > 0.004) { vec3 cs = textureGrad(tG_crag, vWp.xz * 0.11, wdx.xz * 0.11, wdy.xz * 0.11).rgb; g = mix(g, mix(vec3(dot(cs, vec3(0.3, 0.59, 0.11))), cs, 0.5) * 1.15, stn); } }
      g *= soil.rgb * vec3(2.5, 2.42, 2.54); // the changes of soil, drawn once (bakeGround); the patches and tufts take light away, and it is given back here
      float crW = smoothstep(0.06, 0.16, slope + (gr2 - 0.5) * 0.05) * (1.0 - smoothstep(0.2, 0.34, slope)) * 0.75 * smoothstep(6.0, 16.0, vWp.y);
      if (crW > 0.004) { vec3 cr = textureGrad(tG_crag, vWp.xz * 0.06, wdx.xz * 0.06, wdy.xz * 0.06).rgb * 1.25; g = mix(g, mix(cr, g * 0.9, 0.45), crW); }
    }
    if (rockW > 0.004) { vec3 rk = gTri(tG_rock, vWp, wdx, wdy, wn, 0.021); if (cdist < 420.0) rk = mix(gTri(tG_rock, vWp, wdx, wdy, wn, 0.085) * 0.6 + rk * 0.4, rk, smoothstep(300.0, 420.0, cdist)); rk = mix(rk, vec3(dot(rk, vec3(0.3, 0.59, 0.11))), 0.62) * vec3(1.42, 1.41, 1.37) * (0.78 + 0.44 * gr2);
      // the rock lies in beds, a little tilted and none as thick as the next: a lit lip, a shadowed face under it, grass where a ledge holds earth; and down across them run the gullies the rain has cut
      float ax2 = smoothstep(0.35, 0.65, abs(wn.x) / (abs(wn.x) + abs(wn.z) + 1e-4)), gl1 = mix(texture2D(tGrain, vec2(vWp.x * 0.06, vWp.y * 0.011)).g, texture2D(tGrain, vec2(vWp.z * 0.06, vWp.y * 0.011)).g, ax2), gl2 = mix(texture2D(tGrain, vec2(vWp.x * 0.16, vWp.y * 0.05)).r, texture2D(tGrain, vec2(vWp.z * 0.16, vWp.y * 0.05)).r, ax2);
      float hy = vWp.y + dot(vWp.xz, vec2(0.07, -0.045)) + (gr2 - 0.5) * 7.0 + (gr1 - 0.5) * 1.5 + (texture2D(tGrain, vWp.xz * 0.19 + vWp.y * 0.05).r - 0.5) * 0.7, bd1 = hy * 0.27 + 0.35 * sin(hy * 0.19), bf = fract(bd1), bi = fract(sin(floor(bd1) * 12.99) * 437.58), seeB = clamp(1.35 - cdist / 420.0, 0.25, 1.0) * smoothstep(0.32, 0.55, gr3 * 0.5 + gr2 * 0.3 + bi * 0.35);
      float brkn = 0.45 + 0.75 * smoothstep(0.4, 0.6, texture2D(tGrain, vWp.xz * 0.045 + bi).g); rk *= 1.0 + seeB * brkn * (0.26 * smoothstep(0.62, 0.9, bf) - 0.42 * smoothstep(0.34, 0.08, bf) * smoothstep(0.0, 0.05, bf)) + (bi - 0.5) * 0.24; rk = mix(rk, rk * vec3(1.1, 0.98, 0.84), step(0.66, bi) * 0.7);
      rk *= 1.0 - 0.3 * smoothstep(0.5, 0.34, gl1) + 0.12 * smoothstep(0.55, 0.7, gl1) - 0.22 * smoothstep(0.46, 0.34, gl2) * (1.0 - 0.6 * smoothstep(150.0, 420.0, cdist));
      float led = smoothstep(0.7, 0.92, bf) * smoothstep(0.5, 0.62, gl2 * 0.5 + gr1 * 0.5) * (1.0 - smoothstep(0.42, 0.62, slope)); rk = mix(rk, g0 * vec3(0.8, 0.86, 0.7) * (0.7 + 0.6 * gr1), led * 0.8);
      g = mix(g, rk, rockW * 0.94); }
    if (sandW > 0.004) g = mix(g, textureGrad(tG_sand, vWp.xz * 0.13, wdx.xz * 0.13, wdy.xz * 0.13).rgb * vec3(1.25, 1.2, 1.05), sandW);
  } else { // no pictures (Light): the old painted grain
    float gr0 = texture2D(tGrain, vWp.xz * 0.37).r; g *= (0.66 + 0.68 * gr1) * (0.8 + 0.4 * gr2) * (0.86 + 0.28 * gr3) * (0.82 + 0.36 * gr0);
    float dd = clamp(1.0 - cdist / 300.0, 0.0, 1.0);
    float s1 = texture2D(tGrain, vWp.xz * vec2(1.1, 0.42)).r, s2 = texture2D(tGrain, vWp.zx * vec2(1.6, 0.6) + 0.37).g, s3 = texture2D(tGrain, vWp.xz * 2.3).r;
    g *= mix(1.0, (0.62 + 0.5 * s1 + 0.3 * s3) * (0.9 + 0.2 * s2), dd * 0.85); g += (s2 - 0.5) * vec3(0.012, 0.03, 0.0) * dd;
    { float dl = dot(g, vec3(0.3, 0.59, 0.11)); g = mix(g, mix(g * vec3(1.12, 0.96, 0.84), vec3(dl) * vec3(1.24, 1.0, 0.7), 0.3 + 0.5 * smoothstep(0.35, 0.65, gr2)), min(1.0, uDry * 1.4)); }
    vec3 rock = mix(vec3(0.115, 0.1, 0.085), vec3(0.26, 0.235, 0.2), gr2) * (0.65 + 0.7 * gr1); g = mix(g, rock, rockW * 0.85);
    g = mix(g, vec3(0.36, 0.3, 0.19) * (0.7 + 0.6 * gr1), sandW);
  }
  // grit, tufts and stones from the picture drawn once (bakeGround): grass where the soil map has a patch of it, stones in companies at the foot of a slope and where they were thrown from a road
  if (uGT > 0.5 && cdist < 300.0) { float open = (1.0 - rockW) * (1.0 - sandW) * (1.0 - smoothstep(0.1, 0.4, twn.r)) * (1.0 - smoothstep(210.0, 300.0, cdist));
    if (open > 0.01) { const mat2 T = mat2(0.79, 0.61, -0.61, 0.79) * (1.0 / 41.6); vec4 dt = textureGrad(tDet, T * vWp.xz, T * wdx.xz, T * wdy.xz);
      float side = smoothstep(0.15, 0.4, twn.a) * (1.0 - smoothstep(0.75, 0.9, twn.a)), sto = smoothstep(0.515, 0.57, gr2 * 0.7 + gr1 * 0.3) * min(1.0, smoothstep(0.025, 0.09, slope) + side) * open;
      g *= mix(1.0, dt.g * 2.0, open * (1.0 - 0.7 * smoothstep(60.0, 130.0, cdist))) * mix(1.0, dt.r * 2.0, open * min(1.0, 0.04 + soil.a)); g = g * (1.0 - dt.a * sto) + vec3(0.62, 0.545, 0.425) * dt.b * sto; } }
  // the year on the land: fresh green and flowers in spring, burnt gold on the plain in summer, brown stubble and rust in autumn; winter has its snow below
  if (uSeas < 2.5) { float veg = (1.0 - rockW) * (1.0 - sandW) * step(0.5, vWp.y), wood = clamp((g0.g - max(g0.r, g0.b)) * 11.0 - 0.1, 0.0, 1.0), up = smoothstep(7.0, 24.0, vWp.y + (gr2 - 0.5) * 12.0), pt = smoothstep(0.42, 0.6, gr2 * 0.55 + gr1 * 0.45), l = dot(g, vec3(0.3, 0.59, 0.11));
    if (uSeas < 0.5) { g = mix(g, l * mix(vec3(0.66, 1.3, 0.34), vec3(0.94, 1.28, 0.3), pt) * 1.02, veg * 0.86);
      float bed = smoothstep(0.5, 0.6, texture2D(tGrain, vWp.xz * 0.031 + 0.3).g * 0.75 + gr1 * 0.25) * veg * (1.0 - wood * 0.6); if (bed > 0.01) { vec2 q = vWp.xz * 1.3, iq = floor(q); vec3 h = fract(sin(vec3(dot(iq, vec2(127.1, 311.7)), dot(iq, vec2(269.5, 183.3)), dot(iq, vec2(419.2, 371.9)))) * 43758.5453); float tuft = (1.0 - smoothstep(0.12, 0.34, length(fract(q) - 0.3 - h.xy * 0.4))) * step(0.5, h.z), kind = fract(sin(dot(floor(vWp.xz / 11.0 + (gr1 - 0.5) * 1.6), vec2(41.3, 289.1))) * 43758.5453); // small muted flowers in tufts: near the eye each one a speck, far off only a faint bloom where the tuft is
        vec2 p = vWp.xz * 9.0, ip = floor(p); vec3 k = fract(sin(vec3(dot(ip, vec2(113.5, 271.9)), dot(ip, vec2(246.1, 124.6)), dot(ip, vec2(271.9, 183.3)))) * 43758.5453); float sp = (1.0 - smoothstep(0.12, 0.3, length(fract(p) - 0.3 - k.xy * 0.4))) * step(0.55, k.z), blur = smoothstep(0.35, 1.1, (length(wdx.xz) + length(wdy.xz)) * 5.0);
        vec3 fl = kind < 0.45 ? vec3(0.46, 0.1, 0.05) : kind < 0.72 ? vec3(0.62, 0.5, 0.1) : vec3(0.66, 0.64, 0.54); g = mix(g, fl, tuft * mix(sp * 0.65, 0.3, blur) * bed * (1.0 - 0.5 * smoothstep(220.0, 360.0, cdist))); } }
    else if (uSeas < 1.5) { vec3 gold = l * mix(vec3(1.52, 1.04, 0.36), vec3(1.36, 1.0, 0.46), pt) * 1.08, deep = l * vec3(0.66, 1.18, 0.5) * 0.78; g = mix(g, mix(gold, deep, max(wood, up * 0.8)), veg * 0.82); }
    else { vec3 stub = l * mix(vec3(1.5, 0.9, 0.48), vec3(1.22, 1.0, 0.54), pt) * 0.84, rust = l * mix(vec3(1.68, 0.8, 0.34), vec3(1.55, 1.0, 0.28), pt) * 0.88; g = mix(g, mix(stub, rust, max(wood * 0.6, up * 0.75)), veg * 0.84); }
  }
  vec2 tw = twn.rg;
  if (tw.r > 0.004) { // within a town no grass outlives the feet: beaten earth up to the walls, and river cobbles round the middle
    float wr = smoothstep(0.25, 0.7, tw.r + (gr1 - 0.5) * 0.3 + (gr2 - 0.5) * 0.3); vec3 e = vec3(0.4, 0.295, 0.165) * (0.84 + 0.32 * gr2) * (0.86 + 0.28 * gr1); if (uGT > 0.5) e *= mix(vec3(1.0), gSurf(tG_dirt, vWp.xz, wdx.xz, wdy.xz, far, uGM[2]), 0.7);
    g = mix(g, e, wr * 0.92);
    float cw = smoothstep(0.3, 0.62, tw.g + (gr1 - 0.5) * 0.35 + (gr2 - 0.5) * 0.2), nearC = 1.0 - smoothstep(35.0, 95.0, cdist);
    if (cw > 0.004) { vec3 cb = vec3(0.33, 0.285, 0.21) * (0.85 + 0.3 * gr2);
      if (nearC > 0.004) { vec2 q = vWp.xz * 3.1, iq = floor(q), fq = fract(q); float f1 = 9.0, f2 = 9.0, id = 0.0; for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { vec2 o = vec2(float(i), float(j)), c2 = iq + o; vec2 h2 = fract(sin(vec2(dot(c2, vec2(127.1, 311.7)), dot(c2, vec2(269.5, 183.3)))) * 43758.5453); float d2 = length(o + 0.18 + h2 * 0.64 - fq); if (d2 < f1) { f2 = f1; f1 = d2; id = h2.x; } else if (d2 < f2) f2 = d2; }
        vec3 st = mix(vec3(0.2, 0.155, 0.1), mix(vec3(0.38, 0.34, 0.28), vec3(0.4, 0.3, 0.2), step(0.7, id)) * (0.7 + 0.55 * id) * (1.12 - 0.5 * f1), smoothstep(0.03, 0.16, f2 - f1)); cb = mix(cb, st, nearC); }
      g = mix(g, cb, cw * 0.88); }
  }
  g = mix(g, vec3(0.02, 0.045, 0.06), smoothstep(-0.4, -7.5, vWp.y));
  float line = mix(52.0, -3.0, uSnow) /* in winter bare earth shows only here and there in the lowlands (a tenth of the land), not under the mountains */ + (gr2 - 0.5) * 16.0 + (gr3 - 0.5) * 12.0;
  float sn = smoothstep(line, line + 8.0, vWp.y) * (1.0 - smoothstep(0.32, 0.55, slope) * 0.8) * step(0.5, vWp.y);
  g = mix(g, vec3(dot(g, vec3(0.3, 0.59, 0.11))) * vec3(1.08, 1.0, 0.86), uSnow * 0.6 * step(0.5, vWp.y));
  if (uSnow > 0.5 && sn > 0.0) { // not one white sheet: drifts and hollows that the low sun models, patches blown bare to the dry grass, stubble pricking through, and trodden brown about the towns
    float d0 = texture2D(tGrain, vWp.xz * 0.045).g, d1 = texture2D(tGrain, vWp.xz * 0.045 + vec2(-0.815, 0.579) * 0.03).g, fine = texture2D(tGrain, vWp.xz * 0.23).r, bare = smoothstep(0.585, 0.665, texture2D(tGrain, vWp.xz * 0.028 + 0.37).g * 0.7 + fine * 0.3) * (1.0 - smoothstep(20.0, 45.0, vWp.y));
    float tuft = smoothstep(0.6, 0.76, texture2D(tGrain, vWp.xz * 0.61).r) * (1.0 - far);
    g = mix(g, g * vec3(0.9, 0.66, 0.42), bare * uSnow * step(0.5, vWp.y)); // the dry grass that shows is warm and dark
    sn *= 1.0 - max(max(bare * 0.85, tuft * 0.4), smoothstep(0.1, 0.6, tw.r + (gr1 - 0.5) * 0.3) * 0.65);
    vec3 snow = mix(vec3(0.5, 0.57, 0.74), vec3(0.7, 0.71, 0.74), smoothstep(0.38, 0.6, gr2 * 0.4 + d0 * 0.6)) * (0.82 + 0.36 * gr1) * (0.92 + 0.16 * gr3) * (0.9 + 0.2 * fine) * clamp(1.0 + (d0 - d1) * 2.6, 0.72, 1.22);
    g = mix(g, snow, sn * 0.96);
  } else g = mix(g, vec3(0.6, 0.63, 0.69) * (0.86 + 0.28 * gr1) * (0.94 + 0.12 * gr3), sn * 0.96);
  // frontiers as on a painted map: a dark thread, the realm's colour in a hem along each side of it, a faint wash inland. The hem is reckoned in pixels of the screen, so that it is as narrow on a steep slope as on the plain
  vec2 pw = vWp.xz + (vec2(texture2D(tGrain, vWp.xz * 0.021).g, texture2D(tGrain, vWp.xz * 0.021 + 0.5).g) - 0.5) * 1.6; vec4 pol = texture2D(tPol, pw / uSize); float polOut = 1.0 - smoothstep(0.0, 60.0, beyond + gr2 * 14.0 * min(beyond, 1.0)); // the frontier and the realm's colour die away past the edge
  vec2 qx = dFdx(vWp.xz), qy = dFdy(vWp.xz); float px = clamp(sqrt(abs(qx.x * qy.y - qx.y * qy.x)), 0.02, 3.0); // map units to a pixel
  if (pol.a > 0.21) { // the middle of a realm has no line and no wash: nothing to reckon there
  float bd = (1.0 - clamp((pol.a - 0.204) / 0.796, 0.0, 1.0)) * 16.0, inz = step(0.21, pol.a), lg = dot(g, vec3(0.3, 0.59, 0.11));
  if (bd < 12.0) { vec2 o = 1.0 / uSize, uv = pw / uSize; vec4 n = vec4(texture2D(tPol, uv + o).a, texture2D(tPol, uv - o).a, texture2D(tPol, uv + vec2(o.x, -o.y)).a, texture2D(tPol, uv + vec2(-o.x, o.y)).a); n = (1.0 - clamp((n - 0.204) / 0.796, 0.0, 1.0)) * 16.0; bd = max(0.0, (bd * 2.0 + n.x + n.y + n.z + n.w) / 6.0 - 0.38); } // the points of the frontier stand in steps on their grid: rounded off
  float wd = clamp(px * 5.0, 0.4, 9.0), wash = pow(1.0 - bd / 16.0, 2.0) * inz * (0.6 + 0.5 * gr1), hem = (1.0 - smoothstep(wd - px, wd + px, bd)) * inz, ink = (1.0 - smoothstep(max(0.12, px - 0.3), max(0.45, px * 2.0 - 0.3), bd)) * inz;
  g = mix(g, pol.rgb * (0.25 + lg * 2.4), min(1.0, wash) * 0.16 * (0.35 + 0.65 * uBord) * polOut); g = mix(g, pol.rgb, hem * 0.72 * uBord * polOut); g = mix(g, pol.rgb * 0.08, ink * mix(0.45, 0.72, smoothstep(0.05, 0.2, px)) * uBord * polOut);
  }
  g = mix(g, pol.rgb, uTint * step(0.08, pol.a) * polOut);
  vec4 rc = texture2D(tReach, vec2(vWp.x / uCell.x, vWp.z / uCell.y)); float rcA = rc.a; rc *= step(beyond, 0.5);
  float wh = smoothstep(0.35, 0.75, dot(g, vec3(0.333))), kWarm = 0.14 * (1.0 - sn) * smoothstep(0.08, 0.92, rc.r) * (1.0 - rc.b), kFoe = (0.12 + 0.1 * wh) * smoothstep(0.0, 1.0, rc.b); g *= 1.0 - (0.23 + 0.22 * sn) * smoothstep(0.08, 0.92, rcA); if (kWarm > 0.0005) g = gWash(g, vec3(1.0, 0.694, 0.262), kWarm); if (kFoe > 0.0005) g = gWash(g, vec3(0.527, 0.04, 0.024), kFoe); // how far the army may go: a warm light on the grass there, clean snow left as it is, and all the land beyond dimmed by an eighth as the eye sees it (the numbers are larger, for light is reckoned here before the curve of the picture); where an enemy army holds the ground: a red light, thicker on snow or white would swallow it. Neither has a line round it
  float se = smoothstep(0.38, 0.5, rc.g) * (1.0 - smoothstep(0.5, 0.62, rc.g)); g = mix(g, vec3(0.479, 0.191, 0.069), se * se * 0.6); // the chosen province: a thin soft line of copper
  diffuseColor.rgb = g;`);
  };
  const nrm = (i, j, out, o) => { const il = Math.max(i - 1, 0), ir = Math.min(i + 1, hw - 1), ju = Math.max(j - 1, 0), jd = Math.min(j + 1, hh - 1); let nx = (H[j * hw + il] - H[j * hw + ir]) / ((ir - il) * HS), nz = (H[ju * hw + i] - H[jd * hw + i]) / ((jd - ju) * HS), l = Math.hypot(nx, 1, nz); out[o] = nx / l; out[o + 1] = 1 / l; out[o + 2] = nz / l; };
  const si = Math.ceil((hw - 1) / CH), sj = Math.ceil((hh - 1) / CH);
  for (let b = 0; b < CH; b++) for (let a = 0; a < CH; a++) {
    const i0 = a * si, i1 = Math.min(hw - 1, i0 + si), j0 = b * sj, j1 = Math.min(hh - 1, j0 + sj); if (i0 >= i1 || j0 >= j1) continue;
    const w = i1 - i0 + 1, h = j1 - j0 + 1, pos = new Float32Array(w * h * 3), nor = new Float32Array(w * h * 3), idx = new Uint32Array((w - 1) * (h - 1) * 6);
    for (let j = j0, k = 0; j <= j1; j++) for (let i = i0; i <= i1; i++, k += 3) { pos[k] = i * HS; pos[k + 1] = H[j * hw + i]; pos[k + 2] = j * HS; nrm(i, j, nor, k); }
    for (let j = 0, k = 0; j < h - 1; j++) for (let i = 0; i < w - 1; i++, k += 6) { const p = j * w + i; idx[k] = p; idx[k + 1] = p + w; idx[k + 2] = p + 1; idx[k + 3] = p + 1; idx[k + 4] = p + w; idx[k + 5] = p + w + 1; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); g.setIndex(new THREE.BufferAttribute(idx, 1)); g.computeBoundingSphere();
    const m = new THREE.Mesh(g, mat); m.receiveShadow = true; m.castShadow = false; m.matrixAutoUpdate = false; m.userData.c = [g.boundingSphere.center.x, g.boundingSphere.center.z]; scene.add(m); TR.chunks.push(m);
  }
  // the shadow of the land is thrown by a coarse copy of it (every third point), which lies close under the land and never above it, so it never shades it falsely (landUnder)
  { const st = 3, sw = Math.floor((hw - 1) / st) + 1, sh2 = Math.floor((hh - 1) / st) + 1, CS2 = 4, ci = Math.ceil((sw - 1) / CS2), cj = Math.ceil((sh2 - 1) / CS2), sm = TR.shadeMat = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false, visible: false }), sd = landShadow(); TR.shade = []; const low = landUnder(H, hw, hh, st, sw, sh2);
    for (let b = 0; b < CS2; b++) for (let a2 = 0; a2 < CS2; a2++) { const i0 = a2 * ci, i1 = Math.min(sw - 1, i0 + ci), j0 = b * cj, j1 = Math.min(sh2 - 1, j0 + cj); if (i0 >= i1 || j0 >= j1) continue; const w = i1 - i0 + 1, h = j1 - j0 + 1, pos = new Float32Array(w * h * 3), idx = new Uint32Array((w - 1) * (h - 1) * 6);
      for (let j = j0, k = 0; j <= j1; j++) for (let i = i0; i <= i1; i++, k += 3) { pos[k] = i * st * HS; pos[k + 1] = low[j * sw + i]; pos[k + 2] = j * st * HS; }
      for (let j = 0, k = 0; j < h - 1; j++) for (let i = 0; i < w - 1; i++, k += 6) { const q = j * w + i; idx[k] = q; idx[k + 1] = q + w; idx[k + 2] = q + 1; idx[k + 3] = q + 1; idx[k + 4] = q + w; idx[k + 5] = q + w + 1; }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setIndex(new THREE.BufferAttribute(idx, 1)); g.computeBoundingSphere(); const m = new THREE.Mesh(g, sm); m.castShadow = true; m.customDepthMaterial = sd; m.matrixAutoUpdate = false; m.userData.land = 1; m.onBeforeShadow = () => { TR.shadeN = (TR.shadeN | 0) + 1; }; scene.add(m); TR.shade.push(m); } }
  // water
  const wg = new THREE.PlaneGeometry(MAP.W + 6000, MAP.H + 6000, 1, 1); wg.rotateX(-Math.PI / 2);
  const dd = new Uint8Array(hw * hh); for (let k = 0; k < hw * hh; k++) dd[k] = H[k] >= 0 ? 0 : Math.min(255, -H[k] / 3 * 255);
  const dt = new THREE.DataTexture(dd, hw, hh, THREE.RedFormat); dt.magFilter = dt.minFilter = THREE.LinearFilter; dt.needsUpdate = true;
  const wu = TR.waterU = THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { tD: { value: null }, uSize: { value: new THREE.Vector2((hw - 1) * HS, (hh - 1) * HS) }, uTime: { value: 0 }, uSunDir: { value: SUN_DIR.clone() }, uTint: { value: new THREE.Vector3(1, 1, 1) } }]); wu.tD.value = dt; wu.tNoise = { value: NOISE.t };
  const wm = TR.waterMat = new THREE.ShaderMaterial({ uniforms: wu, transparent: true, depthWrite: false, fog: true,
    vertexShader: 'varying vec3 vWp;\n#include <fog_pars_vertex>\nvoid main(){ vWp=(modelMatrix*vec4(position,1.0)).xyz; vec4 mvPosition=viewMatrix*vec4(vWp,1.0); gl_Position=projectionMatrix*mvPosition;\n#include <fog_vertex>\n}',
    fragmentShader: `uniform sampler2D tD; uniform vec2 uSize; uniform float uTime; uniform vec3 uSunDir; uniform vec3 uTint; varying vec3 vWp;
#include <common>
#include <fog_pars_fragment>
uniform sampler2D tNoise;
${NOISE.glsl2('wn')}// the sea surface at three sizes: long swell, chop, ripples; each drifts its own way
// every size is turned to its own angle, or the noise shows its squares
float wv(vec2 p, float t, float near){ vec2 a = mat2(0.86, 0.51, -0.51, 0.86) * p, b = mat2(0.42, -0.91, 0.91, 0.42) * p; float h = wn(p * 0.05 + t * vec2(0.035, 0.02)) * 3.2 + wn(a * vec2(0.1, 0.17) - t * vec2(0.05, 0.07)) * 1.5; h += (wn(b * 0.42 + t * vec2(0.16, -0.11)) * 0.62 + wn(a * 1.15 - t * vec2(0.25, 0.2)) * 0.28 + wn(b * 2.7 + t * vec2(0.5, 0.36)) * 0.17) * near; return h; }
void main(){
  vec2 uv = vWp.xz / uSize; float d = texture2D(tD, uv).r; if (uv.x < 0.0 || uv.y < 0.0 || uv.x > 1.0 || uv.y > 1.0) d = 1.0; if (d < 0.004) discard;
  float dist = distance(cameraPosition, vWp), near = clamp(1.25 - dist / 420.0, 0.0, 1.0), e = 0.35 + dist * 0.004;
  float h0 = wv(vWp.xz, uTime, near), hx = wv(vWp.xz + vec2(e, 0.0), uTime, near), hz = wv(vWp.xz + vec2(0.0, e), uTime, near);
  float gust = smoothstep(0.32, 0.72, wn(vWp.xz * vec2(0.011, 0.02) + uTime * 0.012) * 0.65 + wn(vWp.zx * 0.043 - uTime * 0.02) * 0.35); // where the wind lies on the water: ruffled and dark there, smooth and full of sky between
  float calm = (smoothstep(0.0, 0.25, d) * 0.75 + 0.25) * (0.55 + 0.6 * gust); vec3 n = normalize(vec3((h0 - hx) / e * 0.42 * calm, 1.0, (h0 - hz) / e * 0.42 * calm)); vec3 v = normalize(cameraPosition - vWp);
  float fres = pow(1.0 - max(dot(n, v), 0.0), 3.0);
  vec3 shallow = vec3(0.10, 0.42, 0.42), mid = vec3(0.03, 0.2, 0.3), deep = vec3(0.012, 0.075, 0.16);
  vec3 col = mix(mix(shallow, mid, smoothstep(0.02, 0.3, d)), deep, smoothstep(0.25, 0.95, d)) * uTint;
  col *= 0.86 + 0.28 * clamp(dot(n, uSunDir) * 1.6 - 0.3, 0.0, 1.0) + (h0 - 2.6) * 0.035;
  float cl = smoothstep(0.45, 0.75, wn((vWp.xz + n.xz * 60.0) * 0.016 + 7.0) * 0.7 + wn((vWp.xz + n.xz * 40.0) * 0.05 + 2.0) * 0.3); vec3 sky = mix(vec3(0.4, 0.58, 0.8), vec3(0.8, 0.84, 0.86), cl); // the sky in it, clouds and all
  col = mix(col, sky * uTint, clamp(fres * 0.6 + (1.0 - gust) * (0.05 + 0.09 * cl), 0.0, 0.7)); col *= 1.0 - 0.1 * gust * smoothstep(0.1, 0.4, d);
  float silt = smoothstep(0.16, 0.02, d) * (0.45 + 0.55 * wn(vWp.xz * 0.09 + 11.0)); col = mix(col, vec3(0.3, 0.36, 0.25) * uTint, silt * 0.45); // sand stirred up along the beach
  float sp = max(dot(reflect(-uSunDir, n), v), 0.0); col += vec3(1.0, 0.9, 0.72) * (pow(sp, 260.0) * 0.8 + pow(sp, 40.0) * 0.03);
  { float ws = wn(vWp.xz * vec2(0.55, 1.9) + uTime * vec2(0.22, 0.1)), cap = smoothstep(0.9, 0.99, ws) * smoothstep(0.35, 0.7, wn(vWp.xz * 3.1 - uTime * 0.4)) * smoothstep(0.75, 1.0, gust) * smoothstep(0.3, 0.55, d) * near; col = mix(col, vec3(0.85, 0.92, 0.95) * uTint, cap * 0.32); } // a white cap here and there under the gusts
  // surf: bands of foam running in to the shore and breaking up, and a thin lace of foam at the very edge
  float brk = wn(vWp.xz * 0.35 + uTime * 0.05), run = fract(d * 9.0 + uTime * 0.11 + brk * 0.6);
  float band = smoothstep(0.0, 0.12, run) * smoothstep(0.5, 0.2, run) * smoothstep(0.2, 0.03, d) * smoothstep(0.35, 0.6, wn(vWp.xz * 1.3 - uTime * 0.2) + brk * 0.4);
  float edge = smoothstep(0.035, 0.008, d) * (0.55 + 0.45 * wn(vWp.xz * 2.1 + uTime * 0.3));
  col = mix(col, vec3(0.9, 0.95, 0.97) * (0.75 + 0.25 * uTint), clamp(band * 0.7 + edge, 0.0, 1.0));
  gl_FragColor = vec4(col, mix(0.15, 0.97, smoothstep(0.0, 0.2, d)));
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
}` });
  const water = TR.water = new THREE.Mesh(wg, wm); water.position.set(MAP.W / 2, 0, MAP.H / 2); water.renderOrder = 1; water.receiveShadow = true; scene.add(water);
  // the country goes on beyond the edge of the map: the last heights are carried outward into hills that sink in the haze, and a coast goes on as a coast
  { const off = [6, 12, 18, 26, 34, 44, 56, 70, 86, 104, 126, 152, 184, 224, 274, 336, 412, 510, 640, 900, 1400], ax = (L, st) => { const o = off.slice().reverse().map(v => -v); for (let v = 0; v < L; v += st) o.push(v); o.push(L); for (const v of off) o.push(L + v); return o; }, WX = (hw - 1) * HS, WY = (hh - 1) * HS, xs = ax(WX, 6), ys = ax(WY, 6), pos = [], idx = [], nx = xs.length;
    const Hs = (x, y) => { const u = clamp(x / HS, 0, hw - 1.001), v = clamp(y / HS, 0, hh - 1.001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * hw + i; return (H[k] * (1 - a) + H[k + 1] * a) * (1 - b) + (H[k + hw] * (1 - a) + H[k + hw + 1] * a) * b; };
    const rim = (x, y, ax, r) => { let s = 0, n = 0; for (let q = -3; q <= 3; q++) { const w = 4 - Math.abs(q); s += w * Math.max(-5, ax ? Hs(x, y + q * r / 3) : Hs(x + q * r / 3, y)); n += w; } return s / n; }; // the heights along the edge, smoothed: read cell by cell, the shore ran in teeth
    const hOut = (x, y) => { const cx = clamp(x, 0, WX), cy = clamp(y, 0, WY), d = Math.hypot(x - cx, y - cy); if (d < .01) return Math.max(-3, H[Math.round(cy / HS) * hw + Math.round(cx / HS)]); const wv = (fbm(x / 260 + 3, y / 260 + 8, 2) - .5) * Math.min(150, d * .6), sx = clamp(cx + (x !== cx ? 0 : wv), 0, WX), sy = clamp(cy + (y !== cy ? 0 : wv), 0, WY), soft = Math.min(1, d / 12), e0 = Hs(sx, sy), e = e0 + (rim(sx, sy, x !== cx, 14) - e0) * soft; if (e < .2) return Math.max(-5, e - (.2 - e) * soft * 2); const t = Math.min(1, d / 420), tt = t * t * (3 - 2 * t), fold = (v, L) => { v = Math.abs(v) % (2 * L); return v > L ? 2 * L - v : v; }, q = Math.min(120, d * .9), mx = fold(x + (fbm(x / 60 + 9, y / 60 + 1, 2) - .5) * q, WX), my = fold(y + (fbm(x / 60 + 31, y / 60 + 5, 2) - .5) * q, WY), m = H[Math.round(my / HS) * hw + Math.round(mx / HS)], sh = Math.min(1, d / 40); /* the ranges run on past the edge as in a mirror, bent more and more, till they pass into plain hills */ const c = clamp((e - .2) / 5, 0, 1), full = (e * (1 - sh) + Math.max(2.2, m) * sh) * (1 - tt) + tt * (2.5 + fbm(x / 110, y / 110, 4) * 34 - 7); return e + (full - e) * c * (2 - c); /* low at the shore */ };
    for (const y of ys) for (const x of xs) pos.push(x, hOut(x, y) - .02, y);
    for (let j = 0; j < ys.length - 1; j++) for (let i = 0; i < nx - 1; i++) { if (xs[i] >= 0 && xs[i + 1] <= WX && ys[j] >= 0 && ys[j + 1] <= WY) continue; const q = j * nx + i; idx.push(q, q + nx, q + 1, q + 1, q + nx, q + nx + 1); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); for (let j = 0; j < ys.length; j++) for (let i = 0; i < nx; i++) { const x = xs[i], y = ys[j]; if (x >= 0 && y >= 0 && x <= WX && y <= WY && (x === 0 || y === 0 || x === WX || y === WY)) nrm(Math.round(x / HS), Math.round(y / HS), g.attributes.normal.array, (j * nx + i) * 3); } /* on the very edge the light falls as on the map's own ground */ g.computeBoundingSphere(); const m = TR.beyond = new THREE.Mesh(g, mat); m.receiveShadow = true; m.matrixAutoUpdate = false; m.renderOrder = -900; scene.add(m); }
  // and under it all, the deep
  const eg = new THREE.PlaneGeometry(MAP.W + 6000, MAP.H + 6000); eg.rotateX(-Math.PI / 2); const em = new THREE.Mesh(eg, new THREE.MeshLambertMaterial({ color: 0x1a2a33 })); em.position.set(MAP.W / 2, -11, MAP.H / 2); scene.add(em);
}
const POL_R = 16; // how deep the coloured wash runs inside a frontier (map units)
// frontier lines and faint realm tint. `colors` = Uint8Array(NP*3)
function paintPolitics(colors) {
  const g = W.grid, n = g.length, d = TR.polData, Wd = MAP.W, NP = W.P.length, ow = G.prov.map((s, p) => landKnown(p) ? landOwner(p) : null); // each land as it was last seen; no frontiers in the unknown
  for (let i = 0, j = 0; i < n; i++, j += 4) { const id = g[i]; if (id >= 0xFFF0 || ow[id] === null) { d[j + 3] = 0; continue; } const k = id * 3; d[j] = colors[k]; d[j + 1] = colors[k + 1]; d[j + 2] = colors[k + 2]; d[j + 3] = 48; }
  // how far each point lies from the frontier, inward, up to POL_R steps: kept in the alpha channel (255 on the frontier itself, 52 at the end of the wash)
  const beside = (i, s) => s === 0 ? (i % Wd === Wd - 1 ? -1 : i + 1) : s === 1 ? (i % Wd ? i - 1 : -1) : s === 2 ? i + Wd : i - Wd; // the last point of a row has no neighbour in the next: the west edge once bordered on the east one, and a false frontier showed there
  const Q = TR.polQ || (TR.polQ = new Int32Array(n)), D = TR.polD || (TR.polD = new Uint8Array(n)); let qh = 0, qt = 0; D.fill(255);
  for (let p = 0; p < NP; p++) { const bl = W.border[p], o = ow[p]; if (o === null) continue; for (let q = 0; q < bl.length; q++) { const i = bl[q]; for (let s = 0; s < 4; s++) { const nb = beside(i, s); if (nb < 0 || nb >= n) continue; const id = g[nb]; if (id !== p && id < 0xFFF0 && ow[id] !== null && ow[id] !== o) { if (D[i]) { D[i] = 0; Q[qt++] = i; } break; } } } }
  while (qh < qt) { const i = Q[qh++], dd = D[i]; d[i * 4 + 3] = Math.round(255 - dd * 203 / POL_R); if (dd >= POL_R) continue; const o = ow[g[i]], ns = dd & 1 ? 8 : 4; for (let s = 0; s < ns; s++) { let nb = beside(i, s < 4 ? s : (s - 4) >> 1); if (s > 3 && nb >= 0 && nb < n) nb = beside(nb, 2 + (s & 1)); if (nb < 0 || nb >= n || D[nb] !== 255) continue; /* every other step goes cornerwise too, so that the hem is as wide aslant as it is straight */ const id = g[nb]; if (id >= 0xFFF0 || ow[id] !== o) continue; D[nb] = dd + 1; Q[qt++] = nb; } }
  TR.pol.needsUpdate = true;
}
// movement range (R), selected district outline (G) and the ground held by the enemy armies in sight (B), per pathfinding cell
function paintReach(cells, selProv) {
  const d = TR.reachData; d.fill(0);
  if (cells) { const cw = MV.cw, ch = MV.ch, m = new Uint8Array(cw * ch); for (const c of cells) m[c] = 1; for (let y = 1; y < ch - 1; y++) for (let x = 1; x < cw - 1; x++) { const c = y * cw + x; d[c * 4] = (m[c] * 4 + (m[c - 1] + m[c + 1] + m[c - cw] + m[c + cw]) * 2 + m[c - cw - 1] + m[c - cw + 1] + m[c + cw - 1] + m[c + cw + 1]) * 255 / 16; }  for (let c = 0; c < cw * ch; c++) d[c * 4 + 3] = 255 - d[c * 4]; }
  if (cells) { const a = V.army && G.armies[V.army]; if (a) for (const id in G.armies) { const b = G.armies[id]; if (b === a || !atWar(b.f, a.f) || !placeSeen(b.x, b.y)) continue; const R = ZOC + 4, x0 = Math.max(0, Math.floor((b.x - R) / CS)), x1 = Math.min(MV.cw - 1, Math.floor((b.x + R) / CS)), y0 = Math.max(0, Math.floor((b.y - R) / CS)), y1 = Math.min(MV.ch - 1, Math.floor((b.y + R) / CS)); for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { const c = y * MV.cw + x, v = 255 * clamp((R - Math.hypot(cellX(c) - b.x, cellY(c) - b.y)) / 8, 0, 1); if (v > d[c * 4 + 2]) d[c * 4 + 2] = v; } } }
  if (selProv != null) { const cp = MV.cprov; for (let c = 0; c < cp.length; c++) if (cp[c] === selProv) d[c * 4 + 1] = 255; }
  TR.reach.needsUpdate = true;
}
// the land goes first and nearest first: what lies behind a ridge is then never shaded at all
function landOrder() { const c = GFX.cam.position, L = TR.chunks; for (const m of L) m.userData.d = (m.userData.c[0] - c.x) * (m.userData.c[0] - c.x) + (m.userData.c[1] - c.z) * (m.userData.c[1] - c.z); if (!TR.ord) TR.ord = L.slice(); TR.ord.sort((a, b) => a.userData.d - b.userData.d); for (let i = 0; i < TR.ord.length; i++) TR.ord[i].renderOrder = i - 1000; }
