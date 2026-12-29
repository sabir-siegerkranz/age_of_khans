'use strict';
// ===================== HEIGHT FIELD & MESH BUILDER =====================
const HS = 2, OS = .45, HT = { hw: 0, hh: 0, H: null };
function nhash(ix, iy) { let h = Math.imul(ix, 374761393) ^ Math.imul(iy, 668265263); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; }
function vnoise(x, y) { const ix = Math.floor(x), iy = Math.floor(y), fx = x - ix, fy = y - iy, u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy), a = nhash(ix, iy), b = nhash(ix + 1, iy), c = nhash(ix, iy + 1), d = nhash(ix + 1, iy + 1); return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v; }
function fbm(x, y, oct) { let s = 0, a = .5, f = 1, t = 0; for (let i = 0; i < oct; i++) { s += a * vnoise(x * f + i * 17.3, y * f - i * 9.1); t += a; a *= .5; f *= 2.03; } return s / t; }
function buildHeights() {
  const hw = HT.hw = Math.floor(MAP.W / HS) + 1, hh = HT.hh = Math.floor(MAP.H / HS) + 1, n = hw * hh, H = new Float32Array(n), land = new Uint8Array(n), T = new Float32Array(n);
  const B = { m: 23, h: 11, f: 5.5, p: 2.6, s: 2.2, d: 3.2 };
  for (let j = 0, k = 0; j < hh; j++) for (let i = 0; i < hw; i++, k++) {
    const x = Math.min(MAP.W - 1, i * HS), y = Math.min(MAP.H - 1, j * HS), id = W.grid[y * MAP.W + x];
    if (id === SEA || id === BSEA) H[k] = -4; else if (id === LAKE) H[k] = -3.4; else { land[k] = 1; H[k] = id === WASTE ? 3 : Math.max(3.4, B[W.P[id].ter]); }
  }
  // box blur (3 passes) so that districts of different terrain melt into each other
  const BR = 11, BW = BR * 2 + 1; // (wide enough that highland falls to lowland over a day's march, not over a cliff)
  for (let pass = 0; pass < 3; pass++) {
    for (let j = 0; j < hh; j++) { let sm = 0; const r = j * hw; for (let i = -BR; i <= BR; i++) sm += H[r + clamp(i, 0, hw - 1)]; for (let i = 0; i < hw; i++) { T[r + i] = sm / BW; sm += H[r + clamp(i + BR + 1, 0, hw - 1)] - H[r + clamp(i - BR, 0, hw - 1)]; } }
    for (let i = 0; i < hw; i++) { let sm = 0; for (let j = -BR; j <= BR; j++) sm += T[clamp(j, 0, hh - 1) * hw + i]; for (let j = 0; j < hh; j++) { H[j * hw + i] = sm / BW; sm += T[clamp(j + BR + 1, 0, hh - 1) * hw + i] - T[clamp(j - BR, 0, hh - 1) * hw + i]; } }
  }
  occRaster();
  // a town standing on a river steps back to the bank, so that the water runs along its walls and not through its houses
  for (const P of W.P) { const need = townReach(P) + 4.6, okT = (x, y) => { if (riverD(x, y) < need || W.grid[(y | 0) * MAP.W + (x | 0)] !== P.id) return false; const k = Math.floor(y / HS) * hw + Math.floor(x / HS); return land[k] && land[k + 1] && land[k + hw] && land[k + hw + 1]; }; if (riverD(P.x, P.y) >= need) continue; let best = null; for (let d = 1; d <= 22 && !best; d += 1) for (let k = 0; k < 24; k++) { const a = k / 24 * 6.283, x = P.x + Math.cos(a) * d, y = P.y + Math.sin(a) * d; if (x > 12 && y > 12 && x < MAP.W - 12 && y < MAP.H - 12 && okT(x, y)) { best = [x, y]; break; } } if (!best) { const okA = (x, y) => { if (riverD(x, y) < need || W.grid[(y | 0) * MAP.W + (x | 0)] >= W.P.length) return false; const k = Math.floor(y / HS) * hw + Math.floor(x / HS); return land[k] && land[k + 1] && land[k + hw] && land[k + hw + 1] && !W.P.some(Q => Q !== P && Math.hypot(Q.x - x, Q.y - y) < townReach(Q) + townReach(P) + 16); }; for (let d = 1; d <= 26 && !best; d += 1) for (let k = 0; k < 24; k++) { const a = k / 24 * 6.283, x = P.x + Math.cos(a) * d, y = P.y + Math.sin(a) * d; if (x > 12 && y > 12 && x < MAP.W - 12 && y < MAP.H - 12 && okA(x, y)) { best = [x, y]; break; } } }
    if (best) { P.x0 = P.x; P.y0 = P.y; P.x = best[0]; P.y = best[1]; } }
  occRoads();
  // the land lies quieter round towns and villages: they stand in valleys and on shelves, not on cut-off cliffs
  const calm = new Float32Array(n).fill(1), hush = (x, y, r0, r1, low) => { const ci = Math.round(x / HS), cj = Math.round(y / HS), rr = Math.ceil(r1 / HS); for (let dj = -rr; dj <= rr; dj++) for (let di = -rr; di <= rr; di++) { const i = ci + di, j = cj + dj; if (i < 0 || j < 0 || i >= hw || j >= hh) continue; let t = clamp((Math.hypot(i * HS - x, j * HS - y) - r0) / (r1 - r0), 0, 1); t = low + (1 - low) * t * t * (3 - 2 * t); const k = j * hw + i; if (t < calm[k]) calm[k] = t; } };
  for (const P of W.P) { const r = townReach(P); hush(P.x, P.y + r * .3, r + 8, r + 52, .1); } for (const v of W.vill) hush(v.x, v.y, 7, 30, .34);
  // rivers lie in valleys: the hills stand back from the water and rise with distance from it
  RIVERS.forEach((R, ri) => { const raw = riverLine(R); for (let i = 1; i < raw.length; i++) { const a = raw[i - 1], b = raw[i], m = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]) / 3)); for (let k = 0; k < m; k++) hush(a[0] + (b[0] - a[0]) * k / m, a[1] + (b[1] - a[1]) * k / m, riverW(ri) + 2.5, 34, .1); } });
  for (let j = 0, k = 0; j < hh; j++) for (let i = 0; i < hw; i++, k++) {
    const x = i * HS, y = j * HS; let h = H[k];
    if (land[k]) {
      const m = clamp((h - 4.5) / 17, 0, 1), rg = 1 - Math.abs(2 * fbm(x / 64, y / 64, 4) - 1), rg2 = 1 - Math.abs(2 * fbm(x / 23 + 40, y / 23, 3) - 1);
      const sh = clamp(h / 3.2, 0, 1); // fade the relief out toward the shore so the coast stays a clean line
      h += (Math.pow(m, 1.35) * (rg * rg * 27 + rg2 * 8 - 6) + m * (fbm(x / 9, y / 9, 2) - .5) * 5 + (fbm(x / 34, y / 34, 3) - .5) * (2 + m * 6) + (fbm(x / 3.5, y / 3.5, 2) - .5) * (.5 + m * 1.6)) * sh * calm[k];
    } else if (h < -2.6) h -= (-2.6 - h) * 7; // deep water away from the coast
    H[k] = h;
  }
  // rivers run downhill in valleys of their own cutting: the bed never rises on its way to the mouth, and where a ridge stands in the way the river cuts a gorge through it
  const cap = new Float32Array(n).fill(1e9);
  const carveRivers = keep => { const hat = (x, y) => { const fx = clamp(x / HS, 0, hw - 1.001), fy = clamp(y / HS, 0, hh - 1.001), i = fx | 0, j = fy | 0, u = fx - i, v = fy - j, k = j * hw + i; return H[k] * (1 - u) * (1 - v) + H[k + 1] * u * (1 - v) + H[k + hw] * (1 - u) * v + H[k + hw + 1] * u * v; }, isLand = (x, y) => land[clamp(Math.round(y / HS), 0, hh - 1) * hw + clamp(Math.round(x / HS), 0, hw - 1)];
    const old = keep ? OCC.beds : null; OCC.beds = []; const lines = RIVERS.map(R => { const raw = riverLine(R), pts = [raw[0]]; for (let i = 1; i < raw.length; i++) { const a = raw[i - 1], b = raw[i], m = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]))); for (let k = 1; k <= m; k++) pts.push([a[0] + (b[0] - a[0]) * k / m, a[1] + (b[1] - a[1]) * k / m]); } return pts; });
    const ord = lines.map((l, i) => i).sort((a, b) => (isLand(...lines[a][lines[a].length - 1]) ? 1 : 0) - (isLand(...lines[b][lines[b].length - 1]) ? 1 : 0) || lines[b].length - lines[a].length); // those that reach the sea first, then their tributaries
    for (const ri of ord) { let pts = lines[ri]; const wh = riverW(ri), n0 = pts.length; if (n0 < 3) { OCC.beds[ri] = []; continue; } const seaA = !isLand(...pts[0]), seaB = !isLand(...pts[n0 - 1]); if ((seaA && !seaB) || (!seaA && !seaB && hat(...pts[0]) < hat(...pts[n0 - 1]))) pts = pts.slice().reverse();
      if (old && old[ri] && old[ri].length === n0) pts = old[ri]; const hs = pts.map(q => hat(q[0], q[1])), bed = new Array(n0), dep = wh > 1 ? 1.05 : .8; if (!old) for (let i = 0; i < n0; i++) { const a = pts[Math.max(0, i - 1)], b = pts[Math.min(n0 - 1, i + 1)]; let dx = b[0] - a[0], dy = b[1] - a[1]; const l = Math.hypot(dx, dy) || 1; dx /= l; dy /= l; for (const sd of [-1, 1]) for (const q of [4, 8, 12, 16]) { const x = pts[i][0] - dy * q * sd, y = pts[i][1] + dx * q * sd; if (x > 2 && y > 2 && x < MAP.W - 2 && y < MAP.H - 2 && isLand(x, y)) hs[i] = Math.min(hs[i], hat(x, y) + q * .03); } } bed[0] = Math.max(.4, hs[0] - dep * .6); if (old && old[ri] && old[ri].length === n0) for (let i = 0; i < n0; i++) bed[i] = pts[i][2]; else for (let i = 1; i < n0; i++) { bed[i] = Math.min(bed[i - 1] - .0015, hs[i] - dep);  bed[i] = Math.max(hs[i] < .3 ? -.6 : .38, bed[i]); }
      for (let n = 0; n < n0; n++) { const x = pts[n][0], y = pts[n][1], b = bed[n], cut = Math.max(.2, hs[n] - b), rv = Math.min(19, wh + 3.5 + Math.pow((cut + .6) / .5, .8)), ci = Math.round(x / HS), cj = Math.round(y / HS), rr = Math.ceil(rv / HS) + 1; for (let dj = -rr; dj <= rr; dj++) for (let di = -rr; di <= rr; di++) { const i = ci + di, j = cj + dj; if (i < 0 || j < 0 || i >= hw || j >= hh) continue; const k = j * hw + i; if (!land[k] || (keep && keep[k])) continue; const d = Math.hypot(i * HS - x, j * HS - y); if (d > rv) continue; const t = d - wh, lim = b + (t <= 0 ? 0 : t < 3.5 ? .1 + .11 * t : .485 + .5 * Math.pow(t - 3.5, 1.25)); if (H[k] > lim) H[k] = lim; if (lim < cap[k]) cap[k] = lim; } }
      OCC.beds[ri] = pts.map((q, i) => [q[0], q[1], bed[i]]); } }; carveRivers();
  HT.H = H; HT.land = land;
  // a village moves off the water, the river bank, the road, the steep slope and the town's market ground, to the nearest fair ground of its own district
  { const apron = P => [P.x, P.y + townReach(P) * .55, townReach(P) * .45 + 9.5];
    const ok = (v, x, y, lax) => { const P = W.P[v.p], ap = apron(P); return W.grid[(y | 0) * MAP.W + (x | 0)] === v.p && Math.hypot(x - P.x, y - P.y) > townReach(P) + (lax ? 8 : 15) && Math.hypot(x - ap[0], y - ap[1]) > ap[2] + (lax ? 2 : 7) && riverD(x, y) > 5.2 && roadD(x, y) > 1.2 && hAt(x, y) > 1.2 && slopeAt(x, y, 5) < (lax ? .7 : .5) && !W.vill.some(u => u !== v && Math.hypot(u.x - x, u.y - y) < (lax ? 10 : 14)); };
    for (const v of W.vill) { if (ok(v, v.x, v.y)) continue; let best = null; for (const lax of [0, 1]) { for (let d = 1; d <= 30 && !best; d += 1) for (let k = 0; k < 20; k++) { const a = k / 20 * 6.283 + d, x = v.x + Math.cos(a) * d, y = v.y + Math.sin(a) * d; if (x > 8 && y > 8 && x < MAP.W - 8 && y < MAP.H - 8 && ok(v, x, y, lax)) { best = [x, y]; break; } } if (best) break; } if (best) { v.x = best[0]; v.y = best[1]; } }
    // the last resort: a village caught inside a town's ground is put out of it, whatever the ground beyond
    for (const v of W.vill) for (const P of W.P) { const d = Math.hypot(v.x - P.x, v.y - P.y), need = townReach(P) + 8; if (d >= need || Math.abs(v.x - P.x) > need) continue; const a0 = Math.atan2(v.y - P.y, v.x - P.x); for (let k = 0; k < 144; k++) { const a = a0 + (((k % 24) + 1) >> 1) * .26 * (k % 2 ? 1 : -1), x = P.x + Math.cos(a) * (need + 1 + (k / 24 | 0) * 4), y = P.y + Math.sin(a) * (need + 1 + (k / 24 | 0) * 4); if (x > 8 && y > 8 && x < MAP.W - 8 && y < MAP.H - 8 && hAt(x, y) > 1 && riverD(x, y) > 4 && !(Math.sin(a) > .5 && k < 72) && !W.vill.some(u => u !== v && Math.hypot(u.x - x, u.y - y) < 7.5) && !W.P.some(Q => Q !== P && Math.hypot(Q.x - x, Q.y - y) < townReach(Q) + 8)) { v.x = x; v.y = y; break; } } } }
  // level ground under towns and villages: flat to the rim, then eased back into the land
  const mean = (x, y, r0) => { const ci = Math.round(x / HS), cj = Math.round(y / HS), rr = Math.ceil(r0 / HS); let sm = 0, sn = 0; for (let dj = -rr; dj <= rr; dj++) for (let di = -rr; di <= rr; di++) { const i = ci + di, j = cj + dj; if (i < 0 || j < 0 || i >= hw || j >= hh || Math.hypot(di, dj) * HS > r0) continue; const k = j * hw + i; if (land[k]) { sm += H[k]; sn++; } } return Math.max(.9, sn ? sm / sn : 1); };
  const flat = (x, y, r0, r1, hc, keep) => { const ci = Math.round(x / HS), cj = Math.round(y / HS), rr = Math.ceil(r1 / HS) + 1; for (let dj = -rr; dj <= rr; dj++) for (let di = -rr; di <= rr; di++) { const i = ci + di, j = cj + dj; if (i < 0 || j < 0 || i >= hw || j >= hh) continue; const d = Math.hypot(i * HS - x, j * HS - y); if (d > r1) continue; const k = j * hw + i; if (!land[k]) continue; let w = clamp((r1 - d) / (r1 - r0), 0, 1); w = w * w * (3 - 2 * w); if (keep && riverD(i * HS, j * HS) < .6) w = 0; H[k] = H[k] * (1 - w) + hc * w; } };
  // neighbouring towns agree on their levels: the nearer two towns stand, the less their grounds may differ, so that no cliff is cut between them and the road from one to the other can climb gently
  { for (const P of W.P) P.hn = P.hc = mean(P.x, P.y, townReach(P)); const pairs = []; for (let i = 0; i < W.P.length; i++) for (let j = i + 1; j < W.P.length; j++) { const A = W.P[i], B = W.P[j], d = Math.hypot(A.x - B.x, A.y - B.y); if (d < 90) pairs.push([A, B, d < townReach(A) + townReach(B) + 9 ? .04 : .3 + .62 * Math.max(0, d - townReach(A) - townReach(B) - 6)]); }
    const byRiver = P => { let lim = 1e9, low = .9; const r = townReach(P); for (const bed of OCC.beds) for (let q = 0; q < bed.length; q += 2) { const d = Math.hypot(bed[q][0] - P.x, bed[q][1] - P.y); if (d < r + 18) lim = Math.min(lim, bed[q][2] + 2.1 + .5 * Math.max(0, d - r - 5)); if (d < r + 14) low = Math.max(low, bed[q][2] + .95 - .12 * Math.max(0, d - r - 5)); } return [low, Math.max(low, lim)]; }, rb = W.P.map(byRiver); // a town by a river stands on its bank: not on a cliff above it, not below its water
    const relax = only => { for (const [A, B, lim] of pairs) { if (only && lim > .1) continue; const df = A.hc - B.hc, ex = Math.abs(df) - lim; if (ex > 0) { const m = ex / 2 * Math.sign(df); A.hc -= m; B.hc += m; } } };
    W.P.forEach((P, i) => { P.rb = rb[i]; }); for (let it = 0; it < 90; it++) { relax(); W.P.forEach((P, i) => { P.hc = clamp(P.hc, rb[i][0], rb[i][1]); }); } for (let it = 0; it < 30; it++) relax(true); }
  // ---- one settlement of the whole land. What must lie level is fixed: town grounds, market grounds, village greens, river beds, the beds of the roads. Everything between is then drawn smooth in a single solution, held to the natural land more firmly the further it lies from anything fixed. Nothing is laid over anything else afterwards.
  const H0 = H.slice(), fix = new Float32Array(n).fill(NaN), rank = new Uint8Array(n), vh = W.vill.map(v => mean(v.x, v.y, 5));
  W.vill.forEach((v, i) => { for (const P of W.P) { const d = Math.hypot(P.x - v.x, P.y - v.y); if (d > 70) continue; const g = .4 + .42 * Math.max(0, d - townReach(P) - 10); vh[i] = clamp(vh[i], P.hc - g, P.hc + g); } }); // a village near a town stands near the town's level
  const disc = (x, y, r, h, p, shy) => { const ci = Math.round(x / HS), cj = Math.round(y / HS), rr = Math.ceil(r / HS) + 1; for (let dj = -rr; dj <= rr; dj++) for (let di = -rr; di <= rr; di++) { const i = ci + di, j = cj + dj; if (i < 0 || j < 0 || i >= hw || j >= hh) continue; const k = j * hw + i; if (!land[k] || Math.hypot(i * HS - x, j * HS - y) > r || p < rank[k] || (shy && riverD(i * HS, j * HS) < shy)) continue; fix[k] = h; rank[k] = p; } };
  for (const P of W.P) { const r = townReach(P); disc(P.x, P.y + r + 3.5, 7.5, P.hc, 2, 3.4); } // the market ground before the south gate
  OCC.beds.forEach((bed, ri) => { for (const b of bed) disc(b[0], b[1], riverW(ri) + .7, b[2], 3, 0); });
  for (const P of W.P) disc(P.x, P.y, townReach(P) + HS, P.hc, 5, 0);
  // how far each free cell lies from anything fixed (in cells, up to the reach of the smoothing)
  const settle = (A, DM, its) => { const dist = new Uint8Array(n).fill(255), queue = new Int32Array(n); let qh = 0, qt = 0; for (let k = 0; k < n; k++) if (rank[k]) { dist[k] = 0; queue[qt++] = k; }
  while (qh < qt) { const k = queue[qh++], d = dist[k]; if (d >= DM) continue; const i = k % hw, j = (k / hw) | 0; if (i > 0 && dist[k - 1] === 255 && land[k - 1]) { dist[k - 1] = d + 1; queue[qt++] = k - 1; } if (i < hw - 1 && dist[k + 1] === 255 && land[k + 1]) { dist[k + 1] = d + 1; queue[qt++] = k + 1; } if (j > 0 && dist[k - hw] === 255 && land[k - hw]) { dist[k - hw] = d + 1; queue[qt++] = k - hw; } if (j < hh - 1 && dist[k + hw] === 255 && land[k + hw]) { dist[k + hw] = d + 1; queue[qt++] = k + hw; } }
  const free = []; for (let q = 0; q < qt; q++) { const k = queue[q], i = k % hw, j = (k / hw) | 0; if (!rank[k] && i > 0 && j > 0 && i < hw - 1 && j < hh - 1) free.push(k); else if (rank[k]) H[k] = fix[k]; }
  const mu = new Float32Array(DM + 1); for (let d = 0; d <= DM; d++) mu[d] = .012 + 1.4 * Math.pow(d / DM, 3.2);
  for (let it = 0; it < its; it++) { const fwd = it % 2 === 0; for (let q = fwd ? 0 : free.length - 1; fwd ? q < free.length : q >= 0; q += fwd ? 1 : -1) { const k = free[q], m = mu[dist[k]], c = H[k], a = land[k - 1] ? H[k - 1] : c, b = land[k + 1] ? H[k + 1] : c, e = land[k - hw] ? H[k - hw] : c, f = land[k + hw] ? H[k + hw] : c; let v = (a + b + e + f + 4 * m * A[k]) / (4 + 4 * m); if (v > cap[k]) v = cap[k]; H[k] = v; } } // (the valleys the rivers cut are never filled in)
  };
  settle(H0, 13, 110); // first the land settles round the towns, the villages and the rivers …
  // the roads: each takes its grade from the land as it will be, held where it stands on fixed ground and where it crosses water by a bridge
  const H1 = H.slice();
  { const Hp = H.slice(), near = new Float32Array(n).fill(1e9);
    const at = (x, y) => { const fx = clamp(x / HS, 0, hw - 1.001), fy = clamp(y / HS, 0, hh - 1.001), i = fx | 0, j = fy | 0, u = fx - i, v = fy - j, k = j * hw + i; return Hp[k] * (1 - u) * (1 - v) + Hp[k + 1] * u * (1 - v) + Hp[k + hw] * (1 - u) * v + Hp[k + hw + 1] * u * v; };
    for (let pass = 0; pass < 2; pass++) for (let ri = 0; ri < W.roads.length; ri++) { const raw = roadLine(ri), pts = [raw[0]]; if (raw.length < 2) continue; { let acc = 0; for (let i = 1; i < raw.length; i++) { const a = raw[i - 1], b = raw[i], L = Math.hypot(b[0] - a[0], b[1] - a[1]); let t = 2 - acc; while (t <= L) { pts.push([a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L]); t += 2; } acc = (acc + L) % 2; } pts.push(raw[raw.length - 1]); } // one point every two units, however finely the line itself is drawn
      const N = pts.length, h0 = pts.map(q => at(q[0], q[1])), hs = h0.slice(), pin = pts.map((q, i) => { const r = rank[clamp(Math.round(q[1] / HS), 0, hh - 1) * hw + clamp(Math.round(q[0] / HS), 0, hw - 1)]; return (r && r !== 3 && r !== 2.5) || h0[i] < .6 ? 1 : 0; });
      for (let i = 0; i < N; i++) { if (riverD(pts[i][0], pts[i][1]) >= 1.9) continue; let j = i, m = 1e9, cross = false; while (j < N && riverD(pts[j][0], pts[j][1]) < 1.9) { m = Math.min(m, h0[j]); if (riverD(pts[j][0], pts[j][1]) < .3) cross = true; j++; } if (cross && j - i < 10) for (let q = i; q < j; q++) { hs[q] = m + 1.15; pin[q] = 2; } i = j; } // a bridge: the deck a little above the bed, from bank to bank
      { const lam = .0035; let i = 0; while (i < N) { if (pin[i]) { i++; continue; } let j = i; while (j < N && !pin[j]) j++; const m = j - i, cp = new Float64Array(m), dp = new Float64Array(m), L = i > 0 ? hs[i - 1] : null, R = j < N ? hs[j] : null; for (let q = 0; q < m; q++) { const first = q === 0, last = q === m - 1, a = first ? 0 : -1, c = last ? 0 : -1; let b = lam + 2, d = lam * h0[i + q]; if (first) { if (L == null) b -= 1; else d += L; } if (last) { if (R == null) b -= 1; else d += R; } const den = b - a * (q ? cp[q - 1] : 0); cp[q] = c / den; dp[q] = (d - a * (q ? dp[q - 1] : 0)) / den; } for (let q = m - 1; q >= 0; q--) hs[i + q] = dp[q] - cp[q] * (q < m - 1 ? hs[i + q + 1] : 0); const E = 7; for (let q = 0; q < Math.min(E, m >> 1); q++) { const t = (q + 1) / (E + 1), e = t * t * (3 - 2 * t); if (L != null) hs[i + q] = L + (hs[i + q] - L) * e; if (R != null) hs[j - 1 - q] = R + (hs[j - 1 - q] - R) * e; } i = j; } }
      for (let q = 0; q < N; q++) { if (pin[q] === 2) continue; const x = pts[q][0], y = pts[q][1], ci = Math.round(x / HS), cj = Math.round(y / HS); for (let dj = -2; dj <= 2; dj++) for (let di = -2; di <= 2; di++) { const i = ci + di, j = cj + dj; if (i < 0 || j < 0 || i >= hw || j >= hh) continue; const k = j * hw + i, d = Math.hypot(i * HS - x, j * HS - y); if (!land[k] || d > 2.7 || rank[k] >= 3 || d >= near[k] || riverD(i * HS, j * HS) < .9) continue; near[k] = d; fix[k] = hs[q]; rank[k] = 2; Hp[k] = hs[q]; } } } }
  settle(H1, 9, 70); // … then again round the beds of the roads
}
function hAt(x, y) {
  const fx = clamp(x / HS, 0, HT.hw - 1.001), fy = clamp(y / HS, 0, HT.hh - 1.001), i = fx | 0, j = fy | 0, u = fx - i, v = fy - j, H = HT.H, k = j * HT.hw + i;
  return H[k] * (1 - u) * (1 - v) + H[k + 1] * u * (1 - v) + H[k + HT.hw] * (1 - u) * v + H[k + HT.hw + 1] * u * v;
}
const gAt = (x, y) => Math.max(hAt(x, y), 0); // ground or water surface

