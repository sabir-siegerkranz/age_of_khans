'use strict';
// ===================== WHAT STANDS WHERE =====================
// One registry of everything that takes up ground: buildings, walls, yards, stalls, rivers, roads.
// Whoever places a thing asks here first; the audit (audit.js) asks here afterwards.
const OK_ = { bld: 1, wall: 2, yard: 4, still: 8, tree: 16, field: 32, town: 64 };
const OCC = { cs: 4, map: new Map(), wet: null, road: null, n: 0 };
// the river's drawn course: the same curve for the bed, the water and the registry
function riverRaw(R) {
  const raw = []; R.forEach((p, i) => { const x = LX(p[0]), y = LY(p[1]); if (!i) raw.push([x, y]); else { const q = R[i - 1], ax = raw[raw.length - 1][0], ay = raw[raw.length - 1][1], cx = LX(q[0]), cy = LY(q[1]), ex = i === R.length - 1 ? x : (cx + x) / 2, ey = i === R.length - 1 ? y : (cy + y) / 2; for (let t = 1; t <= 8; t++) { const u = t / 8; raw.push([(1 - u) * (1 - u) * ax + 2 * u * (1 - u) * cx + u * u * ex, (1 - u) * (1 - u) * ay + 2 * u * (1 - u) * cy + u * u * ey]); } } });
  return raw;
}
// the rivers as they really run: the surveyed line drawn out into bends, gentle in the narrow valleys and wide on the plain; a tributary still ends in the river it feeds
function riverLine(R) {
  if (!OCC.rv) { OCC.rv = new Map(); const step = 2.5, raws = RIVERS.map(Q => { const r = riverRaw(Q), o = [r[0].slice()]; let acc = 0; for (let i = 1; i < r.length; i++) { const a = r[i - 1], b = r[i], L = Math.hypot(b[0] - a[0], b[1] - a[1]); let t = step - acc; while (t <= L) { o.push([a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L]); t += step; } acc = (acc + L) % step; } o.push(r[r.length - 1].slice()); return o; });
    const bent = raws.map((r, ri) => { const n = r.length; return r.map((p, i) => { const a = r[Math.max(0, i - 2)], b = r[Math.min(n - 1, i + 2)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, s = i * step, big = riverW(ri) > 1, T = clamp(Math.min(i, n - 1 - i) * step / 26, 0, 1), A = (big ? 5.4 : 3.6) * (.45 + 1.1 * vnoise(s / 70 + ri * 9, ri * 3.3)) * T, m = (Math.sin(s / (big ? 11.5 : 8.5) + 2.4 * vnoise(s / 44, ri * 5.1) + ri) * .7 + (vnoise(s / 9 + ri * 4, 7.7) - .5) * .9) * A; return [p[0] - (b[1] - a[1]) / l * m, p[1] + (b[0] - a[0]) / l * m]; }); });
    raws.forEach((r, ri) => { for (const end of [0, 1]) { const e = end ? r[r.length - 1] : r[0]; let best = 5, to = null; raws.forEach((q, qi) => { if (qi === ri) return; q.forEach((p, k) => { const d = Math.hypot(p[0] - e[0], p[1] - e[1]); if (d < best) { best = d; to = bent[qi][k]; } }); }); if (!to) continue; const L = bent[ri], n = L.length, dx = to[0] - e[0], dy = to[1] - e[1]; for (let k = 0; k < Math.min(12, n); k++) { const t = 1 - k / 12, w = t * t * (3 - 2 * t), P = L[end ? n - 1 - k : k]; P[0] += dx * w; P[1] += dy * w; } } });
    RIVERS.forEach((Q, i) => OCC.rv.set(Q, bent[i])); }
  return OCC.rv.get(R);
}
const riverW = ri => ri < 2 || ri === 3 ? 1.15 : .75; // half-width of the water
// distance fields (in tenths of a unit, capped) to the nearest river bank and the nearest road edge
function occRaster() {
  const w = MAP.W, h = MAP.H, wet = OCC.wet = new Uint8Array(w * h).fill(255), road = OCC.road = new Uint8Array(w * h).fill(255);
  // each cell near a piece of the line takes its distance from the nearest of the points set half a unit apart along it
  const stamp = (A, pts, half, rad, K) => { K = K || 20; const lim = new Float32Array(256); for (let v = 0; v < 256; v++) { const q = (v + .5) / K + half; lim[v] = q * q; } for (let s = 0; s + 1 < pts.length; s++) { const a = pts[s], b = pts[s + 1], dx = b[0] - a[0], dy = b[1] - a[1], L2 = dx * dx + dy * dy, n = Math.max(1, Math.ceil(Math.sqrt(L2) / .5)), i0 = Math.max(0, Math.floor(Math.min(a[0], b[0])) - rad), i1 = Math.min(w - 1, Math.floor(Math.max(a[0], b[0])) + rad), j0 = Math.max(0, Math.floor(Math.min(a[1], b[1])) - rad), j1 = Math.min(h - 1, Math.floor(Math.max(a[1], b[1])) + rad);
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const px = i + .5 - a[0], py = j + .5 - a[1], t = L2 ? Math.max(0, Math.min(n, Math.round((px * dx + py * dy) / L2 * n))) / n : 0, ex = px - dx * t, ey = py - dy * t, d2 = ex * ex + ey * ey, k = j * w + i; if (d2 >= lim[A[k]]) continue; const x = a[0] + dx * t, y = a[1] + dy * t; if (Math.abs(i - Math.floor(x)) > rad || Math.abs(j - Math.floor(y)) > rad) continue; const v = Math.min(254, Math.round(Math.max(0, Math.sqrt(d2) - half) * K)); if (v < A[k]) A[k] = v; } } };
  RIVERS.forEach((R, ri) => stamp(wet, riverLine(R), riverW(ri) + .35, 25, 10));
  OCC.stamp = stamp;
}
// roads are stamped once the towns have taken their final places
function occRoads() { OCC.rl = []; for (let i = 0; i < W.roads.length; i++) OCC.stamp(OCC.road, roadLine(i), .62, 4); }
// a road that would run along in the bed of a river is led along the bank instead, and over the water once and straight across, or not at all where both its ends lie on one side. army: the way of a march, which the rules reckon over the cells of the old line; it keeps to the road where there is one
function roadCross(r, army) { const wet = q => riverD(q[0], q[1]) < 1.9, w = MAP.W, h = MAP.H;
  for (let i = 0; i < r.length; i++) { if (!wet(r[i])) continue; let j = i, m = 9; while (j < r.length && wet(r[j])) m = Math.min(m, riverD(r[j][0], r[j][1])), j++; if (m > .3 || j - i <= 14) { i = j; continue; }
    const a = Math.max(0, i - 9), b = Math.min(r.length - 1, j + 8), cut = r.slice(a, b + 1), x0 = Math.max(1, Math.floor(Math.min(...cut.map(q => q[0]))) - 14), x1 = Math.min(w - 2, Math.ceil(Math.max(...cut.map(q => q[0]))) + 14), y0 = Math.max(1, Math.floor(Math.min(...cut.map(q => q[1]))) - 14), y1 = Math.min(h - 2, Math.ceil(Math.max(...cut.map(q => q[1]))) + 14), W_ = x1 - x0 + 1, n = W_ * (y1 - y0 + 1);
    const cost = new Float32Array(n), D = new Float32Array(n).fill(1e9), from = new Int32Array(n).fill(-1), done = new Uint8Array(n), towns = W.P.filter(P => [r[0], r[r.length - 1]].every(e => Math.hypot(P.x - e[0], P.y - e[1]) > 3) && P.x > x0 - 20 && P.x < x1 + 20 && P.y > y0 - 20 && P.y < y1 + 20);
    for (let k = 0; k < n; k++) { const x = x0 + k % W_ + .5, y = y0 + (k / W_ | 0) + .5, d = riverD(x, y); cost[k] = W.grid[(y | 0) * w + (x | 0)] >= W.P.length ? 1e6 : (towns.some(P => Math.hypot(P.x - x, P.y - y) < townReach(P) + 3) ? army ? 40 : 1e6 : 1) + (d < .1 ? 10 : d < 3 ? 4 : d < 4.5 ? .6 : 0); if (army && roadD(x, y) < .4) cost[k] *= .4; }
    const at = q => clamp(Math.floor(q[0]) - x0, 0, W_ - 1) + clamp(Math.floor(q[1]) - y0, 0, y1 - y0) * W_, A = at(r[a]), B = at(r[b]), open = [A]; D[A] = 0;
    while (open.length) { let o = 0; for (let q = 1; q < open.length; q++) if (D[open[q]] < D[open[o]]) o = q; const k = open[o]; open[o] = open[open.length - 1]; open.pop(); if (done[k]) continue; done[k] = 1; if (k === B) break; const x = k % W_, y = k / W_ | 0; for (let v = -1; v <= 1; v++) for (let u = -1; u <= 1; u++) { const X = x + u, Y = y + v; if (!u && !v || X < 0 || X >= W_ || Y < 0 || Y > y1 - y0) continue; const e = Y * W_ + X, c = D[k] + Math.hypot(u, v) * (cost[k] + cost[e]) / 2; if (c < D[e]) { D[e] = c; from[e] = k; open.push(e); } } }
    if (D[B] > 1e5) { i = j; continue; } const way = []; for (let k = from[B]; k >= 0 && k !== A; k = from[k]) way.push([x0 + k % W_ + .5, y0 + (k / W_ | 0) + .5]); r.splice(a + 1, b - a - 1, ...way.reverse()); i = a + 1 + way.length; const s = Math.max(1, a - 8), e = Math.min(r.length - 2, i + 8); for (let it = 0; it < 24; it++) { const q = r.slice(s - 1, e + 2); for (let k = s; k <= e; k++) for (const c of [0, 1]) r[k] = c ? [r[k][0], (q[k - s][1] + q[k - s + 1][1] * 2 + q[k - s + 2][1]) / 4] : [(q[k - s][0] + q[k - s + 1][0] * 2 + q[k - s + 2][0]) / 4, r[k][1]]; } } }
