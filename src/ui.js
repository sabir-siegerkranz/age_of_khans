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
  let sig = V.mode; for (let i = 0; i < NP; i++) sig += ow[i].o; if (V.mode === 'dip') sig += Object.keys(G.war).join() + Object.keys(G.ally).join() + Object.keys(G.trade).join(); if (V.mode === 'ord' || V.mode === 'inc') sig += G.turn + '|' + F(G.player).tax + '|' + r0(F(G.player).gold);
  if (sig === V.polSig) { refreshCities(); return; } V.polSig = sig; // armies moving about do not repaint the frontiers
  paintPolitics(oc); TR.uni.uTint.value = V.mode === 'pol' ? 0 : V.mode === 'own' || V.mode === 'dip' ? .5 : .66;
  // minimap: one pixel per pathfinding cell, realm colours
  const d = miniImg.data, cw = MV.cw, ch = MV.ch, g = W.grid, fc = {}; for (const f in FACTIONS) fc[f] = hex(FACTIONS[f][1]);
  for (let cy = 0, c = 0; cy < ch; cy++) for (let cx2 = 0; cx2 < cw; cx2++, c++) {
    const id = g[Math.min(MAP.H - 1, cy * CS + 3) * MAP.W + Math.min(MAP.W - 1, cx2 * CS + 3)], j = c * 4; let col;
    if (id === SEA || id === BSEA || id === LAKE) col = [44, 84, 112]; else if (id === WASTE) col = [140, 128, 100]; else { const q = fc[ow[id].o], b = W.P[id]; col = [q[0] * .82 + 22, q[1] * .82 + 22, q[2] * .82 + 22]; }
    d[j] = col[0]; d[j + 1] = col[1]; d[j + 2] = col[2]; d[j + 3] = 255;
  }
  miniCv.getContext('2d').putImageData(miniImg, 0, 0);
  const acc = {}; for (let p = 0; p < NP; p++) { const o = ow[p].o; if (o === 'ind') continue; const P = W.P[p], a = acc[o] || (acc[o] = { x: 0, y: 0, w: 0, n: 0 }); a.x += P.x * P.cells; a.y += P.y * P.cells; a.w += P.cells; a.n++; }
  V.labels = []; for (const f in acc) { const a = acc[f]; if (a.n >= 3) V.labels.push({ f, x: a.x / a.w, y: a.y / a.w, s: clamp(Math.sqrt(a.w) / 9, 9, 30) }); }
  refreshCities();
}
function resize() { dpr = Math.min(2, window.devicePixelRatio || 1); const w = cv.clientWidth, h = cv.clientHeight; if (!w || !h) return; gfxResize(w, h, dpr); ov.width = w * dpr; ov.height = h * dpr; reqDraw(); }
function clampView() { V.tx = clamp(V.tx, -30, MAP.W + 30); V.tz = clamp(V.tz, -30, MAP.H + 30); V.dist = clamp(V.dist, 26, 1900); }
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
  dirty = false; if (!G || !GFX.on || !started) return; if (mapDirty) { recolor(); mapDirty = false; }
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
  cx.fillStyle = '#f6ecd4'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.fillText(text, x0 + 9 + (o.star ? 12 : 0), y + 1);
}
function drawOverlay() {
  const w = GFX.w, h = GFX.h, me = G.player; cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.clearRect(0, 0, w, h); cx.lineJoin = 'round'; cx.lineCap = 'round';
  // realm names when looking from afar
  if (V.dist > 380) for (const L of V.labels) {
    const q = proj(L.x, gAt(L.x, L.y) + 3, L.y); if (!q || q[0] < -100 || q[0] > w + 100 || q[1] < 0 || q[1] > h) continue;
    const nm = fname(L.f).replace(/ Khanate| Realm|Kingdom of |Principality of | Empire| Communities| Sultanate| Utsmiate| Horde| Lands| Remnant/g, '').replace('Shamkhalate of ', '').toUpperCase(), fs = clamp(L.s * pxPerUnit(L.x, 0, L.y) * 1.25, 11, 44);
    cx.font = `600 ${fs}px Georgia`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.lineWidth = 3; cx.strokeStyle = 'rgba(20,14,8,.5)'; cx.strokeText(nm, q[0], q[1]); cx.fillStyle = 'rgba(255,246,222,.86)'; cx.fillText(nm, q[0], q[1]);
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
  // towns
  V.hitC = []; const all = V.dist < 330, far2 = Math.pow(V.dist * 1.9 + 160, 2);
  for (let p = 0; p < W.P.length; p++) {
    const P = W.P[p], ph = hAt(P.x, P.y), q = proj(P.x, ph, P.y); if (!q || q[0] < -80 || q[0] > w + 80 || q[1] < -60 || q[1] > h + 80) continue;
    const s = G.prov[p], cap = s.o !== 'ind' && F(s.o).cap === p, R = (CT.R[p] || 8) * pxPerUnit(P.x, ph, P.y);
    V.hitC.push([q[0], q[1] - R * .2, Math.max(13, R * 1.05), p]);
    if (!(cap ? V.dist < 1500 : all && (P.x - V.tx) * (P.x - V.tx) + (P.y - V.tz) * (P.y - V.tz) < far2)) continue;
    const big = cap && V.dist < 500;
    plaque((s.siege ? '⚔ ' : '') + P.name, q[0], q[1] + R * .8 + 13, { size: big ? 13.5 : 11.5, bold: cap, star: cap, col: FACTIONS[s.o][1], bg: s.siege ? 'rgba(120,24,16,.92)' : s.o === me ? 'rgba(86,26,22,.9)' : 'rgba(30,24,18,.84)', line: p === V.sel ? '#ffe27a' : null, lw: p === V.sel ? 2 : 1 });
    if (s.q && s.o === me) { cx.fillStyle = '#58c878'; cx.beginPath(); cx.arc(q[0], q[1] + R * .8 + 27, 3, 0, 7); cx.fill(); }
  }
  // villages
  V.hitV = [];
  if (V.dist < 300) { const r2 = Math.pow(V.dist * 1.7 + 60, 2); for (let i = 0; i < W.vill.length; i++) { const v = W.vill[i]; if ((v.x - V.tx) * (v.x - V.tx) + (v.y - V.tz) * (v.y - V.tz) > r2) continue; const vh = hAt(v.x, v.y), q = proj(v.x, vh, v.y); if (!q || q[0] < -30 || q[0] > w + 30 || q[1] < -30 || q[1] > h + 30) continue; const st = G.vill[i], rad = Math.max(9, 2.2 * pxPerUnit(v.x, vh, v.y)); V.hitV.push([q[0], q[1], rad, i]); if (V.dist >= 150 && i !== V.vill) { cx.fillStyle = st.d ? '#ff6a3c' : 'rgba(250,240,210,.9)'; cx.strokeStyle = 'rgba(20,14,8,.8)'; cx.lineWidth = 1.2; cx.beginPath(); cx.moveTo(q[0], q[1] - rad - 9); cx.lineTo(q[0] + 4, q[1] - rad - 5); cx.lineTo(q[0], q[1] - rad - 1); cx.lineTo(q[0] - 4, q[1] - rad - 5); cx.closePath(); cx.fill(); cx.stroke(); }
    if (V.dist < 150 || i === V.vill) plaque((st.d ? '🔥 ' : '') + (v.real ? v.name : RES[v.res][0]), q[0], q[1] + rad + 9, { size: 10, col: FACTIONS[G.prov[v.p].o][1], bg: st.d ? 'rgba(96,30,16,.86)' : 'rgba(30,24,18,.72)', line: i === V.vill ? '#ffe27a' : null, lw: i === V.vill ? 2 : 1 }); } }
  // armies: strength badge by the banner
  V.hitA = []; const k = AR.k || 1;
  for (const id in AR.pos) {
    const a = G.armies[id]; if (!a) continue; const [x, gy, y] = AR.pos[id], q = proj(x, gy + 7 * k, y); if (!q || q[0] < -60 || q[0] > w + 60 || q[1] < -80 || q[1] > h + 60) continue;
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
  for (const id in G.armies) { const a = G.armies[id]; if (a.f === me) { x.fillStyle = '#fff'; x.fillRect(a.x * sx - 1.5, a.y * sy - 1.5, 3, 3); } else if (me && atWar(a.f, me)) { x.fillStyle = '#ff3020'; x.fillRect(a.x * sx - 1, a.y * sy - 1, 2, 2); } }
  const c = [[0, 0], [GFX.w, 0], [GFX.w, GFX.h], [0, GFX.h]].map(p => pickPlane(p[0], p[1], 0)); if (c.every(Boolean)) { x.strokeStyle = '#fff'; x.lineWidth = 1.2; x.beginPath(); c.forEach((p, i) => i ? x.lineTo(p[0] * sx, p[1] * sy) : x.moveTo(p[0] * sx, p[1] * sy)); x.closePath(); x.stroke(); }
  else { x.strokeStyle = '#fff'; x.strokeRect(V.tx * sx - 8, V.tz * sy - 6, 16, 12); }
}
function provAt(x, y) { if (x < 0 || y < 0 || x >= MAP.W || y >= MAP.H) return -1; const id = W.grid[(y | 0) * MAP.W + (x | 0)]; return id >= 0xFFF0 ? -1 : id; }
function armyHit(sx, sy) { let best = null, bd = 1e9; for (const h of V.hitA || []) { const d = Math.hypot(sx - h[0], sy - h[1]); if (d < h[2] && d < bd) { bd = d; best = h[3]; } } return best ? G.armies[best] : null; }
function villHit(sx, sy) { let best = -1, bd = 1e9; for (const h of V.hitV || []) { const d = Math.hypot(sx - h[0], sy - h[1]); if (d < h[2] && d < bd) { bd = d; best = h[3]; } } return best; }
function cityHit(sx, sy) { let best = -1, bd = 1e9; for (const h of V.hitC || []) { const d = Math.hypot(sx - h[0], sy - h[1]); if (d < h[2] && d < bd) { bd = d; best = h[3]; } } return best; }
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
    if (!G || !started) return; const a = armyHit(sx, sy), hc = a ? -1 : cityHit(sx, sy), wp = pickGround(sx, sy), p = hc >= 0 ? hc : wp ? provAt(wp[0], wp[1]) : -1, me = G.player;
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
    if (a) { const g = a.gen && G.chars[a.gen]; tip.innerHTML = `<b>Army of ${esc(fname(a.f))}</b><br>${a.units.length} units · ${a.units.reduce((t, u) => t + u.men, 0)} men${g ? '<br>' + esc(g.n) + ' (Command ' + cst(g, 'cmd') + ')' : ''}${a.f === me ? '<br>Movement left: ' + r0(a.mp) + (ar && ar.f === me && ar.id !== a.id ? '<br><span class="good">Right-click: the selected army marches here and joins (up to ' + ARMY_MAX + ' units)</span>' : '') : atWar(a.f, me) ? '<br><span class="bad">Enemy</span>' : ''}`; return; }
    if (hv >= 0) { const v = W.vill[hv], st = G.vill[hv]; tip.innerHTML = `<b>${esc(v.name)}</b> · ${fl(G.prov[v.p].o)}<br>${v.real ? VILL_NAME[v.res][0].toUpperCase() + VILL_NAME[v.res].slice(1) : RES[v.res][0]} · level ${st.l}${st.d ? ' · <span class="bad">burnt</span>' : ' · +' + villOut(hv).toFixed(1) + ' gold'}`; return; }
    const s = G.prov[p];
    tip.innerHTML = `<b>${hc >= 0 ? W.P[p].name : 'District of ' + W.P[p].name}</b> · ${fl(s.o)}<br>${TER_NAME[W.P[p].ter]} · ${RES[W.P[p].res][0]} · pop ${r0(s.pop)}k${s.b.fort ? ' · ' + BUILD.fort.n[s.b.fort - 1] : ''}${razedShare(p) ? '<br><span class="bad">Villages burnt</span>' : ''}${s.siege ? '<br><span class="bad">Besieged by ' + esc(fname(s.siege.f)) + '</span>' : ''}${V.path && V.path.seasons > 1 ? '<br><span class="dim">' + V.path.seasons + ' seasons\' march</span>' : ''}${ar && ar.f === me ? '' : '<br><span class="dim">Click: ' + (s.o === me ? 'manage this province' : s.o === 'ind' ? 'look at this district' : 'diplomacy with ' + esc(fname(s.o))) + '</span>'}`;
  });
  cv.addEventListener('pointerleave', () => { $('tip').style.display = 'none'; if (V.hov !== -1) { V.hov = -1; reqDraw(); } });
  cv.addEventListener('pointerup', e => {
    const d = drag; drag = null; if (!d || moved || !G || G.over) return; const [sx, sy] = sxy(e), me = G.player;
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
    landClick(p, hv);
  });
  cv.addEventListener('contextmenu', e => e.preventDefault());
  const zoom = (e, nd) => { const [sx, sy] = sxy(e), g0 = pickGround(sx, sy); V.dist = clamp(nd, 26, 1900); camUpdate(); if (g0) { const g1 = pickPlane(sx, sy, gAt(g0[0], g0[1])); if (g1) { V.tx += g0[0] - g1[0]; V.tz += g0[1] - g1[1]; clampView(); } } reqDraw(); };
  cv.addEventListener('wheel', e => { e.preventDefault(); zoom(e, V.dist * Math.exp(e.deltaY * (e.ctrlKey ? .012 : .0022))); }, { passive: false });
  let gz = 1; cv.addEventListener('gesturestart', e => { e.preventDefault(); gz = V.dist; }); cv.addEventListener('gesturechange', e => { e.preventDefault(); zoom(e, gz / e.scale); });
  window.addEventListener('resize', resize);
  const tipOf = e => { const el = e.target.closest && e.target.closest('[data-tip]'), tip = $('tip'); if (!el) { if (e.currentTarget !== cv) tip.style.display = 'none'; return; } tip.innerHTML = el.getAttribute('data-tip'); tip.style.display = 'block'; tip.style.left = Math.min(e.clientX + 14, innerWidth - 300) + 'px'; tip.style.top = e.clientY + 18 + 'px'; };
  for (const id of ['top', 'dock', 'armyw', 'endw', 'panel', 'modal']) { $(id).addEventListener('mousemove', tipOf); $(id).addEventListener('mouseleave', () => { $('tip').style.display = 'none'; }); }
  const mini = $('mini'), mj = e => { const r = mini.getBoundingClientRect(); centerAt((e.clientX - r.left) / r.width * MAP.W, (e.clientY - r.top) / r.height * MAP.H); };
  mini.addEventListener('pointerdown', e => { mini.setPointerCapture(e.pointerId); mini._d = 1; mj(e); }); mini.addEventListener('pointermove', e => { if (mini._d) mj(e); }); mini.addEventListener('pointerup', () => { mini._d = 0; });
  window.addEventListener('keydown', e => {
    if (!started) return;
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
    else if (c === 'Equal' || c === 'NumpadAdd') { V.dist = Math.max(26, V.dist / 1.25); reqDraw(); } else if (c === 'Minus' || c === 'NumpadSubtract') { V.dist = Math.min(1900, V.dist * 1.25); reqDraw(); }
    else if (c === 'Space') { const as = armiesOf(G.player).filter(a => a.mp >= 6), i = as.findIndex(a => a.id === V.army), a = as[(i + 1) % as.length]; if (a) A.selArmy(a.id); e.preventDefault(); }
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
  if (a.mp < 6) { a.dest = tgt; toast('No movement left — the army will set out when the season ends.'); refresh(); return; }
  const id = a.id, f = a.f, ghost = { f, units: a.units.slice(), gen: a.gen }, r = marchTo(a, tgt);
  if (r.fail) { toast(r.fail === 'nopath' ? 'No open road there. Armies can only cross our own, friendly or enemy lands.' : 'The army cannot move.'); return; }
  const st = G.armies[id];
  if (st) { if (r.arrived || r.contact || r.merged) st.dest = null; else if (r.blocked) { st.dest = null; toast('An enemy army bars the way.'); } else { st.dest = tgt; toast('Too far for one season — the army will march on when you end the season, unless you give it other orders.'); } }
  if (st && tgt.vill != null && r.arrived && atWar(f, G.prov[W.vill[tgt.vill].p].o)) { sackVillage(tgt.vill, f); st.mp = 0; }
  if (r.merged) { V.army = r.merged; if (st) toast(`The army was full: ${st.units.length} units stay behind.`); }
  V.reachKey = null; refresh(); startAnim(id, r.trail, ghost, () => { if (V.army && !G.armies[V.army]) V.army = null; after(); });
}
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
  const r = my / Math.max(1, need), odds = r > 2 ? 'overwhelming' : r > 1.35 ? 'favourable' : r > .95 ? 'even' : r > .65 ? 'poor' : 'hopeless';
  modal(`<h2>${head}</h2>${body}<p>Our strength <b>${r0(my)}</b> against roughly <b>${r0(need)}</b> — the odds look <b class="${r > 1.35 ? 'good' : r > .95 ? '' : 'bad'}">${odds}</b>.</p><p class="dim">If the army cannot reach them this season it will march on when the season ends and attack on arrival, unless you give it other orders.</p>`, [['Attack', () => doMarch(a, tgt)], ['Cancel', null]]);
}
function artImg(key, seed, pic) { try { if (pic && typeof PICS !== 'undefined' && PICS[pic]) return `<figure class="evpic"><img src="${PICS[pic]}" alt=""><figcaption>${esc(PIC_CAP[pic] || '')}</figcaption></figure>`; return `<img class="evart" src="${evArt(key, seed % 7)}" alt="">`; } catch (e) { return ''; } }
A.flav = (id, i, n) => { closeModal(); flavorChoose(id, i, n); mapDirty = true; after(); };
function after() { refresh(); pump(); }
function toast(m) { const t = $('toast'); t.textContent = m; t.style.display = 'block'; clearTimeout(toast.t); toast.t = setTimeout(() => t.style.display = 'none', 3200); }

