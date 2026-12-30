'use strict';
// ===================== UI =====================
const $ = id => document.getElementById(id);
const V = { tx: 800, tz: 900, dist: 420, yaw: 0, sel: null, army: null, mode: 'pol', labels: [], hov: -1, alist: false, logOpen: true };
const A = {};
let cv, ov, cx, dpr = 1, dirty = false, mapDirty = true, FC = {}, started = false;
const hex = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const r0 = v => Math.round(v);
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const sw = f => `<i class="sw" style="background:${FACTIONS[f][1]}"></i>`;
const fl = f => `${sw(f)}${esc(fname(f))}`;
function reqDraw() { if (!dirty) { dirty = true; requestAnimationFrame(draw); } }
UI.on = true;
UI.hook = (k, v) => { if (k === 'map' || k === 'diplo') { mapDirty = true; reqDraw(); } if (k === 'ach') addAch(v); };
function getAch() { try { return JSON.parse(localStorage.getItem('kh_ach') || '[]'); } catch (e) { return []; } }
function addAch(id) { try { const a = getAch(); if (!a.includes(id)) { a.push(id); localStorage.setItem('kh_ach', JSON.stringify(a)); } } catch (e) { } }

// ---------- map layers ----------
let miniImg, miniCv;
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
  const o = G.prov[i].o, me = G.player, m = V.mode;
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
  const NP = W.P.length, oc = new Uint8Array(NP * 3), ow = G.prov;
  if (V.mode === 'inc') { let mx = 8; for (const p of provsOf(G.player)) { const x = provIncome(p); mx = Math.max(mx, x.tax + x.res + x.trade); } V.incMax = mx; }
  for (let i = 0; i < NP; i++) { const c = provColor(i); oc[i * 3] = c[0]; oc[i * 3 + 1] = c[1]; oc[i * 3 + 2] = c[2]; }
  let sig = V.mode + (V.mode === 'pick' ? pickF : ''); for (let i = 0; i < NP; i++) sig += ow[i].o; if (V.mode === 'dip') sig += Object.keys(G.war).join() + Object.keys(G.ally).join() + Object.keys(G.trade).join(); if (V.mode === 'ord' || V.mode === 'inc') sig += G.turn + '|' + F(G.player).tax + '|' + r0(F(G.player).gold);
  if (sig === V.polSig) { refreshCities(); return; } V.polSig = sig; // armies moving about do not repaint the frontiers
  paintPolitics(oc); TR.uni.uTint.value = V.mode === 'pol' ? 0 : V.mode === 'own' || V.mode === 'dip' ? .5 : V.mode === 'pick' ? .55 : .66;
  if (V.mode === 'pick') { const d2 = TR.polData, g2 = W.grid; for (let i = 0, j = 3; i < g2.length; i++, j += 4) if (g2[i] < 0xFFF0 && ow[g2[i]].o !== pickF && d2[j] === 48) d2[j] = 10; TR.pol.needsUpdate = true; } // only the chosen realm is coloured, the rest stays land
  // minimap: one pixel per pathfinding cell, realm colours
  const d = miniImg.data, cw = MV.cw, ch = MV.ch, g = W.grid, fc = {}; for (const f in FACTIONS) fc[f] = hex(FACTIONS[f][1]);
  for (let cy = 0, c = 0; cy < ch; cy++) for (let cx2 = 0; cx2 < cw; cx2++, c++) {
    const id = g[Math.min(MAP.H - 1, cy * CS + 3) * MAP.W + Math.min(MAP.W - 1, cx2 * CS + 3)], j = c * 4; let col;
    if (id === SEA || id === BSEA || id === LAKE) col = [44, 84, 112]; else if (id === WASTE) col = [140, 128, 100]; else { const q = fc[ow[id].o], b = W.P[id]; col = [q[0] * .82 + 22, q[1] * .82 + 22, q[2] * .82 + 22]; }
    if (!placeSeen(cx2 * CS + 3, cy * CS + 3)) col = id === SEA || id === BSEA || id === LAKE ? [128, 142, 154] : [168, 162, 148]; // the unknown lands
    d[j] = col[0]; d[j + 1] = col[1]; d[j + 2] = col[2]; d[j + 3] = 255;
  }
  miniCv.getContext('2d').putImageData(miniImg, 0, 0);
  // a realm's name lies on its largest unbroken stretch of land
  V.labels = []; const seen = new Uint8Array(NP), big = {}; for (let p = 0; p < NP; p++) { const o = ow[p].o; if (seen[p] || o === 'ind') continue; const q = [p]; seen[p] = 1; const a = { x: 0, y: 0, w: 0, n: 0 }; while (q.length) { const c = q.pop(), P = W.P[c]; a.x += P.x * P.cells; a.y += P.y * P.cells; a.w += P.cells; a.n++; for (const n of P.adj) if (!seen[n] && ow[n].o === o) { seen[n] = 1; q.push(n); } } if (!big[o] || a.w > big[o].w) big[o] = a; }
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
  const dur = clamp(len / (typeof armyPace === 'function' ? armyPace() : 24) * 1000, 700, 6000); anims[id] = { pts, cum, len, t0: performance.now(), dur, ghost }; // slow enough to watch the column step out
  reqDraw(); if (cb) setTimeout(cb, dur + 30);
}
function animPos(an, now) {
  const t = clamp((now - an.t0) / an.dur, 0, 1), d = t * an.len, c = an.cum; let i = 1; while (i < c.length - 1 && c[i] < d) i++;
  const seg = c[i] - c[i - 1] || 1, u = (d - c[i - 1]) / seg, a = an.pts[i - 1], b = an.pts[i], i2 = Math.min(c.length - 1, i + 2), i0 = Math.max(0, i - 2), h = an.pts[i2], l = an.pts[i0];
  return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, t >= 1, Math.atan2(h[0] - l[0], h[1] - l[1])];
}
// ---------- drawing ----------
function draw() {
  dirty = false; if (!G || !GFX.on || (!started && !MN.scr)) return; fogUpdate(performance.now()); /* before anything is painted, or the first picture would show the whole map */ if (mapDirty) { recolor(); mapDirty = false; }
  const ar = V.army && G.armies[V.army], own = ar && ar.f === G.player, can = own && ar.mp >= 6 && !anims[ar.id] && !besiegedInside(ar);
  const key = (can ? ar.id + '|' + ar.mp + '|' + ar.x + '|' + ar.y + '|' + G.turn + '|' + Object.keys(G.war).length : '') + '#' + V.sel + '#' + V.hov;
  if (V.reachKey !== key) { V.reachKey = key; paintReach(can ? reach(ar) : null, V.sel); if (V.hov >= 0 && V.hov !== V.sel && !can) { const d = TR.reachData, cp = MV.cprov; for (let c = 0; c < cp.length; c++) if (cp[c] === V.hov) d[c * 4 + 1] = 255; TR.reach.needsUpdate = true; } }
  if (!can) V.path = null;
  const now = performance.now(); gfxRender(now); drawOverlay(); drawMini();
  for (const k in anims) { reqDraw(); break; }
}
function plaque(text, x, y, o) {
  cx.font = (o.bold ? '600 ' : '') + o.size + 'px Georgia'; const tw = cx.measureText(text).width, w = tw + 14 + (o.star ? 12 : 0), h = o.size + 8, x0 = x - w / 2, y0 = y - h / 2;
  cx.fillStyle = o.bg; cx.beginPath(); cx.roundRect(x0, y0, w, h, 3); cx.fill(); cx.strokeStyle = o.line || 'rgba(214,180,110,.55)'; cx.lineWidth = o.lw || 1; cx.stroke();
  cx.fillStyle = o.col; cx.fillRect(x0, y0, 4, h);
  if (o.star) { cx.fillStyle = '#ffd76a'; cx.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 2.2 : 5; cx.lineTo(x0 + 13 + Math.cos(a) * r, y + Math.sin(a) * r); } cx.fill(); }
  cx.fillStyle = '#f6ecd4'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.fillText(text, x0 + 9 + (o.star ? 12 : 0), y + 1); return [x0, y0, x0 + w, y0 + h];
}
const onPlate = (L, sx, sy) => { for (let i = (L || []).length - 1; i >= 0; i--) { const r = L[i][0]; if (sx >= r[0] && sx <= r[2] && sy >= r[1] && sy <= r[3]) return L[i][1]; } return -1; }; // the name is as good as the place: the plate drawn last lies on top
function drawOverlay() {
  const w = GFX.w, h = GFX.h, me = G.player; cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.clearRect(0, 0, w, h); cx.lineJoin = 'round'; cx.lineCap = 'round';
  if (MN.scr === 'main') return; // the main menu shows the land alone
  // realm names when looking from afar
  const laid = []; if (MN.scr === 'pick') V.labels.sort((a, b) => (b.f === pickF) - (a.f === pickF) || b.s - a.s);
  if (V.dist > 380) for (const L of V.labels) {
    if (!placeSeen(L.x, L.y)) continue;
    const q = proj(L.x, gAt(L.x, L.y) + 3, L.y); if (!q || q[0] < -100 || q[0] > w + 100 || q[1] < 0 || q[1] > h) continue;
    const nm = fname(L.f).replace(/ Khanate| Realm|Kingdom of |Principality of | Empire| Communities| Sultanate| Utsmiate| Horde| Lands| Remnant/g, '').replace('Shamkhalate of ', '').toUpperCase(), fs = clamp(L.s * pxPerUnit(L.x, 0, L.y) * 1.25, 11, 44);
    cx.font = `600 ${fs}px Georgia`; { const w2 = cx.measureText(nm).width / 2, b = [q[0] - w2, q[1] - fs * .55, q[0] + w2, q[1] + fs * .55]; if (laid.some(c => b[0] < c[2] && b[2] > c[0] && b[1] < c[3] && b[3] > c[1])) continue; laid.push(b); } cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.lineWidth = 3; cx.strokeStyle = 'rgba(20,14,8,.5)'; cx.strokeText(nm, q[0], q[1]); cx.fillStyle = 'rgba(255,246,222,.86)'; cx.fillText(nm, q[0], q[1]);
  }
  // the road the selected army would take
  const ar = V.army && G.armies[V.army];
  const line = (pts, col, dash) => { cx.strokeStyle = 'rgba(20,14,8,.55)'; cx.lineWidth = 6; cx.setLineDash(dash || []); cx.beginPath(); let st = false; for (const p of pts) { if (!p) { st = false; continue; } if (!st) { cx.moveTo(p[0], p[1]); st = true; } else cx.lineTo(p[0], p[1]); } cx.stroke(); cx.strokeStyle = col; cx.lineWidth = 3.2; cx.stroke(); cx.setLineDash([]); };
  if (ar && V.path && V.path.cells.length > 1) {
    const pc = V.path.cells, n1 = V.path.n, pa = [], pb = [];
    for (let i = 0; i < pc.length; i++) { const x = cellX(pc[i]), y = cellY(pc[i]), q = proj(x, gAt(x, y) + 1.2, y); if (i <= n1) pa.push(q); if (i >= n1) pb.push(q); }
    if (pb.length > 1) line(pb, V.path.hostile ? 'rgba(255,120,90,.95)' : 'rgba(255,214,110,.95)', [7, 7]); if (pa.length > 1) line(pa, V.path.hostile ? '#ff5a3c' : '#8cf060');
    const e = (pb.length > 1 ? pb : pa).filter(Boolean).pop(); if (e) { cx.fillStyle = V.path.hostile ? '#ff5a3c' : pb.length > 1 ? '#ffd66e' : '#8cf060'; cx.strokeStyle = 'rgba(20,14,8,.7)'; cx.lineWidth = 2; cx.beginPath(); cx.arc(e[0], e[1], 6, 0, 7); cx.fill(); cx.stroke(); }
  } else if (ar && ar.f === me && ar.dest) { const d = ar.dest, db = d.army != null && G.armies[d.army], tx = db ? db.x : d.city != null ? W.P[d.city].x : d.x, ty = db ? db.y : d.city != null ? W.P[d.city].y : d.y, pts = []; if (tx != null) for (let i = 0; i <= 14; i++) { const x = ar.x + (tx - ar.x) * i / 14, y = ar.y + (ty - ar.y) * i / 14; pts.push(proj(x, gAt(x, y) + 1.2, y)); } line(pts, 'rgba(255,214,110,.95)', [7, 7]); }
  // recruits on the road to their army
  for (const id in G.armies) { const b = G.armies[id], a = b.join && b.f === me && G.armies[b.join]; if (!a || (V.army && V.army !== a.id && V.army !== b.id)) continue; const pts = []; for (let i = 0; i <= 10; i++) { const x = b.x + (a.x - b.x) * i / 10, y = b.y + (a.y - b.y) * i / 10; pts.push(proj(x, gAt(x, y) + 1.2, y)); } line(pts, 'rgba(150,215,255,.95)', [3, 7]); }
  // towns
  V.hitC = []; V.plC = []; V.plV = []; const all = V.dist < 330, far2 = Math.pow(V.dist * 1.9 + 160, 2);
  for (let p = 0; p < W.P.length; p++) {
    if (!provShown(p)) continue; const P = W.P[p], ph = hAt(P.x, P.y), q = proj(P.x, ph, P.y); if (!q || q[0] < -80 || q[0] > w + 80 || q[1] < -60 || q[1] > h + 80) continue;
    const s = G.prov[p], cap = s.o !== 'ind' && F(s.o).cap === p, R = (CT.R[p] || 8) * pxPerUnit(P.x, ph, P.y);
    V.hitC.push([q[0], q[1] - R * .2, Math.max(13, R * 1.05), p]);
    if (V.dist < 40 && Math.hypot(P.x - V.tx, P.y - V.tz) > 30 + V.dist * 2) continue; /* with the eye near the ground the names of far towns would crowd along the skyline */
    if (cap && V.dist >= 800) { cx.fillStyle = '#ffd76a'; cx.strokeStyle = 'rgba(20,14,8,.85)'; cx.lineWidth = 2.5; cx.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 2 : 4.6; cx.lineTo(q[0] + Math.cos(a) * r, q[1] + Math.sin(a) * r); } cx.closePath(); cx.stroke(); cx.fill(); continue; } // from high up a star is enough: the realm's own name is written there
    if (!(cap ? V.dist < 1500 : all && (P.x - V.tx) * (P.x - V.tx) + (P.y - V.tz) * (P.y - V.tz) < far2)) continue;
    const big = cap && V.dist < 500;
    V.plC.push([plaque((s.siege ? '⚔ ' : '') + P.name, q[0], q[1] + R * .8 + 13, { size: big ? 13.5 : 11.5, bold: cap, star: cap, col: FACTIONS[s.o][1], bg: s.siege ? 'rgba(120,24,16,.92)' : s.o === me ? 'rgba(86,26,22,.9)' : 'rgba(30,24,18,.84)', line: p === V.sel ? '#ffe27a' : null, lw: p === V.sel ? 2 : 1 }), p]);
    if (s.q && s.o === me) { cx.fillStyle = '#58c878'; cx.beginPath(); cx.arc(q[0], q[1] + R * .8 + 27, 3, 0, 7); cx.fill(); }
  }
  // villages
  V.hitV = [];
  if (V.dist < 300) { const r2 = Math.pow(V.dist * 1.7 + 60, 2); for (let i = 0; i < W.vill.length; i++) { const v = W.vill[i]; if (!provShown(v.p)) continue; if ((v.x - V.tx) * (v.x - V.tx) + (v.y - V.tz) * (v.y - V.tz) > r2) continue; const vh = hAt(v.x, v.y), q = proj(v.x, vh, v.y); if (!q || q[0] < -30 || q[0] > w + 30 || q[1] < -30 || q[1] > h + 30) continue; const st = G.vill[i], rad = Math.max(9, 2.2 * pxPerUnit(v.x, vh, v.y)); V.hitV.push([q[0], q[1], rad, i]); if (V.dist >= 150 && i !== V.vill) { cx.fillStyle = st.d ? '#ff6a3c' : 'rgba(250,240,210,.9)'; cx.strokeStyle = 'rgba(20,14,8,.8)'; cx.lineWidth = 1.2; cx.beginPath(); cx.moveTo(q[0], q[1] - rad - 9); cx.lineTo(q[0] + 4, q[1] - rad - 5); cx.lineTo(q[0], q[1] - rad - 1); cx.lineTo(q[0] - 4, q[1] - rad - 5); cx.closePath(); cx.fill(); cx.stroke(); }
    if (V.dist < 150 && V.dist > 15 || i === V.vill) V.plV.push([plaque((st.d ? '🔥 ' : '') + (v.real ? v.name : RES[v.res][0]), q[0], q[1] + rad + 9, { size: 10, col: FACTIONS[G.prov[v.p].o][1], bg: st.d ? 'rgba(96,30,16,.86)' : 'rgba(30,24,18,.72)', line: i === V.vill ? '#ffe27a' : null, lw: i === V.vill ? 2 : 1 }), i]); } }
  // armies: strength badge by the banner
  V.hitA = []; const k = AR.k || 1;
  for (const id in AR.pos) {
    const a = G.armies[id]; if (!a) continue; const [x, gy, y] = AR.pos[id], q = proj(x, gy + 7 * k, y); if (!q || q[0] < -60 || q[0] > w + 60 || q[1] < -80 || q[1] > h + 60) continue;
    if (V.dist < 40 && Math.hypot(x - V.tx, y - V.tz) > 40 + V.dist * 3) continue; /* nor the badges of far armies */
    const ppu = pxPerUnit(x, gy, y); V.hitA.push([q[0], q[1], Math.max(15, 6.2 * k * ppu), id]);
    const b = proj(x, gy + (AR.g[id] && AR.g[id].userData.cav ? 24.6 : 23) * k, y); if (!b) continue; const own = a.f === me, r = own ? 11 : 9.5;
    cx.globalAlpha = own && a.mp < 6 ? .7 : 1; cx.fillStyle = FACTIONS[a.f][1]; cx.beginPath(); cx.arc(b[0], b[1], r, 0, 7); cx.fill(); cx.lineWidth = id === V.army ? 3 : 1.6; cx.strokeStyle = id === V.army ? '#ffe866' : own ? '#fff' : 'rgba(20,14,8,.9)'; cx.stroke();
    cx.font = `700 ${own ? 12 : 11}px Verdana`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.lineWidth = 2.5; cx.strokeStyle = 'rgba(0,0,0,.75)'; cx.strokeText(a.units.length, b[0], b[1] + .5); cx.fillStyle = '#fff'; cx.fillText(a.units.length, b[0], b[1] + .5); cx.globalAlpha = 1;
    if (me && a.f !== me && atWar(a.f, me)) { cx.fillStyle = '#ff5a3c'; cx.beginPath(); cx.arc(b[0] + r * .8, b[1] - r * .8, 3.5, 0, 7); cx.fill(); }
  }
}
function drawMini() {
  const m = $('mini'); if (!m) return; const x = m.getContext('2d'), w = m.width, h = m.height; x.imageSmoothingEnabled = true; x.drawImage(miniCv, 0, 0, w, h);
  const sx = w / MAP.W, sy = h / MAP.H, me = G.player;
  for (const id in G.armies) { const a = G.armies[id]; if (a.f !== me && !placeSeen(a.x, a.y)) continue; if (a.f === me) { x.fillStyle = '#fff'; x.fillRect(a.x * sx - 1.5, a.y * sy - 1.5, 3, 3); } else if (me && atWar(a.f, me)) { x.fillStyle = '#ff3020'; x.fillRect(a.x * sx - 1, a.y * sy - 1, 2, 2); } }
  const c = [[0, 0], [GFX.w, 0], [GFX.w, GFX.h], [0, GFX.h]].map(p => pickPlane(p[0], p[1], 0)); if (c.every(Boolean)) { x.strokeStyle = '#fff'; x.lineWidth = 1.2; x.beginPath(); c.forEach((p, i) => i ? x.lineTo(p[0] * sx, p[1] * sy) : x.moveTo(p[0] * sx, p[1] * sy)); x.closePath(); x.stroke(); }
  else { x.strokeStyle = '#fff'; x.strokeRect(V.tx * sx - 8, V.tz * sy - 6, 16, 12); }
}
function provAt(x, y) { if (x < 0 || y < 0 || x >= MAP.W || y >= MAP.H) return -1; const id = W.grid[(y | 0) * MAP.W + (x | 0)]; return id >= 0xFFF0 ? -1 : id; }
function armyHit(sx, sy) { let best = null, bd = 1e9; for (const h of V.hitA || []) { const d = Math.hypot(sx - h[0], sy - h[1]); if (d < h[2] && d < bd) { bd = d; best = h[3]; } } return best ? G.armies[best] : null; }
function villHit(sx, sy) { const pl = onPlate(V.plV, sx, sy); if (pl >= 0) return pl; let best = -1, bd = 1e9; for (const h of V.hitV || []) { const d = Math.hypot(sx - h[0], sy - h[1]); if (d < h[2] && d < bd) { bd = d; best = h[3]; } } return best; }
function cityHit(sx, sy) { if (onPlate(V.plV, sx, sy) >= 0) return -1; const pl = onPlate(V.plC, sx, sy); if (pl >= 0) return pl; let best = -1, bd = 1e9; for (const h of V.hitC || []) { const d = Math.hypot(sx - h[0], sy - h[1]); if (d < h[2] && d < bd) { bd = d; best = h[3]; } } return best; }
// the screens of government: [action, label, key, second key, what it is]. F5 cannot be taken from every browser, so the digits do the same.
const STATE_KEYS = [['realm', 'Realm', 'F1', 'Digit1', 'Treasury, taxes and provinces'], ['court', 'Court', 'F2', 'Digit2', 'Family, courtiers, estates and patronage'], ['diplo', 'Diplomacy', 'F3', 'Digit3', 'Other realms, treaties and secret work'], ['tech', 'Knowledge', 'F4', 'Digit4', 'What our scribes study'], ['chron', 'Chronicle', 'F5', 'Digit5', 'Deeds, annals and the ranking of the powers']];
function initInput() {
  let drag = null, moved = false, lastCell = -1;
  const sxy = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  cv.addEventListener('pointerdown', e => { const [sx, sy] = sxy(e), g = pickGround(sx, sy) || pickPlane(sx, sy, 0); drag = { x: e.clientX, y: e.clientY, b: e.button, rot: e.button === 2 || e.shiftKey, yaw: V.yaw, g, gy: g ? gAt(g[0], g[1]) : 0 }; moved = false; cv.setPointerCapture(e.pointerId); });
  cv.addEventListener('pointermove', e => {
    const [sx, sy] = sxy(e), tip = $('tip');
    if (drag) {
      const dx = e.clientX - drag.x, dy = e.clientY - drag.y; if (Math.abs(dx) + Math.abs(dy) > 4) moved = true; if (!moved) return; tip.style.display = 'none';
      if (drag.rot) V.yaw = drag.yaw - dx * .006; else if (drag.g) { const p = pickPlane(sx, sy, drag.gy); if (p) { V.tx += drag.g[0] - p[0]; V.tz += drag.g[1] - p[1]; clampView(); } }
      camUpdate(); reqDraw(); return;
    }
    if (G && MN.scr === 'pick') { const wp = pickGround(sx, sy), p = wp ? provAt(wp[0], wp[1]) : -1, o = p >= 0 ? G.prov[p].o : 'ind', ok = o !== 'ind' && !NONPLAY[o]; cv.style.cursor = ok ? 'pointer' : ''; if (p < 0) { tip.style.display = 'none'; return; } tip.innerHTML = o === 'ind' ? 'A free district' : `<b>${esc(fname(o))}</b><br>${ok ? esc(RULERS[o][0]) : 'Not playable'}`; tip.style.display = 'block'; placeTip(e.clientX, e.clientY); return; }
    if (!G || !started) return; cv.style.cursor = ''; const a = armyHit(sx, sy), hc = a ? -1 : cityHit(sx, sy), wp = pickGround(sx, sy), p = hc >= 0 ? hc : wp ? provAt(wp[0], wp[1]) : -1, me = G.player;
    { const hp = a ? -1 : p; if (hp !== V.hov) { V.hov = hp; reqDraw(); } }
    // preview of the march
    const ar = V.army && G.armies[V.army];
    if (ar && ar.f === me && ar.mp >= 6 && !anims[ar.id] && !besiegedInside(ar) && (wp || hc >= 0 || a)) {
      const tx = a && a.id !== ar.id ? a.x : hc >= 0 ? W.P[hc].x : wp[0], ty = a && a.id !== ar.id ? a.y : hc >= 0 ? W.P[hc].y : wp[1], tc = cellAt(tx, ty);
      if (tc !== lastCell) {
        lastCell = tc; V.path = null; const tp = MV.cprov[tc];
        if (tp !== 0xFFFF && canEnter(me, tp) && !(a && a.id === ar.id)) { const cells = astar(cellAt(ar.x, ar.y), tc, okMask(me), 50000); if (cells) { let cost = 0, n = 0; const cc = MV.ccost, cw = MV.cw; for (let i = 1; i < cells.length; i++) { const c0 = cells[i - 1], c1 = cells[i], dg = (c0 % cw !== c1 % cw) && (((c0 / cw) | 0) !== ((c1 / cw) | 0)); cost += (dg ? CS * 1.414 : CS) * (cc[c0] + cc[c1]) * .5; if (cost <= ar.mp) n = i; } V.path = { cells, n, hostile: !!(a && atWar(a.f, me)) || (hc >= 0 && hostileTo(me, hc)), seasons: Math.max(1, Math.ceil(cost / armyMP(ar))) }; } }
        reqDraw();
      }
    } else if (V.path) { V.path = null; lastCell = -1; reqDraw(); }
    const hv = a || hc >= 0 ? -1 : villHit(sx, sy);
    if (!a && p < 0) { tip.style.display = 'none'; return; }
    tip.style.display = 'block'; tip.style.left = e.clientX + 16 + 'px'; tip.style.top = e.clientY + 16 + 'px';
    if (!a && !provSeen(p)) { tip.innerHTML = '<span class="dim">These lands are unknown to us.</span>'; return; }
    if (a) { const g = a.gen && G.chars[a.gen]; tip.innerHTML = `<b>Army of ${esc(fname(a.f))}</b><br>${a.units.length} units · ${a.units.reduce((t, u) => t + u.men, 0)} men${g ? '<br>' + esc(g.n) + ' (Command ' + cst(g, 'cmd') + ')' : ''}${a.f === me ? '<br>Movement left: ' + r0(a.mp) + (ar && ar.f === me && ar.id !== a.id ? '<br><span class="good">Right-click: the selected army marches here and joins (up to ' + ARMY_MAX + ' units)</span>' : '') : atWar(a.f, me) ? '<br><span class="bad">Enemy</span>' : ''}`; return; }
    if (hv >= 0) { const v = W.vill[hv], st = G.vill[hv]; tip.innerHTML = `<b>${esc(v.name)}</b> · ${fl(G.prov[v.p].o)}<br>${v.real ? VILL_NAME[v.res][0].toUpperCase() + VILL_NAME[v.res].slice(1) : RES[v.res][0]} · level ${st.l}${st.d ? ' · <span class="bad">burnt</span>' : ' · +' + villOut(hv).toFixed(1) + ' gold'}`; return; }
    const s = G.prov[p];
    tip.innerHTML = `<b>${hc >= 0 ? W.P[p].name : 'District of ' + W.P[p].name}</b> · ${fl(s.o)}<br>${TER_NAME[W.P[p].ter]} · ${RES[W.P[p].res][0]} · pop ${r0(s.pop)}k${s.b.fort ? ' · ' + BUILD.fort.n[s.b.fort - 1] : ''}${razedShare(p) ? '<br><span class="bad">Villages burnt</span>' : ''}${s.siege ? '<br><span class="bad">Besieged by ' + esc(fname(s.siege.f)) + '</span>' : ''}${V.path && V.path.seasons > 1 ? '<br><span class="dim">' + V.path.seasons + ' seasons\' march</span>' : ''}${ar && ar.f === me ? '' : '<br><span class="dim">Click: ' + (s.o === me ? 'manage this province' : s.o === 'ind' ? 'look at this district' : 'diplomacy with ' + esc(fname(s.o))) + '</span>'}`;
  });
  cv.addEventListener('pointerleave', () => { $('tip').style.display = 'none'; if (V.hov !== -1) { V.hov = -1; reqDraw(); } });
  cv.addEventListener('pointerup', e => {
    const d = drag; drag = null; if (!d || moved || !G || G.over) return; const [sx, sy] = sxy(e), me = G.player;
    if (!started) { if (MN.scr === 'pick') { const wp = pickGround(sx, sy), p = wp ? provAt(wp[0], wp[1]) : -1, o = p >= 0 ? G.prov[p].o : 'ind'; if (o !== 'ind' && !NONPLAY[o]) A.pick(o); } return; }
    const ha = armyHit(sx, sy), hc = ha ? -1 : cityHit(sx, sy), wp = pickGround(sx, sy), p = hc >= 0 ? hc : wp ? provAt(wp[0], wp[1]) : -1, ar = V.army && G.armies[V.army], own = ar && ar.f === me, right = d.b === 2 || e.ctrlKey;
    V.path = null; lastCell = -1;
    const hv = ha || hc >= 0 ? -1 : villHit(sx, sy);
    if (right) { // orders are given with the right button only (two-finger tap on a trackpad)
      if (!own) return;
      if (ha && ha.id !== ar.id) { order(ar, { army: ha.id }); return; } // onto one of ours: join; onto an enemy: attack
      if (ha) return;
      if (hv >= 0) { order(ar, { x: W.vill[hv].x, y: W.vill[hv].y, vill: hv }); return; }
      if (hc >= 0) { if (hc !== ar.city) order(ar, { city: hc }); return; }
      if (p >= 0 && wp) order(ar, { x: wp[0], y: wp[1] });
      return;
    }
    if (ha && ha.f === me) { V.army = V.army === ha.id ? null : ha.id; V.sel = null; V.vill = null; refresh(); return; }
    if (ha) { V.army = ha.id; V.sel = null; V.vill = null; refresh(); return; }
    if (V.army) { V.army = null; V.reachKey = null; refresh(); return; } // with an army in hand a plain click on the land only lets it go; the next click opens the land
    if (!provSeen(p)) { V.sel = null; V.vill = null; refresh(); toast('These lands are unknown to us.'); return; }
    landClick(p, hv);
  });
  cv.addEventListener('contextmenu', e => e.preventDefault());
  const zoom = (e, nd) => { const [sx, sy] = sxy(e), g0 = pickGround(sx, sy); V.dist = clamp(nd, 9, 1900); camUpdate(); if (g0) { const g1 = pickPlane(sx, sy, gAt(g0[0], g0[1])); if (g1) { V.tx += g0[0] - g1[0]; V.tz += g0[1] - g1[1]; clampView(); } } reqDraw(); };
  cv.addEventListener('wheel', e => { e.preventDefault(); zoom(e, V.dist * Math.exp(e.deltaY * (e.ctrlKey ? .012 : .0022))); }, { passive: false });
  let gz = 1; cv.addEventListener('gesturestart', e => { e.preventDefault(); gz = V.dist; }); cv.addEventListener('gesturechange', e => { e.preventDefault(); zoom(e, gz / e.scale); });
  window.addEventListener('resize', resize);
  window.addEventListener('pagehide', () => { if (started && G && G.player && !G.over && $('busy').style.display !== 'flex' && ($('modal').style.display !== 'flex' || modalCloseable)) save('auto'); }); // a closed tab loses nothing; an event waiting for its answer is kept as it was at the start of the season
  let tipEl = null; const tipOf = tipFrom = e => { const el = e.target.closest && e.target.closest('[data-tip],[data-tipf]'), tip = $('tip'); if (!el) { tipEl = null; if (e.currentTarget !== cv) tip.style.display = 'none'; return; }
    if (el !== tipEl || tip.style.display === 'none') { const tf = el.getAttribute('data-tipf'); tip.innerHTML = tf ? liveTip(tf) : el.getAttribute('data-tip'); tipEl = el; } tip.style.display = 'block'; if (el.classList.contains('man')) { const r = el.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight; tip.style.left = (r.right + 6 + w <= innerWidth - 6 ? r.right + 6 : r.left - w - 6) + 'px'; tip.style.top = clamp(r.top, 6, Math.max(6, innerHeight - h - 6)) + 'px'; } else placeTip(e.clientX, e.clientY); };
  for (const id of ['top', 'dock', 'armyw', 'endw', 'panel', 'modal']) { $(id).addEventListener('mousemove', tipOf); $(id).addEventListener('mouseleave', () => { $('tip').style.display = 'none'; }); }
  const mini = $('mini'), mj = e => { const r = mini.getBoundingClientRect(); centerAt((e.clientX - r.left) / r.width * MAP.W, (e.clientY - r.top) / r.height * MAP.H); };
  mini.addEventListener('pointerdown', e => { mini.setPointerCapture(e.pointerId); mini._d = 1; mj(e); }); mini.addEventListener('pointermove', e => { if (mini._d) mj(e); }); mini.addEventListener('pointerup', () => { mini._d = 0; });
  window.addEventListener('keydown', e => {
    if (!started) { if (e.key === 'Escape') { if ($('modal').style.display === 'flex') closeModal(); else if (MN.scr === 'pick') showMenu('main'); } else if (e.code === 'Enter' && MN.scr === 'pick' && $('modal').style.display !== 'flex' && e.target.tagName !== 'BUTTON') A.start(); return; }
    if (e.key === 'Escape') { // always: back to the plain map
      e.preventDefault(); if (document.activeElement && document.activeElement !== document.body) document.activeElement.blur(); $('tip').style.display = 'none';
      if ($('modal').style.display === 'flex') { if (modalCloseable) { closeModal(); pump(); } return; }
      V.army = null; V.sel = null; V.vill = null; V.join = false; V.path = null; V.reachKey = null; refresh(); return;
    }
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT' || e.target.tagName === 'TEXTAREA') return;
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    // the physical key is read, not the letter: the same keys work on any keyboard layout
    const c = e.code, st8 = STATE_KEYS.find(k => k[2] === c || k[3] === c), open = $('modal').style.display === 'flex';
    if (st8) { e.preventDefault(); if (open && !modalCloseable) return; if (open && modal.kind === st8[0]) { closeModal(); pump(); return; } A[st8[0]](); return; }
    if (open) return;
    const st = V.dist * .14, cs = Math.cos(V.yaw), sn = Math.sin(V.yaw), pan = (r, f) => { V.tx += cs * r - sn * f; V.tz += -sn * r - cs * f; clampView(); reqDraw(); };
    const md = MODES.find(m => m[2] === c);
    if (md) A.mode(md[0]);
    else if (c === 'Enter' || c === 'NumpadEnter') A.endTurn();
    else if (c === 'ArrowLeft') pan(-st, 0); else if (c === 'ArrowRight') pan(st, 0); else if (c === 'ArrowUp') pan(0, st); else if (c === 'ArrowDown') pan(0, -st);
    else if (c === 'Comma' || c === 'BracketLeft') { V.yaw -= .2; reqDraw(); } else if (c === 'Period' || c === 'BracketRight') { V.yaw += .2; reqDraw(); } else if (c === 'KeyN') { V.yaw = 0; reqDraw(); }
    else if (c === 'Equal' || c === 'NumpadAdd') { V.dist = Math.max(9, V.dist / 1.25); reqDraw(); } else if (c === 'Minus' || c === 'NumpadSubtract') { V.dist = Math.min(1900, V.dist * 1.25); reqDraw(); }
    else if (c === 'Space') { const as = armiesOf(G.player).filter(a => a.mp >= 6 && !a.join), i = as.findIndex(a => a.id === V.army), a = as[(i + 1) % as.length]; if (a) A.selArmy(a.id); e.preventDefault(); }
    else if (c === 'Slash' || c === 'KeyH') { A.help(); e.preventDefault(); }
  });
}
// a plain click anywhere on the land: our own province opens its management, a foreign realm its diplomacy, a free district its card; the sea closes what is open
function landClick(p, hv) {
  const me = G.player; if (hv >= 0) p = W.vill[hv].p;
  if (p < 0) { V.sel = null; V.vill = null; refresh(); return; }
  const o = G.prov[p].o; V.vill = hv >= 0 ? hv : null;
  if (o === me || o === 'ind') { V.sel = p; refresh(); if (hv >= 0) setTimeout(() => { const e = document.querySelector('#panel .vrow.on'); if (e) e.scrollIntoView({ block: 'nearest' }); }, 0); return; }
  V.sel = p; refresh(); A.diplo(o, p);
}
let tipFrom = () => { };
// a tip never leaves the screen and never lies under the pointer
function placeTip(x, y) { const t = $('tip'), w = t.offsetWidth, h = t.offsetHeight; t.style.left = (x + 16 + w > innerWidth - 6 ? Math.max(6, x - w - 12) : x + 16) + 'px'; t.style.top = (y + 18 + h > innerHeight - 6 ? Math.max(6, y - h - 12 < 6 ? innerHeight - h - 6 : y - h - 12) : y + 18) + 'px'; }
// tips worked out only when they are looked at: "kind:number"
const unesc = t => t.replace(/&lt;/g, '<').replace(/&quot;/g, '"').replace(/&amp;/g, '&');
function liveTip(k) { const [a, b] = k.split(':'); return a === 'pop' ? unesc(popTip(+b)) : a === 'order' ? unesc(orderTip(+b)) : a === 'income' ? unesc(incomeTip(+b)) : a === 'supply' ? unesc(supplyTip(+b, G.player)) : a === 'char' && typeof charTip === 'function' ? charTip(b) : ''; }
// ---------- orders ----------
function order(a, tgt) {
  const me = G.player; if (a.f !== me) return;
  if (besiegedInside(a)) { toast('This army is shut inside the walls. Sally out to break the siege.'); return; }
  let tb = tgt.army != null ? G.armies[tgt.army] : null;
  if (tb && tb.f === me && (tb.city != null ? tb.city === a.city : Math.hypot(tb.x - a.x, tb.y - a.y) < ZOC)) { // already standing together: join on the spot
    if (!mergeInto(tb, a)) { toast(`That army is full (${ARMY_MAX} units).`); return; }
    if (G.armies[a.id]) toast(`The army is full: ${a.units.length} units stay behind.`); V.army = tb.id; V.reachKey = null; refresh(); return;
  }
  if (tb && tb.city != null) { tgt = { city: tb.city }; tb = null; }
  const tp = tgt.city != null ? tgt.city : tb ? tb.p : provAt(tgt.x, tgt.y); if (tp < 0) return;
  if (tb && tb.f !== me && !atWar(me, tb.f)) { toast('We are not at war with ' + fname(tb.f) + '.'); return; }
  if (!canEnter(me, tp)) { const o = G.prov[tp].o; modal(`<h2>Foreign soil</h2><p>That land belongs to ${fl(o)}, with whom we are at peace. To march in, we must declare war.</p>`, [['Open diplomacy', () => A.diplo(o)], ['Cancel', null]]); return; }
  const hostile = tb ? tb.f !== me : (tgt.city != null && hostileTo(me, tgt.city) && !(G.prov[tgt.city].siege && G.prov[tgt.city].siege.f === me));
  if (hostile) { attackPreview(a, tgt, tb); return; }
  if (tgt.vill != null && !G.vill[tgt.vill].d && atWar(me, G.prov[W.vill[tgt.vill].p].o)) { const v = W.vill[tgt.vill]; modal(`<h2>Plunder ${esc(v.name)}?</h2><p>${fl(G.prov[v.p].o)} · a village in the district of ${W.P[v.p].name}</p><p>The army will march on the village, burn it and carry off what it finds. This ends its movement for the season.</p><p class="dim">If you meant the town, cancel and right-click the town itself.</p>`, [['Plunder', () => doMarch(a, tgt)], ['Cancel', null]]); return; }
  doMarch(a, tgt);
}
function doMarch(a, tgt) {
  a.join = null; // an order of one's own frees recruits from their first errand
  if (a.mp < 6) { a.dest = tgt; toast('No movement left — the army will set out when the season ends.'); refresh(); return; }
  const id = a.id, f = a.f, ghost = { f, units: a.units.slice(), gen: a.gen }, r = marchTo(a, tgt);
  if (r.fail) { toast(r.fail === 'nopath' ? 'No open road there. Armies can only cross our own, friendly or enemy lands.' : 'The army cannot move.'); return; }
  const st = G.armies[id];
  if (st) { if (r.arrived || r.contact || r.merged) st.dest = null; else if (r.blocked) { st.dest = null; toast('An enemy army bars the way.'); } else { st.dest = tgt; toast('Too far for one season — the army will march on when you end the season, unless you give it other orders.'); } }
  if (st && tgt.vill != null && r.arrived && atWar(f, G.prov[W.vill[tgt.vill].p].o)) { sackVillage(tgt.vill, f); st.mp = 0; }
  if (r.merged) { V.army = r.merged; if (st) toast(`The army was full: ${st.units.length} units stay behind.`); }
  V.reachKey = null; refresh(); startAnim(id, r.trail, ghost, () => { if (V.army && !G.armies[V.army]) V.army = null; after(); });
}
const oddsWord = r => r > 2 ? 'overwhelming' : r > 1.35 ? 'favourable' : r > .95 ? 'even' : r > .65 ? 'poor' : 'hopeless';
function attackPreview(a, tgt, tb) {
  const me = G.player; let my = aStr(a), need, head, body;
  if (tb) {
    need = 0; let en = 0; for (const id in G.armies) { const c = G.armies[id]; if (c.city == null && atWar(c.f, me) && Math.hypot(c.x - tb.x, c.y - tb.y) < 26) { need += aStr(c); en += c.units.length; } else if (c !== a && c.city == null && c.f === me && Math.hypot(c.x - tb.x, c.y - tb.y) < 26) my += aStr(c); }
    head = `Attack the army of ${esc(fname(tb.f))}?`; body = `<p>${fl(tb.f)} · ${en} units in the field near ${W.P[tb.p].name} · ${TER_NAME[W.P[tb.p].ter]}</p>`;
  } else {
    const p = tgt.city, s = G.prov[p], P = W.P[p], fort = s.b.fort || 0; for (const b of armiesAt(p)) if (b.f === me) my += aStr(b); need = defStr(p, me);
    let en = 0; for (const b of armiesAt(p)) if (atWar(b.f, me)) en += b.units.length;
    head = `March on ${P.name}?`; body = `<p>${fl(s.o)} · ${TER_NAME[P.ter]}${fort ? ` · <b>${BUILD.fort.n[fort - 1]}</b>` : ' · unwalled'}</p><p>Enemy units in the town: <b>${en}</b>, plus the garrison.</p><p class="dim">${fort ? 'If the enemy stays behind the walls we will lay siege; the place falls in time, or you may order an assault.' : 'There are no walls: beat the defenders and the town is ours.'}</p>`;
  }
  const r = my / Math.max(1, need), odds = oddsWord(r);
  modal(`<h2>${head}</h2>${body}<p>Our strength <b>${r0(my)}</b> against roughly <b>${r0(need)}</b> — the odds look <b class="${r > 1.35 ? 'good' : r > .95 ? '' : 'bad'}">${odds}</b>.</p><p class="dim">If the army cannot reach them this season it will march on when the season ends and attack on arrival, unless you give it other orders.</p>`, [['Attack', () => doMarch(a, tgt)], ['Cancel', null]]);
}
function artImg(key, seed, pic) { // an old master where we have one, otherwise a scene painted from the living land
  if (pic && typeof PICS !== 'undefined' && PICS[pic]) return `<figure class="evpic"><img src="${PICS[pic]}" alt=""><figcaption>${esc(PIC_CAP[pic] || '')}</figcaption></figure>`;
  if (key === 'throne') { const u = courtPic(G.player); if (u) return `<div class="evscene throne" style="background-image:url(${u})"></div>`; key = 'court'; }
  const k0 = 'S' + key + ((seed || 0) % 3) + G.season + G.player; if (CP.cache[k0]) return `<div class="evscene" style="background-image:url(${CP.cache[k0]})"></div>`;
  const id = 'sc' + (artImg.n = (artImg.n || 0) + 1); setTimeout(() => { const e = $(id); if (!e || !started) return; const u = paintScene(key, seed || 0); if (u) { e.style.backgroundImage = `url(${u})`; e.classList.add('in'); } else { const c = courtPic(G.player); if (c) { e.style.backgroundImage = `url(${c})`; e.classList.add('throne'); } else e.remove(); } }, 40); return `<div class="evscene" id="${id}"></div>`; }
