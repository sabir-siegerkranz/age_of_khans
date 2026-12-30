'use strict';
// ===================== HEIGHT FIELD & MESH BUILDER =====================
const HS = 2, OS = .6, LS = .34, HT = { hw: 0, hh: 0, H: null };
function nhash(ix, iy) { let h = Math.imul(ix, 374761393) ^ Math.imul(iy, 668265263); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; }
function vnoise(x, y) { const ix = Math.floor(x), iy = Math.floor(y), fx = x - ix, fy = y - iy, u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy), a = nhash(ix, iy), b = nhash(ix + 1, iy), c = nhash(ix, iy + 1), d = nhash(ix + 1, iy + 1); return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v; }
function fbm(x, y, oct) { let s = 0, a = .5, f = 1, t = 0; for (let i = 0; i < oct; i++) { s += a * vnoise(x * f + i * 17.3, y * f - i * 9.1); t += a; a *= .5; f *= 2.03; } return s / t; }
function buildHeights() {
  const hw = HT.hw = Math.floor(MAP.W / HS) + 1, hh = HT.hh = Math.floor(MAP.H / HS) + 1, n = hw * hh, H = new Float32Array(n), land = new Uint8Array(n), T = new Float32Array(n);
  const B = { m: 23, h: 11, f: 5.5, p: 2.6, s: 2.2, d: 3.2 };
  for (let j = 0, k = 0; j < hh; j++) for (let i = 0; i < hw; i++, k++) {
    const x0 = i * HS, y0 = j * HS, x = clamp(Math.round(x0 + (fbm(x0 / 27, y0 / 27, 3) - .5) * 26), 0, MAP.W - 1), y = clamp(Math.round(y0 + (fbm(x0 / 27 + 50, y0 / 27 + 9, 3) - .5) * 26), 0, MAP.H - 1), id = W.grid[y * MAP.W + x]; // read a little askew, so that shores run in capes and bays and not along the survey's straight lines
    if (id === SEA || id === BSEA) H[k] = -4; else if (id === LAKE) H[k] = -3.4; else { land[k] = 1; H[k] = id === WASTE ? 3 : Math.max(3.4, B[W.P[id].ter]); }
  }
  // box blur (3 passes) so that districts of different terrain melt into each other
  const BR = 6, BW = BR * 2 + 1;
  for (let pass = 0; pass < 3; pass++) {
    for (let j = 0; j < hh; j++) { let sm = 0; const r = j * hw; for (let i = -BR; i <= BR; i++) sm += H[r + clamp(i, 0, hw - 1)]; for (let i = 0; i < hw; i++) { T[r + i] = sm / BW; sm += H[r + clamp(i + BR + 1, 0, hw - 1)] - H[r + clamp(i - BR, 0, hw - 1)]; } }
    for (let i = 0; i < hw; i++) { let sm = 0; for (let j = -BR; j <= BR; j++) sm += T[clamp(j, 0, hh - 1) * hw + i]; for (let j = 0; j < hh; j++) { H[j * hw + i] = sm / BW; sm += T[clamp(j + BR + 1, 0, hh - 1) * hw + i] - T[clamp(j - BR, 0, hh - 1) * hw + i]; } }
  }
  occRaster();
  // a town standing on a river steps back to the bank, so that the water runs along its walls and not through its houses; and a town by the sea or a lake stands wholly on the shore
  for (const P of W.P) { const need = townReach(P) + 4.6, okT = (x, y) => { if (riverD(x, y) < need || W.grid[(y | 0) * MAP.W + (x | 0)] !== P.id) return false; const k = Math.floor(y / HS) * hw + Math.floor(x / HS); return land[k] && land[k + 1] && land[k + hw] && land[k + hw + 1] && dry(x, y); }, rs = townReach(P) + 3, dry = (x, y) => { for (let q = 0; q < 16; q++) { const i = Math.round((x + Math.cos(q * .3927) * rs) / HS), j = Math.round((y + Math.sin(q * .3927) * rs) / HS); if (i < 0 || j < 0 || i >= hw || j >= hh || !land[j * hw + i]) return false; } return true; }; if (riverD(P.x, P.y) >= need && dry(P.x, P.y)) continue; let best = null; for (let d = 1; d <= 22 && !best; d += 1) for (let k = 0; k < 24; k++) { const a = k / 24 * 6.283, x = P.x + Math.cos(a) * d, y = P.y + Math.sin(a) * d; if (x > 12 && y > 12 && x < MAP.W - 12 && y < MAP.H - 12 && okT(x, y)) { best = [x, y]; break; } } if (!best) { const okA = (x, y) => { if (riverD(x, y) < need || W.grid[(y | 0) * MAP.W + (x | 0)] >= W.P.length) return false; const k = Math.floor(y / HS) * hw + Math.floor(x / HS); return land[k] && land[k + 1] && land[k + hw] && land[k + hw + 1] && !W.P.some(Q => Q !== P && Math.hypot(Q.x - x, Q.y - y) < townReach(Q) + townReach(P) + 16); }; for (let d = 1; d <= 26 && !best; d += 1) for (let k = 0; k < 24; k++) { const a = k / 24 * 6.283, x = P.x + Math.cos(a) * d, y = P.y + Math.sin(a) * d; if (x > 12 && y > 12 && x < MAP.W - 12 && y < MAP.H - 12 && okA(x, y)) { best = [x, y]; break; } } }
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
  const carveRivers = keep => { const hat = (x, y) => { const fx = clamp(x / HS, 0, hw - 1.001), fy = clamp(y / HS, 0, hh - 1.001), i = fx | 0, j = fy | 0, u = fx - i, v = fy - j, k = j * hw + i; return H[k] * (1 - u) * (1 - v) + H[k + 1] * u * (1 - v) + H[k + hw] * (1 - u) * v + H[k + hw + 1] * u * v; }, isLand = (x, y) => land[clamp(Math.round(y / HS), 0, hh - 1) * hw + clamp(Math.round(x / HS), 0, hw - 1)];
    const old = keep ? OCC.beds : null; OCC.beds = []; const lines = RIVERS.map(R => { const raw = riverLine(R), pts = [raw[0]]; for (let i = 1; i < raw.length; i++) { const a = raw[i - 1], b = raw[i], m = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]))); for (let k = 1; k <= m; k++) pts.push([a[0] + (b[0] - a[0]) * k / m, a[1] + (b[1] - a[1]) * k / m]); } return pts; });
    const ord = lines.map((l, i) => i).sort((a, b) => (isLand(...lines[a][lines[a].length - 1]) ? 1 : 0) - (isLand(...lines[b][lines[b].length - 1]) ? 1 : 0) || lines[b].length - lines[a].length); // those that reach the sea first, then their tributaries
    for (const ri of ord) { let pts = lines[ri]; const wh = riverW(ri), n0 = pts.length; if (n0 < 3) { OCC.beds[ri] = []; continue; } const seaA = !isLand(...pts[0]), seaB = !isLand(...pts[n0 - 1]); if ((seaA && !seaB) || (!seaA && !seaB && hat(...pts[0]) < hat(...pts[n0 - 1]))) pts = pts.slice().reverse();
      if (old && old[ri] && old[ri].length === n0) pts = old[ri]; const hs = pts.map(q => hat(q[0], q[1])), bed = new Array(n0), dep = wh > 1 ? 1.05 : .8; bed[0] = Math.max(.4, hs[0] - dep * .6); if (old && old[ri] && old[ri].length === n0) for (let i = 0; i < n0; i++) bed[i] = pts[i][2]; else for (let i = 1; i < n0; i++) { bed[i] = Math.min(bed[i - 1] - .0015, hs[i] - dep); if (hs[i] - bed[i] > 11) bed[i] = hs[i] - 11; bed[i] = Math.max(hs[i] < .3 ? -.6 : .38, bed[i]); }
      for (let n = 0; n < n0; n++) { const x = pts[n][0], y = pts[n][1], b = bed[n], cut = Math.max(.2, hs[n] - b), rv = Math.min(19, wh + 3.5 + Math.pow((cut + .6) / .5, .8)), ci = Math.round(x / HS), cj = Math.round(y / HS), rr = Math.ceil(rv / HS) + 1; for (let dj = -rr; dj <= rr; dj++) for (let di = -rr; di <= rr; di++) { const i = ci + di, j = cj + dj; if (i < 0 || j < 0 || i >= hw || j >= hh) continue; const k = j * hw + i; if (!land[k] || (keep && keep[k])) continue; const d = Math.hypot(i * HS - x, j * HS - y); if (d > rv) continue; const t = d - wh, lim = b + (t <= 0 ? 0 : t < 3.5 ? .1 + .11 * t : .485 + .5 * Math.pow(t - 3.5, 1.25)); if (H[k] > lim) H[k] = lim; } }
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
  // order of precedence: villages first, then the market grounds, then the towns; what is laid later is never tilted by what was laid before
  const vh = W.vill.map(v => mean(v.x, v.y, 5)); W.vill.forEach((v, i) => flat(v.x, v.y, 8.5, 14, vh[i], 1)); W.vill.forEach((v, i) => flat(v.x, v.y, 8.5, 10, vh[i], 1));
  // neighbouring towns agree on their levels: the nearer two towns stand, the less their grounds may differ, so that no cliff is cut between them and the road from one to the other can climb gently
  { for (const P of W.P) P.hc = mean(P.x, P.y, townReach(P)); const pairs = []; for (let i = 0; i < W.P.length; i++) for (let j = i + 1; j < W.P.length; j++) { const A = W.P[i], B = W.P[j], d = Math.hypot(A.x - B.x, A.y - B.y); if (d < 90) pairs.push([A, B, d < townReach(A) + townReach(B) + 9 ? .04 : .5 + .15 * Math.max(0, d - townReach(A) - townReach(B) - 26)]); }
    const byRiver = P => { let lim = 1e9, low = .9; const r = townReach(P); for (const bed of OCC.beds) for (let q = 0; q < bed.length; q += 2) { const d = Math.hypot(bed[q][0] - P.x, bed[q][1] - P.y); if (d < 60) lim = Math.min(lim, bed[q][2] + 2.1 + .11 * Math.max(0, d - r - 6)); if (d < r + 5) low = Math.max(low, bed[q][2] + .95); } { let ds = 1e9; for (let a = 0; a < 32; a++) { const ca = Math.cos(a / 32 * 6.283), sa = Math.sin(a / 32 * 6.283); for (let d = 0; d < Math.min(ds, r + 14); d += 2) { const i = Math.round((P.x + ca * d) / HS), j = Math.round((P.y + sa * d) / HS); if (i < 0 || j < 0 || i >= hw || j >= hh) break; if (!land[j * hw + i]) { ds = d; break; } } } if (ds < r + 12) lim = Math.min(lim, 1.5 + .3 * Math.max(0, ds - r - 3)); } return [low, Math.max(low, lim)]; }, rb = W.P.map(byRiver); // and a town by the sea stands little above it // a town by a river stands on its bank: not on a cliff above it, not below its water
    const relax = only => { for (const [A, B, lim] of pairs) { if (only && lim > .1) continue; const df = A.hc - B.hc, ex = Math.abs(df) - lim; if (ex > 0) { const m = ex / 2 * Math.sign(df); A.hc -= m; B.hc += m; } } };
    for (let it = 0; it < 90; it++) { relax(); W.P.forEach((P, i) => { P.hc = clamp(P.hc, rb[i][0], rb[i][1]); }); } for (let it = 0; it < 30; it++) relax(true); }
  // Shusha stands on its rock: the town is lifted, the roads climb to it, and on the sides where no road comes up the ground breaks off to the level it had before (`low`)
  const rock = W.P.find(P => P.key === 'Shusha'), low = rock ? H.slice() : null; if (rock) rock.hc += 4;
  // the further a town's level lies from the land around it, the wider the skirt by which the two are joined: a long gentle fall, never a cut bank
  const skirt = (x, y, r0, hc) => { let m = 0; for (let k = 0; k < 20; k++) { const a = k * .31416, px = x + Math.cos(a) * (r0 + 8), py = y + Math.sin(a) * (r0 + 8), i = clamp(Math.round(px / HS), 0, hw - 1), j = clamp(Math.round(py / HS), 0, hh - 1); if (land[j * hw + i]) m = Math.max(m, Math.abs(H[j * hw + i] - hc)); } return clamp(m / .3, 10, 46); };
  // all the towns' grounds are laid in one sweep, so that where two skirts meet the land runs smoothly from one level to the other, whichever town comes first in the list
  { const ws = new Float32Array(n), hsum = new Float32Array(n), wm = new Float32Array(n), lay = (x, y, r0, r1, hc) => { const ci = Math.round(x / HS), cj = Math.round(y / HS), rr = Math.ceil(r1 / HS) + 1; for (let dj = -rr; dj <= rr; dj++) for (let di = -rr; di <= rr; di++) { const i = ci + di, j = cj + dj; if (i < 0 || j < 0 || i >= hw || j >= hh) continue; const d = Math.hypot(i * HS - x, j * HS - y); if (d > r1) continue; const k = j * hw + i; if (!land[k]) continue; let w = clamp((r1 - d) / (r1 - r0), 0, 1); w = w * w * (3 - 2 * w); const p = w * w * w * w; ws[k] += p; hsum[k] += p * hc; if (w > wm[k]) wm[k] = w; } };
    const sk = W.P.map(P => { const r = townReach(P), ra = r * .45 + 9.5; return [skirt(P.x, P.y + r * .55, ra, P.hc), skirt(P.x, P.y, r + HS, P.hc)]; });
    W.P.forEach((P, i) => { const r = townReach(P), ra = r * .45 + 9.5; lay(P.x, P.y + r * .55, ra, ra + sk[i][0], P.hc); lay(P.x, P.y, r + HS, r + HS + sk[i][1], P.hc); });
    for (let k = 0; k < n; k++) if (ws[k] > 1e-9) H[k] = H[k] * (1 - wm[k]) + hsum[k] / ws[k] * wm[k]; }
  for (const P of W.P) { const r = townReach(P); flat(P.x, P.y + r * .55, r * .45 + 9.5, r * .45 + 12, P.hc); }
  for (const P of W.P) { const r = townReach(P); flat(P.x, P.y, r + HS, r + HS + 2.5, P.hc); }
  const nearRoad = new Uint8Array(n); let townCore = null;
  const core = new Uint8Array(n), mark = (x, y, r) => { const ci = Math.round(x / HS), cj = Math.round(y / HS), rr = Math.ceil(r / HS) + 1; for (let dj = -rr; dj <= rr; dj++) for (let di = -rr; di <= rr; di++) { const i = ci + di, j = cj + dj; if (i >= 0 && j >= 0 && i < hw && j < hh && Math.hypot(i * HS - x, j * HS - y) <= r) core[j * hw + i] = 1; } };
  for (const P of W.P) { const r = townReach(P); mark(P.x, P.y, r + HS + 2); }
  townCore = core.slice();
  carveRivers(core); // the valleys are opened again through whatever the towns' skirts laid across them, but not through the towns
  for (const P of W.P) { const r = townReach(P); mark(P.x, P.y + r * .55, r * .45 + 9.5); }
  // roads are graded: the ground under a road rises and falls gently along it and lies level across it, as a made road does
  // where two levelled grounds meet too close for a gentle ramp, the roadside is eased: steep cells beside a road relax toward their neighbours (never inside a town's walls)
  const ease = () => { const L = []; for (let j = 1; j < hh - 1; j++) for (let i = 1; i < hw - 1; i++) { const k = j * hw + i; if (nearRoad[k] && !townCore[k] && land[k] && riverD(i * HS, j * HS) >= .6) L.push(k); } const N = new Float32Array(L.length); for (let it = 0; it < 60; it++) { let ch = 0; for (let q = 0; q < L.length; q++) { const k = L[q], gx = (H[k + 1] - H[k - 1]) / (2 * HS), gy = (H[k + hw] - H[k - hw]) / (2 * HS), g = Math.hypot(gx, gy); N[q] = H[k]; if (g > .42) { ch++; N[q] = H[k] + ((H[k - 1] + H[k + 1] + H[k - hw] + H[k + hw]) / 4 - H[k]) * Math.min(1, (g - .42) * 2.6); } } if (!ch) break; for (let q = 0; q < L.length; q++) H[L[q]] = N[q]; } };
  const rStamp = new Int32Array(n), rBest = new Float32Array(n), rBase = new Float32Array(n); let rId = 0; // each cell beside a road takes its level from the nearest point of that road, not from whichever point was laid last
  for (let pass = 0; pass < 3; pass++) { if (pass === 2) ease(); for (let ri = 0; ri < W.roads.length; ri++) { rId++; const raw = roadLine(ri), pts = [raw[0]]; if (raw.length < 2) continue; for (let i = 1; i < raw.length; i++) { const a = raw[i - 1], b = raw[i], m = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1]) / 2)); for (let k = 1; k <= m; k++) pts.push([a[0] + (b[0] - a[0]) * k / m, a[1] + (b[1] - a[1]) * k / m]); }
    const at = (x, y) => { const fx = clamp(x / HS, 0, hw - 1.001), fy = clamp(y / HS, 0, hh - 1.001), i = fx | 0, j = fy | 0, u = fx - i, v = fy - j, k = j * hw + i; return H[k] * (1 - u) * (1 - v) + H[k + 1] * u * (1 - v) + H[k + hw] * (1 - u) * v + H[k + hw + 1] * u * v; };
    let hs = pts.map(q => at(q[0], q[1])); const h0 = hs.slice(), pin = pts.map((q, i) => core[Math.round(q[1] / HS) * hw + Math.round(q[0] / HS)] || h0[i] < .6); for (let i = 0; i < pts.length; i++) { if (riverD(pts[i][0], pts[i][1]) >= 1.9 || pin[i]) continue; let j = i, m = 1e9, cross = false; while (j < pts.length && riverD(pts[j][0], pts[j][1]) < 1.9) { m = Math.min(m, h0[j]); if (riverD(pts[j][0], pts[j][1]) < .3) cross = true; j++; } if (cross && j - i < 10) for (let q = i; q < j; q++) { hs[q] = m + 1.15; pin[q] = 2; } i = j; } if (pass === 2) { for (let it = 0; it < 3; it++) { const t = hs.slice(); for (let i = 1; i + 1 < hs.length; i++) if (!pin[i]) t[i] = (hs[i - 1] + hs[i] * 2 + hs[i + 1]) / 4; hs = t; } } else { const lam = .0035, N = hs.length; let i = 0; while (i < N) { if (pin[i]) { i++; continue; } let j = i; while (j < N && !pin[j]) j++; const m = j - i, cp = new Float64Array(m), dp = new Float64Array(m), L = i > 0 ? hs[i - 1] : null, R = j < N ? hs[j] : null; for (let q = 0; q < m; q++) { const first = q === 0, last = q === m - 1, a = first ? 0 : -1, c = last ? 0 : -1; let b = lam + 2, d = lam * h0[i + q]; if (first) { if (L == null) b -= 1; else d += L; } if (last) { if (R == null) b -= 1; else d += R; } const den = b - a * (q ? cp[q - 1] : 0); cp[q] = c / den; dp[q] = (d - a * (q ? dp[q - 1] : 0)) / den; } for (let q = m - 1; q >= 0; q--) hs[i + q] = dp[q] - cp[q] * (q < m - 1 ? hs[i + q + 1] : 0); const E = Math.min(7, m >> 2); for (let q = 0; q < E; q++) { const t = (q + 1) / (E + 1), e = t * t * (3 - 2 * t); if (L != null) hs[i + q] = L + (hs[i + q] - L) * e; if (R != null) hs[j - 1 - q] = R + (hs[j - 1 - q] - R) * e; } i = j; } } // the grade is held where the road stands on a town's ground or fords a river
    for (let n = 0; n < pts.length; n++) { const x = pts[n][0], y = pts[n][1], ci = Math.round(x / HS), cj = Math.round(y / HS); for (let dj = -4; dj <= 4; dj++) for (let di = -4; di <= 4; di++) { const i = ci + di, j = cj + dj; if (i < 0 || j < 0 || i >= hw || j >= hh) continue; const k = j * hw + i; if (!land[k] || townCore[k] || (core[k] && pass < 2) || riverD(i * HS, j * HS) < .45) continue; const d = Math.hypot(i * HS - x, j * HS - y); let w = pass === 2 ? clamp((3.1 - d) / 1.4, 0, 1) : clamp((7.6 - d) / 4.2, 0, 1); w = w * w * (3 - 2 * w); if (rStamp[k] !== rId) { rStamp[k] = rId; rBest[k] = 0; rBase[k] = H[k]; } if (w > rBest[k]) { rBest[k] = w; H[k] = Math.max(.5, rBase[k] + (hs[n] - rBase[k]) * w); } if (d < 5) nearRoad[k] = 1; } } } }
  if (rock) { const r0 = townReach(rock), pts = []; for (let ri = 0; ri < W.roads.length; ri++) { const L = roadLine(ri); for (let i = 1; i < L.length; i++) for (let k = 0; k < 4; k++) { const x = L[i - 1][0] + (L[i][0] - L[i - 1][0]) * k / 4, y = L[i - 1][1] + (L[i][1] - L[i - 1][1]) * k / 4; if (Math.hypot(x - rock.x, y - rock.y) < 70) pts.push([x, y]); } }
    const sm = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); }, ay = rock.y + r0 * .55, ar = r0 * .45 + 9.5, E = Math.ceil(62 / HS), ci = Math.round(rock.x / HS), cj = Math.round(rock.y / HS);
    for (let j = Math.max(0, cj - E); j <= Math.min(hh - 1, cj + E); j++) for (let i = Math.max(0, ci - E); i <= Math.min(hw - 1, ci + E); i++) { const k = j * hw + i, x = i * HS, y = j * HS; if (!land[k]) continue; const a = Math.atan2(y - rock.y, x - rock.x), edge = 1.3 * Math.sin(a * 5 + 1) + .8 * Math.sin(a * 11), d = Math.min(Math.hypot(x - rock.x, y - rock.y) - r0 - HS, Math.hypot(x - rock.x, y - ay) - ar); let w = sm((d - 2.6 - edge) / 2.6); if (!w) continue; let vd = 1e9; for (const v of W.vill) vd = Math.min(vd, Math.hypot(v.x - x, v.y - y)); let rd = 1e9; for (const q of pts) rd = Math.min(rd, Math.hypot(q[0] - x, q[1] - y)); w *= sm((rd - 5.5) / 4); const gorge = 3 * sm((17 - d) / 11) * sm((vd - 9.5) / 4) * sm((rd - 7) / 5) * sm((riverD(x, y) - 3) / 4), to = Math.max(1.6, low[k] - gorge); if (to < H[k]) H[k] += (to - H[k]) * w; } } // a gorge runs along the foot of the cliff
  // the shore: wherever nothing is built and no road runs, the land comes down to the sea as a beach and not as a cut bank
  { const D = new Float32Array(n).fill(99), q = [], NB = [[1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1], [1, 1, 1.41], [1, -1, 1.41], [-1, 1, 1.41], [-1, -1, 1.41]], RNG = 13;
    for (let k = 0; k < n; k++) if (!land[k] && H[k] < -.5) { D[k] = 0; q.push(k); }
    for (let qi = 0; qi < q.length; qi++) { const k = q[qi], d = D[k]; if (d >= RNG) continue; const i = k % hw, j = (k / hw) | 0; for (const nb of NB) { const a = i + nb[0], b = j + nb[1]; if (a < 0 || b < 0 || a >= hw || b >= hh) continue; const k2 = b * hw + a; if (D[k2] > d + nb[2]) { D[k2] = d + nb[2]; q.push(k2); } } }
    for (let it = 0; it < 3; it++) { const T3 = D.slice(); for (let j = 1; j < hh - 1; j++) for (let i = 1; i < hw - 1; i++) { const k = j * hw + i; if (!land[k] || T3[k] >= RNG) continue; let t = 0; for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) t += Math.min(T3[k + b * hw + a], RNG); D[k] = t / 9; } }
    const reachT = W.P.map(P => townReach(P) + .5);
    for (let k = 0; k < n; k++) { if (!land[k] || D[k] >= RNG || H[k] <= .1) continue; const x = (k % hw) * HS, y = ((k / hw) | 0) * HS, dm = D[k] * HS, d2 = Math.max(0, dm - 2), d3 = Math.max(0, d2 - 11), cap = .1 + d2 * .14 + d3 * d3 * .035; if (H[k] <= cap) continue;
      let w = clamp((roadD(x, y) - 3) / 4, 0, 1) * clamp((riverD(x, y) - 2.5) / 4, 0, 1); if (w <= 0) continue;
      for (let p = 0; p < W.P.length && w > 0; p++) { const P = W.P[p], dx = P.x - x, dy = P.y - y; if (Math.abs(dx) > 60 || Math.abs(dy) > 60) continue; w = Math.min(w, clamp((Math.hypot(dx, dy) - reachT[p]) / 4, 0, 1)); if (Math.abs(dx) < 12 && dy < 3 && -dy < reachT[p] + 13) w = 0; }
      for (let v = 0; v < W.vill.length && w > 0; v++) { const V2 = W.vill[v], dx = V2.x - x, dy = V2.y - y; if (Math.abs(dx) > 30 || Math.abs(dy) > 30) continue; w = Math.min(w, clamp((Math.hypot(dx, dy) - 6.5) / 4, 0, 1)); }
      H[k] += (cap - H[k]) * w; }
    // and the sea bed shelves away from it: shallows first, the deep further out — so the water's edge is a soft line and not the saw of the map's squares
    const E = new Float32Array(n).fill(99), q2 = []; for (let k = 0; k < n; k++) if (land[k]) { E[k] = 0; q2.push(k); }
    for (let qi = 0; qi < q2.length; qi++) { const k = q2[qi], d = E[k]; if (d >= 12) continue; const i = k % hw, j = (k / hw) | 0; for (const nb of NB) { const a = i + nb[0], b = j + nb[1]; if (a < 0 || b < 0 || a >= hw || b >= hh) continue; const k2 = b * hw + a; if (E[k2] > d + nb[2]) { E[k2] = d + nb[2]; q2.push(k2); } } }
    for (let k = 0; k < n; k++) { if (land[k] || E[k] >= 12) continue; const dm = Math.max(0, E[k] * HS - 2), shelf = -(.16 + dm * .13 + dm * dm * .018); if (H[k] < shelf) H[k] = shelf; }
    // the water's edge itself is smoothed across the squares of the map, so that it runs as a curve and not in steps
    for (let it = 0; it < 4; it++) { const T4 = H.slice(); for (let j = 1; j < hh - 1; j++) for (let i = 1; i < hw - 1; i++) { const k = j * hw + i; if (land[k] ? (D[k] > 2.6 || T4[k] > 1.1) : E[k] > 2.6) continue; let t = 0; for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) t += clamp(T4[k + b * hw + a], -1.2, 1.2); H[k] = t / 9; } } }
  // at the very end the rivers are cut once more into the land as it finally lies: the water stands below both its banks, in a channel, and never as a sheet on level ground or above it
  { const gat = (x, y) => { const fx = clamp(x / HS, 0, hw - 1.001), fy = clamp(y / HS, 0, hh - 1.001), i = fx | 0, j = fy | 0, u = fx - i, v = fy - j, k = j * hw + i; return H[k] * (1 - u) * (1 - v) + H[k + 1] * u * (1 - v) + H[k + hw] * (1 - u) * v + H[k + hw + 1] * u * v; };
    (OCC.beds || []).forEach((bed, ri) => { const n2 = bed.length; if (n2 < 4) return; const wh = riverW(ri), lv = bed.map((q, i) => { if (q[2] < -.3) return q[2]; const a = bed[Math.max(0, i - 1)], b = bed[Math.min(n2 - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = -(b[1] - a[1]) / l, ny = (b[0] - a[0]) / l, o = wh + 2.6; return Math.min(q[2], gat(q[0] + nx * o, q[1] + ny * o) - .75, gat(q[0] - nx * o, q[1] - ny * o) - .75); });
      for (let i = 1; i < n2; i++) { const d = Math.hypot(bed[i][0] - bed[i - 1][0], bed[i][1] - bed[i - 1][1]); lv[i] = Math.min(lv[i], lv[i - 1] + d * .16); } for (let i = n2 - 2; i >= 0; i--) { const d = Math.hypot(bed[i][0] - bed[i + 1][0], bed[i][1] - bed[i + 1][1]); lv[i] = Math.min(lv[i], lv[i + 1] + d * .16); }
      for (let i = 0; i < n2; i++) { const q = bed[i]; if (q[2] < -.3) continue; q[2] = Math.max(.08, lv[i]); const ci = Math.round(q[0] / HS), cj = Math.round(q[1] / HS); for (let dj = -3; dj <= 3; dj++) for (let di = -3; di <= 3; di++) { const x = ci + di, y = cj + dj; if (x < 0 || y < 0 || x >= hw || y >= hh) continue; const k = y * hw + x; if (!land[k] || townCore[k]) continue; const d = Math.hypot(x * HS - q[0], y * HS - q[1]), lim = d <= wh + .35 ? q[2] - .12 : q[2] - .12 + (d - wh - .35) * .55; if (d < (roadD(x * HS, y * HS) < 3.4 ? wh + .2 : wh + 2.6) && H[k] > lim) H[k] = Math.max(.05, lim); } } });
    // the squares of the land are coarser than a river: wherever the ground between their corners still stands above the water inside its banks, the corners give way by the least that clears it
    for (let it = 0; it < 14; it++) (OCC.beds || []).forEach((bed, ri) => { const w = riverW(ri); for (let i = 1; i < bed.length - 1; i++) { const q = bed[i]; if (q[2] < -.3) continue; const dx = bed[i + 1][0] - bed[i - 1][0], dz = bed[i + 1][1] - bed[i - 1][1], l = Math.hypot(dx, dz) || 1; for (const e of [-.95, -.85, -.4, 0, .4, .85, .95]) { const x = q[0] - dz / l * w * e, y = q[1] + dx / l * w * e; if (roadD(x, y) < 2.2) continue; const over = gat(x, y) - (q[2] + .16); if (over <= 0) continue;
      const fx = clamp(x / HS, 0, hw - 1.001), fy = clamp(y / HS, 0, hh - 1.001), a = fx | 0, b = fy | 0, u = fx - a, v = fy - b, k = b * hw + a, W4 = [(1 - u) * (1 - v), u * (1 - v), (1 - u) * v, u * v], K4 = [k, k + 1, k + hw, k + hw + 1]; const lim = q[2] + .1; let sm = 0; for (let c = 0; c < 4; c++) if (H[K4[c]] > lim) sm += W4[c] * W4[c]; if (sm > 1e-6) for (let c = 0; c < 4; c++) if (H[K4[c]] > lim) H[K4[c]] = Math.max(.05, lim, H[K4[c]] - over * W4[c] / sm); } } }); }
}
function hAt(x, y) {
  const fx = clamp(x / HS, 0, HT.hw - 1.001), fy = clamp(y / HS, 0, HT.hh - 1.001), i = fx | 0, j = fy | 0, u = fx - i, v = fy - j, H = HT.H, k = j * HT.hw + i;
  return H[k] * (1 - u) * (1 - v) + H[k + 1] * u * (1 - v) + H[k + HT.hw] * (1 - u) * v + H[k + HT.hw + 1] * u * v;
}
// the land as it is drawn: two flat triangles to a square, split from corner to corner
function triAt(x, y) { const fx = clamp(x / HS, 0, HT.hw - 1.001), fy = clamp(y / HS, 0, HT.hh - 1.001), i = fx | 0, j = fy | 0, u = fx - i, v = fy - j, H = HT.H, k = j * HT.hw + i, b = H[k + 1], c = H[k + HT.hw]; if (u + v < 1) return H[k] + (b - H[k]) * u + (c - H[k]) * v; const d = H[k + HT.hw + 1]; return d + (c - d) * (1 - u) + (b - d) * (1 - v); }
const gAt = (x, y) => Math.max(hAt(x, y), 0); // ground or water surface

// ---------- low-poly mesh builder (positions / flat normals / vertex colours) ----------
const lin = c => [Math.pow(c[0], 2.2), Math.pow(c[1], 2.2), Math.pow(c[2], 2.2)];
const shade = (c, k) => [clamp(c[0] * k, 0, 1), clamp(c[1] * k, 0, 1), clamp(c[2] * k, 0, 1)];
const mixc = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
// ---------- packed vertices ----------
// Normals, colours and joint data do not need 32 bits a number. Normals go as bytes, colours as 16-bit fractions, joints as half floats; each padded to 4 bytes, as the graphics card likes it.
class HalfAttr extends THREE.InterleavedBufferAttribute { getX(i) { return THREE.DataUtils.fromHalfFloat(this.data.array[i * this.data.stride]); } getY(i) { return THREE.DataUtils.fromHalfFloat(this.data.array[i * this.data.stride + 1]); } getZ(i) { return THREE.DataUtils.fromHalfFloat(this.data.array[i * this.data.stride + 2]); } getW(i) { return THREE.DataUtils.fromHalfFloat(this.data.array[i * this.data.stride + 3]); } }
function packN(a) { const n = a.length / 3, o = new Int8Array(n * 4); for (let i = 0, j = 0, k = 0; i < n; i++, j += 3, k += 4) { o[k] = Math.round(clamp(a[j], -1, 1) * 127); o[k + 1] = Math.round(clamp(a[j + 1], -1, 1) * 127); o[k + 2] = Math.round(clamp(a[j + 2], -1, 1) * 127); } return new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(o, 4), 3, 0, true); }
function packC(a) { let mx = 0; for (let i = 0; i < a.length; i++) if (a[i] > mx) mx = a[i]; if (mx > 1) return packH(a, 3); const n = a.length / 3, o = new Uint16Array(n * 4); for (let i = 0, j = 0, k = 0; i < n; i++, j += 3, k += 4) { o[k] = Math.max(0, a[j]) * 65535 + .5; o[k + 1] = Math.max(0, a[j + 1]) * 65535 + .5; o[k + 2] = Math.max(0, a[j + 2]) * 65535 + .5; } return new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(o, 4), 3, 0, true); }
function packH(a, sz) { const st = sz === 3 ? 4 : sz, n = a.length / sz, o = new Uint16Array(n * st), h = THREE.DataUtils.toHalfFloat; for (let i = 0; i < n; i++) for (let q = 0; q < sz; q++) o[i * st + q] = h(a[i * sz + q]); const b = new THREE.InterleavedBuffer(o, st); b.isFloat16BufferAttribute = true; return new HalfAttr(b, sz, 0, false); }
// the plain numbers back again, three to a vertex
function unpack3(at) { if (!at.isInterleavedBufferAttribute) return at.array; const n = at.count, o = new Float32Array(n * 3); if (at instanceof HalfAttr) { for (let i = 0; i < n; i++) { o[i * 3] = at.getX(i); o[i * 3 + 1] = at.getY(i); o[i * 3 + 2] = at.getZ(i); } return o; } const a = at.data.array, k = a instanceof Int8Array ? 1 / 127 : 1 / 65535; for (let i = 0; i < n; i++) { o[i * 3] = a[i * 4] * k; o[i * 3 + 1] = a[i * 4 + 1] * k; o[i * 3 + 2] = a[i * 4 + 2] * k; } return o; }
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
    g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', packN(this.n)); g.setAttribute('color', packC(this.c));
    g.computeBoundingSphere(); return g;
  }
}
// several builders' worth of triangles, shared out over square pieces of the map: a piece off screen is then never drawn
function cutMeshes(scene, mbs, mat, size, cast, tag) {
  const cells = new Map(); for (const mb of mbs) { const P = mb.p, N = mb.n, C = mb.c; for (let i = 0; i < P.length; i += 9) { const k = (((P[i] + P[i + 3] + P[i + 6]) / 3 / size) | 0) + (((P[i + 2] + P[i + 5] + P[i + 8]) / 3 / size) | 0) * 1000; let c = cells.get(k); if (!c) cells.set(k, c = new MB()); for (let q = 0; q < 9; q++) { c.p.push(P[i + q]); c.n.push(N[i + q]); c.c.push(C[i + q]); } if (mb.x) { c.x = c.x || []; for (let q = 0; q < 9; q++) c.x.push(mb.x[i + q]); } } }
  const out = []; for (const c of cells.values()) { const cg = c.geo(); if (c.x) cg.setAttribute('aX', new THREE.Float32BufferAttribute(c.x, 3)); const m = new THREE.Mesh(geoWeld(cg), mat); m.castShadow = !!cast; m.receiveShadow = true; m.matrixAutoUpdate = false; if (tag) m.userData[tag] = 1; scene.add(m); out.push(m); } return out;
}
// smooth skin repeats every corner up to six times: corners alike in everything are kept once and numbered. For the figures, whose many attributes make every repeat dear
function geoIndex(g) {
  if (g.index) return g; const at = Object.keys(g.attributes).map(k => { const a = g.attributes[k], il = a.isInterleavedBufferAttribute; return { k, a, src: il ? a.data.array : a.array, st: il ? a.data.stride : a.itemSize }; }), n = g.attributes.position.count; if (!n) return g;
  const wd = at.map(q => { const B = q.src.BYTES_PER_ELEMENT * q.st; return B % 4 === 0 && q.src.byteOffset % 4 === 0 ? { w: new Uint32Array(q.src.buffer, q.src.byteOffset, n * B / 4), s: B / 4 } : { w: q.src, s: q.st }; });
  let cap = 16; while (cap < n * 2) cap *= 2; const tab = new Int32Array(cap).fill(-1), keep = new Uint32Array(n), ix = new Uint32Array(n); let m = 0;
  for (let i = 0; i < n; i++) { let h = 17; for (const q of wd) for (let c = 0, o = i * q.s; c < q.s; c++) h = Math.imul(h ^ q.w[o + c], 0x9E3779B1) ^ (h >>> 15); h = (h ^ (h >>> 13)) & (cap - 1);
    for (; ;) { const e = tab[h]; if (e < 0) { tab[h] = m; keep[m] = i; ix[i] = m++; break; } const j = keep[e]; let same = true; for (const q of wd) { for (let c = 0; c < q.s; c++) if (q.w[i * q.s + c] !== q.w[j * q.s + c]) { same = false; break; } if (!same) break; } if (same) { ix[i] = e; break; } h = (h + 1) & (cap - 1); } }
  for (const q of at) { const o = new q.src.constructor(m * q.st); for (let i = 0; i < m; i++) for (let c = 0; c < q.st; c++) o[i * q.st + c] = q.src[keep[i] * q.st + c]; if (q.a.isInterleavedBufferAttribute) { const b = new THREE.InterleavedBuffer(o, q.st); if (q.a.data.isFloat16BufferAttribute) b.isFloat16BufferAttribute = true; g.setAttribute(q.k, new q.a.constructor(b, q.a.itemSize, q.a.offset, q.a.normalized)); } else { const b = new q.a.constructor(o, q.a.itemSize, q.a.normalized); g.setAttribute(q.k, b); } }
  g.setIndex(new THREE.BufferAttribute(m > 65535 ? ix : new Uint16Array(ix), 1)); return g;
}
// a four-sided face comes as two triangles that repeat two of its corners: the repeats are dropped and the corners numbered instead. The picture is the same, the memory a quarter less
function geoWeld(g) {
  if (g.index) return g; const at = Object.keys(g.attributes).map(k => { const a = g.attributes[k], il = a.isInterleavedBufferAttribute; return { k, a, src: il ? a.data.array : a.array, st: il ? a.data.stride : a.itemSize }; }), n = g.attributes.position.count, keep = new Uint32Array(n), idx = n > 65535 ? new Uint32Array(n) : new Uint16Array(n); let m = 0;
  const eq = (i, j) => { for (const q of at) { const s = q.src, st = q.st; for (let c = 0; c < st; c++) if (s[i * st + c] !== s[j * st + c]) return false; } return true; };
  for (let i = 0; i < n; i += 3) { if (i + 5 < n && eq(i, i + 3) && eq(i + 2, i + 4)) { keep[m] = i; keep[m + 1] = i + 1; keep[m + 2] = i + 2; keep[m + 3] = i + 5; idx[i] = m; idx[i + 1] = m + 1; idx[i + 2] = m + 2; idx[i + 3] = m; idx[i + 4] = m + 2; idx[i + 5] = m + 3; m += 4; i += 3; } else { for (let c = 0; c < 3; c++) { keep[m] = i + c; idx[i + c] = m++; } } }
  for (const q of at) { const o = new q.src.constructor(m * q.st); for (let i = 0; i < m; i++) for (let c = 0; c < q.st; c++) o[i * q.st + c] = q.src[keep[i] * q.st + c]; if (q.a.isInterleavedBufferAttribute) { const b = new THREE.InterleavedBuffer(o, q.st); if (q.a.data.isFloat16BufferAttribute) b.isFloat16BufferAttribute = true; g.setAttribute(q.k, new q.a.constructor(b, q.a.itemSize, q.a.offset, q.a.normalized)); } else g.setAttribute(q.k, new THREE.BufferAttribute(o, q.a.itemSize, q.a.normalized)); }
  g.setIndex(new THREE.BufferAttribute(idx, 1)); return g;
}
// the same shape for a far view: only the faces big enough to be seen from there
function geoFar(g, minArea) {
  const P = g.attributes.position.array, N = unpack3(g.attributes.normal), C = unpack3(g.attributes.color), p = [], n = [], c = [], m2 = minArea * minArea * 4;
  for (let i = 0; i < P.length; i += 9) { const ux = P[i + 3] - P[i], uy = P[i + 4] - P[i + 1], uz = P[i + 5] - P[i + 2], vx = P[i + 6] - P[i], vy = P[i + 7] - P[i + 1], vz = P[i + 8] - P[i + 2], cx = uy * vz - uz * vy, cy = uz * vx - ux * vz, cz = ux * vy - uy * vx; if (cx * cx + cy * cy + cz * cz < m2) continue; for (let q = 0; q < 9; q++) { p.push(P[i + q]); n.push(N[i + q]); c.push(C[i + q]); } }
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); o.setAttribute('normal', packN(n)); o.setAttribute('color', packC(c)); o.boundingSphere = g.boundingSphere; return o;
}
