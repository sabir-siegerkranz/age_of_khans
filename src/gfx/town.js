'use strict';
// ===================== TOWNS AND VILLAGES: round forms made round, walls given a surface =====================
{
  const P = MB.prototype, cyl0 = P.cyl;
  // anything with six or more sides is a round thing: shade it smoothly
  P.cyl = function (x, y, z, r, h, n, col, r2, top) {
    if (n < 6 || this.flat) return cyl0.call(this, x, y, z, r, h, n, col, r2, top);
    if (r2 == null) r2 = r; const y1 = y + h, sl = (r - r2) / (h || 1), nl = Math.hypot(1, sl) || 1, ny = sl / nl, nr = 1 / nl;
    for (let i = 0; i < n; i++) {
      const a0 = i / n * 6.2832, a1 = (i + 1) / n * 6.2832, c0 = Math.cos(a0), s0 = Math.sin(a0), c1 = Math.cos(a1), s1 = Math.sin(a1), N0 = [c0 * nr, ny, s0 * nr], N1 = [c1 * nr, ny, s1 * nr];
      const A = [x + c0 * r, y, z + s0 * r], B = [x + c1 * r, y, z + s1 * r], C = [x + c1 * r2, y1, z + s1 * r2], D = [x + c0 * r2, y1, z + s0 * r2];
      if (r2 > .001) { this.tri3(B, A, D, N1, N0, N0, col); this.tri3(B, D, C, N1, N0, N1, col); this.tri(D, [x, y1, z], C, top || col); } else this.tri3(B, A, [x, y1, z], N1, N0, [(N0[0] + N1[0]) / 2, ny, (N0[2] + N1[2]) / 2], col);
    }
  };
  P.dome = function (x, y, z, r, n, col, sq, rings) {
    sq = sq || 1; const big = r * this.k > 1.2, R = big ? 5 : Math.max(3, Math.min(4, rings || 3)), N = big ? Math.max(12, n) : Math.max(7, Math.min(n, 8)), rs = []; for (let k = 0; k <= R; k++) { const a = k / R * 1.5708; rs.push({ c: [x, y + Math.sin(a) * r * sq, z], ru: Math.max(.02, Math.cos(a) * r), u: [1, 0, 0], v: [0, 0, 1] }); }
    this.loft(rs, col, { n: N, open: 1 });
  };
  // a pointed (four-centred) dome, as on a shrine or a great mosque; ribs optional
  P.ogee = function (x, y, z, r, h, col, n, ribs, col2) {
    const rs = [], K = r * this.k > 1.2 ? 9 : 5; for (let k = 0; k <= K; k++) { const t = k / K, rr = r * (t < .12 ? 1 + t * .5 : Math.pow(Math.max(0, Math.cos((t - .12) / .88 * 1.5707)), .72) * 1.06); rs.push({ c: [x, y + h * t, z], ru: Math.max(.02, rr), u: [1, 0, 0], v: [0, 0, 1], col: ribs && k % 2 === 0 && col2 ? col2 : null, f: ribs ? th => 1 + .03 * Math.cos(th * ribs) : null }); }
    this.loft(rs, col, { n: n || 16, open: 1 }); this.cone(x, y + h - .02, z, r * .05, r * .5, 6, K_.gold); this.ell && this.ell(x, y + h + r * .2, z, r * .09, r * .09, r * .09, K_.gold, 6, 3);
  };
}
{
  const P = MB.prototype;
  // a part set within whatever frame the builder already stands in, which is put back afterwards (at() alone forgets it)
  P.sub = function (x, y, z, ang, k, fn) { const o = [this.ox, this.oy, this.oz, this.k, this.cs, this.sn], a0 = Math.atan2(this.sn, this.cs); this.at(o[0] + (x * o[4] + z * o[5]) * o[3], o[1] + y * o[3], o[2] + (-x * o[5] + z * o[4]) * o[3], a0 + (ang || 0), o[3] * (k || 1)); fn(this); [this.ox, this.oy, this.oz, this.k, this.cs, this.sn] = o; return this; };
  // the flat of a pointed arch facing +z, standing on y; y0: how high above it the shape begins
  P.lancet = function (x, y, z, w, h, col, y0) {
    y0 = y0 || 0; const W = w / 2, sp = Math.max(y0, h * .58), q = [[-W, y0], [-W, sp]]; for (let a = 1; a < 5; a++) { const t = a / 5; q.push([-W * Math.cos(t * 1.36) * (1 - t * .05), sp + (h - sp) * Math.sin(t * 1.5708)]); } q.push([0, h]); for (let a = q.length - 2; a >= 0; a--) q.push([-q[a][0], q[a][1]]);
    const m = [x, y + (y0 + h) * .5, z]; for (let a = 0; a < q.length; a++) { const A = q[a], B = q[(a + 1) % q.length]; this.tri(m, [x + B[0], y + B[1], z], [x + A[0], y + A[1], z], col); }
  };
  // two tall leaves of carved wood under a lintel, a lattice above them; aw, ah: the arch they stand in
  P.doorway = function (x, y, zf, aw, ah, lat, sill) {
    const dh = ah * .56, dw = aw * .62, wd = shade(K_.wood, 1.15), dk = shade(K_.wood, .6), t = Math.min(1, aw / 1.2); this.lancet(x, y, zf, aw * .74, ah * .883, lat || K_.woodL, dh + .05 * t); for (let a = -2; a <= 2; a++) this.box(x + a * aw * .115, y + dh + .1 * t, zf + .012, .035 * t, (ah * .84 - dh) * (1 - Math.abs(a) * .24) - .1 * t, .03, dk); for (let a = 1; a <= 2; a++) this.box(x, y + dh + a * ah * .085, zf + .018, aw * (.62 - a * .1), .035 * t, .03, dk);
    this.box(x, y, zf + .007, dw + .16 * t, dh + .08 * t, .03, shade(K_.wood, .75)); for (const q of [-1, 1]) { this.box(x + q * dw * .25, y + .03, zf + .032, dw * .47, dh - .05, .04, wd); for (let a = 0; a < 3; a++) this.box(x + q * dw * .25, y + .1 * t + a * (dh - .12 * t) / 3, zf + .06, dw * .33, (dh - .12 * t) / 3 - .1 * t, .025, shade(wd, a % 2 ? .78 : .86)); this.box(x + q * .06 * t, y + dh * .46, zf + .08, .05 * t, .1 * t, .05, K_.bronze); }
    if (sill !== 0) this.box(x, y - .02, zf + .172, dw + .5 * t, .1, .4, K_.stone);
  };
}
// a slender minaret: tapering shaft, banded, a balcony on corbels, a lantern and its cap
function minaret(mb, x, y, z, h, col, cap, r) {
  r = r || .42; const c2 = shade(col, .86), c3 = shade(col, 1.1), pencil = cap === 'pencil' || cap === 'stone', R = t => r * (1.1 - .32 * t), N = 12;
  mb.cyl(x, y, z, r * 1.62, .42, 8, c2, r * 1.5); mb.cyl(x, y + .42, z, r * 1.45, .3, 8, col, r * 1.12); mb.cyl(x, y + .5, z, r * 1.1, h - .5, N, col, r * .78);
  for (const t of [.24, .5, .76]) { mb.cyl(x, y + h * t - .1, z, R(t) * 1.05, .05, N, c3, R(t) * 1.09); mb.cyl(x, y + h * t - .05, z, R(t) * 1.09, .16, N, pencil ? c2 : K_.teal, R(t) * 1.09); mb.cyl(x, y + h * t + .11, z, R(t) * 1.09, .05, N, c3, R(t) * 1.03); }
  for (let i = 0; i < 4; i++) { const t = .14 + i * .24, a = 1.2 + i * 1.9; mb.box(x + Math.cos(a) * R(t) * .93, y + h * t, z + Math.sin(a) * R(t) * .93, r * .32, .34, r * .32, K_.dark); }
  mb.cyl(x, y + h - .52, z, r * .82, .17, N, c3, r * 1.05); mb.cyl(x, y + h - .35, z, r * 1.0, .17, N, c2, r * 1.32); mb.cyl(x, y + h - .18, z, r * 1.26, .18, N, c3, r * 1.58); mb.cyl(x, y + h, z, r * 1.64, .1, N, c2); // the balcony upon three courses of corbels
  mb.cyl(x, y + h + .1, z, r * 1.5, .26, N, c3, r * 1.5); mb.cyl(x, y + h + .36, z, r * 1.57, .06, N, c2, r * 1.57);
  mb.cyl(x, y + h + .14, z, r * .62, 1.05, 8, col, r * .56); for (let i = 0; i < 4; i++) { const a = i * 1.5708 + .785; mb.box(x + Math.cos(a) * r * .5, y + h + .52, z + Math.sin(a) * r * .5, r * .34, .46, r * .34, K_.dark); } mb.cyl(x, y + h + 1.1, z, r * .66, .09, N, c3, r * .84); mb.cyl(x, y + h + 1.19, z, r * .84, .1, N, c2);
  if (cap === 'stone') { mb.cyl(x, y + h + 1.29, z, r * .8, .75, 10, c2, r * .1); mb.cone(x, y + h + 2.0, z, .06, .4, 5, K_.gold); }
  else if (pencil) { mb.cone(x, y + h + 1.29, z, r * .78, 2.6, 10, K_.lead); mb.cone(x, y + h + 3.8, z, .05, .5, 4, K_.gold); }
  else { mb.ogee(x, y + h + 1.29, z, r * .72, r * 1.7, K_.teal, 8); }
}
// what stands in the middle of a village: not one mosque repeated across the land, but what such places had — a low
// flat-roofed mosque with a wooden porch, a small domed one, a tomb tower over a holy man's grave, a chapel
function villShrine(mb, P, st, r) {
  const q = r(), ch = P.rel === 'ch' || P.rel === 'ar'; if (P.rel === 'bu') return;
  if (ch) { if (q < .5) { church(mb, 0, 0, 0, 1, P.rel, st); return; }
    const c = st === 'rus' ? K_.white : K_.stone; mb.box(0, 0, 0, 2.4, 2.1, 3.6, c, shade(c, .85)); mb.gable(0, 2.1, 0, 2.7, 3.9, 1.1, st === 'rus' ? K_.green : K_.tile, c); mb.box(0, 0, 1.83, .6, 1.2, .05, K_.wood); mb.box(0, 1.45, 1.83, .3, .4, .05, K_.dark); for (const sd of [-1, 1]) mb.box(sd * 1.22, .9, 0, .05, .6, .3, K_.dark);
    mb.box(0, 3.1, 1.5, .9, 1.0, .35, c); mb.box(0, 3.3, 1.5, .4, .5, .4, K_.dark); mb.gable(0, 4.1, 1.5, 1.1, .55, .4, K_.tile, c); cross(mb, 0, 4.5, 1.5); return; }
  if (q < .45) { // the flat-roofed mosque: thick mud walls, a porch on wooden posts, a wooden stand on the roof for the call to prayer
    const c = st === 'aul' ? K_.stone : [K_.mud, K_.mud3, K_.white][(r() * 3) | 0], c2 = shade(c, .85);
    mb.box(0, 0, 0, 3.6, 2.0, 3.0, c, c2); mb.box(0, 2.0, 0, 3.8, .1, 3.2, shade(c, .78)); mb.box(0, 2.1, -1.45, 3.7, .16, .1, c2); for (const sd of [-1, 1]) mb.box(sd * 1.75, 2.1, 0, .1, .16, 2.9, c2);
    mb.box(0, 0, 2.05, 3.5, .14, 1.1, K_.mud2); for (let i = -2; i <= 2; i++) { mb.box(i * .8, .14, 2.45, .1, 1.5, .1, K_.wood); mb.box(i * .8, 1.56, 2.45, .24, .07, .16, K_.woodL); } mb.box(0, 1.63, 2.05, 3.7, .08, 1.2, K_.woodL);
    mb.box(0, 0, 1.515, .6, 1.25, .05, K_.woodL); mb.box(0, 0, 1.53, .44, 1.12, .05, K_.wood); for (const sd of [-1, 1]) { mb.box(sd * 1.1, .7, 1.515, .36, .6, .05, K_.woodL); mb.box(sd * 1.1, .74, 1.53, .26, .5, .05, [.12, .3, .34]); }
    if (st === 'aul') { mb.box(1.3, 0, -1.0, 1.0, 3.6, 1.0, K_.stoneD, K_.stone); mb.box(1.3, 3.6, -1.0, 1.2, .1, 1.2, K_.stone); for (const dx of [-.45, .45]) for (const dz of [-.45, .45]) mb.box(1.3 + dx, 3.7, -1.0 + dz, .1, .6, .1, K_.wood); mb.pyr(1.3, 4.3, -1.0, 1.3, 1.3, .5, K_.wood); }
    else { for (const dx of [-.3, .3]) for (const dz of [-.3, .3]) mb.box(1.1 + dx, 2.1, -.7 + dz, .07, .9, .07, K_.wood); mb.box(1.1, 2.55, -.7, .8, .05, .8, K_.woodL); mb.pyr(1.1, 3.0, -.7, .95, .95, .45, K_.wood); mb.cone(1.1, 3.45, -.7, .05, .3, 4, K_.gold); }
    return; }
  if (q < .72) { // a tomb tower: eight sides of brick or stone under a tall pointed roof
    const c = st === 'aul' || st === 'geo' ? K_.stone : r() < .5 ? K_.brick : K_.mud3, c2 = shade(c, .84);
    mb.cyl(0, 0, 0, 1.75, .3, 8, shade(K_.stone, .95), 1.6); mb.cyl(0, .3, 0, 1.35, 2.5, 8, c, 1.3); mb.cyl(0, 2.8, 0, 1.42, .14, 8, c2, 1.42); mb.cone(0, 2.94, 0, 1.4, 2.1, 8, st === 'pers' ? [.16, .5, .56] : c2); mb.cone(0, 5.0, 0, .05, .3, 4, K_.gold);
    for (let i = 0; i < 8; i++) { const a = i * .7854 + .3927, cx = Math.cos(a), sz = Math.sin(a); if (i === 1) { mb.box(cx * 1.26, .3, sz * 1.26, .5, 1.2, .5, K_.dark); } else mb.box(cx * 1.24, 1.0, sz * 1.24, .16, .9, .16, shade(c, .66)); }
    mb.box(1.95, -.5, 1.2, .5, 1.05, .14, K_.stoneD); mb.box(-1.8, -.5, 1.6, .45, .95, .14, K_.stone); return 'round'; }
  mosque(mb, 0, 0, 0, 1, st);
}
// the mosque of a mountain village: a long flat-roofed house of stone behind a porch of carved posts, and at its corner a square minaret with a wooden gallery. No dome
function auMosque(mb, x, y, z, lvl) {
  const s = 1 + (lvl - 1) * .16, c = shade(K_.stone, 1.08), c2 = shade(c, .84), lt = shade(c, 1.16), rf = shade(K_.earth, 1.12), tr = K_.wood, tl = K_.woodL;
  mb.sub(x, y, z, 0, s, () => { mb.box(0, -.9, .2, 5.0, 1.1, 4.4, K_.stoneD, c);
    mb.box(0, .2, -.4, 4.4, 2.5, 2.7, c, c2); mb.box(0, 2.7, -.4, 4.9, .1, 3.2, tr); mb.box(0, 2.8, -.4, 4.75, .16, 3.05, rf, shade(rf, 1.08)); for (let i = -4; i <= 4; i++) mb.box(i * .52, 2.58, 1.06, .11, .11, .3, tr);
    mb.box(0, .2, 1.4, 4.6, .12, 1.15, K_.stone, lt); for (let i = -2; i <= 2; i++) { const u = i * 1.08; mb.box(u, .32, 1.85, .17, 1.75, .17, tl); mb.box(u, 1.92, 1.85, .5, .11, .22, tr); mb.box(u, 1.82, 1.85, .32, .1, .2, tr); } mb.box(0, 2.03, 1.45, 4.75, .11, 1.2, tr); mb.box(0, 2.14, 1.45, 4.65, .1, 1.1, rf);
    sArch(mb, 0, .32, .97, .9, 1.4, lt, K_.dark, tr); for (const u of [-1.55, 1.55]) { mb.box(u, .82, .96, .58, .84, .06, lt); mb.box(u, .88, .985, .44, .72, .06, K_.dark); mb.box(u, .88, 1.0, .04, .72, .06, tl); }
    for (const q of [-1, 1]) for (const v of [-1.1, .1]) mb.box(q * 2.2, 1.1, v, .07, .8, .42, K_.dark);
    // the minaret: square, drawing in as it rises
    const mh = 5.8 + lvl * .8, W = t => 1.3 * (1 - .28 * t), n = 4; mb.sub(2.55, 0, -1.25, .7854, 1, () => { for (let k = 0; k < n; k++) mb.cyl(0, mh * k / n, 0, W(k / n) * .7071, mh / n, 4, k % 2 ? shade(c, .94) : c, W((k + 1) / n) * .7071); });
    mb.sub(2.55, 0, -1.25, 0, 1, () => { for (const t of [.38, .7]) mb.box(0, mh * t, 0, W(t) + .07, .1, W(t) + .07, lt); for (const t of [.2, .54]) mb.box(0, mh * t, W(t) / 2 + .01, .14, .42, .07, K_.dark);
      mb.box(0, mh, 0, 1.5, .14, 1.5, tr, tl); for (const a of [-1, 0, 1]) for (const b of [-1, 0, 1]) { if (!a && !b) continue; mb.box(a * .66, mh + .14, b * .66, .07, a && b ? 1.15 : .42, .07, tl); } for (const q of [-1, 1]) { mb.box(0, mh + .52, q * .66, 1.38, .06, .08, tr); mb.box(q * .66, mh + .52, 0, .08, .06, 1.38, tr); }
      mb.box(0, mh + .14, 0, .62, 1.15, .62, c, c2); mb.box(0, mh + .14, .32, .26, .66, .04, K_.dark); mb.box(0, mh + 1.29, 0, 1.55, .09, 1.55, tr); mb.pyr(0, mh + 1.38, 0, 1.6, 1.6, 1.05, shade(tr, 1.1)); mb.cone(0, mh + 2.4, 0, .07, .55, 5, K_.gold); mb.ball(0, mh + 2.75, 0, .11, .11, .11, K_.gold, 6); }); });
}
function mosque(mb, x, y, z, lvl, st) {
  if (st === 'aul') return auMosque(mb, x, y, z, lvl);
  const ott = st === 'ott', wall = ott ? K_.stone : lvl >= 3 ? K_.brick : K_.mud3, w2 = shade(wall, .88), dome = ott ? K_.lead : lvl >= 2 ? K_.teal : K_.mud3, tile = [.16, .32, .62], s = 1 + (lvl - 1) * .28, W2 = 2.2 * s;
  mb.box(x, y, z, 4.4 * s, 2.7 * s, 4.4 * s, wall, w2); mb.box(x, y + 2.7 * s, z, 4.6 * s, .16, 4.6 * s, w2);
  // blind arches along the walls
  for (let f = 0; f < 3; f++) mb.sub(x, y, z, (f - 1) * 1.5708 + 3.1416, 1, () => { for (let i = -1; i <= 1; i++) { const u = i * 1.3 * s; mb.lancet(u, .3, W2 + .012, .84 * s, 1.72 * s, shade(wall, 1.08)); mb.lancet(u, .3, W2 + .024, .66 * s, 1.56 * s, shade(wall, .72)); mb.box(u, .3 + .5 * s, W2 + .02, .3 * s, .56 * s, .05, K_.dark); for (const q of [-.07, .07]) mb.box(u + q * s, .3 + .5 * s, W2 + .035, .03, .56 * s, .04, K_.woodL); } });
  // the drum with its windows, and the dome
  mb.cyl(x, y + 2.86 * s, z, 1.95 * s, .9 * s, 14, wall); for (let i = 0; i < 8; i++) { const a = i * .7854 + .39; mb.box(x + Math.cos(a) * 1.93 * s, y + 3.05 * s, z + Math.sin(a) * 1.93 * s, .22, .5 * s, .22, K_.dark); }
  mb.cyl(x, y + 3.76 * s, z, 2.02 * s, .1, 14, lvl >= 2 && !ott ? tile : w2);
  if (ott) { mb.dome(x, y + 3.86 * s, z, 1.95 * s, 16, dome, .9); mb.cone(x, y + 5.6 * s, z, .1, .9, 5, K_.gold); } else mb.ogee(x, y + 3.86 * s, z, 1.9 * s, (lvl >= 2 ? 2.7 : 2.0) * s, dome, 18, lvl >= 2 ? 16 : 0);
  if (lvl >= 2) for (const sx of [-1, 1]) for (const sz of [-1, 1]) mb.dome(x + sx * 1.55 * s, y + 2.86 * s, z + sz * 1.55 * s, .55 * s, 10, ott ? dome : shade(dome, 1.08), .9);
  // the portal: a tall frame of tile about a pointed arch
  const pw = 2.3 * s, ph = 3.7 * s, pz = z + W2 + .3; mb.box(x, y, pz, pw, ph, .6, lvl >= 2 && !ott ? tile : wall, w2); mb.box(x, y + ph, pz, pw + .2, .14, .7, lvl >= 2 && !ott ? K_.teal : w2);
  { // the arch steps back into its shade; in it two tall leaves of carved wood under a lintel, and over them a lattice that lets in the light
    const aw = pw * .6, ah = ph * .82, zf = pz + .305, rich = lvl >= 2 && !ott;
    mb.lancet(x, y, zf + .012, aw * 1.14, ah * 1.063, rich ? K_.teal : shade(wall, 1.12)); mb.lancet(x, y, zf + .024, aw, ah, shade(wall, .55)); mb.lancet(x, y, zf + .036, aw * .88, ah * .946, shade(wall, .36)); mb.doorway(x, y, zf + .048, aw, ah, rich ? [.2, .42, .6] : 0);
    for (const q of [-1, 1]) mb.box(x + q * (pw / 2 - .12), y, pz + .32, .16, ph, .05, rich ? K_.teal : w2); }
  const mh = (5.5 + lvl * 1.3) * (ott ? 1.25 : 1), mp = [[2.5, 2.5], [-2.5, 2.5], [2.5, -2.5], [-2.5, -2.5]], n = lvl === 1 ? 1 : lvl === 2 ? 2 : 4;
  for (let i = 0; i < n; i++) minaret(mb, x + mp[i][0] * s, y, z + mp[i][1] * s, mh, ott ? K_.stone : lvl >= 2 ? K_.brick : K_.mud3, ott ? 'pencil' : 'dome');
  if (lvl >= 3) { mb.box(x - 5.2 * s, y, z, 3.4, 2, 3.8, wall, w2); mb.dome(x - 5.2 * s, y + 2, z, 1.3, 12, dome, .9); for (let i = -1; i <= 1; i++) mb.box(x - 5.2 * s + i * 1.0, y + .2, z + 1.92, .5, 1.2, .05, K_.dark); }
}
// walls with a batter, round towers crowned with merlons, and a gate between two of them
// where the roads come to a town's wall: the angles (seen from its middle) at which a gate must stand; the south gate, before the market, is always there
function townGates(p, Rw) {
  const P = W.P[p], out = [1.5708], lim = Rw + 3;
  for (let ri = 0; ri < W.roads.length; ri++) { const L = roadLine(ri); if (L.length < 2) continue; const A = L[0], B = L[L.length - 1]; if (Math.min(Math.hypot(A[0] - P.x, A[1] - P.y), Math.hypot(B[0] - P.x, B[1] - P.y)) > lim && !L.some((q, i) => i % 6 === 0 && Math.abs(q[0] - P.x) < lim && Math.abs(q[1] - P.y) < lim)) continue;
    for (let i = 1; i < L.length; i++) { const d0 = Math.hypot(L[i - 1][0] - P.x, L[i - 1][1] - P.y) - Rw, d1 = Math.hypot(L[i][0] - P.x, L[i][1] - P.y) - Rw; if (d0 * d1 > 0 || d0 === d1) continue; const t = d0 / (d0 - d1), a = Math.atan2(L[i - 1][1] + (L[i][1] - L[i - 1][1]) * t - P.y, L[i - 1][0] + (L[i][0] - L[i - 1][0]) * t - P.x); if (!out.some(g => Math.abs(Math.atan2(Math.sin(g - a), Math.cos(g - a))) < .5)) out.push(a); } }
  return out;
}
// the line of a town's wall: no two alike — the number of its sides, their unequal length, the way it bulges toward the road or the river. It never comes nearer than R, so whatever was built inside stays inside
// the great towns keep the outline they really had, as far as a small ring of walls can say it: how far the wall stands at each bearing, as a share of the common radius (tools/authenticity.md)
function townPlan(p) {
  const P = W.P[p], C = CT.plans || (CT.plans = {}); if (p in C) return C[p]; const near = f => { for (let d = 8; d < 110; d += 2) { let b = null, bv = 0; for (let i = 0; i < 48; i++) { const a = i / 48 * 6.2832, v = f(P.x + Math.cos(a) * d, P.y + Math.sin(a) * d); if (v > bv) { bv = v; b = a; } } if (b != null) return b; } return null; }, sea = () => near((x, y) => hAt(x, y) < -.4 ? -hAt(x, y) : 0), river = () => near((x, y) => riverD(x, y) < 1 ? 1 : 0), sq = (a, ax, l, w, e) => Math.pow(Math.pow(Math.abs(Math.cos(a - ax)) / l, e) + Math.pow(Math.abs(Math.sin(a - ax)) / w, e), -1 / e); let f = null;
  if (P.key === 'Derbent') { const s = sea(); if (s != null) { f = a => sq(a, s, 1.17, .74, 5); f.keep = s + 3.1416; } } // two long walls from the citadel down to the shore
  else if (P.key === 'Baku') { const s = sea(); if (s != null) f = a => 1.08 - .24 * Math.pow(Math.max(0, Math.cos(a - s)), 3) + .04 * Math.sin(a * 3 + 1); } // round to landward, cut off along the water
  else if (P.key === 'Tiflis') { const s = river(); if (s != null) f = a => sq(a, s + 1.5708, 1.18, .84, 2.6) + .03 * Math.sin(a * 5); } // strung out along the Kura
  else if (P.key === 'Tabriz') f = a => sq(a, .22, 1.0, .96, 6) * .98;
  else if (P.key === 'Shusha') f = a => 1.02 + .1 * Math.cos(2 * a - .5) + .07 * Math.sin(3 * a + .6) + .035 * Math.sin(7 * a); // it follows the edge of its rock
  return C[p] = f;
}
function wallPts(st, R, fort) {
  if (CT.plan && st !== 'rus') { const n = 14, o = []; for (let i = 0; i < n; i++) { const a = (i + .5) / n * 6.2832, q = R * CT.plan(a) * 1.02; o.push([Math.cos(a) * q, Math.sin(a) * q]); } return o; }
  const rus = st === 'rus', sd = CT.wallSeed || 0, h = (a, b) => nhash(sd * 31 + a, sd * 17 + b), n = rus ? 10 : (fort >= 3 ? 10 : 8) + (((h(1, 2) * 4) | 0) - 1), pts = [], ax = h(3, 4) * 3.1416, el = rus ? 0 : .03 + .09 * h(5, 6);
  for (let i = 0; i < n; i++) { const jit = rus ? 0 : (h(i + 9, 7) - .5) * .32 / n * 6.283, a = i / n * 6.283 + (rus ? 0 : 3.1416 / n) + jit, inner = rus ? 1 : 1 / Math.cos(3.1416 / n) * .985, rr = rus ? (i % 2 ? R * .78 : R * 1.22) : R * Math.max(1, (inner * .97 + el * (1 + Math.cos(2 * (a - ax))) * .8 + .055 * h(i, 21))); pts.push([Math.cos(a) * rr, Math.sin(a) * rr]); }
  return pts;
}
// how far a town reaches from its middle, in map units: toward a point, and at its widest
function wallReach(p, x, y) { const w = CT.wp && CT.wp[p]; return w ? wallAt(w, Math.atan2(y - W.P[p].y, x - W.P[p].x)) * OS : (CT.R[p] || 4); }
// the same, for who asks thousands of times in one picture (the way of a march): the wall measured once in 512 directions and kept with it
function wallNear(p, x, y) { const w = CT.wp && CT.wp[p]; if (!w) return CT.R[p] || 4; const t = w.near || (w.near = Float32Array.from({ length: 512 }, (v, i) => wallAt(w, (i + .5) / 512 * 6.28318 - 3.14159) * OS)); return t[((Math.atan2(y - W.P[p].y, x - W.P[p].x) + 3.14159) / 6.28318 * 512) & 511]; }
function wallMax(p) { const w = CT.wp && CT.wp[p]; if (!w) return CT.R[p] || 4; if (w.far == null) w.far = Math.max(...w.map(q => Math.hypot(q[0], q[1]))) * OS; return w.far; } // kept with the wall itself: a new wall is a new list
// where the ray from the middle of the town at the bearing a meets the wall
function wallAt(pts, a) { const dx = Math.cos(a), dz = Math.sin(a); for (let i = 0; i < pts.length; i++) { const A = pts[i], B = pts[(i + 1) % pts.length], ex = B[0] - A[0], ez = B[1] - A[1], den = ex * dz - ez * dx; if (Math.abs(den) < 1e-6) continue; const u = -(A[0] * dz - A[1] * dx) / den, x = A[0] + ex * u, z = A[1] + ez * u; if (u >= 0 && u <= 1 && x * dx + z * dz > 0) return Math.hypot(x, z); } return Math.hypot(pts[0][0], pts[0][1]); }
// one merlon: a slab w wide and h high with a head drawn in to a blunt point, a loophole through it, a cap paler than the wall. (ux, uz) is the way the wall runs, its outer face looks to (-uz, ux)
function merlon(mb, x, y, z, ux, uz, w, h, t, col, cap) {
  if (GFX.q === 0) { const n = Math.abs(ux) > .7 ? [w, t] : [t, w]; return mb.box(x, y, z, n[0], h * .8, n[1], col, cap); }
  y -= .04; // its foot stands in the wall, not on it
  const F = [[-w / 2, 0], [w / 2, 0], [w / 2, h * .58], [w * .3, h * .86], [0, h], [-w * .3, h * .86], [-w / 2, h * .58]], at = (q, v) => [x + ux * q[0] - uz * v, y + q[1], z + uz * q[0] + ux * v], a = F.map(q => at(q, t / 2)), b = F.map(q => at(q, -t / 2)), s = w * .07;
  for (let k = 1; k < 6; k++) { mb.tri(a[0], a[k], a[k + 1], col); mb.tri(b[0], b[k + 1], b[k], col); }
  for (let k = 1; k < 7; k++) { const e = (k + 1) % 7; mb.quad(a[k], b[k], b[e], a[e], k === 1 || k === 6 ? col : cap); }
  mb.quad(at([-s, h * .2], t / 2 + .012), at([s, h * .2], t / 2 + .012), at([s, h * .56], t / 2 + .012), at([-s, h * .56], t / 2 + .012), K_.dark);
}
function walls(mb, st, R, fort, r, ox, oz, oy, gates) {
  if (st === 'yurt') { // no walls on the steppe: a wattle fence against wolves and wind, open wherever a road comes in
    const n = Math.round(R * 6.283 / 1.15), P = i => { const a = i / n * 6.2832; return [ox + Math.cos(a) * R, oz + Math.sin(a) * R, a]; }, open = a => (gates || [1.5708]).some(g => Math.abs(Math.atan2(Math.sin(a - g), Math.cos(a - g))) * R < 1.9);
    for (let i = 0; i < n; i++) { const A = P(i), B = P(i + 1), am = (i + .5) / n * 6.2832; if (open(am)) continue; const h = .92 + nhash(i, 77) * .22, c = Math.cos(am), s = Math.sin(am); for (let k = 0; k < 3; k++) { const t = k / 3; mb.bar([A[0] + (B[0] - A[0]) * t, oy - .1, A[1] + (B[1] - A[1]) * t], [A[0] + (B[0] - A[0]) * t, oy + h + (k % 2) * .13, A[1] + (B[1] - A[1]) * t], .085, k ? K_.woodL : K_.wood); }
      for (let k = 0; k < 6; k++) { const y = oy + .1 + k * h * .16, o = (k % 2 ? 1 : -1) * .045; mb.bar([A[0] + c * o, y, A[1] + s * o], [B[0] - c * o, y + (nhash(i, k) - .5) * .05, B[1] - s * o], .1, shade(K_.woodL, .78 + ((i + k) % 3) * .12)); } }
    for (const g of (gates || [1.5708])) for (const q of [-1, 1]) { const a = g + q * 2.0 / R, x = ox + Math.cos(a) * R, z = oz + Math.sin(a) * R; mb.cyl(x, oy - .1, z, .13, 2.5, 6, K_.wood, .1); mb.tri([x, oy + 2.35, z], [x, oy + 1.75, z], [x - Math.sin(g) * .9, oy + 2.0, z + Math.cos(g) * .9], q > 0 ? K_.cloth1 : K_.white); } return; }
  const rus = st === 'rus', pts = wallPts(st, R, fort), n = pts.length, h0 = rus ? 1.5 : 1.3 + fort * .75, th = rus ? 2.2 : .8 + fort * .12;
  const col = CT.wallCol ? CT.wallCol : rus ? K_.earth : st === 'pers' ? (CT.ashlar ? [.65, .637, .61] : fort >= 3 ? [.7, .52, .39] : K_.mud2) : st === 'aul' ? K_.stoneD : K_.stone, cd = shade(col, .85), cl = shade(col, 1.07);
  for (let i = 0; i < n; i++) {
    const a = pts[i], b = pts[(i + 1) % n], mx = (a[0] + b[0]) / 2, mz = (a[1] + b[1]) / 2, L = Math.hypot(b[0] - a[0], b[1] - a[1]), ang = -Math.atan2(b[1] - a[1], b[0] - a[0]); const h = h0 + (i % 3) * .016 + (i % 2) * .007; // no two neighbouring curtains end in one plane (they would flicker where they meet)
    mb.at(ox + mx, oy, oz + mz, ang); const gs = []; for (const g of (gates || [1.5708])) { const dx = Math.cos(g), dz = Math.sin(g), ex = b[0] - a[0], ez = b[1] - a[1], den = ex * dz - ez * dx; if (Math.abs(den) < 1e-6) continue; const u = -(a[0] * dz - a[1] * dx) / den; if (u < 0 || u >= 1 || (a[0] + ex * u) * dx + (a[1] + ez * u) * dz <= 0) continue; const room = Math.max(0, L / 2 - 3.4); gs.push(clamp((u - .5) * L, -room, room)); }
    if (rus) { // an earthen rampart with sloping faces and a palisade of sharpened stakes along its crest
      // the foot is faced with courses of dressed stone, the slope above it and the walk are sodded
      const t0 = th * .85, t1 = th * .42, hs = h * .56, z = y => t0 - (t0 - t1) * y / h, sod = [[.33, .4, .17], [.4, .45, .19], [.29, .36, .16], [.46, .46, .22]], face = (x0, x1, y0, y1, q, c, o) => mb.quad([x0, y0, q * (z(y0) + o)], [x1, y0, q * (z(y0) + o)], [x1, y1, q * (z(y1) + o)], [x0, y1, q * (z(y1) + o)], c);
      for (const q of [-1, 1]) { face(-L / 2, L / 2, 0, hs, q, [.34, .32, .28], 0); for (let j = 0; j < 3; j++) { const y0 = j * hs / 3 + .025, y1 = (j + 1) * hs / 3 - .02; for (let x = -L / 2, k = 0; x < L / 2 - .05; k++) { const w = k === 0 && j % 2 ? .45 : .8 + nhash(i * 9 + k, j * 5 + q) * .45, x1 = Math.min(L / 2, x + w); face(x + .03, x1 - .03, y0, y1, q, shade(K_.stone, .78 + nhash(k * 7 + i, j + q * 3) * .3), .025); x = x1; } }
        const m = Math.max(2, Math.round(L / 1.2)); for (let k = 0; k < m; k++) face(-L / 2 + k * L / m, -L / 2 + (k + 1) * L / m, hs, h, q, sod[(k * 3 + i + (q > 0 ? 1 : 0)) % 4], 0);
        mb.box(0, hs - .06, q * (z(hs) + .03), L, .13 + (i % 2) * .022 + (i % 3) * .009 + (q > 0 ? .038 : 0), .16, shade(K_.stone, 1.1)); } mb.box(0, h - .02, 0, L, .04, t1 * 2, sod[1]);
      const m = Math.max(3, Math.floor(L / .62)); for (let k = 0; k < m; k++) { const px = -L / 2 + (k + .5) * L / m; if (gs.some(g => Math.abs(g - px) < 1.9)) continue; mb.box(px, h, t1 * .55, .3, .8 + (k % 3) * .05, .24, k % 2 ? K_.woodL : K_.wood); mb.pyr(px, h + .8 + (k % 3) * .05, t1 * .55, .3, .24, .26, K_.woodL); } }
    else { // a curtain that leans back from a wider foot, with a walk and a parapet on top
      const t0 = th * .72, t1 = th * .5; for (const q of [-1, 1]) mb.quad([-L / 2, 0, q * t0], [L / 2, 0, q * t0], [L / 2, h, q * t1], [-L / 2, h, q * t1], q > 0 ? col : cd); mb.box(0, h - .02, 0, L, .04, t1 * 2, cd);
      mb.box(0, h, t1 - .085, L, .34, .2, col, cd); const m = Math.max(2, Math.floor(L / 1.1)); for (let k = 0; k < m; k++) merlon(mb, -L / 2 + (k + .5) * L / m, h + .34, t1 - .085, 1, 0, L / m * .62, .56, .18, col, cl); mb.box(0, h + .3, t1 - .085, L, .05, .27, cl);
      for (let k = 1; k < Math.floor(L / 3); k++) mb.box(-L / 2 + k * 3, h * .45, t0 * .86 + .02, .12, h * .22, .05, K_.dark); }
    for (const gs0 of gs) { mb.at(ox + mx + (b[0] - a[0]) / L * gs0, oy, oz + mz + (b[1] - a[1]) / L * gs0, ang); const gC = rus ? K_.white : col, gL = rus ? shade(K_.white, 1.04) : cl, gD = rus ? K_.green : cd, gh = h + 1.9 + gs.indexOf(gs0) * .013, gw = 3.4; mb.box(0, 0, 0, gw, gh, th + 1.0, gL, gD); mb.box(0, gh, 0, gw + .3, .2, th + 1.2, gD); for (let k = 0; k < 4; k++) if (rus) mb.box(-gw / 2 + .45 + k * (gw - .9) / 3, gh + .2, th / 2 + .35, .5, .45, .25, gC); else merlon(mb, -gw / 2 + .45 + k * (gw - .9) / 3, gh + .2, th / 2 + .35, 1, 0, .6, .6, .25, gC, gL);
      const zf = th / 2 + .51, aw = 1.7, ah = h * 1.15 + .5, N = 6; mb.box(0, 0, zf, aw, ah * .6, .04, K_.dark); for (let k = 0; k < N; k++) { const u0 = k / N, u1 = (k + 1) / N, w0 = aw / 2 * Math.cos(u0 * 1.5708), w1 = aw / 2 * Math.cos(u1 * 1.5708), y0 = ah * (.6 + .4 * Math.sin(u0 * 1.5708)), y1 = ah * (.6 + .4 * Math.sin(u1 * 1.5708)); mb.quad([-w0, y0, zf + .02], [w0, y0, zf + .02], [w1, y1, zf + .02], [-w1, y1, zf + .02], K_.dark); }
      for (const q of [-1, 1]) { mb.box(q * aw * .24, 0, zf + .03, aw * .44, ah * .58, .03, K_.wood); for (let k = 0; k < 3; k++) mb.box(q * aw * .24, .25 + k * ah * .18, zf + .05, aw * .4, .05, .02, K_.dark); mb.cyl(q * (gw / 2 + .2), 0, th / 2 + .2, .75, gh + .9, 10, gC, .62); mb.cyl(q * (gw / 2 + .2), gh + .9, th / 2 + .2, .78, .12, 10, gD, .78); for (let k = 0; k < 6; k++) mb.box(q * (gw / 2 + .2) + Math.cos(k * 1.047) * .62, gh + 1.02, th / 2 + .2 + Math.sin(k * 1.047) * .62, .26, .34, .26, gC); } }
    mb.at(0, 0, 0);
    if (rus) { if (i % 2 === 0) { mb.cyl(ox + a[0], oy, oz + a[1], 1.55, h * .58, 8, shade(K_.stone, .9), 1.35); mb.cyl(ox + a[0], oy + h * .58, oz + a[1], 1.42, .14, 8, shade(K_.stone, 1.1), 1.42); mb.cyl(ox + a[0], oy + h * .58 + .14, oz + a[1], 1.3, h * .42 + .36, 8, [.35, .42, .18], 1.05); } }
    else if (CT.drum) { // Gəncə: fat round towers of brick, belted with pale courses, each under a low brick cap
      const tr = 1.35 + fort * .24, tx = ox + a[0], tz = oz + a[1], th2 = h + 2.0, pale = [.9, .8, .64];
      mb.cyl(tx, oy, tz, tr * 1.14, th2 * .22, 12, cd, tr); mb.cyl(tx, oy + th2 * .22, tz, tr, th2 * .78, 12, col, tr * .94); for (const q of [.5, .74]) mb.cyl(tx, oy + th2 * q, tz, tr * 1.01, .16, 12, pale, tr * 1.0);
      mb.cyl(tx, oy + th2, tz, tr * 1.12, .24, 12, pale, tr * 1.12); mb.dome(tx, oy + th2 + .24, tz, tr * .98, 12, shade(col, .92), .68, 3); mb.cone(tx, oy + th2 + .2 + tr * .64, tz, .08, .6, 5, K_.gold);
      for (let k = 0; k < 4; k++) { const an = k * 1.57 + i; mb.box(tx + Math.cos(an) * tr * .93, oy + th2 * .58, tz + Math.sin(an) * tr * .93, .18, .5, .18, K_.dark); } }
    else { const tr = .95 + fort * .22, tx = ox + a[0], tz = oz + a[1], th2 = h + 1.5;
      mb.cyl(tx, oy, tz, tr * 1.18, th2 * .3, 9, cd, tr); mb.cyl(tx, oy + th2 * .3, tz, tr, th2 * .7, 9, col, tr * .9); mb.cyl(tx, oy + th2, tz, tr * 1.04, .14, 9, cd, tr * 1.04);
      for (let k = 0; k < 3; k++) { const an = k * 2.09 + i; mb.box(tx + Math.cos(an) * tr * .95, oy + th2 * .55, tz + Math.sin(an) * tr * .95, .14, .42, .14, K_.dark); }
      if (st === 'geo' || st === 'ott') mb.cone(tx, oy + th2 + .14, tz, tr * 1.2, 1.7, 12, st === 'geo' ? K_.tile : K_.lead);
      else for (let k = 0; k < 8; k++) { const c = Math.cos(k * .7854), s = Math.sin(k * .7854); merlon(mb, tx + c * tr * .92, oy + th2 + .14, tz + s * tr * .92, s, -c, tr * .5, .58, .18, col, cl); } }
  }
}
// ---------- the surface of built things: plaster that is not one flat colour, courses of brick, tiles on a roof ----------
function townMaterial(m) {
  m.onBeforeCompile = sh => {
    sh.uniforms.uNight = DAY.night; sh.uniforms.tNoise = { value: NOISE.t }; sh.uniforms.uSnow = PR.treeU.uSnow; sh.uniforms.uAut = PR.treeU.uAut;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp; varying vec3 vWn;')
      .replace('#include <begin_vertex>', `#include <begin_vertex>
      #ifdef USE_INSTANCING
        vWp = (modelMatrix * instanceMatrix * vec4(transformed, 1.0)).xyz; vWn = normalize(mat3(modelMatrix) * mat3(instanceMatrix) * objectNormal);
      #else
        vWp = (modelMatrix * vec4(transformed, 1.0)).xyz; vWn = normalize(mat3(modelMatrix) * objectNormal);
      #endif`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
      varying vec3 vWp; varying vec3 vWn; uniform sampler2D tNoise; uniform float uNight, uSnow, uAut; vec3 twLamp;
      float twH(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
      ${NOISE.glsl3('twN')}`)
      .replace('#include <color_fragment>', `#include <color_fragment>
      { vec3 q = vWp; float up = abs(vWn.y), big = twN(q * 1.3), mid = twN(q * 4.5), fine = twN(q * 15.0), g = 1.0; vec3 c = diffuseColor.rgb;
        float lum = dot(c, vec3(0.3, 0.59, 0.11)), sat = max(c.r, max(c.g, c.b)) - min(c.r, min(c.g, c.b));
        float rd = c.r - c.g * 1.45, clo = max(step(c.g * 1.15, c.b) * step(0.095, rd), step(0.05, min(c.b - c.r * 1.25, c.b - 0.1)) * step(c.g, c.r * 1.15)), // crimson and indigo are cloth: no brick is so cold and no tile so violet
          redish = step(0.095, rd) * step(0.12, c.r) * (1.0 - clo), wood = step(0.018, rd) * (1.0 - redish) * (1.0 - clo), stone = step(sat, 0.08) * step(0.12, lum), green = step(c.r * 1.1, c.g);
        float dark = step(lum, 0.03);                                               // doors and windows: leave them be
        vec2 hn = normalize(vWn.xz + vec2(1e-5)); float curved = step(1e-4, fwidth(vWn.x) + fwidth(vWn.z)), al = mix(dot(q.xz, vec2(-hn.y, hn.x)), atan(vWn.z, vWn.x) * 1.1, curved), px = max(fwidth(q.y), length(fwidth(q.xz)) * 0.7); // al: the way along the wall, whichever way it faces
        if (up < 0.55) { g = 0.88 + big * 0.15 + mid * 0.07 + fine * 0.05;
          float adobe = (1.0 - clo) * (1.0 - stone) * (1.0 - redish) * (1.0 - wood) * (1.0 - green) * step(0.1, lum) * step(c.b, c.r), F = stone > 0.5 ? 6.5 : redish > 0.5 ? 13.0 : 10.0, see = clamp(1.5 - px * F * 2.6, 0.0, 1.0);
          float ry = q.y * F, rn = floor(ry), ax = al * F * (stone > 0.5 ? 0.52 : 0.42) + twH(vec3(rn, 5.0, 2.0)), bn = floor(ax), fy = fract(ry), fx = fract(ax), bh = twH(vec3(bn, rn, 1.0)), jw = 0.09 + 0.04 * fine;
          float joint = max(max(smoothstep(jw, 0.0, fy), smoothstep(1.0 - jw, 1.0, fy)), max(smoothstep(jw * 0.5, 0.0, fx), smoothstep(1.0 - jw * 0.5, 1.0, fx))), lip = smoothstep(0.7, 0.88, fy) - smoothstep(0.3, 0.1, fy); // each block catches the light on its upper edge and shades itself below
          float mas = max(stone, redish); g += see * mas * ((bh - 0.5) * 0.3 + lip * 0.07 - joint * (stone > 0.5 ? 0.3 : 0.24)); c = mix(c, c * mix(vec3(0.9, 0.95, 1.05), vec3(1.1, 1.0, 0.86), twH(vec3(bn, rn, 7.0))), see * mas * 0.8);
          if (adobe > 0.5) { // what follows belongs to plastered walls alone, and straw and cracks to those near enough to show them
          float age = twN(q * 0.21 + 31.0), pl = mix(twN(q * 0.75 + 9.0), twN(q * 1.7 + 21.0), smoothstep(0.35, 0.65, twN(q * 0.3 + 3.0))) * 0.72 + mid * 0.2 + fine * 0.08, lim = mix(0.78, 0.54, smoothstep(0.3, 0.7, age)), peel = adobe * smoothstep(lim, lim + 0.03, pl), thin = adobe * smoothstep(lim - 0.09, lim, pl) * (1.0 - peel); // one stretch of wall is sound, the next has shed its plaster: how much goes by the age of the stretch, and round each scar the coat is worn thin
          c = mix(c, c * mix(vec3(0.84, 0.72, 0.6), vec3(0.74, 0.66, 0.58), bh) * (0.88 + 0.26 * bh * see), peel); c = mix(c, c * vec3(0.93, 0.87, 0.8), thin * 0.8); g += see * (peel + thin * 0.35) * (lip * 0.08 - joint * 0.26); g -= adobe * 0.15 * smoothstep(lim - 0.018, lim, pl) * (1.0 - smoothstep(lim, lim + 0.03, pl)); // the mud brick beneath, with a shadow under the broken edge
          float mend = adobe * (1.0 - peel) * smoothstep(0.66, 0.69, twN(q * 0.85 + 57.0) * 0.8 + mid * 0.2); c = mix(c, mix(c, vec3(dot(c, vec3(0.333))), 0.22) * 1.1, mend * 0.7); // and here and there a newer coat, paler than the old
          if (px * 34.0 < 1.4) { float straw = smoothstep(0.74, 0.84, twN(vec3(al * 46.0, q.y * 21.0, 3.0))) * clamp(1.4 - px * 34.0, 0.0, 1.0); g += adobe * (1.0 - peel) * straw * 0.13; } // chopped straw in the plaster
          if (px * 20.0 < 1.4) { float cr = abs(twN(vec3(al * 3.1, q.y * 2.3, 1.0)) - 0.5); g -= adobe * (1.0 - peel) * 0.2 * smoothstep(0.014, 0.004, cr) * smoothstep(0.45, 0.7, big) * clamp(1.4 - px * 20.0, 0.0, 1.0); } }
          if (wood > 0.5) { float gr = twN(vec3(al * 38.0, q.y * 3.0, 2.0)), pk = abs(fract(al * 9.0) - 0.5); g = 0.82 + 0.3 * gr * clamp(1.4 - px * 26.0, 0.0, 1.0) + 0.1 * mid - 0.22 * smoothstep(0.45, 0.49, pk) * clamp(1.4 - px * 18.0, 0.0, 1.0); }
          g -= (1.0 - wood) * smoothstep(0.55, 0.9, twN(vec3(al * 4.5, q.y * 0.5, 1.0))) * 0.1;                                                                         // rain streaks
        } else { g = 0.9 + big * 0.12 + fine * 0.07;                                  // a roof or a yard
          float sl = q.y / max(0.2, sqrt(max(0.0, 1.0 - up * up)));
          if (redish > 0.5 && up < 0.97) { float cx = al * 7.5, ry = sl * 4.2 + 0.12 * sin(floor(cx) * 2.4), se = clamp(1.5 - px * 16.0, 0.0, 1.0), tone = twH(vec3(floor(cx), floor(ry), 4.0)), wv = cos((fract(cx) - 0.5) * 6.2832); // pantiles: rounded rows running down the slope, each tile lapping the next, no two fired alike
            g *= 1.0 + se * (0.2 * wv - 0.05 - 0.34 * smoothstep(0.8, 0.98, fract(ry)) + 0.1 * smoothstep(0.25, 0.02, fract(ry)) + (tone - 0.5) * 0.34); c = mix(c, c * vec3(0.8, 0.92, 1.0), 0.5 * smoothstep(0.55, 0.75, big * 0.6 + mid * 0.4)); c = mix(c, vec3(0.2, 0.19, 0.09) * (0.8 + 0.5 * fine), 0.3 * smoothstep(0.62, 0.78, twN(q * 2.1 + 4.0) * 0.7 + fine * 0.3)); }
          else if (up < 0.95 && lum > 0.06) { if (px * 22.0 < 1.4) g *= 1.0 + clamp(1.4 - px * 22.0, 0.0, 1.0) * ((twN(vec3(al * 30.0, sl * 2.6, 1.0)) - 0.5) * 0.4 - 0.16 * smoothstep(0.84, 0.97, fract(sl * 2.2 + 0.2 * mid))); } // straw and shingle run with the slope, laid in courses
          else { g -= smoothstep(0.6, 0.9, mid) * 0.06; if (px * 18.0 < 1.4) { float ck = abs(twN(vec3(q.x * 2.6, 1.0, q.z * 2.6)) - 0.5), nr = clamp(1.4 - px * 18.0, 0.0, 1.0); g -= 0.12 * nr * smoothstep(0.016, 0.004, ck) * smoothstep(0.4, 0.65, big) * step(0.1, lum); g += 0.1 * nr * (twN(vec3(q.x * 40.0, 2.0, q.z * 40.0)) - 0.5); } } } // rolled clay, cracked by the sun
        float wat = step(0.97, up) * step(c.b * 0.42, c.g) * step(c.g, c.b * 0.66) * step(c.r * 2.5, c.b); // still water in a basin or a trough: sky on it and a slow ripple, never a tile
        if (wat > 0.5) { float rp = twN(vec3(q.x * 5.0, q.z * 5.0, 2.0)) * 0.6 + twN(vec3(q.x * 13.0, q.z * 13.0, 5.0)) * 0.4; c = mix(vec3(0.03, 0.12, 0.15), vec3(0.32, 0.5, 0.6), smoothstep(0.3, 0.75, rp)); g = 1.0; }
        else if (clo < 0.5 && min(c.b - c.r * 1.25, c.b - 0.1) > 0.05 && dark < 0.5) { // glazed tile: a lattice of eight-pointed stars drawn in pale gold on the blue
          vec2 tu = (up < 0.35 ? vec2(q.x * -hn.y + q.z * hn.x, q.y) : up < 0.93 ? vec2(atan(vWn.z, vWn.x) * 1.9, q.y) : q.xz) * 2.3;
          float fade = clamp(1.5 - max(fwidth(tu.x), fwidth(tu.y)) * 7.0, 0.0, 1.0); vec2 f = abs(fract(tu) - 0.5);
          float star = min(abs(f.x - f.y), abs(f.x + f.y - 0.5)), line = max(smoothstep(0.04, 0.012, star), smoothstep(0.03, 0.008, min(f.x, f.y)) * 0.55);
          vec3 base = mix(c, c * vec3(0.5, 0.8, 1.2) + vec3(0.0, 0.025, 0.035), step(0.25, f.x + f.y) * 0.5); base = mix(base, c * vec3(1.5, 1.35, 0.9), step(f.x + f.y, 0.1) * 0.6);
          c = mix(c, mix(base, vec3(0.8, 0.72, 0.46), line * 0.85), fade); g = mix(g, 1.0, 0.6); }
        float hoar = 0.0; if (green > 0.5 && c.g > c.b * 1.3 && c.g > c.r * 1.5 && lum < 0.12) { hoar = smoothstep(0.5, 0.72, twN(vec3(q.x * 7.0, q.y * 3.2, q.z * 7.0)) + vWn.y * 0.5 + 0.08); float nr = clamp(1.5 - px * 12.0, 0.0, 1.0), sp = twN(vec3(q.x * 13.0, q.y * 5.0, q.z * 13.0)), f2 = twN(vec3(q.x * 34.0, q.y * 13.0, q.z * 34.0)); g = 0.95 + nr * ((sp - 0.5) * 1.1 + (f2 - 0.5) * 0.8); c = mix(c, c * vec3(1.7, 1.3, 0.7), nr * smoothstep(0.5, 0.8, sp) * 0.6); } // cypress: upright sprays, dark between them
        twLamp = vec3(0.0); { float pane = step(lum, 0.075) * step(up, 0.5) * (1.0 - redish) * (1.0 - wood) * (1.0 - step(c.r * 1.2, c.g) * step(c.b * 1.08, c.g)); vec3 cell = floor(q * 0.9 + 0.13); float lit = step(0.42, twH(cell)), fl = 0.86 + 0.14 * twH(cell + 3.0); twLamp = vec3(1.9, 0.72, 0.13) * pane * lit * fl * max(uNight, uSnow * 0.55); } // lamps behind the windows
        if (c.g > c.r * 1.12 && c.g > c.b * 1.12 && c.b < c.r && lum > 0.035) c = mix(mix(c, vec3(lum) * vec3(2.3, 1.45, 0.45), uAut * 0.85), vec3(lum) * vec3(1.25, 1.02, 0.78), uSnow * 0.85); // vines and beds turn with the year; cypress, fir and green paint, which are bluer, do not
        diffuseColor.rgb = mix(c * g, c, dark);
        { float vivid = smoothstep(0.45, 0.7, 1.0 - min(c.r, min(c.g, c.b)) / max(max(c.r, max(c.g, c.b)), 0.02)), lie = max(max(smoothstep(0.3, 0.66, vWn.y + (mid - 0.5) * 0.16), hoar * 0.8), smoothstep(0.3, 0.38, vWn.y) * vivid) /* flowers in their beds and bright cloth go under, a cypress catches it on its sprays */, sn = smoothstep(0.42, 0.62, twN(vec3(q.x * 0.07, 0.0, q.z * 0.07)) * 0.75 + clamp(q.y * 0.03, 0.0, 0.5) + mid * 0.12); sn = mix(0.5 + 0.5 * smoothstep(0.34, 0.6, big * 0.5 + mid * 0.5), 1.0, sn); diffuseColor.rgb *= mix(vec3(1.0), vec3(0.7, 0.6, 0.52), uSnow); /* wet stone and clay are dark beside snow */ diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.6, 0.64, 0.73) * (0.86 + 0.24 * fine), uSnow * max(lie * sn * (0.5 + 0.36 * smoothstep(0.3, 0.6, mid)), smoothstep(0.3, 0.38, vWn.y) * (1.0 - smoothstep(0.62, 0.7, vWn.y)) * vivid)); } // snow lies on what faces the sky
        diffuseColor.rgb *= mix(vec3(1.32, 1.22, 1.12), vec3(1.05, 1.0, 0.94), smoothstep(0.0, 0.7, clamp(dot(vWn, vec3(-0.55, 0.3, 0.42)) * 0.5 + 0.5, 0.0, 1.0))); } // the side away from the sun is lit by the bright ground before it`)
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += twLamp;');
  };
  return m;
}