A.flav = (id, i, n) => { closeModal(); flavorChoose(id, i, n); mapDirty = true; after(); };
function after() { refresh(); pump(); }
function toast(m) { const t = $('toast'); t.textContent = m; t.style.display = 'block'; clearTimeout(toast.t); toast.t = setTimeout(() => t.style.display = 'none', 3200); }

// ---------- modal ----------
let modalCloseable = true, modalBtns = [];
function modal(html, btns, o) {
  o = Object.assign({ cls: 'firman' }, o); modalBtns = btns || [['Close', null]]; modalCloseable = !o.force;
  const open = $('modal').style.display === 'flex', keep = !o.fresh && open && o.kind && o.kind === modal.kind ? [$('mbody').scrollTop, ...[...$('mbody').querySelectorAll('.scroll')].map(e => e.scrollTop)] : null; modal.kind = o.kind || null;
  $('mbox').className = (o.wide === 2 ? 'wide2' : o.wide ? 'wide' : '') + (o.cls ? ' ' + o.cls : ''); if (o.cls === 'firman') { const v = themeVars(courtStyle(o.style || G.player)); for (const k in v) $('mbox').style.setProperty(k, v[k]); } $('tip').style.display = 'none'; $('mbody').innerHTML = html;
  $('mbtn').innerHTML = modalBtns.map((b, i) => `<button class="${i === 0 && modalBtns.length > 1 || b[3] ? 'pri' : ''}" ${b[2] ? `title="${esc(b[2])}"` : ''} onclick="A.mb(${i})">${b[0]}</button>`).join('');
  $('modal').style.display = 'flex'; $('mbody').scrollTop = keep ? keep[0] : 0; if (keep) [...$('mbody').querySelectorAll('.scroll')].forEach((e, i) => { e.scrollTop = keep[i + 1] || 0; });
}
function closeModal() { $('modal').style.display = 'none'; modal.kind = null; }
A.mb = i => { const f = modalBtns[i][1]; closeModal(); if (f) f(); after(); };
// queue of things the player must see
function pump() {
  if (!G || !started || $('modal').style.display === 'flex') return;
  const now = performance.now(); let wait = 0; for (const k in anims) { const left = anims[k].t0 + anims[k].dur - now; if (left <= 0) delete anims[k]; else wait = Math.max(wait, left); } // a march is over when its time is over, drawn or not
  if (wait) { if (G.reports.length || G.pend.length || G.over) { clearTimeout(pump.t); pump.t = setTimeout(pump, Math.min(wait, 700) + 20); } return; } // wait for the armies to finish marching, then try again
  const small = G.reports.filter(isSmall); if (small.length > 1) { G.reports = G.reports.filter(r => !isSmall(r)); showLosses(small); return; } // towns held only by their watch: one window for all
  if (G.reports.length) { showReport(G.reports.shift()); return; }
  if (G.pend.length) { showPend(G.pend.shift()); return; }
  if (G.over && !G.flags.overShown) { G.flags.overShown = 1; showOver(); }
}
function sideHtml(S, won) {
  const agg = {}; S.b.forEach((u, i) => { const k = u.t + (u.gar ? '*' : ''); const a = agg[k] || (agg[k] = { t: u.t, gar: u.gar, n: 0, b: 0, a: 0 }); a.n++; a.b += u.men; a.a += S.a[i]; });
  const gc = S.gen && (G.chars[S.gid] || Object.values(G.chars).find(c => c.n === S.gen)); return `<div class="side ${won ? 'won' : 'lost'}">${gc ? `<img class="sgen ${S.died ? 'dead' : ''}" src="${portrait(gc)}" alt="">` : ''}<h3>${fl(S.f)}</h3><div>${S.gen ? `${esc(S.gen)} <span class="dim">(Command ${S.cmd})</span>${S.died ? ' <b class="bad">— slain</b>' : ''}` : '<span class="dim">no general</span>'}</div>
  <div class="big">${S.m0} → ${S.m0 - S.lost} men</div><table>${Object.values(agg).map(a => `<tr><td>${a.n}× ${UNITS[a.t].n}${a.gar ? ' <span class="dim">(garrison)</span>' : ''}</td><td>${a.b}</td><td>→ ${a.a}</td></tr>`).join('')}</table></div>`;
}
// why the day went as it did, read back from the report by the weights of the battle itself: each cause with its pull, + for the attacker
function whyWon(R) {
  const me = G.player, us = R.A.f === me ? 1 : -1, ter = W.P[R.p].ter, L = Math.log, C = [], cmd = S => S.gen ? S.cmd : 2, tot = S => Math.max(1, S.b.reduce((t, u) => t + u.men, 0)), share = (S, k) => S.b.reduce((t, u) => t + (UNITS[u.t].c === k ? u.men : 0), 0) / tot(S), arms = S => S.b.reduce((t, u) => t + (UNITS[u.t].f + UNITS[u.t].m + UNITS[u.t].d) * u.men, 0) / tot(S);
  const gn = S => S.gen ? S.cmd : 'no general', own = x => x > 0 === us > 0; // is this cause on our side?
  const add = (v, ours, theirs) => { if (Math.abs(v) > .07) C.push([v, own(v) ? ours : theirs]); }, n = L(R.A.m0 / Math.max(1, R.D.m0)), a = R.A.f === me ? R.A : R.D, b = a === R.A ? R.D : R.A;
  add(n, `we were more, ${a.m0} against ${b.m0}`, `they were more, ${b.m0} against ${a.m0}`);
  if (R.assault && R.wall > 1.05) add(-L(R.wall), `our walls broke the force of the assault (blows on us ${R.wall.toFixed(1)} times weaker)`, `the walls broke the force of our assault (blows on them ${R.wall.toFixed(1)} times weaker)`);
  add(L((1 + cmd(R.A) * .05) / (1 + cmd(R.D) * .05)), `our command was better (${gn(a)} against ${gn(b)})`, `their command was better (${gn(b)} against ${gn(a)})`);
  const td = { m: 1.25, h: 1.12, f: 1.1 }[ter]; if (td) add(-L(td), 'we held the high or wooded ground', 'they held the high or wooded ground');
  const ct = { m: .6, h: .85, f: .7, s: 1.2, p: 1.05, d: 1 }[ter], cf = (S, att) => L(1 - share(S, 'cav') * (1 - ct * (R.assault ? (att ? .35 : .6) : 1))), ca = cf(R.A, 1), cd = cf(R.D, 0), bad = R.assault ? 'horsemen are of little use at a wall' : ct < 1 ? 'horsemen are of little use on such ground' : 'the open ground suited horsemen';
  add(ca - cd, ct > 1 && !R.assault ? `${bad}, and they were a larger part of our force` : `${bad}, and they were a larger part of the enemy`, ct > 1 && !R.assault ? `${bad}, and they were a larger part of the enemy` : `${bad}, and they were a larger part of our force`);
  add(L(arms(R.A) / arms(R.D)), 'our men were better armed', 'their men were better armed');
  C.sort((x, y) => Math.abs(y[0]) - Math.abs(x[0])); const w = R.win === 'A' ? 1 : -1, f = C.filter(c => c[0] * w > 0).slice(0, 3), g = C.filter(c => c[0] * w < 0).slice(0, 2), cap = t => t[0].toUpperCase() + t.slice(1);
  return `<p class="whyw"><b>What decided it.</b> ${f.length ? cap(f.map(c => c[1]).join('; ')) + '.' : 'Courage and luck: on paper it should have gone the other way.'}${g.length ? ` Against that, ${g.map(c => c[1]).join('; ')}.` : ''}</p>`;
}
const isSmall = R => R.D.f === G.player && R.win === 'A' && !R.D.gen && R.D.b.every(u => u.gar);
function showLosses(L) { modal(`${artImg('war', L[0].p)}<h2 class="bad">${L.length} towns fell</h2><p>They had only the town watch on their walls. An army within reach, or stronger walls, would have made the enemy think again.</p><table class="led">${L.map(R => `<tr><td><b>${W.P[R.p].name}</b></td><td>${fl(R.A.f)}</td><td>${R.D.m0} of the watch against ${R.A.m0}</td><td>${G.prov[R.p].o === G.player ? 'ours again' : 'lost'}</td></tr>`).join('')}</table>`, [['Continue', null]], { wide: 1 }); }
function showGates(p) { // a town won by patience deserves its picture
  const P = W.P[p.p], s = G.prov[p.p]; modal(`<div class="evscene" id="brp"></div><h2 class="good">${P.name} ${steppeTown(p.p) ? 'submits' : 'opens its gates'}</h2><p class="dim">${dateStr()} · after ${p.t} season${p.t > 1 ? 's' : ''} of siege</p><p>${steppeTown(p.p) ? `The elders rode out at dawn with kumis and a white felt, and spread it before your horse. The riders${p.f !== 'ind' ? ' of ' + fl(p.f) : ''} have given up their bows, and not a tent was burnt.` : `The elders came out at dawn with bread, salt and the keys on a tray. The garrison${p.f !== 'ind' ? ' of ' + fl(p.f) : ''} has laid down its arms, and not a house was burnt.`}</p><p>${s.pop.toFixed(1)} thousand people are now ours. Order stands at ${r0(s.order)}: a governor and a garrison would settle them sooner.</p>`, [['See the town', () => { A.selProv(p.p); }], ['Continue', null]], { wide: 1 });
  setTimeout(() => { const e = $('brp'), x = e && (CP.cache[facetKey(p.p)] || paintCity(p.p)); if (x) { e.style.backgroundImage = `url(${x})`; e.classList.add('in'); } }, 40);
}
function showReport(R) {
  const me = G.player, iw = (R.win === 'A' ? R.A.f : R.D.f) === me;
  modal(`${R.assault ? `<div class="evscene" id="brp"></div>` : artImg('war', R.p)}<h2 class="${iw ? 'good' : 'bad'}">${iw ? 'Victory' : 'Defeat'}: ${R.assault ? 'the assault on' : 'the battle of'} ${W.P[R.p].name}</h2><p class="dim">${R.date} · ${TER_NAME[W.P[R.p].ter]}${R.assault ? ' · walls ×' + R.wall.toFixed(2) : ''} · ${R.rounds} clash${R.rounds > 1 ? 'es' : ''}</p>
  <div class="sides">${sideHtml(R.A, R.win === 'A')}${sideHtml(R.D, R.win === 'D')}</div>${whyWon(R)}`, [['Continue', null]], { wide: 1 });
  if (R.assault) setTimeout(() => { const e = $('brp'), x = e && (CP.cache[facetKey(R.p)] || paintCity(R.p)); if (x) { e.style.backgroundImage = `url(${x})`; e.classList.add('in'); } }, 40);
}
const optB = (i, t, d) => `<button class="opt flopt" onclick="A.mb(${i})"><b>${t}</b><span>${d}</span></button>`; // the whole box is the button
function showCapital(p) {
  const s = G.prov[p.p], b = Object.keys(s.b).filter(k => s.b[k]).map(k => bName(k, s.b[k], W.P[p.p].rel)), camp = steppeTown(p.p);
  modal(`<div class="evscene" id="brp"></div><h2 class="bad">${W.P[p.p].name}, our capital, is lost</h2><p class="dim">${dateStr()}</p><p>${fl(p.by)} ${p.how === 'siege' ? 'waited until the bread was gone' : 'took it sword in hand'}. The court left by night with the ${camp ? 'white felts' : 'archive'} and what the mules could carry, and sits now in <b>${W.P[p.to].name}</b>.</p>${b.length ? `<p>Left behind: ${esc(b.join(', '))}. A palace, a mint or a great house of prayer must be built anew in the new capital, or the old one won back.</p>` : ''}`, [['See the new capital', () => { A.selProv(p.to); }], ['Continue', null]], { wide: 1 });
  setTimeout(() => { const e = $('brp'), x = e && (CP.cache[facetKey(p.p)] || paintCity(p.p)); if (x) { e.style.backgroundImage = `url(${x})`; e.classList.add('in'); } }, 40);
}
function showCrisis(p) { // nobody of the blood was ready: the player may soften the blow
  const me = G.player, c = G.chars[p.c], g = F(me).gold, n = 60 + nProv(me) * 15, all = v => { for (const q of provsOf(me)) G.prov[q].order = clamp(G.prov[q].order + v, 0, 100); };
  modal(`<div class="evw">${c ? `<figure class="evpic rul"><img src="${portrait(c)}" alt=""></figure>` : artImg('throne', 1)}<div><h2>A disputed succession</h2><p class="dim">${dateStr()}</p><p>${esc(p.x)}</p><p class="wnote">There was no grown heir of the blood. Order has fallen by 20 in every province, and the courtiers trust the new ruler less.</p>${optB(0, `Open the treasury to the elders`, g < n ? `${n} gold are needed.` : `−${n} gold. +12 order everywhere.`).replace('<button', g < n ? '<button disabled' : '<button')}${optB(1, 'Seize the loudest of the doubters', '+7 order everywhere. −10 prestige; the courtiers\' loyalty −8.')}${optB(2, 'Let time prove him', 'Nothing more is lost, nothing is mended.')}</div></div>`,
    [['Pay', () => { if (F(me).gold < n) return; F(me).gold -= n; all(12); plog('The elders have sworn to the new ruler.', 'good'); }, '', 1], ['Seize them', () => { all(7); F(me).pres = Math.max(0, F(me).pres - 10); for (const x of charsOf(me)) if (!x.fam) x.loy = Math.max(0, x.loy - 8); }, '', 1], ['Wait', null, '', 1]], { force: 1, wide: 1, cls: 'firman choice' });
}
const steppeTown = p => peopleOf(p) === 'st' && !(G.prov[p].b.fort > 0);
function showPend(p) {
  const me = G.player;
  if (p.k === 'fl') { const e = FLAVOR.find(x => x.id === p.id); if (!e) return pump(); const g = F(me).gold; modal(`<div class="evw">${artImg(e.img, p.id.length, PIC_FL[p.id])}<div><h2>${esc(p.t)}</h2><p class="dim">${dateStr()}</p><p>${esc(p.x)}</p>${e.o.map((o, i) => { const no = o[3] && g < o[3]; return `<button class="opt flopt" ${no ? 'disabled' : ''} onclick="A.flav('${p.id}',${i},${p.n ? `'${p.n}'` : 'null'})"><b>${esc(o[0])}</b><span>${esc(o[1])}${no ? ' <i class="bad">Not enough gold.</i>' : ''}</span></button>`; }).join('')}${e.o.every(o => o[3] && g < o[3]) ? `<button class="opt flopt" onclick="closeModal();FV.pres(-2);after()"><b>The treasury is empty; let it pass</b><span>−2 prestige.</span></button>` : ''}</div></div>`, [], { force: 1, wide: 1 }); return; }
  if (p.k === 'news') modal(`<div class="evw">${p.c && G.chars[p.c] ? `<figure class="evpic rul"><img src="${portrait(G.chars[p.c])}" alt=""></figure>` : artImg(/^(A Coronation|A New Ruler)$/.test(p.t) ? 'throne' : artKeyFor(p.t), p.t.length, p.id && PIC_EV[p.id])}<div><h2>${esc(p.t)}</h2><p class="dim">${dateStr()}</p><p>${esc(p.x)}</p>${p.war ? `<p class="wnote">${esc(p.war)}</p>` : ''}</div></div>`, [['Continue', null]], { wide: p.c ? 1 : 0 });
  else if (p.k === 'capital') showCapital(p);
  else if (p.k === 'crisis') showCrisis(p);
  else if (p.k === 'gates') showGates(p);
  else if (p.k === 'quest') modal(`${artImg('feast', 1)}<h2>${esc(p.t)}</h2><p class="dim">A deed for the Chronicle</p><p>${esc(p.x)}</p><p class="good"><b>Accomplished.</b> ${esc(p.r)}</p>`, [['Continue', null]]);
  else if (p.k === 'ev') { const e = EVENTS.find(x => x.id === p.id); modal(`<div class="evw">${artImg(e.img || artKeyFor(p.t), p.t.length, PIC_EV[p.id])}<div><h2>${esc(p.t)}</h2><p class="dim">${dateStr()}</p><p>${esc(p.x)}</p>${p.war ? `<p class="wnote">${esc(p.war)}</p>` : ''}<p><b>What is your answer?</b></p>${e.ch.opts.map((o, i) => optB(i, esc(o[0]), esc(o[1]))).join('')}</div></div>`, e.ch.opts.map((o, i) => [o[0], () => evChoose(p.id, i), o[1], 1]), { force: 1, wide: 1, cls: 'firman choice' }); }
  else if (p.k === 'skill') { const c = G.chars[p.c]; if (!c || !c.alive) return pump(); p.opts = p.opts.filter(t => !c.tr.includes(t)); modal(`<h2>${esc(c.n)} has grown in renown</h2><p>Level ${c.lvl}. Choose what he has learned:</p>${p.opts.map((t, i) => optB(i, TRAITS[t].n, TRAITS[t].d)).join('')}${optB(p.opts.length, 'Simply a better commander', '+1 Command')}`, p.opts.map(t => [TRAITS[t].n, () => c.tr.push(t), TRAITS[t].d, 1]).concat([['+1 Command', () => { c.cmd = Math.min(10, c.cmd + 1); }, '', 1]]), { force: 1, cls: 'firman choice' }); }
  else if (p.k === 'peace') { if (!alive(p.from) || !atWar(p.from, me)) return pump(); modal(`<h2>An envoy from ${fl(p.from)}</h2><p>They sue for peace${p.gold ? ` and offer <b>${p.gold} gold</b>` : ''}.</p>`, [['Accept peace', () => { if (p.gold) { F(p.from).gold -= p.gold; F(me).gold += p.gold; } makePeace(me, p.from, 12); }], ['Send him away', null]]); }
  else if (p.k === 'demand') { if (!alive(p.from) || atWar(p.from, me)) return pump(); modal(`<h2>${fl(p.from)} demands your submission</h2><p>"Send your son as hostage and a tenth of your revenue each year — or we come and take all of it."</p>`, [['Refuse — it is war', () => declareWar(p.from, me)], ['Bow the head (become their vassal)', () => setVassal(me, p.from)]], { force: 1 }); }
  else if (p.k === 'offer') { if (!alive(p.from) || atWar(p.from, me) || trading(p.from, me)) return pump(); modal(`<h2>A proposal from ${fl(p.from)}</h2><p>They propose a trade agreement: caravans to pass freely between our lands.</p>`, [['Agree', () => { G.trade[K(me, p.from)] = 1; addRel(me, p.from, 5); }], ['Decline', null]]); }
  else if (p.k === 'call') { if (!alive(p.ally) || !alive(p.foe) || atWar(me, p.foe)) return pump(); modal(`<h2>A call to arms</h2><p>${p.guar ? 'We have sworn to protect' : 'Our ally'} ${fl(p.ally)}${p.guar ? ', and' : ' is at war with'} ${fl(p.foe)}${p.guar ? ' has marched on them. They ask us to keep our word.' : ' and asks us to honour the alliance.'}</p>`, [['Join the war', () => declareWar(me, p.foe, { noCall: 1 })], ['Abandon them', () => { delete G.ally[K(me, p.ally)]; if (G.guar) delete G.guar[me + '>' + p.ally]; addRel(me, p.ally, -30); F(me).pres -= 5; }]], { force: 1 }); }
  else if (p.k === 'spy' || p.k === 'ransom' || p.k === 'asklend') pendSpy(p);
  else if (p.k === 'arrive' || p.k === 'cult' || p.k === 'invite') pendCult(p);
  else if (p.k === 'beysucc' || p.k === 'beydemand') pendBey(p);
  else if (p.k === 'end') showOver(true);
  else pump();
}
function showOver(fin) {
  const me = G.player, sc = score(me), fs = F(me), q = Object.values(fs.q).filter(x => x === 'done').length;
  const rank = sc > 900 ? 'Shadow of God upon the Caucasus' : sc > 600 ? 'A Second Nadir' : sc > 400 ? 'Great Khan' : sc > 250 ? 'Renowned Prince' : sc > 120 ? 'A Survivor' : 'A Footnote';
  const head = G.over === 'lost' ? ['Your house has fallen', 'The last of your lands is gone. Your name will be a line in another man\'s chronicle.'] : G.over === 'pension' ? ['A Pension and a Quiet House', 'You lived out your days comfortably, watched by polite officers. Your country became a province.'] : G.over === 'exodus' ? ['The Great Return', 'Seven months and three thousand versts. Of the hundred and seventy thousand who left the Volga, barely a third reached the Ili. But they reached it.'] : ['1830 — The Age of the Khanates Ends', 'Eighty-two years after the death of Nadir Shah, the map has been redrawn. This is what you made of it.'];
  const R = reigns(), W_ = cultOf(me).works, st = fs.st, cell = (v, t) => `<div><b>${v}</b><span>${t}</span></div>`;
  modal(`${G.over === 'lost' ? artImg('death', 1) : artImg('court', 1)}<h2>${head[0]}</h2><p>${head[1]}</p>
  <div class="finr"><div class="finm"><figure><img src="${realmMap(1)}" alt=""><figcaption>1748</figcaption></figure><figure><img src="${realmMap(0)}" alt=""><figcaption>${G.year}${G.over === 'pension' ? ', a Russian province' : G.over === 'exodus' ? ', the camps are empty' : ''}</figcaption></figure></div><div><div class="frank"><b>${rank}</b><span>${esc(fname(me))}, ${sc} points</span></div><div class="fcell">${cell(nProv(me), G.over === 'pension' ? 'provinces given up' : G.over === 'exodus' ? 'provinces left behind' : 'province' + (nProv(me) === 1 ? '' : 's'))}${cell(vassalsOf(me).length, 'vassals')}${cell(st.wins, 'battles won')}${cell(st.taken || 0, 'towns taken')}${cell(Object.keys(fs.tech).length, 'arts mastered')}${cell(q, 'deeds of the Chronicle')}</div></div></div>
  ${(G.hist || []).length > 2 ? yearCharts() : ''}
  <h3>The house</h3><div class="freign">${R.slice(-9).map((x, i, a) => { const c = G.chars[x.c]; return `<div>${c ? `<img src="${portrait(c)}" alt="">` : ''}<b>${esc(x.n)}</b><span>${x.y || 'before'}–${a[i + 1] ? a[i + 1].y : G.over === 'lost' ? G.year : ''}</span></div>`; }).join('')}</div>
  ${W_.length ? `<h3>What remains</h3><p>${W_.slice(-14).map(w => `${esc(w.n)} by ${esc(w.by)} (${w.y})`).join('; ')}.</p>` : ''}`,
    G.over ? [['Main menu', () => { started = false; showMenu('main'); }]] : [['Keep playing', null], ['Main menu', () => { started = false; showMenu('main'); }]], { force: 1, wide: 1 });
}
// our lands picked out on a small map: as they were in 1748, or as they are
function realmMap(then) { const w = MV.cw, h = MV.ch, c = mkCanvas(w, h), x = c.getContext('2d'), im = x.createImageData(w, h), d = im.data, g = W.grid, me = G.player, c0 = hex(FACTIONS[me][1]), gone = !then && G.over === 'pension' ? [62, 96, 78] : !then && G.over === 'exodus' ? [206, 188, 146] : null, pale = Math.abs(c0[0] - 228) + Math.abs(c0[1] - 214) + Math.abs(c0[2] - 178) < 130, col = gone || (pale ? [160, 52, 38] : c0); for (let y = 0, k = 0; y < h; y++) for (let i = 0; i < w; i++, k += 4) { const id = g[Math.min(MAP.H - 1, y * CS + 3) * MAP.W + Math.min(MAP.W - 1, i * CS + 3)], sea = id === SEA || id === BSEA || id === LAKE, mine = v => v < 0xFFF0 && (then ? W.P[v].o0 : G.prov[v].o) === me, own = mine(id), at = (a, b) => g[clamp((y + b) * CS + 3, 0, MAP.H - 1) * MAP.W + clamp((i + a) * CS + 3, 0, MAP.W - 1)], rim = !sea && !own && (mine(at(1, 0)) || mine(at(-1, 0)) || mine(at(0, 1)) || mine(at(0, -1)) || mine(at(1, 1)) || mine(at(-1, -1)) || mine(at(2, 0)) || mine(at(-2, 0)) || mine(at(0, 2)) || mine(at(0, -2))), q = rim ? [58, 30, 20] : sea ? [142, 168, 178] : own ? col : id === WASTE ? [216, 201, 160] : [228, 214, 178]; d[k] = q[0]; d[k + 1] = q[1]; d[k + 2] = q[2]; d[k + 3] = 255; } x.putImageData(im, 0, 0); return c.toDataURL(); }