// ---------- low-poly mesh builder (positions / flat normals / vertex colours) ----------
const lin = c => [Math.pow(c[0], 2.2), Math.pow(c[1], 2.2), Math.pow(c[2], 2.2)];
const shade = (c, k) => [clamp(c[0] * k, 0, 1), clamp(c[1] * k, 0, 1), clamp(c[2] * k, 0, 1)];
const mixc = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
class MB {
  constructor() { this.p = []; this.n = []; this.c = []; this.at(0, 0, 0); }
  at(x, y, z, ang, k) { this.ox = x; this.oy = y; this.oz = z; ang = ang || 0; this.cs = Math.cos(ang); this.sn = Math.sin(ang); this.k = k || 1; return this; }
  tri(a, b, c, col) {
    const k = this.k, cs = this.cs, sn = this.sn, ox = this.ox, oy = this.oy, oz = this.oz, P = this.p;
    const ax = ox + (a[0] * cs + a[2] * sn) * k, ay = oy + a[1] * k, az = oz + (-a[0] * sn + a[2] * cs) * k, bx = ox + (b[0] * cs + b[2] * sn) * k, by = oy + b[1] * k, bz = oz + (-b[0] * sn + b[2] * cs) * k, cx = ox + (c[0] * cs + c[2] * sn) * k, cy = oy + c[1] * k, cz = oz + (-c[0] * sn + c[2] * cs) * k;
    let nx = (by - ay) * (cz - az) - (bz - az) * (cy - ay), ny = (bz - az) * (cx - ax) - (bx - ax) * (cz - az), nz = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax); const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
    P.push(ax, ay, az, bx, by, bz, cx, cy, cz); this.n.push(nx, ny, nz, nx, ny, nz, nx, ny, nz);
    const L = col.l || (col.l = lin(col)); this.c.push(L[0], L[1], L[2], L[0], L[1], L[2], L[0], L[1], L[2]);
  }
  quad(a, b, c, d, col) { this.tri(a, b, c, col); this.tri(a, c, d, col); }
  // box centred on x,z with its base at y
  box(x, y, z, sx, sy, sz, col, top) {
    const x0 = x - sx / 2, x1 = x + sx / 2, z0 = z - sz / 2, z1 = z + sz / 2, y1 = y + sy;
    this.quad([x0, y, z1], [x1, y, z1], [x1, y1, z1], [x0, y1, z1], col); this.quad([x1, y, z0], [x0, y, z0], [x0, y1, z0], [x1, y1, z0], col);
    this.quad([x1, y, z1], [x1, y, z0], [x1, y1, z0], [x1, y1, z1], col); this.quad([x0, y, z0], [x0, y, z1], [x0, y1, z1], [x0, y1, z0], col);
    this.quad([x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0], top || col);
  }
  // n-sided frustum; r2 = top radius
  cyl(x, y, z, r, h, n, col, r2, top) {
    if (r2 == null) r2 = r; const y1 = y + h;
    for (let i = 0; i < n; i++) {
      const a0 = i / n * 6.2832, a1 = (i + 1) / n * 6.2832, c0 = Math.cos(a0), s0 = Math.sin(a0), c1 = Math.cos(a1), s1 = Math.sin(a1);
      const A = [x + c0 * r, y, z + s0 * r], Bv = [x + c1 * r, y, z + s1 * r], C = [x + c1 * r2, y1, z + s1 * r2], D = [x + c0 * r2, y1, z + s0 * r2];
      if (r2 > 0.001) { this.quad(Bv, A, D, C, col); this.tri(D, [x, y1, z], C, top || col); } else this.tri(Bv, A, [x, y1, z], col);
    }
  }
  cone(x, y, z, r, h, n, col) { this.cyl(x, y, z, r, h, n, col, 0); }
  dome(x, y, z, r, n, col, sq, rings) {
    rings = rings || 3; sq = sq || 1; let pr = r, py = 0;
    for (let k = 1; k <= rings; k++) { const a = k / rings * 1.5708, nr = Math.cos(a) * r, ny = Math.sin(a) * r * sq; this.cyl(x, y + py, z, pr, ny - py, n, col, nr); pr = nr; py = ny; }
  }
  blob(x, y, z, rx, ry, col, n) { n = n || 6; this.cyl(x, y, z, rx * .55, ry * .45, n, col, rx); this.cyl(x, y + ry * .45, z, rx, ry * .35, n, col, rx * .7); this.cyl(x, y + ry * .8, z, rx * .7, ry * .2, n, col, 0); }
  // gabled roof; ridge runs along the longer side
  gable(x, y, z, sx, sz, h, col, end) {
    const x0 = x - sx / 2, x1 = x + sx / 2, z0 = z - sz / 2, z1 = z + sz / 2, y1 = y + h; end = end || col;
    if (sx >= sz) { this.quad([x0, y, z1], [x1, y, z1], [x1, y1, z], [x0, y1, z], col); this.quad([x1, y, z0], [x0, y, z0], [x0, y1, z], [x1, y1, z], col); this.tri([x0, y, z0], [x0, y, z1], [x0, y1, z], end); this.tri([x1, y, z1], [x1, y, z0], [x1, y1, z], end); }
    else { this.quad([x1, y, z1], [x1, y, z0], [x, y1, z0], [x, y1, z1], col); this.quad([x0, y, z0], [x0, y, z1], [x, y1, z1], [x, y1, z0], col); this.tri([x0, y, z1], [x1, y, z1], [x, y1, z1], end); this.tri([x1, y, z0], [x0, y, z0], [x, y1, z0], end); }
  }
  pyr(x, y, z, sx, sz, h, col) { const x0 = x - sx / 2, x1 = x + sx / 2, z0 = z - sz / 2, z1 = z + sz / 2, t = [x, y + h, z]; this.tri([x0, y, z1], [x1, y, z1], t, col); this.tri([x1, y, z1], [x1, y, z0], t, col); this.tri([x1, y, z0], [x0, y, z0], t, col); this.tri([x0, y, z0], [x0, y, z1], t, col); }
  // a bar between two points (muskets, lances, poles)
  bar(a, b, w, col) {
    const dx = b[0] - a[0], dy = b[1] - a[1], dz = b[2] - a[2], l = Math.hypot(dx, dy, dz) || 1; let ux = dy * 0 - dz * 1, uy = dz * 0 - dx * 0, uz = dx * 1 - dy * 0; // dir x (0,1,0)... fallback below
    if (Math.abs(dy) / l > .95) { ux = 1; uy = 0; uz = 0; } else { ux = -dz; uy = 0; uz = dx; const ul = Math.hypot(ux, uz); ux /= ul; uz /= ul; }
    const vx = (dy * uz - dz * uy) / l, vy = (dz * ux - dx * uz) / l, vz = (dx * uy - dy * ux) / l, h = w / 2;
    const o = (p, su, sv) => [p[0] + (ux * su + vx * sv) * h, p[1] + (uy * su + vy * sv) * h, p[2] + (uz * su + vz * sv) * h];
    const q = [[1, 1], [-1, 1], [-1, -1], [1, -1]];
    for (let i = 0; i < 4; i++) { const s0 = q[i], s1 = q[(i + 1) % 4]; this.quad(o(a, s0[0], s0[1]), o(a, s1[0], s1[1]), o(b, s1[0], s1[1]), o(b, s0[0], s0[1]), col); }
  }
  geo() {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3));
    g.computeBoundingSphere(); return g;
  }
}
