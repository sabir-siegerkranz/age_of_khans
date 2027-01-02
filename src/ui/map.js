'use strict';
// ===================== THE MAP UNDER THE INTERFACE: its colours, the camera, the names over the land, the small map =====================
// ---------- map layers ----------
let miniImg, miniCv, miniLand;
// the land of the small map, worked out once: meadow, dry hills and rock by height, lit from the north-west
function landMini() {
  const cw = MV.cw, ch = MV.ch, L = new Uint8Array(cw * ch * 4), H = new Float32Array(cw * ch); let top = 1; for (let y = 0, i = 0; y < ch; y++) for (let x = 0; x < cw; x++, i++) { H[i] = hAt(Math.min(MAP.W - 1, x * CS + 3), Math.min(MAP.H - 1, y * CS + 3)); top = Math.max(top, H[i]); }
  const K = [[0, 112, 132, 62], [.1, 142, 146, 76], [.3, 178, 150, 92], [.65, 136, 106, 74], [1, 206, 198, 184]];
  for (let y = 0, i = 0; y < ch; y++) for (let x = 0; x < cw; x++, i++) { const h = clamp(H[i] / top, 0, 1), n = Math.max(1, K.findIndex(k => k[0] >= h)), a = K[n - 1], b = K[n], t = (h - a[0]) / (b[0] - a[0]), s = clamp(1 + (H[i] - H[(y ? i - cw : i) - (x ? 1 : 0)]) * .09, .6, 1.35); for (let c = 0; c < 3; c++) L[i * 4 + c] = clamp((a[c + 1] + (b[c + 1] - a[c + 1]) * t) * s, 0, 255); }
  return L;
}
function initMap() {
  buildWorld(); buildMoveGrid(); buildHeights();
  for (const f in FACTIONS) FC[f] = hex(FACTIONS[f][1]);
  miniImg = new ImageData(MV.cw, MV.ch); miniCv = mkCanvas(MV.cw, MV.ch);
  gfxInit(cv);
}
// every way of colouring the land has its own button and its own key on the top letter row
const MODES = [
  ['pol', 'Land', 'KeyQ', 'Q', 'The country as it is: fields, forests, mountains; only the frontiers are drawn.'],
  ['own', 'Realms', 'KeyW', 'W', 'Each realm in its own colour.'],
  ['dip', 'Relations', 'KeyE', 'E', 'How every realm stands toward us: war, alliance, vassalage, trade.'],
  ['rel', 'Faith', 'KeyR', 'R', 'The faith of the people of each district.'],
  ['ppl', 'Peoples', 'KeyT', 'T', 'The people who live in each district. Soldiers can be raised only among our own people.'],
  ['ord', 'Order', 'KeyY', 'Y', 'Public order, from revolt (red) to calm (green).'],
  ['inc', 'Income', 'KeyU', 'U', 'What each of our districts pays into the treasury.'],
];
const REL_COL = { sh: [64, 138, 92], su: [58, 112, 168], ch: [176, 62, 70], ar: [150, 92, 170], bu: [214, 150, 60] };
const PPL_COL = { az: [196, 86, 62], ir: [70, 130, 150], ku: [186, 150, 70], ge: [150, 60, 90], dg: [96, 120, 96], nc: [120, 104, 160], st: [200, 170, 110], ru: [70, 110, 90], ot: [160, 60, 60] };
const PPL_NAME = { az: 'Turkic', ir: 'Persian', ku: 'Kurdish', ge: 'Georgian', dg: 'Daghestani', nc: 'Circassian & Vainakh', st: 'Steppe', ru: 'Russian', ot: 'Ottoman' };
const pplOf = p => peopleOf(p);
function ramp(t) { t = clamp(t, 0, 1); return t < .5 ? [200, 60 + 240 * t, 52] : [200 - 280 * (t - .5), 180 - 30 * (t - .5), 52 + 60 * (t - .5)]; }
function provColor(i) {
  const o = landOwner(i), me = G.player, m = V.mode;
  if ((m === 'ord' || m === 'inc') && !provSeen(i)) return [120, 114, 104]; // what goes on there now we do not know
  if (m === 'dip' && me) {
    if (o === me) return [70, 150, 80]; if (o === 'ind') return [140, 132, 116]; if (atWar(o, me)) return [200, 62, 52];
    if (vassalOf(o, me) || vassalOf(me, o)) return [70, 110, 200]; if (allied(o, me)) return [80, 170, 200]; if (trading(o, me)) return [205, 190, 90];
    const r = rel(o, me); return r > 20 ? [150, 170, 130] : r < -20 ? [180, 130, 110] : [150, 146, 136];
  }
  if (m === 'pick') return o === pickF ? FC[o].map(v => Math.min(255, v * 1.12 + 14)) : [96, 88, 74];
  if (m === 'rel') return REL_COL[W.P[i].rel] || [140, 132, 116];
  if (m === 'ppl') return PPL_COL[pplOf(i)] || [140, 132, 116];
  if (m === 'ord') return o === 'ind' ? [140, 132, 116] : ramp((G.prov[i].order - 15) / 60);
  if (m === 'inc') { if (o !== me) return [120, 114, 104]; const x = provIncome(i); return ramp((x.tax + x.res + x.trade) / (V.incMax || 30)); }
  return FC[o];
}
function modeLegend() {
  const me = G.player, sw3 = (c, n) => `<span><i class="sw" style="background:rgb(${c.map(Math.round).join(',')})"></i>${n}</span>`, m = V.mode;
  if (m === 'dip') return sw3([70, 150, 80], 'ours') + sw3([200, 62, 52], 'at war') + sw3([80, 170, 200], 'ally') + sw3([70, 110, 200], 'vassal / overlord') + sw3([205, 190, 90], 'trade');
  if (m === 'rel') { const seen = {}; for (const P of W.P) seen[P.rel] = 1; return Object.keys(REL_COL).filter(k => seen[k]).map(k => sw3(REL_COL[k], REL_NAME[k])).join(''); }
  if (m === 'ppl') { const seen = {}; for (let p = 0; p < W.P.length; p++) seen[pplOf(p)] = 1; return Object.keys(PPL_COL).filter(k => seen[k]).map(k => sw3(PPL_COL[k], PPL_NAME[k] + (k === FACTIONS[me][3] ? ' (ours)' : ''))).join(''); }
  if (m === 'ord') return sw3(ramp(0), 'revolt') + sw3(ramp(.5), 'uneasy') + sw3(ramp(1), 'calm');
  if (m === 'inc') return sw3(ramp(0), 'poor') + sw3(ramp(.5), '') + sw3(ramp(1), r0(V.incMax || 30) + ' gold');
  return '';
}
function recolor() {
  const NP = W.P.length, oc = new Uint8Array(NP * 3), ow = G.prov.map((s, i) => ({ o: landOwner(i) })); // the small map and the names show each land as it was last seen
  if (V.mode === 'inc') { let mx = 8; for (const p of provsOf(G.player)) { const x = provIncome(p); mx = Math.max(mx, x.tax + x.res + x.trade); } V.incMax = mx; }
  for (let i = 0; i < NP; i++) { const c = provColor(i); oc[i * 3] = c[0]; oc[i * 3 + 1] = c[1]; oc[i * 3 + 2] = c[2]; }
  let sig = V.mode + (V.mode === 'pick' ? pickF : ''); for (let i = 0; i < NP; i++) sig += ow[i].o + (landKnown(i) ? +provSeen(i) : '-'); if (V.mode === 'dip') sig += Object.keys(G.war).join() + Object.keys(G.ally).join() + Object.keys(G.trade).join(); if (V.mode === 'ord' || V.mode === 'inc') sig += G.turn + '|' + F(G.player).tax + '|' + r0(F(G.player).gold);
  if (sig === V.polSig) { refreshCities(); return; } V.polSig = sig; // armies moving about do not repaint the frontiers
  paintPolitics(oc); TR.uni.uTint.value = V.mode === 'pol' ? 0 : V.mode === 'own' || V.mode === 'dip' ? .5 : V.mode === 'pick' ? .55 : .66;
  if (V.mode === 'pick') { const d2 = TR.polData, g2 = W.grid; for (let i = 0, j = 3; i < g2.length; i++, j += 4) if (g2[i] < 0xFFF0 && ow[g2[i]].o !== pickF && d2[j] === 48) d2[j] = 10; TR.pol.needsUpdate = true; } // only the chosen realm is coloured, the rest stays land
  // minimap: one pixel per pathfinding cell, realm colours
  if (!miniLand) miniLand = landMini(); const d = miniImg.data, ML = miniLand, cw = MV.cw, ch = MV.ch, g = W.grid, fc = {}; for (const f in FACTIONS) fc[f] = hex(FACTIONS[f][1]);
  for (let cy = 0, c = 0; cy < ch; cy++) for (let cx2 = 0; cx2 < cw; cx2++, c++) {
    const id = g[Math.min(MAP.H - 1, cy * CS + 3) * MAP.W + Math.min(MAP.W - 1, cx2 * CS + 3)], j = c * 4; let col;
    if (id === SEA || id === BSEA || id === LAKE) col = [40, 92, 116]; else { col = [ML[j], ML[j + 1], ML[j + 2]]; if (id !== WASTE) { const o = ow[id].o, q = fc[o], r = cx2 ? g[Math.min(MAP.H - 1, cy * CS + 3) * MAP.W + (cx2 - 1) * CS + 3] : id, t = cy ? g[((cy - 1) * CS + 3) * MAP.W + Math.min(MAP.W - 1, cx2 * CS + 3)] : id, edge = r < W.P.length && ow[r].o !== o || t < W.P.length && ow[t].o !== o, k = o === G.player ? .34 : .16; col = edge ? [74, 48, 28] : col.map((v, n) => v * (1 - k) + q[n] * k); } }
    if (!placeSeen(cx2 * CS + 3, cy * CS + 3)) { const dark = id === SEA || id === BSEA || id === LAKE ? [70, 82, 88] : [ML[j] * .42 + 34, ML[j + 1] * .42 + 30, ML[j + 2] * .42 + 28]; col = id < NP && landKnown(id) ? col.map((v, n) => v * .55 + dark[n] * .45) : dark; } // the unknown lands lie in shade, the remembered ones in half of it
    d[j] = col[0]; d[j + 1] = col[1]; d[j + 2] = col[2]; d[j + 3] = 255;
  }
  miniCv.getContext('2d').putImageData(miniImg, 0, 0);
  // a realm's name lies on its largest unbroken stretch of land
  V.labels = []; const seen = new Uint8Array(NP), big = {}; for (let p = 0; p < NP; p++) { const o = ow[p].o; if (seen[p] || o === 'ind' || !landKnown(p)) continue; const q = [p]; seen[p] = 1; const a = { x: 0, y: 0, w: 0, n: 0 }; while (q.length) { const c = q.pop(), P = W.P[c]; a.x += P.x * P.cells; a.y += P.y * P.cells; a.w += P.cells; a.n++; for (const n of P.adj) if (!seen[n] && ow[n].o === o && landKnown(n)) { seen[n] = 1; q.push(n); } } if (!big[o] || a.w > big[o].w) big[o] = a; }
  for (const f in big) { const a = big[f]; if (a.n >= 3) V.labels.push({ f, x: a.x / a.w, y: a.y / a.w, s: clamp(Math.sqrt(a.w) / 9, 9, 30) }); } V.labels.sort((a, b) => b.s - a.s);
  refreshCities();
}
function resize() { dpr = Math.min(2, window.devicePixelRatio || 1); const w = cv.clientWidth, h = cv.clientHeight; if (!w || !h) return; gfxResize(w, h, dpr); ov.width = w * dpr; ov.height = h * dpr; reqDraw(); }
function clampView() { V.tx = clamp(V.tx, -30, MAP.W + 30); V.tz = clamp(V.tz, -30, MAP.H + 30); V.dist = clamp(V.dist, 9, 1900); }
function centerAt(x, y) { V.tx = x; V.tz = y; clampView(); reqDraw(); }
function center(p) { centerAt(W.P[p].x, W.P[p].y); }
// ---------- animation ----------
const anims = {};
function startAnim(id, pts, ghost, cb) {
  let len = 0; const cum = [0]; for (let i = 1; i < pts.length; i++) { len += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); cum.push(len); }
  if (len < 2) { if (cb) cb(); return; }
  if (V.hovA === id || (ghost || G.armies[id] || {}).f === G.player) $('tip').style.display = 'none'; // no tip is left where the army stood
  const dur = clamp(len / (typeof armyPace === 'function' ? armyPace() : 24) * 1000, 700, 6000); anims[id] = { pts, cum, len, t0: performance.now(), dur, ghost }; // slow enough to watch the column step out
  reqDraw(); if (cb) setTimeout(cb, dur + 30);
}
// ---------- drawing ----------
function draw() {
  dirty = false; if (!G || !GFX.on || (!started && !MN.scr)) return; fogUpdate(performance.now()); /* before anything is painted, or the first picture would show the whole map */ if (mapDirty) { recolor(); mapDirty = false; }
  const ar = V.army && G.armies[V.army], own = ar && ar.f === G.player, can = own && ar.mp >= 6 && !anims[ar.id] && !besiegedInside(ar);
  const key = (can ? ar.id + '|' + ar.mp + '|' + ar.x + '|' + ar.y + '|' + G.turn + '|' + Object.keys(G.war).length : '') + '#' + V.sel + '#' + V.hov;
  if (V.reachKey !== key) { V.reachKey = key; paintReach(can ? reach(ar) : null, V.sel); if (V.hov >= 0 && V.hov !== V.sel && !can) { const d = TR.reachData, cp = MV.cprov; for (let c = 0; c < cp.length; c++) if (cp[c] === V.hov) d[c * 4 + 1] = 255; TR.reach.needsUpdate = true; } }
  if (!can) V.path = null;
  const now = performance.now(); gfxRender(now); drawOverlay(); inkDraw(); drawMini(); osPlace();
  for (const k in anims) { reqDraw(); break; }
}
// the name of a place, written on the land itself: a soft dark edge, no plate. o: { size, title, col, walls, on, mark, note }
const TEXT_F = 'Text, TextX, serif', TITLE_F = 'Title, TitleX, Text, TextX, serif';
// a name is painted once with its soft shadow, three layers as in the approved look, and then only laid on the map
const NAME_PIC = new Map();
const WIDE = new Map();
// how wide a line is: measured once, for setting a letter on the map's own canvas makes the page work out its styles
function wide(t, font) { const k = font + t; let w = WIDE.get(k); if (w == null) { if (!WIDE.cx) WIDE.cx = document.createElement('canvas').getContext('2d'); if (WIDE.cx.font0 !== font) WIDE.cx.font = WIDE.cx.font0 = font; w = WIDE.cx.measureText(t).width; if (WIDE.size > 4000) WIDE.clear(); if (document.fonts.status === 'loaded') WIDE.set(k, w); } return w; }
function nameImg(t, px, f, col) {
  px = Math.round(px * 2) / 2; const key = t + '|' + px + '|' + f.slice(0, 5) + col + dpr; let N = NAME_PIC.get(key); if (N) return N; if (NAME_PIC.size > 700) NAME_PIC.clear(); if (V.newN > 3) return null; V.newN++;
  const c = document.createElement('canvas'), x = c.getContext('2d'), font = `${f === TITLE_F ? 400 : 500} ${px}px ${f}`; x.font = font; const w = x.measureText(t).width, W0 = Math.ceil(w + px * 2.2), H0 = Math.ceil(px * 3), far = W0 * dpr * 3; c.width = W0 * dpr; c.height = H0 * dpr;
  x.scale(dpr, dpr); x.font = font; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#000'; x.shadowOffsetX = far; // only the shadow falls on the picture, the letters that cast it stand outside
  for (const [blur, dy, a] of [[.16, .03, 1], [.42, .05, .95], [.9, 0, .8]]) { x.shadowBlur = px * blur * dpr; x.shadowOffsetY = px * dy * dpr; x.shadowColor = `rgba(11,6,3,${a})`; x.fillText(t, W0 / 2 - far / dpr, H0 / 2); }
  x.shadowColor = 'rgba(0,0,0,0)'; x.fillStyle = col; x.fillText(t, W0 / 2, H0 / 2); N = { c, w: W0, h: H0, t: w }; if (document.fonts.status === 'loaded') NAME_PIC.set(key, N); return N;
}
function plaque(text, x, y, o) {
  const u = o.u, say = (t, yy, px, f, col) => { const N = nameImg(t, px, f, col), at = v => Math.round(v * dpr) / dpr; if (N) { cx.drawImage(N.c, at(x - N.w / 2), at(yy - N.h / 2), N.w, N.h); return N.t; } cx.font = `${f === TITLE_F ? 400 : 500} ${px}px ${f}`; cx.lineWidth = px * .15; cx.strokeStyle = 'rgba(11,6,3,.45)'; cx.strokeText(t, x, yy); cx.fillStyle = col; cx.fillText(t, x, yy); reqDraw(); return cx.measureText(t).width; }; // four new names a frame are painted in full, the others wait their turn in plain letters
  cx.textAlign = 'center'; cx.textBaseline = 'middle'; const w = say(text, y, o.size, o.title ? TITLE_F : TEXT_F, o.col); let b = y + o.size * .5;
  if (o.on) { cx.fillStyle = '#d9a24a'; cx.fillRect(x - w / 2, b + u, w, 2 * u); b += 3 * u; }
  if (o.walls != null) { b += 3 * u; for (let i = 0; i < 3; i++) { const a = x + (i - 1) * 11 * u - 4.5 * u; cx.fillStyle = i < o.walls ? '#ffe6b0' : 'rgba(255,230,176,.33)'; cx.fillRect(a, b, 2.2 * u, 3 * u); cx.fillRect(a + 3.4 * u, b, 2.2 * u, 3 * u); cx.fillRect(a + 6.8 * u, b, 2.2 * u, 3 * u); cx.fillRect(a, b + 3 * u, 9 * u, 3 * u); cx.fillRect(a, b + 6 * u, 3.2 * u, 3 * u); cx.fillRect(a + 5.8 * u, b + 6 * u, 3.2 * u, 3 * u); } b += 9 * u; }
  if (o.note) { say(o.note, b + 11 * u, Math.max(14, 18 * u), TEXT_F, '#ef8f68'); b += 20 * u; }
  if (o.mark) { const a = x + w / 2 + 12 * u; cx.fillStyle = o.mark; cx.beginPath(); cx.arc(a, y, 7.5 * u, 0, 7); cx.fill(); cx.fillStyle = '#ffe6b0'; cx.fillRect(a - 1.2 * u, y - 4.5 * u, 2.4 * u, 5.5 * u); cx.fillRect(a - 1.2 * u, y + 2.5 * u, 2.4 * u, 2.2 * u); }
  return [x - w / 2 - 4, y - o.size * .6, x + w / 2 + 4 + (o.mark ? 18 * u : 0), b + 2];
}
// what of the interface lies over the land: a name half hidden by it is not written. b: [left, top, right, bottom]
function covered(b, w, h, u) {
  const hit = (l, t, r, d) => b[0] < r && b[2] > l && b[1] < d && b[3] > t;
  if (MN.scr === 'pick') return hit(0, 0, 35 * 10 * u, h) || hit(w - 470 * u, 0, w, h);
  return hit(0, 0, w, 46 * u) || hit(w - 60 * u, 80 * u, w, 330 * u) || hit(w - 130 * u, h - 130 * u, w, h) || hit(0, h - 146 * u, 146 * u, h) || !!(V.army && G.armies[V.army]) && hit(w / 2 - 480 * u, h - (document.getElementsByClassName('k-anote').length ? 148 : 104) * u, w / 2 + 480 * u, h);
}
const onPlate = (L, sx, sy) => { for (let i = (L || []).length - 1; i >= 0; i--) { const r = L[i][0]; if (sx >= r[0] && sx <= r[2] && sy >= r[1] && sy <= r[3]) return L[i][1]; } return -1; }; // the name is as good as the place: the plate drawn last lies on top
// ---------- the way of an army as it will really go: drawn by the curve of the march itself (marchCurve), round the walls and not over the roofs. It begins at the edge of the ring under the three figures, wherever they stand on the screen, and ends where the army will camp by the town (armyRest), or at the feet of the army it is bound for; where the camp is not known, before the walls
const WAYS = {}, wayDot = q => proj(q[0], Math.max(gAt(q[0], q[1]), footAt(q[0], q[1])) + 1.2, q[1]), /* over a river by the deck of the bridge */ townAt = (x, y) => W.P.find(P => Math.hypot(P.x - x, P.y - y) < 4);
const cellWay = (a, x, y) => { const c = astar(cellAt(a.x, a.y), cellAt(x, y), okMask(a.f), 50000); return c && c.length > 1 ? c.map(q => [cellX(q), cellY(q)]) : [[a.x, a.y], [x, y]]; };
const wallEdge = (P, x, y) => { const p = W.P.indexOf(P), t = CT.wp && CT.wp[p]; return (t ? wallAt(t, 1.5708 - Math.atan2(x - P.x, y - P.y)) * OS : wallMax(p)) + 2; };
function wayCut(c, x, y, R) { // the beginning of the way is taken off as far as R from a place
  let i = 0; while (i < c.length - 1 && Math.hypot(c[i][0] - x, c[i][1] - y) < R) i++; if (!i) return c; const a = c[i - 1], b = c[i], d0 = Math.hypot(a[0] - x, a[1] - y), d1 = Math.hypot(b[0] - x, b[1] - y), u = d1 > d0 ? clamp((R - d0) / (d1 - d0), 0, 1) : 1; return [[a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u], ...c.slice(i)];
}
// the ground the army will really tread, its wheels as it sets off and draws up included: the march itself reckons it (marchOf in gfx/armies.js). p the corners of the way, from and to the places it is seen to stand in, A and Z the towns, end the way it will face
function wayWalk(a, p, from, to, A, Z, end) {
  const g = AR.g && AR.g[a.id], U = g && g.userData, len = p.reduce((l, q, i) => i ? l + Math.hypot(q[0] - p[i - 1][0], q[1] - p[i - 1][1]) : 0, 0), m = marchOf(p, len, from, to && [to[0], to[1]], A, Z, U && U.th != null ? U.th : null, end, U && U.trio, true), r = [[m.p[0], m.p[1]]];
  for (let i = 1; i < m.n; i++) { const x = m.p[i * 3], y = m.p[i * 3 + 1], e = r[r.length - 1]; if (i === m.n - 1 || Math.hypot(x - e[0], y - e[1]) >= 1) r.push([x, y]); } return r;
}
function wayOf(a, key, cells, goal) { // goal: the army it goes to, if it is one
  const at = id => { const q = AR.pos && AR.pos[id]; return q ? [q[0], q[2]] : null; }, from = at(a.id), have = WAYS[a.id], end = have && have.key === key ? have.p[have.p.length - 1] : null, camp = (x, y) => { const P = goal ? null : townAt(x, y); return P && typeof armyRest === 'function' ? armyRest(a, W.P.indexOf(P)) : null; }, far = (p, q) => !p !== !q || !!p && Math.hypot(p[0] - q[0], p[1] - q[1]) > .5, ring = 7.5 * .8 * (AR.k || .5) + .6; let w = have, to = goal ? at(goal.id) : end && camp(end[0], end[1]);
  const now = performance.now(), zoom = !!w && w.key === key && (far(w.from, from) || far(w.to, to)), rest = !!w && !!w.late && now > w.late; if (w && w.late && !rest) reqDraw();
  if (!w || w.key !== key || zoom || rest) { // reckoned anew only when the goal changes, or when zooming has moved the figures
    let p = w && w.key === key ? w.p : null, e, Z; if (!p) { p = cells().slice(); p[0] = [a.x, a.y]; e = p[p.length - 1]; Z = goal ? null : townAt(e[0], e[1]); if (Z) p.push([Z.x, Z.y]); } /* the same corners as the march is given: from its very place and into the town (doMove) */ e = p[p.length - 1]; Z = goal ? null : townAt(e[0], e[1]); if (!goal) to = camp(e[0], e[1]); const A = townAt(a.x, a.y), out = (P, q) => Math.hypot(q[0] - P.x, q[1] - P.y) >= wallEdge(P, q[0], q[1]); let c = from && !zoom && typeof marchOf === 'function' ? wayWalk(a, p, from, to, A, Z, to ? !goal && to[2] != null ? to[2] : AR_FACE : null) : marchCurve(p, from, to, A, Z); /* while he zooms the wheels are left out, they cost more than a frame; they are drawn when the eye has come to rest */ if (A && !from) { let n = 0; while (n < c.length - 2 && !out(A, c[n])) n++; c = c.slice(n); } /* not drawn yet: from the walls */ if (Z && !to) { let n = c.length; while (n > 2 && !out(Z, c[n - 1])) n--; c = c.slice(0, n); } w = WAYS[a.id] = { key, from, to, p, c, late: zoom ? now + 160 : 0 }; if (zoom) reqDraw();
  }
  let c = w.c; if (from) c = wayCut(c, from[0], from[1], ring); if (to) c = wayCut(c.slice().reverse(), to[0], to[1], ring).reverse(); return c;
}
// ---------- the line of a march lies on the land and not on the glass: it is laid over the finished picture, point by point, only where nothing stands before it. Men, horses, banners, walls and houses hide it by themselves
const INK = { l: [] };
// pts: places of the screen with their depth [x, y, z], col: the dots, a: how strong, u: the measure of the letters
function wayInk(pts, col, a, u) { const r = []; for (const p of pts) { const e = r[r.length - 1]; if (!e || Math.hypot(p[0] - e[0], p[1] - e[1]) > 2.5) r.push(p); } if (r.length > 1) INK.l.push({ p: r, c: [1, 3, 5].map(i => parseInt(col.slice(i, i + 2), 16) / 255), a, u }); }
function inkDraw() {
  if (!INK.l.length || !GFX.r) return; const r = GFX.r, w = GFX.w, h = GFX.h, P = [], S = [], C = [], I = [];
  for (const { p, c, a, u } of INK.l) { const W = 3.5 * u + 1.5, len = [0]; for (let i = 1; i < p.length; i++) len.push(len[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1])); const L = len[len.length - 1], n0 = P.length / 3;
    p.forEach((q, i) => { const A = p[Math.max(0, i - 1)], B = p[Math.min(p.length - 1, i + 1)], l = Math.hypot(B[0] - A[0], B[1] - A[1]) || 1, tx = (B[0] - A[0]) / l, ty = (B[1] - A[1]) / l, e = i ? i === p.length - 1 ? W : 0 : -W; for (const s of [-1, 1]) { P.push((q[0] + tx * e - ty * s * W) / w * 2 - 1, 1 - (q[1] + ty * e + tx * s * W) / h * 2, q[2]); S.push(len[i] + e, s * W, L, u); C.push(...c, a); } if (i) { const k = n0 + i * 2; I.push(k - 2, k - 1, k, k - 1, k + 1, k); } }); }
  if (!INK.m) { INK.m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, side: THREE.DoubleSide, uniforms: { tZ: { value: null }, uZ: { value: 0 }, uR: { value: new THREE.Vector2() }, uPx: { value: new THREE.Vector2() }, uN: { value: new THREE.Vector2() } },
    vertexShader: 'attribute vec4 aS, aC; varying vec4 vS, vC; varying float vZ; uniform float uZ; void main() { vS = aS; vC = aC; vZ = position.z * .5 + .5; gl_Position = vec4(position.xy, position.z - (1. - uZ) * .0004, 1.); }',
    fragmentShader: `uniform sampler2D tZ; uniform float uZ; uniform vec2 uR, uPx, uN; varying vec4 vS, vC; varying float vZ;
float far(float z) { return uN.x * uN.y / (uN.y - z * (uN.y - uN.x)); } // how far before the eye, from the depth of the picture
void main() {
  float s = vS.x, t = vS.y, L = vS.z, u = vS.w, e = .75 * uPx.x, R = 3.5 * u, r = 2. * u, d = length(vec2(max(0., max(-s, s - L)), t)), band = .5 * smoothstep(R + e, R - e, d), T = 1. + 11. * u, m = mod(s - .5 + T * .5, T) - T * .5, dt = s < -r || s > L + r ? 0. : smoothstep(r + e, r - e, length(vec2(max(abs(m) - .5, 0.), t)));
  float seen = 1.; if (uZ > .5) { float me = far(vZ), b = .35 + .004 * me; vec2 q = gl_FragCoord.xy / uR; seen = 0.; for (int i = 0; i < 4; i++) { vec2 o = vec2(i < 2 ? -.5 : .5, i == 0 || i == 2 ? -.5 : .5) / vec2(textureSize(tZ, 0)); seen += .25 * step(me - b, far(texture2D(tZ, q + o).x)); } }
  float a = mix(band, 1., dt); gl_FragColor = vec4(mix(vec3(.039, .02, .008), vC.rgb, dt), a * vC.a * seen);
}` }); INK.s = new THREE.Scene(); INK.o = new THREE.Mesh(undefined, INK.m); INK.o.frustumCulled = false; INK.s.add(INK.o); INK.c = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); }
  const g = new THREE.BufferGeometry(), f = (n, l, k) => g.setAttribute(n, new THREE.Float32BufferAttribute(l, k)), post = POST.on && !!POST.rt, U = INK.m.uniforms; f('position', P, 3); f('aS', S, 4); f('aC', C, 4); g.setIndex(I); INK.o.geometry.dispose(); INK.o.geometry = g; r.getDrawingBufferSize(U.uR.value); U.uPx.value.set(w / U.uR.value.x, 1); U.uN.value.set(GFX.cam.near, GFX.cam.far); U.uZ.value = post ? 1 : 0; U.tZ.value = post ? POST.rt.depthTexture : null; INK.m.depthTest = !post;
  const was = r.autoClear; r.autoClear = false; r.setRenderTarget(null); r.render(INK.s, INK.c); r.autoClear = was;
}
function drawOverlay() {
  INK.l = [];
  const w = GFX.w, h = GFX.h, me = G.player; cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.clearRect(0, 0, w, h); cx.lineJoin = 'round'; cx.lineCap = 'round';
  V.newN = 0; if (MN.scr === 'main') return; // the main menu shows the land alone
  // realm names when looking from afar
  const laid = [], cloths = (V.plA || []).map(([r, id]) => { const t = (V.hitA || []).find(h => h[3] === id); return t ? [Math.min(r[0], t[0] - t[2] * .7), r[1] - 16, Math.max(r[2], t[0] + t[2] * .7), Math.max(r[3], r[3] + (t[1] - r[3]) * .55)] : r; }); // where the armies hung their cloths and banners a frame ago
  if (MN.scr === 'pick') V.labels.sort((a, b) => (b.f === pickF) - (a.f === pickF) || b.s - a.s);
  const nu = parseFloat(document.documentElement.style.fontSize) / 10, spot = V.spot || (V.spot = {}), named = {}, men = (V.plA || []).map(([r, id]) => { const t = (V.hitA || []).find(h => h[3] === id); return t ? [Math.min(r[0], t[0] - t[2] * .8), r[1], Math.max(r[2], t[0] + t[2] * .8), Math.max(r[3], t[1] + t[2] * .8)] : r; }); // men: the armies whole, from the cloth to the hoofs; named: the realms whose names are written now
  if (V.dist > 380) for (const L of V.labels) {
    const q = proj(L.x, gAt(L.x, L.y) + 3, L.y); if (!q || q[0] < -100 || q[0] > w + 100 || q[1] < 0 || q[1] > h) continue;
    const nm = fname(L.f).replace(/ Khanate| Realm|Kingdom of |Principality of | Empire| Communities| Sultanate| Utsmiate| Horde| Lands| Remnant/g, '').replace('Shamkhalate of ', ''), px = clamp(L.s * pxPerUnit(L.x, 0, L.y) * 1.44, 14 * Math.max(1, nu), 50 * Math.max(1, nu)), w2 = wide(nm, `400 100px ${TITLE_F}`) * px / 200, b = [q[0] - w2, q[1] - px * .5, q[0] + w2, q[1] + px * .5];
    // it stands in its own land or close beside it, where neither another name, nor an army with its banner, nor the interface is in the way; if there is no such place it waits until he comes nearer
    const over = (b, c) => b[0] < c[2] && b[2] > c[0] && b[1] < c[3] && b[3] > c[1], put = d => [b[0] + d[0], b[1] + d[1], b[2] + d[0], b[3] + d[1]], free = d => { const r = put(d); return !laid.some(c => over(r, c)) && !men.some(c => over(r, c)) && !covered(r, w, h, nu) && (!d[0] && !d[1] || home(r)); }, home = r => { const g = pickPlane((r[0] + r[2]) / 2, (r[1] + r[3]) / 2, 0), p = g ? provAt(g[0], g[1]) : -1; return p < 0 || G.prov[p].o === L.f || G.prov[p].o === 'ind'; }, c = men.find(c => over(b, c)) || laid.find(c => over(b, c));
    const at = [[0, 0]].concat(c ? [[0, c[3] - b[1] + 2], [c[2] - b[0] + 4, 0], [c[0] - b[2] - 4, 0], [0, c[1] - b[3] - 2], [c[2] - b[0] + 4, px], [c[0] - b[2] - 4, px]] : []).map(d => Math.abs(d[0]) <= w2 + 70 * nu && Math.abs(d[1]) <= px + 60 * nu ? d : null), last = at[spot[L.f]]; let n = last && free(last) ? spot[L.f] : at.findIndex(d => d && free(d)); // where it stood a moment ago it stays, or it would hop about while the map moves
    if (n < 0 && L.f === G.player) { // our own name is not lost when the armies of a long game crowd the middle of the realm: it moves farther off, but only onto our own land
      const ours = d => { const r = put(d), g = pickPlane((r[0] + r[2]) / 2, (r[1] + r[3]) / 2, 0), p = g ? provAt(g[0], g[1]) : -1; return p >= 0 && G.prov[p].o === L.f; }, far = [];
      for (let i = -4; i <= 4; i++) for (let j = -6; j <= 6; j++) far.push([i * w2 * .75, j * px]);
      far.sort((a, b) => Math.hypot(a[0], a[1]) - Math.hypot(b[0], b[1]));
      const old = spot.own, d = old && free(old) && ours(old) ? old : far.find(d => free(d) && ours(d));
      if (d) { spot.own = d; n = at.push(d) - 1; }
    }
    if (n < 0) continue; spot[L.f] = n; q[0] += at[n][0]; q[1] += at[n][1]; laid.push(put(at[n])); named[L.f] = nm;
    const step = Math.ceil(Math.log(px / 14) / Math.log(1.15) - 1e-6), big = 14 * Math.pow(1.15, Math.max(0, step)), N = nameImg(nm, big, TITLE_F, '#f4e3c0'), k1 = px / (Math.round(big * 2) / 2); // painted in a few sizes only and drawn a little smaller, or every turn of the wheel would paint all of them again
    if (N) cx.drawImage(N.c, q[0] - N.w * k1 / 2, q[1] - N.h * k1 / 2, N.w * k1, N.h * k1); else { cx.font = `400 ${px}px ${TITLE_F}`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.lineWidth = px * .15; cx.strokeStyle = 'rgba(11,6,3,.45)'; cx.strokeText(nm, q[0], q[1]); cx.fillStyle = '#f4e3c0'; cx.fillText(nm, q[0], q[1]); reqDraw(); }
  }
  // the road the selected army would take; its seal with the number of seasons is put down last, and the names step aside from it
  let seal = null;
  const ar = V.army && G.armies[V.army];
  const line = pts => { const l = pts.filter(Boolean); wayInk(l, '#ffd98c', 1, parseFloat(document.documentElement.style.fontSize) / 10); };
  if (ar && V.path && V.path.cells.length > 1) {
    const pc = V.path.cells, n1 = V.path.n, u = parseFloat(document.documentElement.style.fontSize) / 10, col = V.path.hostile ? '#ff9a6a' : '#ffd98c', foe = V.path.foe && G.armies[V.path.foe] && armySeen(G.armies[V.path.foe]) ? G.armies[V.path.foe] : undefined;
    const c = wayOf(ar, pc.length + ':' + pc[0] + ':' + pc[pc.length - 1], () => pc.map(q => [cellX(q), cellY(q)]), foe), pts = c.map(wayDot); let m = c.length - 1;
    if (n1 < pc.length - 1) { let b = 1e18; const x = cellX(pc[n1]), y = cellY(pc[n1]); c.forEach((q, i) => { const d = (q[0] - x) ** 2 + (q[1] - y) ** 2; if (d < b) { b = d; m = i; } }); } // as far as this season carries it
    const pa = pts.slice(0, m + 1).filter(Boolean), pb = pts.slice(m).filter(Boolean);
    wayInk(pb, col, .5, u); wayInk(pa, col, 1, u); const e = pts[pts.length - 1]; if (e) seal = [e[0] - 17 * u, e[1] - 17 * u, e[0] + 17 * u, e[1] + 17 * u, () => roadEnd(cx, e[0], e[1], V.path.seasons, u)];
  } else if (ar && ar.f === me && ar.dest && !anims[ar.id]) { const d = ar.dest, db = d.army != null && G.armies[d.army], tx = db ? db.x : d.city != null ? W.P[d.city].x : d.x, ty = db ? db.y : d.city != null ? W.P[d.city].y : d.y; if (tx != null && (!db || armySeen(db))) line(wayOf(ar, [r0(ar.x), r0(ar.y), r0(tx), r0(ty), G.turn].join(), () => cellWay(ar, tx, ty), db || null).map(wayDot)); }
  // recruits on the road to their army
  for (const id in G.armies) { const b = G.armies[id], a = b.join && b.f === me && G.armies[b.join]; if (!a || (V.army && V.army !== a.id && V.army !== b.id)) continue; if (!anims[b.id]) line(wayOf(b, [r0(b.x), r0(b.y), r0(a.x), r0(a.y), G.turn].join(), () => cellWay(b, a.x, a.y), a).map(wayDot)); }
  // towns
  V.hitC = []; V.plC = []; V.plV = []; const u = parseFloat(document.documentElement.style.fontSize) / 10, dg = MN.scr ? [] : dangers(), all = V.dist < 330, far2 = Math.pow(V.dist * 1.9 + 160, 2);
  for (let p = 0; p < W.P.length; p++) {
    const old = !provSeen(p) && landKnown(p); if (!old && !provShown(p)) continue; const P = W.P[p], ph = hAt(P.x, P.y), q = proj(P.x, ph, P.y); if (!q || q[0] < -80 || q[0] > w + 80 || q[1] < -60 || q[1] > h + 80) continue;
    const s = G.prov[p], o = landOwner(p), cap = o !== 'ind' && F(o).cap === p, R = (CT.R[p] || 8) * pxPerUnit(P.x, ph, P.y);
    V.hitC.push([q[0], q[1] - R * .2, Math.max(13, R * 1.05), p]);
    if (V.dist < 40 && Math.hypot(P.x - V.tx, P.y - V.tz) > 30 + V.dist * 2) continue; /* with the eye near the ground the names of far towns would crowd along the skyline */
    if (cap && V.dist >= 800) { if (laid.some(c => q[0] > c[0] - 5 && q[0] < c[2] + 5 && q[1] > c[1] - 4 && q[1] < c[3] + 4)) continue; /* it would stand on the letters */ cx.fillStyle = '#e3b765'; cx.strokeStyle = 'rgba(20,14,8,.85)'; cx.lineWidth = 2.5; cx.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 2 : 4.6; cx.lineTo(q[0] + Math.cos(a) * r, q[1] + Math.sin(a) * r); } cx.closePath(); cx.stroke(); cx.fill(); continue; } // from high up a star is enough: the realm's own name is written there
    const thr = !old && s.o === me && dg.find(t => t.p === p); if (cap && named[o] === P.name && p !== V.sel && !thr && (old || !s.siege)) continue; // the realm bears the same name and it is written already
    if (!thr && !(cap ? V.dist < 1500 : all && (P.x - V.tx) * (P.x - V.tx) + (P.y - V.tz) * (P.y - V.tz) < far2)) continue;
    const size = Math.max(15, 23 * u); const w2 = wide(P.name, `400 ${size}px ${TITLE_F}`) / 2, at = [q[0] - w2, 0, q[0] + w2, 0]; let y = q[1] + R * .8 + 13 * u;
    { const o = laid.find(c => at[0] < c[2] && at[2] > c[0] && y - size * .5 < c[3] && y + size * .5 > c[1]); if (o) y = o[3] + size * .5; } // the name of the realm lies there: the town stands under it
    at[1] = y - size * .5; at[3] = y + size * .5; { const c = cloths.find(r => at[0] < r[2] && at[2] > r[0] && at[1] < r[3] && at[3] > r[1]); if (c) { const l = c[0] - at[2] - 4 * u, r = c[2] - at[0] + 4 * u, d = -l < r ? l : r; if (Math.abs(d) < 75 * u) { q[0] += d; at[0] += d; at[2] += d; } else if (p !== V.sel && !thr && !cap) continue; } } // it steps aside from an army's cloth and banner, or is not written
    if (seal && at[0] < seal[2] && at[2] > seal[0] && at[1] < seal[3] && at[3] > seal[1]) { const l = seal[0] - at[2] - 3 * u, r = seal[2] - at[0] + 3 * u, d = -l < r ? l : r; q[0] += d; at[0] += d; at[2] += d; }
    if (at[1] < 46 * u && !MN.scr || p !== V.sel && !thr && covered(at, w, h, u)) continue;
    V.plC.push([plaque(P.name, q[0], y, { u, title: 1, size, col: old ? '#bda983' : atWar(o, me) ? '#ef8f68' : '#ffe6b0', walls: V.dist < 330 && !old ? s.b.fort || 0 : null, on: p === V.sel, mark: thr && (thr.saved ? '#d9a24a' : '#8f1d16'), note: s.siege && !old ? `under siege, ${fallsIn(p)}` : '' }) /* a remembered town: its name only, paler */, p]);
    if (s.q && s.o === me && !old) { cx.fillStyle = '#a9cf83'; cx.beginPath(); cx.arc(V.plC[V.plC.length - 1][0][0] - 7 * u, y, 3.5 * u, 0, 7); cx.fill(); } // something is being built
  }
  // villages
  V.hitV = []; const names = [];
  if (V.dist < 300) { const r2 = Math.pow(V.dist * 1.7 + 60, 2); for (let i = 0; i < W.vill.length; i++) { const v = W.vill[i]; if (!provShown(v.p)) continue; if ((v.x - V.tx) * (v.x - V.tx) + (v.y - V.tz) * (v.y - V.tz) > r2) continue; const vh = hAt(v.x, v.y), q = proj(v.x, vh, v.y); if (!q || q[0] < -30 || q[0] > w + 30 || q[1] < -30 || q[1] > h + 30) continue; const st = G.vill[i], rad = Math.max(9, 2.2 * pxPerUnit(v.x, vh, v.y)); V.hitV.push([q[0], q[1], rad, i]); if (V.dist >= 150 && i !== V.vill) { cx.fillStyle = st.d ? '#ef8f68' : '#f4e3c0'; cx.strokeStyle = 'rgba(20,14,8,.8)'; cx.lineWidth = 1.2; cx.beginPath(); cx.moveTo(q[0], q[1] - rad - 9); cx.lineTo(q[0] + 4, q[1] - rad - 5); cx.lineTo(q[0], q[1] - rad - 1); cx.lineTo(q[0] - 4, q[1] - rad - 5); cx.closePath(); cx.fill(); cx.stroke(); }
    if (V.dist < 150 && V.dist > 15 || i === V.vill) names.push([i, (v.real ? v.name : RES[v.res][0]) + (st.d ? ', burnt' : ''), q[0], q[1] + rad + 9 * u, { u, size: Math.max(14, 16 * u), col: st.d ? '#ef8f68' : i === V.vill ? '#ffe6b0' : '#cdb48a', on: i === V.vill }]); } }
  // armies: a cloth over the banner with the number of men
  V.hitA = []; V.plA = []; const k = AR.k || 1, list = [], far = V.dist > 900 ? 2 : V.dist > 520 ? 1 : 0;
  for (const id in AR.pos) {
    const a = G.armies[id]; if (!a) continue; const [x, gy, y, own] = AR.pos[id], ki = own || k, q = proj(x, gy + 7 * ki, y); if (!q || q[0] < -60 || q[0] > w + 60 || q[1] < -80 || q[1] > h + 60) continue;
    if (V.dist < 40 && Math.hypot(x - V.tx, y - V.tz) > 40 + V.dist * 3) continue; /* nor the cloths of far armies */
    V.hitA.push([q[0], q[1], Math.max(15, 6.2 * ki * pxPerUnit(x, gy, y)), id]); const g = AR.g[id]; if (g) CLV.set(5.5, 3.5, 0).applyMatrix4(g.userData.pivot.matrixWorld); const b = g ? proj(CLV.x, CLV.y, CLV.z) : proj(x, gy + 22 * k, y); if (b && b[1] > 46 * u && b[1] < h && b[0] > 0 && b[0] < w) list.push([id, a, b[0], b[1]]); // the cloth lies on the upper edge of the banner and goes where the banner goes; under the strip at the top there is none, and where the banner has left the screen its cloth leaves with it
  }
  drawCloths(list, far, u);
  // the names of villages come last and give way: to the armies with their banners, to the walls and flags of towns, to other names and to the interface
  const taken = V.plC.map(r => r[0]).concat(V.plA.map(([r, id]) => { const t = V.hitA.find(h => h[3] === id); return t ? [Math.min(r[0], t[0] - t[2] * 1.2), r[1], Math.max(r[2], t[0] + t[2] * 1.2), t[1] + t[2]] : r; }), V.hitC.map(c => [c[0] - c[2] * .85, c[1] - c[2] * .9, c[0] + c[2] * .85, c[1] + c[2] * .5]), seal ? [seal] : []);
  for (const [i, t, x, y, o] of names) { const w2 = wide(t, `500 ${o.size}px ${TEXT_F}`) / 2 + 3, h2 = o.size * .6; if (i !== V.vill && (covered([x - w2, y - h2, x + w2, y + h2], w, h, u) || taken.some(r => x - w2 < r[2] && x + w2 > r[0] && y - h2 < r[3] && y + h2 > r[1]))) continue; const b = plaque(t, x, y, o); taken.push(b); V.plV.push([b, i]); }
  if (seal) seal[4]();
}
// one element for every army in sight; it is moved by transform alone and written anew only when its words change
const CL = { by: {}, box: null }, CLV = new THREE.Vector3();
// the size of a cloth is reckoned from its words, as .k-cloth in ui.css sets them; asking the page would lay it out for every army
function clothBox(name, men, far, u) {
  if (far > 1) return [20 * u, 5 * u]; if (far) { const px = Math.max(16 * u, 14); return [12 * u + wide(men, `600 ${px}px ${TEXT_F}`), 9 * u + px]; }
  const px = Math.max(17 * u, 14); return [Math.max(58 * u, 18 * u + Math.max(wide(men, `600 ${18 * u}px ${TEXT_F}`), name ? wide(name, `400 ${px}px ${TITLE_F}`) : 0)), 39 * u + (name ? px + 2 * u : 0)];
}
function drawCloths(list, far, u) {
  if (!CL.box) { CL.box = document.createElement('div'); CL.box.id = 'cloths'; CL.box.className = 'k'; $('game').insertBefore(CL.box, $('panel')); }
  const me = G.player, seen = {}, laid = []; list.sort((a, b) => (b[0] === V.army) - (a[0] === V.army) || a[3] - b[3]);
  for (const [id, a, x, y0] of list) {
    const on = id === V.army, know = armyKnown(a), name = know && (on || id === V.hovA) && a.gen && G.chars[a.gen] ? G.chars[a.gen].n : '', men = armyMen(a), f = a.f === me ? 'own' : !me || a.f === 'ind' ? 'neu' : atWar(a.f, me) ? 'foe' : allied(a.f, me) || vassalOf(a.f, me) || vassalOf(me, a.f) ? 'ally' : 'neu';
    const key = [f, on, a.f === me && a.mp < 6, far, name, know ? men : Math.round(men / 50) * 50, u].join('|'); let c = CL.by[id]; if (!c) { c = CL.by[id] = { e: document.createElement('div'), key: '', at: '' }; CL.box.appendChild(c.e); }
    if (c.key !== key) { c.key = key; c.e.className = `k-cloth ${f}${on ? ' on' : ''}${a.f === me && a.mp < 6 ? ' spent' : ''}${far ? ' far' + far : ''}`; c.e.innerHTML = far > 1 ? '' : `${name ? `<div class="t">${esc(name)}</div>` : ''}${know ? bigNum(men) : '~' + bigNum(Math.max(50, Math.round(men / 50) * 50))}`; [c.w, c.h] = clothBox(name, far > 1 ? '' : (know ? '' : '~') + bigNum(know ? men : Math.max(50, Math.round(men / 50) * 50)), far, u); }
    seen[id] = 1; if (c.off) { c.off = 0; c.e.style.display = ''; }
  }
  for (const [id, , x0, y0] of list) {
    const c = CL.by[id]; let y = Math.max(y0, 50 * u + c.h); const low = y + 6 * u > innerHeight - 146 * u, x = clamp(x0, c.w / 2 + (y - c.h < 82 * u ? 70 : low ? 146 : 4) * u, innerWidth - c.w / 2 - (y - c.h < 330 * u ? 60 : low ? 130 : 4) * u); /* at the side of the screen it keeps whole and stands beside the flag, the signs, the small map and the seal, not under them: a number cut in two is a wrong number */ for (let n = 0; n < 6; n++) { const o = laid.find(r => Math.abs(r[0] - x) < (r[2] + c.w) / 2 + 2 && y - c.h < r[1] + 6 * u && y > r[1] - r[3] - 6 * u); if (!o) break; y = o[1] + c.h + 8 * u; } // the lower of two gives way downwards
    laid.push([x, y, c.w, c.h]); V.plA.push([[x - c.w / 2, y - c.h, x + c.w / 2, y + 6 * u], id]); const at = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-100%)`; if (c.at !== at) { c.at = at; c.e.style.transform = at; }
  }
  for (const id in CL.by) if (!seen[id]) { const c = CL.by[id]; if (!G.armies[id]) { c.e.remove(); delete CL.by[id]; } else if (!c.off) { c.off = 1; c.e.style.display = 'none'; } }
}
function drawMini() {
  const m = $('mini'); if (!m) return; const x = m.getContext('2d'), w = m.width, h = m.height; x.imageSmoothingEnabled = true; x.drawImage(miniCv, 0, 0, w, h);
  const sx = w / MAP.W, sy = h / MAP.H, me = G.player;
  for (const id in G.armies) { const a = G.armies[id]; if (a.f !== me && !placeSeen(a.x, a.y)) continue; const foe = me && atWar(a.f, me), ax = a.x * sx, ay = a.y * sy; if (a.f !== me && !foe) continue; x.fillStyle = foe ? '#ffe6b0' : '#0b0603'; const r = w * (foe ? .042 : .03), dot = q => { x.beginPath(); if (foe) { x.moveTo(ax, ay - q); x.lineTo(ax + q, ay); x.lineTo(ax, ay + q); x.lineTo(ax - q, ay); } else x.arc(ax, ay, q, 0, 7); x.fill(); }; dot(r); x.fillStyle = foe ? '#8f1d16' : '#ffe6b0'; dot(r * .68); /* ours a light dot, the enemy a lozenge of wax, a little larger */ }
  const c = [[0, 0], [GFX.w, 0], [GFX.w, GFX.h], [0, GFX.h]].map(p => pickPlane(p[0], p[1], 0)); if (c.every(Boolean)) {  x.beginPath(); c.forEach((p, i) => i ? x.lineTo(p[0] * sx, p[1] * sy) : x.moveTo(p[0] * sx, p[1] * sy)); x.closePath(); }
  else {  x.beginPath(); x.rect(V.tx * sx - 8, V.tz * sy - 6, 16, 12); }
  x.strokeStyle = 'rgba(255,230,176,.6)'; x.lineWidth = 4.4; x.stroke(); x.strokeStyle = '#8f1d16'; x.lineWidth = 2.4; x.stroke(); // wax, with a thin light edge: the land of the small map is dark
}
function provAt(x, y) { if (x < 0 || y < 0 || x >= MAP.W || y >= MAP.H) return -1; const id = W.grid[(y | 0) * MAP.W + (x | 0)]; return id >= 0xFFF0 ? -1 : id; }
function armyHit(sx, sy) { const pl = onPlate(V.plA, sx, sy); if (pl !== -1 && G.armies[pl]) return G.armies[pl]; let best = null, bd = 1e9; for (const h of V.hitA || []) { const d = Math.hypot(sx - h[0], sy - h[1]); if (d < h[2] && d < bd) { bd = d; best = h[3]; } } return best ? G.armies[best] : null; }
function villHit(sx, sy) { const pl = onPlate(V.plV, sx, sy); if (pl >= 0) return pl; let best = -1, bd = 1e9; for (const h of V.hitV || []) { const d = Math.hypot(sx - h[0], sy - h[1]); if (d < h[2] && d < bd) { bd = d; best = h[3]; } } return best; }
function cityHit(sx, sy) { if (onPlate(V.plV, sx, sy) >= 0) return -1; const pl = onPlate(V.plC, sx, sy); if (pl >= 0) return pl; let best = -1, bd = 1e9; for (const h of V.hitC || []) { const d = Math.hypot(sx - h[0], sy - h[1]); if (d < h[2] && d < bd) { bd = d; best = h[3]; } } return best; }
A.mode = m => { V.mode = m || 'pol'; mapDirty = true; refresh(); };