// ---------- top bar & panels ----------
function refresh() { if (!G || !started) return; renderTop(); renderHud(); renderPanel(); renderLog(); reqDraw(); }
function renderTop() {
  const me = G.player, fs = F(me), inc = income(me), r = ruler(me), en = enemiesOf(me);
  const row = (l, v, cls) => `<tr class="${cls || ''}"><td>${esc(l)}</td><td style="text-align:right">${v}</td></tr>`, sg = v => (v >= 0 ? '+' : '−') + Math.abs(v).toFixed(1);
  const goldTip = `<b>Treasury, per season</b><table>${row('Taxes', sg(inc.tax))}${row('Villages', sg(inc.res))}${row('Trade (' + partners(me) + ' partners)', sg(inc.trade))}${row('Court revenues', sg(inc.base))}${inc.lost >= .5 ? row('Stolen in the beylerbeyliks', sg(-inc.lost), 'bad') : ''}${inc.kept >= .5 ? row('Left to the beylerbeys', sg(-inc.kept)) : ''}${inc.tribIn ? row('Tribute from vassals', sg(inc.tribIn)) : ''}${inc.tribOut ? row('Tribute to ' + fname(fs.over), sg(-inc.tribOut), 'bad') : ''}${row('Army upkeep', sg(-inc.up), 'bad')}${row('Stipends', sg(-inc.sal), 'bad')}${inc.est ? row('Payments to the estates', sg(-inc.est), 'bad') : ''}${inc.art ? row('Our protégés', sg(-inc.art), 'bad') : ''}${(x => Math.abs(x) >= .1 ? row(x > 0 ? 'Own coin and custom' : 'Hard times', sg(x), x < 0 ? 'bad' : '') : '')(inc.net - (inc.tax + inc.res + inc.trade + inc.base - (inc.lost || 0) - (inc.kept || 0) + (inc.tribIn || 0) - (inc.tribOut || 0) - inc.up - inc.sal - (inc.est || 0) - (inc.art || 0)))}${row('Net', sg(inc.net), 'tot')}</table>`;
  if (!G.est && G.player) estAll(); const kp = knowParts(me), knowTip = `<b>Knowledge, per season</b><table>${kp.map(p => row(p[0], sg(p[1]))).join('')}${row('Total', sg(knowRate(me)), 'tot')}</table>${fs.res ? `Studying <b>${esc(TI(fs.res).n)}</b>${techSpeed(me, fs.res) < 1 ? ` <span class="bad">at ×${techSpeed(me, fs.res)} speed: no source for this foreign art</span>` : ''}` : '<span class="bad">Nothing is being studied.</span>'}`;
  const presTip = '<b>Prestige</b><br>Earned by victories, conquests, new buildings, new arts and the deeds of your Chronicle; a little each year for the size of the realm and the splendour of the court.<br>It steadies the loyalty of your courtiers and counts toward the final reckoning.';
  const ps = provsOf(me), as = armiesOf(me), idle = ps.filter(p => !G.prov[p].q && !G.prov[p].siege && idleCanBuild(p)).length;
  const alerts = (!fs.res ? `<div class="stat alert" onclick="A.tech()" data-tip="${esc('<b>Nothing is being studied.</b><br>The scribes are idle. Click to choose what to learn.')}">${IC.scroll}<b>!</b></div>` : '') + (idle ? `<div class="stat alert soft" onclick="A.realm('prov','idle')" data-tip="${esc('<b>' + idle + ' town' + (idle > 1 ? 's' : '') + ' with nothing in hand</b><br>They could be building. Click to see them.')}">${IC.hammer}<b>${idle}</b></div>` : '');
  $('top').innerHTML = `<div class="who" onclick="A.realm()" data-tip="${esc('<b>' + fname(me) + '</b><br>' + (r ? r.n + ', ' + titleOf(me) : '') + (fs.over ? '<br>Vassal of ' + fname(fs.over) : '') + natHtml(me))}"><img class="tflag" src="${flagURL(me)}"><div><b>${esc(fname(me).length > 21 ? fname(me).replace(/^(United Kingdom|Kingdom|Principality|Shamkhalate|Grand Principality) of /, "") : fname(me))}</b><span class="dim">${r ? esc(r.n) : ''}${fs.over ? ' · vassal of ' + esc(fname(fs.over)) : ''}</span></div></div>
  <div class="stat" data-tip="${esc(goldTip)}" onclick="A.realm('fin')">${IC.coin}<b>${r0(fs.gold)}</b><span class="${inc.net >= 0 ? 'good' : 'bad'}">${inc.net >= 0 ? '+' : ''}${r0(inc.net)}</span></div>
  <div class="stat" data-tip="${esc(knowTip)}" onclick="A.tech()">${IC.scroll}<b>+${knowRate(me).toFixed(1)}</b>${fs.res ? `<span class="dim">${r0((fs.tp[fs.res] || 0) / TI(fs.res).cost * 100)}%</span>` : ''}</div>
  <div class="stat" data-tip="${esc(presTip)}">${IC.crown}<b>${r0(fs.pres)}</b></div>
  ${en.length ? `<div class="stat war" data-tip="${esc('<b>At war with</b><br>' + en.map(e => fname(e) + (G.swar[K(me, e)] > G.turn ? ' — until the treaty of ' + (1748 + (G.swar[K(me, e)] >> 2)) : '')).join('<br>'))}" onclick="A.diplo('${en[0]}')">${IC.swords}${en.slice(0, 4).map(e => `<img class="mflag" src="${flagURL(e)}">`).join('')}${en.length > 4 ? '<b>+' + (en.length - 4) + '</b>' : ''}</div>` : ''}${alerts}
  <div class="tnav">${STATE_KEYS.map(k => `<button onclick="A.${k[0]}()" data-tip="${esc('<b>' + k[1] + '</b> — ' + k[4] + '<br><span class=dim>Key ' + k[2] + ' or ' + k[3].slice(5) + '</span>')}"><span>${k[1]}</span><kbd>${k[2]}</kbd></button>`).join('')}</div>
  <div class="sp"></div>
  <div class="tarm ${V.alist ? 'on' : ''}" onclick="A.alist()" data-tip="${esc('<b>Our armies</b><br>Click for the list. Space selects the next army that can still march.')}">${IC.banner}<b>${as.filter(a => !a.join).length}</b><span class="dim">${as.filter(a => a.mp >= 6 && !a.join).length} can march</span></div>
  <button class="tsys" onclick="A.menu()" data-tip="Save, load, graphics">Menu</button><button class="tsys q" onclick="A.help()" data-tip="How to play (H)">?</button>
  ${V.alist ? `<div id="alist">${as.length ? as.map(a => { const g = a.gen && G.chars[a.gen], men = a.units.reduce((t, u) => t + u.men, 0); return `<div class="arow ${a.id === V.army ? 'on' : ''} ${a.mp >= 6 ? '' : 'spent'}" onclick="A.selArmy('${a.id}')"><b>${a.units.length}</b><span>${a.city != null ? 'in ' : 'near '}${W.P[a.p].name}<br><span class="dim">${a.join ? 'recruits on their way' : g ? esc(g.n) : 'no general'} · ${men} men${a.dest ? ' · marching' : ''}</span></span><i style="width:${clamp(a.mp / Math.max(1, armyMP(a)) * 100, 0, 100)}%"></i></div>`; }).join('') : '<div class="dim" style="padding:8px">We have no army in the field.</div>'}</div>` : ''}`;
  const nv = document.querySelector('#top .tnav'); $('top').className = ''; if (nv && (nv.scrollWidth > nv.clientWidth + 1 || $('top').scrollWidth > innerWidth + 1)) $('top').className = 'tight'; // many wars take room: the hints of keys give way first
}
A.alist = () => { V.alist = !V.alist; renderTop(); };
function idleCanBuild(p) { for (const b in BUILD) if (!canBuild(p, b)) return true; return false; }
// small drawn signs instead of pictures from the keyboard: they take the colour of the text around them
const IC = (() => { const w = d => `<svg class="ic" viewBox="0 0 20 20" aria-hidden="true">${d}</svg>`; return {
  coin: w('<circle cx="10" cy="10" r="7.2" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="10" cy="10" r="4" fill="none" stroke="currentColor" stroke-width="1"/><path d="M10 7.2v5.6M8.4 8.6h3.2M8.4 11.4h3.2" stroke="currentColor" stroke-width="1" fill="none"/>'),
  scroll: w('<path d="M5 3.5h9.5a2 2 0 0 1 2 2v0a2 2 0 0 1-2 2H14v7a2 2 0 0 1-2 2H4.5a2 2 0 0 1-2-2v0a2 2 0 0 1 2-2H5z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M7.5 7h4M7.5 9.6h4M7.5 12.2h2.6" stroke="currentColor" stroke-width="1.1"/>'),
  crown: w('<path d="M3 15.5h14M3.6 13.2 2.6 6l4.2 3.4L10 4l3.2 5.4L17.4 6l-1 7.2z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>'),
  swords: w('<path d="M3 3l9.5 9.5M17 3 7.5 12.5M11.2 14.4l3.2-3.2M5.6 11.2l3.2 3.2M13.6 13.6 17 17M6.4 13.6 3 17" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>'),
  hammer: w('<path d="M4 16.5 11 9.5M9.2 4.2l6.6 6.6 1.8-1.8-2-2 .8-.8-2.6-2.6-.8.8-2-2z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>'),
  banner: w('<path d="M5 2.5v15M5 3.5h10.5l-2.6 3.4 2.6 3.4H5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/>'),
  people: w('<circle cx="7" cy="6.5" r="2.6" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M2.5 16.5c.4-3.4 2.2-5 4.5-5s4.1 1.6 4.5 5M13 4.2a2.4 2.4 0 0 1 0 4.6M14.4 11.8c1.8.5 2.8 2 3.1 4.7" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>'),
  order: w('<path d="M10 2.5 16.5 5v4.6c0 4-2.6 6.6-6.5 8-3.9-1.4-6.5-4-6.5-8V5z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="m7 10 2.2 2.2L13.2 8" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>'),
  cmd: w('<path d="M15.8 2.6c.6 5.6-3 10.2-8.6 12.4l-1.1-1.5C10.7 11.300 14 7.600 15.8 2.600zM4.200 12.200l4 4.400M5.600 14.600 3 17.400" fill="none" stroke="currentColor" stroke-width="1.500" stroke-linejoin="round" stroke-linecap="round"/>'),
  adm: w('<path d="M10 3v13.500M6.500 16.800h7M3.600 5.600h12.800M3.600 5.600 1.500 11h4.200zM16.400 5.600 14.300 11h4.200z" fill="none" stroke="currentColor" stroke-width="1.400" stroke-linejoin="round" stroke-linecap="round"/><path d="M1.500 11a2.100 2.100 0 0 0 4.200 0zM14.300 11a2.100 2.100 0 0 0 4.200 0z" fill="currentColor"/>'),
  cun: w('<circle cx="6" cy="6.500" r="3.400" fill="none" stroke="currentColor" stroke-width="1.500"/><path d="m8.500 9 7.800 7.800M13 13.500l1.900-1.900M15 15.500l1.700-1.700" fill="none" stroke="currentColor" stroke-width="1.500" stroke-linecap="round"/>'),
  close: w('<path d="M5 5l10 10M15 5 5 15" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'),
}; })();
function flagURL(f) { return TX['fu_' + f] || (TX['fu_' + f] = flagCanvas(f).toDataURL()); }
function charLine(c) { return `<b>${esc(c.n)}</b> <span class="dim">${age(c)}y</span> · ⚔${cst(c, 'cmd')} ⚖${cst(c, 'adm')} 🗝${cst(c, 'cun')}`; }
// a character's page: the large portrait, what he is, what he does
A.char = (id, back) => {
  const c = G.chars[id]; if (!c) return; const me = G.player, f = c.f, mine = f === me, fs = F(f), a = age(c), kid = a < 16;
  const post = c.role === 'ruler' ? titleOf(f) + ' of ' + landName(f) : c.id === fs.heir ? 'Heir of ' + fname(f) : c.fam ? 'Of the ruling house of ' + fname(f) : 'In the service of ' + fname(f);
  const job = c.mis ? 'Away on a secret mission' : c.army && G.armies[c.army] ? 'Leads the army at ' + W.P[G.armies[c.army].p].name : c.gov != null ? 'Governs ' + W.P[c.gov].name : c.bey && beyById(c.bey) ? 'Beylerbey of ' + beyById(c.bey).n : kid ? 'A child at court' : c.role === 'ruler' ? 'Rules from ' + (fs.cap >= 0 ? W.P[fs.cap].name : 'the saddle') : 'At court, without a post';
  modal(`<div class="cpage"><img class="cbig" src="${portrait(c)}" alt=""><div><h2>${esc(c.n)}</h2><p><img class="dflag" src="${flagURL(f)}" alt="" style="float:right;margin-left:8px"><b>${esc(post)}</b><br><span class="dim">${a} years old · born ${c.born}${c.lvl > 1 ? ' · renown ' + c.lvl : ''}${mine && !c.fam && c.role !== 'ruler' ? ' · loyalty ' + r0(c.loy) : ''}</span><br>${esc(job)}</p>
  ${mine ? charTip(c.id).replace(/<b class="tn">.*?<\/b><div class="dim">.*?<\/div>/, '') : `<div class="ctip">${['cmd', 'adm', 'cun'].map(k => `<div class="tl"><b>${ABIL[k][0]}</b><span>${cst(c, k)} of 10</span></div>`).join('')}${c.tr.map(t => `<div class="tl"><b>${TRAITS[t].n}</b><span>${esc(TRAITS[t].d)}</span></div>`).join('')}</div>`}</div></div>`,
  back === 'court' ? [['Back to the court', () => A.court()], ['Close', null]] : back === 'diplo' ? [['Back', () => A.diplo(f)], ['Close', null]] : [['Close', null]], { wide: 1, kind: 'char' });
};
function traitTags(c) { return c.tr.map(t => `<span class="tag" title="${esc(TRAITS[t].d)}">${TRAITS[t].n}</span>`).join(''); }
function freeChars(me) { return charsOf(me).filter(c => age(c) >= 16 && !c.mis && !c.bey); } // a sitting beylerbey is not moved about like a clerk: he must be dismissed first
function renderHud() {
  const me = G.player, ar = V.army && G.armies[V.army]; if (V.army && !ar) V.army = null;
  const lg = modeLegend();
  $('modes').innerHTML = MODES.map(m => `<button class="${V.mode === m[0] ? 'on' : ''}" onclick="A.mode('${m[0]}')" data-tip="${esc('<b>' + m[1] + '</b> — ' + m[4] + '<br><span class=dim>Key ' + m[3] + '</span>')}"><kbd>${m[3]}</kbd>${m[1]}</button>`).join('') + (lg ? `<div class="legend">${lg}</div>` : '');
  $('endw').innerHTML = `<button class="pri endb" onclick="A.endTurn()" data-tip="${esc('<b>End the season</b><br>Armies with standing orders march on, towns build, the year turns.<br><span class=dim>Key Enter</span>')}"><span class="season s${G.season}">${['❀', '☀', '❦', '❄'][G.season]}</span><span><b>${SEASONS[G.season]} ${G.year}</b><br>End season ▸</span></button>`;
  const w = $('armyw'); if (ar) { w.style.display = 'flex'; const v = themeVars(courtStyle(ar.f)); for (const k in v) w.style.setProperty(k, v[k]); const sc = w.dataset.a === ar.id && w.querySelector('.awbody') ? w.querySelector('.awbody').scrollTop : 0; w.dataset.a = ar.id; w.innerHTML = armyWin(ar); if (sc) w.querySelector('.awbody').scrollTop = sc; } else w.style.display = 'none';
  $('game').classList.toggle('witharmy', !!ar);
}
A.desel = () => { V.army = null; V.sel = null; V.vill = null; V.path = null; V.reachKey = null; refresh(); };
function renderPanel() {
  const me = G.player, el = $('panel'), ar = V.army && G.armies[V.army];
  if (V.sel != null && !ar) { const st = el.dataset.p === String(V.sel) ? el.scrollTop : 0; el.style.display = 'block'; el.dataset.p = V.sel; el.innerHTML = `<button class="xbtn" onclick="A.desel()" data-tip="Close (Esc)">${IC.close}</button>` + provHtml(V.sel); el.scrollTop = st; } else { el.style.display = 'none'; el.dataset.p = ''; }
  $('game').classList.toggle('withpanel', el.style.display === 'block');
}
function tipTable(title, parts, total, note) { const sg = v => (v >= 0 ? '+' : '−') + (Math.abs(v) % 1 ? Math.abs(v).toFixed(1) : Math.abs(v)); return `<b>${title}</b><table>${parts.map(x => `<tr class="${x[1] < 0 ? 'bad' : ''}"><td>${esc(x[0])}</td><td style="text-align:right">${sg(x[1])}</td></tr>`).join('')}${total != null ? `<tr class="tot"><td>Heading for</td><td style="text-align:right">${total}</td></tr>` : ''}</table>${note || ''}`; }
function orderTip(p) { const s = G.prov[p], t = orderTarget(p); return esc(tipTable('Public order: ' + r0(s.order), orderParts(p), r0(t), `Order moves a third of the way toward this each season. Below 50 income falls, below 30 it halves, below 22 the town may rise in revolt.`)); }
function popTip(p) { const s = G.prov[p], g = growthInfo(p), sl = slots(p), cap = G.prov[p].o !== 'ind' && F(G.prov[p].o).cap === p; return esc(`<b>Population ${s.pop.toFixed(1)}k</b><br>${g.rate ? 'Growing ' + (g.rate * 100).toFixed(2) + '% a season (+' + (s.pop * g.rate * 4).toFixed(2) + 'k a year)' + (() => { const gp = growthParts(p); return '<table>' + gp.add.map(x => `<tr><td>${x[0]}</td><td style="text-align:right">${x[1] >= 0 ? '+' : '−'}${Math.abs(x[1]).toFixed(2)}%</td></tr>`).join('') + gp.mul.map(x => `<tr><td>${x[0]}</td><td style="text-align:right">×${(1 + x[1]).toFixed(2)}</td></tr>`).join('') + '</table>'; })() : '<span class="bad">' + g.why + '</span>'}<br><b>Ceiling ${g.cap.toFixed(1)}k</b> = ${W.P[p].pop0.toFixed(1)}k at the start ×<table>${popCapParts(p).map(x => `<tr><td>${x[0]}</td><td style="text-align:right">${x[1].toFixed(2)}</td></tr>`).join('')}</table>Building slots: ${sl} of 10 — 3, one more for every 7k people${cap ? ', +2 for the capital' : ''}.${sl < 10 ? (g.next <= g.cap ? ' Next slot at ' + g.next + 'k.' : ' <span class="bad">The next slot needs ' + g.next + 'k, above the ceiling: build irrigation.</span>') : ''}`); }
function incomeTip(p) { const s = G.prov[p], P = W.P[p], f = s.o, fs = F(f), g = govOf(p), r = ruler(f), i = provIncome(p), rows = []; const ord = s.order < 30 ? .5 : s.order < 50 ? .8 : 1, cc = fs.cap >= 0 ? (G.prov[fs.cap].b.court || 0) : 0, pc = v => (v >= 0 ? '+' : '−') + Math.abs(Math.round(v * 100)) + '%';
  rows.push(`Tax ${i.tax.toFixed(1)}: ${s.pop.toFixed(1)}k people × ${taxName(fs.tax).toLowerCase()} rate (${Math.round(fs.tax)}%)`); if (s.b.farm) rows.push('&nbsp; irrigation ' + pc(.08 * s.b.farm)); if (fs.tech.survey) rows.push('&nbsp; Land Survey +12%'); if (fs.tech.taxcode) rows.push('&nbsp; Codified Taxation +8%'); if (advLvl(f, 'a_land')) rows.push('&nbsp; Husbandry ' + pc(advLvl(f, 'a_land') * .03)); if (cc) rows.push('&nbsp; court ' + pc(cc * .04)); if (g) rows.push('&nbsp; governor ' + pc(cst(g, 'adm') * .04 + ctr(g, 'taxg'))); if (r) rows.push('&nbsp; ruler ' + pc(cst(r, 'adm') * .015));
  rows.push(`Villages ${i.res.toFixed(1)}: ${P.vill.filter(v => !G.vill[v].d).length} of ${P.vill.length} working${s.b.works ? ', workshops ' + pc(.3 * s.b.works) : ''}`);
  rows.push(`Trade ${i.trade.toFixed(1)}: ${s.b.market ? 'market level ' + s.b.market + ', ' + partners(f) + ' trade partners' : 'no market'}${s.b.port ? ', port' : ''}`);
  if (ord < 1) rows.push(`<span class="bad">Low order: all income ${pc(ord - 1)}</span>`); if (s.siege) rows.push('<span class="bad">Under siege: −70%</span>'); const rz = razedShare(p); if (rz) rows.push(`<span class="bad">Burnt villages: ${pc(-.2 * rz)}</span>`);
  if (provCor(p) > .005) rows.push(`<span class="bad">Stolen on the way: ${pc(-provCor(p))}</span>`);
  return esc('<b>Income of ' + P.name + '</b><br>' + rows.join('<br>')); }