// a bridge is straight, so the road that comes to one is straight over the water too: a bend there ran along the river beside its own deck
function roadSpan(r, spans) { const wet = q => riverD(q[0], q[1]) < 1.9; for (let i = 0; i < r.length; i++) { if (!wet(r[i])) continue; let j = i, m = 9; while (j < r.length && wet(r[j])) m = Math.min(m, riverD(r[j][0], r[j][1])), j++; const a = Math.max(0, i - 4), b = Math.min(r.length - 1, j + 3); let A = r[a], B = r[b], far = 0; if (m > .3 || Math.hypot(A[0] - B[0], A[1] - B[1]) > 22) { i = j; continue; }
    // two roads that come to the river side by side share one bridge
    { const s = spans.find(s => Math.hypot((s[0][0] + s[1][0] - A[0] - B[0]) / 2, (s[0][1] + s[1][1] - A[1] - B[1]) / 2) < 5); if (s) { const o = Math.hypot(s[0][0] - A[0], s[0][1] - A[1]) + Math.hypot(s[1][0] - B[0], s[1][1] - B[1]) < Math.hypot(s[1][0] - A[0], s[1][1] - A[1]) + Math.hypot(s[0][0] - B[0], s[0][1] - B[1]); if (Math.min(a, r.length - 1 - b) > 4) { A = o ? s[0] : s[1]; B = o ? s[1] : s[0]; far = 1; } } else spans.push([A.slice(), B.slice()]); }
    for (let k = a; k <= b; k++) { const t = (k - a) / (b - a); r[k] = [A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t]; } if (far) { // the road that turns aside to another's bridge does it from afar and in one curve, or a string of camels treads on itself
      const bow = (P, Q, u, v) => { const l = Math.hypot(Q[0] - P[0], Q[1] - P[1]), n = Math.max(2, Math.round(l)), o = [], k = l * .42; for (let i = 1; i < n; i++) { const t = i / n, w = 1 - t, c = [w * w * w, 3 * w * w * t, 3 * w * t * t, t * t * t]; o.push([0, 1].map(e => c[0] * P[e] + c[1] * (P[e] + u[e] * k) + c[2] * (Q[e] - v[e] * k) + c[3] * Q[e])); } return o; }, way = (P, Q) => { const l = Math.hypot(Q[0] - P[0], Q[1] - P[1]) || 1; return [(Q[0] - P[0]) / l, (Q[1] - P[1]) / l]; };
      const s = Math.max(0, a - 18), e = Math.min(r.length - 1, b + 18), d = way(A, B), L = bow(r[s], A, way(r[s], r[Math.min(a, s + 2)]), d), R = bow(B, r[e], d, way(r[Math.max(b, e - 2)], r[e])); r.splice(b + 1, e - b - 1, ...R); r.splice(s + 1, a - s - 1, ...L); i = s + L.length + b - a + 1; continue; }
    const s = Math.max(1, a - 8), e = Math.min(r.length - 2, b + 8); for (let it = 0; it < 12; it++) { const q = r.slice(s - 1, e + 2); for (let k = s; k <= e; k++) r[k] = [0, 1].map(c => (q[k - s][c] + q[k - s + 1][c] * 2 + q[k - s + 2][c]) / 4); } i = b; } }
