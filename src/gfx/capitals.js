'use strict';
// ===================== THE CAPITALS =====================
// The five great seats are known from one another by their outline, before any name is read: Bakı by the Maiden Tower, the palace of the Shirvanshahs on its terrace and a double wall by the sea;
// Təbriz by the many domes of its covered bazaar and the brick mass of the Ark; İrəvan by the bluff over the Zəngi and the blue dome; Gəncə by the paired minarets, the plane trees and the red drum towers;
// Şuşa by the sheer rock and the houses with walls of coloured glass.
// stone: the colour of all dressed stone in the town · wall, drum: the walls and the shape of their towers · deck: the height of the rock the town stands on · outer: a second, lower wall
const CAPITALS = {
  Baku: { stone: [[.76, .65, .45], [.6, .5, .35]], wall: [.74, .62, .42], outer: 2.8, houses: .8, build: capBaku },
  Tabriz: { wall: [.68, .53, .37], houses: .65, build: capTabriz },
  Erivan: { stone: [[.72, .47, .39], [.47, .36, .33]], wall: [.64, .45, .42], deck: 3.0, rock: [.34, .3, .29], gorge: [1.75, 3.9], houses: .8, build: capErivan },
  Ganja: { wall: [.6, .31, .23], drum: true, houses: .7, build: capGanja },
  Shusha: { stone: [[.74, .72, .66], [.55, .53, .48]], wall: [.72, .7, .64], deck: 5.2, rock: [.43, .41, .38], gorge: null, houses: .6, build: capShusha },
};
// each builder gets c = { mb, P, st, fl, sights, r, put(ang, d, rad, scale, draw) } and returns the height of what it raised
function capBaku(c) {
  const { mb } = c, st = K_.stone;
  // the palace stands high over the town on two terraces, its stair to the south
  c.put(-2.5, .26, 7.2, 1, () => { mb.box(0, -.4, 0, 13.2, 1.5, 8.6, shade(st, .82), shade(st, .95)); mb.box(0, 1.1, -.4, 12, 1.1, 7.2, shade(st, .9), st);
    for (let i = -6; i <= 6; i++) { mb.box(i * 1.0, 1.1, 3.16, .46, .42, .3, st); mb.lancet(i * 1.0, -.1, 4.31, .52, 1.0, K_.dark); }
    for (let k = 0; k < 7; k++) mb.box(0, -.4, 4.4 + k * .32, 2.6, 2.6 - k * .36, .33, shade(st, k % 2 ? 1.12 : 1.0));
    mb.sub(-.7, 2.2, -.5, 0, 1.3, () => sight(mb, 'shahs', 0, 0, 0, c.P)); });
  // the Maiden Tower, taller than everything else on the shore
  c.put(-.35, .66, 5.2, 1, () => mb.sub(-1.1, 0, 0, 0, 1.65, () => sight(mb, 'maiden', 0, 0, 0, c.P)));
  return 17;
}
// a hall of brick vaults: walls pierced by stall arches, a dome over every bay
function capVault(mb, z, w, d, h, n, rr, col) {
  mb.box(0, 0, z, w, h, d, col, shade(col, .8)); mb.box(0, h, z, w + .2, .16, d + .2, shade(col, 1.16));
  for (let i = 0; i < n; i++) { const u = (i - (n - 1) / 2) * w / n; for (const q of [-1, 1]) { mb.lancet(u, 0, z + q * (d / 2 + .02), w / n * .62, h * .84, K_.dark); }
    mb.cyl(u, h + .16, z, rr * 1.04, .22, 10, shade(col, .92)); mb.dome(u, h + .38, z, rr, 10, shade(col, i % 2 ? 1.16 : 1.06), .82, 3); mb.cyl(u, h + .38 + rr * .8, z, .14, .34, 6, K_.dark, .14); }
}
function capTabriz(c) {
  const { mb } = c, br = [.74, .52, .35];
  // the great covered bazaar: three long vaulted aisles and the high dome of its crossing
  c.put(1.75, .2, 7.6, 1.12, () => { capVault(mb, -2.9, 13.6, 2.5, 2.2, 7, .92, br); capVault(mb, 2.9, 13.6, 2.5, 2.2, 7, .92, br); capVault(mb, 0, 15.2, 2.8, 3.1, 7, 1.04, shade(br, .95));
    mb.box(0, 0, 0, 4.4, 4.2, 4.4, br, shade(br, .84)); mb.box(0, 4.2, 0, 4.6, .18, 4.6, shade(br, 1.18)); mb.cyl(0, 4.38, 0, 2.15, .9, 14, br); for (let i = 0; i < 8; i++) { const a = i * .7854 + .39; mb.box(Math.cos(a) * 2.12, 4.55, Math.sin(a) * 2.12, .26, .5, .26, K_.dark); }
    mb.dome(0, 5.28, 0, 2.25, 16, shade(br, 1.14), .88, 4); mb.cyl(0, 7.1, 0, .42, .7, 8, br); mb.dome(0, 7.8, 0, .48, 8, K_.teal, .9, 2); mb.cone(0, 8.15, 0, .07, .7, 5, K_.gold);
    mb.box(0, 0, 4.4, 3.2, 4.4, .7, shade(br, 1.05), shade(br, .8)); mb.box(0, 4.4, 4.4, 3.4, .2, .8, [.16, .32, .62]); sArch(mb, 0, 0, 4.76, 1.7, 3.5, K_.sand, K_.dark, K_.wood);
    for (let i = -3; i <= 3; i++) if (i) mb.quad([i * 1.9 - .6, 1.7, 4.18], [i * 1.9 + .6, 1.7, 4.18], [i * 1.9 + .6, 1.35, 5.1], [i * 1.9 - .6, 1.35, 5.1], [K_.cloth1, K_.cloth3, K_.cloth2][(i + 6) % 3]); });
  c.put(-.62, .7, 6.4, 1.6, () => sight(mb, 'arg', 0, 0, 0, c.P));
  c.put(-2.45, .68, 4.8, 1.12, () => sight(mb, 'blue', 0, 0, 0, c.P));
  return 13;
}
function capErivan(c) {
  const { mb } = c, tf = [.76, .52, .42], bl = [.07, .3, .7];
  // the mosque of the fortress: one great blue dome on a high tiled drum, a court of arches, a single minaret
  if (c.sights.includes('blue')) c.put(-1.57, .2, 5.6, 1.45, () => sight(mb, 'blue', 0, 0, 0, c.P));
  else c.put(-1.57, .18, 5.4, 1.22 + c.fl * .06, () => { mb.box(0, 0, 0, 6, 3.2, 5, tf, shade(tf, .85)); mb.box(0, 3.2, 0, 6.2, .16, 5.2, [.93, .89, .8]); sArcade(mb, 0, .3, 0, 6, 5, 2.0, 5, 4, shade(tf, .72));
    mb.cyl(0, 3.36, 0, 2.2, 1.9, 16, [.1, .24, .55]); mb.cyl(0, 3.5, 0, 2.26, .3, 16, K_.teal, 2.26); mb.cyl(0, 4.85, 0, 2.26, .24, 16, K_.sand, 2.26); for (let i = 0; i < 8; i++) { const a = i * .7854 + .39; mb.box(Math.cos(a) * 2.18, 3.95, Math.sin(a) * 2.18, .3, .7, .3, K_.dark); }
    mb.ogee(0, 5.09, 0, 2.5, 4.4, bl, 24, 16); mb.cone(0, 9.4, 0, .11, 1.1, 5, K_.gold); mb.ball(0, 9.7, 0, .2, .2, .2, K_.gold, 6);
    mb.box(0, 0, 2.7, 3.0, 4.6, .6, [.13, .34, .6], shade(tf, .8)); mb.box(0, 4.6, 2.7, 3.2, .18, .7, K_.teal); sArch(mb, 0, 0, 3.01, 1.6, 3.7, K_.sand, K_.dark, K_.wood);
    minaret(mb, 4.2, 0, 1.6, 10.5, [.76, .52, .42], 'dome', .55); });
  // the serdar's palace leans out over the gorge, its hall all glass
  c.put(2.5, .66, 4.6, 1, () => { palace(mb, 0, 0, 0, 2, 'pers'); });
  return 12;
}
// a plane tree of the old squares: a pale mottled trunk, boughs, a broad crown in heaps
function capChinar(mb, k, seed) {
  const bark = [.76, .72, .6]; mb.cyl(0, -.2, 0, .42 * k, 2.3 * k, 7, bark, .27 * k);
  for (let i = 0; i < 3; i++) { const a = seed + i * 2.1; mb.bar([0, 1.9 * k, 0], [Math.cos(a) * 1.2 * k, 3.4 * k, Math.sin(a) * 1.2 * k], .18 * k, bark); }
  for (let i = 0; i < 6; i++) { const a = seed + i * 1.256, d = i ? 1.25 * k : 0, y = (i ? 3.6 + (i % 3) * .38 : 4.9) * k, s = (i ? 1.18 : 1.45) * k; mb.ball(Math.cos(a) * d, y, Math.sin(a) * d, s, s * .74, s, shade([.24, .4, .13], .9 + (i % 3) * .14), 7); }
}
function capGanja(c) {
  const { mb } = c, br = [.72, .34, .24], T1 = [.16, .32, .62];
  // Shah Abbas's Friday mosque: a long hall of red brick, one broad dome, and before it the two tall minarets, alike as twins
  c.put(-1.57, .16, 6.2, 1.08 + c.fl * .05, () => { mb.box(0, 0, -.6, 9, 3.0, 5, br, shade(br, .85)); mb.box(0, 3.0, -.6, 9.2, .18, 5.2, [.9, .82, .68]); sArcade(mb, 0, .3, -.6, 9, 5, 1.9, 7, 4, shade(br, .68));
    mb.cyl(0, 3.18, -.6, 2.3, .95, 16, br); for (let i = 0; i < 8; i++) { const a = i * .7854 + .39; mb.box(Math.cos(a) * 2.27, 3.38, -.6 + Math.sin(a) * 2.27, .26, .52, .26, K_.dark); } mb.cyl(0, 4.13, -.6, 2.4, .14, 16, [.9, .82, .68], 2.4); mb.ogee(0, 4.27, -.6, 2.3, 3.0, shade(br, 1.1), 20, 0); mb.cone(0, 7.2, -.6, .08, .8, 5, K_.gold);
    for (const q of [-1, 1]) { mb.dome(q * 3.4, 3.18, -.6, .95, 10, shade(br, 1.08), .9, 3); }
    mb.box(0, 0, 2.25, 3.0, 4.4, .8, br, shade(br, .8)); mb.box(0, 4.4, 2.25, 3.2, .18, .9, T1); sArch(mb, 0, 0, 2.66, 1.7, 3.6, [.9, .82, .68], K_.dark, K_.wood);
    for (const q of [-1, 1]) { mb.box(q * 4.5, 0, 2.4, 1.9, 3.2, 1.9, br, shade(br, .85)); minaret(mb, q * 4.5, 3.0, 2.4, 10.5, br, 'dome', .66); } });
  // the plane trees of the mosque square
  [[.75, .36], [2.4, .36], [1.15, .56], [2.0, .56], [-.15, .62], [3.3, .62], [1.57, .3]].forEach(([a, d], i) => c.put(a, d, 1.7, 1, () => capChinar(mb, .9 + (i % 3) * .13, i * 1.7)));
  return 15;
}
// a house of Şuşa: a stone floor below, above it a whole wall of coloured glass in a wooden lattice, and a steep roof with deep eaves
function capShebeke(mb, w, k) {
  const st = K_.stone, wd = [.4, .25, .15], GL = [[.1, .5, .55], [.9, .66, .12], [.74, .12, .1], [.14, .26, .68], [.2, .55, .24]];
  mb.box(0, -.3, 0, w, 1.75, 2.7, st, shade(st, .85)); sArch(mb, -w * .22, 0, 1.36, .7, 1.2, shade(st, 1.1), K_.dark, K_.wood); mb.box(w * .22, .45, 1.37, .5, .6, .05, K_.dark);
  mb.box(0, 1.45, .1, w + .3, .16, 3.0, wd); mb.box(0, 1.61, 0, w, 1.9, 2.7, [.93, .9, .82], [.82, .78, .7]);
  const n = 5, pw = (w - .35) / n; for (let i = 0; i < n; i++) { const u = (i - (n - 1) / 2) * pw; mb.box(u, 1.72, 1.36, pw * .9, 1.62, .06, wd); for (let a = 0; a < 2; a++) for (let b = 0; b < 4; b++) mb.box(u + (a - .5) * pw * .38, 1.8 + b * .36, 1.4, pw * .32, .29, .05, GL[(i * 2 + a + b * 3 + k) % 5]); mb.lancet(u, 3.02, 1.43, pw * .74, .38, GL[(i + k) % 5]); }
  mb.box(0, 3.5, 0, w + .9, .14, 3.5, wd); mb.pyr(0, 3.64, 0, w + .8, 3.4, 1.5, k % 2 ? [.55, .22, .16] : [.46, .27, .2]);
  for (const q of [-1, 1]) mb.box(q * (w * .3), 3.9, -.5, .34, 1.4, .34, st);
}
function capShusha(c) {
  const { mb } = c;
  // the khan's house in the middle of the town, and the tall glazed houses of the beys about it
  c.put(-1.57, .22, 5.2, 1.3, () => { capShebeke(mb, 6.2, 0); mb.sub(-4.2, 0, -.3, 0, 1, () => capShebeke(mb, 2.4, 1)); mb.sub(4.2, 0, -.3, 0, 1, () => capShebeke(mb, 2.4, 3)); mb.pyr(0, 4.9, 0, 3.0, 2.2, 1.5, [.55, .22, .16]); });
  [[.15, .58], [2.95, .58], [.9, .6], [2.3, .6], [-.6, .7]].forEach(([a, d], i) => c.put(a, d, 2.4, .9 + (i % 2) * .1, () => capShebeke(mb, 3.6, i + 1)));
  if (c.fl) c.put(-2.5, .68, 3.2, 1, () => { const st = K_.stone; mb.box(0, 0, -.4, 4.4, 2.6, 3.2, st, shade(st, .85)); sArcade(mb, 0, .25, -.4, 4.4, 3.2, 1.6, 4, 3, shade(st, .72)); mb.pyr(0, 2.6, -.4, 4.7, 3.5, .9, K_.tile); for (const q of [-1, 1]) minaret(mb, q * 2.3, 0, 1.4, 6.5 + c.fl, K_.brick, 'dome', .38); });
  if (c.sights.includes('gate')) c.put(1.57, .74, 4.2, .9, () => sight(mb, 'gate', 0, 0, 0, c.P));
  return 9;
}
// the rock a town stands on: its flat top out to a little past the wall, the broken faces below, a ramp down from every gate.
// wall: the corners of the wall · Y(x, z): the ground under a point of the town · o: { deck, rock, gorge: [from, to] the side a river runs under }. Returns the outline of the foot
function capRock(mb, wall, ground, o, gates, seed) {
  const N = 56, D = o.deck, col = o.rock, top = [], mid = [], foot = [], steep = a => { if (!o.gorge) return Math.sin(a) > -.35 ? 1 : .4; const t = (a + 6.2832) % 6.2832; return t > o.gorge[0] && t < o.gorge[1] ? 1 : .25; };
  for (let i = 0; i < N; i++) { const a = i / N * 6.2832, c = Math.cos(a), s = Math.sin(a), j = nhash(i * 7 + seed, 3), k = nhash(i * 5 + seed, 11), R = wallAt(wall, a) + 1.25 + j * .5, b = steep(a), R1 = R + (b > .8 ? -.1 + k * .8 : .8 + k * .6), R2 = R + (b > .8 ? .7 + j * .7 : 2.2 + j * .6);
    top.push([c * R, D, s * R]); mid.push([c * R1, D * (.35 + k * .35), s * R1]); foot.push([c * R2, ground(c * R2, s * R2) - .5, s * R2]); }
  for (let i = 0; i < N; i++) { const j = (i + 1) % N, h = nhash(i * 3 + seed, 17), h2 = nhash(i * 3 + seed, 29);
    mb.tri([0, D - .02, 0], top[j], top[i], shade([.6, .52, .38], .94 + (i % 3) * .03));
    mb.tri(top[i], top[j], mid[j], shade(col, .86 + h * .42)); mb.tri(top[i], mid[j], mid[i], shade(col, .78 + h2 * .36));
    mb.tri(mid[i], mid[j], foot[j], shade(col, .72 + h2 * .4)); mb.tri(mid[i], foot[j], foot[i], shade(col, .66 + h * .36));
    mb.quad(top[j], top[i], [top[i][0] * .965, D + .06, top[i][2] * .965], [top[j][0] * .965, D + .06, top[j][2] * .965], [.38, .45, .2]);
    const f = foot[i]; if (steep(i / N * 6.2832) > .8 && i % 2) mb.ball(f[0] * 1.02, f[1] + .6, f[2] * 1.02, .6 + h * .7, .5 + h2 * .6, .6 + h * .5, shade(col, .8 + h2 * .3), 5);
    if (i % 5 === 2) mb.ball(mid[i][0] * 1.01, mid[i][1], mid[i][2] * 1.01, .45, .36, .45, [.22, .34, .14], 5); }
  // the ramps: a road of stone from each gate down to the ground
  const ends = gates.map(g => { const c = Math.cos(g), s = Math.sin(g), a = wallAt(wall, g) + .4, b = a + 2.2 + D * 1.35, w = 1.15, y = ground(c * b, s * b) + .06, at = (d, side, v) => [c * d - s * side, v, s * d + c * side];
    const m = a + 1.9, A = at(a, -w, D + .08), B = at(a, w, D + .08), C = at(m, w, D + .08), E = at(m, -w, D + .08), F2 = at(b, w, y), G2 = at(b, -w, y), sc = shade(col, 1.12), low = p => [p[0], ground(p[0], p[2]) - .5, p[2]];
    const road = [.55, .46, .32]; mb.quad(A, E, C, B, shade(road, 1.06)); mb.quad(E, G2, F2, C, road); for (const [p, q] of [[A, E], [E, G2]]) mb.quad(q, p, low(p), low(q), sc); for (const [p, q] of [[B, C], [C, F2]]) mb.quad(p, q, low(q), low(p), shade(sc, .86));
    for (const side of [-w, w]) { const e = side < 0 ? 0 : .03; mb.bar(at(a, side, D + .25 + e), at(m, side, D + .25 + e), .16, K_.stoneD); mb.bar(at(m, side, D + .25 + e), at(b, side, y + .2 + e), .16, K_.stoneD); } // a hair apart, not in one plane
    return [g, b]; });
  // the river in the bottom of the gorge, under the steep side
  if (o.gorge) for (let a = o.gorge[0], da = (o.gorge[1] - o.gorge[0]) / 14, k = 0; k < 14; k++, a += da) { const P2 = (t, out) => { const R = wallAt(wall, t) + out + Math.sin(t * 5) * .5, x = Math.cos(t) * R, z = Math.sin(t) * R; return [x, ground(x, z) + .14, z]; };
    mb.quad(P2(a, 1.9), P2(a + da, 1.9), P2(a + da, 5.0), P2(a, 5.0), shade([.16, .42, .6], 1 + (k % 3) * .06)); mb.quad(P2(a, 5.0), P2(a + da, 5.0), P2(a + da, 5.5), P2(a, 5.5), [.62, .56, .42]); }
  return { outline: foot.map(q => [q[0], q[2]]), ends };
}