function supplyTip(p, f, free) { const s = G.prov[p], P = W.P[p], own = s.o === f, n = unitsIn(p, f), sup = supplyOf(p, f), rows = [['Base', '6'], ['Population ' + s.pop.toFixed(1) + 'k', '+' + (s.pop / 2).toFixed(1)]]; if (s.b.farm) rows.push([BUILD.farm.n[s.b.farm - 1], '+' + s.b.farm * 2]); rows.push([own ? 'Our own land' : 'Foreign land', own ? '×1.6' : '×0.8']); if (G.season === 3 && P.ter === 'm' && !own) rows.push(['Winter in foreign mountains', '×0.5']);
  return esc(`<b>Supply in the district of ${P.name}</b><table>${rows.map(r => `<tr><td>${r[0]}</td><td style="text-align:right">${r[1]}</td></tr>`).join('')}<tr class="tot"><td>Units the land can feed</td><td style="text-align:right">${sup}</td></tr><tr><td>Our units here (all armies)</td><td style="text-align:right">${n}</td></tr></table>${free ? 'The general is a Quartermaster: his army never starves.' : n > sup ? '<span class="bad">Every unit loses 6% of its men each season.</span> Split the host between districts, move to a richer one, or build irrigation.' : 'Beyond this number every unit loses 6% of its men each season.'}`); }