// ---------- modal ----------
let modalCloseable = true, modalBtns = [];
function modal(html, btns, o) {
  o = o || {}; modalBtns = btns || [['Close', null]]; modalCloseable = !o.force;
  const open = $('modal').style.display === 'flex', keep = open && o.kind && o.kind === modal.kind ? [$('mbody').scrollTop, ...[...$('mbody').querySelectorAll('.scroll')].map(e => e.scrollTop)] : null; modal.kind = o.kind || null;
  $('mbox').className = o.wide === 2 ? 'wide2' : o.wide ? 'wide' : ''; $('mbody').innerHTML = html;
  $('mbtn').innerHTML = modalBtns.map((b, i) => `<button class="${i === 0 && modalBtns.length > 1 || b[3] ? 'pri' : ''}" ${b[2] ? `title="${esc(b[2])}"` : ''} onclick="A.mb(${i})">${b[0]}</button>`).join('');
  $('modal').style.display = 'flex'; $('mbody').scrollTop = keep ? keep[0] : 0; if (keep) [...$('mbody').querySelectorAll('.scroll')].forEach((e, i) => { e.scrollTop = keep[i + 1] || 0; });
}
function closeModal() { $('modal').style.display = 'none'; modal.kind = null; }
A.mb = i => { const f = modalBtns[i][1]; closeModal(); if (f) f(); after(); };
// queue of things the player must see
function pump() {
  if (!G || $('modal').style.display === 'flex') return;
  for (const k in anims) return; // wait for the armies to finish marching
  if (G.reports.length) { showReport(G.reports.shift()); return; }
  if (G.pend.length) { showPend(G.pend.shift()); return; }
  if (G.over && !G.flags.overShown) { G.flags.overShown = 1; showOver(); }
}
function sideHtml(S, won) {
  const agg = {}; S.b.forEach((u, i) => { const k = u.t + (u.gar ? '*' : ''); const a = agg[k] || (agg[k] = { t: u.t, gar: u.gar, n: 0, b: 0, a: 0 }); a.n++; a.b += u.men; a.a += S.a[i]; });
  return `<div class="side ${won ? 'won' : 'lost'}"><h3>${fl(S.f)}</h3><div>${S.gen ? `${esc(S.gen)} <span class="dim">(Command ${S.cmd})</span>${S.died ? ' <b class="bad">— slain</b>' : ''}` : '<span class="dim">no general</span>'}</div>
  <div class="big">${S.m0} → ${S.m0 - S.lost} men</div><table>${Object.values(agg).map(a => `<tr><td>${a.n}× ${UNITS[a.t].n}${a.gar ? ' <span class="dim">(garrison)</span>' : ''}</td><td>${a.b}</td><td>→ ${a.a}</td></tr>`).join('')}</table></div>`;
}
function showReport(R) {
  const me = G.player, iw = (R.win === 'A' ? R.A.f : R.D.f) === me;
  modal(`<h2 class="${iw ? 'good' : 'bad'}">${iw ? 'Victory' : 'Defeat'} — ${R.assault ? 'Assault on' : 'Battle of'} ${W.P[R.p].name}</h2><p class="dim">${R.date} · ${TER_NAME[W.P[R.p].ter]}${R.assault ? ' · walls ×' + R.wall.toFixed(2) : ''} · ${R.rounds} clashes</p>
  <div class="sides">${sideHtml(R.A, R.win === 'A')}${sideHtml(R.D, R.win === 'D')}</div>`, [['Continue', null]], { wide: 1 });
}
function showPend(p) {
  const me = G.player;
  if (p.k === 'fl') { const e = FLAVOR.find(x => x.id === p.id); if (!e) return pump(); const g = F(me).gold; modal(`${artImg(e.img, p.id.length, PIC_FL[p.id])}<h2>${esc(p.t)}</h2><p class="dim">${dateStr()}</p><p>${esc(p.x)}</p>${e.o.map((o, i) => { const no = o[3] && g < o[3]; return `<div class="opt flopt"><div><b>${esc(o[0])}</b><br><span class="dim">${esc(o[1])}</span></div><button class="pri" ${no ? 'disabled title="Not enough gold"' : ''} onclick="A.flav('${p.id}',${i},${p.n ? `'${p.n}'` : 'null'})">Choose</button></div>`; }).join('')}`, [], { force: 1, wide: 1 }); return; }
  if (p.k === 'news') modal(`${artImg(artKeyFor(p.t), p.t.length, p.id && PIC_EV[p.id])}<h2>${esc(p.t)}</h2><p class="dim">${dateStr()}</p><p>${esc(p.x)}</p>`, [['Continue', null]]);
  else if (p.k === 'quest') modal(`<div class="seal">✦</div><h2>Chronicle: ${esc(p.t)}</h2><p>${esc(p.x)}</p><p class="good"><b>Accomplished.</b> ${esc(p.r)}</p>`, [['Continue', null]]);
  else if (p.k === 'ev') { const e = EVENTS.find(x => x.id === p.id); modal(`${artImg(e.img || artKeyFor(p.t), p.t.length, PIC_EV[p.id])}<h2>${esc(p.t)}</h2><p class="dim">${dateStr()}</p><p>${esc(p.x)}</p><p><b>What is your answer?</b></p>${e.ch.opts.map(o => `<p class="opt"><b>${esc(o[0])}</b> — ${esc(o[1])}</p>`).join('')}`, e.ch.opts.map((o, i) => [o[0], () => evChoose(p.id, i), o[1], 1]), { force: 1 }); }
  else if (p.k === 'skill') { const c = G.chars[p.c]; if (!c || !c.alive) return pump(); modal(`<h2>${esc(c.n)} has grown in renown</h2><p>Level ${c.lvl}. Choose what he has learned:</p>${p.opts.map(t => `<p class="opt"><b>${TRAITS[t].n}</b> — ${TRAITS[t].d}</p>`).join('')}`, p.opts.map(t => [TRAITS[t].n, () => c.tr.push(t), TRAITS[t].d, 1]).concat([['+1 Command', () => { c.cmd = Math.min(10, c.cmd + 1); }, '', 1]]), { force: 1 }); }
  else if (p.k === 'peace') { if (!alive(p.from) || !atWar(p.from, me)) return pump(); modal(`<h2>An envoy from ${fl(p.from)}</h2><p>They sue for peace${p.gold ? ` and offer <b>${p.gold} gold</b>` : ''}.</p>`, [['Accept peace', () => { if (p.gold) { F(p.from).gold -= p.gold; F(me).gold += p.gold; } makePeace(me, p.from, 12); }], ['Send him away', null]]); }
  else if (p.k === 'demand') { if (!alive(p.from) || atWar(p.from, me)) return pump(); modal(`<h2>${fl(p.from)} demands your submission</h2><p>"Send your son as hostage and a tenth of your revenue each year — or we come and take all of it."</p>`, [['Refuse — it is war', () => declareWar(p.from, me)], ['Bow the head (become their vassal)', () => setVassal(me, p.from)]], { force: 1 }); }
  else if (p.k === 'offer') { if (!alive(p.from) || atWar(p.from, me) || trading(p.from, me)) return pump(); modal(`<h2>A proposal from ${fl(p.from)}</h2><p>They propose a trade agreement: caravans to pass freely between our lands.</p>`, [['Agree', () => { G.trade[K(me, p.from)] = 1; addRel(me, p.from, 5); }], ['Decline', null]]); }
  else if (p.k === 'call') { if (!alive(p.ally) || !alive(p.foe) || atWar(me, p.foe)) return pump(); modal(`<h2>A call to arms</h2><p>Our ally ${fl(p.ally)} is at war with ${fl(p.foe)} and asks us to honour the alliance.</p>`, [['Join the war', () => declareWar(me, p.foe, { noCall: 1 })], ['Abandon them', () => { delete G.ally[K(me, p.ally)]; addRel(me, p.ally, -30); F(me).pres -= 5; }]], { force: 1 }); }
  else if (p.k === 'end') showOver(true);
  else pump();
}
function showOver(fin) {
  const me = G.player, sc = score(me), fs = F(me), q = Object.values(fs.q).filter(x => x === 'done').length;
  const rank = sc > 900 ? 'Shadow of God upon the Caucasus' : sc > 600 ? 'A Second Nadir' : sc > 400 ? 'Great Khan' : sc > 250 ? 'Renowned Prince' : sc > 120 ? 'A Survivor' : 'A Footnote';
  const head = G.over === 'lost' ? ['Your house has fallen', 'The last of your lands is gone. Your name will be a line in another man\'s chronicle.'] : G.over === 'pension' ? ['A Pension and a Quiet House', 'You lived out your days comfortably, watched by polite officers. Your country became a province.'] : G.over === 'exodus' ? ['The Great Return', 'Seven months and three thousand versts. Of the hundred and seventy thousand who left the Volga, barely a third reached the Ili. But they reached it.'] : ['1830 — The Age of the Khanates Ends', 'Eighty-two years after the death of Nadir Shah, the map has been redrawn. This is what you made of it.'];
  modal(`<h2>${head[0]}</h2><p>${head[1]}</p><div class="big">${fl(me)} — ${sc} points</div><p><b>${rank}</b></p><p>Provinces: ${nProv(me)} · Vassals: ${vassalsOf(me).length} · Technologies: ${Object.keys(fs.tech).length} · Chronicle entries: ${q} · Battles won: ${fs.st.wins}</p>`,
    G.over ? [['Main menu', () => { started = false; showMenu(); }]] : [['Keep playing', null], ['Main menu', () => { started = false; showMenu(); }]], { force: 1 });
}