// a road as everything sees it: the same rounded line for the ribbon, the travellers, the grading and the registry; it runs on to a town that has stepped aside from its river
function roadLine(i) { const c = OCC.rl || (OCC.rl = []); if (c[i]) return c[i]; let p = W.roads[i].map(q => [cellX(q), cellY(q)]); const ext = e => { for (const P of W.P) if (P.x0 != null && Math.hypot(P.x0 - e[0], P.y0 - e[1]) < 4.5) return [P.x, P.y]; return null; }, a = ext(p[0]), b = ext(p[p.length - 1]);
  // the road turns off to the town's new place from where it passes nearest to it (it does not run on to the old site and double back)
  const turn = (q, T) => { let bi = 0, bd = 1e9, run = 0; for (let k = 0; k < q.length && run < 45; k++) { if (k) run += Math.hypot(q[k][0] - q[k - 1][0], q[k][1] - q[k - 1][1]); const d = Math.hypot(q[k][0] - T[0], q[k][1] - T[1]); if (d < bd) { bd = d; bi = k; } } return [T].concat(q.slice(Math.min(bi + 1, q.length - 1))); };
  if (a) p = turn(p, a); if (b) p = turn(p.slice().reverse(), b).reverse();
  for (let it = 0; it < 3; it++) { const q = [p[0]]; for (let k = 0; k + 1 < p.length; k++) { const u = p[k], v = p[k + 1]; q.push([u[0] * .75 + v[0] * .25, u[1] * .75 + v[1] * .25], [u[0] * .25 + v[0] * .75, u[1] * .25 + v[1] * .75]); } q.push(p[p.length - 1]); p = q; }
  // no corner tighter than a loaded camel can turn: the line is stepped out evenly and its bends are eased
  { const r = [p[0]]; let acc = 0; for (let k = 1; k < p.length; k++) { const u = p[k - 1], v = p[k], L = Math.hypot(v[0] - u[0], v[1] - u[1]); let t = 1 - acc; while (t <= L) { r.push([u[0] + (v[0] - u[0]) * t / L, u[1] + (v[1] - u[1]) * t / L]); t += 1; } acc = (acc + L) % 1; } r.push(p[p.length - 1]); roadCross(r); for (let it = 0; it < 16; it++) { const q = r.map(v => v.slice()); for (let k = 1; k + 1 < r.length; k++) { q[k][0] = (r[k - 1][0] + r[k][0] * 2 + r[k + 1][0]) / 4; q[k][1] = (r[k - 1][1] + r[k][1] * 2 + r[k + 1][1]) / 4; } for (let k = 1; k + 1 < r.length; k++) r[k] = q[k]; } roadSpan(r, c.spans || (c.spans = [])); p = r; }
  return c[i] = p; }