function bName(b, lvl, rel) { const r = rel === 'ar' ? 'ch' : rel; return b === 'faith' ? (FAITH_NAMES[r] || FAITH_NAMES.sh)[lvl - 1] : b === 'school' ? (SCHOOL_NAMES[r] || SCHOOL_NAMES.sh)[lvl - 1] : BUILD[b].n[lvl - 1]; }
function renderLog() { const n = G.notes.length, el = $('log'); el.className = V.logOpen ? '' : 'shut'; el.innerHTML = `<div class="lhead" onclick="V.logOpen=!V.logOpen;renderLog()"><span>This season${n ? ' · ' + n : ''}</span><span>${V.logOpen ? '▾' : '▸'}</span></div>` + (V.logOpen ? `<div class="lbody">${G.notes.slice(-40).reverse().sort((a, b) => newsRank(a) - newsRank(b)).map(x => `<div class="${x.c}${x.a || x.p != null ? ' go' : ''}"${x.a ? ` onclick="A.selArmy('${x.a}')"` : x.p != null ? ` onclick="A.selProv(${x.p})"` : ''}>${x.m}</div>`).join('') || '<div class="dim">All is quiet in our lands.</div>'}${worldNews()}</div>` : ''); const b = el.querySelector('.lbody'); if (b) b.scrollTop = 0; }
// in a quiet season the caravans still bring word of the neighbours
function worldNews() {
  if (!G.player || !alive(G.player)) return ''; const my = fname(G.player), N = new Set(neighborsOf(G.player)); for (const f of [...N]) if (f !== 'ind') for (const g of neighborsOf(f)) N.add(g); N.delete('ind'); N.delete(G.player);
  const nm = [...N].map(fname), seen = new Set(G.notes.map(x => x.m)), L = G.log.filter(l => l.t >= G.turn - 1 && l.c === 'war' && !l.m.includes(my) && !seen.has(l.m) && nm.some(n => l.m.includes(n)) && !/^We |^Our | ours|to us/.test(l.m)), top = L.filter(l => /declares war|has taken/.test(l.m)).concat(L.filter(l => !/declares war|has taken/.test(l.m))).slice(0, Math.max(0, 4 - G.notes.length));
  return top.length ? `<div class="lsub">Word from the roads</div>` + top.map(l => `<div class="dim">${l.m}</div>`).join('') : '';
}
const newsRank = x => /We have lost|captured and put to death|has declared war on us/.test(x.m) ? 0 : x.c === 'bad' || x.c === 'war' ? 1 : 2; // losses first, then the other bad news, the rest after them; the newest on top

