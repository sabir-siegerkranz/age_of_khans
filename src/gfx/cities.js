'use strict';
// ===================== SETTLEMENTS =====================
const CT = { mesh: {}, key: {}, flag: {}, camp: {}, R: [], H: [], smoke: [], gate: [] };
const K_ = {
  mud: [.8, .68, .48], mud2: [.72, .6, .43], mud3: [.86, .76, .58], white: [.92, .89, .82], stone: [.63, .61, .57], stoneD: [.5, .48, .45], tuff: [.64, .43, .35], tile: [.6, .33, .24], tileD: [.5, .28, .21],
  wood: [.42, .3, .2], woodL: [.58, .44, .3], thatch: [.66, .56, .32], teal: [.16, .56, .62], blue: [.2, .38, .7], gold: [.88, .7, .24], felt: [.84, .8, .72], feltD: [.66, .62, .55], green: [.24, .46, .3], slate: [.36, .38, .43],
  brick: [.7, .44, .33], dark: [.14, .11, .09], earth: [.48, .44, .3], sand: [.78, .7, .52], red: [.7, .16, .14], yellow: [.9, .78, .42], lead: [.5, .53, .57], water: [.2, .45, .6], cloth1: [.68, .13, .23], cloth2: [.26, .27, .56], cloth3: [.85, .72, .3], bronze: [.5, .4, .18],
};
function srand(seed) { let s = (seed * 2654435761) >>> 0 || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
function styleOf(P) {
  if (P.o0 === 'ind') return P.rel === 'ch' ? 'geo' : P.ter === 's' ? 'yurt' : P.lat < 38.6 ? (P.lon < 45.2 ? 'ott' : 'pers') : 'aul';
  return { az: 'pers', ir: 'pers', ku: 'pers', ge: 'geo', dg: 'aul', nc: 'aul', st: 'yurt', ru: 'rus', ot: 'ott' }[FACTIONS[P.o0][3]];
}
// ---------- building blocks ----------
function house(mb, st, x, y, z, w, d, h, r) {
  const q = r(), q2 = r(), fz = z + d / 2, dk = K_.dark, glass = [[.16, .2, .26], [.12, .3, .34], [.3, .22, .12]][(q2 * 3) | 0];
  // a window and a door: a frame standing out of the wall, the dark of the room or the leaf of the door set in it
  const win = (wx, wy, ww, wh, frame, bars) => { mb.box(wx, wy, fz + .012, ww + .09, wh + .09, .05, frame); mb.box(wx, wy + .045, fz + .03, ww, wh, .05, glass); if (bars) { mb.box(wx, wy + .045, fz + .05, .025, wh, .04, frame); mb.box(wx, wy + .045 + wh * .5, fz + .05, ww, .025, .04, frame); } };
  const door = (dx, dw, dh, frame, leaf) => { mb.box(dx, y, fz + .012, dw + .13, dh + .07, .05, frame); mb.box(dx, y, fz + .03, dw, dh, .05, leaf); mb.box(dx, y, fz + .05, .025, dh, .04, shade(leaf, .7)); mb.box(dx + dw * .2, y + dh * .46, fz + .07, .04, .05, .04, K_.bronze); };
  const side = (wy, wh, frame) => { mb.box(x + w / 2 + .012, wy, z + d * .1, .05, wh + .08, d * .16 + .08, frame); mb.box(x + w / 2 + .03, wy + .04, z + d * .1, .05, wh, d * .16, glass); };
  if (st === 'yurt') { const rr = Math.min(w, d) * .55, f = q < .5 ? K_.felt : K_.feltD; const N = 18, dz = z + rr * .985; mb.cyl(x, y, z, rr * 1.02, h * .5, N, f, rr); mb.cyl(x, y + h * .5, z, rr * 1.05, h * .06, N, shade(f, .8), rr * 1.03); mb.cyl(x, y + h * .55, z, rr * 1.03, h * .2, N, shade(f, .97), rr * .72); mb.cyl(x, y + h * .75, z, rr * .72, h * .2, N, shade(f, .92), rr * .36); mb.cyl(x, y + h * .95, z, rr * .36, h * .07, N, shade(f, .86), rr * .22);
    mb.cyl(x, y + h * 1.02, z, rr * .24, .08, 12, K_.wood, rr * .24, dk); mb.bar([x - rr * .23, y + h * 1.02 + .1, z], [x + rr * .23, y + h * 1.02 + .1, z], .035, K_.woodL); mb.bar([x, y + h * 1.02 + .105, z - rr * .23], [x, y + h * 1.02 + .105, z + rr * .23], .035, K_.woodL); // felt walls, a roof in three slopes, the smoke ring with its cross
    for (const by of [.14, .34]) mb.cyl(x, y + h * by, z, rr * 1.032, .06, N, [.46, .3, .2]); for (let i = 0; i < N; i += 2) { const a = i / N * 6.2832 + .1, P = (r2, yy) => [x + Math.cos(a) * r2, yy, z + Math.sin(a) * r2]; mb.bar(P(rr * 1.06, y + h * .54), P(rr * .76, y + h * .765), .022, [.4, .28, .2]); }
    mb.box(x, y, dz, .66, h * .5, .1, K_.wood); mb.box(x, y + .03, dz + .02, .5, h * .44, .1, [.62, .17, .14]); mb.box(x, y + .03, dz + .045, .03, h * .44, .07, shade(K_.wood, .8)); for (const q of [-1, 1]) for (const k of [.1, .28]) mb.box(x + q * .125, y + h * k, dz + .045, .13, h * .1, .06, [.8, .62, .3]); return; }
  const qa = r(); houseExtras(mb, st, x, y, z, w, d, h, qa, r());
  if (st === 'pers') {
    const c = [K_.mud, K_.mud2, K_.mud3, K_.white][(q * 4) | 0], c2 = shade(c, .86), tr = q2 < .5 ? K_.woodL : K_.wood;
    mb.box(x, y, z, w + .1, h * .1, d + .1, shade(K_.stone, .96)); mb.box(x, y, z, w, h, d, c, c2); mb.box(x, y + h, z, w + .2, .09, d + .2, shade(c, .78));
    mb.box(x, y + h + .09, z - d / 2 + .02, w + .08, .17, .1, c2); for (const sd of [-1, 1]) mb.box(x + sd * (w / 2 - .02), y + h + .09, z + .05, .1, .17, d - .1, c2);
    for (let i = -2; i <= 2; i++) mb.box(x + i * w * .2, y + h * .85, fz + .1, .08, .08, .24, K_.wood);
    const v = r();
    if (v < .28) { mb.box(x - w * .2, y + h + .09, z - d * .12, w * .5, h * .55, d * .55, c, c2); mb.box(x - w * .2, y + h + .09 + h * .55, z - d * .12, w * .5 + .14, .07, d * .55 + .14, shade(c, .78)); mb.box(x - w * .2, y + h + .09 + h * .16, z - d * .12 + d * .275 + .015, w * .2, h * .26, .05, tr); mb.box(x - w * .2, y + h + .13 + h * .16, z - d * .12 + d * .275 + .03, w * .14, h * .2, .05, glass); }
    else if (v < .4) mb.dome(x, y + h + .09, z - d * .05, Math.min(w, d) * .34, 8, shade(c, 1.05), .8, 3);
    if (v >= .4 && v < .72) { // the eyvan: a shaded porch on wooden posts
      const ph = .1 + q2 * .05; mb.box(x, y, fz + .3, w * .92, ph, .54, K_.mud2); for (let i = -1; i <= 1; i++) { mb.box(x + i * w * .41, y + ph, fz + .5, .09, h * .7, .09, K_.wood); mb.box(x + i * w * .41, y + ph + h * .64, fz + .5, .2, .06, .14, K_.woodL); }
      mb.box(x, y + h * .78, fz + .32, w * 1.0, .07, .66, K_.woodL); mb.box(x, y + h * .78 + .07, fz + .32, w * 1.04, .05, .7, shade(c, .8)); if (q2 < .5) mb.box(x + w * .2, y + ph, fz + .32, w * .4, .03, .34, [K_.cloth1, K_.cloth2, K_.green][(q * 3) | 0]);
    }
    door(x - w * .05, w * .2, h * .54, tr, shade(K_.wood, .9)); win(x - w * .33, y + h * .42, w * .13, h * .25, tr, 1); win(x + w * .3, y + h * .42, w * .13, h * .25, tr, 1); side(y + h * .45, h * .22, tr);
    if (q2 > .72) { if (v >= .4) carpet(mb, x + (qa < .28 ? -w * .2 : w * .1), y + h + .092, z + d * .08, w * .4, d * .52, (q * 40) | 0); } // only where neither an upper room, a dome nor a wind-catcher stands
    else if (q2 > .5) { for (const dz of [-.12, .12]) mb.bar([x - w / 2 - .42, y, z + dz], [x - w / 2 - .09, y + h + .3, z + dz], .045, K_.wood); for (let k = 1; k <= 4; k++) { const t = k / 5; mb.bar([x - w / 2 - .42 + .33 * t, y + (h + .3) * t, z - .12], [x - w / 2 - .42 + .33 * t, y + (h + .3) * t, z + .12], .035, K_.woodL); } }
  }
  else if (st === 'aul') { // stone, a flat earthen roof, a wooden gallery along the front
    const c = [K_.stone, K_.stoneD, K_.mud2][(q * 3) | 0], c2 = shade(c, .82);
    mb.box(x, y - 1.1, z, w + .1, 1.13, d + .1, shade(K_.stoneD, .9), K_.stoneD); mb.box(x, y, z, w, h, d, c, c2); mb.box(x, y + h, z, w + .22, .1, d + .22, shade(K_.earth, .9)); /* the footing reaches down the slope */ mb.box(x + w * .3, y + h + .1, z - d * .22, .2, .3, .2, K_.stoneD, dk);
    mb.box(x, y + h * .5, fz + .3, w * .96, .06, .56, K_.wood); mb.box(x, y + h * .5 + .2, fz + .56, w * .96, .04, .04, K_.woodL); for (let i = -2; i <= 2; i++) mb.box(x + i * w * .235, y, fz + .56, .07, h * .96, .07, K_.wood); for (let i = -2; i <= 2; i++) mb.box(x + i * w * .118, y + h * .5 + .06, fz + .56, .03, .15, .03, K_.woodL);
    mb.box(x, y + h * .93, fz + .32, w * 1.02, .04, .66, K_.wood);
    door(x - w * .2, w * .17, h * .42, K_.wood, shade(K_.wood, .8)); mb.box(x - w * .2, y + h * .56, fz + .02, w * .15, h * .32, .05, dk); win(x + w * .2, y + h * .62, w * .12, h * .2, K_.woodL); mb.box(x + w * .28, y + h * .12, fz + .02, w * .1, h * .14, .05, dk); side(y + h * .58, h * .18, K_.woodL);
  }
  else if (st === 'geo') { // a stone ground floor, a wooden balcony, a tiled roof
    const c = [K_.stone, K_.white, K_.stoneD][(q * 3) | 0], t = q2 < .75 ? K_.tile : K_.tileD;
    mb.box(x, y, z, w + .04, h * .42, d + .04, shade(K_.stoneD, .95)); mb.box(x, y, z, w, h, d, c); mb.gable(x, y + h, z, w * 1.14, d * 1.16, h * .55, t, c); mb.box(x + w * .3, y + h * 1.2, z - d * .15, .22, h * .5, .22, K_.brick, dk);
    mb.box(x, y + h * .46, fz + .3, w * .96, .06, .52, K_.wood); mb.box(x, y + h * .46 + .22, fz + .54, w * .96, .04, .04, K_.woodL); for (let i = -1; i <= 1; i++) mb.box(x + i * w * .46, y + h * .46 + .06, fz + .54, .07, h * .5, .07, K_.wood); for (let i = -2; i <= 2; i++) mb.box(x + i * w * .115, y + h * .46 + .06, fz + .54, .03, .17, .03, K_.woodL);
    door(x, w * .18, h * .4, K_.wood, shade(K_.wood, .8)); win(x - w * .28, y + h * .58, w * .12, h * .22, K_.woodL, 1); win(x + w * .28, y + h * .58, w * .12, h * .22, K_.woodL, 1); mb.box(x, y + h * .52, fz + .02, w * .13, h * .32, .05, shade(K_.wood, .7)); side(y + h * .56, h * .2, K_.woodL);
  }
  else if (st === 'ott') { // a stone floor below, a plastered upper floor jutting over it, a low tiled roof with wide eaves
    const c = [K_.white, K_.mud3, [.86, .8, .7]][(q * 3) | 0], t = q2 < .7 ? K_.tile : K_.tileD;
    mb.box(x, y, z, w, h * .5, d, K_.stone, K_.stoneD); mb.box(x, y + h * .5, z + .07, w + .14, h * .52, d + .16, c); for (let i = -2; i <= 2; i++) mb.box(x + i * w * .24, y + h * .5 - .08, fz + .1, .08, .08, .2, K_.wood);
    mb.pyr(x, y + h * 1.02, z + .07, w * 1.34, d * 1.38, h * .36, t); mb.box(x, y + h * 1.02 - .07, z + .07, w * 1.3, .04, d * 1.34, K_.wood);
    for (let i = -1; i <= 1; i++) { mb.box(x + i * w * .32, y + h * .62, fz + .16, w * .16, h * .28, .05, K_.wood); mb.box(x + i * w * .32, y + h * .62 + .04, fz + .18, w * .11, h * .22, .05, glass); }
    door(x - w * .15, w * .18, h * .4, K_.wood, shade(K_.wood, .8)); mb.box(x + w * .28, y + h * .2, fz + .02, w * .1, h * .14, .05, dk); side(y + h * .66, h * .2, K_.wood);
  }
  else { // rus: a log house under a steep roof, carved white frames, a porch
    const log = q < .7, c = log ? K_.woodL : K_.white, t = q2 < .5 ? K_.thatch : K_.slate;
    if (log) { // round logs notched at the corners, their sawn ends standing out
      mb.box(x, y, z, w - .1, h, d - .1, shade(c, .6)); const R = 5, rr = h / R * .5, NS = 6; const beam = (ax, u, v0, v1, yy, cc) => { const pt = (v, j) => { const a = j / NS * 6.2832 + .23, q = Math.cos(a) * rr * .98, e = yy + Math.sin(a) * rr; return ax ? [x + u + q, e, z + v] : [x + v, e, z + u + q]; }; for (let j = 0; j < NS; j++) { const A = pt(v0, j), B = pt(v0, j + 1), C = pt(v1, j + 1), D = pt(v1, j); if (ax) mb.quad(A, B, C, D, cc); else mb.quad(B, A, D, C, cc); } const e = [.8, .66, .45]; for (let j = 1; j < NS - 1; j++) { if (ax) { mb.tri(pt(v1, 0), pt(v1, j), pt(v1, j + 1), e); mb.tri(pt(v0, 0), pt(v0, j + 1), pt(v0, j), e); } else { mb.tri(pt(v1, 0), pt(v1, j + 1), pt(v1, j), e); mb.tri(pt(v0, 0), pt(v0, j), pt(v0, j + 1), e); } } };
      for (let k = 0; k < R; k++) for (const sg of [-1, 1]) { const cc = shade(c, .86 + ((k * 3 + (sg > 0 ? 1 : 0)) % 4) * .07); beam(0, sg * (d / 2 - rr * .55), -w / 2 - .11, w / 2 + .11, y + rr + k * rr * 2, cc); beam(1, sg * (w / 2 - rr * .55), -d / 2 - .11, d / 2 + .11, y + rr * (k ? 0 : .6) + k * rr * 2, shade(cc, .95)); }
    } else mb.box(x, y, z, w, h, d, c);
    { const al = w * 1.16 >= d * 1.18, ew = w * .58, ed = d * .59, bw = K_.white; for (const q3 of [-1, 1]) for (const q4 of [-1, 1]) { if (al) mb.bar([x + q3 * (ew + .02), y + h - .02, z + q4 * ed], [x + q3 * (ew + .02), y + h * 1.75 + .02, z - q4 * .04], .07, bw); else mb.bar([x + q4 * ew, y + h - .02, z + q3 * (ed + .02)], [x - q4 * .04, y + h * 1.75 + .02, z + q3 * (ed + .02)], .07, bw); } } // white bargeboards
    { const sc = q2 < .33 ? [.2, .36, .3] : q2 < .66 ? [.46, .2, .16] : K_.white; for (const u of [-w * .2, w * .12]) { for (const q3 of [-1, 1]) mb.box(x + u + q3 * w * .125, y + h * .42, fz + .035, w * .075, h * .28, .035, sc); mb.pyr(x + u, y + h * .73, fz + .04, w * .2, .07, .09, K_.white); } } // shutters and a carved crest over each window
    mb.gable(x, y + h, z, w * 1.16, d * 1.18, h * .75, t, c); mb.box(x - w * .25, y + h * 1.3, z, .22, h * .5, .22, K_.brick, dk);
    win(x - w * .2, y + h * .42, w * .13, h * .26, K_.white, 1); win(x + w * .12, y + h * .42, w * .13, h * .26, K_.white, 1); side(y + h * .45, h * .22, K_.white);
    mb.box(x + w * .36, y, fz + .3, w * .24, .14, .6, K_.wood); door(x + w * .36, w * .15, h * .52, K_.wood, shade(K_.wood, .8)); mb.box(x + w * .36, y + h * .66, fz + .32, w * .3, .05, .66, K_.wood); for (const sd of [-1, 1]) mb.box(x + w * .36 + sd * w * .12, y + .14, fz + .56, .06, h * .56, .06, K_.wood);
  }
}
function church(mb, x, y, z, lvl, rel, st) {
  const s = 1 + (lvl - 1) * .25;
  if (st === 'rus') { // whitewashed: a nave with a rounded apse, a drum and an onion dome, a belfry with a tent roof to the west
    const w = K_.white, w2 = shade(w, .86), wn = (u, v, yy, ax, hh) => { const a = ax ? .05 : .34, b2 = ax ? .34 : .05; mb.box(u, yy, v, a + (ax ? 0 : .14), hh + .14, b2 + (ax ? .14 : 0), w2); mb.box(u + (ax ? Math.sign(u) * .03 : 0), yy + .07, v + (ax ? 0 : Math.sign(v) * .03), a, hh, b2, K_.dark); }; mb.at(x, y, z, 0, s);
    mb.box(0, -.4, 0, 3.2, .62, 5.0, K_.stoneD); mb.box(0, 0, 0, 3, 2.8, 4.8, w); mb.box(0, 2.66, 0, 3.24, .16, 5.04, w2); mb.gable(0, 2.82, 0, 3.4, 5.2, 1.0, K_.green, w); mb.cyl(0, -.4, -2.4, 1.15, 2.6, 10, w, 1.15); mb.dome(0, 2.2, -2.4, 1.2, 10, K_.green, .55, 2);
    for (const q of [-1, 1]) for (const v of [-1.5, -.3, .9]) wn(q * 1.51, v, .9, 1, 1.0);
    mb.cyl(0, 3.2, -.6, .78, 1.5, 12, w); mb.cyl(0, 4.62, -.6, .88, .12, 12, w2, .88); for (let k = 0; k < 6; k++) { const a = k * 1.0472; mb.box(Math.cos(a) * .74, 3.8, -.6 + Math.sin(a) * .74, .16, .65, .16, K_.dark); }
    { const pf = [[.7, 0], [.92, .16], [1.04, .42], [1.0, .7], [.78, 1.02], [.46, 1.32], [.2, 1.6], [.06, 1.95]]; for (let k = 1; k < pf.length; k++) mb.cyl(0, 4.74 + pf[k - 1][1], -.6, pf[k - 1][0], pf[k][1] - pf[k - 1][1], 14, K_.gold, pf[k][0]); }
    mb.box(0, -.4, 3.1, 1.8, 4.0, 1.7, w); mb.box(0, 3.5, 3.1, 1.96, .14, 1.86, w2); for (const a of [-1, 1]) for (const b2 of [-1, 1]) mb.box(a * .72, 3.64, 3.1 + b2 * .67, .3, 1.15, .3, w); mb.cyl(0, 3.95, 3.1, .3, .4, 8, K_.bronze, .16); mb.box(0, 4.33, 3.1, 1.5, .1, .1, K_.wood); for (const a of [-1, 1]) mb.box(a * .72, 4.32, 3.1, .12, .1, 1.2, K_.wood); mb.box(0, 4.79, 3.1, 1.9, .14, 1.8, w2); mb.cyl(0, 4.93, 3.1, 1.02, 2.3, 8, K_.green, .09); mb.cyl(0, 7.18, 3.1, .13, .22, 8, K_.gold, .2); mb.dome(0, 7.4, 3.1, .2, 8, K_.gold, 1.3, 2);
    mb.box(0, -.2, 3.98, .86, 1.75, .1, w2); mb.box(0, -.2, 4.02, .62, 1.55, .1, K_.wood); wn(0, 3.96, 2.1, 0, .7); mb.box(0, -.4, 4.25, 1.3, .36, .5, K_.stone); mb.at(0, 0, 0);
    cross(mb, x, y + 6.62 * s, z - .6 * s); cross(mb, x, y + 7.6 * s, z + 3.1 * s); return; }
  const w = rel === 'ar' ? K_.tuff : K_.stone, rf = rel === 'ar' ? shade(K_.tuff, .85) : K_.tile;
  mb.box(x, y, z, 2.4 * s, 3 * s, 5.4 * s, w); mb.gable(x, y + 3 * s, z, 2.6 * s, 5.6 * s, 1 * s, rf, w); mb.box(x, y, z, 5 * s, 2.7 * s, 2.3 * s, w); mb.gable(x, y + 2.7 * s, z, 5.2 * s, 2.5 * s, .9 * s, rf, w);
  mb.cyl(x, y + 3.3 * s, z, 1.15 * s, 1.9 * s, 8, w); mb.cone(x, y + 5.2 * s, z, 1.35 * s, 2.4 * s, 8, rf); cross(mb, x, y + 7.6 * s, z);
  if (lvl >= 2) { mb.box(x + 3.6 * s, y, z + 2 * s, 1.5, 4.6, 1.5, w); mb.pyr(x + 3.6 * s, y + 4.6, z + 2 * s, 1.8, 1.8, 1.6, rf); }
}
function cross(mb, x, y, z) { mb.box(x, y, z, .16, 1.3, .16, K_.gold); mb.box(x, y + .75, z, .75, .16, .16, K_.gold); }
function khurul(mb, x, y, z, lvl) { const s = 1 + (lvl - 1) * .25; mb.box(x, y, z, 4.4 * s, 1.9 * s, 3.6 * s, K_.white); mb.pyr(x, y + 1.9 * s, z, 5.6 * s, 4.8 * s, .9 * s, K_.red); mb.box(x, y + 2.5 * s, z, 2.6 * s, 1.3 * s, 2.2 * s, K_.white); mb.pyr(x, y + 3.8 * s, z, 3.6 * s, 3.2 * s, 1.1 * s, K_.red); mb.cone(x, y + 4.9 * s, z, .2, 1.1, 4, K_.gold); }
function palace(mb, x, y, z, lvl, st) {
  const s = 1 + (lvl - 1) * .22;
  if (st === 'yurt') { mb.cyl(x, y, z, 2.6 * s, 1.7 * s, 10, K_.white); mb.cyl(x, y + 1.7 * s, z, 2.6 * s, 1.5 * s, 10, K_.felt, .6); mb.cone(x, y + 3.2 * s, z, .6, .8, 6, K_.gold); return; }
  if (st === 'rus') { // the governor's house, in the taste of the empire: yellow walls, white trim, a columned porch under a pediment, a small belvedere
    const w = K_.yellow, tr = K_.white, t2 = shade(tr, .88), gl = [.16, .2, .26]; mb.at(x, y, z, 0, s);
    mb.box(0, -.4, 0, 6.2, .72, 3.4, K_.stoneD); mb.box(0, .2, 0, 6, 2.7, 3.2, w); mb.box(0, 1.5, 0, 6.09, .1, 3.29, tr); mb.box(0, 2.86, 0, 6.3, .18, 3.5, tr); for (const a of [-1, 1]) for (const b2 of [-1, 1]) mb.box(a * 2.92, .32, b2 * 1.52, .28, 2.54, .28, tr);
    { const hh = .8, A = [-3.2, 3.04, 1.8], B = [3.2, 3.04, 1.8], C = [3.2, 3.04, -1.8], D = [-3.2, 3.04, -1.8], E = [-1.7, 3.04 + hh, 0], F2 = [1.7, 3.04 + hh, 0]; mb.quad(A, B, F2, E, K_.slate); mb.quad(C, D, E, F2, K_.slate); mb.tri(B, C, F2, K_.slate); mb.tri(D, A, E, K_.slate); }
    const wn = (u, yy, f, hh) => { mb.box(u, yy - .07, f * 1.6, .52, hh + .16, .06, tr); mb.box(u, yy, f * 1.62, .36, hh, .07, gl); mb.box(u, yy, f * 1.64, .035, hh, .07, tr); mb.box(u, yy + hh * .5, f * 1.64, .36, .035, .068, tr); mb.box(u, yy + hh + .1, f * 1.64, .62, .07, .16, t2); };
    for (const f of [-1, 1]) for (let i = -3; i <= 3; i++) { if (f > 0 && i === 0) { wn(0, 1.8, f, .72); continue; } wn(i * .78, .58, f, .72); wn(i * .78, 1.8, f, .68); }
    for (const q of [-1, 1]) for (const v of [-.8, 0, .8]) for (const yy of [.58, 1.8]) { mb.box(q * 3.0, yy - .07, v, .06, .86, .5, tr); mb.box(q * 3.02, yy, v, .07, .7, .35, gl); }
    mb.box(0, .32, 1.62, .74, 1.1, .08, tr); for (const q of [-1, 1]) mb.box(q * .14, .32, 1.64, .26, 1.02, .08, shade(K_.wood, .9 + q * .06));
    mb.box(0, -.4, 2.25, 3.7, .68, 1.3, K_.stone); for (let k = 0; k < 3; k++) mb.box(0, -.4, 2.98 + k * .2, 2.6 - k * .02, .52 - k * .16, .22, K_.stone); for (let i = 0; i < 4; i++) { const u = -1.5 + i; mb.box(u, .28, 2.65, .38, .1, .38, tr); mb.cyl(u, .38, 2.65, .15, 2.2, 10, tr, .12); mb.box(u, 2.58, 2.65, .36, .1, .36, tr); }
    mb.box(0, 2.68, 2.22, 3.6, .24, 1.24, tr); { const zf = 2.86, zb = 1.0, a = [-1.9, 2.92, zf], b2 = [1.9, 2.92, zf], t = [0, 3.66, zf], a1 = [-1.9, 2.92, zb], b1 = [1.9, 2.92, zb], t1 = [0, 3.66, zb]; mb.tri(a, b2, t, tr); mb.quad(b2, b1, t1, t, K_.slate); mb.quad(a1, a, t, t1, K_.slate); mb.box(0, 3.06, zf + .01, .3, .26, .05, K_.gold); }
    mb.cyl(0, 3.6, 0, .52, .75, 10, tr); for (let k = 0; k < 5; k++) { const a = k * 1.2566 + 1.5708; mb.box(Math.cos(a) * .49, 3.88, Math.sin(a) * .49, .15, .4, .15, gl); } mb.dome(0, 4.35, 0, .6, 10, K_.green, .8, 3); mb.box(0, 4.8, 0, .05, .6, .05, K_.gold); mb.at(0, 0, 0); return; }
  // a khan's house: two floors on a stone footing, the whole front a wall of coloured glass in wooden lattice (şəbəkə), a deep arched porch in the middle, wide eaves; a pool before it
  const east = st !== 'geo' && st !== 'ott', w = st === 'geo' ? K_.stone : K_.white, w2 = shade(w, .9), W6 = 6 * s, D3 = 3 * s, H = 3.5 * s, y0 = y + .25, fz = z + D3 / 2, GL = [[.1, .42, .46], [.75, .55, .12], [.6, .12, .1], [.12, .22, .55]];
  mb.box(x, y, z + .3 * s, W6 + .7, .25, D3 + 1.5 * s, K_.stone, shade(K_.stone, 1.06)); mb.box(x, y0, z, W6, H, D3, w, w2);
  mb.box(x, y0 + H * .5 - .06, fz + .03, W6 + .06, .12, .06, east ? [.5, .2, .16] : K_.wood); mb.box(x, y0 + H, z, W6 + .7, .12, D3 + .8, K_.wood);
  if (east) { mb.pyr(x, y0 + H + .12, z, W6 + .6, D3 + .7, .8 * s, K_.tile); mb.box(x, y0 + H - .3 * s, fz + .03, W6 + .04, .3 * s, .05, [.16, .32, .62]); } else mb.pyr(x, y0 + H + .12, z, W6 + .6, D3 + .7, 1.0 * s, K_.tile);
  for (let fl = 0; fl < 2; fl++) for (let i = -3; i <= 3; i++) { if (i === 0) continue; const bx = x + i * W6 * .135, by = y0 + fl * H * .5 + H * .09, bw = W6 * .1, bh = H * .3;
    mb.box(bx, by, fz + .012, bw + .1, bh + .1, .05, K_.wood); if (east) { for (let r2 = 0; r2 < 3; r2++) for (let c2 = 0; c2 < 2; c2++) mb.box(bx + (c2 - .5) * bw * .5, by + .05 + r2 * bh / 3, fz + .03, bw * .44, bh / 3 - .03, .05, GL[(r2 + c2 + i + fl + 8) % 4]); } else { mb.box(bx, by + .05, fz + .03, bw, bh, .05, [.14, .17, .22]); mb.box(bx, by + .05 + bh * .5, fz + .05, bw, .03, .04, K_.woodL); } }
  { const aw = W6 * .13, ah = H * .86, zf = fz + .02, N = 6; mb.box(x, y0, zf, aw + .3, ah + .25, .06, east ? [.16, .32, .62] : w2); mb.box(x, y0, zf + .04, aw, ah * .62, .04, K_.dark); for (let k = 0; k < N; k++) { const t0 = k / N, t1 = (k + 1) / N, a0 = aw / 2 * Math.cos(t0 * 1.5708), a1 = aw / 2 * Math.cos(t1 * 1.5708), q0 = y0 + ah * (.62 + .38 * Math.sin(t0 * 1.5708)), q1 = y0 + ah * (.62 + .38 * Math.sin(t1 * 1.5708)); mb.quad([x - a0, q0, zf + .06], [x + a0, q0, zf + .06], [x + a1, q1, zf + .06], [x - a1, q1, zf + .06], K_.dark); }
    mb.box(x, y0, zf + .07, aw * .5, ah * .42, .03, K_.wood); for (const sd of [-1, 1]) { mb.cyl(x + sd * (aw / 2 + .32), y0, fz + .55, .09, H * .5, 6, K_.woodL); mb.box(x + sd * (aw / 2 + .32), y0 + H * .5 - .1, fz + .55, .3, .1, .3, K_.wood); } mb.box(x, y0 + H * .5, fz + .5, aw + 1.1, .1, .9, K_.wood); for (let k = -2; k <= 2; k++) mb.box(x + k * (aw + 1) / 5, y0 + H * .5 + .1, fz + .9, .04, .3, .04, K_.woodL); mb.box(x, y0 + H * .5 + .4, fz + .9, aw + 1.1, .04, .04, K_.woodL); mb.box(x, y, fz + .75, aw + 1, .31, .9, shade(K_.stone, 1.05)); }
  for (const sd of [-1, 1]) for (let fl = 0; fl < 2; fl++) mb.box(x + sd * (W6 / 2 + .012), y0 + fl * H * .5 + H * .12, z, .05, H * .24, D3 * .2, [.14, .17, .22]);
  if (east) for (const sd of [-1, 1]) mb.dome(x + sd * W6 * .36, y0 + H + .12 + .25 * s, z, .5 * s, 8, K_.teal, .95, 3);
  if (lvl >= 2) for (const sd of [-1, 1]) { mb.box(x + sd * (W6 / 2 + 1.3), y, z - .3, 2.2, 2.1, 2.6, w, w2); mb.box(x + sd * (W6 / 2 + 1.3), y + 2.1, z - .3, 2.5, .1, 2.9, K_.wood); mb.box(x + sd * (W6 / 2 + 1.3), y + .2, z + 1.02, .5, 1.2, .05, K_.dark); }
  if (lvl >= 3) { const pz = z + D3 / 2 + 3.4 * s; mb.box(x, y, pz, 3.6 * s, .2, 1.7 * s, K_.stone); mb.box(x, y + .2, pz, 3.2 * s, .03, 1.3 * s, K_.water); mb.cyl(x, y + .2, pz, .12, .5, 6, K_.stone); mb.cyl(x, y + .7, pz, .3, .06, 8, K_.stone, .22); }
}
// a carpet lying flat: field, border with its teeth, a stepped medallion, corner pieces, a fringe at both ends
const RUGS = [[[.62, .13, .12], [.16, .2, .38], [.86, .76, .55]], [[.17, .24, .44], [.6, .16, .13], [.85, .74, .5]], [[.5, .2, .12], [.13, .25, .22], [.88, .8, .62]], [[.78, .66, .44], [.5, .13, .12], [.18, .24, .42]]];
function carpet(mb, x, y, z, w, d, v) {
  const [f, b, a] = RUGS[v % RUGS.length], fl = (x0, z0, x1, z1, h, c) => mb.quad([x + x0, y + h, z + z1], [x + x1, y + h, z + z1], [x + x1, y + h, z + z0], [x + x0, y + h, z + z0], c), W = w / 2, D = d / 2, bw = Math.min(w, d) * .13, dia = (rx, rz, h, c) => mb.quad([x - rx, y + h, z], [x, y + h, z + rz], [x + rx, y + h, z], [x, y + h, z - rz], c);
  mb.box(x, y, z, w, .02, d, b); fl(-W + bw * .35, -D + bw * .35, W - bw * .35, D - bw * .35, .026, a); fl(-W + bw * .55, -D + bw * .55, W - bw * .55, D - bw * .55, .032, b); fl(-W + bw * 1.25, -D + bw * 1.25, W - bw * 1.25, D - bw * 1.25, .038, a); fl(-W + bw * 1.42, -D + bw * 1.42, W - bw * 1.42, D - bw * 1.42, .044, f);
  const iw = W - bw * 1.42, id = D - bw * 1.42; dia(iw * .8, id * .8, .05, b); dia(iw * .64, id * .64, .056, a); dia(iw * .54, id * .54, .062, f); dia(iw * .24, id * .24, .068, a);
  for (const i of [-1, 1]) for (const j of [-1, 1]) { const cx = x + i * iw, cz = z + j * id, A = [cx, y + .05, cz], B = [cx - i * iw * .42, y + .05, cz], C = [cx, y + .05, cz - j * id * .42]; if (i * j > 0) mb.tri(A, C, B, b); else mb.tri(A, B, C, b); }
  const n = 5; for (let k = 0; k < n; k++) for (const j of [-1, 1]) { const t = -W + bw * .9 + (w - bw * 1.8) * (k + .5) / n, e = bw * .26, zc = j * (D - bw * .9); fl(t - e, zc - e, t + e, zc + e, .038, a); }
  for (const j of [-1, 1]) for (let k = 0; k < 8; k++) { const t = -W + w * (k + .5) / 8; fl(t - w * .035, j > 0 ? D : -D - .05, t + w * .035, j > 0 ? D + .05 : -D, .006, [.86, .8, .66]); }
}
// a pointed arch let into a wall. ax: the side it faces ([1, 0] = +x …); u runs along the wall. The recess is lit from below and dark under its vault
function archIn(mb, x, y, z, ax, w, h, wall, back, goods) {
  const P = (u, v, o) => [x + ax[0] * o + ax[1] * u, y + v, z + ax[1] * o - ax[0] * u], pts = k => { const W = w / 2 * k, H = h * (1 - (1 - k) * .4), sp = H * .58, o = [[-W, 0], [-W, sp]]; for (let i = 1; i < 4; i++) { const t = i / 4; o.push([-W * Math.cos(t * 1.32) * (1 - t * .06), sp + (H - sp) * Math.sin(t * 1.5708)]); } o.push([0, H]); for (let i = 4; i >= 0; i--) o.push([-o[i][0], o[i][1]]); return o; };
  const fan = (k, o, c) => { const q = pts(k), m = P(0, h * .4, o); for (let i = 0; i + 1 < q.length; i++) mb.tri(m, P(q[i + 1][0], q[i + 1][1], o), P(q[i][0], q[i][1], o), c); mb.tri(m, P(q[0][0], 0, o), P(q[q.length - 1][0], 0, o), c); };
  fan(1.22, .012, shade(wall, 1.1)); fan(1, .02, shade(wall, .5)); fan(.9, .028, shade(wall, .3)); const hw = w * .43; mb.quad(P(-hw, 0, .034), P(hw, 0, .034), P(hw * .9, h * .2, .034), P(-hw * .9, h * .2, .034), shade(wall, .62));
  if (back) { mb.quad(P(-w * .24, 0, .042), P(w * .24, 0, .042), P(w * .24, h * .56, .042), P(-w * .24, h * .56, .042), K_.wood); mb.quad(P(-.012, 0, .048), P(.012, 0, .048), P(.012, h * .56, .048), P(-.012, h * .56, .048), shade(K_.wood, .5)); }
  if (goods) { const g = P(w * .12, 0, .17); mb.box(g[0], g[1], g[2], .24, .2, .22, goods); }
}
// a school: cells behind pointed arches round a paved court with its basin, a tall tiled portal to the street, turrets or minarets as it grows
function school(mb, x, y, z, l, st, w, sz) {
  const w2 = shade(w, .86), th = .95, R = sz / 2, H = 1.5, tiled = st !== 'geo' && st !== 'rus', cl = K_.blue; mb.at(x, y, z);
  mb.box(0, -.4, 0, sz + .1, .445, sz + .1, shade(K_.stone, .94), K_.stone); // the pavement, a hand above the ground
  for (const q of [-1, 1]) { mb.box(0, -.4, q * R, sz + th, H + .4, th, w, w2); mb.box(q * R, -.4, 0, th, H + .37, sz - th, w, w2); mb.box(0, H, q * (R + th / 2 - .06), sz + th + .06, .18, .16, w2); mb.box(q * (R + th / 2 - .06), H - .03, 0, .16, .2, sz + th - .3, w2); if (tiled) mb.box(0, H - .22, q * (R + th / 2 + .012), sz + th - .1, .13, .03, K_.teal); }
  const n = Math.max(2, Math.floor((sz - th - .2) / .78)), st0 = -(n - 1) / 2 * .78; // the cells
  for (let i = 0; i < n; i++) { const u = st0 + i * .78; archIn(mb, u, .05, -R + th / 2 + .01, [0, 1], .54, 1.12, w, i % 2); if (Math.abs(u) > .35) archIn(mb, u, .05, R - th / 2 - .01, [0, -1], .54, 1.12, w, (i + 1) % 2); for (const q of [-1, 1]) archIn(mb, q * (R - th / 2 - .01), .05, u, [-q, 0], .54, 1.12, w, (i + (q > 0 ? 1 : 0)) % 2); for (const q of [-1, 1]) archIn(mb, q * (R + th / 2 + .01), .05, u, [q, 0], .5, .95, w); archIn(mb, u, .05, -R - th / 2 - .01, [0, -1], .5, .95, w); if (Math.abs(u) > .95) archIn(mb, u, .05, R + th / 2 + .01, [0, 1], .5, .95, w); }
  for (let i = 0; i < n; i++) for (const q of [-1, 1]) { const u = st0 + i * .78; mb.dome(u, H, q * R, .3, 8, shade(w, 1.05), .6, 2); if (Math.abs(u) < R - th) mb.dome(q * R, H - .03, u, .3, 8, shade(w, 1.05), .6, 2); }
  mb.box(0, -.3, R + th / 2 + .02, 1.75, 3.0, .42, tiled ? cl : w2); mb.box(0, 2.7, R + th / 2 + .02, 1.87, .12, .54, w2); for (const q of [-1, 1]) mb.box(q * .93, -.3, R + th / 2 + .03, .15, 3.3, .5, w); archIn(mb, 0, .05, R + th / 2 + .24, [0, 1], .98, 2.0, tiled ? cl : w, 1); mb.box(0, 2.18, R + th / 2 + .235, 1.4, .3, .04, tiled ? K_.teal : w);
  mb.cyl(0, .045, 0, .42, .2, 8, K_.stone, .42, K_.water); for (const q of [-1, 1]) mb.box(q * .8, .045, .55, .24, .2, .24, shade(K_.stoneD, 1.05), [.3, .42, .16]);
  if (l >= 2) for (const q of [-1, 1]) for (const v of [-1, 1]) { mb.cyl(q * (R + .32), -.3, v * (R + .32), .36, H + 1.0, 10, w, .32); mb.cyl(q * (R + .32), H + .7, v * (R + .32), .4, .1, 10, w2, .4); mb.dome(q * (R + .32), H + .8, v * (R + .32), .36, 10, tiled ? K_.teal : K_.slate, 1.05, 3); }
  mb.at(0, 0, 0); if (l >= 3 && tiled) for (const q of [-1, 1]) minaret(mb, x + q * 1.42, y, z + R + th / 2 + .05, 5, K_.brick, 'dome');
}
// a stable: stalls open to the yard under a deep thatch, mangers with hay, a paddock of three rails with its gate ajar, a trough and a rick
function stable(mb, x, y, z, st) {
  const w = st === 'rus' ? K_.woodL : st === 'geo' || st === 'aul' ? K_.stone : st === 'ott' ? K_.white : K_.mud2, w2 = shade(w, .86), hay = [.8, .68, .34]; mb.at(x, y, z);
  mb.box(0, -.4, -.72, 3.6, 1.75, .16, w, w2); for (const q of [-1, 1]) mb.box(q * 1.72, -.4, .02, .16, 1.75, 1.34, w, w2); mb.box(0, .005, -.02, 3.26, .03, 1.2, [.5, .4, .24]);
  for (let i = 0; i < 4; i++) { const u = -1.23 + i * .82; if (i) mb.box(u - .41, .035, -.12, .07, .78, 1.02, K_.woodL); mb.box(u, .035, -.48, .6, .34, .26, K_.wood); mb.box(u, .375, -.48, .52, .1, .2, hay); }
  for (let i = 0; i < 5; i++) mb.box(-1.6 + i * .8, -.4, .66, .11, 1.7, .11, K_.wood); mb.box(0, 1.22, .66, 3.5, .11, .15, K_.wood);
  { const A = -.98, B = .98, yb = 1.33, yt = 2.05, m = -.05, L = 1.98; for (const [z0, sg] of [[A, -1], [B, 1]]) { const n = 11; for (let i = 0; i < n; i++) { const a = -L + i / n * 2 * L, b2 = -L + (i + 1) / n * 2 * L, dr = -.05 - (i * 5 % 4) * .03, c = shade(K_.thatch, .92 + (i * 7 % 5) * .04), P = [a, yb + dr, z0], Q = [b2, yb + dr, z0], R = [b2, yt, m], S = [a, yt, m]; if (sg > 0) mb.quad(P, Q, R, S, c); else mb.quad(Q, P, S, R, c); } }
    for (const q of [-1, 1]) { const a = [q * 1.72, 1.33, -.8], b2 = [q * 1.72, 1.33, .75], t = [q * 1.72, 1.98, m]; if (q > 0) mb.tri(b2, a, t, K_.woodL); else mb.tri(a, b2, t, K_.woodL); } mb.box(0, yt - .06, m, 3.96, .11, .2, shade(K_.thatch, .8)); }
  const N = 12, pt = i => { const a = i / N * 6.2832 + .26; return [Math.cos(a) * 2.5, Math.sin(a) * 1.5 + 2.75]; }; for (let i = 0; i < N; i++) { const a = pt(i), b2 = pt(i + 1); mb.box(a[0], -.4, a[1], .11, 1.26, .11, K_.wood); if (i === 2) { mb.bar([a[0], .62, a[1]], [a[0] - .5, .62, a[1] + .95], .06, K_.woodL); mb.bar([a[0], .3, a[1]], [a[0] - .5, .3, a[1] + .95], .06, K_.woodL); mb.bar([a[0], .3, a[1]], [a[0] - .48, .64, a[1] + .92], .05, K_.woodL); continue; } for (let k = 0; k < 3; k++) mb.bar([a[0], .2 + k * .25, a[1]], [b2[0], .2 + k * .25 + ((i + k) % 2) * .03, b2[1]], .06, K_.woodL); }
  mb.box(1.1, -.1, 2.5, 1.0, .4, .42, K_.stoneD, K_.stone); mb.box(1.1, .3, 2.5, .8, .012, .26, K_.water); mb.cyl(-1.35, -.1, 3.1, .5, .55, 9, hay, .56); mb.cyl(-1.35, .45, 3.1, .56, .5, 9, shade(hay, .94), .06); mb.at(0, 0, 0);
}
// a craftsmen's yard: a workshop open through arches, a domed kiln with its fire, a tapering stack, the dyers' vats and their cloth drying on the line
function workshop(mb, x, y, z, lvl, st) {
  const w = st === 'geo' || st === 'aul' || st === 'rus' ? K_.stone : K_.mud2, w2 = shade(w, .85), pitched = st === 'geo' || st === 'ott' || st === 'rus', ink = [K_.cloth1, K_.cloth2, [.84, .66, .22], [.24, .42, .26], [.55, .2, .4]]; mb.at(x, y, z);
  mb.box(-.45, -.4, -.7, 3.1, 1.85, 1.5, w, w2); if (pitched) mb.gable(-.45, 1.45, -.7, 3.36, 1.78, .72, st === 'rus' ? K_.slate : K_.tile, w); else { mb.box(-.45, 1.45, -1.4, 3.1, .16, .1, w2); mb.box(-.45, 1.45, 0, 3.1, .16, .1, w2); for (const q of [-1, 1]) mb.box(-.45 + q * 1.5, 1.45, -.7, .1, .155, 1.3, w2); for (let i = 0; i < 6; i++) mb.box(-1.8 + i * .54, 1.24, .1, .08, .08, .22, K_.wood); }
  for (let i = 0; i < 3; i++) archIn(mb, -1.42 + i * .96, .02, .055, [0, 1], .7, 1.1, w, i === 1);
  mb.cyl(1.62, -.4, -.75, .78, .85, 10, K_.brick, .74); mb.dome(1.62, .45, -.75, .74, 10, shade(K_.brick, .94), .8, 3); mb.box(1.62, -.1, .0, .5, .62, .12, shade(K_.brick, .8)); mb.box(1.62, -.1, .07, .3, .44, .02, [1, .42, .1]);
  { const h = 2.3 + lvl * .3; mb.box(1.62, .6, -1.3, .5, .7, .5, K_.brick); mb.cyl(1.62, 1.3, -1.3, .24, h - .9, 8, K_.brick, .16); mb.cyl(1.62, .4 + h, -1.3, .22, .13, 8, shade(K_.brick, .8), .22, K_.dark); }
  for (let i = 0; i < 2 + Math.min(2, lvl); i++) { const u = -1.75 + i * .62; mb.cyl(u, -.2, .62, .23, .56, 9, K_.woodL, .25, ink[i]); }
  for (const q of [-1, 1]) mb.box(-.55 + q * 1.5, -.3, 1.5, .09, 1.75, .09, K_.wood); mb.bar([-2.05, 1.38, 1.5], [.95, 1.38, 1.5], .035, K_.wood);
  for (let i = 0; i < 4; i++) { const a = -1.92 + i * .72, b2 = a + .56, c = ink[(i + 1) % 5], c2 = shade(c, .84), d = .42 + (i % 2) * .14, m = (a + b2) / 2; for (const s2 of [1, -1]) { const zz = 1.5 + s2 * .025, zb = 1.5 + s2 * .1; const F = (p0, p1, lo0, lo1, cc) => { const A = [p0, 1.4, zz], B = [p1, 1.4, zz], C = [p1, lo1, zb], D = [p0, lo0, zb]; if (s2 > 0) mb.quad(D, C, B, A, cc); else mb.quad(A, B, C, D, cc); }; F(a, m, d, d + .06, c); F(m, b2, d + .06, d - .02, c2); } }
  mb.box(.62, -.1, 1.05, .5, .38, .4, K_.woodL, K_.wood); mb.cyl(1.35, -.1, 1.0, .2, .42, 8, K_.mud, .13, K_.dark); mb.cyl(1.72, -.1, .82, .16, .34, 8, K_.tuff, .1, K_.dark); mb.at(0, 0, 0);
}
function bazaar(mb, x, y, z, lvl, st, r) {
  if (st === 'yurt') { for (let i = 0; i < 2 + lvl; i++) house(mb, 'yurt', x + (i - 1.5) * 2.6, y, z, 2.2, 2.2, 2, r); return; }
  const w = st === 'geo' || st === 'rus' ? K_.stone : K_.mud;
  for (let i = 0; i < 3 + lvl; i++) { const sx = x + (i - (2 + lvl) / 2) * 1.5, c = [K_.cloth1, K_.cloth2, K_.cloth3, K_.white][i % 4]; const zb = z + 3.5, zf = z + 4.5, c2 = shade(c, .82); // a stall: four poles, a striped cloth sagging between them with a hem in front, a counter with the wares on it
    for (const q of [-.58, .58]) { mb.box(sx + q, y - .4, zb, .07, 1.93, .07, K_.wood); mb.box(sx + q, y - .4, zf, .07, 1.5, .07, K_.wood); }
    for (let j = 0; j < 4; j++) { const xa = sx - .64 + j * .32, xb = xa + .32, cc = j % 2 ? c2 : c, zm = (zb + zf) / 2; mb.quad([xa, y + 1.21, zm], [xb, y + 1.21, zm], [xb, y + 1.54, zb - .06], [xa, y + 1.54, zb - .06], cc); mb.quad([xa, y + 1.11, zf + .08], [xb, y + 1.11, zf + .08], [xb, y + 1.21, zm], [xa, y + 1.21, zm], cc); mb.tri([xa, y + 1.11, zf + .08], [(xa + xb) / 2, y + .97, zf + .09], [xb, y + 1.11, zf + .08], cc); }
    mb.box(sx, y - .4, z + 4.0, .96, .86, .5, K_.woodL, K_.wood); for (let j = 0; j < 3; j++) { const gx = sx - .31 + j * .31, k = (i * 3 + j) % 5, gc = [[.72, .2, .12], [.85, .62, .16], [.3, .42, .16], [.5, .2, .34], [.82, .74, .56]][k]; if (k % 2) { mb.cyl(gx, y + .45, z + 4.0, .11, .1, 7, K_.woodL, .14); mb.dome(gx, y + .55, z + 4.0, .125, 7, gc, .7, 2); } else { mb.box(gx, y + .45, z + 4.0, .24, .08, .34, gc); mb.box(gx + .02, y + .53, z + 4.0, .22, .07, .3, shade(gc, 1.25)); } } }
  if (lvl >= 2) { mb.box(x, y, z - 2.4, 6.6, 1.9, 1.3, w, shade(w, .85)); mb.box(x, y, z + 2.4, 6.6, 1.9, 1.3, w, shade(w, .85)); mb.box(x - 2.65, y, z, 1.3, 1.9, 3.5, w, shade(w, .85)); mb.box(x + 2.65, y, z, 1.3, 1.9, 3.5, w, shade(w, .85)); // a caravanserai: rooms round a court behind pointed arches, a low vault over every room, a tall gate
    { const w3 = shade(w, .85), GD = [K_.cloth1, null, K_.woodL, null, [.76, .66, .46]]; mb.box(x, y, z + 3.1, 1.7, 2.6, .3, shade(w, 1.08), w3); for (const q of [-1, 1]) mb.cyl(x + q * .86, y, z + 3.12, .16, 2.75, 7, w3, .12); archIn(mb, x, y, z + 3.25, [0, 1], .95, 1.75, w, 1); mb.box(x, y + 2.14, z + 3.25, 1.4, .26, .05, [.16, .32, .62]);
      for (let i = -3; i <= 3; i++) { if (i) archIn(mb, x + i * .86, y + .1, z + 3.05, [0, 1], .56, 1.35, w); archIn(mb, x + i * .86, y + .1, z - 3.05, [0, -1], .56, 1.35, w); }
      for (let i = -2; i <= 2; i++) for (const q of [-1, 1]) { archIn(mb, x + q * 3.3, y + .1, z + i * 1.05, [q, 0], .62, 1.35, w); archIn(mb, x + i * .78, y, z + q * 1.75, [0, -q], .58, 1.4, w, (i + q) % 2, GD[(i + 5 + q) % 5]); if (Math.abs(i) < 2) archIn(mb, x + q * 2.0, y, z + i * 1.0, [-q, 0], .66, 1.4, w, i === 0, GD[(i + 4) % 5]); }
      for (let i = -3; i <= 3; i++) for (const q of [-1, 1]) mb.dome(x + i * .9, y + 1.9, z + q * 2.4, .38, 8, shade(w, 1.05), .5, 2); for (let i = -1; i <= 1; i++) for (const q of [-1, 1]) mb.dome(x + q * 2.7, y + 1.9, z + i * 1.05, .38, 8, shade(w, 1.05), .5, 2);
      for (const q of [-1, 1]) { mb.box(x, y + 1.9, z + q * 2.98, 6.6, .2, .12, w3); mb.box(x + q * 3.24, y + 1.9, z, .12, .2, 5.9, w3); } } mb.cyl(x, y, z, .5, .3, 8, K_.stone, .5, K_.water); }
  if (lvl >= 3) { // the covered bazaar: a vaulted street with a pointed door at either end, shop niches down its sides, a skylight in every dome
    const bx = x + 6.2, w2 = shade(w, .84), dm = st === 'pers' ? K_.mud3 : K_.lead; mb.box(bx, y, z, 2.3, 1.5, 7, w, w2); mb.box(bx, y + 1.5, z, 2.46, .1, 7.16, w2);
    for (let i = -2; i <= 2; i++) { mb.dome(bx, y + 1.6, z + i * 1.4, .66, 10, dm, .85, 3); mb.cyl(bx, y + 2.14, z + i * 1.4, .13, .1, 6, w2, .13, K_.dark); for (const sd of [-1, 1]) { mb.box(bx + sd * 1.165, y + .12, z + i * 1.4, .05, 1.0, .86, w2); mb.box(bx + sd * 1.185, y + .12, z + i * 1.4, .05, .86, .66, K_.dark); mb.box(bx + sd * 1.32, y, z + i * 1.4, .3, .3, .7, [K_.cloth1, K_.cloth3, K_.cloth2, K_.woodL, K_.cloth1][i + 2]); } }
    for (const sd of [-1, 1]) { mb.box(bx, y, z + sd * 3.6, 1.7, 2.3, .3, shade(w, 1.06), w2); mb.box(bx, y, z + sd * 3.77, .9, 1.25, .05, K_.dark); mb.tri([bx - sd * .45, y + 1.25, z + sd * 3.795], [bx + sd * .45, y + 1.25, z + sd * 3.795], [bx, y + 1.8, z + sd * 3.795], K_.dark); if (st === 'pers') mb.box(bx, y + 1.92, z + sd * 3.77, 1.4, .24, .05, [.16, .32, .62]); } }
}
// barracks: a long house with a gallery before it, a drill yard with straw men and stacked muskets; then a second wing and a walled court with a gate; then guns and a watch-tower
function barracks(mb, x, y, z, lvl, st) {
  const w = st === 'rus' ? K_.white : st === 'geo' || st === 'aul' ? K_.stone : K_.mud2, w2 = shade(w, .85), pitched = st === 'rus' || st === 'geo' || st === 'ott', rf = st === 'rus' ? K_.green : K_.tile, straw = [.82, .7, .36]; mb.at(x, y, z - (lvl >= 2 ? 2.2 : .8)); // the whole yard keeps within the round of ground set aside for it
  const wing = (zc, f) => { // f: which way the front looks
    mb.box(0, -.4, zc, 6, 2.2, 1.7, w, w2); mb.box(0, -.4, zc, 6.1, .56, 1.8, shade(K_.stoneD, .95));
    if (pitched) { mb.gable(0, 1.8, zc, 6.36, 2.0, .85, rf, w); for (const u of [-1.7, 1.9]) mb.box(u, 2.1, zc - .3 * f, .26, .85, .26, K_.brick, K_.dark); }
    else { for (const q of [-1, 1]) { mb.box(0, 1.8, zc + q * .8, 6.1, .14, .14, w2); mb.box(q * 2.98, 1.8, zc, .14, .135, 1.46, w2); } for (let i = 0; i < 10; i++) for (const q of [-1, 1]) mb.box(-2.79 + i * .62, 1.94, zc + q * .8, .3, .2, .14, w); }
    const fz = zc + f * .85; for (let i = -3; i <= 3; i++) { const u = i * .82; if (i === 0) { mb.box(u, .16, fz + f * .012, .82, 1.32, .06, K_.wood); for (const q of [-1, 1]) mb.box(u + q * .17, .16, fz + f * .03, .32, 1.2, .06, shade(K_.wood, .78 + q * .06)); } else { mb.box(u, .72, fz + f * .012, .4, .62, .05, K_.woodL); mb.box(u, .77, fz + f * .03, .28, .5, .05, K_.dark); mb.box(u, .77, fz + f * .045, .03, .5, .05, K_.woodL); mb.box(u, 1.0, fz + f * .045, .28, .03, .048, K_.woodL); } }
    for (let i = 0; i < 6; i++) { const u = -2.75 + i * 1.1; mb.box(u, -.4, zc + f * 1.5, .12, 1.78, .12, K_.wood); mb.box(u, 1.26, zc + f * 1.5, .4, .07, .13, K_.woodL); }
    { const a = zc + f * .84, b2 = zc + f * 1.68, c = pitched ? shade(rf, st === 'rus' ? 1.12 : .92) : K_.woodL, A = [-3, 1.68, a], B = [3, 1.68, a], C = [3, 1.36, b2], D = [-3, 1.36, b2]; if (f > 0) { mb.quad(D, C, B, A, c); mb.quad([-3, 1.32, b2], [-3, 1.62, a], [3, 1.62, a], [3, 1.32, b2], K_.wood); } else { mb.quad(A, B, C, D, c); mb.quad([-3, 1.62, a], [-3, 1.32, b2], [3, 1.32, b2], [3, 1.62, a], K_.wood); } mb.box(0, 1.29, zc + f * 1.66, 6.02, .07, .05, K_.wood); }
  };
  wing(0, 1); const yz = lvl >= 2 ? 2.2 : 2.35; // stacked muskets, a row of straw men
  for (const u of [-2.1, -1.35]) { for (let k = 0; k < 4; k++) { const a = k * 1.571 + .4; mb.bar([u + Math.cos(a) * .24, .0, yz + Math.sin(a) * .24], [u - Math.cos(a) * .035, .98, yz - Math.sin(a) * .035], .045, k % 2 ? K_.wood : [.42, .4, .38]); } }
  for (let i = 0; i < 3; i++) { const u = .75 + i * .8; mb.box(u, -.2, yz, .06, 1.0, .06, K_.wood); mb.cyl(u, .34, yz, .11, .42, 7, straw, .15); mb.dome(u, .8, yz, .09, 7, shade(straw, .9), 1.1, 2); mb.bar([u - .3, .66, yz], [u + .3, .66, yz], .075, shade(straw, .88)); }
  if (lvl >= 2) { wing(4.4, -1); mb.box(-2.92, -.4, 2.2, .16, 1.6, 2.7, w, w2); for (const q of [-1, 1]) { mb.box(2.92, -.4, 2.2 + q * .98, .16, 1.6, .74, w, w2); mb.box(2.92, -.4, 2.2 + q * .6, .3, 2.0, .24, w2); mb.box(2.92 + q * .02, 0, 2.2 + q * .27, .07, 1.3, .46, shade(K_.wood, .95 + q * .05)); } mb.box(2.92, 1.5, 2.2, .34, .24, 1.5, K_.wood); }
  if (lvl >= 3) { for (const dx of [-1.3, 1.3]) cannonModel(mb, dx, 0, -2.2, .5); mb.cyl(3.95, -.4, 0, .95, 4.0, 10, w, .84); mb.cyl(3.95, 3.6, 0, 1.0, .3, 10, w2, 1.0); for (let k = 0; k < 6; k++) { const a = k * 1.0472 + .3; mb.box(3.95 + Math.cos(a) * .86, 3.9, Math.sin(a) * .86, .1, .72, .1, K_.wood); } mb.cone(3.95, 4.6, 0, 1.2, .95, 10, pitched ? rf : K_.woodL); for (const h2 of [1.2, 2.4]) mb.box(3.95, h2, .9, .14, .4, .1, K_.dark); }
  mb.at(0, 0, 0);
}
function cannonModel(mb, x, y, z, s) { mb.box(x - .7 * s, y, z, .3 * s, 1.9 * s, 1.9 * s, K_.wood); mb.box(x + .7 * s, y, z, .3 * s, 1.9 * s, 1.9 * s, K_.wood); mb.bar([x, y + 1.1 * s, z - 1.4 * s], [x, y + 1.7 * s, z + 2.4 * s], .7 * s, K_.bronze); mb.bar([x, y + 1 * s, z - .6 * s], [x, y + .15 * s, z - 3.4 * s], .45 * s, K_.wood); }
// a plank-built boat about five long, its bow to +z: strakes from the rail to the keel, seats, a raked mast with a slanting yard and a sail full of wind. o: { sail: 0 furled, 1 set; c: colour of the top strake; tan: tanned sailcloth }
function boatHull(mb, o) {
  const N = 12, J = 5, hb = t => .78 * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(t), 2.4)), .62) * (t < 0 ? 1 : .96), rail = t => .5 + .42 * t * t + (t > 0 ? .16 * t * t * t : 0), keel = t => -.3 + .42 * Math.pow(Math.abs(t), 5), pt = (i, j, k) => { const t = -1 + 2 * i / N, v = j / J, w = hb(t) * k; return [w * Math.pow(Math.max(0, Math.cos(v * 1.5708)), .62), rail(t) + (keel(t) + (1 - k) * .5 - rail(t)) * Math.sin(v * 1.5708), t * 2.5 * (k < 1 ? .975 : 1)]; };
  const Q = (A, B, C, D, out, c) => { const n = [(B[1] - A[1]) * (C[2] - A[2]) - (B[2] - A[2]) * (C[1] - A[1]), (B[2] - A[2]) * (C[0] - A[0]) - (B[0] - A[0]) * (C[2] - A[2]), (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0])]; if (n[0] * out[0] + n[1] * out[1] + n[2] * out[2] >= 0) mb.quad(A, B, C, D, c); else mb.quad(A, D, C, B, c); }, X = (q, s) => [q[0] * s, q[1], q[2]], wd = [.44, .31, .2], top = o.c || [.5, .16, .13];
  for (const s of [-1, 1]) for (let i = 0; i < N; i++) { for (let j = 0; j < J; j++) { Q(X(pt(i, j, 1), s), X(pt(i + 1, j, 1), s), X(pt(i + 1, j + 1, 1), s), X(pt(i, j + 1, 1), s), [s, -.3, 0], j === 0 ? top : shade(wd, .82 + (j % 2) * .2)); if (j < J - 1) Q(X(pt(i, j, .9), s), X(pt(i + 1, j, .9), s), X(pt(i + 1, j + 1, .9), s), X(pt(i, j + 1, .9), s), [-s, .5, 0], shade(wd, 1.1 - (j % 2) * .16)); }
    const A = X(pt(i, 0, 1.05), s), B = X(pt(i + 1, 0, 1.05), s), C = X(pt(i + 1, 0, .86), s), D = X(pt(i, 0, .86), s); for (const q of [A, B, C, D]) q[1] += .03; Q(A, B, C, D, [0, 1, 0], K_.woodL); }
  { const fw = i => { const t = -1 + 2 * i / N, u = clamp((rail(t) - .14) / Math.max(.05, rail(t) - keel(t) - .05), 0, 1); return [hb(t) * .93 * Math.pow(Math.max(0, 1 - u * u), .31), t * 2.45]; }; for (let i = 1; i < N - 1; i++) { const A = fw(i), B = fw(i + 1); mb.quad([-A[0], .14, A[1]], [-B[0], .14, B[1]], [B[0], .14, B[1]], [A[0], .14, A[1]], shade(wd, 1.1 + (i % 2) * .1)); } } // the bottom boards, above the waterline
  for (const z of [-1.5, -.5, 1.25]) mb.box(0, .3, z, 1.22 - Math.abs(z) * .18, .06, .3, K_.woodL);
  mb.bar([0, .1, 2.42], [0, 1.42, 2.72], .12, K_.wood); mb.bar([0, .1, -2.42], [0, 1.12, -2.56], .12, K_.wood); mb.box(0, -.32, -2.66, .07, 1.25, .34, shade(wd, .8)); mb.bar([0, .92, -2.7], [0, 1.02, -1.9], .06, K_.woodL); // stem, stern post, rudder and tiller
  mb.cyl(.2, .145, 1.6, .2, .1, 8, [.66, .56, .38], .2); mb.box(-.2, .146, -1.0, .44, .3, .4, [.6, .5, .34]); // a coil of rope, a basket
  if (o.bare) { mb.bar([.3, .5, -2.2], [.12, .62, 2.3], .1, K_.wood); return; } // drawn up on land: the mast unstepped and laid along the seats
  mb.bar([0, .0, .45], [0, 3.9, .75], .11, K_.wood); const Y0 = [0, 1.35, 2.45], Y1 = [0, 4.75, -1.15]; mb.bar(Y0, Y1, .075, K_.woodL); for (const q of [[.62, .55, -.35], [-.62, .55, -.35], [0, 1.3, 2.62]]) mb.bar([0, 3.85, .74], q, .022, [.3, .24, .16]);
  const sc = o.tan ? [.78, .6, .42] : [.87, .885, .92];
  if (o.sail) { const cl = [.62, .82, -1.9], n = 6, G = (u, v) => { const e = [Y0[0], Y0[1] + (Y1[1] - Y0[1]) * u, Y0[2] + (Y1[2] - Y0[2]) * u], f = [cl[0] * u, Y0[1] - .1 + (cl[1] - Y0[1] + .1) * u, Y0[2] + (cl[2] - Y0[2]) * u], bl = .85 * Math.sin(Math.min(1, v) * 3.1416 * .8) * Math.sin(u * 3.1416 * .75); return [e[0] + (f[0] - e[0]) * v + bl, e[1] + (f[1] - e[1]) * v, e[2] + (f[2] - e[2]) * v]; }; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) mb.quad(G(i / n, j / n), G((i + 1) / n, j / n), G((i + 1) / n, (j + 1) / n), G(i / n, (j + 1) / n), shade(sc, j % 2 ? 1 : .95)); mb.bar(cl, [.3, .5, -2.1], .022, [.3, .24, .16]); }
  else for (let i = 0; i < 7; i++) { const u = (i + .5) / 7, P = [0, Y0[1] + (Y1[1] - Y0[1]) * u - .1, Y0[2] + (Y1[2] - Y0[2]) * u], h = .2; mb.bar([P[0], P[1] - h * .85, P[2] + h * .9], [P[0], P[1] + h * .85, P[2] - h * .9], .2 + (i % 2) * .05, shade(sc, .92 + (i % 2) * .08)); } // furled along the yard
  for (const s of [-1, 1]) mb.bar([s * .5, .42, -1.6], [s * .42, .46, 1.5], .05, K_.woodL); // oars laid in
}
function boat(mb, x, y, z, ang, o) { mb.at(x, y + .03, z, ang); boatHull(mb, o || {}); mb.at(0, 0, 0); }
// a landing stage on piles, running out to sea along +z from the present origin
function pier(mb, x, z0, L, w) {
  const n = Math.round(L / .34); for (let k = 0; k < n; k++) mb.box(x + ((k * 7) % 3 - 1) * .03, .46 + ((k * 5) % 3) * .012, z0 + (k + .5) * L / n, w + ((k * 11) % 4) * .05, .08, L / n * .86, shade(K_.woodL, .82 + ((k * 13) % 5) * .07));
  for (const s of [-1, 1]) { mb.box(x + s * w * .36, .33 + s * .012, z0 + L / 2, .14, .15, L, K_.wood); const m = Math.max(2, Math.round(L / 1.9)); for (let k = 0; k <= m; k++) { const z = z0 + .25 + (L - .5) * k / m, h = k === m || k % 2 ? 1.05 : .62; mb.cyl(x + s * (w / 2 + .02), -1.5, z, .13, 1.5 + h, 7, shade(K_.wood, .9), .11); mb.cyl(x + s * (w / 2 + .02), .1, z, .15, .22, 7, [.2, .24, .16], .15); } }
  mb.cyl(x + w * .22, .55, z0 + L - .9, .2, .44, 8, K_.woodL, .17, K_.wood); mb.box(x - w * .2, .55, z0 + L * .55, .5, .38, .5, [.7, .62, .44]); mb.cyl(x - w * .22, .55, z0 + L - .5, .2, .1, 8, [.66, .56, .38], .2);
}
// ---------- a whole town ----------
// the wall as a chain of circles (local units), the gateway on the south side left free
function wallRing(st, R, fort) {
  const out = []; if (st === 'yurt') { for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283; if (Math.abs(a - 1.571) < .2) continue; out.push([Math.cos(a) * R, Math.sin(a) * R, .5]); } return out; }
  if (st === 'aul') { const n = fort + 1; for (let i = 0; i < n; i++) { const a = i / n * 6.283 + .6; out.push([Math.cos(a) * R * .9, Math.sin(a) * R * .9, 1.4]); } if (fort < 2) return out; }
  const rus = st === 'rus', pts = wallPts(st, R, fort), n = pts.length, th = rus ? 2.2 : .8 + fort * .12;
  for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n], mx = (a[0] + b[0]) / 2, mz = (a[1] + b[1]) / 2, L = Math.hypot(b[0] - a[0], b[1] - a[1]), gate = !rus && Math.abs(mx) < R * .3 && mz > 0, m = Math.max(2, Math.ceil(L / (th * 1.1))); for (let k = 0; k <= m; k++) { const u = k / m; out.push([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, k === 0 ? th * 1.25 : th * .62]); } }
  return out;
}
function cityGeometry(p) {
  const P = W.P[p], s = G.prov[p], st = styleOf(P), b = s.b, fort = b.fort || 0, tier = s.pop >= 14 ? 4 : s.pop >= 9 ? 3 : s.pop >= 5 ? 2 : 1, cap = s.o !== 'ind' && F(s.o).cap === p, r = srand(p + 11), mb = new MB();
  const sights = sightsNow(P.key), hc = hAt(P.x, P.y), used = []; let hillAt = () => 0; const yAt = (x, z) => Math.max(0, (hAt(P.x + x * OS, P.y + z * OS) - hc) / OS) + hillAt(x, z); // hillAt: the terraces of an aul; whatever is built stands on them
  const wx = x => P.x + x * OS, wz = z => P.y + z * OS, dryAt = (x, z, rad) => hAt(wx(x), wz(z)) > .7 && riverD(wx(x), wz(z)) > rad * OS + .25;
  const free = (x, z, rad) => { for (const u of used) if (Math.hypot(u[0] - x, u[1] - z) < u[2] + rad) return false; return true; }, take = (x, z, rad) => { used.push([x, z, rad]); if (st === 'aul' && rad > 2.5 && Math.hypot(x, z) > 1) { const y = yAt(x, z); if (y > .05) mb.cyl(x, y - 1.7, z, rad * .84, 1.69, 14, K_.stoneD, rad * .8); } };
  const Rmax = townRoom(P); let top = 6, R = Math.min(Rmax, [0, 7, 9.5, 12, 14.5][tier] + (cap ? 1.5 : 0) + sights.length * 2.2);
  // faith in the middle
  const fl = b.faith || 0, fk = P.rel === 'bu' ? 'bu' : (P.rel === 'ch' || P.rel === 'ar') ? 'ch' : 'mo';
  // a place for a building of the given radius: as near the wished bearing and distance as dry, free ground inside the walls allows; if the town is full, the walls move out
  const slot = (ang, d, rad) => { rad = rad || 3.4; for (let grow = 0; grow < 5; grow++) { const lim = (st === 'rus' ? R * .66 : R + 1) - rad * .8; let best = null, bs = 1e9, wetB = null, ws = 1e9; for (let ri = 0; ri < 9; ri++) for (let k = 0; k < 28; k++) { const a = ang + ((k + 1) >> 1) * .2244 * (k % 2 ? 1 : -1), dd = d * R + ((ri + 1) >> 1) * 1.6 * (ri % 2 ? -1 : 1); if (dd < 0 || dd > lim) continue; const x = Math.cos(a) * dd, z = Math.sin(a) * dd, sc = ((k + 1) >> 1) * .5 + ((ri + 1) >> 1) * .9; if (!free(x, z, rad) || hAt(wx(x), wz(z)) < .7) continue; if (sc < bs && dryAt(x, z, rad * .8)) { bs = sc; best = [x, z]; } else if (sc < ws) { ws = sc; wetB = [x, z]; } } if (best) return best; if ((grow === 4 || R >= Rmax + (st === 'rus' ? 6.5 : 2.2)) && wetB) return wetB; R = Math.min(Rmax + (st === 'rus' ? 6.5 : 2.2), R + 1.1); } return rad > 1 ? slot(ang, d, rad * .82) : [Math.cos(ang) * R * d, Math.sin(ang) * R * d]; }; // a crowded town builds closer, not one house in another
  // an aul stands on terraces held up by dry-stone walls, with steps toward every gate
  if (st === 'aul') { const big = fl || tier >= 2, r1 = big ? 4.1 + Math.max(1, fl) : 4.3, r2 = Math.min(r1 + 2.5, R * .94), sd = p * 7 + 3, wob = (a, k) => 1 + .035 * Math.sin(a * 3 + sd + k) + .025 * Math.sin(a * 7 + sd * 2 + k * 3), TH = .8, gt = townGates(p, (R + 1.6) * OS); hillAt = (x, z) => { const d = Math.hypot(x, z), a = Math.atan2(z, x); return d < r1 * wob(a, 0) ? TH * 2 : d < r2 * wob(a, 1) ? TH : 0; };
    [[r2, 0, 1], [r1, TH, 0]].forEach(([rr, y0, k]) => { const n = 40, y1 = y0 + TH, pt = (i, f, y) => { const a = i / n * 6.2832, q = rr * wob(a, k) * f; return [Math.cos(a) * q, y, Math.sin(a) * q]; }; for (let i = 0; i < n; i++) { const c = shade(K_.stoneD, .92 + nhash(i, sd + k) * .2); mb.quad(pt(i + 1, 1.018, y0 - 1.2), pt(i, 1.018, y0 - 1.2), pt(i, 1, y1), pt(i + 1, 1, y1), c); mb.quad(pt(i + 1, 1.012, y1 + .1), pt(i, 1.012, y1 + .1), pt(i, .955, y1 + .1), pt(i + 1, .955, y1 + .1), shade(K_.stone, .9 + nhash(i, sd + 9) * .18)); mb.quad(pt(i + 1, 1.012, y1 - .02), pt(i, 1.012, y1 - .02), pt(i, 1.012, y1 + .1), pt(i + 1, 1.012, y1 + .1), K_.stone); mb.quad(pt(i, .955, y1 - .02), pt(i + 1, .955, y1 - .02), pt(i + 1, .955, y1 + .1), pt(i, .955, y1 + .1), K_.stone); mb.tri(pt(i + 1, .957, y1), pt(i, .957, y1), [0, y1, 0], [.6, .53, .38]); }
      for (const g of gt) { mb.at(Math.cos(g) * rr * wob(g, k), y0, Math.sin(g) * rr * wob(g, k), 1.5708 - g); for (let j = 0; j < 4; j++) mb.box(0, -1.2, .16 + j * .26, 1.5, 1.2 + TH * (4 - j) / 4.6, .28, shade(K_.stone, .9 + (j % 2) * .1)); mb.at(0, 0, 0); } }); }
  if (fl || tier >= 2) { const l = Math.max(1, fl), [x, z] = dryAt(0, 0, 3.6 + l) ? [0, 0] : slot(0, .25, 3.6 + l), y = yAt(x, z); if (fk === 'mo') mosque(mb, x, y, z, l, st); else if (fk === 'ch') church(mb, x, y, z, l, P.rel, st); else khurul(mb, x, y, z, l); take(x, z, 3.6 + l); top = 8 + l * 1.6; }
  let seaAng = null; if (P.coast) for (let d = R; d < R + 90 && seaAng == null; d += 3) for (let i = 0; i < 32; i++) { const a = i / 32 * 6.283; if (hAt(P.x + Math.cos(a) * d * OS, P.y + Math.sin(a) * d * OS) < -.4) { seaAng = a; break; } }
  sights.forEach((k, i) => { const [x, z] = k === 'maiden' && seaAng != null ? slot(seaAng, .74, 4.6) : slot((seaAng != null ? seaAng + 2.2 : 3.95) + i * 1.5, k === 'rock' || k === 'naryn' ? .7 : .6, /rock|naryn|kremlin|khanpal/.test(k) ? 6.5 : 4.6); sight(mb, k, x, yAt(x, z), z, P); take(x, z, /rock|naryn|kremlin|khanpal/.test(k) ? 6.5 : 4.6); top = Math.max(top, 10); });
  if (b.court) { const [x, z] = slot(-2.2, .58, 4.6 + b.court * .5); palace(mb, x, yAt(x, z), z, b.court, st); take(x, z, 4.6 + b.court * .5); }
  if (b.market) { const [x, z] = slot(1.2, .52, 3.6 + b.market); bazaar(mb, x, yAt(x, z), z, b.market, st, r); take(x, z, 3.6 + b.market); }
  if (b.barracks) { const [x, z] = slot(-.55, .6, 3.8 + b.barracks * .4); barracks(mb, x, yAt(x, z), z, b.barracks, st); take(x, z, 3.8 + b.barracks * .4); }
  if (b.works) { const [x, z] = slot(2.6, .6, 2.8), y = yAt(x, z); workshop(mb, x, y, z, b.works, st); take(x, z, 2.8); }
  if (b.stable) { const [x, z] = slot(.2, .62, 3.6), y = yAt(x, z); stable(mb, x, y, z, st); take(x, z + 1.4, 3.2); }
  if (b.school) { const [x, z] = slot(1.95, .47, 3.4 + (b.school || 0) * .5), y = yAt(x, z), l = b.school, w = st === 'geo' || st === 'rus' ? K_.stone : K_.brick, sz = 3.2 + l * .7; school(mb, x, y, z, l, st, w, sz); take(x, z, sz * .75); }
  if (b.mint) { const [x, z] = slot(-1.4, .36, 1.8), y = yAt(x, z); mb.box(x, y, z, 2, 2.2, 2, K_.stone); mb.dome(x, y + 2.2, z, .95, 6, K_.gold, .8, 2); take(x, z, 1.8); }
  if (b.mission) { const [x, z] = slot(3.4, .42, 2.2), y = yAt(x, z); mb.box(x, y, z, 2.8, 2.4, 2.2, K_.white); mb.gable(x, y + 2.4, z, 3, 2.4, 1.1, K_.tile, K_.white); mb.box(x + .9, y + 2.6, z, .4, 1.5, .4, K_.brick); take(x, z, 2.2); }
  if (fort >= 3 && st !== 'yurt' && st !== 'rus') { const [x, z] = slot(-1.2, .55, 3.2), y = yAt(x, z), c = st === 'pers' ? K_.brick : K_.stone; mb.box(x, y, z, 4.6, 1.4, 4.6, shade(c, .9)); mb.cyl(x, y + 1.4, z, 1.7, 5, 8, c, 1.5); for (let k = 0; k < 6; k++) mb.box(x + Math.cos(k * 1.047) * 1.3, y + 6.4, z + Math.sin(k * 1.047) * 1.3, .5, .5, .5, c); take(x, z, 3.2); top = Math.max(top, 9); }
  // the flagstaff has a place of its own on a stone foot, clear of every roof
  { const [x, z] = slot(2.3, .3, .8), y = yAt(x, z); take(x, z, .8); (CT.pole || (CT.pole = {}))[p] = [x * OS, y * OS, z * OS]; mb.cyl(x, y - .5, z, .62, .72, 8, K_.stoneD, .56, K_.stone); mb.cyl(x, y + .22, z, .4, .24, 8, K_.stone, .32); }
  // houses
  // houses stand in rings round the middle of the town, each ring facing a lane: back to back, shoulder to shoulder, the lanes left open where a street runs out to a gate
  const want = [0, 9, 16, 26, 36][tier]; let placed = 0; const gA = fort ? townGates(p, (R + 1.6) * OS) : [1.5708], Rin = st === 'rus' && fort ? R * .6 : fort ? R * .88 : R * 1.05;
  const cy = (x, y, z, k) => { // a cypress: a slender flame, its outline broken by the tips of the sprays
    if (st === 'rus') { mb.cyl(x, y - .1, z, .1 * k, .6 * k, 5, K_.wood); const a0 = nhash((x * 50) | 0, (z * 50) | 0) * 6.28; for (let i = 0; i < 5; i++) { const y0 = y + (.36 + i * .5) * k, y1 = y0 + (.95 - i * .06) * k, rr = (.78 - i * .135) * k, n = 8, c = shade([.14, .29, .18], .86 + i * .06), pt = j => { const a = a0 + i + j / n * 6.2832, q = rr * (j % 2 ? 1.1 : .78); return [x + Math.cos(a) * q, y0 - (j % 2 ? .1 : 0) * k, z + Math.sin(a) * q]; }; for (let j = 0; j < n; j++) { mb.tri(pt((j + 1) % n), pt(j), [x, y1, z], c); mb.tri(pt(j), pt((j + 1) % n), [x, y0 + .12 * k, z], shade(c, .6)); } } return; } // no cypress stands a Russian winter: firs there
    mb.cyl(x, y, z, .09 * k, .4 * k, 5, K_.wood); const N = 9, sd = nhash((x * 50) | 0, (z * 50) | 0) * 6.28, lean = .1 * k * Math.sin(sd), L = [[.26, .1], [.5, .27], [.95, .36], [1.45, .35], [2.0, .27], [2.55, .17], [3.0, .08], [3.3, 0]], ring = i => { const o = []; for (let j = 0; j < N; j++) { const an = (j + (i % 2) * .5) / N * 6.2832 + sd, rr = L[i][1] * k * (1 + .2 * Math.sin(j * 2.6 + i * 1.9 + sd)), yy = L[i][0] * k + (j % 2 ? .07 : -.05) * k * (L[i][1] > 0 ? 1 : 0); o.push([x + lean * L[i][0] / 3.3 * L[i][0] / 3.3 + Math.cos(an) * rr, y + yy, z + Math.sin(an) * rr]); } return o; };
    let A = ring(0); for (let i = 1; i < L.length; i++) { const B = ring(i), c = shade([.15, .3, .18], .86 + i * .05); for (let j = 0; j < N; j++) { const j1 = (j + 1) % N, a0 = A[j], a1 = A[j1], b0 = B[j], b1 = B[j1]; if (i % 2) { mb.tri(a0, b0, a1, c); if (L[i][1]) mb.tri(a1, b0, b1, c); } else { mb.tri(a0, b0, b1, c); mb.tri(a0, b1, a1, c); } } A = B; } }, inn = (st === 'rus' && fort ? .58 : .86) * R, g0 = r() * 6.28;
    let gs = st === 'yurt' || st === 'aul' ? 0 : tier >= 3 ? 2 : tier >= 2 ? 1 : 0; for (let t = 0; t < 90 && gs > 0; t++) { const a = g0 + t * 2.4, d = inn * (.3 + .62 * r()), x = Math.cos(a) * d, z = Math.sin(a) * d; if (!free(x, z, 2.1) || !dryAt(x, z, 1.7) || gA.some(g => Math.abs(Math.atan2(Math.sin(g - a), Math.cos(g - a))) * d < 2.6)) continue; const y = yAt(x, z); gs--; take(x, z, 2.1); mb.at(x, y, z, Math.atan2(-Math.cos(a), -Math.sin(a)));
      mb.box(0, 0, 0, 3.0, .1, 3.0, K_.sand); for (const u of [-1, 1]) for (const v of [-1, 1]) { mb.box(u * .78, .1, v * .78, 1.1, .117 + (u + 2 * v) * .006, 1.1, [.26, .4, .18]); for (let k = 0; k < 4; k++) for (let j = 0; j < 7; j++) { const t2 = j * 2.4 + k, q2 = .05 + j * .028, fc = [[.7, .16, .2], [.85, .7, .3], [.86, .82, .84], [.6, .2, .4]][k]; mb.cone(u * .78 + ((k % 2) - .5) * .56 + Math.cos(t2) * q2, .2 + (j % 3) * .025, v * .78 + ((k >> 1) - .5) * .56 + Math.sin(t2) * q2, .062, .1, 4, j % 4 === 3 ? [.24, .42, .16] : shade(fc, .85 + (j % 3) * .15)); } cy(u * 1.28, .1, v * 1.28, .62); } mb.box(0, .1, 0, .86, .16, .86, K_.stone); mb.box(0, .26, 0, .66, .02, .66, K_.water); mb.at(0, 0, 0); }
  if (st === 'yurt') { for (let t = 0; t < want * 14 && placed < want; t++) { const a = r() * 6.283, d = Math.sqrt(r()) * Rin, x = Math.cos(a) * d, z = Math.sin(a) * d; if (!free(x, z, 1.5) || !dryAt(x, z, 1.4)) continue; house(mb, st, x, yAt(x, z), z, 2.1 + r() * .5, 2.1 + r() * .5, 1.8 + r() * .5, r); take(x, z, 1.3); placed++; } }
  else { for (let ring = 0, rad = 3.4; rad < Rin && placed < want; ring++) {
    const dep = 1.5 + r() * .5, out = ring % 2 === 0, a0 = r() * 6.283; let a = 0;
    while (a < 6.283 - .12 && placed < want) {
      const w = 1.7 + r() * 1.1, da = (w + .12 + (r() < .18 ? .9 : 0)) / rad, am = a0 + a + da / 2, x = Math.cos(am) * rad, z = Math.sin(am) * rad; a += da;
      if (gA.some(g => Math.abs(Math.atan2(Math.sin(g - am), Math.cos(g - am))) * rad < 1.9 + w * .5) || !free(x, z, Math.max(w, dep) * .6) || !dryAt(x, z, Math.max(w, dep) * .6)) continue;
      let y = yAt(x, z); const h = 1.25 + r() * 1.0;
      const fx = (out ? 1 : -1) * Math.cos(am), fzz = (out ? 1 : -1) * Math.sin(am); mb.at(x, y + (placed % 11) * .006, z, Math.atan2(fx, fzz), 1); house(mb, st, 0, 0, 0, w, dep, h, r); mb.at(0, 0, 0); take(x, z, Math.max(w, dep) * .56); placed++;
    }
    rad += out ? dep + 1.3 : dep + .45; // a lane before the fronts, a narrow gap between the backs
  }
  // what the rings could not hold stands where there is room, turned to the middle of the town
  for (let t = 0; t < want * 14 && placed < want; t++) { const a = r() * 6.283, d = Math.sqrt(r()) * Rin, x = Math.cos(a) * d, z = Math.sin(a) * d, w = 1.5 + r() * 1.1, dep = 1.4 + r() * .8; if (!free(x, z, Math.max(w, dep) * .62) || !dryAt(x, z, Math.max(w, dep) * .6)) continue; let y = yAt(x, z); mb.at(x, y + (placed % 11) * .006, z, Math.atan2(-Math.cos(a), -Math.sin(a)) + (r() - .5) * .5, 1); house(mb, st, 0, 0, 0, w, dep, 1.25 + r(), r); mb.at(0, 0, 0); take(x, z, Math.max(w, dep) * .56); placed++; } }
  // green within the walls: gardens laid out in four beds round a basin, and cypresses wherever a corner is free (evergreens, so they are right in every season)
  if (st !== 'yurt') {
    let cn = [0, 4, 7, 10, 14][tier]; for (let t = 0; t < 160 && cn > 0; t++) { const a = r() * 6.283, d = Math.sqrt(r()) * inn, x = Math.cos(a) * d, z = Math.sin(a) * d; if (!free(x, z, .42) || !dryAt(x, z, .4) || gA.some(g => Math.abs(Math.atan2(Math.sin(g - a), Math.cos(g - a))) * d < 1.3)) continue; cn--; take(x, z, .4); cy(x, yAt(x, z) - .05, z, .75 + r() * .45); } }
  CT.wallSeed = p + 1; (CT.wp || (CT.wp = {}))[p] = fort && st !== 'yurt' && !(st === 'aul' && fort < 2) ? wallPts(st, R + 1.6, fort) : null; CT.ashlar = P.key === 'Derbent' || P.key === 'Baku'; if (fort) walls(mb, st, R + 1.6, fort, r, 0, 0, 0, townGates(p, (R + 1.6) * OS));
  // what the town covers goes into the registry: buildings, and the wall with its gate left open
  const tag = 't' + p; occDrop(tag); if (typeof AR !== 'undefined') AR.spot = {}; for (const u of used) occAdd(wx(u[0]), wz(u[1]), u[2] * OS * .82, OK_.bld, tag); if (fort) for (const u of wallRing(st, R + 1.6, fort)) if (riverD(wx(u[0]), wz(u[1])) > .1) occAdd(wx(u[0]), wz(u[1]), u[2] * OS, OK_.wall, tag); CT.gate[p] = fort && st !== 'rus' && st !== 'aul' ? [P.x, P.y + (st === 'yurt' ? R + 1.6 : wallAt(wallPts(st, R + 1.6, fort), 1.5708)) * OS] : [P.x, P.y + (R + .4) * OS];
  // harbour
  if (P.coast) {
    let best = null; for (let i = 0; i < 24 && !best; i++) for (let d = R + 3; d < R + 80; d += 3) { const a = i / 24 * 6.283, x = Math.cos(a) * d, z = Math.sin(a) * d; if (hAt(P.x + x * OS, P.y + z * OS) < -.5) { best = [a, d]; break; } }
    if (best && best[1] < R + 70) { const [a, d] = best, x = Math.cos(a) * d, z = Math.sin(a) * d, y = -hc / OS, nb = Math.min(4, (b.port || 0) + (P.res === 'fish' ? 2 : 1)), CB = [[.5, .16, .13], [.14, .36, .4], [.78, .7, .5], [.2, .26, .42]];
      // the quay stands along the shore, whichever way the shore runs: its back to the land, its face to the deep water
      let d0 = d; for (let q = d; q > R; q -= .5) { if (hAt(P.x + Math.cos(a) * q * OS, P.y + Math.sin(a) * q * OS) > .12) break; d0 = q; } const qx = Math.cos(a) * d0, qz = Math.sin(a) * d0; let gx = 0, gz = 0; for (let k = 0; k < 24; k++) { const t = k / 24 * 6.2832; for (const e of [2.5, 5]) { const h = clamp(hAt(wx(qx) + Math.cos(t) * e, wz(qz) + Math.sin(t) * e), -1, 1); gx -= Math.cos(t) * h; gz -= Math.sin(t) * h; } }
      const an = Math.hypot(gx, gz) > .5 ? Math.atan2(gz, gx) : a, ang = -an + 1.571, cs = Math.cos(ang), sn = Math.sin(ang), loc = (u, v) => [qx + u * cs + v * sn, qz - u * sn + v * cs], sea = (u, v, r2) => { for (let k = 0; k < 6; k++) { const q = loc(u + Math.cos(k * 1.047) * r2, v + Math.sin(k * 1.047) * r2); if (hAt(wx(q[0]), wz(q[1])) > -.12) return false; } return true; };
      const QL = 9 + tier * 1.4, ok = !occHit(wx(qx), wz(qz), 3, OK_.bld | OK_.yard); let berths = [];
      if (d0 < R + 40 && ok) { mb.at(qx, y, qz, ang); mb.box(0, -1.2, .2, QL, 1.7, 2.0, K_.stone, shade(K_.stone, 1.07)); for (let k = 0, m = Math.round(QL / .8); k < m; k++) mb.box(-QL / 2 + (k + .5) * QL / m, .5, 1.12, QL / m * .94, .15 + (k % 3) * .012, .3, shade(K_.stone, .84 + (k % 2) * .1)); for (const s of [-1, 1]) mb.box(s * (QL / 2 + .25), -1.2, .1, .55, 1.5, 1.7, K_.stoneD, K_.stone);
        for (let k = 0; k < 5; k++) mb.box(-QL * .3, -1.2, 1.36 + k * .26, 1.5, 1.52 - k * .28, .27, K_.stoneD, K_.stone); for (let k = -2; k <= 2; k++) { mb.cyl(k * QL * .2 + .3, .5, .92, .13, .32, 7, K_.stoneD, .1); mb.cyl(k * QL * .2 + .3, .8, .92, .16, .1, 7, K_.stoneD, .16); }
        for (let k = 0; k < 4; k++) mb.cyl(QL * .27 + (k % 2) * .46, .5, -.35 + (k >> 1) * .46, .2, .45, 8, K_.woodL, .17, K_.wood); mb.box(QL * .08, .5, -.25, .7, .4, .5, [.7, .62, .44]); mb.box(QL * .1, .9, -.25, .55, .3, .44, [.62, .5, .36]); mb.box(-QL * .08, .5, -.3, .5, .34, .5, K_.woodL);
        const px = QL * .36, PL = 5.5 + (b.port || 0) * 1.5; pier(mb, px, 1.1, PL, 1.25); berths.push([px - 1.7, 1.6 + PL * .55], [px + 1.7, 2.0 + PL * .5]); if (b.port >= 2) { pier(mb, -QL * .08, 1.1, PL, 1.25); berths.push([-QL * .08 - 1.7, 1.8 + PL * .55]); }
        if (b.port) { mb.box(-QL * .22, .5, -1.9, 4.2, 1.6, 1.8, K_.mud2, shade(K_.mud2, .85)); mb.gable(-QL * .22, 2.1, -1.9, 4.5, 2.1, .7, K_.tile, K_.mud2); for (let i = -1; i <= 1; i++) archIn(mb, -QL * .22 + i * 1.25, .5, -1.0, [0, 1], .7, 1.25, K_.mud2, i === 0); }
        mb.at(0, 0, 0); }
      let put = 0; for (const q of berths) if (put < nb && sea(q[0], q[1], 1.3)) { const w = loc(q[0], q[1]); boat(mb, w[0], y, w[1], ang + (put % 2 ? 3.1416 : 0) + (r() - .5) * .12, { c: CB[(p + put) % 4], tan: put % 2 }); put++; }
      for (let t = 0; t < 30 && put < nb; t++) { const u = (r() - .5) * QL * 1.6, v = 6 + r() * 9; if (!sea(u, v, 2.6) || (ok && Math.abs(u - QL * .36) < 3.2 && v < 11)) continue; const w = loc(u, v); boat(mb, w[0], y, w[1], r() * 6.28, { c: CB[(p + put) % 4], sail: 1, tan: put % 2 }); put++; break; } }
  }
  // the land's trade made visible, outside the walls and on the ground as it lies there, be it lower than the town
  const low = (x, z) => (hAt(wx(x), wz(z)) - hc) / OS - .2;
  if (P.res === 'oil') for (let i = 0; i < 3 + (b.works || 0); i++) { const a = 2 + i * .9, x = Math.cos(a) * (R + 7 + i), z = Math.sin(a) * (R + 7 + i), y = low(x, z); mb.bar([x - 1, y, z - 1], [x, y + 3.6, z], .2, K_.wood); mb.bar([x + 1, y, z - 1], [x, y + 3.6, z], .2, K_.wood); mb.bar([x, y, z + 1.2], [x, y + 3.6, z], .2, K_.wood); mb.cyl(x, y, z, .8, .5, 8, K_.stoneD, .8, K_.dark); }
  if (P.res === 'salt') for (let i = 0; i < 4; i++) { const a = 4 + i * .5, x = Math.cos(a) * (R + 6), z = Math.sin(a) * (R + 6); const y = low(x, z), k = .8 + (i % 3) * .2; mb.cone(x, y - .2, z, 1.05 * k, 1.35 * k, 10, K_.white); mb.cone(x + .8 * k, y - .2, z + .5, .6 * k, .8 * k, 9, shade(K_.white, .95)); }
  CT.R[p] = R * OS; CT.H[p] = top * OS; return mb.geo();
}
function cityKey(p) { const s = G.prov[p], b = s.b; return (s.pop >= 14 ? 4 : s.pop >= 9 ? 3 : s.pop >= 5 ? 2 : 1) + '|' + (s.o !== 'ind' && F(s.o).cap === p ? 1 : 0) + '|' + Object.keys(b).sort().map(k => k + b[k]).join(',') + '|' + sightsNow(W.P[p].key).length; }
function initCities(scene) {
  CT.scene = scene; CT.flagGeo = new THREE.PlaneGeometry(5.6, 3.7, 6, 1); CT.flagGeo.translate(2.8, 0, 0);
  const pos = CT.flagGeo.attributes.position; for (let i = 0; i < pos.count; i++) pos.setZ(i, Math.sin(pos.getX(i) * 1.1) * .32); CT.flagGeo.computeVertexNormals();
  CT.poleGeo = new THREE.CylinderGeometry(.09, .15, 1, 7); CT.poleGeo.translate(0, .5, 0); CT.poleMat = new THREE.MeshLambertMaterial({ color: 0x7a5530 }); CT.flagMat = {}; CT.poles = new THREE.InstancedMesh(CT.poleGeo, CT.poleMat, W.P.length); CT.poles.frustumCulled = false; CT.poles.matrixAutoUpdate = false; scene.add(CT.poles); CT.fins = new THREE.InstancedMesh(new THREE.LatheGeometry([[0, -.12], [.13, -.1], [.1, 0], [.24, .16], [.28, .34], [.2, .52], [.07, .7], [.045, 1.0], [0, 1.25]].map(q => new THREE.Vector2(q[0], q[1])), 7), new THREE.MeshLambertMaterial({ color: 0xd9a93a, emissive: 0x3a2806 }), W.P.length); CT.fins.frustumCulled = false; CT.fins.matrixAutoUpdate = false; scene.add(CT.fins); CT.far = {}; CT.farDirty = {};
  const sc = mkCanvas(64, 128), x = sc.getContext('2d'); for (let i = 0; i < 9; i++) { const y = 118 - i * 13, rad = 7 + i * 2.6, g = x.createRadialGradient(32 + Math.sin(i * 1.3) * 5, y, 1, 32 + Math.sin(i * 1.3) * 5, y, rad); g.addColorStop(0, `rgba(30,26,24,${.7 - i * .055})`); g.addColorStop(1, 'rgba(30,26,24,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 128); }
  const fg = x.createRadialGradient(32, 122, 1, 32, 122, 9); fg.addColorStop(0, 'rgba(255,170,60,.95)'); fg.addColorStop(1, 'rgba(255,90,20,0)'); x.fillStyle = fg; x.fillRect(0, 100, 64, 28);
  const st = new THREE.CanvasTexture(sc); st.colorSpace = THREE.SRGBColorSpace; CT.smokeMat = paleMat(new THREE.SpriteMaterial({ map: st, transparent: true, depthWrite: false, fog: true }));

}
const FLAGU = { uT: { value: 0 } };
function flagMatOf(f) { // cloth that moves in the wind: the fly end swings widest
  if (CT.flagMat[f]) return CT.flagMat[f]; const m = CT.flagMat[f] = new THREE.MeshLambertMaterial({ map: flagTexture(f), side: THREE.DoubleSide, alphaTest: .4 });
  m.onBeforeCompile = sh => { sh.uniforms.uT = FLAGU.uT; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform float uT;').replace('#include <begin_vertex>', 'vec3 transformed = vec3(position); { float fw = clamp(abs(position.x) / 9.0, 0.0, 1.0); float ph = uT * 3.4 - position.x * 0.8; transformed.z += (sin(ph + position.y * 0.35) * 0.55 + sin(ph * 1.9 + 1.0) * 0.16) * fw; transformed.y += sin(ph * 0.8 + 0.6) * 0.14 * fw; transformed.x -= (1.0 - cos(ph)) * 0.1 * fw; }'); };
  return m;
}
// a town under siege: the besiegers' tents in a half-ring beyond cannon shot, a saps' zigzag, gun batteries behind wicker gabions, pickets and cooking fires — each thing set on its own fair piece of ground
function siegeGeo(p) {
  const P = W.P[p], hc = hAt(P.x, P.y), r = srand(p * 7 + 3), mb = new MB(), R0 = wallMax(p) + 1.4, fires = [], done = [];
  const spot = (a, d, rad) => { for (let k = 0; k < 9; k++) { const aa = a + (k % 2 ? 1 : -1) * ((k + 1) >> 1) * .16, x = P.x + Math.cos(aa) * (d + (k > 4 ? 2 : 0)), y = P.y + Math.sin(aa) * (d + (k > 4 ? 2 : 0)); if (!siteOK(x, y, rad, { slope: .5, river: .4, road: .5, dry: .5, mask: OK_.bld | OK_.yard | OK_.wall | OK_.field }) || treeHit(x, y, rad) || done.some(q => Math.hypot(q[0] - x, q[1] - y) < q[2] + rad)) continue; done.push([x, y, rad]); return [x, y, aa]; } return null; };
  const at = (q, turn) => mb.at(q[0] - P.x, hAt(q[0], q[1]) - hc, q[1] - P.y, turn, OS * .86);
  const base = .5 + r() * 2.2; // the side they have come from: toward the viewer, so that the camp is seen
  // batteries: two or three guns side by side, trained on the wall
  for (let b = 0; b < 2; b++) { const q = spot(base + (b ? .62 : -.55), R0 + 2.0, 1.9); if (!q) continue; at(q, Math.atan2(-Math.cos(q[2]), -Math.sin(q[2]))); mb.box(0, 0, 2.4, 7.4, .35, 1.4, K_.earth);
    for (let i = -3; i <= 3; i++) { mb.cyl(i * 1.05, .3, 2.5, .5, 1.15, 9, i % 2 ? [.56, .44, .28] : [.5, .39, .24], .54, K_.earth); for (const h of [.6, 1.0]) mb.cyl(i * 1.05, .3 + h * .8, 2.5, .56, .06, 9, [.42, .32, .2], .56); }
    for (const x of [-1.6, 1.6]) { cannonModel(mb, x, 0, .4, .62); mb.box(x + 1.0, 0, -1.2, .5, .4, .5, K_.woodL); for (let k = 0; k < 4; k++) mb.ball(x - 1.0 + (k % 2) * .24, .13 + (k >> 1) * .1, -1.2 + (k >> 1) * .2, .13, .13, .13, [.16, .16, .17], 5); } }
  // the camp: round and ridged tents by turns, the commander's great tent with its standard in the middle
  for (let i = 0; i < 15; i++) { const col = (i % 5) - 2, row = (i / 5) | 0, q = i === 7 ? spot(base, R0 + 8.6, 2.1) : spot(base + col * .19 + (row % 2) * .06, R0 + 6.2 + row * 2.7, 1.25); if (!q) continue; at(q, Math.atan2(-Math.cos(q[2]), -Math.sin(q[2])) + (r() - .5) * .5); const big = i === 7, k = big ? 1.6 : 1, c = big ? K_.cloth1 : [K_.white, K_.felt, [.82, .74, .58]][i % 3];
    if (big || i % 3 !== 1) { mb.cyl(0, 0, 0, 1.35 * k, .95 * k, 12, c, 1.42 * k); mb.cone(0, .95 * k, 0, 1.56 * k, 1.5 * k, 12, shade(c, .93)); mb.cyl(0, .9 * k, 0, 1.5 * k, .14 * k, 12, big ? K_.gold : K_.cloth1, 1.56 * k); mb.box(0, 0, 1.36 * k, .62 * k, .9 * k, .08, K_.dark); mb.cone(0, 2.4 * k, 0, .07, .5, 5, K_.gold); for (let g = 0; g < 6; g++) { const a = g * 1.047 + .5; mb.bar([Math.cos(a) * 1.5 * k, .95 * k, Math.sin(a) * 1.5 * k], [Math.cos(a) * 2.1 * k, 0, Math.sin(a) * 2.1 * k], .025, K_.wood); } }
    else { const w = 1.15, l = 1.6, h = 1.7; for (const sd of [-1, 1]) mb.quad([sd * w, 0, -l], [sd * w, 0, l], [0, h, l], [0, h, -l], sd > 0 ? c : shade(c, .9)); for (const z of [-l, l]) { mb.tri([-w, 0, z], [w, 0, z], [0, h, z], shade(c, .82)); } mb.box(0, 0, l + .02, .4, .9, .04, K_.dark); mb.box(0, h - .04, 0, .06, .08, l * 2 + .5, K_.wood); }
    if (big) { mb.box(2.6, 0, .6, .1, 5.2, .1, K_.wood); mb.quad([2.65, 4.1, .6], [4.3, 4.3, .75], [4.3, 5.1, .75], [2.65, 5.1, .6], K_.cloth1); mb.quad([2.65, 5.1, .59], [4.3, 5.1, .74], [4.3, 4.3, .74], [2.65, 4.1, .59], K_.cloth1); } }
  // fires with a kettle, stacked muskets
  for (let i = 0; i < 4; i++) { const q = spot(base + (i - 1.5) * .26, R0 + 4.9 + (i % 2) * 5.6, .8); if (!q) continue; at(q, r() * 6.28); for (let k = 0; k < 3; k++) { const a = k * 2.09; mb.bar([Math.cos(a) * .7, 0, Math.sin(a) * .7], [0, 1.4, 0], .05, K_.wood); mb.bar([Math.cos(a) * .5, .1, Math.sin(a) * .5], [-Math.cos(a) * .3, .16, -Math.sin(a) * .3], .13, [.24, .17, .12]); } mb.ball(0, .7, 0, .3, .24, .3, [.12, .11, .11], 7); mb.ball(0, .24, 0, .26, .2, .26, [1, .5, .14], 6); for (let m = 0; m < 5; m++) { const a = m * 1.257; mb.bar([1.8 + Math.cos(a) * .4, 0, Math.sin(a) * .4], [1.8 - Math.cos(a) * .08, 1.75, -Math.sin(a) * .08], .045, K_.wood); } fires.push([q[0] - P.x, hAt(q[0], q[1]) - hc, q[1] - P.y]); }
  // the zigzag trench creeping toward the wall
  { const q0 = spot(base + .1, R0 + 3.2, .5); if (q0) { const a0 = q0[2]; for (let k = 0; k < 5; k++) { const d = R0 + 4.2 - k * .8, a = a0 + (k % 2 ? .05 : -.05), a2 = a0 + (k % 2 ? -.05 : .05), A = [P.x + Math.cos(a) * d, P.y + Math.sin(a) * d], B = [P.x + Math.cos(a2) * (d - .8), P.y + Math.sin(a2) * (d - .8)], L = Math.hypot(B[0] - A[0], B[1] - A[1]) / OS / .86, mx = (A[0] + B[0]) / 2, my = (A[1] + B[1]) / 2; mb.at(mx - P.x, hAt(mx, my) - hc, my - P.y, -Math.atan2(B[1] - A[1], B[0] - A[0]), OS * .86); mb.box(0, 0, .38, L, .42 + k * .004, .5, K_.earth, shade(K_.earth, 1.1)); mb.box(0, 0, -.1, L, .05 + k * .004, .44, [.22, .17, .12]); } } }
  mb.at(0, 0, 0); const g = mb.geo(); g.userData.fires = fires; return g;
}
// rebuild whatever changed (called after ownership / building changes)
function refreshCities() {
  if (!GFX.on || !G) return;
  for (let p = 0; p < W.P.length; p++) {
    const P = W.P[p], s = G.prov[p], k = cityKey(p), hc = hAt(P.x, P.y);
    if (CT.key[p] !== k) { CT.key[p] = k; const old = CT.mesh[p]; if (old) { CT.scene.remove(old); for (const g of old.userData.g) g.dispose(); } const cg = cityGeometry(p), m = new THREE.Mesh(cg, GFX.pmat); m.userData.g = [cg, geoFar(cg, .3), geoFar(cg, .07)]; geoWeld(cg); { const sg = m.userData.g[2]; sg.deleteAttribute('normal'); sg.deleteAttribute('color'); geoWeld(sg); } /* the shadow's copy needs only its shape */ m.visible = !GFX.far; CT.farDirty[cityRegion(p)] = 1; m.position.set(P.x, hc, P.y); m.scale.setScalar(OS); m.castShadow = false; m.receiveShadow = true; m.matrixAutoUpdate = false; m.updateMatrix(); { const sh = new THREE.Mesh(m.userData.g[2], GFX.cast); sh.castShadow = true; sh.matrixAutoUpdate = false; m.add(sh); } CT.scene.add(m); CT.mesh[p] = m; } // the shadow is thrown by a copy without the small parts
    let fg = CT.flag[p];
    if (!fg) { fg = CT.flag[p] = new THREE.Group(); const fl = new THREE.Mesh(CT.flagGeo, flagMatOf(s.o)); fg.add(fl); fg.userData = { fl, o: null }; CT.scene.add(fg); }
    const cap = s.o !== 'ind' && F(s.o).cap === p, ph = CT.H[p] + (cap ? 3.6 : 2.3), sc = cap ? .78 : .55;
    const po = CT.pole[p] || [0, 0, 0], pt = ph + 3.9 * sc * .5; fg.position.set(P.x + po[0], hc, P.y + po[2]); CT.poles.setMatrixAt(p, _cm.makeScale(.7, pt - po[1], .7).setPosition(P.x + po[0], hc + po[1], P.y + po[2])); CT.fins.setMatrixAt(p, _cm.makeScale(.62, .62, .62).setPosition(P.x + po[0], hc + pt, P.y + po[2])); CT.fins.instanceMatrix.needsUpdate = true; CT.poles.instanceMatrix.needsUpdate = true; fg.userData.fl.position.set(0, ph, 0); fg.userData.fl.scale.setScalar(sc);
    if (fg.userData.o !== s.o) { fg.userData.o = s.o; fg.userData.fl.material = flagMatOf(s.o); }
    // siege camp
    let camp = CT.camp[p];
    if (s.siege) { if (!camp) { camp = CT.camp[p] = new THREE.Mesh(siegeGeo(p), GFX.pmat); camp.position.set(P.x, hc, P.y); camp.castShadow = true; camp.receiveShadow = true; CT.scene.add(camp); for (const q of camp.geometry.userData.fires) { const sm = new THREE.Sprite(CT.smokeMat); sm.scale.set(1.6, 5, 1); sm.position.set(q[0], q[1] + 2.6, q[2]); camp.add(sm); } } camp.visible = true; }
    else if (camp) camp.visible = false;
  }
  // smoke over wasted villages
  let i = 0;
  refreshVillages();
  for (let vi = 0; vi < W.vill.length; vi++) { const v = W.vill[vi], dv = G.vill[vi].d; if (!dv) continue; let sp = CT.smoke[i]; if (!sp) { sp = CT.smoke[i] = new THREE.Sprite(CT.smokeMat); CT.scene.add(sp); } const h = 3 + dv * .7; sp.scale.set(h * .5, h, 1); sp.position.set(v.x, hAt(v.x, v.y) + h / 2, v.y); sp.visible = true; i++; }
  for (; i < CT.smoke.length; i++) CT.smoke[i].visible = false;
}
const _cm = new THREE.Matrix4();
// from high above, the towns of a quarter of the map are drawn as one thing (their larger faces only)
function cityRegion(p) { const P = W.P[p]; return Math.min(3, (P.x / MAP.W * 4) | 0) + Math.min(3, (P.y / MAP.H * 4) | 0) * 4; }
function citiesFar(far) {
  for (const p in CT.mesh) if (CT.mesh[p]) CT.mesh[p].visible = !far;
  for (const k in CT.far) CT.far[k].visible = !!far; if (!far) return;
  for (const k in CT.farDirty) {
    const old = CT.far[k]; if (old) { CT.scene.remove(old); old.geometry.dispose(); delete CT.far[k]; } const p3 = [], n3 = [], c3 = [];
    for (const p in CT.mesh) { const m = CT.mesh[p]; if (!m || cityRegion(p) !== +k) continue; const g = m.userData.g[1], P = g.attributes.position.array, N = unpack3(g.attributes.normal), C = unpack3(g.attributes.color), px = m.position.x, py = m.position.y, pz = m.position.z; for (let i = 0; i < P.length; i += 3) { p3.push(P[i] * OS + px, P[i + 1] * OS + py, P[i + 2] * OS + pz); n3.push(N[i], N[i + 1], N[i + 2]); c3.push(C[i], C[i + 1], C[i + 2]); } }
    if (!p3.length) continue; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p3, 3)); g.setAttribute('normal', packN(n3)); g.setAttribute('color', packC(c3)); g.computeBoundingSphere();
    const m = new THREE.Mesh(g, GFX.pmat); m.receiveShadow = true; m.matrixAutoUpdate = false; CT.scene.add(m); CT.far[k] = m;
  }
  CT.farDirty = {};
}
function updateCities(now) { const yaw = V.yaw, an = GFX.anim; for (const p in CT.flag) { const f = CT.flag[p]; f.rotation.y = yaw + (an ? Math.sin(now / 520 + p * 1.7) * .16 : 0); } }
