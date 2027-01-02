'use strict';
// ===================== TREES: crowns of leaf masses, two levels of detail, seasons in the shader =====================
// Every kind has close-up shapes (several variants) and one cheap far shape. The far shapes fill the whole map in
// coarse cells; the close-up ones live in a small pool that follows the camera. Each shader drops its own trees
// on the other side of one shared circle round the view, so a tree is always drawn exactly once.
const TREE_KINDS = ['conifer', 'broad', 'poplar', 'bush'], TREE_DECID = { conifer: 0, broad: 1, poplar: 1, bush: 1 };
function treeGeos() {
  let hs = 9173; const R = () => (hs = (hs * 16807) % 2147483647) / 2147483647;
  const T = () => ({ p: [], n: [], c: [], l: [], u: [] });
  const done = t => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(t.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(t.n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(t.c, 3)); g.setAttribute('leaf', new THREE.Float32BufferAttribute(t.l, 1)); g.setAttribute('cuv', new THREE.Float32BufferAttribute(t.u, 2)); g.computeBoundingSphere(); return g; };
  const vert = (t, v, leaf) => { const l = Math.hypot(v[3], v[4], v[5]) || 1; t.p.push(v[0], v[1], v[2]); t.n.push(v[3] / l, v[4] / l, v[5] / l); t.c.push(v[6], v[7], v[8]); t.l.push(leaf); t.u.push(v[9] == null ? -1 : v[9], v[10] == null ? -1 : v[10]); };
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
  // a spray of foliage: a square card bearing the leaf mask, set on the skin of the crown, lit as part of the whole crown; at = its middle, o = outward, kind 0 leaves, 1 needles
  const card = (t, at, o, size, col, cc, kind, droop) => {
    const L = lin(col), ol = Math.hypot(o[0], o[1], o[2]) || 1, O = [o[0] / ol, o[1] / ol, o[2] / ol], tw = R() * 6.283, tilt = (R() - .5) * 1.1; let ax = [-O[2], 0, O[0]]; const al = Math.hypot(ax[0], ax[2]) || 1; ax = al < .05 ? [1, 0, 0] : [ax[0] / al, 0, ax[2] / al];
    let up = [O[1] * ax[2] - O[2] * ax[1], O[2] * ax[0] - O[0] * ax[2], O[0] * ax[1] - O[1] * ax[0]]; const ct = Math.cos(tilt), st = Math.sin(tilt); up = up.map((v, i) => v * ct + O[i] * (st + (droop || 0))); const cw = Math.cos(kind ? (tw - 3.14) * .12 : tw), sw = Math.sin(kind ? (tw - 3.14) * .12 : tw), A = ax.map((v, i) => v * cw + up[i] * sw), B = up.map((v, i) => v * cw - ax[i] * sw);
    let nx = at[0] - cc[0], ny = at[1] - cc[1] + .5, nz = at[2] - cc[2]; const nl = Math.hypot(nx, ny, nz) || 1; nx /= nl; ny /= nl; nz /= nl; const sh = (.62 + .5 * clamp(.5 + (at[1] - cc[1]) * .2, 0, 1)) * (.86 + R() * .3), hs2 = size / 2, u0 = kind ? .5 : 0;
    const V = (a, b, u, v) => [at[0] + A[0] * a + B[0] * b, at[1] + A[1] * a + B[1] * b, at[2] + A[2] * a + B[2] * b, nx, ny, nz, L[0] * sh, L[1] * sh, L[2] * sh, u0 + u * .5, v]; const q = [V(-hs2, -hs2, 0, 0), V(hs2, -hs2, 1, 0), V(hs2, hs2, 1, 1), V(-hs2, hs2, 0, 1)];
    for (const k of [0, 1, 2, 0, 2, 3]) vert(t, q[k], 1);
  };
  // a mass of leaves: a dark core with sprays standing out all over it
  const leafy = (t, c, r, col, cc, n, size) => { lump(t, c, [r[0] * .64, r[1] * .64, r[2] * .64], shade(col, .66), cc, 5, 2, .7); for (let i = 0; i < n; i++) { const y = 1 - (i + .5) / n * 1.74, q = Math.sqrt(Math.max(0, 1 - y * y)), a = i * 2.4 + R(), o = [Math.cos(a) * q, y, Math.sin(a) * q]; card(t, [c[0] + o[0] * r[0] * .88, c[1] + o[1] * r[1] * .88, c[2] + o[2] * r[2] * .88], [o[0] / r[0], o[1] / r[1], o[2] / r[2]], size * (.85 + R() * .35), R() < .5 ? col : shade(col, 1.14), cc, 0); } };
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
  // a fir bough: a long spray from the trunk outward, folded along its stem, sinking under its own weight and lifting at the tip; dark by the trunk, fresh at the end
  const bough = (t, a, y, len, w, sag, col) => {
    const L = lin(col), ca = Math.cos(a), sa = Math.sin(a), br = .85 + R() * .3, P = (s, e) => { const d = len * s, sh = (.42 + .78 * s) * br, yy = y + len * (.1 * s - sag * s * s + .16 * s * s * s) - Math.abs(e) * w * .3; return [ca * d - sa * e * w, yy, sa * d + ca * e * w, ca * .55 - sa * e * .5, .8, sa * .55 + ca * e * .5, L[0] * sh, L[1] * sh, L[2] * sh, .75 + e * .49, .98 - .96 * s]; };
    for (let j = 0; j < 2; j++) for (const e of [-1, 0]) { const q = [P(j * .55, e), P(j * .55, e + 1), P(j ? 1 : .55, e + 1), P(j ? 1 : .55, e)]; for (const k of [0, 1, 2, 0, 2, 3]) vert(t, q[k], 1); }
  };
  const fir = (H, y0, r0, N, tr, c1, c2) => {
    const t = T(); limb(t, [[0, -.1, 0, tr * 1.3], [0, .5, 0, tr], [0, H, 0, .03]], barkD, 5);
    for (let i = 0; i < N; i++) { const k = i / (N - 1), y = y0 + Math.pow(k, .92) * (H - y0 - .45), rr = r0 * (1 - k * .84) * (.92 + R() * .16), nb = Math.round(9 - k * 4), cl = i % 2 ? c1 : c2;
      if (k < .9) skirt(t, y - .12, y + (H - y0) / N * 1.5, rr * .46, shade(cl, .42), 5, [0, 3, 0]);
      for (let b = 0; b < nb; b++) bough(t, b / nb * 6.283 + i * 2.4 + (R() - .5) * .3, y + (R() - .5) * .2, rr * (.86 + R() * .28), rr * .3 + .1, .42 - k * .3, cl); }
    for (let b = 0; b < 3; b++) card(t, [0, H - .1, 0], [Math.cos(b * 2.1), .05, Math.sin(b * 2.1)], .6, c2, [0, 2.4, 0], 1, 0);
    return done(t);
  };
  const bark = [.31, .275, .235], barkL = [.5, .455, .39], barkD = [.25, .21, .18];
  const G = { conifer: [], broad: [], poplar: [], bush: [] }, LO = {};
  // ---- broadleaf: plane tree, elm, mulberry
  const broad = (hT, rC, hC, n, col, col2, tr, spread) => {
    const t = T(), cc = [0, hT + hC * .45, 0], lean = (R() - .5) * .3;
    limb(t, [[0, -.1, 0, tr * 1.5], [lean * .2, .35, 0, tr * 1.05], [lean * .6, hT * .7, lean * .2, tr * .9], [lean, hT + hC * .3, lean * .3, tr * .6]], bark, 6);
    const tops = [];
    for (let i = 0; i < n; i++) { const a = i / n * 6.2832 + R() * .5, d = rC * spread * (.5 + R() * .22), y = hT + hC * (.2 + R() * .25), r = rC * (.5 + R() * .16); tops.push([Math.cos(a) * d, y, Math.sin(a) * d, r]); }
    for (let i = 0; i < n; i++) { const q = tops[i]; limb(t, [[lean * .6, hT * .68, lean * .2, tr * .5], [q[0] * .55, hT + (q[1] - hT) * .5, q[2] * .55, tr * .34], [q[0] * .9, q[1], q[2] * .9, tr * .16]], bark, 4); }
    for (const q of tops) leafy(t, [q[0], q[1], q[2]], [q[3], q[3] * .8, q[3]], R() < .5 ? col : col2, cc, 11, rC * .62);
    leafy(t, [lean, hT + hC * .5, lean * .3], [rC * .68, hC * .44, rC * .68], col, cc, 10, rC * .66); leafy(t, [lean + rC * .18, hT + hC * .78, -rC * .12], [rC * .46, hC * .3, rC * .46], col2, cc, 12, rC * .56);
    return done(t);
  };
  G.broad.push(broad(1.7, 2.2, 3.3, 5, [.25, .44, .19], [.31, .5, .21], .27, 1));
  G.broad.push(broad(2.1, 1.75, 3.6, 4, [.22, .4, .19], [.27, .45, .2], .24, .9));
  G.broad.push(broad(1.15, 2.05, 2.5, 5, [.31, .49, .2], [.37, .54, .23], .22, 1.08));
  { const t = T(), cc = [0, 3, 0]; limb(t, [[0, -.1, 0, .34], [.1, 2.2, 0, .2]], bark, 3); lump(t, [-.5, 2.6, .3], [1.45, 1.25, 1.45], [.25, .44, .19], cc, 5, 2); lump(t, [.75, 3, -.35], [1.3, 1.15, 1.3], [.3, .49, .21], cc, 5, 2); lump(t, [.1, 3.9, .1], [1.15, 1, 1.15], [.29, .48, .2], cc, 5, 2); LO.broad = done(t); }
  // ---- poplars
  { const t = T(), cc = [0, 3.4, 0]; limb(t, [[0, -.1, 0, .3], [0, .3, 0, .2], [0, 1.3, 0, .15]], barkL, 5); for (let i = 0; i < 6; i++) { const y = 1.15 + i * .92, r = [.62, .74, .72, .62, .48, .3][i]; leafy(t, [(R() - .5) * .16, y, (R() - .5) * .16], [r, .8, r], i % 2 ? [.3, .48, .2] : [.26, .44, .2], cc, 10, .72); } G.poplar.push(done(t)); }
  { const t = T(), cc = [0, 3, 0]; limb(t, [[0, -.1, 0, .24], [0, .3, 0, .15], [.06, 1.2, .03, .11]], barkL, 5); for (let i = 0; i < 5; i++) { const y = 1.05 + i * .95, r = [.44, .55, .52, .42, .25][i]; leafy(t, [.05 + (R() - .5) * .2, y, (R() - .5) * .2], [r, .82, r], i % 2 ? [.32, .47, .23] : [.27, .42, .21], cc, 9, .6); } G.poplar.push(done(t)); } // a younger one, slimmer; the cypress is a garden tree and stands in the towns
  { const t = T(), cc = [0, 3.2, 0]; limb(t, [[0, -.1, 0, .26], [0, 1.2, 0, .15]], barkL, 4); lump(t, [0, 2, 0], [.72, 1.3, .72], [.26, .44, .2], cc, 6, 2, .3); lump(t, [0, 4.1, 0], [.56, 1.7, .56], [.3, .48, .2], cc, 6, 2, .3); LO.poplar = done(t); }
  // ---- fir and pine
  G.conifer.push(fir(6.1, .85, 2.05, 9, .2, [.17, .36, .22], [.21, .41, .25]));
  G.conifer.push(fir(4.9, .6, 1.6, 8, .17, [.19, .38, .23], [.23, .44, .26]));
  { const t = T(), cc = [0, 4.3, 0]; limb(t, [[0, -.1, 0, .32], [.03, .5, 0, .22], [.13, 2.4, .06, .16], [.18, 3.9, .12, .11]], [.37, .27, .2], 7); for (const q of [[.9, 3.7, .2, 0], [-.8, 3.9, -.5, 0], [.1, 3.8, .95, 0]]) limb(t, [[.22, 3.1, .12, .09], [q[0] * .6, q[1] - .1, q[2] * .6, .05]], [.42, .28, .19], 4); leafy(t, [.95, 4, .2], [1.15, .62, 1.05], [.16, .34, .2], cc, 11, .95); leafy(t, [-.85, 4.2, -.5], [1.1, .6, 1], [.14, .31, .2], cc, 11, .95); leafy(t, [.1, 4.1, 1], [1, .56, .95], [.17, .36, .22], cc, 11, .95); leafy(t, [.2, 4.85, .1], [.95, .6, .95], [.19, .38, .22], cc, 11, .9); leafy(t, [.35, 5.45, .2], [.55, .5, .55], [.21, .41, .23], cc, 8, .75); /* a lower tier, uneven, so that the crown is not a cap on a stick */ limb(t, [[.1, 2.2, .05, .06], [-.75, 2.75, .45, .035]], [.42, .28, .19], 4); leafy(t, [-.95, 2.95, .55], [.7, .36, .62], [.14, .31, .19], cc, 7, .8); limb(t, [[.12, 2.6, .05, .06], [.7, 3, -.65, .035]], [.42, .28, .19], 4); leafy(t, [.85, 3.2, -.8], [.72, .38, .66], [.15, .33, .2], cc, 7, .8); G.conifer.push(done(t)); }
  { const t = T(); limb(t, [[0, -.1, 0, .28], [0, 1.2, 0, .16]], barkD, 3); for (let i = 0; i < 3; i++) skirt(t, .8 + i * 1.55, 2.9 + i * 1.5 - i * .3, 1.85 - i * .6, i % 2 ? [.13, .3, .19] : [.16, .34, .21], 5, [0, 3, 0]); LO.conifer = done(t); }
  // ---- shrubs
  { const t = T(), cc = [0, .3, 0]; leafy(t, [0, .45, 0], [1, .85, 1], [.36, .45, .23], cc, 13, .75); leafy(t, [.8, .35, .4], [.7, .62, .7], [.42, .49, .26], cc, 9, .6); leafy(t, [-.55, .3, -.6], [.6, .5, .6], [.32, .42, .23], cc, 8, .55); G.bush.push(done(t)); }
  { const t = T(), cc = [0, .2, 0]; lump(t, [0, .35, 0], [1.15, .6, .95], [.42, .45, .26], cc, 7, 2); lump(t, [.7, .25, -.5], [.6, .45, .6], [.36, .42, .24], cc, 6, 2); for (let i = 0; i < 3; i++) limb(t, [[-.3 + i * .3, .2, .1, .04], [-.6 + i * .6, 1.15, .2 - i * .15, .015]], bark, 3); G.bush.push(done(t)); }
  { const t = T(), cc = [0, .3, 0]; lump(t, [0, .42, 0], [1, .8, 1], [.36, .43, .23], cc, 6, 2); lump(t, [.75, .32, .4], [.68, .58, .68], [.4, .46, .25], cc, 5, 2); LO.bush = done(t); }
  // the scrub of the open ground (scrubGeos): a full round shrub, and a low one spreading over the grass; closed masses with sprays breaking their outline
  const scrub = []; { const sh = L => { const t = T(), cc = [0, .15, 0]; for (const [c, r, col, n, z] of L) { lump(t, c, r.map(v => v * .84), shade(col, .8), cc, 7, 3, .5); for (let i = 0; i < n; i++) { const y = 1 - (i + .5) / n * 1.1, q = Math.sqrt(Math.max(0, 1 - y * y)), a = i * 2.4 + R(), o = [Math.cos(a) * q, y, Math.sin(a) * q]; card(t, c.map((v, d) => v + o[d] * r[d] * .9), o, z * (.85 + R() * .4), R() < .5 ? col : shade(col, 1.2), cc, 0); } } scrub.push(done(t)); };
    sh([[[0, .5, 0], [.85, .72, .8], [.25, .35, .17], 15, .8], [[.72, .3, .35], [.55, .45, .55], [.29, .39, .19], 9, .6], [[-.55, .3, -.5], [.55, .48, .5], [.22, .32, .16], 8, .6]]);
    sh([[[0, .22, 0], [.8, .42, .7], [.28, .36, .18], 12, .62], [[.95, .16, .3], [.6, .32, .5], [.25, .34, .18], 8, .5], [[-.75, .18, .5], [.6, .34, .55], [.31, .38, .2], 8, .5], [[.2, .14, -.85], [.5, .28, .45], [.24, .33, .17], 7, .45]]); }
  // from high above a tree is a few dots: one small mass each
  const FAR = {}; { let t = T(); lump(t, [0, 3, 0], [1.9, 1.9, 1.9], [.27, .46, .2], [0, 2.4, 0], 5, 2); FAR.broad = done(t); t = T(); lump(t, [0, 3.2, 0], [.75, 3.1, .75], [.28, .46, .2], [0, 3, 0], 5, 2, .25); FAR.poplar = done(t); t = T(); skirt(t, .5, 5.6, 1.8, [.14, .32, .2], 5, [0, 3, 0]); FAR.conifer = done(t); t = T(); lump(t, [0, .4, 0], [1.1, .8, 1.1], [.37, .44, .24], [0, .3, 0], 5, 1); FAR.bush = done(t); }
  return { hi: G, lo: LO, far: FAR, scrub };
}
// the leaf mask: on the left a bunch of broad leaves on their twigs, on the right a fir bough; white is light, black in shade, clear is nothing
function leafMask() {
  if (PR.leafT) return PR.leafT; const S = 256, c = mkCanvas(S * 2, S), x = c.getContext('2d'); let sd = 771; const r = () => (sd = (sd * 16807) % 2147483647) / 2147483647; x.clearRect(0, 0, S * 2, S);
  const lf = (px, py, a, l, w, v) => { x.save(); x.translate(px, py); x.rotate(a); x.fillStyle = `rgb(${v},${v},${v})`; x.beginPath(); x.moveTo(0, 0); x.quadraticCurveTo(l * .45, -w, l, 0); x.quadraticCurveTo(l * .45, w, 0, 0); x.fill(); x.strokeStyle = `rgba(20,20,20,.35)`; x.lineWidth = 1; x.beginPath(); x.moveTo(0, 0); x.lineTo(l * .9, 0); x.stroke(); x.restore(); };
  for (let b = 0; b < 11; b++) { const a = b / 11 * 6.283 + r() * .4, L = S * (.27 + r() * .13); x.strokeStyle = 'rgb(70,70,70)'; x.lineWidth = 2.5; x.beginPath(); x.moveTo(S / 2, S / 2); x.lineTo(S / 2 + Math.cos(a) * L, S / 2 + Math.sin(a) * L); x.stroke(); for (let k = 0; k < 9; k++) { const t = .2 + k / 9 * .85, side = k % 2 ? 1 : -1, px = S / 2 + Math.cos(a) * L * t, py = S / 2 + Math.sin(a) * L * t; lf(px, py, a + side * (.5 + r() * .5), S * (.085 + r() * .035), S * .028, 120 + r() * 135 | 0); } lf(S / 2 + Math.cos(a) * L, S / 2 + Math.sin(a) * L, a, S * .1, S * .028, 235); }
  x.save(); x.beginPath(); x.rect(S, 0, S, S); x.clip(); x.lineCap = 'round'; const X = S * 1.5, ndl = (ax, ay, a, l, n) => { for (let k = 0; k < n; k++) { const t = k / n, px = ax + Math.cos(a) * l * t, py = ay + Math.sin(a) * l * t; for (const q of [-1, 1]) { const v = 120 + r() * 100 + t * 35 | 0, b = a + q * (.75 + r() * .3), ln = S * (.05 + r() * .02) * (1 - t * .45); x.strokeStyle = `rgb(${v},${v},${v})`; x.lineWidth = 3; x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(b) * ln, py + Math.sin(b) * ln); x.stroke(); } } };
  for (let k = 0; k < 11; k++) { const t = k / 11, l = S * (.44 - .34 * t) * (.85 + r() * .25), y = S * (.95 - .84 * t); for (const q of [-1, 1]) ndl(X, y, -1.571 + q * (1.02 - t * .3 + r() * .12), l, Math.max(5, l / 5 | 0)); } ndl(X, S * .98, -1.571, S * .92, 40); x.restore();
  const t = new THREE.CanvasTexture(c); t.flipY = false; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 4; return PR.leafT = t;
}
// the same card in winter: the bare twigs that bore the leaves, forking outward from the middle
function twigMask() {
  const S = 256, c = mkCanvas(S, S), x = c.getContext('2d'); let sd = 4177; const r = () => (sd = (sd * 16807) % 2147483647) / 2147483647; x.clearRect(0, 0, S, S); x.lineCap = 'round';
  const go = (px, py, a, l, w) => { const n = 3; for (let i = 0; i < n; i++) { const qx = px + Math.cos(a) * l / n, qy = py + Math.sin(a) * l / n, v = 120 + r() * 90 | 0; x.strokeStyle = `rgb(${v},${v},${v})`; x.lineWidth = w * (1 - i * .16); x.beginPath(); x.moveTo(px, py); x.lineTo(qx, qy); x.stroke(); px = qx; py = qy; a += (r() - .5) * .5; if (w > 2 && l > 14) go(px, py, a + (i % 2 ? 1 : -1) * (.5 + r() * .45), l * .56, w * .66); } };
  for (let b = 0; b < 7; b++) go(S / 2, S / 2, b / 7 * 6.283 + r() * .5, S * (.4 + r() * .06), 6);
  const t = new THREE.CanvasTexture(c); t.flipY = false; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 4; return t;
}
// the tree material: wind, leaf dapple, autumn and winter, and the shared circle that splits near from far shapes
function treeMaterial(kind, hi) {
  const U = PR.treeU || (PR.treeU = { uT: { value: 0 }, uFocus: { value: new THREE.Vector2(-9999, -9999) }, uR: { value: 0 }, uAut: { value: 0 }, uSnow: { value: 0 }, uSpr: { value: 0 } });
  const dec = TREE_DECID[kind], m = new THREE.MeshLambertMaterial({ vertexColors: true, side: dec || hi ? THREE.DoubleSide : THREE.FrontSide });
  const cull = 'if (' + (hi ? 'tDf > uR' : 'tDf <= uR') + ') gl_Position = vec4(2., 2., 2., 1.);';
  U.tLeaf = U.tLeaf || { value: leafMask() }; U.tTwig = U.tTwig || { value: twigMask() };
  const head = 'attribute vec2 cuv; varying vec2 vCuv; attribute float leaf; uniform float uT, uR; uniform vec2 uFocus; varying float vLeaf, vNy, vSeed; varying vec3 vLp;\n';
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U, { tNoise: { value: NOISE.t } });
    sh.vertexShader = head + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vec3 tIp = vec3(instanceMatrix[3]); float tDf = distance(tIp.xz, uFocus); vLeaf = leaf; vCuv = cuv; vLp = position; vSeed = fract(tIp.x * .37 + tIp.z * .71); vNy = normalize(mat3(instanceMatrix) * normal).y;\n float tW = leaf * position.y * .016; transformed.x += sin(uT * 1.3 + tIp.x * .9 + position.y * .7) * tW; transformed.z += cos(uT * 1.05 + tIp.z * .8 + position.y * .6) * tW;')
      .replace('#include <project_vertex>', '#include <project_vertex>\n ' + cull);
    sh.fragmentShader = 'uniform sampler2D tLeaf, tTwig; varying vec2 vCuv; uniform float uAut, uSnow, uSpr; varying float vLeaf, vNy, vSeed; varying vec3 vLp;\n  uniform sampler2D tNoise;\n ' + NOISE.glsl3('tN') + sh.fragmentShader
      .replace('#include <color_fragment>', '#include <color_fragment>\n { vec3 lc = diffuseColor.rgb; if (vCuv.x > -0.5) { ' + 'vec4 lt = ' + (dec ? 'uSnow > 0.5 ? texture2D(tTwig, vec2(vCuv.x * 2., vCuv.y)) : ' : '') + 'texture2D(tLeaf, vCuv); if (lt.a < ' + (dec ? '0.42 - 0.2 * uSnow' : '0.42') + ') discard; lc *= 0.55 + 0.85 * lt.r / max(lt.a, 0.3); } float dn = tN(vLp * 5.5 + vSeed * 31.), dn2 = tN(vLp * 13. + vSeed * 17.);\n' +
        '  { float hu = step(.45, fract(vSeed * 9.77)) * .8 + .2 * fract(vSeed * 3.71), gl = dot(lc, vec3(.3, .6, .1)); vec3 gr = mix(vec3(gl), lc, .72) * mix(vec3(1.24, 1.1, .74), vec3(.76, .88, 1.02), hu) * (.92 + .16 * fract(vSeed * 5.41)); lc = mix(lc, gr, vLeaf); } // two shades of every kind, a warm light one and a cool dark one, and no two trees quite the same\n' +
        (dec ? '  lc *= mix(vec3(1.), mix(vec3(.74, .86, .82), vec3(1.22, 1.36, .62), uSpr), vLeaf * (1. - max(uAut, uSnow))); // spring leaves are young and light, summer ones dense and dark\n  float turn = step(.1, fract(vSeed * 3.17)) * uAut * vLeaf; vec3 au = mix(mix(vec3(.68, .38, .025), vec3(.64, .2, .012), step(.5, fract(vSeed * 2.93))), vec3(.44, .045, .022), smoothstep(.45, .8, fract(vSeed * 7.31) + (dn - .5) * .5)); lc = mix(lc, au * (.6 + dot(lc, vec3(2.2))), turn);\n  float blo = uSpr * vLeaf * step(fract(vSeed * 5.13), ' + (kind === 'broad' ? '.42' : kind === 'bush' ? '.22' : '0.') + ') * smoothstep(.34, .5, tN(vLp * 8. + vSeed * 7.) * .6 + dn2 * .4); lc = mix(lc, mix(vec3(.86, .5, .56), vec3(.88, .8, .78), step(.5, fract(vSeed * 11.7))) * (.7 + dn * .5), blo);\n  float bare = uSnow * vLeaf; if (bare > .5 && vCuv.x < -0.5 && ' + (hi ? 'true' : 'dn2 * .6 + dn * .4 < .5') + ') discard; lc = mix(lc, vec3(.13, .1, .085) * (.7 + dn), bare);\n' : '') +
        '  if (vLeaf < .5) { float bk = tN(vec3(vLp.x * 16., vLp.y * 2.2, vLp.z * 16.) + vSeed * 5.), bk2 = tN(vec3(vLp.x * 5., vLp.y * 9., vLp.z * 5.)); lc *= .62 + .62 * bk + .22 * bk2; } else { float lf = tN(vLp * 26. + vSeed * 9.); lc *= .86 + .3 * lf; lc += vec3(.05, .07, .01) * smoothstep(.72, .95, lf) * (1. - uSnow); }\n  lc *= 1. + (dn * .65 + dn2 * .35 - .5) * .62 * vLeaf; lc = mix(lc, vec3(.8, .84, .9), uSnow * smoothstep(' + (dec ? '.2, .7' : '.5, .85') + ', vNy + (dn - .5) * .5) * (vLeaf * ' + (dec ? '(vCuv.x > -0.5 ? .36 : .55)' : '.7') + ' + .1)); diffuseColor.rgb = lc; }');
  };
  { const f0 = m.onBeforeCompile; m.onBeforeCompile = sh => { f0(sh); sh.fragmentShader = sh.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n if (vCuv.x > -0.5) normal = normalize(vNormal); // a leaf is lit like the crown it belongs to, whichever way its card turns'); }; }
  m.customProgramCacheKey = () => 'tree' + kind + (hi ? 1 : 0);
  const d = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking });
  d.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.fragmentShader = 'uniform sampler2D tLeaf, tTwig; uniform float uSnow; varying vec2 vCuv; varying float vLeaf;\n' + sh.fragmentShader.replace('#include <alphatest_fragment>', '#include <alphatest_fragment>\n ' + (dec ? 'if (uSnow > 0.5 && vLeaf > 0.5) { if (vCuv.x < -0.5) { ' + (hi ? 'discard;' : '') + ' } else if (texture2D(tTwig, vec2(vCuv.x * 2., vCuv.y)).a < 0.22) discard; } else ' : '') + 'if (vCuv.x > -0.5 && texture2D(tLeaf, vCuv).a < 0.42) discard;'); sh.vertexShader = 'attribute vec2 cuv; attribute float leaf; varying float vLeaf; varying vec2 vCuv; uniform float uR; uniform vec2 uFocus;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vCuv = cuv; vLeaf = leaf;').replace('#include <project_vertex>', '#include <project_vertex>\n float tDf = distance(vec3(instanceMatrix[3]).xz, uFocus); ' + cull); };
  d.customProgramCacheKey = () => 'treed' + (hi ? 1 : 0) + (dec ? 1 : 0);
  m.userData.depth = d; return m;
}
const TREE_AGES = [[.6, .7], [.94, .96], [1.24, 1]]; // young, grown, old: height and girth. None is broader than before, so no crown reaches where it did not
const TREE_CAP = 1700, TREE_PAD = 46, TREE_B = 64;
// far shapes for the whole map and the pool of close-up ones; cells: 'kind|gx|gz' -> [x, y, z, scale, turn, tint, ...]
function buildTrees(scene, cells) {
  const geos = treeGeos(); PR.bushGeo = geos.scrub; const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Pv = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), col = new THREE.Color();
  const all = PR.treeAll = [], bk = PR.treeBk = new Map(); let total = 0; PR.treeHi = []; PR.treeLo = [];
  for (const t of TREE_KINDS) PR.mats[t] = treeMaterial(t, 0);
  for (const k in cells) {
    const a = cells[k], n = a.length / 6, type = k.split('|')[0], ti = TREE_KINDS.indexOf(type), im = new THREE.InstancedMesh(geos.lo[type], PR.mats[type], n), nv = geos.hi[type].length;
    for (let i = 0; i < n; i++) {
      const o = i * 6, id = all.length / 8, v = ((a[o] * 7.3 + a[o + 2] * 3.1) | 0) % nv, ag = ((a[o] * 5.7 + a[o + 2] * 11.3) | 0) % 10, H = ag < 3 ? TREE_AGES[0] : ag < 8 ? TREE_AGES[1] : TREE_AGES[2], sy = a[o + 3] * H[0] * (.96 + (i % 5) * .02); a[o + 3] *= H[1];
      Pv.set(a[o], a[o + 1], a[o + 2]); Q.setFromAxisAngle(up, a[o + 4]); S.set(a[o + 3], sy, a[o + 3]); M.compose(Pv, Q, S); im.setMatrixAt(i, M); col.setRGB(a[o + 5], a[o + 5] * (.94 + (i % 3) * .04), a[o + 5] * .92); im.setColorAt(i, col);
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
    const by = {}; for (const im of PR.treeHi) by[im.userData.key] = { im, m: [], c: [] };
    for (const id of ids) { const o = id * 8, b = by[all[o + 7]]; if (!b || !fogFree(all[o], all[o + 2])) continue; Pv.set(all[o], all[o + 1], all[o + 2]); Q.setFromAxisAngle(up, all[o + 5]); S.set(all[o + 3], all[o + 4], all[o + 3]); M.compose(Pv, Q, S); for (let q = 0; q < 16; q++) b.m.push(M.elements[q]); col.setRGB(all[o + 6], all[o + 6], all[o + 6] * .92); b.c.push(col.r, col.g, col.b); }
    PR.treePool = Object.values(by); PR.treeKey = null;
    F = PR.treeFill = { x: V.tx, z: V.tz, want, R: ids.length > TREE_CAP ? 0 : R + TREE_PAD };
  }
  U.uFocus.value.set(V.tx, V.tz); U.uR.value = Math.max(0, Math.min(want, F.R - Math.hypot(V.tx - F.x, V.tz - F.z) - 1)); treesCull(U.uR.value);
}
// of the pool only what this view needs is handed over: first the trees before the camera, after them those that only throw a shadow into it (the shadow pass takes both, see shadowPass)
const _tv = new THREE.Frustum(), _tm = new THREE.Matrix4(), _ts = new THREE.Sphere(), _tc = new THREE.Vector3(), LIT = new THREE.Vector3(0, 1, 0);
// LIT is where the light of this very frame comes from (set in gfxRender): the painting of a town puts the sun elsewhere than the hour of the day does
// can a thing within r of c throw its shadow into the view? It is drawn out along the light as far as the level of the sea, where every shadow has ended, and tried against every side of the view
function shadowIn(fr, c, r) { const L = Math.max(0, c.y + r + 4) / Math.max(.2, LIT.y); for (const p of fr.planes) { const d = p.distanceToPoint(c); if (d < -r && d - p.normal.dot(LIT) * L < -r) return false; } return true; }
function treesCull(uR) {
  const cam = GFX.cam, key = cam.matrixWorld.elements.join() + cam.projectionMatrix.elements.join() + uR + LIT.x.toFixed(2) + LIT.y.toFixed(2) + LIT.z.toFixed(2); if (key === PR.treeKey) return; PR.treeKey = key; _tv.setFromProjectionMatrix(_tm.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)); const R2 = (uR + .5) * (uR + .5), F = PR.treeU.uFocus.value;
  for (const { im, m, c } of PR.treePool) { const u = im.userData, A = im.instanceMatrix, B = im.instanceColor, n = m.length / 16, late = []; let j = 0, sum = 0;
    const put = i => { for (let q = 0; q < 16; q++) A.array[j * 16 + q] = m[i * 16 + q]; for (let q = 0; q < 3; q++) B.array[j * 3 + q] = c[i * 3 + q]; j++; sum = (sum * 31 + i + 1) % 1e12; };
    for (let i = 0; i < n && j < TREE_CAP; i++) { const o = i * 16, x = m[o + 12], z = m[o + 14], dx = x - F.x, dz = z - F.y; if (dx * dx + dz * dz > R2) continue; const k = m[o + 5]; _tc.set(x, m[o + 13] + 3.2 * k, z); _ts.set(_tc, 4.6 * Math.max(k, Math.hypot(m[o], m[o + 2]))); if (_tv.intersectsSphere(_ts)) put(i); else if (shadowIn(_tv, _tc, _ts.radius)) late.push(i); }
    u.nV = j; for (const i of late) if (j < TREE_CAP) put(i); u.nS = j; im.count = u.nV; im.visible = j > 0; sum = sum * 1e3 + u.nV % 1e3; if (sum !== u.sum || PR.treeFill !== u.F) { u.sum = sum; u.F = PR.treeFill; for (const [a, w] of [[A, 16], [B, 3]]) { if (a.clearUpdateRanges) { a.clearUpdateRanges(); a.addUpdateRange(0, j * w); } a.needsUpdate = true; } } }
}
function treesSeason(s) { const U = PR.treeU; if (U) { U.uAut.value = s === 2 ? 1 : 0; U.uSnow.value = s === 3 ? 1 : 0; U.uSpr.value = s === 0 ? 1 : 0; } }