// ---------- actions ----------
A.selArmy = id => { const a = G.armies[id]; if (!a) return; closeModal(); V.army = id; V.sel = null; V.vill = null; V.alist = false; V.reachKey = null; centerAt(a.x, a.y); refresh(); };
A.selVill = i => { V.vill = i; V.army = null; V.sel = W.vill[i].p; centerAt(W.vill[i].x, W.vill[i].y); refresh(); };
A.selProv = p => { closeModal(); if (!provSeen(p)) { V.vill = V.sel = V.army = null; center(p); refresh(); toast('These lands are unknown to us.'); return; } V.vill = null; V.sel = p; V.army = null; center(p); refresh(); };
A.demolish = (p, b) => { const P = W.P[p], s = G.prov[p]; modal(`<h2>Pull down the ${bName(b, s.b[b], P.rel)}?</h2><p>The whole building in ${P.name} is demolished, at every level, and its slot becomes free. ${demolishRefund(p, b)} gold is recovered from the materials.</p><p class="dim">${esc(BUILD[b].d)}</p>`, [['Demolish', () => { demolish(p, b); mapDirty = true; }], ['Keep it', null]]); };
A.setGen = (id, c) => { if (c) setGeneral(G.chars[c], G.armies[id]); refresh(); };
A.stance = (id, v) => { G.armies[id].st = +v; };
A.assault = p => { // the same count of strength as before a march, and a question before men are sent up the ladders
  const me = G.player, s = G.prov[p], my = armiesAt(p).filter(b => b.f === me).reduce((t, b) => t + aStr(b), 0), need = defStr(p, me), r = my / Math.max(1, need), left = Math.max(1, siegeNeed(p) - s.siege.t);
  modal(`<h2>Storm ${W.P[p].name}?</h2><p>${s.b.fort ? '<b>' + BUILD.fort.n[s.b.fort - 1] + '</b> · ' : ''}Our strength <b>${r0(my)}</b> against roughly <b>${r0(need)}</b> behind the walls: the odds look <b class="${r > 1.35 ? 'good' : r > .95 ? '' : 'bad'}">${oddsWord(r)}</b>.</p><p>Men die on ladders even when they win. If we only wait, hunger should open the gates in about ${left} season${left > 1 ? 's' : ''}.</p>`, [['Storm the walls', () => { assault(p); after(); }], ['Wait', null]]);
};
A.sally = p => { sally(p); after(); };
A.joinMode = id => { V.join = true; toast('Now click the army to join.'); };
A.halt = id => { G.armies[id].dest = null; refresh(); };
const checked = () => [...document.querySelectorAll('.ucard.on')].map(x => +x.dataset.i);
A.halve = id => { const a = G.armies[id]; if (!a || a.units.length < 2) return; if (besiegedInside(a)) { toast('The army is shut inside the walls.'); return; } const ord = a.units.map((u, i) => i).sort((x, y) => (a.units[x].t < a.units[y].t ? -1 : a.units[x].t > a.units[y].t ? 1 : a.units[y].men - a.units[x].men)), take = {}; ord.forEach((i, k) => { if (k % 2) take[i] = 1; }); const b = mkArmy(a.f, a.p, []); b.x = a.x + (a.city == null ? 7 : 0); b.y = a.y; b.city = a.city; b.refT = a.refT; b.st = a.st; b.units = a.units.filter((u, i) => take[i]); a.units = a.units.filter((u, i) => !take[i]); b.mp = Math.min(a.mp, armyMP(b)); a.mp = Math.min(a.mp, armyMP(a)); V.reachKey = null; mapDirty = true; refresh(); toast(`Divided: ${a.units.length} and ${b.units.length} units.`); };
A.split = id => { const a = G.armies[id], ix = checked(); if (!ix.length || ix.length >= a.units.length) { toast('Click some (not all) unit cards to highlight them, then Detach.'); return; } const b = mkArmy(a.f, a.p, []); b.x = a.x + (a.city == null ? 7 : 0); b.y = a.y; b.city = a.city; b.refT = a.refT; b.units = a.units.filter((u, i) => ix.includes(i)); a.units = a.units.filter((u, i) => !ix.includes(i)); b.mp = Math.min(a.mp, armyMP(b)); a.mp = Math.min(a.mp, armyMP(a)); V.army = b.id; V.reachKey = null; refresh(); };
A.merge = id => { const a = G.armies[id]; if (a.city != null) { mergeArmies(a.city, a.f); V.army = armiesAt(a.city).find(x => x.f === a.f).id; } else for (const b of armiesOf(a.f)) if (b !== a && b.city == null && Math.hypot(b.x - a.x, b.y - a.y) < 16) mergeInto(a, b); V.reachKey = null; refresh(); };
A.disband = id => { const a = G.armies[id], ix = checked(); if (!ix.length) { toast('Click the unit cards to disband first.'); return; } a.units = a.units.filter((u, i) => !ix.includes(i)); if (!a.units.length) { destroyArmy(a); V.army = null; } refresh(); };
A.mode = m => { V.mode = m || 'pol'; mapDirty = true; refresh(); };
A.endTurn = () => {
  if (!G || G.over || $('modal').style.display === 'flex') return; const me = G.player;
  if (G.reports.length || G.pend.length) { for (const k in anims) delete anims[k]; reqDraw(); pump(); if ($('modal').style.display === 'flex') return; } // what has happened is read before the next season begins
  if (!F(me).res && !G.flags.resWarned) { G.flags.resWarned = 1; modal('<h2>Nothing is being studied</h2><p>Your scribes are idle. Choose something to learn in the Knowledge window.</p>', [['Open Knowledge', () => A.tech()], ['End the season anyway', () => A.endTurn()]]); return; }
  $('busy').style.display = 'flex';
  setTimeout(() => { const before = {}; for (const id in G.armies) before[id] = [G.armies[id].x, G.armies[id].y]; try { endTurn(); save('auto'); gfxSeason(G.season); } catch (e) { console.error(e); toast('Error: ' + e.message); } $('busy').style.display = 'none'; if (V.army && !G.armies[V.army]) V.army = null; V.reachKey = null; mapDirty = true; let any = false; for (const id in G.armies) { const a = G.armies[id], b = before[id]; if (b && Math.hypot(a.x - b[0], a.y - b[1]) > 5) { startAnim(id, [b, [a.x, a.y]]); anims[id].dur = 700; any = true; } } refresh(); if (any) setTimeout(pump, 760); else pump(); }, 20);
};
function courtCap(f) { let pal = 0; for (const p of provsOf(f)) pal += G.prov[p].b.court || 0; return 3 + Math.floor(nProv(f) / 3) + pal + rankOf(f); } // every palace we hold houses courtiers, not only the capital's
function courtCapTip(f) { let rows = [['Household', 3], ['Provinces (' + nProv(f) + ', one per three)', Math.floor(nProv(f) / 3)]]; for (const p of provsOf(f)) if (G.prov[p].b.court) rows.push([BUILD.court.n[G.prov[p].b.court - 1] + ' at ' + W.P[p].name, G.prov[p].b.court]); if (rankOf(f)) rows.push(['The rank of ' + rankName(f), rankOf(f)]); return esc(tipTable('Places at court', rows, courtCap(f), 'Hired men count against the places; your own family does not. Each palace level adds a place — also the palaces of capitals you have taken.')); }
// ---- public works: one building, many towns ----
let WK = { b: 'farm', mode: 'build' };
A.works = (b, mode) => {
  if (b) WK.b = b; if (mode) WK.mode = mode; const me = G.player, B = BUILD[WK.b], dem = WK.mode === 'dem', ps = provsOf(me).sort((x, y) => G.prov[y].pop - G.prov[x].pop), rows = [];
  for (const p of ps) {
    const s = G.prov[p], P = W.P[p], lvl = s.b[WK.b] || 0, used = Object.keys(s.b).length + '/' + slots(p);
    if (dem) { if (!lvl) continue; const no = s.siege ? 'Under siege' : s.q && s.q.b === WK.b ? 'Being enlarged' : null, r = demolishRefund(p, WK.b); rows.push(`<tr class="${no ? 'dim' : ''}"><td><input type="checkbox" class="wk" data-p="${p}" data-c="${r}" ${no ? 'disabled' : ''} onchange="A.wkSum()"></td><td>${P.name}</td><td>${s.pop.toFixed(1)}</td><td>${bName(WK.b, lvl, P.rel)} ${'I'.repeat(lvl)}</td><td>${used}</td><td>${no || '+' + r}</td></tr>`); }
    else { let why = canBuild(p, WK.b); if (why === 'Capital only' || why === 'Coastal only') continue; if (why === 'Not enough gold') why = null; const c = lvl < B.n.length ? buildCost(me, WK.b, lvl + 1, p) : 0; rows.push(`<tr class="${why ? 'dim' : ''}"><td><input type="checkbox" class="wk" data-p="${p}" data-c="${c}" ${why ? 'disabled' : ''} onchange="A.wkSum()"></td><td>${P.name}</td><td>${s.pop.toFixed(1)}</td><td>${lvl ? bName(WK.b, lvl, P.rel) + ' ' + 'I'.repeat(lvl) : '—'}${!why ? ' → ' + bName(WK.b, lvl + 1, P.rel) : ''}</td><td>${used}</td><td>${why || c}</td></tr>`); }
  }
  modal(`<h2>Public works</h2><div class="row"><select onchange="A.works(this.value)">${Object.keys(BUILD).map(k => `<option value="${k}" ${k === WK.b ? 'selected' : ''}>${BUILD[k].n.join(' / ')}</option>`).join('')}</select><button class="${dem ? '' : 'pri'}" onclick="A.works(null,'build')">Build / upgrade</button><button class="${dem ? 'pri' : ''}" onclick="A.works(null,'dem')">Demolish</button><span class="sp"></span><button onclick="A.wkAll(1)">Tick all</button><button onclick="A.wkAll(0)">Untick</button></div><p class="dim">${esc(B.d)}</p>
  <div class="scroll tall"><table class="led wkt"><tr><th></th><th>Town</th><th>Pop</th><th>${dem ? 'Standing' : 'Now → next'}</th><th>Slots</th><th>${dem ? 'Recovered' : 'Cost'}</th></tr>${rows.join('') || `<tr><td colspan="6" class="dim">${dem ? 'No town has this building.' : 'No town can have this building.'}</td></tr>`}</table></div><p id="wksum" class="dim"></p>`, [[dem ? 'Demolish in ticked towns' : 'Build in ticked towns', () => A.wkGo()], ['Back to the provinces', () => A.realm('prov')], ['Close', null]], { wide: 1, kind: 'works', cls: 'firman' });
  A.wkSum();
};
A.caravans = () => {
  const me = G.player, fs = F(me), cv = G.cv || [], bz = estV('bazaar');
  const amt = CVA.a, cost = r0(amt * (CVA.g ? 1.1 : 1)), rows = CARAVAN.map((C, i) => { const why = caravanWhy(i), g = caravanGain(i), risk = caravanRisk(i, CVA.g); return `<tr class="${why ? 'dim' : ''}"><td><b>${azText(C[0])}</b><br><span class="dim small">${C[6]}</span></td><td>${C[2]} seasons</td><td>${why ? '' : `<b class="good">+${r0(amt * g[0])} to +${r0(amt * g[1])}</b>`}</td><td>${why ? '' : `<b class="${risk > .15 ? 'bad' : ''}">${r0(risk * 100)}%</b>`}</td><td>${why ? `<span class="bad small">${why}</span>` : `<button class="pri" ${fs.gold < cost ? 'disabled' : ''} onclick="A.cvGo(${i},${amt},${CVA.g})">Send</button>`}</td></tr>`; }).join('');
  modal(`${artImg('caravan', 1)}<h2>Caravans</h2><div class="row cvr"><span>Goods worth</span><span class="pkd">${[100, 300, 600, 1200].map(v => `<button class="${amt === v ? 'on' : ''}" ${fs.gold < v ? 'disabled' : ''} onclick="CVA.a=${v};A.caravans()">${v}</button>`).join('')}</span><label><input type="checkbox" ${CVA.g ? 'checked' : ''} onchange="CVA.g=this.checked?1:0;A.caravans()"> hire guards (+10% cost, less than half the risk)</label><span class="sp"></span><span>${cv.length} of ${caravanMax()} on the road</span></div>
  <table class="led cvt"><tr><th>Road</th><th>There and back</th><th>Profit in gold</th><th>Risk</th><th></th></tr>${rows}</table>
  ${cv.length ? `<h3>On the road</h3>${cv.map(c => `<div class="bld"><span>${azText(CARAVAN[c.d][0])}, ${c.g} gold${c.guard ? ', guarded' : ''}</span><span class="dim">home in ${c.t} season${c.t > 1 ? 's' : ''}</span></div>`).join('')}` : ''}<p class="dim">The merchants' favour (${r0(bz)}) raises the profit, lowers the risk and opens the long roads. Bazaars and caravanserais allow more caravans.</p>`, [['Back to the finances', () => A.realm('fin')], ['Close', null]], { wide: 1, kind: 'cv' });
};
const CVA = { a: 100, g: 0 };
A.cvGo = (i, a, g) => { if (caravanSend(i, a, g)) toast(`A caravan sets out for ${CARAVAN[i][0]}.`); refresh(); A.caravans(); };
A.wkTicked = () => [...document.querySelectorAll('input.wk:checked')].map(e => [+e.dataset.p, +e.dataset.c]);
A.wkAll = on => { for (const e of document.querySelectorAll('input.wk')) if (!e.disabled) e.checked = !!on; A.wkSum(); };
A.wkSum = () => { const t = A.wkTicked(), sum = t.reduce((a, x) => a + x[1], 0), g = F(G.player).gold, m = $('wksum'); if (!m) return; m.innerHTML = !t.length ? 'Tick the towns.' : WK.mode === 'dem' ? `${t.length} towns ticked · <b>${sum}</b> gold recovered. Every level of the building is pulled down.` : `${t.length} towns ticked · cost <b class="${sum > g ? 'bad' : ''}">${sum}</b> of ${r0(g)} gold in the treasury${sum > g ? ' — the largest towns are served first, the rest are left out' : ''}.`; };
A.wkGo = () => {
  const t = A.wkTicked(), b = WK.b; if (!t.length) { A.works(); toast('No towns ticked.'); return; }
  if (WK.mode === 'dem') { modal(`<h2>Pull down ${t.length} buildings?</h2><p>${esc(BUILD[b].n.join(' / '))} in: ${t.map(x => W.P[x[0]].name).join(', ')}.</p><p class="dim">Every level is demolished and the slot becomes free.</p>`, [['Demolish', () => { let n = 0; for (const [p] of t) if (demolish(p, b)) n++; mapDirty = true; refresh(); A.works(); toast(`${n} buildings pulled down.`); }], ['Keep them', () => A.works()]]); return; }
  let n = 0; for (const [p] of t) if (startBuild(p, b)) n++; mapDirty = true; refresh(); A.works(); toast(n === t.length ? `Work begun in ${n} towns.` : `Work begun in ${n} of ${t.length} towns — the treasury is empty.`);
};
// ---- court ----
A.heir = id => { F(G.player).heir = id; A.court(); };
A.gift = id => { const fs = F(G.player), c = G.chars[id]; if (fs.gold < 50) return toast('Not enough gold.'); fs.gold -= 50; c.loy = Math.min(100, c.loy + 15); A.court(); refresh(); };
A.dismiss = id => { const c = G.chars[id]; if (c.bey) return A.beyOut(c.bey); /* first his seat, and that is asked about */ if (c.guard) c.guard = 0; freeChar(c); c.alive = false; A.court(); refresh(); };
A.recall = id => { G.chars[id].guard = 0; freeChar(G.chars[id]); A.court(); refresh(); };
// ---- technology ----
function TI(t) { return TECH[t] || { n: ADV[t].n + ' ' + (advLvl(G.player, t) + 1), cost: advCost(G.player, t), d: ADV[t].d }; }
// ---- chronicle ----
// ---- menu / saves ----
function save(slot) { try { G.at = Date.now(); localStorage.setItem('kh_save_' + slot, JSON.stringify(G)); return true; } catch (e) { return false; } }
function load(slot) { try { const s = localStorage.getItem('kh_save_' + slot); if (!s) return false; const g = JSON.parse(s); if (!saveOk(g)) return false; G = g; return true; } catch (e) { return false; } }
function saveOk(g) { if (!g || !g.prov || !g.fac || (g.v !== 2 && g.v !== 3) || g.prov.length !== W.P.length) return false; if (!g.vill || g.vill.length !== W.vill.length) g.vill = W.vill.map(() => ({ l: 1, d: 0 })); g.v = 3; migrate(g); return true; }
function saveInfo(slot) { try { const s = localStorage.getItem('kh_save_' + slot); if (!s) return null; const m = s.match(/"turn":(\d+)/), p = s.match(/"player":"(\w+)"/), at = s.match(/"at":(\d{12,})/), d = at && new Date(+at[1]), two = n => String(n).padStart(2, '0'); return p ? `${fname(p[1])}, ${SEASONS[m[1] % 4]} ${1748 + (m[1] >> 2)}${d ? `, saved ${d.toDateString() === new Date().toDateString() ? 'today' : `${two(d.getDate())}.${two(d.getMonth() + 1)}.${d.getFullYear()}`} at ${two(d.getHours())}:${two(d.getMinutes())}` : ''}` : null; } catch (e) { return null; } }
A.menu = () => {
  modal(`<h2>Menu</h2>${[1, 2, 3].map(i => `<div class="bld"><span>Slot ${i}: <span class="dim">${saveInfo(i) || 'empty'}</span></span><span><button onclick="A.save(${i})">Save</button><button ${saveInfo(i) ? '' : 'disabled'} onclick="A.goLoad(${i})">Load</button></span></div>`).join('')}
  <div class="row"><button onclick="A.exp()">Export save to file</button><button onclick="$('imp').click()">Import save from file</button></div>
  <p class="dim">The game saves itself at the end of every season and when you leave it.</p>
  ${settingsHtml()}`, [['Resume', null], ['How to play', () => A.help()], ['Save and quit to main menu', () => { if (!G.over) save('auto'); started = false; showMenu('main'); }]], { cls: 'firman' });
};
A.save = i => { toast(save(i) ? 'Saved.' : 'Could not save.'); A.menu(); };
A.load = i => { if (load(i)) { closeModal(); enter(); } else loadFail(); };
function loadFail() { modal('<h2>The save could not be read</h2><p>It is damaged or was made by an incompatible version of the game.</p>', [['Close', null]]); }
A.exp = () => { const b = new Blob([JSON.stringify(G)], { type: 'application/json' }), a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = `khanates-${G.player}-${G.year}.json`; a.click(); };
A.imp = inp => { const f = inp.files[0]; if (!f) return; const r = new FileReader(); r.onload = () => { try { const g = JSON.parse(r.result); if (!saveOk(g)) throw 0; go(() => { G = g; closeModal(); enter(); return true; }); } catch (e) { toast('Not a valid save file.'); } }; r.readAsText(f); inp.value = ''; };
A.help = () => { const k = (...a) => a.map(x => `<kbd>${x}</kbd>`).join(' '), S = (t, ...p) => `<section><h3>${t}</h3>${p.map(x => `<p>${x}</p>`).join('')}</section>`;
  modal(`<h2>How to play</h2><div class="hlp">${[
    S('Your first season', 'Open <b>Knowledge</b> and give the scribes something to study. Open <b>Realm</b>, choose a province, press <b>Find the best</b> for a governor (a court without a free man must first hire one) and give the town something to build. Then end the season.'),
    S('The land', `Drag to move, scroll or pinch to come closer, drag with the right button to turn, ${k('N')} faces north. Click anywhere: our province opens its page, a foreign land its diplomacy, the sea closes everything.`, `Ways of colouring the map: ${k('Q')} land, ${k('W')} realms, ${k('E')} relations, ${k('R')} faith, ${k('T')} peoples, ${k('Y')} order, ${k('U')} income.`, 'We see our own lands, those of allies, vassals and neighbours, and the country round our armies. Over the rest lies a haze.'),
    S('Government', `${k('F1')} Realm, ${k('F2')} Court, ${k('F3')} Diplomacy, ${k('F4')} Knowledge, ${k('F5')} Chronicle; the digits ${k('1')} to ${k('5')} do the same. ${k('Enter')} ends the season, ${k('Space')} finds the next army, ${k('Esc')} closes.`, 'Almost every number explains itself: rest the pointer on it.'),
    S('Armies', 'Click an army and its window opens. Right-click the land to march, a town to enter or besiege, an enemy to attack, one of ours to join. The lit ground is this season\'s reach.', 'Under <b>Recruit</b> the clerks find men in all our towns within two seasons\' march, and the recruits come by themselves. Only our own people will serve.'),
    S('War', 'Numbers, arms, ground, walls and above all the general decide a battle. Open towns fall with their defenders; walls must be besieged or stormed. An army on enemy land burns its villages.'),
    S('Money and order', 'The tax slider shows what every rate would bring and cost. Below 50 order eats income, below 22 a town may rise. Villages, markets, workshops and caravans bring the rest.'),
    S('A growing realm', 'The divan can govern only so many provinces. Beyond that order falls and works are late. A higher rank widens its reach; a shah may put distant provinces under beylerbeys, who build by themselves, keep a share and steal a little.'),
    S('Court and estates', 'Give every army a general and every rich province a governor. The five estates are won with buildings, laws and appointments as well as gold, and one\'s joy is often another\'s grievance.'),
    S('Culture', 'A library, a school and a great house of prayer draw poets, scholars and masters. Protect them: their works remain for ever. Once a year you may call a gathering; those who enjoyed it are easier to talk to.'),
    S('Diplomacy and secrets', 'A green mark means they would agree; the hint shows why. Under <b>Secret work</b> settle a man in a foreign land, let his web grow, and darker things become possible. Others do the same to us: set someone on watch.'),
    S('Borrowed arts', 'The strongest arts are foreign. Trade, alliance or vassalage with one who knows them gives you a teacher; without one the work crawls.'),
    S('History', 'The great events of 1748–1829 arrive in their time. How they end for you is not written. The Chronicle lists the deeds your house may be remembered for.'),
  ].join('')}</div><p class="dim">Horse model: “Bay Horse” by vinish.dev (vinish.dev/free-3d-models), CC BY 4.0, adapted.</p>`, [['Close', null]], { wide: 1 }); };