// ---------- top bar & panels ----------
function refresh() { if (!G || !started) return; renderTop(); renderHud(); renderPanel(); renderLog(); reqDraw(); }
function renderTop() {
  const me = G.player, fs = F(me), inc = income(me), r = ruler(me), en = enemiesOf(me);
  const row = (l, v, cls) => `<tr class="${cls || ''}"><td>${esc(l)}</td><td style="text-align:right">${v}</td></tr>`, sg = v => (v >= 0 ? '+' : '−') + Math.abs(v).toFixed(1);
  const goldTip = `<b>Treasury, per season</b><table>${row('Taxes', sg(inc.tax))}${row('Villages', sg(inc.res))}${row('Trade (' + partners(me) + ' partners)', sg(inc.trade))}${row('Court revenues', sg(inc.base))}${inc.cor ? row('Corruption (too many provinces)', '−' + r0(inc.cor * 100) + '%', 'bad') : ''}${inc.tribIn ? row('Tribute from vassals', sg(inc.tribIn)) : ''}${inc.tribOut ? row('Tribute to ' + fname(fs.over), sg(-inc.tribOut), 'bad') : ''}${row('Army upkeep', sg(-inc.up), 'bad')}${row('Stipends', sg(-inc.sal), 'bad')}${inc.est ? row('Patronage', sg(-inc.est), 'bad') : ''}${row('Net', sg(inc.net), 'tot')}</table>`;
  const kp = knowParts(me), knowTip = `<b>Knowledge, per season</b><table>${kp.map(p => row(p[0], sg(p[1]))).join('')}${row('Total', sg(knowRate(me)), 'tot')}</table>${fs.res ? `Studying <b>${esc(TI(fs.res).n)}</b>${techSpeed(me, fs.res) < 1 ? ` <span class="bad">at ×${techSpeed(me, fs.res)} speed: no source for this foreign art</span>` : ''}` : '<span class="bad">Nothing is being studied.</span>'}`;
  const presTip = '<b>Prestige</b><br>Earned by victories, conquests, new buildings, new arts and the deeds of your Chronicle; a little each year for the size of the realm and the splendour of the court.<br>It steadies the loyalty of your courtiers and counts toward the final reckoning.';
  const ps = provsOf(me), as = armiesOf(me), idle = ps.filter(p => !G.prov[p].q && !G.prov[p].siege && idleCanBuild(p)).length;
  const alerts = (!fs.res ? `<div class="stat alert" onclick="A.tech()" data-tip="${esc('<b>Nothing is being studied.</b><br>The scribes are idle. Click to choose what to learn.')}">${IC.scroll}<b>!</b></div>` : '') + (idle ? `<div class="stat alert soft" onclick="A.realm('prov','idle')" data-tip="${esc('<b>' + idle + ' town' + (idle > 1 ? 's' : '') + ' with nothing in hand</b><br>They could be building. Click to see them.')}">${IC.hammer}<b>${idle}</b></div>` : '');
  $('top').innerHTML = `<div class="who" onclick="A.realm()" data-tip="${esc('<b>' + fname(me) + '</b><br>' + (r ? r.n + ', ' + FACTIONS[me][5] : '') + (fs.over ? '<br>Vassal of ' + fname(fs.over) : ''))}"><img class="tflag" src="${flagURL(me)}"><div><b>${esc(fname(me))}</b><span class="dim">${r ? esc(r.n) : ''}${fs.over ? ' · vassal of ' + esc(fname(fs.over)) : ''}</span></div></div>
  <div class="stat" data-tip="${esc(goldTip)}" onclick="A.realm('fin')">${IC.coin}<b>${r0(fs.gold)}</b><span class="${inc.net >= 0 ? 'good' : 'bad'}">${inc.net >= 0 ? '+' : ''}${r0(inc.net)}</span></div>
  <div class="stat" data-tip="${esc(knowTip)}" onclick="A.tech()">${IC.scroll}<b>+${knowRate(me).toFixed(1)}</b>${fs.res ? `<span class="dim">${r0((fs.tp[fs.res] || 0) / TI(fs.res).cost * 100)}%</span>` : ''}</div>
  <div class="stat" data-tip="${esc(presTip)}">${IC.crown}<b>${r0(fs.pres)}</b></div>
  ${en.length ? `<div class="stat war" data-tip="${esc('<b>At war with</b><br>' + en.map(e => fname(e) + (G.swar[K(me, e)] > G.turn ? ' — until the treaty of ' + (1748 + (G.swar[K(me, e)] >> 2)) : '')).join('<br>'))}" onclick="A.diplo('${en[0]}')">${IC.swords}${en.slice(0, 4).map(e => `<img class="mflag" src="${flagURL(e)}">`).join('')}${en.length > 4 ? '<b>+' + (en.length - 4) + '</b>' : ''}</div>` : ''}${alerts}
  <div class="tnav">${STATE_KEYS.map(k => `<button onclick="A.${k[0]}()" data-tip="${esc('<b>' + k[1] + '</b> — ' + k[4] + '<br><span class=dim>Key ' + k[2] + ' or ' + k[3].slice(5) + '</span>')}"><span>${k[1]}</span><kbd>${k[2]}</kbd></button>`).join('')}</div>
  <div class="sp"></div>
  <div class="tarm ${V.alist ? 'on' : ''}" onclick="A.alist()" data-tip="${esc('<b>Our armies</b><br>Click for the list. Space selects the next army that can still march.')}">${IC.banner}<b>${as.length}</b><span class="dim">${as.filter(a => a.mp >= 6).length} can march</span></div>
  <button class="tsys" onclick="A.menu()" data-tip="Save, load, graphics">Menu</button><button class="tsys q" onclick="A.help()" data-tip="How to play (H)">?</button>
  ${V.alist ? `<div id="alist">${as.length ? as.map(a => { const g = a.gen && G.chars[a.gen], men = a.units.reduce((t, u) => t + u.men, 0); return `<div class="arow ${a.id === V.army ? 'on' : ''} ${a.mp >= 6 ? '' : 'spent'}" onclick="A.selArmy('${a.id}')"><b>${a.units.length}</b><span>${a.city != null ? 'in ' : 'near '}${W.P[a.p].name}<br><span class="dim">${g ? esc(g.n) : 'no general'} · ${men} men${a.dest ? ' · marching' : ''}</span></span><i style="width:${clamp(a.mp / Math.max(1, armyMP(a)) * 100, 0, 100)}%"></i></div>`; }).join('') : '<div class="dim" style="padding:8px">We have no army in the field.</div>'}</div>` : ''}`;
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
  close: w('<path d="M5 5l10 10M15 5 5 15" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'),
}; })();
function flagURL(f) { return TX['fu_' + f] || (TX['fu_' + f] = flagCanvas(f).toDataURL()); }
function charLine(c) { return `<b>${esc(c.n)}</b> <span class="dim">${age(c)}y</span> · ⚔${cst(c, 'cmd')} ⚖${cst(c, 'adm')} 🗝${cst(c, 'cun')}`; }
// a character's page: the large portrait, what he is, what he does
A.char = (id, back) => {
  const c = G.chars[id]; if (!c) return; const me = G.player, f = c.f, mine = f === me, fs = F(f), a = age(c), kid = a < 16;
  const post = c.role === 'ruler' ? FACTIONS[f][5] + ' of ' + fname(f) : c.id === fs.heir ? 'Heir of ' + fname(f) : c.fam ? 'Of the ruling house of ' + fname(f) : 'In the service of ' + fname(f);
  const job = c.mis ? 'Away on a secret mission' : c.army && G.armies[c.army] ? 'Leads the army at ' + W.P[G.armies[c.army].p].name : c.gov != null ? 'Governs ' + W.P[c.gov].name : kid ? 'A child at court' : c.role === 'ruler' ? 'Rules from ' + (fs.cap >= 0 ? W.P[fs.cap].name : 'the saddle') : 'At court, without a post';
  const bar = (l, v, ic) => `<tr><td>${ic} ${l}</td><td><span class="sbar"><i style="width:${v * 10}%"></i></span></td><td><b>${v}</b></td></tr>`;
  const does = [['cmd', 'Command', '⚔', 'wins battles when he leads an army'], ['adm', 'Stewardship', '⚖', 'adds tax and order where he governs' + (c.role === 'ruler' ? '; widens the reach of the divan' : '')], ['cun', 'Cunning', '🗝', c.role === 'ruler' ? 'sways negotiations, keeps the court loyal, adds to Knowledge' : 'makes secret missions succeed']];
  modal(`<div class="cpage"><img class="cbig" src="${portrait(c)}" alt=""><div><h2>${esc(c.n)}</h2><p><img class="dflag" src="${flagURL(f)}" alt="" style="float:right;margin-left:8px"><b>${esc(post)}</b><br><span class="dim">${a} years old · born ${c.born}${c.lvl > 1 ? ' · renown ' + c.lvl : ''}${mine && !c.fam && c.role !== 'ruler' ? ' · loyalty ' + r0(c.loy) : ''}</span><br>${esc(job)}</p>
  <table class="stt">${does.map(d => bar(d[1], cst(c, d[0]), d[2])).join('')}</table><p class="dim small">${does.map(d => d[2] + ' ' + d[1] + ' ' + d[3]).join(' · ')}.</p>
  ${c.tr.length ? '<h3>Character</h3>' + c.tr.map(t => `<div class="bld"><span><b>${TRAITS[t].n}</b></span><span class="dim">${esc(TRAITS[t].d)}</span></div>`).join('') : '<p class="dim">Nothing yet marks him out from other men.</p>'}</div></div>`,
  back === 'court' ? [['Back to the court', () => A.court()], ['Close', null]] : back === 'diplo' ? [['Back', () => A.diplo(f)], ['Close', null]] : [['Close', null]], { wide: 1, kind: 'char' });
};
function traitTags(c) { return c.tr.map(t => `<span class="tag" title="${esc(TRAITS[t].d)}">${TRAITS[t].n}</span>`).join(''); }
function freeChars(me) { return charsOf(me).filter(c => age(c) >= 16 && !c.mis); }
function renderHud() {
  const me = G.player, ar = V.army && G.armies[V.army]; if (V.army && !ar) V.army = null;
  const lg = modeLegend();
  $('modes').innerHTML = MODES.map(m => `<button class="${V.mode === m[0] ? 'on' : ''}" onclick="A.mode('${m[0]}')" data-tip="${esc('<b>' + m[1] + '</b> — ' + m[4] + '<br><span class=dim>Key ' + m[3] + '</span>')}"><kbd>${m[3]}</kbd>${m[1]}</button>`).join('') + (lg ? `<div class="legend">${lg}</div>` : '');
  $('endw').innerHTML = `<button class="pri endb" onclick="A.endTurn()" data-tip="${esc('<b>End the season</b><br>Armies with standing orders march on, towns build, the year turns.<br><span class=dim>Key Enter</span>')}"><span class="season s${G.season}">${['❀', '☀', '❦', '❄'][G.season]}</span><span><b>${SEASONS[G.season]} ${G.year}</b><br>End season ▸</span></button>`;
  const w = $('armyw'); if (ar) { w.style.display = 'flex'; w.innerHTML = armyWin(ar); } else w.style.display = 'none';
  $('game').classList.toggle('witharmy', !!ar);
}
// the army's window: everything about the host in one place, on the right, out of the way of the land
function armyWin(a) {
  const me = G.player, own = a.f === me, g = a.gen && G.chars[a.gen], s = a.city != null ? G.prov[a.city] : {}, men = a.units.reduce((t, u) => t + u.men, 0), mpm = armyMP(a);
  let h = `<div class="awhead"><button class="xbtn" onclick="A.desel()" data-tip="Close (Esc)">${IC.close}</button>${g ? `<img class="port click" src="${portrait(g)}" onclick="A.char('${g.id}')">` : '<div class="port none">no<br>general</div>'}<div class="awgen"><div class="awtitle"><img class="mflag" src="${flagURL(a.f)}"> ${own ? 'Our army' : 'Army of ' + esc(fname(a.f))}</div><div class="dim">${a.city != null ? 'in ' + W.P[a.city].name : 'near ' + W.P[a.p].name}</div>${g ? `<b>${esc(g.n)}</b><br>⚔${cst(g, 'cmd')} ⚖${cst(g, 'adm')} 🗝${cst(g, 'cun')} <span class="dim">renown ${g.lvl}</span><div>${traitTags(g)}</div>` : '<span class="dim">Without a general it fights at Command 2.</span>'}`;
  if (own) { const fc = freeChars(me).filter(c => c.id !== a.gen); h += `<select onchange="A.setGen('${a.id}',this.value)"><option value="">${g ? 'Change general…' : 'Appoint general…'}</option>${fc.sort((x, y) => cst(y, 'cmd') - cst(x, 'cmd')).map(c => `<option value="${c.id}">${esc(c.n)} ⚔${cst(c, 'cmd')}${c.army ? ' (leads another army)' : c.gov != null ? ' (governor)' : ''}</option>`).join('')}</select>`; }
  h += `</div></div><div class="awstats"><span><b>${a.units.length}</b>/${armyMax(a.f)} units</span><span><b>${men}</b> men</span><span>strength <b>${r0(aStr(a))}</b></span>${own ? `<span>upkeep <b>${r0(a.units.reduce((t, u) => t + UNITS[u.t].up, 0))}</b></span>` : ''}${own ? (() => { const sup = supplyOf(a.p, a.f), n = unitsIn(a.p, a.f), free = g && ctr(g, 'logis'), over = n > sup && !free; return `<span class="hov ${over ? 'bad' : ''}" data-tip="${supplyTip(a.p, a.f, free)}">supply <b>${n}/${sup}</b>${over ? ' · starving' : ''}</span>`; })() : a.attr ? '<span class="bad"><b>starving</b></span>' : ''}</div>`;
  if (own) h += `<div class="awmove"><span class="dim">March</span><span class="mpbar" data-tip="Movement left this season: ${r0(a.mp)} of ${mpm}"><i style="width:${clamp(a.mp / mpm * 100, 0, 100)}%"></i></span><select onchange="A.stance('${a.id}',this.value)" data-tip="${esc('<b>Order of battle</b><br>Aggressive: +12% damage dealt, takes more.<br>Defensive: takes less, stays behind walls when attacked.')}">${['Balanced', 'Aggressive', 'Defensive'].map((n, i) => `<option value="${i}" ${a.st === i ? 'selected' : ''}>${n}</option>`).join('')}</select>${a.dest ? `<button onclick="A.halt('${a.id}')" data-tip="It is marching on standing orders. Stop it here.">Halt</button>` : ''}</div>`;
  if (own && s.siege && s.siege.f === me) h += `<div class="awsiege"><span class="war">Siege of ${W.P[a.city].name}: season ${s.siege.t} of ${siegeNeed(a.city)}</span><button class="pri" onclick="A.assault(${a.city})" data-tip="Storm the walls now. Bloody.">Assault</button></div>`;
  if (own && besiegedInside(a)) h += `<div class="awsiege"><span class="bad">Besieged: season ${s.siege.t} of ${siegeNeed(a.city)}</span><button class="pri" onclick="A.sally(${a.city})">Sally out</button></div>`;
  if (own && a.city == null && G.prov[a.p].o !== 'ind' && atWar(me, G.prov[a.p].o)) h += '<div class="awsiege"><span class="war">On enemy land: the nearest village burns each season.</span></div>';
  h += `<div class="hcards">${a.units.map((u, i) => { const T = UNITS[u.t]; return `<div class="ucard" data-i="${i}" ${own ? `onclick="this.classList.toggle('on')"` : ''} data-tip="${esc('<b>' + T.n + '</b> — ' + (T.c === 'inf' ? 'infantry' : T.c === 'cav' ? 'cavalry' : 'artillery') + '<br>' + u.men + ' men of 100' + (u.xp ? ' · experience ' + u.xp : '') + '<br>melee ' + T.m + ' · fire ' + T.f + ' · charge ' + T.ch + ' · defence ' + T.d + ' · morale ' + T.mo + (T.sg ? ' · siege ' + T.sg : '') + '<br>upkeep ' + T.up)}"><img src="${unitCard(u.t, a.f)}"><span class="xp">${'›'.repeat(Math.min(3, Math.ceil((u.xp || 0) / 2)))}</span><b>${u.men}</b><i style="width:${u.men}%"></i></div>`; }).join('')}</div>`;
  if (own) h += `<div class="awact"><button onclick="A.split('${a.id}')" data-tip="The highlighted units form a new army. Click unit cards to highlight them.">Detach</button><button ${a.units.length < 2 ? 'disabled' : ''} onclick="A.halve('${a.id}')" data-tip="Two equal halves, each with its share of foot, horse and guns. The general stays with this half.">Split in half</button><button class="danger" onclick="A.disband('${a.id}')" data-tip="Send the highlighted units home for good.">Disband</button></div><div class="dim small awhint">Right-click the land to march, a town to enter or besiege, an enemy to attack.</div>`;
  return h;
}
A.desel = () => { V.army = null; V.sel = null; V.vill = null; V.path = null; V.reachKey = null; refresh(); };
function renderPanel() {
  const me = G.player, el = $('panel'), ar = V.army && G.armies[V.army];
  if (V.sel != null && !ar) { const st = el.dataset.p === String(V.sel) ? el.scrollTop : 0; el.style.display = 'block'; el.dataset.p = V.sel; el.innerHTML = `<button class="xbtn" onclick="A.desel()" data-tip="Close (Esc)">${IC.close}</button>` + provHtml(V.sel); el.scrollTop = st; } else { el.style.display = 'none'; el.dataset.p = ''; }
}
function tipTable(title, parts, total, note) { const sg = v => (v >= 0 ? '+' : '−') + (Math.abs(v) % 1 ? Math.abs(v).toFixed(1) : Math.abs(v)); return `<b>${title}</b><table>${parts.map(x => `<tr class="${x[1] < 0 ? 'bad' : ''}"><td>${esc(x[0])}</td><td style="text-align:right">${sg(x[1])}</td></tr>`).join('')}${total != null ? `<tr class="tot"><td>Heading for</td><td style="text-align:right">${total}</td></tr>` : ''}</table>${note || ''}`; }
function orderTip(p) { const s = G.prov[p], t = orderTarget(p); return esc(tipTable('Public order: ' + r0(s.order), orderParts(p), r0(t), `Order moves a third of the way toward this each season. Below 50 income falls, below 30 it halves, below 22 the town may rise in revolt.`)); }
function popTip(p) { const s = G.prov[p], g = growthInfo(p), sl = slots(p), cap = G.prov[p].o !== 'ind' && F(G.prov[p].o).cap === p; return esc(`<b>Population ${s.pop.toFixed(1)}k</b><br>${g.rate ? 'Growing ' + (g.rate * 100).toFixed(2) + '% a season (+' + (s.pop * g.rate * 4).toFixed(2) + 'k a year)' + (() => { const gp = growthParts(p); return '<table>' + gp.add.map(x => `<tr><td>${x[0]}</td><td style="text-align:right">${x[1] >= 0 ? '+' : '−'}${Math.abs(x[1]).toFixed(2)}%</td></tr>`).join('') + gp.mul.map(x => `<tr><td>${x[0]}</td><td style="text-align:right">×${(1 + x[1]).toFixed(2)}</td></tr>`).join('') + '</table>'; })() : '<span class="bad">' + g.why + '</span>'}<br><b>Ceiling ${g.cap.toFixed(1)}k</b> = ${W.P[p].pop0.toFixed(1)}k at the start ×<table>${popCapParts(p).map(x => `<tr><td>${x[0]}</td><td style="text-align:right">${x[1].toFixed(2)}</td></tr>`).join('')}</table>Building slots: ${sl} of 10 — 3, one more for every 7k people${cap ? ', +2 for the capital' : ''}.${sl < 10 ? (g.next <= g.cap ? ' Next slot at ' + g.next + 'k.' : ' <span class="bad">The next slot needs ' + g.next + 'k, above the ceiling: build irrigation.</span>') : ''}`); }
function incomeTip(p) { const s = G.prov[p], P = W.P[p], f = s.o, fs = F(f), g = s.gov && G.chars[s.gov], r = ruler(f), i = provIncome(p), rows = []; const ord = s.order < 30 ? .5 : s.order < 50 ? .8 : 1, cc = fs.cap >= 0 ? (G.prov[fs.cap].b.court || 0) : 0, pc = v => (v >= 0 ? '+' : '−') + Math.abs(Math.round(v * 100)) + '%';
  rows.push(`Tax ${i.tax.toFixed(1)}: ${s.pop.toFixed(1)}k people × ${TAXN[fs.tax].toLowerCase()} rate`); if (s.b.farm) rows.push('&nbsp; irrigation ' + pc(.08 * s.b.farm)); if (fs.tech.survey) rows.push('&nbsp; Land Survey +12%'); if (fs.tech.taxcode) rows.push('&nbsp; Codified Taxation +8%'); if (advLvl(f, 'a_land')) rows.push('&nbsp; Husbandry ' + pc(advLvl(f, 'a_land') * .03)); if (cc) rows.push('&nbsp; court ' + pc(cc * .04)); if (g) rows.push('&nbsp; governor ' + pc(cst(g, 'adm') * .04 + ctr(g, 'taxg'))); if (r) rows.push('&nbsp; ruler ' + pc(cst(r, 'adm') * .015));
  rows.push(`Villages ${i.res.toFixed(1)}: ${P.vill.filter(v => !G.vill[v].d).length} of ${P.vill.length} working${s.b.works ? ', workshops ' + pc(.3 * s.b.works) : ''}`);
  rows.push(`Trade ${i.trade.toFixed(1)}: ${s.b.market ? 'market level ' + s.b.market + ', ' + partners(f) + ' trade partners' : 'no market'}${s.b.port ? ', port' : ''}`);
  if (ord < 1) rows.push(`<span class="bad">Low order: all income ${pc(ord - 1)}</span>`); if (s.siege) rows.push('<span class="bad">Under siege: −70%</span>'); const rz = razedShare(p); if (rz) rows.push(`<span class="bad">Burnt villages: ${pc(-.2 * rz)}</span>`);
  return esc('<b>Income of ' + P.name + '</b><br>' + rows.join('<br>')); }
