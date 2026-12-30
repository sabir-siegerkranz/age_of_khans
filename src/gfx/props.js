'use strict';
// ===================== WOODS, ROADS, RIVERS, FIELDS, VILLAGES =====================
const PR = { mats: {}, vh: [], vkey: [], inst: {} };
// what each kind of village keeps around it
const YARD = { grain: [2, 1.1, 3.3], wine: [0, -.25, 5.4], fruit: [-.1, 1.4, 4.8], silk: [-1.5, -.4, 6.3], wool: [0, 0, 3.9], horses: [0, 0, 5.1], timber: [1.5, 0, 4.8], iron: [2, 2.5, 6.2], copper: [2, 2.5, 6.2], salt: [.4, 1.2, 4.6], oil: [2.4, 2.2, 4.8], fish: [1, 1, 4.8], rice: [3.2, 1.4, 5.6], cotton: [3.3, 1.45, 5.7], madder: [3.3, 1.45, 5.7], saffron: [3.3, 1.45, 5.7], _: [0, 1.5, 4.3] };
function villProps(mb, v, r, put, Y) { // Y: the yard the layout found for it {x, y, a}
  const res = v.res, yd = YARD[res] || YARD._, ca = Math.cos(Y.a), sa = Math.sin(Y.a), wp = (dx, dz) => { dx -= yd[0]; dz -= yd[1]; return [Y.x + (dx * ca + dz * sa) * OS, Y.y + (-dx * sa + dz * ca) * OS]; };
  const at = (dx, dz, ang) => { const q = wp(dx, dz); mb.at(q[0], hAt(q[0], q[1]), q[1], (ang || 0) + Y.a, OS); }, a0 = 0, cx = 0, cz = 0; r();
  if (res === 'grain') for (let i = 0; i < 5; i++) { at(cx + (i % 3) * 2, cz + ((i / 3) | 0) * 2.2); const sw = [.84, .72, .36], k = .9 + (i % 3) * .12; mb.cyl(0, -.3, 0, .8 * k, .85 * k, 11, shade(sw, .9), .92 * k); mb.cone(0, -.3 + .85 * k, 0, 1.02 * k, .95 * k, 11, sw); mb.cyl(0, -.3 + 1.5 * k, 0, .4 * k, .07, 9, shade(sw, .6), .36 * k); mb.bar([0, .2 + 1.2 * k, 0], [.03, .55 + 1.28 * k, 0], .05, K_.wood); } // a rick built round, thatched to a point about its pole
  else if (res === 'wine') for (let i = 0; i < 6; i++) { at(cx, cz - 4 + i * 1.5, a0); for (let k = -2; k <= 2; k++) mb.box(k * 1.7, -.2, 0, .1, 1.25, .1, K_.wood); for (const h of [.5, .85]) mb.bar([-3.5, h, 0], [3.5, h, 0], .03, K_.woodL); // vines tied along a trellis, grapes among the leaves
    for (let k = 0; k < 11; k++) { const q = nhash(k * 3 + i, 17), q2 = nhash(k, i * 7 + 5), x = -3.3 + k * .66; mb.bar([x, 0, 0], [x + (q - .5) * .2, .5, 0], .05, [.34, .24, .16]); const lc = shade([.3, .46, .15], .78 + q * .4); mb.box(x, .44, 0, .7, .4 + q2 * .12, .2, shade([.25, .39, .13], .8 + q * .3));
      for (let m = 0; m < 26; m++) { const u = nhash(k * 26 + m, i * 5 + 1), w = nhash(m * 3 + 7, k * 5 + i), e = nhash(m + 31, k + i * 11), sd = m % 3 === 2 ? 0 : m % 3 ? 1 : -1, lx = x + (u - .5) * .74, r0 = .07 + e * .045, c = shade(lc, .8 + w * .45); /* broad leaves standing off either side of the row, and along its top */
        if (sd) { const ly = .4 + w * .5, z0 = sd * (.13 + e * .05), z1 = sd * (.24 + e * .1), tw = (u * 7 % 1 - .5) * r0 * 1.3, A = [lx - r0, ly + tw, z0 + sd * .05], B = [lx + tw, ly - r0 * 1.2, z1], C = [lx + r0, ly - tw, z0 + sd * .05], D = [lx - tw, ly + r0 * .8, z0]; if (sd > 0) mb.quad(A, B, C, D, c); else mb.quad(C, B, A, D, c); }
        else { const ly = .9 + w * .14, lz = (e - .5) * .26; mb.quad([lx - r0, ly - .03, lz], [lx, ly, lz + r0], [lx + r0, ly - .02, lz], [lx, ly + .07, lz - r0], c); } }
      if (q2 > .4) for (const sd of [-1, 1]) mb.ball(x + .15 * sd, .36, .2 * sd, .06, .11, .06, [.3, .12, .3], 5); } }
  else if (res === 'fruit' || res === 'silk') { for (let i = 0; i < 8; i++) { const q = wp((i % 4) * 2.6 - 4, ((i / 4) | 0) * 2.8); put('broad', q[0], q[1], .55 + r() * .15, 1); } if (res === 'silk') for (let i = 0; i < 3; i++) { at(cx - 6 + i * 2.2, cz - 3); mb.box(0, 0, 0, 1.8, .12, 1.2, [.94, .92, .84]); mb.box(0, .12, 0, 1.6, .5, 1, [.96, .95, .9]); } }
  else if (res === 'wool') { for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283, a2 = (i + 1) / 12 * 6.283; at(Math.cos(a) * 3.4, Math.sin(a) * 3.4); mb.box(0, 0, 0, .16, .9, .16, K_.wood); if (i === 3) continue; at(0, 0); for (const hy of [.4, .72]) mb.bar([Math.cos(a) * 3.4, hy, Math.sin(a) * 3.4], [Math.cos(a2) * 3.4, hy, Math.sin(a2) * 3.4], .07, K_.woodL); } }
  else if (res === 'horses') { for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283; at(cx + Math.cos(a) * 4.6, cz + Math.sin(a) * 4.6); mb.box(0, 0, 0, .18, 1.1, .18, K_.wood); } for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283, a2 = (i + 1) / 16 * 6.283; if (i === 4) continue; at(0, 0); mb.bar([Math.cos(a) * 4.6, .75, Math.sin(a) * 4.6], [Math.cos(a2) * 4.6, .75, Math.sin(a2) * 4.6], .09, K_.wood); } at(-1.5, 1); mb.box(0, 0, 0, 2.2, .5, .7, K_.woodL, K_.wood); }
  else if (res === 'timber') { { at(cx, cz, a0); // round logs in a stack held by stakes, their sawn ends pale and ringed
      let k = 0; for (let row = 0; row < 3; row++) for (let i = 0; i < 4 - row; i++, k++) { const rr = .25 + ((k * 7) % 5) * .012, zz = (i - (3 - row) / 2) * .56, yy = .27 + row * .47, sh = ((k * 5) % 4 - 1.5) * .12, x0 = -2.3 + sh, x1 = 2.3 + sh, bc = shade([.42, .31, .21], .85 + ((k * 3) % 5) * .08), N = 9, pt = (x, j, q) => { const t = j / N * 6.2832 + k; return [x, yy + Math.sin(t) * rr * q, zz + Math.cos(t) * rr * q]; };
        for (let j = 0; j < N; j++) { mb.quad(pt(x0, j, 1), pt(x1, j, .92), pt(x1, j + 1, .92), pt(x0, j + 1, 1), bc); for (const [x, q, e] of [[x0, 1, 0], [x1, .92, 1]]) { const w = [.8, .64, .42], h = [.62, .45, .27], A = pt(x, j, q), B = pt(x, j + 1, q), C = pt(x, j, q * .5), D = pt(x, j + 1, q * .5), m = [x, yy, zz]; if (e) { mb.quad(B, A, C, D, w); mb.tri(D, C, m, h); } else { mb.quad(A, B, D, C, w); mb.tri(C, D, m, h); } } } }
      for (const x of [-1.5, 1.5]) for (const z of [-1.2, 1.2]) mb.box(x, -.3, z, .12, 1.25, .12, [.36, .26, .17]); } for (let i = 0; i < 4; i++) { at(cx + 3 + r() * 3, cz + r() * 4 - 2); mb.cyl(0, 0, 0, .35, .4, 6, [.55, .42, .28]); } }
  else if (res === 'iron' || res === 'copper') { at(cx, cz, a0); mb.cone(0, 0, 0, 3.6, 2.8, 7, [.42, .4, .37]); mb.box(0, 0, 3.1, 1.5, 1.5, .5, K_.dark); mb.box(-1, 0, 3.2, .2, 1.7, .2, K_.wood); mb.box(1, 0, 3.2, .2, 1.7, .2, K_.wood); mb.box(0, 1.6, 3.2, 2.3, .2, .2, K_.wood); const oc = res === 'iron' ? [.52, .3, .2] : [.28, .5, .42]; for (let i = 0; i < 4; i++) mb.cone(3 + i * 1.3, 0, 4 + (i % 2), .8, .9, 6, oc); mb.box(-3, .3, 5, 1.4, .7, .9, K_.woodL); }
  else if (res === 'salt') { for (let i = 0; i < 4; i++) { at(cx + (i % 2) * 3.4, cz + ((i / 2) | 0) * 2.8); mb.box(0, 0, 0, 3, .08, 2.4, [.9, .92, .93]); } for (let i = 0; i < 5; i++) { at(cx - 3, cz - 3 + i * 1.6); mb.cone(0, 0, 0, .85, 1.1, 6, K_.white); } }
  else if (res === 'oil') { // hand-dug naphtha wells: a stone curb, a windlass on two posts, a leather bucket; the oil stands in pits and is carried off in skins and jars
    for (let i = 0; i < 3; i++) { at(cx + (i % 2) * 4.2 - 1, cz + ((i / 2) | 0) * 4.2, i * .8); mb.cyl(0, 0, 0, .95, .5, 10, K_.stoneD, .85, [.05, .04, .04]); for (const sd of [-1, 1]) { mb.box(sd * 1.15, 0, 0, .16, 2.1, .16, K_.wood); mb.bar([sd * 1.15, 0, .8], [sd * 1.15, 1.5, 0], .1, K_.wood); } mb.bar([-1.3, 1.95, 0], [1.3, 1.95, 0], .2, K_.woodL); mb.bar([1.3, 1.95, 0], [1.6, 1.6, 0], .08, K_.wood); mb.bar([1.6, 1.6, 0], [1.6, 1.6, .35], .08, K_.wood); mb.bar([0, 1.9, 0], [0, .75, 0], .04, [.5, .44, .34]); mb.cyl(0, .5, 0, .22, .3, 7, [.3, .2, .14], .26);
      mb.cyl(1.9, 0, 1.5, .9, .05, 9, [.09, .07, .06], .8); mb.cyl(1.9, .05, 1.5, .62, .012, 9, [.03, .025, .03], .6); }
    at(cx + 3.6, cz - .6, .5); for (let k = 0; k < 4; k++) { mb.cyl(-.6 + k * .45, 0, (k % 2) * .4, .2, .5, 7, [.62, .44, .3], .16); mb.cyl(-.6 + k * .45, .5, (k % 2) * .4, .1, .14, 6, [.5, .36, .26], .12); } for (let k = 0; k < 3; k++) mb.ball(1.5 + k * .5, .22, .2 + (k % 2) * .3, .3, .22, .22, [.24, .17, .12], 6); }
  else if (res === 'fish') { // nets hung to dry between poles, a rack of split fish, a boat drawn up on rollers
    for (let i = 0; i < 3; i++) { at(cx + i * 2.4, cz, a0); for (const q of [-.95, .95]) mb.bar([q, -.1, 0], [q, 1.62, 0], .11, K_.wood); mb.bar([-1.1, 1.5, 0], [1.1, 1.54, 0], .08, K_.woodL);
      if (i < 2) { const n = 7, G = (u, v) => [(u - .5) * 1.8, 1.48 - v * (1.15 - .5 * Math.sin(u * 3.1416)) - .12 * Math.sin(u * 3.1416), .05 + v * .22 * Math.sin(u * 6 + i)]; for (let k = 0; k <= n; k++) { mb.bar(G(k / n, 0), G(Math.min(1, k / n + .12), .5), .022, [.5, .44, .34]); mb.bar(G(Math.min(1, k / n + .12), .5), G(k / n, 1), .022, [.5, .44, .34]); mb.bar(G(k / n, 0), G(Math.max(0, k / n - .12), .5), .022, [.5, .44, .34]); mb.bar(G(Math.max(0, k / n - .12), .5), G(k / n, 1), .022, [.5, .44, .34]); if (k < n) mb.bar(G(k / n, 1), G((k + 1) / n, 1), .05, [.62, .5, .34]); } }
      else for (let k = 0; k < 7; k++) { const x = -.75 + k * .25; mb.tri([x - .06, 1.44, .02], [x + .06, 1.44, .02], [x, .92, .05], [.74, .72, .66]); mb.tri([x - .07, .8, .05], [x + .07, .8, .05], [x, .95, .05], [.6, .58, .54]); } }
    at(cx - 3, cz + 2.4, a0 + .8); for (const z of [-1.3, 0, 1.3]) mb.bar([-.8, .06, z], [.8, .06, z], .14, K_.woodL); mb.oy += .42 * OS; boatHull(mb, { bare: 1, c: [.14, .36, .4] }); }
  else if (res === 'rice') for (let i = 0; i < 6; i++) { at(cx + (i % 3) * 3.2, cz + ((i / 3) | 0) * 2.8); mb.box(0, 0, 0, 3.1, .16, 2.7, [.4, .32, .2]); mb.box(0, .16, 0, 2.8, .02, 2.4, i % 2 ? [.2, .36, .34] : [.24, .4, .42]); for (let k = 0; k < 6; k++) mb.box(-1.15 + k * .46, .18, 0, .08, .16, 2.2, [.36, .56, .24]); }
  else if (res === 'cotton' || res === 'madder' || res === 'saffron') { const fc = res === 'cotton' ? [.86, .86, .78] : res === 'madder' ? [.56, .26, .2] : [.56, .4, .66]; for (let i = 0; i < 6; i++) { at(cx + (i % 3) * 3.3, cz + ((i / 3) | 0) * 2.9); mb.box(0, 0, 0, 3, .06, 2.6, [.34, .25, .16]); for (let k = 0; k < 7; k++) mb.box(-1.26 + k * .42, .06, 0, .24, .1 + (res === 'cotton' ? .08 : 0), 2.4, (k + i) % 2 ? fc : shade(fc, .84)); } }
  else { at(cx, cz, a0); { // the craftsmen's shed, open in front: mud walls, posts, an earthen roof on poles; pots on the bench; dyed cloth drying on a line
      const c = K_.mud2, c2 = shade(c, .85); mb.box(0, -1.2, -.95, 4, 2.75, .16, c, c2); for (const q of [-1, 1]) mb.box(q * 1.92, -1.2, -.1, .16, 2.7, 1.54, c, c2); mb.box(0, -1.2, -.02, 3.7, 1.26, 1.72, shade(K_.stoneD, .95), K_.mud3); for (const x of [-1.9, -.65, .65, 1.9]) { mb.box(x, .04, .78, .12, 1.4, .12, K_.wood); mb.box(x, 1.36, .78, .34, .08, .16, K_.woodL); } for (let i = 0; i < 9; i++) mb.box(-1.9 + i * .475, 1.5, .02, .09, .09, 2.36, K_.wood); mb.box(0, 1.59, -.05, 4.3, .13, 2.3, shade(K_.earth, .95)); mb.box(0, 1.72, -.05, 4.1, .05, 2.1, shade(K_.mud3, .92));
      mb.box(-.7, .06, -.45, 1.9, .5, .6, K_.woodL, K_.wood); for (let i = 0; i < 4; i++) { const pc = [[.72, .45, .28], [.3, .5, .58], [.78, .62, .4], [.62, .36, .24]][i], x = -1.4 + i * .46, k = 1 + (i % 2) * .3; mb.cyl(x, .56, -.45, .09, .1 * k, 9, pc, .16); mb.cyl(x, .56 + .1 * k, -.45, .16, .12 * k, 9, pc, .08); mb.cyl(x, .56 + .22 * k, -.45, .08, .05, 9, pc, .11, K_.dark); } for (let i = 0; i < 3; i++) mb.cyl(1.1 + (i % 2) * .4, .06, -.5 + i * .35, .2, .42, 10, [.5, .36, .24], .23, [[.16, .22, .5], [.6, .14, .14], [.72, .56, .16]][i]);
      for (const x of [-3, 0, 3]) mb.bar([x, -.5, 2.7], [x, 1.7, 2.7], .1, K_.wood); for (const q of [-1, 1]) for (let k = 0; k < 4; k++) { const X = t => q * (.1 + t * 2.8), Yy = t => 1.62 - .22 * Math.sin(t * 3.1416); mb.bar([X(k / 4), Yy(k / 4), 2.7], [X((k + 1) / 4), Yy((k + 1) / 4), 2.7], .03, [.6, .5, .36]); }
      for (let i = 0; i < 4; i++) { const cc = [K_.cloth1, [.16, .24, .5], [.74, .56, .18], [.18, .44, .32]][i], q = i < 2 ? -1 : 1, x0 = q * (i % 2 ? 1.75 : .45) + (q < 0 ? -.95 : 0), n = 4, P = (a, b) => { const x = x0 + a / n * .95, t = (Math.abs(x) - .1) / 2.8; return [x, 1.63 - .22 * Math.sin(t * 3.1416) - b * 1.05, 2.7 + .07 * Math.sin(a * 2.2 + i) * b]; }; for (let a = 0; a < n; a++) { const A = P(a, 0), B = P(a + 1, 0), C = P(a + 1, 1), D = P(a, 1), sh = shade(cc, a % 2 ? .9 : 1.05), bk = v => [v[0], v[1], v[2] - .02]; mb.quad(D, C, B, A, sh); mb.quad(bk(A), bk(B), bk(C), bk(D), shade(sh, .8)); } } } }
  mb.at(0, 0, 0);
}
function buildProps(scene) {
  const dens = QUAL[GFX.q].trees, GX = 6, GZ = 7, cells = {}, Wd = MAP.W, Hd = MAP.H, g = W.grid;
  let sd = 20261; const rr = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const reach = W.P.map(P => townReach(P) + (styleOf(P) === 'rus' ? 3.6 : 1.1)); OCC.tg = new Map();
  const put = (type, x, z, s, own) => { if (x < 2 || z < 2 || x > Wd - 2 || z > Hd - 2) return; const y = hAt(x, z); if (y < .5) return; if (riverD(x, z) < .3 || roadD(x, z) < 1.2) return; const pv = g[(z | 0) * Wd + (x | 0)]; if (pv < W.P.length && onMarket(W.P[pv], x, z)) return; for (const T of W.P) if (Math.abs(T.x - x) < 20 && Math.abs(T.y - z) < 20 && Math.hypot(T.x - x, T.y - z) < reach[T.id]) return; if (occHit(x, z, type === 'bush' ? .35 : .6, own ? OK_.bld | OK_.wall : OK_.bld | OK_.wall | OK_.yard)) return; treeAdd(x, z, type === 'bush' ? .34 * s : .2 * s); const k = type + '|' + Math.min(GX - 1, (x / Wd * GX) | 0) + '|' + Math.min(GZ - 1, (z / Hd * GZ) | 0); (cells[k] || (cells[k] = [])).push(x, y - .06, z, s * OS, rr() * 6.28, .82 + rr() * .36); };
  const slopeAt = (x, z) => Math.abs(hAt(x + 2, z) - hAt(x - 2, z)) + Math.abs(hAt(x, z + 2) - hAt(x, z - 2));
  // villages: static props (merged by map quarter) + instanced houses that can be burnt and rebuilt
  const vb = {}, cnt = {}, late = [], hbox = {};
  W.vill.forEach((v, vi) => {
    const k = ((v.x / Wd * 4) | 0) + '|' + ((v.y / Hd * 4) | 0), mb = vb[k] || (vb[k] = new MB()), P = W.P[v.p], st = styleOf(P), r = srand(vi * 13 + 5), t = P.ter, tag = 'v' + vi, hs = PR.vh[vi] = [];
    const build = { slope: .75, river: .35, road: 1.7, mask: OK_.bld | OK_.yard | OK_.wall }; let ext = 2;
    if (st !== 'yurt') { const q = siteNear(v.x, v.y, 1.65, 4, build); if (q) { occAdd(q[0], q[1], 1.65, OK_.bld, tag); mb.at(q[0], hAt(q[0], q[1]), q[1], r() * 6.28, OS * .9); const i0 = mb.p.length, rnd1 = villShrine(mb, P, st, r); { // its footing goes down the slope just under its own walls, and nowhere if nothing was built
          let a0 = 1e9, a1 = -1e9, b0 = 1e9, b1 = -1e9; for (let i = i0; i < mb.p.length; i += 3) { const dy = (mb.p[i + 1] - mb.oy) / mb.k; if (dy > .12 || dy < -.1) continue; const dx = (mb.p[i] - mb.ox) / mb.k, dz = (mb.p[i + 2] - mb.oz) / mb.k, lx = dx * mb.cs - dz * mb.sn, lz = dx * mb.sn + dz * mb.cs; a0 = Math.min(a0, lx); a1 = Math.max(a1, lx); b0 = Math.min(b0, lz); b1 = Math.max(b1, lz); }
          if (rnd1 === 'round') mb.cyl(0, -1.6, 0, 1.82, 1.61, 8, shade(K_.stoneD, .95), 1.77); else if (a1 > a0) mb.box((a0 + a1) / 2, -1.6, (b0 + b1) / 2, a1 - a0 + .08, 1.62, b1 - b0 + .08, shade(K_.stoneD, .95), K_.stoneD); }
        mb.at(0, 0, 0); } }
    const nearT = W.P.filter(T => Math.hypot(T.x - v.x, T.y - v.y) < 60); for (let h = 0, n = 0; n < 9 && h < 160; h++) { const a = h * 2.4 + vi, d = 1.3 + Math.sqrt(h) * .92, x = v.x + Math.cos(a) * d, z = v.y + Math.sin(a) * d, sc = OS * (1.2 + r() * .3), rad = 1.02 * sc; if (!siteOK(x, z, rad + .14, build) || nearT.some(T => Math.hypot(x - T.x, z - T.y) < townReach(T) + 1.4 + rad)) continue; occAdd(x, z, rad, OK_.bld, tag); const key = st + ((n + vi) % 4) + '@' + ((x / Wd * 4) | 0) + ((z / Hd * 4) | 0); cnt[key] = (cnt[key] || 0) + 1; { const b = hbox[key] || (hbox[key] = [1e9, 1e9, -1e9, -1e9, 0]); b[0] = Math.min(b[0], x); b[1] = Math.min(b[1], z); b[2] = Math.max(b[2], x); b[3] = Math.max(b[3], z); b[4] = Math.max(b[4], hAt(x, z)); } hs.push([key, cnt[key] - 1, x, hAt(x, z) - .03, z, -a + 1.571 + (r() - .5) * .5, sc]); ext = Math.max(ext, d + rad); n++; }
    // the yard of its trade, on the first fair ground beyond the houses
    const yd = YARD[v.res] || YARD._, yr = yd[2] * OS, a0 = r() * 6.28; let Y = null;
    for (let k = 0; k < 260 && !Y; k++) { const a = a0 + (k % 10) * .6283 + (k / 10 | 0) * .3, d = ext + yr + .5 + ((k / 10) | 0) * 1.1, x = v.x + Math.cos(a) * d, y = v.y + Math.sin(a) * d; if (siteOK(x, y, yr, { slope: (/salt|rice|cotton|madder|saffron/.test(v.res) ? .3 : .45) + (k >= 160 ? 1 : k >= 80 ? .35 : 0), river: k >= 160 ? .2 : .5, road: 1.5, dry: v.res === 'fish' ? .12 : k >= 160 ? .75 : 1, mask: OK_.bld | OK_.yard | OK_.wall }) && g[(y | 0) * Wd + (x | 0)] < W.P.length && !nearT.some(T => Math.hypot(x - T.x, y - T.y) < townReach(T) + 1 + yr)) Y = { x, y, a: -a }; }
    if (Y) { occAdd(Y.x, Y.y, yr, OK_.yard, tag); v.yard = [Y.x, Y.y, yr]; villProps(mb, v, r, put, Y); } else v.yard = null;
    // what every village has besides its houses: a well with its sweep, a bread oven, a great tree to sit under; and, where a river runs near, a mill
    if (st !== 'yurt') {
      // what lies about a lived-in house: a carpet airing on a rail, a stack of firewood, a kitchen garden behind a wattle fence
      for (let hi = 0; hi < Math.min(6, hs.length); hi++) { const h = hs[hi], kd = (hi + vi) % 3, rad = kd === 2 ? .78 : .5, ha = h[5] + 1.571 * (hi % 2 ? 1 : -1), q = siteNear(h[2] + Math.sin(ha) * (1.15 * h[6] + rad), h[4] + Math.cos(ha) * (1.15 * h[6] + rad), rad, 2.2, build); if (!q || Math.hypot(q[0] - h[2], q[1] - h[4]) > 3.2) continue; occAdd(q[0], q[1], rad * .9, OK_.bld, tag); mb.at(q[0], hAt(q[0], q[1]) - .02, q[1], h[5] + (r() - .5) * .3, OS);
        if (kd === 0) { for (const sx of [-.7, .7]) mb.box(sx, 0, 0, .07, 1.15, .07, K_.wood); mb.bar([-.8, 1.12, 0], [.8, 1.12, 0], .06, K_.woodL); const cc = [K_.cloth1, [.2, .3, .56], [.55, .3, .14], [.24, .4, .28]][(r() * 4) | 0], c2 = [.86, .78, .58]; for (const sd of [-1, 1]) { mb.quad([-.5, 1.15, sd * .035], [.5, 1.15, sd * .035], [.5, .42 - sd * .06, sd * .1], [-.5, .42 - sd * .06, sd * .1], cc); mb.quad([-.36, 1.02, sd * .055], [.36, 1.02, sd * .055], [.36, .55, sd * .112], [-.36, .55, sd * .112], shade(cc, .55)); mb.quad([-.14, .92, sd * .075], [.14, .92, sd * .075], [.14, .66, sd * .125], [-.14, .66, sd * .125], c2); } }
        else if (kd === 1) { for (let y = 0; y < 3; y++) for (let k = 0; k < 6 - y; k++) { const lx = (k - (5 - y) / 2) * .17; mb.box(lx, y * .15, 0, .15, .15, .7 + ((k * 7 + y) % 3) * .05, (k + y) % 2 ? [.46, .33, .21] : [.4, .28, .17]); } for (const sx of [-.58, .58]) mb.box(sx, 0, 0, .06, .62, .06, K_.wood); mb.cyl(.2, 0, .72, .17, .26, 8, K_.woodL, .17); }
        else { const w = 1.05, d = .85; mb.box(0, 0, 0, w * 1.9, .05, d * 1.9, [.3, .22, .14]); for (let k = 0; k < 4; k++) for (let j = 0; j < 5; j++) mb.cone((k - 1.5) * .46, .05, (j - 2) * .34, .11, .2 + ((k * 3 + j) % 3) * .05, 5, k % 2 ? [.34, .5, .2] : [.42, .54, .24]); const F = [[-w, -d, w, -d], [w, -d, w, d], [-w, d, -w, -d], [-w, d, -.25, d]]; for (const f of F) { const L = Math.hypot(f[2] - f[0], f[3] - f[1]), n = Math.max(2, Math.round(L / .3)); for (let k = 0; k <= n; k++) mb.box(f[0] + (f[2] - f[0]) * k / n, 0, f[1] + (f[3] - f[1]) * k / n, .045, .46 + (k % 3) * .05, .045, K_.wood); for (const y of [.13, .27, .4]) mb.bar([f[0], y, f[1]], [f[2], y, f[3]], .05, K_.woodL); } }
        mb.at(0, 0, 0); }
      const wq = siteNear(v.x + Math.cos(vi) * 2.6, v.y + Math.sin(vi) * 2.6, .55, 3.5, build); if (wq) { occAdd(wq[0], wq[1], .5, OK_.bld, tag); mb.at(wq[0], hAt(wq[0], wq[1]), wq[1], r() * 6.28, OS); mb.cyl(0, 0, 0, .48, .5, 10, K_.stone, .44, K_.dark); mb.box(-.75, 0, 0, .09, 1.7, .09, K_.wood); mb.bar([-.75, 1.65, 0], [.95, 2.25, 0], .07, K_.woodL); mb.bar([-.75, 1.65, 0], [-1.5, 1.38, 0], .09, K_.wood); mb.bar([.95, 2.25, 0], [.2, .7, 0], .025, [.5, .44, .34]); mb.cyl(.2, .5, 0, .13, .22, 6, K_.wood, .11); mb.at(0, 0, 0); }
      const oq = siteNear(v.x + Math.cos(vi + 2.4) * 3.2, v.y + Math.sin(vi + 2.4) * 3.2, .5, 3.5, build); if (oq) { occAdd(oq[0], oq[1], .45, OK_.bld, tag); mb.at(oq[0], hAt(oq[0], oq[1]), oq[1], r() * 6.28, OS); mb.cyl(0, 0, 0, .5, .16, 9, K_.mud2, .46); mb.dome(0, .16, 0, .42, 9, [.7, .52, .36], 1.1, 3); mb.box(0, .2, .4, .22, .2, .06, K_.dark); mb.box(.75, 0, .1, .5, .05, .34, K_.woodL); for (let k = 0; k < 3; k++) mb.cyl(.62 + k * .12, .05, .1, .1, .03, 7, [.86, .74, .5]); mb.at(0, 0, 0); }
      if (t !== 's' && t !== 'd') { const tq = siteNear(v.x + Math.cos(vi + 4.5) * 2.2, v.y + Math.sin(vi + 4.5) * 2.2, .9, 3.5, build); if (tq) late.push(() => { put('broad', tq[0], tq[1], 1.3, 1); mb.at(tq[0], hAt(tq[0], tq[1]), tq[1], vi, OS); mb.box(1.2, 0, 0, 1.3, .22, .9, K_.woodL); carpet(mb, 1.2, .22, 0, 1.2, .8, vi % 4); mb.at(0, 0, 0); }); }
      if (riverD(v.x, v.y) < 16) { let mq = null; for (let k = 0; k < 40 && !mq; k++) { const a = k * .7 + vi, d = 3 + k * .35, x = v.x + Math.cos(a) * d, z = v.y + Math.sin(a) * d, rd = riverD(x, z); if (rd > 1.5 && rd < 2.3 && roadD(x, z) > 2.5 && hAt(x, z) > .5 && slopeAt(x, z, 1) < .5 && !occHit(x, z, 1, OK_.bld | OK_.yard | OK_.wall)) { let bx = 0, bz = 0, best = rd; for (let q = 0; q < 16; q++) { const rx = Math.cos(q * .3927), rz = Math.sin(q * .3927), d2 = riverD(x + rx * .8, z + rz * .8); if (d2 < best) { best = d2; bx = rx; bz = rz; } } if (best < rd) mq = [x, z, Math.atan2(bx, bz)]; } }
        if (mq) { occAdd(mq[0], mq[1], .95, OK_.bld, tag); mb.at(mq[0], hAt(mq[0], mq[1]), mq[1], mq[2], OS); mb.box(0, 0, 0, 1.9, 1.3, 1.6, K_.stone, K_.stoneD); mb.gable(0, 1.3, 0, 2.1, 1.8, .7, K_.thatch, K_.stone); mb.box(-.5, 0, -.815, .44, .9, .05, K_.wood); mb.box(0, .75, .95, .12, .12, .5, K_.wood);
          for (let k = 0; k < 8; k++) { const a = k * .7854, a2 = a + .7854; mb.bar([0, .81, 1.2], [Math.cos(a) * .8, .81 + Math.sin(a) * .8, 1.2], .06, K_.wood); mb.bar([Math.cos(a) * .8, .81 + Math.sin(a) * .8, 1.2], [Math.cos(a2) * .8, .81 + Math.sin(a2) * .8, 1.2], .07, K_.woodL); mb.box(Math.cos(a) * .8, .76 + Math.sin(a) * .8, 1.2, .1, .1, .34, K_.wood); } mb.at(0, 0, 0); } }
    }
    v.ext = ext; if (t !== 's' && t !== 'd') late.push(() => { for (let i = 0; i < 3; i++) { const a = r() * 6.28; put(r() < .6 ? 'poplar' : 'broad', v.x + Math.cos(a) * (ext + .6 + r() * 1.5), v.y + Math.sin(a) * (ext + .6 + r() * 1.5), .7 + r() * .3); } });
  });
  for (const P of W.P) {
    const t = P.ter, wet = P.lon > 48.2 && P.lat < 39.2 && t === 'f' || P.lon < 43.2 && P.lat > 41.3 || (P.lat < 37.6 && P.lon > 48.5 && t === 'f');
    const cnt = Math.round((t === 'f' ? Math.min(3200, P.cells / 5.5) : t === 'm' ? Math.min(800, P.cells / 30) : t === 'h' ? Math.min(480, P.cells / 48) : t === 'p' ? Math.min(220, P.cells / 120) : Math.min(50, P.cells / 500)) * dens), rad = Math.sqrt(P.cells) / 1.25;
    for (let k = 0; k < cnt; k++) for (let tr = 0; tr < 4; tr++) {
      const x = P.x + (rr() * 2 - 1) * rad, z = P.y + (rr() * 2 - 1) * rad; if (x < 4 || z < 4 || x >= Wd - 4 || z >= Hd - 4 || g[(z | 0) * Wd + (x | 0)] !== P.id) continue;
      if (MV.road[cellAt(x, z)] && rr() < .7) continue; const h = hAt(x, z); if (h > 38 || slopeAt(x, z) > 7) continue;
      if (t !== 'f' && fbm(x / 26, z / 26, 2) < .5) continue; // woods grow in clumps
      const q = rr(); let type;
      if (t === 'f') type = wet ? (q < .85 ? 'broad' : 'conifer') : (q < .5 ? 'conifer' : 'broad'); else if (t === 'm') type = h > 24 || q < .75 ? 'conifer' : 'broad'; else if (t === 'h') type = q < .4 ? 'conifer' : q < .85 ? 'broad' : 'bush'; else if (t === 'p') type = q < .55 ? 'broad' : q < .85 ? 'poplar' : 'bush'; else type = 'bush';
      put(type, x, z, (type === 'bush' ? .8 : 1) * (.8 + rr() * .7)); break;
    }
    const np = t === 'm' ? 3 : t === 's' || t === 'd' ? 4 : 10; for (let k = 0; k < np; k++) { const a = rr() * 6.28, d = reach[P.id] + .6 + rr() * 5; put(t === 's' ? 'bush' : rr() < .7 ? 'poplar' : 'broad', P.x + Math.cos(a) * d, P.y + Math.sin(a) * d, .9 + rr() * .5); }
  }
  for (const f of late) f();
  PR.yardMB = Object.values(vb);
  const hgeo = {}; for (const key in cnt) { const gk = key.split('@')[0]; if (!hgeo[gk]) { const mb = new MB(), r = srand(gk.charCodeAt(0) + gk.charCodeAt(gk.length - 1)); mb.box(0, -.9, 0, 1.94, .9, 1.64, K_.mud3); house(mb, gk.slice(0, -1), 0, 0, 0, 1.9, 1.6, 1.5, r); const g = mb.geo(); hgeo[gk] = [g, geoFar(g, .16), geoFar(g, .07), geoFar(g, .09)]; hgeo[gk].forEach(geoWeld); } const im = new THREE.InstancedMesh(hgeo[gk][0], GFX.pmat, cnt[key]), hb = hbox[key]; im.castShadow = false; im.receiveShadow = true; im.boundingSphere = new THREE.Sphere(new THREE.Vector3((hb[0] + hb[2]) / 2, hb[4] / 2, (hb[1] + hb[3]) / 2), Math.hypot(hb[2] - hb[0], hb[3] - hb[1], hb[4]) / 2 + 4); im.matrixAutoUpdate = false; im.userData.g = hgeo[gk]; { const sh = new THREE.InstancedMesh(hgeo[gk][2], GFX.cast, cnt[key]); sh.instanceMatrix = im.instanceMatrix; sh.boundingSphere = im.boundingSphere; sh.castShadow = true; sh.matrixAutoUpdate = false; sh.userData.caster = 1; scene.add(sh); im.userData.sh = sh; } scene.add(im); PR.inst[key] = im; }
  buildTrees(scene, cells); const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Pv = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), col = new THREE.Color();
  buildRibbons(scene, rr); buildClutter(scene);
}
// roads, rivers and ploughed fields as real surfaces lying on the ground
function buildRibbons(scene, rr) {
  const mat = PR.ribMat = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 });
  const strip = (mb, pts, w, lift, c1, c2) => {
    let pl = null, pr = null;
    for (let i = 0; i < pts.length; i++) {
      const p = pts[i], a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)]; let dx = b[0] - a[0], dz = b[1] - a[1]; const l = Math.hypot(dx, dz) || 1; dx /= l; dz /= l;
      const lx = p[0] - dz * w, lz = p[1] + dx * w, rx = p[0] + dz * w, rz = p[1] - dx * w, L = [lx, gAt(lx, lz) + lift, lz], R = [rx, gAt(rx, rz) + lift, rz];
      if (pl) mb.quad(pl, pr, R, L, i % 2 ? c1 : c2); pl = L; pr = R;
    }
  };
  const resamp = (pts, step) => { const out = [pts[0]]; for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], n = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]) / step)); for (let k = 1; k <= n; k++) out.push([a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n]); } return out; };
  const smooth = pts => { let p = pts; for (let it = 0; it < 2; it++) { const q = [p[0]]; for (let i = 0; i + 1 < p.length; i++) { const a = p[i], b = p[i + 1]; q.push([a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25], [a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75]); } q.push(p[p.length - 1]); p = q; } return p; };
  const quads = [new MB(), new MB(), new MB(), new MB()], qi = (x, z) => (x > MAP.W / 2 ? 1 : 0) + (z > MAP.H / 2 ? 2 : 0);
  const C1 = [.74, .64, .46], C2 = [.7, .6, .43];
  // a road is one ribbon two cells wide; its ruts, its worn middle and its ragged verge are drawn by the shader (roadMaterial). aX: across (-1..1), along, a number of its own
  const RW = .98, rcell = new Map(), rmat = roadMaterial(); // cut into squares of 400; neighbours share their vertices
  for (let ri = 0; ri < W.roads.length; ri++) { const pts = resamp(roadLine(ri), 1.2); let pk = null, c = null, last = null, along = nhash(ri, 5) * 40; for (let i = 0; i < pts.length; i++) { const p = pts[i], a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)]; let dx = b[0] - a[0], dz = b[1] - a[1]; const l = Math.hypot(dx, dz) || 1; dx /= l; dz /= l; if (i) along += Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1]);
      const row = [-1, -.5, 0, .5, 1].map(u => { const x = p[0] - dz * RW * u, z = p[1] + dx * RW * u; return [x, gAt(x, z) + .13 - .05 * Math.abs(u), z, u, along, ri % 7]; }), k = ((p[0] / 400) | 0) + ((p[1] / 400) | 0) * 1000, put = R => { for (const q of R) { c.p.push(q[0], q[1], q[2]); c.x.push(q[3], q[4], q[5]); } };
      if (k !== pk) { c = rcell.get(k); if (!c) rcell.set(k, c = { p: [], x: [], i: [] }); pk = k; if (last) put(last); }
      const o = c.p.length / 3; put(row); if (last) for (let j = 0; j < 4; j++) c.i.push(o - 5 + j, o - 4 + j, o + j, o - 4 + j, o + 1 + j, o + j); last = row; } }
  PR.roads = []; for (const c of rcell.values()) { const g = new THREE.BufferGeometry(), n = c.p.length / 3, N = [], C = []; for (let i = 0; i < n; i++) { N.push(0, 1, 0); C.push(1, 1, 1); } g.setAttribute('position', new THREE.Float32BufferAttribute(c.p, 3)); g.setAttribute('normal', packN(N)); g.setAttribute('color', packC(C)); g.setAttribute('aX', new THREE.Float32BufferAttribute(c.x, 3)); g.setIndex(c.i); g.computeBoundingSphere(); const m = new THREE.Mesh(g, rmat); m.receiveShadow = true; m.matrixAutoUpdate = false; scene.add(m); PR.roads.push(m); }
  // a stone bridge wherever a road crosses a river: the deck a little above the water, a parapet on each side
  OCC.bridges = []; { const bm = new MB(), stone = [.62, .58, .5], dk = [.5, .46, .4];
    for (let ri = 0; ri < W.roads.length; ri++) { const pts = resamp(roadLine(ri), .5); let st = -1; for (let i = 0; i <= pts.length; i++) { const wet = i < pts.length && riverD(pts[i][0], pts[i][1]) < 1.9; if (wet && st < 0) st = i; else if (!wet && st >= 0) { const a = pts[Math.max(0, st - 2)], b = pts[Math.min(pts.length - 1, i + 1)], L = Math.hypot(b[0] - a[0], b[1] - a[1]); st = -1; if (L < 1.5 || L > 16) continue; const mx = (a[0] + b[0]) / 2, mz = (a[1] + b[1]) / 2, y0 = (gAt(a[0], a[1]) + gAt(b[0], b[1])) / 2 + .03, ang = -Math.atan2(b[1] - a[1], b[0] - a[0]), W2 = 1.1; if (OCC.bridges.some(q => Math.hypot(q[0] - mx, q[1] - mz) < 2.5)) continue;
      bm.at(mx, y0, mz, ang, 1); const N = 8, np2 = v => Math.max(v, -.9); for (let k = 0; k < N; k++) { const u0 = k / N - .5, u1 = (k + 1) / N - .5, h0 = .34 * Math.cos(u0 * 3.1416), h1 = .34 * Math.cos(u1 * 3.1416); bm.quad([u0 * L, h0, -W2], [u0 * L, h0, W2], [u1 * L, h1, W2], [u1 * L, h1, -W2], k % 2 ? stone : shade(stone, .95)); for (const sd of [-1, 1]) { { const ar = -.25 - .95 * Math.sin((u0 + .5) * 3.1416), ar1 = -.25 - .95 * Math.sin((u1 + .5) * 3.1416); bm.quad([u0 * L, h0 + .3, sd * W2], [u1 * L, h1 + .3, sd * W2], [u1 * L, np2(ar1), sd * W2], [u0 * L, np2(ar), sd * W2], dk); } bm.quad([u0 * L, h0 + .3, sd * (W2 - .14)], [u1 * L, h1 + .3, sd * (W2 - .14)], [u1 * L, h1, sd * (W2 - .14)], [u0 * L, h0, sd * (W2 - .14)], stone); bm.quad([u0 * L, h0 + .3, sd * W2], [u0 * L, h0 + .3, sd * (W2 - .14)], [u1 * L, h1 + .3, sd * (W2 - .14)], [u1 * L, h1 + .3, sd * W2], shade(stone, 1.06)); } }
      for (const sd of [-1, 1]) for (const e of [-.5, .5]) bm.box(e * L, -1.6, sd * (W2 - .07), .34, 2.35, .34, dk); const np = L > 7 ? 2 : 1; for (let q = 1; q <= np; q++) bm.box((q / (np + 1) - .5) * L, -2.4, 0, .7, 2.5, W2 * 2 - .1, dk); bm.at(0, 0, 0); OCC.bridges.push([mx, mz, L / 2 + .3, y0, ang, L]); } } }
    PR.yards = cutMeshes(scene, PR.yardMB, GFX.pmat, 200, 1); cutMeshes(scene, [bm], GFX.pmat, 400, 1); PR.yardMB = null; }
  buildRivers(scene);
  cutMeshes(scene, quads, mat, 400, 0);
  const fm = PR.fieldMat = fieldMaterial(), fb = [new MB(), new MB(), new MB(), new MB()]; for (const m of fb) m.x = [];
  const FCOL = [[.72, .66, .34], [.46, .58, .26], [.6, .5, .3], [.56, .64, .32], [.76, .7, .44], [.4, .52, .24], [.52, .42, .26]];
  const field = (cx, cz, r0, r1, n) => {
    for (let k = 0; k < n; k++) {
      const an = rr() * 6.283, d = r0 + rr() * (r1 - r0), x = cx + Math.cos(an) * d, z = cz + Math.sin(an) * d; if (x < 3 || z < 3 || x > MAP.W - 3 || z > MAP.H - 3) continue; const h0 = hAt(x, z); if (h0 < .7 || h0 > 26) continue;
      const w = 1.1 + rr() * 1.6, l = .8 + rr() * 1.2, a = an + (rr() - .5) * .34, ca = Math.cos(a), sa = Math.sin(a), c = FCOL[(rr() * FCOL.length) | 0], cor = [[-w, -l], [w, -l], [w, l], [-w, l]].map(q => { const px = x + q[0] * ca - q[1] * sa, pz = z + q[0] * sa + q[1] * ca; return [px, hAt(px, pz) + .1, pz]; });
      if (Math.max(...cor.map(q => q[1])) - Math.min(...cor.map(q => q[1])) > .9) continue; const fr = Math.hypot(w, l); if (W.P.some(T => Math.abs(T.x - x) < 24 && Math.abs(T.y - z) < 24 && Math.hypot(T.x - x, T.y - z) < townReach(T) + .6 + fr)) continue; if (cor.some(q => q[1] < .8 || riverD(q[0], q[2]) < .3 || roadD(q[0], q[2]) < .25) || riverD(x, z) < fr * .6 || roadD(x, z) < fr * .5 || occHit(x, z, fr * .8, OK_.bld | OK_.yard | OK_.wall | OK_.field)) continue; const pv = W.grid[(z | 0) * MAP.W + (x | 0)]; if (pv < W.P.length && (Math.hypot(x - W.P[pv].x, z - W.P[pv].y) < townReach(W.P[pv]) + fr || onMarket(W.P[pv], x, z))) continue; occAdd(x, z, fr * .8, OK_.field, 'f');
      const mb = fb[qi(x, z)], crop = (rr() * 4) | 0, tone = .82 + rr() * .36, G3 = 3, gp = [];
      for (let j = 0; j <= G3; j++) for (let i = 0; i <= G3; i++) { const u = (i / G3 * 2 - 1) * w, v = (j / G3 * 2 - 1) * l, px = x + u * ca - v * sa, pz = z + u * sa + v * ca; gp.push([px, hAt(px, pz) + .07, pz, u, v]); }
      for (let j = 0; j < G3; j++) for (let i = 0; i < G3; i++) for (const q of [gp[j * (G3 + 1) + i], gp[(j + 1) * (G3 + 1) + i], gp[j * (G3 + 1) + i + 1], gp[j * (G3 + 1) + i + 1], gp[(j + 1) * (G3 + 1) + i], gp[(j + 1) * (G3 + 1) + i + 1]]) { mb.p.push(q[0], q[1], q[2]); mb.n.push(0, 1, 0); mb.c.push(tone, w, l); mb.x.push(q[3], q[4], crop); }
    }
  };
  const fert = { p: 1, f: .8, h: .6, s: .3, d: .25, m: .2 };
  for (const P of W.P) field(P.x, P.y, townReach(P) + 3.4, townReach(P) + 8 + P.pop0 * .3, Math.round((16 + P.pop0 * 2.5) * fert[P.ter]));
  for (const v of W.vill) field(v.x, v.y, (v.ext || 3) + .8, (v.ext || 3) + 6, Math.round(12 * fert[W.P[v.p].ter]));
  PR.fields = cutMeshes(scene, fb, fm, 400, 0);
}
// burnt villages blacken, improved ones grow
function refreshVillages() {
  if (!G || !G.vill) return; const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Pv = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), col = new THREE.Color(), touched = {};
  for (let vi = 0; vi < W.vill.length; vi++) {
    const st = G.vill[vi], key = st.l + '|' + (st.d ? 1 : 0); if (PR.vkey[vi] === key) continue; PR.vkey[vi] = key; const show = 3 + st.l * 2;
    PR.vh[vi].forEach((h, i) => { const im = PR.inst[h[0]], sc = i < show ? h[6] : 0; Pv.set(h[2], h[3], h[4]); Q.setFromAxisAngle(up, h[5]); S.set(sc, st.d ? sc * .55 : sc, sc); M.compose(Pv, Q, S); im.setMatrixAt(h[1], M); if (st.d) col.setRGB(.16, .13, .12); else col.setRGB(1, 1, 1); im.setColorAt(h[1], col); touched[h[0]] = 1; });
  }
  for (const k in touched) { PR.inst[k].instanceMatrix.needsUpdate = true; if (PR.inst[k].instanceColor) PR.inst[k].instanceColor.needsUpdate = true; }
}
function propsSeason(s) {
  treesSeason(s);
  if (PR.fieldU) PR.fieldU.uSeas.value = s;
}