// distance from a point to the river bank / road edge (0 = on it; ~12 = far away)
const fieldAt = (A, x, y, K) => { if (!A) return 12; const w = MAP.W, h = MAP.H, fx = clamp(x - .5, 0, w - 1.001), fy = clamp(y - .5, 0, h - 1.001), i = fx | 0, j = fy | 0, u = fx - i, v = fy - j, k = j * w + i; return (A[k] * (1 - u) * (1 - v) + A[k + 1] * u * (1 - v) + A[k + w] * (1 - u) * v + A[k + w + 1] * u * v) / (K || 20); };
const riverD = (x, y) => fieldAt(OCC.wet, x, y, 10), roadD = (x, y) => fieldAt(OCC.road, x, y);
function occAdd(x, y, r, k, tag) { const o = { x, y, r, k, tag }, c = OCC.cs; for (let j = Math.floor((y - r) / c); j <= Math.floor((y + r) / c); j++) for (let i = Math.floor((x - r) / c); i <= Math.floor((x + r) / c); i++) { const key = j * 4096 + i; let a = OCC.map.get(key); if (!a) OCC.map.set(key, a = []); a.push(o); } OCC.n++; return o; }
function occDrop(tag) { for (const [key, a] of OCC.map) { let n = 0; for (let i = 0; i < a.length; i++) if (a[i].tag !== tag) a[n++] = a[i]; if (n !== a.length) { a.length = n; if (!n) OCC.map.delete(key); } } }
function occRemove(o) { const c = OCC.cs; for (let j = Math.floor((o.y - o.r) / c); j <= Math.floor((o.y + o.r) / c); j++) for (let i = Math.floor((o.x - o.r) / c); i <= Math.floor((o.x + o.r) / c); i++) { const a = OCC.map.get(j * 4096 + i); if (a) { const k = a.indexOf(o); if (k >= 0) a.splice(k, 1); } } }
// the nearest water, sea or river: [how far, in what direction], or null when there is none within m
function shoreAt(x, y, m) { let rd = riverD(x, y), b = rd < Math.min(m, 11) ? rd : m; for (let r = .5; r < b; r += .75) { const n = Math.ceil(r * 3) + 5; for (let k = 0; k < n; k++) { const a = k / n * 6.2832; if (hAt(x + Math.cos(a) * r, y + Math.sin(a) * r) < 0) return [r, a]; } } if (b >= m) return null; let ba = 0, bd = 1e9; for (let k = 0; k < 24; k++) { const a = k * .2618, d = riverD(x + Math.cos(a) * Math.min(b, 2), y + Math.sin(a) * Math.min(b, 2)); if (d < bd) { bd = d; ba = a; } } return [b, ba]; }
// what belongs beside the water is written down where it is set, for the audit: which thing, and the point of the map its middle came to
function noteThing(mb, k, dx, dz) { (OCC.things || (OCC.things = [])).push({ k, x: mb.ox + (dx * mb.cs + dz * mb.sn) * mb.k, y: mb.oz + (-dx * mb.sn + dz * mb.cs) * mb.k }); }
// the first registered thing of the given kinds that a circle touches (pad shrinks or widens the test)
function occHit(x, y, r, mask, skip) { const c = OCC.cs; for (let j = Math.floor((y - r) / c); j <= Math.floor((y + r) / c); j++) for (let i = Math.floor((x - r) / c); i <= Math.floor((x + r) / c); i++) { const a = OCC.map.get(j * 4096 + i); if (!a) continue; for (const o of a) if ((o.k & mask) && o !== skip && o.tag !== skip && (o.x - x) * (o.x - x) + (o.y - y) * (o.y - y) < (o.r + r) * (o.r + r)) return o; } return null; }
// steepest rise across a circle
function slopeAt(x, y, r) { const h0 = hAt(x, y); let m = 0; for (let k = 0; k < 6; k++) { const a = k * 1.0472, d = Math.abs(hAt(x + Math.cos(a) * r, y + Math.sin(a) * r) - h0); if (d > m) m = d; } return m / Math.max(.3, r); }
// may a thing of radius r stand here? o: {mask, water (min height), slope, river, road, skip}
function siteOK(x, y, r, o) {
  o = o || {}; if (x < 4 || y < 4 || x > MAP.W - 4 || y > MAP.H - 4) return false;
  const dry = o.dry != null ? o.dry : .7; if (hAt(x, y) < dry) return false; for (let k = 0; k < 4; k++) { const a = k * 1.5708 + .6; if (hAt(x + Math.cos(a) * r, y + Math.sin(a) * r) < dry) return false; }
  if (o.slope != null && slopeAt(x, y, r) > o.slope) return false;
  if (o.river !== false && riverD(x, y) < r + (o.river || .15)) return false;
  if (o.road && roadD(x, y) < r + (o.road === true ? .1 : o.road)) return false;
  return !occHit(x, y, r, o.mask != null ? o.mask : 0xff, o.skip);
}
// search outward on a spiral for the nearest spot that will do
function siteNear(x, y, r, maxD, o, test) { if (siteOK(x, y, r, o) && (!test || test(x, y))) return [x, y]; for (let d = .8; d <= maxD; d += .8) { const n = Math.max(6, Math.round(d * 5)), a0 = nhash(Math.round(x * 3), Math.round(y * 3) + Math.round(d * 10)) * 6.283; for (let k = 0; k < n; k++) { const a = a0 + k / n * 6.283, X = x + Math.cos(a) * d, Y = y + Math.sin(a) * d; if (siteOK(X, Y, r, o) && (!test || test(X, Y))) return [X, Y]; } } return null; }
// the largest ground a town can ever cover (walls of the greatest size, with its monuments)
// (a town may grow one size beyond what it was in 1748; the ground is kept for that and no more)
function townRoom(P) { const ns = ((typeof SIGHTS !== 'undefined' && SIGHTS[P.key]) || []).length, t0 = P.pop0 >= 14 ? 4 : P.pop0 >= 9 ? 3 : P.pop0 >= 5 ? 2 : 1, t1 = Math.min(4, t0 + 1); return [0, 7, 9.5, 12, 14.5][t1] + (t1 >= 3 ? 1.5 : .8) + ns * 2.2; } // the widest its walls may ever stand (model units)
function townReach(P) { return (townRoom(P) + 1.6 + 2.8) * OS; }
// the market ground before a town's south gate: kept clear of trees, fields, yards and camps
const onMarket = (P, x, y) => Math.abs(x - P.x) < 9 && y > P.y && y < P.y + townReach(P) + 10;
// the height of a bridge deck under a point, or 0 when there is no bridge there
function bridgeAt(x, y) { const B = OCC.bridges; if (!B) return 0; for (const b of B) { const dx = x - b[0], dy = y - b[1]; if (dx * dx + dy * dy > b[2] * b[2]) continue; const ca = Math.cos(b[4]), sa = Math.sin(b[4]), u = (dx * ca - dy * sa) / b[5]; return b[3] + .34 * Math.cos(clamp(u, -.5, .5) * 3.1416) + b[6] * clamp(u, -.5, .5); } return 0; }
// trees: where each trunk stands (a coarse grid of exact positions)
function treeAdd(x, y, r) { const t = OCC.tg || (OCC.tg = new Map()), k = (y >> 2) * 1024 + (x >> 2); let a = t.get(k); if (!a) t.set(k, a = []); a.push(x, y, r); }
function treeHit(x, y, r) { const t = OCC.tg; if (!t) return false; for (let j = ((y - r - .6) >> 2); j <= ((y + r + .6) >> 2); j++) for (let i = ((x - r - .6) >> 2); i <= ((x + r + .6) >> 2); i++) { const a = t.get(j * 1024 + i); if (!a) continue; for (let q = 0; q < a.length; q += 3) { const rr = r + a[q + 2]; if ((a[q] - x) * (a[q] - x) + (a[q + 1] - y) * (a[q + 1] - y) < rr * rr) return true; } } return false; }