function supplyTip(p, f, free) { const s = G.prov[p], P = W.P[p], own = s.o === f, n = unitsIn(p, f), sup = supplyOf(p, f), rows = [['Base', '6'], ['Population ' + s.pop.toFixed(1) + 'k', '+' + (s.pop / 2).toFixed(1)]]; if (s.b.farm) rows.push([BUILD.farm.n[s.b.farm - 1], '+' + s.b.farm * 2]); rows.push([own ? 'Our own land' : 'Foreign land', own ? '×1.6' : '×0.8']); if (G.season === 3 && P.ter === 'm' && !own) rows.push(['Winter in foreign mountains', '×0.5']);
  return esc(`<b>Supply in the district of ${P.name}</b><table>${rows.map(r => `<tr><td>${r[0]}</td><td style="text-align:right">${r[1]}</td></tr>`).join('')}<tr class="tot"><td>Units the land can feed</td><td style="text-align:right">${sup}</td></tr><tr><td>Our units here (all armies)</td><td style="text-align:right">${n}</td></tr></table>${free ? 'The general is a Quartermaster: his army never starves.' : n > sup ? '<span class="bad">Every unit loses 6% of its men each season.</span> Split the host between districts, move to a richer one, or build irrigation.' : 'Beyond this number every unit loses 6% of its men each season.'}`); }
function provHtml(p, brief) {
  const me = G.player, s = G.prov[p], P = W.P[p], own = s.o === me, fs = own ? F(me) : null; let h = '';
  h += `<h2>${P.name}${s.o !== 'ind' && F(s.o).cap === p ? ' ★' : ''}</h2><p>${fl(s.o)} · ${TER_NAME[P.ter]} · ${REL_NAME[P.rel]}<br>${RES[P.res][0]} · <span class="hov" data-tip="${popTip(p)}">population <b>${s.pop.toFixed(1)}k</b></span>${s.o !== 'ind' ? ` · <span class="hov" data-tip="${orderTip(p)}">order <b class="${s.order < 30 ? 'bad' : s.order > 60 ? 'good' : ''}">${r0(s.order)}</b></span>` : ''}</p>`;
  if (s.siege) h += `<p class="bad">Besieged by ${esc(fname(s.siege.f))} — season ${s.siege.t} of ${siegeNeed(p)}.</p>`;

  const as = Object.values(G.armies).filter(a => a.p === p); if (as.length) h += as.map(a => `<div class="row click" onclick="A.selArmy('${a.id}')">${sw(a.f)}${a.units.length} units <span class="dim">${a.city != null ? 'in town' : 'in the field'} · ${a.gen ? esc(G.chars[a.gen].n) + ' · ' : ''}strength ${r0(aStr(a))}</span></div>`).join('');
  if (brief) return h;
  if (!own) {
    h += `<p>${s.b.fort ? BUILD.fort.n[s.b.fort - 1] : 'Unwalled'} · garrison about <b>${r0(defStr(p, me))}</b></p><p>Buildings: ${Object.keys(s.b).map(b => bName(b, s.b[b], P.rel)).join(', ') || 'none'}</p>${razedShare(p) ? `<p class="bad">${P.vill.filter(i => G.vill[i].d).length} of ${P.vill.length} villages burnt.</p>` : ''}${typeof SIGHT_NAME !== 'undefined' && SIGHT_NAME[P.key] ? `<p class="dim">Sights: <span class="hl">${SIGHT_NAME[P.key]}</span></p>` : ''}<h3>Villages</h3>${P.vill.map(i => { const v = W.vill[i], st = G.vill[i]; return `<div class="bld vrow ${i === V.vill ? 'on' : ''}"><span>${esc(v.name)} <span class="dim">${RES[v.res][0]} ${'I'.repeat(st.l)}${st.d ? ' · burnt' : ''}</span></span></div>`; }).join('') || '<p class="dim">None.</p>'}${s.o === 'ind' ? '<p class="dim">A free district: it answers to no one, treats with no one, and is fair game for any army.</p>' : ''}`;
    if (s.o !== 'ind') h += `<div class="row"><button onclick="A.diplo('${s.o}')">Diplomacy</button><button onclick="A.agent(${p})" title="Send a courtier on a secret mission here">Send agent…</button></div>`;
    return h;
  }
  const inc = provIncome(p), g = s.gov && G.chars[s.gov];
  h += `<p><span class="hov" data-tip="${supplyTip(p, me)}">Supply: feeds <b>${supplyOf(p, me)}</b> units</span>${unitsIn(p, me) ? ' · ' + unitsIn(p, me) + ' here' : ''}</p>`;
  h += `<p class="hov" data-tip="${incomeTip(p)}">Income: tax <b>${r0(inc.tax)}</b> · villages <b>${r0(inc.res)}</b> · trade <b>${r0(inc.trade)}</b>${s.conq ? ` · <span class="bad">newly conquered (${s.conq})</span>` : ''}</p>`;
  h += `<div class="row"><select onchange="A.setGov(${p},this.value)" title="A governor adds tax (Stewardship) and order"><option value="">${g ? 'Governor: ' + esc(g.n) + ' ⚖' + cst(g, 'adm') : 'Appoint governor…'}</option>${freeChars(me).filter(c => c.role !== 'ruler' && c.id !== s.gov).map(c => `<option value="${c.id}">${esc(c.n)} ⚖${cst(c, 'adm')}${c.army ? ' (general)' : c.gov != null ? ' (governs ' + W.P[c.gov].name + ')' : ''}</option>`).join('')}${g ? '<option value="-">— remove —</option>' : ''}</select></div>`;
  h += `<h3>Villages</h3>` + P.vill.map(i => { const v = W.vill[i], st = G.vill[i]; return `<div class="bld vrow ${i === V.vill ? 'on' : ''}" data-tip="${esc('<b>' + v.name + '</b><br>' + (v.real ? VILL_NAME[v.res] : RES[v.res][0]) + ' · level ' + st.l + ' of 3<br><span class=dim>An enemy army on the land burns the nearest village each season; it is rebuilt once the enemy is gone. Workshops in the town raise the yield of all its villages.</span>')}"><span class="click" onclick="A.selVill(${i})">${esc(v.name)} <span class="dim">${RES[v.res][0]} ${'I'.repeat(st.l)}${st.d ? ' · burnt' : ' · +' + villOut(i).toFixed(1)}</span></span>${st.d ? `<button ${fs.gold < 50 ? 'disabled' : ''} onclick="A.vrep(${i})">Rebuild 50</button>` : st.l < 3 ? `<button ${fs.gold < VILL_COST[st.l] ? 'disabled' : ''} onclick="A.vimp(${i})">Improve ${VILL_COST[st.l]}</button>` : ''}</div>`; }).join('');
  h += `<h3>Buildings <span class="dim hov" data-tip="${popTip(p)}">${Object.keys(s.b).length}/${slots(p)} slots</span></h3>`;
  if (s.q) h += `<div class="card good">Building ${bName(s.q.b, (s.b[s.q.b] || 0) + 1, P.rel)} — ${s.q.t} season${s.q.t > 1 ? 's' : ''} left</div>`;
  for (const b in BUILD) {
    const lvl = s.b[b] || 0, B = BUILD[b], max = lvl >= B.n.length, why = max ? null : canBuild(p, b);
    if (!lvl && (why === 'Capital only' || why === 'Coastal only')) continue;
    h += `<div class="bld ${lvl ? 'has' : ''}" title="${esc(B.d)}"><span>${lvl ? bName(b, lvl, P.rel) : '<span class="dim">' + bName(b, 1, P.rel) + '</span>'}${lvl ? ' <span class="dim">' + 'I'.repeat(lvl) + '</span>' : ''}</span><span>${max ? '' : `<button ${why ? 'disabled' : ''} title="${esc(why || B.d)}" onclick="A.build(${p},'${b}')">${lvl ? '▲ ' + bName(b, lvl + 1, P.rel) : 'Build'} ${buildCost(me, b, lvl + 1, p)}</button>`}${lvl && !(s.q && s.q.b === b) ? `<button class="xb" title="Pull it down to free the slot (${demolishRefund(p, b)} gold recovered from the materials)" onclick="A.demolish(${p},'${b}')">✕</button>` : ''}</span></div>`;
  }
  h += `<h3>Recruit <span class="dim">${s.rec}/${1 + (s.b.barracks || 0)} this season</span></h3>`;
  for (const t of ROSTER[FACTIONS[me][3]]) { const T = UNITS[t], why = canRecruit(p, t); if (why && /Requires/.test(why) && T.t && !hasTech(me, T.t) && TECH[T.t].tier === 3) continue; h += `<div class="bld" title="${esc((why ? why + '. ' : '') + `melee ${T.m} fire ${T.f} charge ${T.ch} defence ${T.d} morale ${T.mo}${T.sg ? ' siege ' + T.sg : ''}`)}"><span>${T.c === 'inf' ? '🛡' : T.c === 'cav' ? '🐎' : '💥'} ${T.n} <span class="dim">upkeep ${T.up}</span></span><button ${why ? 'disabled' : ''} onclick="A.recruit(${p},'${t}')">${unitCost(me, t, p)}</button></div>`; }
  return h;
}
function bName(b, lvl, rel) { const r = rel === 'ar' ? 'ch' : rel; return b === 'faith' ? (FAITH_NAMES[r] || FAITH_NAMES.sh)[lvl - 1] : b === 'school' ? (SCHOOL_NAMES[r] || SCHOOL_NAMES.sh)[lvl - 1] : BUILD[b].n[lvl - 1]; }
function renderLog() { const n = G.notes.length, el = $('log'); el.className = V.logOpen ? '' : 'shut'; el.innerHTML = `<div class="lhead" onclick="V.logOpen=!V.logOpen;renderLog()"><span>This season${n ? ' · ' + n : ''}</span><span>${V.logOpen ? '▾' : '▸'}</span></div>` + (V.logOpen ? `<div class="lbody">${G.notes.slice(-40).map(x => `<div class="${x.c}">${x.m}</div>`).join('') || '<div class="dim">Nothing to report.</div>'}</div>` : ''); const b = el.querySelector('.lbody'); if (b) b.scrollTop = 1e6; }