// the rivers: a surface of moving water lying level in each valley; the land itself makes the shore where it rises out of it
function buildRivers(scene) {
  const pos = [], uv = [], idx = [], tb = []; let nv = 0;
  (OCC.beds || []).forEach((bed, ri) => { if (bed.length < 3) return; const wh = riverW(ri) + 1.5; let len = 0, first = true;
    for (let i = 0; i < bed.length; i++) { const p = bed[i], a = bed[Math.max(0, i - 1)], b = bed[Math.min(bed.length - 1, i + 1)]; let dx = b[0] - a[0], dz = b[1] - a[1]; const l = Math.hypot(dx, dz) || 1; dx /= l; dz /= l; if (i) len += Math.hypot(p[0] - bed[i - 1][0], p[1] - bed[i - 1][1]);
      if (p[2] < -.3) { first = true; continue; } const y = Math.max(.02, p[2] + .3); pos.push(p[0] - dz * wh, y, p[1] + dx * wh, p[0] + dz * wh, y, p[1] - dx * wh); { const f0 = bed[Math.max(0, i - 3)], f1 = bed[Math.min(bed.length - 1, i + 3)], fall = Math.abs(f0[2] - f1[2]) / (Math.hypot(f0[0] - f1[0], f0[1] - f1[1]) || 1); let q = clamp((fall - .035) * 9, 0, 1); for (const B of OCC.bridges || []) { const d = Math.hypot(B[0] - p[0], B[1] - p[1]); if (d < 4) q = Math.max(q, .75 * (1 - d / 4)); } tb.push(q, q); } uv.push(-1, len, 1, len); if (!first) idx.push(nv - 2, nv, nv - 1, nv - 1, nv, nv + 1); first = false; nv += 2; } });
  if (!nv) return; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('aTb', new THREE.Float32BufferAttribute(tb, 1)); g.setIndex(idx);
  const u = PR.riverU = THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { uTime: { value: 0 }, uSunDir: { value: SUN_DIR.clone() }, uTint: { value: new THREE.Vector3(1, 1, 1) } }]);
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: u, fog: true, side: THREE.DoubleSide, transparent: true, depthWrite: false,
    vertexShader: 'attribute float aTb; varying float vTb; varying vec2 vUv; varying vec3 vWp;\n#include <fog_pars_vertex>\nvoid main(){ vTb = aTb; vUv = uv; vWp = (modelMatrix * vec4(position, 1.0)).xyz; vec4 mvPosition = viewMatrix * vec4(vWp, 1.0); vec4 nr = mvPosition; nr.xyz *= 1.0 - min(0.05, 0.55 / length(nr.xyz)); vec4 q = projectionMatrix * nr; gl_Position = projectionMatrix * mvPosition; gl_Position.z = q.z / q.w * gl_Position.w; // drawn as if half a unit nearer: the coarse squares of the land must not bite pieces out of the bank\n#include <fog_vertex>\n}',
    fragmentShader: `uniform float uTime; uniform vec3 uSunDir, uTint; varying float vTb; varying vec2 vUv; varying vec3 vWp; // vTb: how broken the water is, where the bed falls and round the piers of a bridge
#include <common>
#include <fog_pars_fragment>
float rh(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float rn(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(rh(i), rh(i + vec2(1.0, 0.0)), f.x), mix(rh(i + vec2(0.0, 1.0)), rh(i + vec2(1.0, 1.0)), f.x), f.y); }
float wav(vec2 p) { return rn(p) * 0.6 + rn(p * 2.3 + 7.1) * 0.3 + rn(p * 5.1 + 3.3) * 0.1; }
void main() {
  float e = abs(vUv.x), t = uTime * 0.55; vec2 p = vec2(vUv.x * 1.6, vUv.y * 0.55 - t * (1.0 - e * e * 0.55)); // the stream runs fastest in mid-channel
  float h0 = wav(p * 2.2), hx = wav(p * 2.2 + vec2(0.18, 0.0)), hy = wav(p * 2.2 + vec2(0.0, 0.18));
  vec3 n = normalize(vec3((h0 - hx) * 1.6, 1.0, (h0 - hy) * 1.6)), v = normalize(cameraPosition - vWp);
  float fres = pow(1.0 - max(dot(n, v), 0.0), 3.0), spec = pow(max(dot(reflect(-normalize(uSunDir), n), v), 0.0), 60.0);
  float bed = rn(vWp.xz * 3.1) * 0.6 + rn(vWp.xz * 7.3) * 0.4, sh = smoothstep(0.18, 0.62, e + (bed - 0.5) * 0.12); // from the dark of the channel to the gravel under a hand of water
  vec3 deep = vec3(0.02, 0.12, 0.17), mid = vec3(0.05, 0.25, 0.27), grav = vec3(0.3, 0.27, 0.19) * (0.7 + 0.6 * bed);
  vec3 col = mix(mix(deep, mid, smoothstep(0.0, 0.5, sh)), mix(mid, grav, 0.6), smoothstep(0.5, 1.0, sh)) * uTint;
  col = mix(col, vec3(0.5, 0.64, 0.76) * uTint, fres * 0.6 + 0.06) + vec3(1.0, 0.95, 0.8) * spec * 1.1;
  col = mix(col, vec3(0.1, 0.13, 0.07) * uTint, 0.35 * smoothstep(0.38, 0.66, e) * (1.0 - fres)); // the bank mirrored along the edge
  col += smoothstep(0.62, 0.9, wav(vec2(vUv.x * 3.0, vUv.y * 1.4 - t * 1.6))) * 0.1 * (0.4 + e) * uTint;
  float wh = wav(vec2(vUv.x * 4.2, vUv.y * 1.1 - t * 2.6)), foam = smoothstep(0.78 - 0.42 * vTb, 0.95 - 0.3 * vTb, wh) * (0.12 + vTb);
  float lace = smoothstep(0.52, 0.6, e + (wav(vec2(vUv.y * 1.7 - t * 0.3, vUv.x * 2.0)) - 0.5) * 0.1) * (1.0 - smoothstep(0.62, 0.74, e)) * smoothstep(0.45, 0.7, wav(vec2(vUv.y * 2.3 - t * 0.5, 3.0)));
  col = mix(col, vec3(0.86, 0.92, 0.94) * (0.25 + 0.75 * uTint), clamp(foam * 0.8 + lace * 0.1, 0.0, 0.85));
  // the bank is drawn here and not left to where the land happens to cut the water: it wanders in and out, the water thins to nothing over gravel, and a hand's breadth of wet earth lies beyond it
  float px = fwidth(e), bk = 0.6 + (rn(vWp.xz * 0.55) - 0.5) * 0.2 + (rn(vWp.xz * 1.9) - 0.5) * 0.1 + (rn(vWp.xz * 6.0) - 0.5) * 0.035, wa = 1.0 - smoothstep(bk - 0.1 - px, bk + px, e), wet = 1.0 - smoothstep(bk, bk + 0.17, e);
  float al = clamp((mix(0.93, 0.62, smoothstep(bk - 0.3, bk - 0.05, e)) + foam * 0.2) * wa, 0.0, 1.0), rim = smoothstep(bk - 0.075 - px, bk - 0.045, e) * (1.0 - smoothstep(bk - 0.03, bk + px, e)) * smoothstep(0.4, 0.62, rn(vec2(vUv.y * 2.1 - t * 0.4, 5.0))); col = mix(col, vec3(0.8, 0.86, 0.87) * (0.25 + 0.75 * uTint), rim * 0.45);
  float ea = wet * 0.5 * (1.0 - al); gl_FragColor = vec4((col * al + vec3(0.09, 0.065, 0.035) * uTint * ea) / max(al + ea, 0.001), al + ea);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
}` }));
  m.renderOrder = 2; m.matrixAutoUpdate = false; scene.add(m);
}
// a beaten earth road: two ruts, a paler worn crown with grass holding on in the middle, stones and dust along a ragged verge; snow in winter with the ruts showing through
function roadMaterial() {
  const U = PR.fieldU = PR.fieldU || { uSeas: { value: 0 } }, m = new THREE.MeshLambertMaterial({ vertexColors: true, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = 'attribute vec3 aX; varying vec3 vFx; varying vec2 vRw;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vFx = aX; vRw = position.xz;');
    sh.fragmentShader = 'uniform float uSeas; varying vec3 vFx; varying vec2 vRw;\n float fH(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }\n float fN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(fH(i), fH(i + vec2(1., 0.)), f.x), mix(fH(i + vec2(0., 1.)), fH(i + vec2(1., 1.)), f.x), f.y); }\n' + sh.fragmentShader.replace('#include <color_fragment>', `
  { float n1 = fN(vRw * .9), n2 = fN(vRw * 3.1 + 7.), n3 = fN(vRw * 11.), fw = fwidth(vFx.x), fine = clamp(1.4 - fw * 5., 0., 1.);
    float u = vFx.x + (fN(vec2(vFx.y * .35, vFx.z * 9.)) - .5) * .22, a = abs(u), worn = smoothstep(.98, .5, a + (n1 - .5) * .42 + (n2 - .5) * .26 * (.4 + .6 * fine));
    vec3 c = mix(vec3(.36, .25, .125), vec3(.57, .43, .235), smoothstep(.72, .2, a)) * (.84 + .2 * n1 + .14 * n2);
    float rut = smoothstep(.1, .03, abs(a - .27 - .02 * sin(vFx.y * .8))); c *= 1. - .3 * rut * fine * (.6 + .5 * n2); c *= 1. + .16 * fine * smoothstep(.07, .02, abs(a - .38)); // the wheel tracks and the earth thrown up beside them
    vec3 grass = uSeas < .5 ? vec3(.13, .22, .045) : uSeas < 1.5 ? vec3(.24, .22, .07) : vec3(.27, .2, .08); c = mix(c, grass * (.7 + .6 * n3), fine * .75 * smoothstep(.12, .03, a) * smoothstep(.5, .68, n2 * .6 + n1 * .5)); c = mix(c, grass * (.8 + .4 * n3), .55 * smoothstep(.62, .95, a + (n2 - .5) * .3));
    float st = smoothstep(.8, .86, fN(vRw * 7.3 + 31.)) * smoothstep(.35, .7, a) * fine; c = mix(c, vec3(.42, .38, .32) * (.7 + .5 * n3), st); // stones cleared to the side
    if (uSeas > 2.5) c = mix(vec3(.62, .65, .71) * (.92 + .12 * n1), c * .75, clamp(.18 + .62 * rut + .25 * smoothstep(.45, .1, a) * n2, 0., 1.));
    diffuseColor.rgb = c; diffuseColor.a = worn * .97; }`);
  };
  return m;
}
// tilled land: rows of a crop on soil, a ridge round the edge, and the year going round — shoots, ripe grain, stubble and plough, snow
function fieldMaterial() {
  const U = PR.fieldU = PR.fieldU || { uSeas: { value: 0 } }, m = new THREE.MeshLambertMaterial({ vertexColors: true, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 });
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = 'attribute vec3 aX; varying vec3 vFx; varying vec3 vFc;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vFx = aX; vFc = color;');
    sh.fragmentShader = 'uniform float uSeas; varying vec3 vFx; varying vec3 vFc;\n float fH(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }\n float fN(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(fH(i), fH(i + vec2(1., 0.)), f.x), mix(fH(i + vec2(0., 1.)), fH(i + vec2(1., 1.)), f.x), f.y); }\n' + sh.fragmentShader.replace('#include <color_fragment>', `
  { float crop = floor(vFx.z + .5), tone = vFc.r, edge0 = min(vFc.g - abs(vFx.x), vFc.b - abs(vFx.y)); vec2 rb = max(abs(vFx.xy) - vFc.gb + .34, 0.); float edge = min(edge0, .34 - length(rb)) + (fN(vFx.xy * 1.7 + vFc.gb * 9.) - .62) * .3 + (fN(vFx.xy * 6.) - .5) * .09;
    float rw = vFx.y * (crop < 1.5 ? 17. : 11.), fade = clamp(1.3 - fwidth(rw) * .55, 0., 1.), row = mix(.5, smoothstep(-.35, .35, sin(rw)), fade), nz = fN(vFx.xy * 2.3 + crop * 7.) * .6 + fN(vFx.xy * 9. + 3.) * .4;
    vec3 soil = vec3(.2, .135, .08) * (.8 + .5 * nz), c;
    vec3 grain = uSeas < .5 ? vec3(.2, .42, .1) : uSeas < 1.5 ? vec3(.72, .52, .14) : vec3(.56, .46, .24);
    vec3 green = uSeas < 1.5 ? vec3(.13, .36, .09) : vec3(.3, .32, .1);
    float cover = crop < .5 ? (uSeas < .5 ? .5 : uSeas < 1.5 ? .97 : .55) : crop < 1.5 ? (uSeas < 1.5 ? .8 : .5) : crop < 2.5 ? .06 : .9;
    vec3 plant = crop < .5 ? grain : crop < 1.5 ? green : crop < 2.5 ? green : (uSeas < 1.5 ? vec3(.3, .4, .12) : vec3(.5, .42, .2));
    c = mix(soil * (.75 + .35 * row), plant * (.82 + .3 * nz) * (.86 + .2 * row), clamp(cover * (crop > 2.5 ? 1. : (.45 + .75 * row)), 0., 1.));
    c = mix(c, soil * .62, smoothstep(.2, .07, edge));
    if (uSeas > 2.5) c = mix(vec3(.6, .63, .69) * (.9 + .16 * nz), soil * .8, (1. - row) * .22 * fade + .04);
    diffuseColor.rgb = c * tone; diffuseColor.a = smoothstep(0., .13, edge) * smoothstep(0., .05, edge0) * .96; }`);
  };
  return m;
}
