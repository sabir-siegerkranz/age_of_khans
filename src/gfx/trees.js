'use strict';
// ===================== TREES: crowns of leaf masses, two levels of detail, seasons in the shader =====================
// Every kind has close-up shapes (several variants) and one cheap far shape. The far shapes fill the whole map in
// coarse cells; the close-up ones live in a small pool that follows the camera. Each shader drops its own trees
// on the other side of one shared circle round the view, so a tree is always drawn exactly once.
const TREE_KINDS = ['conifer', 'broad', 'poplar', 'bush'], TREE_DECID = { conifer: 0, broad: 1, poplar: 1, bush: 1 };
function treeGeos() {
  let hs = 9173; const R = () => (hs = (hs * 16807) % 2147483647) / 2147483647;
  const T = () => ({ p: [], n: [], c: [], l: [] });
  const done = t => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(t.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(t.n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(t.c, 3)); g.setAttribute('leaf', new THREE.Float32BufferAttribute(t.l, 1)); g.computeBoundingSphere(); return g; };
  const vert = (t, v, leaf) => { const l = Math.hypot(v[3], v[4], v[5]) || 1; t.p.push(v[0], v[1], v[2]); t.n.push(v[3] / l, v[4] / l, v[5] / l); t.c.push(v[6], v[7], v[8]); t.l.push(leaf); };
  // one triangle, wound so that it faces the way its corners' normals point
  const tri = (t, a, b, c, leaf) => {
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = c[0] - a[0], vy = c[1] - a[1], vz = c[2] - a[2], nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    if (nx * nx + ny * ny + nz * nz < 1e-12) return; const d = nx * (a[3] + b[3] + c[3]) + ny * (a[4] + b[4] + c[4]) + nz * (a[5] + b[5] + c[5]);
    vert(t, a, leaf); if (d >= 0) { vert(t, b, leaf); vert(t, c, leaf); } else { vert(t, c, leaf); vert(t, b, leaf); }
  };
  // a closed band of nu x nv patches; f(iu, iv) gives a corner [x,y,z, nx,ny,nz, r,g,b]
  const grid = (t, nu, nv, f, leaf) => { const g = []; for (let j = 0; j <= nv; j++) { const row = []; for (let i = 0; i < nu; i++) row.push(f(i, j)); g.push(row); } for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = g[j][i], b = g[j][(i + 1) % nu], c = g[j + 1][(i + 1) % nu], d = g[j + 1][i]; tri(t, a, b, c, leaf); tri(t, a, c, d, leaf); } };
  // a mass of foliage: a lumpy dome lit as part of the whole crown (cc = crown centre), darker below and inside
  const lump = (t, c, r, col, cc, nu, nv, rough) => {
    const L = lin(col), jit = []; for (let i = 0; i < (nu + 1) * (nv + 2); i++) jit.push(R()); rough = rough == null ? .4 : rough;
    grid(t, nu, nv, (i, j) => {
      const el = -1.05 + j / nv * (1.5708 + 1.05), th = (i + (j % 2) * .5) / nu * 6.2832, top = j === nv, ce = Math.cos(el), dx = ce * Math.cos(th), dy = Math.sin(el), dz = ce * Math.sin(th);
      const k = (j === 0 ? .62 : 1) * (1 + ((top ? jit[0] : jit[j * nu + i]) - .5) * rough), x = c[0] + dx * r[0] * k, y = c[1] + dy * r[1] * k, z = c[2] + dz * r[2] * k;
      let ox = x - cc[0], oy = y - cc[1], oz = z - cc[2]; const ol = Math.hypot(ox, oy, oz) || 1; ox /= ol; oy /= ol; oz /= ol;
      const sh = (.5 + .62 * clamp(dy * .5 + .5 + (y - cc[1]) * .1, 0, 1)) * (.9 + jit[(j * nu + i + 7) % jit.length] * .2);
      return [x, y, z, dx * .5 + ox * .5, dy * .5 + oy * .5 + .22, dz * .5 + oz * .5, L[0] * sh, L[1] * sh * (.97 + jit[(j + i) % jit.length] * .06), L[2] * sh];
    }, 1);
  };
  // a limb through points [x, y, z, radius]
  const limb = (t, pts, col, n) => {
    const L = lin(col), last = pts[pts.length - 1];
    grid(t, n, pts.length - 1, (i, j) => { const q = pts[j], a = i / n * 6.2832, cx = Math.cos(a), sz = Math.sin(a), sh = .78 + .3 * (i % 2) + j * .04; return [q[0] + cx * q[3], q[1], q[2] + sz * q[3], cx, .12, sz, L[0] * sh, L[1] * sh, L[2] * sh]; }, 0);
    for (let i = 0; i < n; i++) { const a = i / n * 6.2832, b = (i + 1) / n * 6.2832; tri(t, [last[0] + Math.cos(a) * last[3], last[1], last[2] + Math.sin(a) * last[3], 0, 1, 0, L[0], L[1], L[2]], [last[0] + Math.cos(b) * last[3], last[1], last[2] + Math.sin(b) * last[3], 0, 1, 0, L[0], L[1], L[2]], [last[0], last[1], last[2], 0, 1, 0, L[0], L[1], L[2]], 0); }
  };
  // one whorl of a fir: a drooping skirt with a ragged edge
  const skirt = (t, y0, y1, r, col, nu, cc) => {
    const L = lin(col), jit = []; for (let i = 0; i < nu; i++) jit.push(R());
    grid(t, nu, 2, (i, j) => {
      const a = (i + jit[i] * .5) / nu * 6.2832, k = j === 2 ? .1 : j === 1 ? .62 : (i % 2 ? 1.08 : .8) * (.92 + jit[(i + 3) % nu] * .16), y = j === 2 ? y1 : j === 1 ? y0 + (y1 - y0) * .42 : y0 - (i % 2 ? .16 : 0) * r, cx = Math.cos(a), sz = Math.sin(a), sh = j === 0 ? 1.12 : j === 1 ? .78 : .92;
      return [cx * r * k, y, sz * r * k, cx * .75, .66, sz * .75, L[0] * sh, L[1] * sh, L[2] * sh];
    }, 1);
  };
  const bark = [.36, .27, .19], barkL = [.5, .44, .36], barkD = [.27, .2, .15];
  const G = { conifer: [], broad: [], poplar: [], bush: [] }, LO = {};
  // ---- broadleaf: plane tree, elm, mulberry
  const broad = (hT, rC, hC, n, col, col2, tr, spread) => {
    const t = T(), cc = [0, hT + hC * .45, 0], lean = (R() - .5) * .3;
    limb(t, [[0, -.1, 0, tr * 1.5], [lean * .2, .35, 0, tr * 1.05], [lean * .6, hT * .7, lean * .2, tr * .9], [lean, hT + hC * .3, lean * .3, tr * .6]], bark, 6);
    const tops = [];
    for (let i = 0; i < n; i++) { const a = i / n * 6.2832 + R() * .5, d = rC * spread * (.5 + R() * .22), y = hT + hC * (.2 + R() * .25), r = rC * (.5 + R() * .16); tops.push([Math.cos(a) * d, y, Math.sin(a) * d, r]); }
    for (let i = 0; i < Math.min(3, n); i++) { const q = tops[i * 2 % n]; limb(t, [[lean * .6, hT * .68, lean * .2, tr * .5], [q[0] * .55, hT + (q[1] - hT) * .5, q[2] * .55, tr * .34], [q[0] * .9, q[1], q[2] * .9, tr * .16]], bark, 4); }
    for (const q of tops) lump(t, [q[0], q[1], q[2]], [q[3], q[3] * .8, q[3]], R() < .5 ? col : col2, cc, 7, 3);
    lump(t, [lean, hT + hC * .5, lean * .3], [rC * .68, hC * .44, rC * .68], col, cc, 7, 3); lump(t, [lean + rC * .18, hT + hC * .78, -rC * .12], [rC * .46, hC * .3, rC * .46], col2, cc, 7, 3);
    return done(t);
  };
  G.broad.push(broad(1.7, 2.2, 3.3, 5, [.25, .44, .19], [.31, .5, .21], .27, 1));
  G.broad.push(broad(2.1, 1.75, 3.6, 4, [.22, .4, .19], [.27, .45, .2], .24, .9));
  G.broad.push(broad(1.15, 2.05, 2.5, 5, [.31, .49, .2], [.37, .54, .23], .22, 1.08));
  { const t = T(), cc = [0, 3, 0]; limb(t, [[0, -.1, 0, .34], [.1, 2.2, 0, .2]], bark, 3); lump(t, [-.5, 2.6, .3], [1.45, 1.25, 1.45], [.25, .44, .19], cc, 5, 2); lump(t, [.75, 3, -.35], [1.3, 1.15, 1.3], [.3, .49, .21], cc, 5, 2); lump(t, [.1, 3.9, .1], [1.15, 1, 1.15], [.29, .48, .2], cc, 5, 2); LO.broad = done(t); }
  // ---- poplar and cypress
  { const t = T(), cc = [0, 3.4, 0]; limb(t, [[0, -.1, 0, .3], [0, .3, 0, .2], [0, 1.3, 0, .15]], barkL, 5); for (let i = 0; i < 6; i++) { const y = 1.15 + i * .92, r = [.62, .74, .72, .62, .48, .3][i]; lump(t, [(R() - .5) * .16, y, (R() - .5) * .16], [r, .8, r], i % 2 ? [.3, .48, .2] : [.26, .44, .2], cc, 6, 3, .34); } G.poplar.push(done(t)); }
  { const t = T(), cc = [0, 3, 0]; limb(t, [[0, -.1, 0, .22], [0, .5, 0, .15]], barkD, 5); lump(t, [0, 1.5, 0], [.66, 1.5, .66], [.12, .26, .17], cc, 7, 3, .22); lump(t, [0, 3.2, 0], [.56, 1.9, .56], [.13, .28, .18], cc, 7, 3, .2); lump(t, [0, 4.9, 0], [.34, 1.5, .34], [.15, .3, .19], cc, 6, 3, .16); G.poplar.push(done(t)); }
  { const t = T(), cc = [0, 3.2, 0]; limb(t, [[0, -.1, 0, .26], [0, 1.2, 0, .15]], barkL, 4); lump(t, [0, 2, 0], [.72, 1.3, .72], [.26, .44, .2], cc, 6, 2, .3); lump(t, [0, 4.1, 0], [.56, 1.7, .56], [.3, .48, .2], cc, 6, 2, .3); LO.poplar = done(t); }
  // ---- fir and pine
  { const t = T(); limb(t, [[0, -.1, 0, .3], [0, .5, 0, .2], [0, 5.2, 0, .05]], barkD, 5); const N = 6; for (let i = 0; i < N; i++) { const k = i / (N - 1), y0 = .75 + k * 3.9; skirt(t, y0, y0 + 1.5 - k * .35, 1.95 - k * 1.45, i % 2 ? [.13, .3, .19] : [.16, .34, .21], 9, [0, 3, 0]); } G.conifer.push(done(t)); }
  { const t = T(); limb(t, [[0, -.1, 0, .26], [0, .4, 0, .17], [0, 4.2, 0, .05]], barkD, 5); const N = 5; for (let i = 0; i < N; i++) { const k = i / (N - 1), y0 = .6 + k * 3.1; skirt(t, y0, y0 + 1.3 - k * .3, 1.5 - k * 1.05, i % 2 ? [.15, .32, .2] : [.18, .37, .22], 8, [0, 2.6, 0]); } G.conifer.push(done(t)); }
  { const t = T(), cc = [0, 4.3, 0]; limb(t, [[0, -.1, 0, .32], [.05, .5, 0, .22], [.25, 2.4, .1, .17], [.2, 3.9, .15, .12]], [.5, .3, .2], 6); for (const q of [[.9, 3.7, .2, 0], [-.8, 3.9, -.5, 0], [.1, 3.8, .95, 0]]) limb(t, [[.22, 3.1, .12, .09], [q[0] * .6, q[1] - .1, q[2] * .6, .05]], [.5, .3, .2], 4); lump(t, [.95, 4, .2], [1.15, .62, 1.05], [.16, .34, .2], cc, 7, 3); lump(t, [-.85, 4.2, -.5], [1.1, .6, 1], [.14, .31, .2], cc, 7, 3); lump(t, [.1, 4.1, 1], [1, .56, .95], [.17, .36, .22], cc, 7, 3); lump(t, [.15, 4.7, .1], [1.05, .62, 1.05], [.19, .38, .22], cc, 7, 3); G.conifer.push(done(t)); }
  { const t = T(); limb(t, [[0, -.1, 0, .28], [0, 1.2, 0, .16]], barkD, 3); for (let i = 0; i < 3; i++) skirt(t, .8 + i * 1.55, 2.9 + i * 1.5 - i * .3, 1.85 - i * .6, i % 2 ? [.13, .3, .19] : [.16, .34, .21], 5, [0, 3, 0]); LO.conifer = done(t); }
  // ---- shrubs
  { const t = T(), cc = [0, .3, 0]; lump(t, [0, .45, 0], [1, .85, 1], [.34, .42, .22], cc, 7, 3); lump(t, [.8, .35, .4], [.7, .62, .7], [.4, .46, .25], cc, 6, 3); lump(t, [-.55, .3, -.6], [.6, .5, .6], [.3, .4, .22], cc, 6, 2); G.bush.push(done(t)); }
  { const t = T(), cc = [0, .2, 0]; lump(t, [0, .35, 0], [1.15, .6, .95], [.42, .45, .26], cc, 7, 2); lump(t, [.7, .25, -.5], [.6, .45, .6], [.36, .42, .24], cc, 6, 2); for (let i = 0; i < 3; i++) limb(t, [[-.3 + i * .3, .2, .1, .04], [-.6 + i * .6, 1.15, .2 - i * .15, .015]], bark, 3); G.bush.push(done(t)); }
  { const t = T(), cc = [0, .3, 0]; lump(t, [0, .42, 0], [1, .8, 1], [.36, .43, .23], cc, 6, 2); lump(t, [.75, .32, .4], [.68, .58, .68], [.4, .46, .25], cc, 5, 2); LO.bush = done(t); }
  // from high above a tree is a few dots: one small mass each
  const FAR = {}; { let t = T(); lump(t, [0, 3, 0], [1.9, 1.9, 1.9], [.27, .46, .2], [0, 2.4, 0], 5, 2); FAR.broad = done(t); t = T(); lump(t, [0, 3.2, 0], [.75, 3.1, .75], [.28, .46, .2], [0, 3, 0], 5, 2, .25); FAR.poplar = done(t); t = T(); skirt(t, .5, 5.6, 1.8, [.14, .32, .2], 5, [0, 3, 0]); FAR.conifer = done(t); t = T(); lump(t, [0, .4, 0], [1.1, .8, 1.1], [.37, .44, .24], [0, .3, 0], 5, 1); FAR.bush = done(t); }
  return { hi: G, lo: LO, far: FAR };
}
// the tree material: wind, leaf dapple, autumn and winter, and the shared circle that splits near from far shapes
function treeMaterial(kind, hi) {
  const U = PR.treeU || (PR.treeU = { uT: { value: 0 }, uFocus: { value: new THREE.Vector2(-9999, -9999) }, uR: { value: 0 }, uAut: { value: 0 }, uSnow: { value: 0 }, uSpr: { value: 0 } });
  const dec = TREE_DECID[kind], m = new THREE.MeshLambertMaterial({ vertexColors: true, side: dec ? THREE.DoubleSide : THREE.FrontSide });
  const cull = 'if (' + (hi ? 'tDf > uR' : 'tDf <= uR') + ') gl_Position = vec4(2., 2., 2., 1.);';
  const head = 'attribute float leaf; uniform float uT, uR; uniform vec2 uFocus; varying float vLeaf, vNy, vSeed; varying vec3 vLp;\n';
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = head + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vec3 tIp = vec3(instanceMatrix[3]); float tDf = distance(tIp.xz, uFocus); vLeaf = leaf; vLp = position; vSeed = fract(tIp.x * .37 + tIp.z * .71); vNy = normalize(mat3(instanceMatrix) * normal).y;\n float tW = leaf * position.y * .016; transformed.x += sin(uT * 1.3 + tIp.x * .9 + position.y * .7) * tW; transformed.z += cos(uT * 1.05 + tIp.z * .8 + position.y * .6) * tW;')
      .replace('#include <project_vertex>', '#include <project_vertex>\n ' + cull);
    sh.fragmentShader = 'uniform float uAut, uSnow, uSpr; varying float vLeaf, vNy, vSeed; varying vec3 vLp;\n float tH(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }\n float tN(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(mix(tH(i), tH(i + vec3(1, 0, 0)), f.x), mix(tH(i + vec3(0, 1, 0)), tH(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(tH(i + vec3(0, 0, 1)), tH(i + vec3(1, 0, 1)), f.x), mix(tH(i + vec3(0, 1, 1)), tH(i + vec3(1, 1, 1)), f.x), f.y), f.z); }\n' + sh.fragmentShader
      .replace('#include <color_fragment>', '#include <color_fragment>\n { vec3 lc = diffuseColor.rgb; float dn = tN(vLp * 5.5 + vSeed * 31.), dn2 = tN(vLp * 13. + vSeed * 17.);\n' +
        (dec ? '  float turn = step(.14, fract(vSeed * 3.17)) * uAut * vLeaf; vec3 au = mix(vec3(.62, .36, .04), vec3(.42, .09, .03), smoothstep(.35, .9, fract(vSeed * 7.31) + (dn - .5) * .5)); lc = mix(lc, au * (.55 + dot(lc, vec3(2.2))), turn);\n  float blo = uSpr * vLeaf * step(fract(vSeed * 5.13), ' + (kind === 'broad' ? '.17' : '0.') + ') * smoothstep(.42, .56, tN(vLp * 8. + vSeed * 7.) * .6 + dn2 * .4); lc = mix(lc, mix(vec3(.86, .5, .56), vec3(.88, .8, .78), step(.5, fract(vSeed * 11.7))) * (.7 + dn * .5), blo);\n  float bare = uSnow * vLeaf; if (bare > .5 && dn2 * .6 + dn * .4 < .5) discard; lc = mix(lc, vec3(.13, .1, .085) * (.7 + dn), bare);\n' : '') +
        '  if (vLeaf < .5) { float bk = tN(vec3(vLp.x * 16., vLp.y * 2.2, vLp.z * 16.) + vSeed * 5.), bk2 = tN(vec3(vLp.x * 5., vLp.y * 9., vLp.z * 5.)); lc *= .62 + .62 * bk + .22 * bk2; } else { float lf = tN(vLp * 26. + vSeed * 9.); lc *= .86 + .3 * lf; lc += vec3(.05, .07, .01) * smoothstep(.72, .95, lf) * (1. - uSnow); }\n  lc *= 1. + (dn * .65 + dn2 * .35 - .5) * .62 * vLeaf; lc = mix(lc, vec3(.8, .84, .9), uSnow * smoothstep(' + (dec ? '.2, .7' : '.5, .85') + ', vNy + (dn - .5) * .5) * (vLeaf * ' + (dec ? '.55' : '.7') + ' + .1)); diffuseColor.rgb = lc; }');
  };
  m.customProgramCacheKey = () => 'tree' + kind + (hi ? 1 : 0);
  const d = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking });
  d.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.vertexShader = 'uniform float uR; uniform vec2 uFocus;\n' + sh.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n float tDf = distance(vec3(instanceMatrix[3]).xz, uFocus); ' + cull); };
  d.customProgramCacheKey = () => 'treed' + (hi ? 1 : 0);
  m.userData.depth = d; return m;
}
const TREE_CAP = 1700, TREE_PAD = 46, TREE_B = 64;
// far shapes for the whole map and the pool of close-up ones; cells: 'kind|gx|gz' -> [x, y, z, scale, turn, tint, ...]
function buildTrees(scene, cells) {
  const geos = treeGeos(), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Pv = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), col = new THREE.Color();
  const all = PR.treeAll = [], bk = PR.treeBk = new Map(); let total = 0; PR.treeHi = []; PR.treeLo = [];
  for (const t of TREE_KINDS) PR.mats[t] = treeMaterial(t, 0);
  for (const k in cells) {
    const a = cells[k], n = a.length / 6, type = k.split('|')[0], ti = TREE_KINDS.indexOf(type), im = new THREE.InstancedMesh(geos.lo[type], PR.mats[type], n), nv = geos.hi[type].length;
    for (let i = 0; i < n; i++) {
      const o = i * 6, id = all.length / 8, v = ((a[o] * 7.3 + a[o + 2] * 3.1) | 0) % nv, dark = type === 'poplar' && v === 1 ? .55 : 1, sy = a[o + 3] * (.9 + (i % 5) * .05);
      Pv.set(a[o], a[o + 1], a[o + 2]); Q.setFromAxisAngle(up, a[o + 4]); S.set(a[o + 3], sy, a[o + 3]); M.compose(Pv, Q, S); im.setMatrixAt(i, M); col.setRGB(a[o + 5] * dark, a[o + 5] * (.94 + (i % 3) * .04) * dark, a[o + 5] * .92 * dark); im.setColorAt(i, col);
      all.push(a[o], a[o + 1], a[o + 2], a[o + 3], sy, a[o + 4], a[o + 5] * (.94 + (i % 3) * .04), ti * 8 + v);
      const b = ((a[o] / TREE_B) | 0) + ((a[o + 2] / TREE_B) | 0) * 1000; let L = bk.get(b); if (!L) bk.set(b, L = []); L.push(id);
    }
    im.instanceMatrix.needsUpdate = true; im.castShadow = true; im.customDepthMaterial = PR.mats[type].userData.depth; im.computeBoundingSphere(); im.matrixAutoUpdate = false; im.userData.tree = 1; im.userData.g = [geos.lo[type], geos.far[type]]; scene.add(im); PR.treeLo.push(im); total += n;
  }
  if (GFX.q > 0) for (let ti = 0; ti < TREE_KINDS.length; ti++) { const t = TREE_KINDS[ti], mat = PR.mats[t + 'Hi'] = treeMaterial(t, 1); geos.hi[t].forEach((g, v) => { const im = new THREE.InstancedMesh(g, mat, TREE_CAP); im.count = 0; im.castShadow = true; im.customDepthMaterial = mat.userData.depth; im.frustumCulled = false; im.matrixAutoUpdate = false; im.visible = false; im.userData.tree = 1; im.userData.key = ti * 8 + v; im.setColorAt(0, col.setRGB(1, 1, 1)); scene.add(im); PR.treeHi.push(im); }); }
  PR.trees = total; PR.treeFill = null;
}
// each frame: move the shared circle with the view; refill the close-up pool when the view has left what it holds
function treesUpdate(now) {
  const U = PR.treeU; if (!U) return; U.uT.value = GFX.anim ? now / 1000 : 0;
  const far = V.dist > 470 ? 1 : 0; if (far !== PR.treeFar) { PR.treeFar = far; for (const im of PR.treeLo) im.geometry = im.userData.g[far]; }
  const on = PR.treeHi.length > 0 && V.dist < 135, want = on ? Math.min(V.dist * 1.15 + 32, 160) : 0; for (const im of PR.treeHi) im.visible = on;
  if (!on) { U.uR.value = 0; return; } let F = PR.treeFill;
  if (!F || Math.hypot(V.tx - F.x, V.tz - F.z) > 18 || Math.abs(want - F.want) > 12) {
    const all = PR.treeAll, bk = PR.treeBk, M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Pv = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), col = new THREE.Color(); let R = want, ids;
    for (let pass = 0; pass < 5; pass++) { // a dense forest gets a smaller circle rather than a slower frame
      const RR = R + TREE_PAD, x0 = Math.max(0, ((V.tx - RR) / TREE_B) | 0), x1 = ((V.tx + RR) / TREE_B) | 0, z0 = Math.max(0, ((V.tz - RR) / TREE_B) | 0), z1 = ((V.tz + RR) / TREE_B) | 0; ids = [];
      for (let bz = z0; bz <= z1; bz++) for (let bx = x0; bx <= x1; bx++) { const L = bk.get(bx + bz * 1000); if (L) for (const id of L) { const o = id * 8; if ((all[o] - V.tx) * (all[o] - V.tx) + (all[o + 2] - V.tz) * (all[o + 2] - V.tz) < RR * RR) ids.push(id); } }
      if (ids.length <= TREE_CAP || R < 40) break; R *= .78;
    }
    const by = {}; for (const im of PR.treeHi) { by[im.userData.key] = im; im.count = 0; }
    for (const id of ids) { const o = id * 8, im = by[all[o + 7]]; if (!im || im.count >= TREE_CAP) continue; const i = im.count++, dark = all[o + 7] === 17 ? .55 : 1; Pv.set(all[o], all[o + 1], all[o + 2]); Q.setFromAxisAngle(up, all[o + 5]); S.set(all[o + 3], all[o + 4], all[o + 3]); M.compose(Pv, Q, S); im.setMatrixAt(i, M); col.setRGB(all[o + 6] * dark, all[o + 6] * dark, all[o + 6] * .92 * dark); im.setColorAt(i, col); }
    for (const im of PR.treeHi) { im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; }
    F = PR.treeFill = { x: V.tx, z: V.tz, want, R: ids.length > TREE_CAP ? 0 : R + TREE_PAD };
  }
  U.uFocus.value.set(V.tx, V.tz); U.uR.value = Math.max(0, Math.min(want, F.R - Math.hypot(V.tx - F.x, V.tz - F.z) - 1));
}
function treesSeason(s) { const U = PR.treeU; if (U) { U.uAut.value = s === 2 ? 1 : 0; U.uSnow.value = s === 3 ? 1 : 0; U.uSpr.value = s === 0 ? 1 : 0; } }