// ---------- actions ----------
A.selArmy = id => { const a = G.armies[id]; if (!a) return; closeModal(); V.army = id; V.sel = null; V.vill = null; V.alist = false; V.reachKey = null; centerAt(a.x, a.y); refresh(); };
A.selVill = i => { V.vill = i; V.army = null; V.sel = W.vill[i].p; centerAt(W.vill[i].x, W.vill[i].y); refresh(); };
A.vimp = i => { improveVillage(i); mapDirty = true; refresh(); };
function burntVills(f) { const out = []; for (let i = 0; i < W.vill.length; i++) if (G.vill[i].d && G.prov[W.vill[i].p].o === f && !G.prov[W.vill[i].p].siege) out.push(i); return out.sort((a, b) => RES[W.vill[b].res][1] * G.vill[b].l - RES[W.vill[a].res][1] * G.vill[a].l); }
A.vrepAll = () => { let n = 0; const b = burntVills(G.player); for (const i of b) if (repairVillage(i)) n++; toast(n === b.length ? `${n} villages rebuilt.` : `${n} of ${b.length} villages rebuilt — the treasury is empty.`); mapDirty = true; refresh(); A.realm(); };
A.vrep = i => { repairVillage(i); mapDirty = true; refresh(); };
A.selProv = p => { closeModal(); V.vill = null; V.sel = p; V.army = null; center(p); refresh(); };
A.demolish = (p, b) => { const P = W.P[p], s = G.prov[p]; modal(`<h2>Pull down the ${bName(b, s.b[b], P.rel)}?</h2><p>The whole building in ${P.name} is demolished, at every level, and its slot becomes free. ${demolishRefund(p, b)} gold is recovered from the materials.</p><p class="dim">${esc(BUILD[b].d)}</p>`, [['Demolish', () => { demolish(p, b); mapDirty = true; }], ['Keep it', null]]); };
A.build = (p, b) => { startBuild(p, b); refresh(); };
A.recruit = (p, t) => { recruit(p, t); refresh(); };
A.setGen = (id, c) => { if (c) setGeneral(G.chars[c], G.armies[id]); refresh(); };
function govSel(p, realm) { const me = G.player, s = G.prov[p], g = s.gov && G.chars[s.gov]; return `<select class="${realm ? 'gsel' : ''}${g ? '' : ' none'}" onchange="A.setGov(${p},this.value,${realm ? 1 : 0})" title="A governor adds +4% tax and +1 order per point of Stewardship"><option value="">${g ? esc(g.n) + ' ⚖' + cst(g, 'adm') : realm ? '— appoint —' : 'Appoint governor…'}</option>${freeChars(me).filter(c => c.role !== 'ruler' && c.id !== s.gov).sort((a, b) => (!!(a.army || a.gov != null)) - (!!(b.army || b.gov != null)) || cst(b, 'adm') - cst(a, 'adm')).map(c => `<option value="${c.id}">${esc(c.n)} ⚖${cst(c, 'adm')}${c.army ? ' (general)' : c.gov != null ? ' (governs ' + W.P[c.gov].name + ')' : ''}</option>`).join('')}${g ? '<option value="-">— remove —</option>' : ''}</select>`; }
A.setGov = (p, c, realm) => { if (c === '-') { const g = G.chars[G.prov[p].gov]; if (g) freeChar(g); } else if (c) setGovernor(G.chars[c], p); refresh(); if (realm) A.realm(); };
A.stance = (id, v) => { G.armies[id].st = +v; };
A.assault = p => { assault(p); after(); };
A.sally = p => { sally(p); after(); };
A.joinMode = id => { V.join = true; toast('Now click the army to join.'); };
A.halt = id => { G.armies[id].dest = null; refresh(); };
const checked = () => [...document.querySelectorAll('.ucard.on')].map(x => +x.dataset.i);
A.halve = id => { const a = G.armies[id]; if (!a || a.units.length < 2) return; if (besiegedInside(a)) { toast('The army is shut inside the walls.'); return; } const ord = a.units.map((u, i) => i).sort((x, y) => (a.units[x].t < a.units[y].t ? -1 : a.units[x].t > a.units[y].t ? 1 : a.units[y].men - a.units[x].men)), take = {}; ord.forEach((i, k) => { if (k % 2) take[i] = 1; }); const b = mkArmy(a.f, a.p, []); b.x = a.x + (a.city == null ? 7 : 0); b.y = a.y; b.city = a.city; b.st = a.st; b.units = a.units.filter((u, i) => take[i]); a.units = a.units.filter((u, i) => !take[i]); b.mp = Math.min(a.mp, armyMP(b)); a.mp = Math.min(a.mp, armyMP(a)); V.reachKey = null; mapDirty = true; refresh(); toast(`Divided: ${a.units.length} and ${b.units.length} units.`); };
A.split = id => { const a = G.armies[id], ix = checked(); if (!ix.length || ix.length >= a.units.length) { toast('Click some (not all) unit cards to highlight them, then Detach.'); return; } const b = mkArmy(a.f, a.p, []); b.x = a.x + (a.city == null ? 7 : 0); b.y = a.y; b.city = a.city; b.units = a.units.filter((u, i) => ix.includes(i)); a.units = a.units.filter((u, i) => !ix.includes(i)); b.mp = Math.min(a.mp, armyMP(b)); a.mp = Math.min(a.mp, armyMP(a)); V.army = b.id; V.reachKey = null; refresh(); };
A.merge = id => { const a = G.armies[id]; if (a.city != null) { mergeArmies(a.city, a.f); V.army = armiesAt(a.city).find(x => x.f === a.f).id; } else for (const b of armiesOf(a.f)) if (b !== a && b.city == null && Math.hypot(b.x - a.x, b.y - a.y) < 16) mergeInto(a, b); V.reachKey = null; refresh(); };
A.disband = id => { const a = G.armies[id], ix = checked(); if (!ix.length) { toast('Click the unit cards to disband first.'); return; } a.units = a.units.filter((u, i) => !ix.includes(i)); if (!a.units.length) { destroyArmy(a); V.army = null; } refresh(); };
A.mode = m => { V.mode = m || 'pol'; mapDirty = true; refresh(); };
A.endTurn = () => {
  if (!G || G.over || $('modal').style.display === 'flex') return; const me = G.player;
  if (!F(me).res && !G.flags.resWarned) { G.flags.resWarned = 1; modal('<h2>Nothing is being studied</h2><p>Your scribes are idle. Choose something to learn in the Technology screen.</p>', [['Open Technology', () => A.tech()], ['End the season anyway', () => A.endTurn()]]); return; }
  $('busy').style.display = 'flex';
  setTimeout(() => { const before = {}; for (const id in G.armies) before[id] = [G.armies[id].x, G.armies[id].y]; try { endTurn(); save('auto'); gfxSeason(G.season); } catch (e) { console.error(e); toast('Error: ' + e.message); } $('busy').style.display = 'none'; if (V.army && !G.armies[V.army]) V.army = null; V.reachKey = null; mapDirty = true; let any = false; for (const id in G.armies) { const a = G.armies[id], b = before[id]; if (b && Math.hypot(a.x - b[0], a.y - b[1]) > 5) { startAnim(id, [b, [a.x, a.y]]); anims[id].dur = 700; any = true; } } refresh(); if (any) setTimeout(pump, 760); else pump(); }, 20);
};
function courtCap(f) { let pal = 0; for (const p of provsOf(f)) pal += G.prov[p].b.court || 0; return 3 + Math.floor(nProv(f) / 3) + pal; } // every palace we hold houses courtiers, not only the capital's
function courtCapTip(f) { let rows = [['Household', 3], ['Provinces (' + nProv(f) + ', one per three)', Math.floor(nProv(f) / 3)]]; for (const p of provsOf(f)) if (G.prov[p].b.court) rows.push([BUILD.court.n[G.prov[p].b.court - 1] + ' at ' + W.P[p].name, G.prov[p].b.court]); return esc(tipTable('Places at court', rows, courtCap(f), 'Hired men count against the places; your own family does not. Each palace level adds a place — also the palaces of capitals you have taken.')); }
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
  <div class="scroll tall"><table class="led wkt"><tr><th></th><th>Town</th><th>Pop</th><th>${dem ? 'Standing' : 'Now → next'}</th><th>Slots</th><th>${dem ? 'Recovered' : 'Cost'}</th></tr>${rows.join('') || `<tr><td colspan="6" class="dim">${dem ? 'No town has this building.' : 'No town can have this building.'}</td></tr>`}</table></div><p id="wksum" class="dim"></p>`, [[dem ? 'Demolish in ticked towns' : 'Build in ticked towns', () => A.wkGo()], ['Back to realm', () => A.realm()], ['Close', null]], { wide: 1, kind: 'works' });
  A.wkSum();
};
A.estPay = (k, v) => { estAll()[k].pay = v; refresh(); A.realm(); };
A.caravans = () => {
  const me = G.player, fs = F(me), cv = G.cv || [], bz = estV('bazaar');
  const rows = CARAVAN.map((C, i) => { const why = caravanWhy(i), g = caravanGain(i), o = G.prov[pid(C[1])].o; return `<tr class="${why ? 'dim' : ''}"><td><b>${C[0]}</b><br><span class="dim small">${C[6]}</span></td><td>${C[2]}</td><td>+${Math.round(g[0] * 100)}–${Math.round(g[1] * 100)}%</td><td>${Math.round(caravanRisk(i, 0) * 100)}% / ${Math.round(caravanRisk(i, 1) * 100)}%</td><td>${why ? `<span class="bad small">${why}</span>` : [100, 300, 600, 1200].map(a => `<button ${fs.gold < a ? 'disabled' : ''} onclick="A.cvGo(${i},${a},0)" title="Without guards">${a}</button><button ${fs.gold < a * 1.1 ? 'disabled' : ''} onclick="A.cvGo(${i},${a},1)" title="With hired guards: +10% cost, the risk more than halves">+⚔</button>`).join(' ')}</td></tr>`; }).join('');
  modal(`${artImg('caravan', 1)}<h2>Caravans</h2><p class="dim">Your merchants fit out a caravan with your gold; it comes home after the given seasons with a profit — unless raiders find it. Bazaar favour (${r0(bz)}) raises the profit, lowers the risk and opens the long roads. ${cv.length}/${caravanMax()} caravans are out; a Bazaar in the capital and Caravanserais in the towns allow more.</p>
  <table class="led cvt"><tr><th>Road</th><th>Seasons</th><th>Profit</th><th>Risk plain / guarded</th><th>Send goods worth</th></tr>${rows}</table>
  ${cv.length ? `<h3>On the road</h3>${cv.map(c => `<div class="bld"><span>${CARAVAN[c.d][0]} · ${c.g} gold${c.guard ? ' · guarded' : ''}</span><span class="dim">home in ${c.t} season${c.t > 1 ? 's' : ''}</span></div>`).join('')}` : ''}`, [['Back to realm', () => A.realm()], ['Close', null]], { wide: 1, kind: 'cv' });
};
A.cvGo = (i, a, g) => { if (caravanSend(i, a, g)) toast(`A caravan sets out for ${CARAVAN[i][0]}.`); refresh(); A.caravans(); };
A.auto = (k, v) => { if (!G.auto) G.auto = { plan: '', keep: 500 }; G.auto[k] = v; A.realm(); };
A.wkTicked = () => [...document.querySelectorAll('input.wk:checked')].map(e => [+e.dataset.p, +e.dataset.c]);
A.wkAll = on => { for (const e of document.querySelectorAll('input.wk')) if (!e.disabled) e.checked = !!on; A.wkSum(); };
A.wkSum = () => { const t = A.wkTicked(), sum = t.reduce((a, x) => a + x[1], 0), g = F(G.player).gold, m = $('wksum'); if (!m) return; m.innerHTML = !t.length ? 'Tick the towns.' : WK.mode === 'dem' ? `${t.length} towns ticked · <b>${sum}</b> gold recovered. Every level of the building is pulled down.` : `${t.length} towns ticked · cost <b class="${sum > g ? 'bad' : ''}">${sum}</b> of ${r0(g)} gold in the treasury${sum > g ? ' — the largest towns are served first, the rest are left out' : ''}.`; };
A.wkGo = () => {
  const t = A.wkTicked(), b = WK.b; if (!t.length) { A.works(); toast('No towns ticked.'); return; }
  if (WK.mode === 'dem') { modal(`<h2>Pull down ${t.length} buildings?</h2><p>${esc(BUILD[b].n.join(' / '))} in: ${t.map(x => W.P[x[0]].name).join(', ')}.</p><p class="dim">Every level is demolished and the slot becomes free.</p>`, [['Demolish', () => { let n = 0; for (const [p] of t) if (demolish(p, b)) n++; mapDirty = true; refresh(); A.works(); toast(`${n} buildings pulled down.`); }], ['Keep them', () => A.works()]]); return; }
  let n = 0; for (const [p] of t) if (startBuild(p, b)) n++; mapDirty = true; refresh(); A.works(); toast(n === t.length ? `Work begun in ${n} towns.` : `Work begun in ${n} of ${t.length} towns — the treasury is empty.`);
};
// ---- realm ----
A.realm = (tab, filt) => {
  const me = G.player, fs = F(me), i = income(me), ps = provsOf(me).sort((a, b) => G.prov[b].pop - G.prov[a].pop);
  modal(`<h2>${fl(me)}</h2><div class="cols"><div><h3>Treasury per season</h3><table class="led">
  <tr><td>Taxes</td><td>${r0(i.tax)}</td></tr><tr><td>Produce</td><td>${r0(i.res)}</td></tr><tr><td>Trade <span class="dim">(${partners(me)} partners)</span></td><td>${r0(i.trade)}</td></tr><tr><td>Court revenues</td><td>${r0(i.base)}</td></tr>
  ${i.cor ? `<tr class="bad"><td>Lost to corruption <span class="dim">(${nProv(me)} provinces, reach ${adminCap(me)})</span></td><td>−${r0(i.cor * 100)}%</td></tr>` : ''}
  ${i.tribIn ? `<tr><td>Tribute from vassals</td><td>${r0(i.tribIn)}</td></tr>` : ''}${i.tribOut ? `<tr class="bad"><td>Tribute to ${esc(fname(fs.over))}</td><td>−${r0(i.tribOut)}</td></tr>` : ''}
  <tr class="bad"><td>Army upkeep</td><td>−${r0(i.up)}</td></tr><tr class="bad"><td>Stipends</td><td>−${r0(i.sal)}</td></tr>${i.est ? `<tr class="bad"><td>Patronage of ulema, bazaar and pen</td><td>−${r0(i.est)}</td></tr>` : ''}<tr class="tot"><td>Net</td><td>${r0(i.net)}</td></tr></table>
  ${(() => { const b = burntVills(me); return b.length ? `<h3>Burnt villages</h3><div class="row"><button ${fs.gold < 50 ? 'disabled' : ''} onclick="A.vrepAll()" title="50 gold each; if the treasury is short, the richest villages are rebuilt first">Rebuild all ${b.length} (${b.length * 50})</button></div>` : ''; })()}
  ${estOn(me) ? `<h3>Pillars of the realm</h3><p class="dim small">Men of faith, men of trade and men of the pen: three bodies of men whose favour (0–100) you buy with a seasonal payment and earn with buildings and decisions. Hover a name to see what moves it.</p>${Object.keys(EST).map(k => { const e = estAll()[k], tg = estTarget(k), fx = k === 'ulema' ? `order ${estOrder(me) >= 0 ? '+' : ''}${estOrder(me)}, schools ${estSchool(me) >= 0 ? '+' : ''}${Math.round(estSchool(me) * 100)}%` : k === 'bazaar' ? `trade ${estTrade(me) >= 0 ? '+' : ''}${Math.round(estTrade(me) * 100)}%, ${caravanMax()} caravans` : `prestige +${estPres(me).toFixed(1)}/yr, loyalty ${estLoy(me) >= 0 ? '+' : ''}${Math.round(estLoy(me))}, knowledge +${estKnow(me).toFixed(1)}`; return `<div class="estrow"><span class="hov" data-tip="${esc(tipTable(EST[k].n + ': favour ' + r0(e.v), estTargetParts(k), r0(tg), EST[k].d + ' Favour moves an eighth of the way to this each season.'))}"><b>${EST[k].n}</b> <span class="ebar"><i style="width:${e.v}%"></i><u style="left:${tg}%"></u></span> <b class="${e.v < 25 ? 'bad' : e.v >= 60 ? 'good' : ''}">${r0(e.v)}</b></span><span class="dim small">${fx}</span><select onchange="A.estPay('${k}',+this.value)" title="How much the treasury pays these men every season. More pay raises its favour (the pale mark on the bar is where favour is heading) by +${EST_PAYT[1]} / +${EST_PAYT[2]} / +${EST_PAYT[3]}.">${EST_PAY.map((n, i) => `<option value="${i}" ${e.pay === i ? 'selected' : ''}>${i ? 'Pay: ' + n.toLowerCase() + ', −' + r0(EST_PAYC[i] * estUnit(me)) + ' gold a season' : 'Pay nothing'}</option>`).join('')}</select></div>`; }).join('')}<div class="row"><button onclick="A.caravans()" title="Fit out trading caravans: gold goes out, more comes back — if the road is kind">Caravans (${(G.cv || []).length}/${caravanMax()})…</button>${compactBonus(me) ? `<span class="good small">Well-governed realm: +${compactBonus(me) * 2}% tax, +${compactBonus(me)} order</span>` : ''}</div>` : ''}
  <h3>Public works</h3><div class="row"><button onclick="A.works()" title="Pick a building and tick the towns: build, upgrade or pull down in many towns at once">Build or demolish in many towns…</button></div>
  <div class="row" title="At the end of each season the naibs start one building in every idle town, following the plan, lowest levels first; a restless town gets a house of prayer first. They never spend the reserve."><span>Naibs build on their own:</span><select onchange="A.auto('plan',this.value)">${[['', 'No — I decide'], ['bal', 'Balanced'], ['eco', 'Economy'], ['ord', 'Order'], ['mil', 'Military']].map(x => `<option value="${x[0]}" ${((G.auto || {}).plan || '') === x[0] ? 'selected' : ''}>${x[1]}</option>`).join('')}</select><span>keep</span><select onchange="A.auto('keep',+this.value)">${[0, 200, 500, 1000, 2000, 5000].map(v => `<option value="${v}" ${((G.auto || {}).keep == null ? 500 : G.auto.keep) === v ? 'selected' : ''}>${v} gold</option>`).join('')}</select></div>
  <h3>Taxation</h3><div class="row">${TAXN.map((n, k) => `<button class="${fs.tax === k ? 'pri' : ''}" onclick="A.tax(${k})" title="Income ×${TAXM[k]}, order ${TAXO[k] >= 0 ? '+' : ''}${TAXO[k]}">${n}</button>`).join('')}</div>
  <p class="dim">Administrative reach: ${adminCap(me)} provinces. Beyond it, corruption and unrest grow. Raise it with the Divan, Naibs, the court and an able ruler.</p></div>
  <div><h3>Provinces</h3><div class="scroll"><table class="led"><tr><th>Province</th><th>Pop</th><th>Order</th><th>Income</th><th>Governor</th><th></th></tr>${ps.map(p => { const s = G.prov[p], x = provIncome(p); return `<tr class="click" onclick="A.selProv(${p})"><td>${W.P[p].name}${fs.cap === p ? ' ★' : ''}</td><td>${s.pop.toFixed(1)}</td><td class="${s.order < 30 ? 'bad' : ''}">${r0(s.order)}</td><td>${r0(x.tax + x.res + x.trade)}</td><td onclick="event.stopPropagation()">${govSel(p, 1)}</td><td class="dim">${s.q ? '🔨' : ''}${s.siege ? '⚔' : ''}</td></tr>`; }).join('')}</table></div></div></div>`, [['Close', null]], { wide: 1, kind: 'realm' });
};
A.tax = k => { F(G.player).tax = k; A.realm(); refresh(); };
// ---- court ----
A.court = () => {
  const me = G.player, fs = F(me), cs = charsOf(me).sort((a, b) => (b.role === 'ruler') - (a.role === 'ruler') || (b.id === fs.heir) - (a.id === fs.heir) || a.born - b.born), cap = courtCap(me);
  const adults = cs.filter(c => age(c) >= 16 && !c.fam).length;
  modal(`<h2>The Court of ${esc(fname(me))}</h2><p class="dim">Everyone who can lead an army, govern a town or go on a mission is listed here — your family and the men you have taken into service (<span class="hov" data-tip="${courtCapTip(me)}">${adults} of ${cap} places filled</span>). One man holds one post at a time.</p><p class="dim">⚔ Command wins battles · ⚖ Stewardship fills the treasury where he governs · 🗝 Cunning serves in diplomacy and secret missions. Generals earn renown in battle and learn new skills.</p>
  <div class="scroll tall">${cs.map(c => {
    const kid = age(c) < 16, post = c.role === 'ruler' ? FACTIONS[me][5] : c.id === fs.heir ? 'Heir' : c.fam ? 'Family' : 'Courtier';
    const job = c.mis ? `On a mission in ${esc(fname(c.mis.f))} (${c.mis.t})` : c.army && G.armies[c.army] ? `Leads the army at ${W.P[G.armies[c.army].p].name}` : c.gov != null ? `Governs ${W.P[c.gov].name}` : kid ? 'A child' : 'At court';
    return `<div class="card pcard"><img class="port sm click" src="${portrait(c)}" alt="" title="Open his page" onclick="A.char('${c.id}','court')"><div class="pbody"><div class="row"><span>${charLine(c)} <span class="tag2">${post}</span> ${traitTags(c)}</span><span class="sp"></span>${!c.fam ? `<span class="${c.loy < 30 ? 'bad' : 'dim'}" title="Loyalty">♥${r0(c.loy)}</span>` : ''}</div>
    <div class="row dim"><span>${job} · level ${c.lvl}</span><span class="sp"></span>${kid ? '' : `${c.id !== fs.heir && c.fam && c.role !== 'ruler' ? `<button onclick="A.heir('${c.id}')">Name heir</button>` : ''}${!c.fam ? `<button onclick="A.gift('${c.id}')" title="50 gold: +15 loyalty">Reward</button><button onclick="A.dismiss('${c.id}')">Dismiss</button>` : ''}${c.army || c.gov != null ? `<button onclick="A.recall('${c.id}')">Recall</button>` : ''}`}</div></div></div>`;
  }).join('')}</div>`, [...[['captain', 'Hire a captain', 'A soldier: strong Command, to lead an army', { cmd: [4, 7], adm: [1, 4], cun: [1, 4] }], ['steward', 'Hire a steward', 'An administrator: strong Stewardship, to govern a town', { cmd: [1, 3], adm: [5, 8], cun: [2, 5] }], ['agent', 'Hire an agent', 'A man of secrets: strong Cunning, for missions abroad', { cmd: [1, 3], adm: [2, 4], cun: [5, 8] }]].map(o => [o[1] + ' (150)', adults >= cap ? null : () => { if (fs.gold < 150) { toast('Not enough gold.'); A.court(); return; } fs.gold -= 150; const c = mkChar(me, { cmd: ri(...o[3].cmd), adm: ri(...o[3].adm), cun: ri(...o[3].cun) }); toast(`${c.n} enters your service.`); A.court(); }, adults >= cap ? 'Your court is full. Enlarge your palace, hold the palaces of conquered capitals, or win more provinces.' : o[2]]), ['Close', null]], { wide: 1, kind: 'court' });
};
A.heir = id => { F(G.player).heir = id; A.court(); };
A.gift = id => { const fs = F(G.player), c = G.chars[id]; if (fs.gold < 50) return toast('Not enough gold.'); fs.gold -= 50; c.loy = Math.min(100, c.loy + 15); A.court(); refresh(); };
A.dismiss = id => { const c = G.chars[id]; freeChar(c); c.alive = false; A.court(); refresh(); };
A.recall = id => { freeChar(G.chars[id]); A.court(); refresh(); };
A.agent = p => {
  const me = G.player, tf = G.prov[p].o, cs = freeChars(me).filter(c => c.role !== 'ruler');
  if (!cs.length) { toast('No courtier is free to go.'); return; }
  modal(`<h2>A secret mission to ${W.P[p].name}</h2><p>${fl(tf)}</p><p>Who goes? <select id="agc">${cs.sort((a, b) => cst(b, 'cun') - cst(a, 'cun')).map(c => `<option value="${c.id}">${esc(c.n)} 🗝${cst(c, 'cun')}${c.army ? ' (general)' : c.gov != null ? ' (governor)' : ''}</option>`).join('')}</select></p>
  ${Object.keys(MISSIONS).map(k => { const M = MISSIONS[k]; return `<div class="bld" title="${esc(M.d)}"><span><b>${M.n}</b> <span class="dim">${M.t} seasons — ${M.d}</span></span><button onclick="A.mission('${k}','${tf}',${p})">${M.cost}</button></div>`; }).join('')}
  <p class="dim">Chance depends on the agent's Cunning against their ruler's; a Network of Informers helps. A failed agent may lose his head.</p>`, [['Cancel', null]]);
};
A.mission = (k, tf, p) => { const c = G.chars[$('agc').value]; const ch = missionChance(c, k, tf); if (!startMission(c, k, tf, p)) return toast('Not enough gold.'); closeModal(); toast(`${c.n} sets out (${r0(ch * 100)}% chance).`); refresh(); };
// ---- diplomacy ----
A.diplo = (sel, prov) => {
  if (prov != null) V.dprov = prov; else if (sel == null || V.dprov == null || G.prov[V.dprov].o !== sel) V.dprov = null;
  const me = G.player, nb = neighborsOf(me), fs = Object.keys(G.fac).filter(f => f !== me && f !== 'ind' && alive(f));
  const st = f => atWar(f, me) ? 0 : vassalOf(f, me) || vassalOf(me, f) ? 1 : allied(f, me) ? 2 : nb.includes(f) ? 3 : 4;
  fs.sort((a, b) => st(a) - st(b) || fname(a).localeCompare(fname(b))); if (!sel || !alive(sel)) sel = fs[0];
  const tags = f => (atWar(f, me) ? '<span class="tag war">War</span>' : '') + (vassalOf(f, me) ? '<span class="tag">Our vassal</span>' : '') + (vassalOf(me, f) ? '<span class="tag">Overlord</span>' : '') + (allied(f, me) ? '<span class="tag">Ally</span>' : '') + (trading(f, me) ? '<span class="tag2">Trade</span>' : '') + ((G.truce[K(f, me)] || 0) > G.turn ? '<span class="tag2">Truce</span>' : '');
  const r = ruler(sel), my = fStr(me), th = fStr(sel), wk = K(me, sel);
  const acts = []; const ask = (t, label, tip, arg) => { const w = wouldAccept(t, me, sel, arg); acts.push(`<button class="${w === 1 ? '' : 'no'}" title="${esc((tip || '') + (w === 1 ? ' They will accept.' : ' ' + w))}" onclick="A.dip('${t}','${sel}',${arg || 0})">${label}</button>`); };
  const act = (t, label, tip) => acts.push(`<button title="${esc(tip || '')}" onclick="A.dip('${t}','${sel}')">${label}</button>`);
  if (atWar(sel, me)) { ask('peace', 'Offer peace', 'White peace.'); ask('tribute', 'Demand 200 gold for peace', '', 200); ask('subdue', 'Demand submission', 'They become our vassal.'); ask('protect', 'Submit to them', 'We become their vassal.'); }
  else {
    if (vassalOf(me, sel)) act('break', 'Renounce allegiance', 'End our vassalage. They may well march on us.');
    else if (vassalOf(sel, me)) act('free', 'Release vassal', '');
    else { act('war', 'Declare war', (G.truce[wk] || 0) > G.turn ? 'This breaks a truce: prestige and every relation suffer.' : ''); ask('vassalize', 'Demand vassalage', 'Without war — only the very weak accept.'); ask('protect', 'Offer our allegiance', 'Become their vassal: protection, and a share of their knowledge, for 15% of our revenue.'); }
    if (trading(sel, me)) act('cancelTrade', 'End trade', ''); else ask('trade', 'Propose trade', 'More trade income, and a channel for foreign technologies.');
    if (allied(sel, me)) act('cancelAlly', 'Break alliance', ''); else if (!vassalOf(sel, me) && !vassalOf(me, sel)) ask('ally', 'Propose alliance', '');
    if (!friendly(sel, me)) { if (hasPass(me, sel)) acts.push(`<button disabled title="Our armies may cross their land.">Passage until ${1748 + (G.pass[wk] >> 2)}</button>`); else ask('pass', 'Request passage (100)', 'Our armies may cross their land for five years. Allies, vassals and our overlord let us through without asking.'); }
    ask('marry', 'Arrange a marriage (150)', '+25 relations.'); act('gift', 'Send gifts (100)', '+12 relations.'); ask('mission', 'Request a military mission (300)', 'Foreign officers and craftsmen for four years: foreign technologies at full speed.');
  }
  const sw2 = G.swar[wk] > G.turn ? `<p class="bad">This war is bound to great events and will end with the treaty of ${1748 + (G.swar[wk] >> 2)}.</p>` : '';
  modal(`<h2>Diplomacy</h2><div class="cols"><div class="scroll tall flist">${fs.map(f => `<div class="row click ${f === sel ? 'on' : ''}" onclick="A.diplo('${f}')">${sw(f)}<span>${esc(fname(f))}</span><span class="sp"></span>${tags(f)}<b class="${rel(f, me) < -20 ? 'bad' : rel(f, me) > 20 ? 'good' : ''}">${r0(rel(f, me))}</b></div>`).join('')}</div>
  <div><h3>${fl(sel)} ${tags(sel)}</h3><div class="dhead">${r ? `<img class="port click" src="${portrait(r)}" alt="" title="Open his page" onclick="A.char('${r.id}','diplo')">` : ''}<img class="dflag" src="${flagURL(sel)}" alt=""><p>${r ? charLine(r) + '<br>' + traitTags(r) : ''}</p></div>
  <p>${nProv(sel)} provinces · capital ${F(sel).cap >= 0 ? W.P[F(sel).cap].name : '—'} · ${REL_NAME[FACTIONS[sel][2]]} · ${Object.keys(F(sel).tech).length} technologies<br>Relations: <b>${r0(rel(sel, me))}</b> · Strength: theirs <b>${r0(th)}</b> / ours <b>${r0(my)}</b>${F(sel).over ? '<br>Vassal of ' + fl(F(sel).over) : ''}${vassalsOf(sel).length ? '<br>Vassals: ' + vassalsOf(sel).map(fname).join(', ') : ''}<br>At war with: ${enemiesOf(sel).map(fname).join(', ') || 'no one'}</p>${sw2}
  ${V.dprov != null && G.prov[V.dprov].o === sel ? (() => { const p = V.dprov, s = G.prov[p], P = W.P[p]; return `<div class="card dprov"><div class="row"><b>${P.name}${F(sel).cap === p ? ' ★' : ''}</b><span class="dim">the district you clicked · ${TER_NAME[P.ter]} · ${REL_NAME[P.rel]} · ${PPL_NAME[peopleOf(p)]} people</span></div><div class="row"><span>${s.b.fort ? BUILD.fort.n[s.b.fort - 1] : 'Unwalled'}</span><span>· garrison about <b>${r0(defStr(p, me))}</b></span><span>· population <b>${s.pop.toFixed(1)}k</b></span><span>· order <b class="${s.order < 30 ? 'bad' : s.order > 60 ? 'good' : ''}">${r0(s.order)}</b></span>${s.siege ? `<span class="bad">· besieged by ${esc(fname(s.siege.f))}</span>` : ''}</div><div class="row dim small">${Object.keys(s.b).map(b => bName(b, s.b[b], P.rel)).join(' · ') || 'no buildings'}</div><div class="row"><button onclick="A.agent(${p})" data-tip="Send a courtier on a secret mission to this district">Send an agent here…</button><button onclick="A.selProv(${p})">Show on the map</button></div></div>`; })() : ''}
  <div class="acts">${acts.join('')}</div><p class="dim" id="dmsg">Hover an option to see whether they would agree. Your ruler's Cunning sways every negotiation.</p>
  <button onclick="A.selProv(${F(sel).cap >= 0 ? F(sel).cap : 0})">Show on map</button></div></div>`, [['Close', null]], { wide: 1, kind: 'diplo' });
};
A.dip = (t, f, arg) => {
  const go = () => { const r = doDiplo(t, f, arg); A.diplo(f); const m = $('dmsg'); if (m && r && r.msg) { m.textContent = r.msg; m.className = r.ok ? 'good' : 'bad'; } mapDirty = true; refresh(); };
  if (t === 'war' || t === 'protect' || t === 'break') { const q = { war: `Declare war on ${fname(f)}?`, protect: `Become a vassal of ${fname(f)}?`, break: `Renounce ${fname(f)}?` }[t]; modal(`<h2>${q}</h2><p class="dim">${t === 'war' ? 'Their allies and overlord will stand with them.' : t === 'protect' ? 'We will pay 15% of our revenue and follow them into their wars.' : ''}</p>`, [['Yes', go], ['No', () => A.diplo(f)]]); } else go();
};
// ---- technology ----
A.tech = () => {
  const me = G.player, fs = F(me), kr = knowRate(me), col = br => Object.keys(TECH).filter(t => TECH[t].br === br).map(t => {
    const T = TECH[t], known = fs.tech[t], ok = reqOk(me, t), sp = techSpeed(me, t), pr = fs.tp[t] || 0, cur = fs.res === t, turns = Math.ceil((T.cost - pr) / (kr * sp));
    return `<div class="tech ${known ? 'known' : cur ? 'cur' : ok ? 'avail' : 'locked'}" ${!known && ok ? `onclick="A.research('${t}')"` : ''} title="${esc(T.d + (T.req ? ' Requires: ' + T.req.map(x => TECH[x].n).join(', ') + '.' : ''))}">
    <b>${T.n}</b> <span class="tier t${T.tier}">${['', 'native', 'borrowed', 'foreign'][T.tier]}</span><br><span class="dim">${T.d}</span>
    ${known ? '' : `<div class="bar"><i style="width:${Math.min(100, pr / T.cost * 100)}%"></i></div><span class="dim">${r0(pr)}/${T.cost}${ok ? ` · ~${turns} seasons` : ' · needs ' + T.req.filter(x => !fs.tech[x]).map(x => TECH[x].n).join(', ')}${sp < 1 ? ` · <b class="bad">no source: ×${sp}</b>` : T.tier > 1 ? ' · <span class="good">source found</span>' : ''}</span>`}</div>`;
  }).join('');
  modal(`<h2>Knowledge and the Borrowed Arts</h2><p>Knowledge: <b>+${kr.toFixed(1)}</b> per season${fs.know > 1 ? ` · ${r0(fs.know)} banked` : ''}${fs.spec > G.turn ? ` · <span class="good">foreign mission at court for ${fs.spec - G.turn} more seasons</span>` : ''}</p>
  <p class="dim">There are no universities here. <b>Native</b> arts can be studied by your own ulema and scribes. <b>Borrowed</b> and <b>foreign</b> arts crawl unless you have a <i>source</i>: a trade partner, ally, overlord or vassal who already knows them, a military mission (Diplomacy), or a Foreign Quarter in your capital. Agents can steal progress outright; victories over better-armed foes teach something too. Madrasas, the court and a cunning ruler raise Knowledge.</p>
  <div class="cols3"><div><h3>⚔ Arms</h3>${col('mil')}${advCol('mil')}</div><div><h3>💰 Trade &amp; Crafts</h3>${col('eco')}${advCol('eco')}</div><div><h3>⚖ Court &amp; Law</h3>${col('sta')}${advCol('sta')}</div></div>`, [['Close', null]], { wide: 2, kind: 'tech' });
};
function TI(t) { return TECH[t] || { n: ADV[t].n + ' ' + (advLvl(G.player, t) + 1), cost: advCost(G.player, t), d: ADV[t].d }; }
function advCol(br) { const me = G.player, fs = F(me), kr = knowRate(me); return Object.keys(ADV).filter(k => ADV[k].br === br).map(k => { const lv = advLvl(me, k), c = advCost(me, k), pr = fs.tp[k] || 0, cur = fs.res === k; return `<div class="tech ${cur ? 'cur' : 'avail'}" onclick="A.research('${k}')" title="${esc(ADV[k].d)}"><b>${ADV[k].n}</b> <span class="tier t1">endless · level ${lv}</span><br><span class="dim">${ADV[k].d}</span><div class="bar"><i style="width:${Math.min(100, pr / c * 100)}%"></i></div><span class="dim">${r0(pr)}/${c} · ~${Math.ceil((c - pr) / Math.max(.1, kr))} seasons · each level costs 30% more</span></div>`; }).join(''); }
A.research = t => { const fs = F(G.player); fs.res = t; if (fs.know > 0) { fs.tp[t] = (fs.tp[t] || 0) + fs.know; fs.know = 0; checkTech(G.player, t); } A.tech(); refresh(); };
// ---- chronicle ----
A.chron = tab => {
  const me = G.player, fs = F(me), qs = questsFor(me); tab = tab || 'q';
  const cond = c => Object.keys(c).map(k => { const v = c[k]; return { own: () => 'hold ' + v.map(n => W.P[pid(n)].name).join(', '), n: () => v + ' provinces', b: () => bName(v[1], v[2], 'sh') + (v[0] === '*' ? '' : ' at ' + W.P[pid(v[0])].name), tech: () => TECH[v].n, techs: () => v + ' technologies', vassals: () => v + ' vassals', sub: () => 'subject ' + v.map(fname).join(', '), ally: () => fname(v) + ' as ally or vassal', indep: () => 'independent', year: () => 'the year ' + v, wins: () => v + ' victories', winsVs: () => 'a victory over ' + fname(v[0]), units: () => v + ' units', trade: () => v + ' trade partners', tradeWith: () => 'trade with ' + fname(v), rel: () => 'relations ' + v[1] + ' with ' + fname(v[0]), flag: () => 'a deed of history', pop: () => W.P[pid(v[0])].name + ' at ' + v[1] + 'k', dead: () => fname(v) + ' destroyed', pres: () => v + ' prestige' }[k](); }).join(' · ');
  let body;
  if (tab === 'q') body = qs.map(q => { const s = fs.q[q[0]], hid = q[5] && G.year < q[5] && !s; return hid ? '' : `<div class="card ${s === 'done' ? 'good' : s === 'fail' ? 'fail' : ''}"><b>${s === 'done' ? '✦ ' : s === 'fail' ? '✗ ' : '○ '}${esc(q[1])}</b>${q[6] && !s ? ` <span class="tag war">by ${q[6]}</span>` : ''}<br>${esc(q[2])}<br><span class="dim">${cond(q[3])}</span></div>`; }).join('');
  else if (tab === 'h') body = G.log.filter(l => l.c === 'hist' || l.c === 'war').slice(-150).reverse().map(l => `<div class="${l.c}"><span class="dim">${1748 + (l.t >> 2)}</span> ${esc(l.m)}</div>`).join('');
  else body = Object.keys(G.fac).filter(f => alive(f) && f !== 'ind').map(f => [f, score(f)]).sort((a, b) => b[1] - a[1]).map((x, i) => `<div class="row ${x[0] === me ? 'on' : ''}">${i + 1}. ${fl(x[0])}<span class="sp"></span>${nProv(x[0])} prov · <b>${x[1]}</b></div>`).join('');
  modal(`<h2>The Chronicle of ${esc(fname(me))}</h2><div class="row">${[['q', 'Deeds to be done'], ['h', 'Annals'], ['s', 'The powers ranked']].map(t => `<button class="${tab === t[0] ? 'pri' : ''}" onclick="A.chron('${t[0]}')">${t[1]}</button>`).join('')}<span class="sp"></span><span>Score <b>${score(me)}</b></span></div><div class="scroll tall">${body}</div>`, [['Close', null]], { wide: 1, kind: 'chron' });
};
// ---- menu / saves ----
function save(slot) { try { localStorage.setItem('kh_save_' + slot, JSON.stringify(G)); return true; } catch (e) { return false; } }
function load(slot) { try { const s = localStorage.getItem('kh_save_' + slot); if (!s) return false; const g = JSON.parse(s); if (!saveOk(g)) return false; G = g; return true; } catch (e) { return false; } }
function saveOk(g) { if (!g || !g.prov || !g.fac || (g.v !== 2 && g.v !== 3) || g.prov.length !== W.P.length) return false; if (!g.vill || g.vill.length !== W.vill.length) g.vill = W.vill.map(() => ({ l: 1, d: 0 })); g.v = 3; return true; }
function saveInfo(slot) { try { const s = localStorage.getItem('kh_save_' + slot); if (!s) return null; const m = s.match(/"turn":(\d+)/), p = s.match(/"player":"(\w+)"/); return p ? `${fname(p[1])}, ${SEASONS[m[1] % 4]} ${1748 + (m[1] >> 2)}` : null; } catch (e) { return null; } }
A.menu = () => {
  modal(`<h2>Menu</h2>${[1, 2, 3].map(i => `<div class="bld"><span>Slot ${i}: <span class="dim">${saveInfo(i) || 'empty'}</span></span><span><button onclick="A.save(${i})">Save</button><button ${saveInfo(i) ? '' : 'disabled'} onclick="A.load(${i})">Load</button></span></div>`).join('')}
  <div class="row"><button onclick="A.exp()">Export save to file</button><button onclick="$('imp').click()">Import save from file</button></div>
  <p class="dim">The game saves itself at the end of every season.</p>
  <h3>Graphics</h3><div class="row">${QUAL.map((q, i) => `<button class="${GFX.q === i ? 'pri' : ''}" onclick="A.qual(${i})" title="${['No shadows, thinner woods, lower resolution: coolest and longest on battery', 'Shadows and full woods at moderate resolution', 'Sharp shadows at full Retina resolution'][i]}">${q.n}</button>`).join('')}<button class="${GFX.anim ? 'pri' : ''}" onclick="A.living()" title="Caravans, riders, shepherds, eagles and boats move about and banners stir. The picture redraws all the time, so it uses more battery.">Living land: ${GFX.anim ? 'on' : 'off'}</button></div>
  <p class="dim">Changing the quality saves the game and reloads the page.</p>`, [['Resume', null], ['How to play', () => A.help()], ['Quit to main menu', () => { started = false; showMenu(); }]]);
};
A.qual = i => { try { localStorage.setItem('kh_q', i); } catch (e) { } save('auto'); location.reload(); };
A.living = () => { GFX.anim = !GFX.anim; try { localStorage.setItem('kh_anim', GFX.anim ? '1' : '0'); } catch (e) { } gfxAnim(); A.menu(); };
A.save = i => { toast(save(i) ? 'Saved.' : 'Could not save.'); A.menu(); };
A.load = i => { if (load(i)) { closeModal(); enter(); } else loadFail(); };
function loadFail() { modal('<h2>The save could not be read</h2><p>It is damaged or was made by an incompatible version of the game.</p>', [['Close', null]]); }
A.exp = () => { const b = new Blob([JSON.stringify(G)], { type: 'application/json' }), a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = `khanates-${G.player}-${G.year}.json`; a.click(); };
A.imp = inp => { const f = inp.files[0]; if (!f) return; const r = new FileReader(); r.onload = () => { try { const g = JSON.parse(r.result); if (!saveOk(g)) throw 0; G = g; closeModal(); $('menu').style.display = 'none'; enter(); } catch (e) { toast('Not a valid save file.'); } }; r.readAsText(f); inp.value = ''; };
A.help = () => modal(`<h2>How to play</h2>
<p><b>The land.</b> Drag to move across the country, scroll or pinch to come closer, drag with the right button (or Shift) to turn the view; arrow keys move, <b>,</b> and <b>.</b> turn, <b>N</b> faces north again. The small map in the corner jumps anywhere. Beside it are the ways of colouring the land, each with its key on the top row of letters: <b>Q</b> the land as it is, <b>W</b> realms, <b>E</b> our relations, <b>R</b> faith, <b>T</b> peoples, <b>Y</b> order, <b>U</b> income. The keys are read by their place on the keyboard, so they work in any layout.</p>
<p><b>Clicking the land.</b> A click anywhere — a town, a village, open desert — opens what belongs there: one of our provinces opens its management, a foreign realm its diplomacy (with the district you clicked), a free district its card. Esc or a click on the sea closes it.</p>
<p><b>Government.</b> The top bar holds the treasury, knowledge, prestige and the screens of government: <b>F1</b> Realm, <b>F2</b> Court, <b>F3</b> Diplomacy, <b>F4</b> Knowledge, <b>F5</b> Chronicle (the digits <b>1–5</b> do the same). Warnings appear there too: idle scribes, idle towns.</p>
<p><b>Armies.</b> Click one of your armies (or press Space for the next one that can still move; the banner in the top bar lists them all). Its window opens on the right. The lit ground is how far it can march this season, and a line shows the road it would take: green for this season, yellow for the seasons after. Right-click (two-finger tap on a trackpad, or Ctrl+click) open ground to march there, a town to enter or besiege it, an enemy army to attack it, another of your armies to join it. A plain click on the land lets the army go. Esc deselects.</p>
<p><b>Seasons.</b> Each turn is a season; Enter ends it. Roads are fast, hills and forests slow, mountains slowest; cavalry-only armies ride half again as far, cannon slow a column, winter slows everyone. An enemy army bars the road past it. An army standing on enemy land burns its villages: plunder for you, lost income for them.</p>
<p><b>War.</b> Battles are resolved automatically from numbers, troop types, terrain, walls and — above all — the general. Unwalled provinces fall when their defenders are beaten. Walled ones must be besieged (they fall after some seasons) or stormed by assault. Cannon and sappers shorten sieges.</p>
<p><b>Characters.</b> Give every army a general and every rich province a governor. Generals gain levels in battle and learn skills; courtiers can be sent on secret missions (click a foreign land → Send an agent here). Watch the loyalty of those who are not of your blood.</p>
<p><b>Economy.</b> Taxes come from people, produce from each province's resource (build Workshops), trade from Bazaars and trade agreements. More provinces than your administrative reach means corruption and unrest.</p>
<p><b>Knowledge.</b> See the Technology screen: most of the powerful arts must be borrowed from better-equipped neighbours through trade, alliance, vassalage, missions or theft.</p>
<p><b>History.</b> The great events of 1748–1829 will arrive on schedule — Karim Khan, Agha Mohammad, Zubov, Tsitsianov, Gulistan, Turkmenchay. How they end for you is not written yet. Your Chronicle (F5) lists the deeds your house is remembered for.</p>`, [['Close', null]], { wide: 1 });
// ---------- main menu ----------
let pickF = 'kar', pickD = 1;
function menuMap(f) { // the realm's lands picked out on a small map
  if (TX['mm_' + f]) return TX['mm_' + f]; const cw = MV.cw, ch = MV.ch, c = mkCanvas(cw, ch), x = c.getContext('2d'), im = x.createImageData(cw, ch), d = im.data, g = W.grid, col = hex(FACTIONS[f][1]);
  for (let cy = 0, k = 0; cy < ch; cy++) for (let cx2 = 0; cx2 < cw; cx2++, k += 4) {
    const id = g[Math.min(MAP.H - 1, cy * CS + 3) * MAP.W + Math.min(MAP.W - 1, cx2 * CS + 3)]; let r, gg, b;
    if (id === SEA || id === BSEA || id === LAKE) { r = 39; gg = 80; b = 108; } else if (id === WASTE) { r = 120; gg = 110; b = 88; }
    else if (W.P[id].o0 === f) { r = col[0]; gg = col[1]; b = col[2]; } else { const q = hex(FACTIONS[W.P[id].o0][1]), m = (q[0] + q[1] + q[2]) / 3; r = 104 + m * .16 + (q[0] - m) * .12; gg = 96 + m * .16 + (q[1] - m) * .12; b = 78 + m * .14 + (q[2] - m) * .12; }
    d[k] = r; d[k + 1] = gg; d[k + 2] = b; d[k + 3] = 255;
  }
  x.putImageData(im, 0, 0); return TX['mm_' + f] = c.toDataURL();
}
function showMenu() {
  $('game').style.display = 'none'; closeModal(); const m = $('menu'); m.style.display = 'block'; const ach = getAch(), auto = saveInfo('auto');
  const all = Object.keys(FACTIONS).filter(f => !NONPLAY[f]), C = CAMPAIGNS.find(c => c.f === pickF), R = RULERS[pickF], n = W.P.filter(p => p.o0 === pickF).length, qn = questsFor(pickF), done = qn.filter(q => ach.includes(pickF + ':' + q[0])).length;
  const short = f => fname(f).replace(/ Khanate|Kingdom of |Principality of | Realm| Communities| Sultanate| Utsmiate| Remnant| Lands| Horde/g, '').replace('Shamkhalate of ', '');
  const st = m.scrollTop;
  m.innerHTML = `<div class="mwrap"><div class="title"><h1>KHANATES</h1><div class="sub">After Nadir · 1748 – 1829</div></div>
  <div class="mcols"><div class="mleft">
  ${auto ? `<button class="pri wide" onclick="A.cont()">Continue — ${esc(auto)}</button>` : ''}
  <h3>Historical campaigns</h3><div class="camps">${CAMPAIGNS.map(c => `<div class="camp ${c.f === pickF ? 'on' : ''}" onclick="A.pick('${c.f}')"><img class="cflag" src="${flagURL(c.f)}"><div><b>${esc(c.title)}</b><br><span class="dim">${esc(fname(c.f))} · ${c.diff}</span></div></div>`).join('')}</div>
  <h3>All ${all.length} playable states</h3><div class="flags">${all.map(f => `<div class="ftile ${f === pickF ? 'on' : ''}" onclick="A.pick('${f}')" title="${esc(fname(f))} — ${esc(RULERS[f][0])}"><img src="${flagURL(f)}"><span>${esc(short(f))}</span></div>`).join('')}</div>
  </div><div class="mright"><div class="mhead"><img class="bigflag" src="${flagURL(pickF)}"><img class="port" src="${portrait({ id: 'menu_' + pickF, n: R[0], f: pickF, role: 'ruler', _age: 1748 - R[1] })}"><div><h2>${esc(fname(pickF))}</h2><p><b>${esc(R[0])}</b><br><span class="dim">${1748 - R[1]} years old · ⚔${R[2]} ⚖${R[3]} 🗝${R[4]}</span></p></div></div>
  <img class="mmap" src="${menuMap(pickF)}">
  <p class="dim">${n} provinces · capital ${W.P[pid(FACTIONS[pickF][4])].name} · ${REL_NAME[FACTIONS[pickF][2]]}</p>
  <p>${C ? esc(C.txt) : 'A free campaign. Your chronicle still holds deeds particular to this house — but no one has written how the story should go.'}</p>
  <p class="dim">Chronicle: ${done} of ${qn.length} deeds accomplished in past campaigns.</p>
  <div class="row">Difficulty: ${['Gentle', 'Historical', 'Harsh'].map((d, i) => `<button class="${pickD === i ? 'pri' : ''}" onclick="A.diff(${i})">${d}</button>`).join('')}</div>
  <button class="pri wide" onclick="A.start()">Begin in the spring of 1748</button>
  <div class="row">${[1, 2, 3].map(i => saveInfo(i) ? `<button onclick="A.load(${i})" title="${esc(saveInfo(i))}">Load slot ${i}</button>` : '').join('')}<button onclick="$('imp').click()">Import save</button></div>
  <p class="dim small">${W.P.length} provinces, ${W.vill.length} villages, ${all.length} playable states. Twenty-one banners follow surviving flags or published reconstructions; the pennants and swallow-tails of the other houses are invented in the fashion of the time; minor rulers and some borders are approximations.</p></div></div></div>`;
  m.scrollTop = st;
}
A.pick = f => { pickF = f; showMenu(); }; A.diff = d => { pickD = d; showMenu(); };
A.start = () => { newGame(pickF, pickD); enter(true); };
A.cont = () => { if (load('auto')) enter(); else loadFail(); };
function enter(fresh) {
  $('menu').style.display = 'none'; $('game').style.display = 'block'; started = true; V.sel = null; V.army = null; V.mode = 'pol'; mapDirty = true; resize();
  V.dist = 105; V.yaw = 0; gfxSeason(G.season); const me = G.player; center(F(me).cap >= 0 ? F(me).cap : provsOf(me)[0]); refresh();
  if (fresh) { const C = CAMPAIGNS.find(c => c.f === me); modal(`<h2>${C ? esc(C.title) : esc(fname(me))}</h2><p class="dim">Spring 1748</p><p>${C ? esc(C.txt) : 'Nadir Shah has been dead a year. His empire has dissolved into khanates, kingdoms and free communities, each watching its neighbours. You are one of them.'}</p><p>Open the <b>Chronicle</b> to see the deeds your house may be remembered for, choose something to study under <b>Technology</b>, and give your provinces something to build.</p>`, [['Begin', null], ['How to play', () => A.help()]]); }
  else pump();
}
let flagsT = 0;
function flagsLoaded(f) { delete TX['fu_' + f]; clearTimeout(flagsT); flagsT = setTimeout(() => { if (started) { refresh(); } else if ($('menu').style.display !== 'none') showMenu(); }, 60); }
window.addEventListener('load', () => {
  cv = $('map'); ov = $('ovl'); cx = ov.getContext('2d'); initMap(); for (const f in FACTIONS) if (f !== 'ind') flagCanvas(f); initInput(); showMenu();
});
