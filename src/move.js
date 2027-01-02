'use strict';
// ===================== FREE MOVEMENT ON THE CAMPAIGN MAP =====================
const VILL_NAME = { silk: 'silk farms', oil: 'naphtha wells', salt: 'salt pans', saffron: 'saffron fields', grain: 'grain fields', cotton: 'cotton fields', horses: 'horse herds', copper: 'copper mines', iron: 'iron mines', wine: 'vineyards', fish: 'fisheries', carpets: 'weaving villages', madder: 'madder fields', rice: 'rice paddies', timber: 'woodcutters', wool: 'sheep pastures', fruit: 'orchards', crafts: 'craft villages' };
const VILL_OUT = [0, 1, 1.6, 2.3], VILL_COST = [0, 110, 240];
const CS = 6, ZOC = 13, MV = { cw: 0, ch: 0 };
const DX8 = [1, -1, 0, 0, 1, 1, -1, -1], DY8 = [0, 0, 1, -1, 1, -1, 1, -1];
const cellAt = (x, y) => ((y / CS) | 0) * MV.cw + ((x / CS) | 0);
const cellX = c => (c % MV.cw) * CS + 3, cellY = c => ((c / MV.cw) | 0) * CS + 3;
const HK = [], HV = [];
function hpush(k, v) { let i = HK.length; HK.push(k); HV.push(v); while (i > 0) { const p = (i - 1) >> 1; if (HK[p] <= k) break; HK[i] = HK[p]; HV[i] = HV[p]; i = p; } HK[i] = k; HV[i] = v; }
function hpop() { const v = HV[0], n = HK.length - 1, k = HK[n], vv = HV[n]; HK.length = n; HV.length = n; if (n > 0) { let i = 0; for (; ;) { let c = 2 * i + 1; if (c >= n) break; if (c + 1 < n && HK[c + 1] < HK[c]) c++; if (HK[c] >= k) break; HK[i] = HK[c]; HV[i] = HV[c]; i = c; } HK[i] = k; HV[i] = vv; } return v; }

function buildMoveGrid() {
  const cw = MV.cw = Math.ceil(MAP.W / CS), ch = MV.ch = Math.ceil(MAP.H / CS), n = cw * ch;
  const cp = MV.cprov = new Uint16Array(n), cc = MV.ccost = new Float32Array(n); MV.road = new Uint8Array(n);
  MV.g = new Float32Array(n); MV.from = new Int32Array(n); MV.st = new Uint32Array(n); MV.stamp = 0;
  const TCOST = { p: 1, s: .9, h: 1.45, f: 1.5, m: 2.3, d: 1.15 };
  for (let cy = 0, i = 0; cy < ch; cy++) for (let cx = 0; cx < cw; cx++, i++) {
    const x = Math.min(MAP.W - 1, cx * CS + 3), y = Math.min(MAP.H - 1, cy * CS + 3), id = W.grid[y * MAP.W + x];
    cp[i] = id < 0xFFF0 ? id : 0xFFFF; cc[i] = id < 0xFFF0 ? TCOST[W.P[id].ter] : 99;
  }
  for (const P of W.P) { const i = cellAt(P.x, P.y); cp[i] = P.id; cc[i] = TCOST[P.ter]; }
  // roads: cheapest track between each city and its nearest neighbours
  W.roads = []; const done = {}, ok = new Uint8Array(W.P.length);
  for (const P of W.P) {
    const near = P.adj.slice().sort((a, b) => Math.hypot(W.P[a].x - P.x, W.P[a].y - P.y) - Math.hypot(W.P[b].x - P.x, W.P[b].y - P.y)).slice(0, 3);
    for (const q of near) {
      const k = P.id < q ? P.id * 1000 + q : q * 1000 + P.id; if (done[k]) continue; done[k] = 1;
      ok[P.id] = ok[q] = 1; const path = astar(cellAt(P.x, P.y), cellAt(W.P[q].x, W.P[q].y), ok, 30000); ok[P.id] = ok[q] = 0;
      if (path) W.roads.push(path);
    }
  }
  for (const r of W.roads) for (const c of r) if (!MV.road[c]) { MV.road[c] = 1; cc[c] *= .55; }
  // villages: every district has several, each with its own trade
  let sd = 4242; const rr = () => (sd = (sd * 16807) % 2147483647) / 2147483647; W.vill = [];
  const SEC = { p: ['grain', 'cotton', 'fruit', 'grain', 'wool'], h: ['fruit', 'wool', 'wine', 'grain', 'timber'], m: ['wool', 'timber', 'iron', 'wool', 'fruit'], s: ['horses', 'wool', 'grain', 'horses', 'salt'], f: ['timber', 'rice', 'fruit', 'fish', 'timber'], d: ['wool', 'salt', 'grain', 'wool', 'fruit'] };
  for (const P of W.P) {
    const cnt = clamp(1 + Math.floor(P.pop0 / 3), 2, 6), rad = Math.sqrt(P.cells) / 1.6; P.vill = [];
    for (let k = 0; k < cnt; k++) for (let t = 0; t < 30; t++) {
      const x = P.x + (rr() * 2 - 1) * rad, y = P.y + (rr() * 2 - 1) * rad;
      if (x < 8 || y < 8 || x >= MAP.W - 8 || y >= MAP.H - 8 || W.grid[(y | 0) * MAP.W + (x | 0)] !== P.id || Math.hypot(x - P.x, y - P.y) < 13) continue;
      if (W.vill.some(v => Math.hypot(v.x - x, v.y - y) < 10)) continue;
      let res = k === 0 ? P.res : SEC[P.ter][(k - 1 + P.id) % 5]; if (res === 'crafts' || res === 'carpets') res = k === 0 ? res : 'wool';
      if (k > 0 && P.coast && k === 1) res = 'fish';
      const same = P.vill.filter(i => W.vill[i].res === res).length, dir = Math.abs(y - P.y) > Math.abs(x - P.x) ? (y < P.y ? 'northern' : 'southern') : (x < P.x ? 'western' : 'eastern');
      const real = typeof VNAMES !== 'undefined' && VNAMES[P.key] && VNAMES[P.key][k];
      P.vill.push(W.vill.length); W.vill.push({ x, y, p: P.id, k: (rr() * 4) | 0, res, real: !!real, name: real || P.name + (same ? ' ' + dir : '') + ' ' + VILL_NAME[res] }); break;
    }
  }
}
// A* over the cell grid. ok[province] = may be entered. Returns list of cells or null.
function astar(sc, tc, ok, maxExp) {
  const cw = MV.cw, ch = MV.ch, cp = MV.cprov, cc = MV.ccost, g = MV.g, from = MV.from, st = MV.st, stamp = ++MV.stamp, tx = tc % cw, ty = (tc / cw) | 0;
  HK.length = 0; HV.length = 0; g[sc] = 0; from[sc] = -1; st[sc] = stamp; hpush(0, sc); let exp = 0;
  while (HK.length) {
    const c = hpop(); if (c === tc) break; if (++exp > maxExp) return null;
    const cx = c % cw, cy = (c / cw) | 0, gc = g[c];
    for (let k = 0; k < 8; k++) {
      const nx = cx + DX8[k], ny = cy + DY8[k]; if (nx < 0 || ny < 0 || nx >= cw || ny >= ch) continue;
      const nc = ny * cw + nx, pr = cp[nc]; if (nc !== tc && (pr === 0xFFFF || !ok[pr])) continue;
      const ng = gc + (k < 4 ? CS : CS * 1.414) * (cc[c] + cc[nc]) * .5; if (st[nc] === stamp && g[nc] <= ng) continue;
      g[nc] = ng; from[nc] = c; st[nc] = stamp; const hx = Math.abs(nx - tx), hy = Math.abs(ny - ty);
      hpush(ng + (Math.max(hx, hy) + .414 * Math.min(hx, hy)) * CS * .5, nc);
    }
  }
  if (st[tc] !== stamp) return null; const path = []; for (let c = tc; c !== -1; c = from[c]) path.push(c); path.reverse(); return path;
}
function okMask(f) { const ok = new Uint8Array(W.P.length), by = {}; for (let p = 0; p < ok.length; p++) { const o = G.prov[p].o; if (by[o] === undefined) by[o] = canEnter(f, p) ? 1 : 0; ok[p] = by[o]; } return ok; } // the leave to enter depends only on whose land it is
// every cell the army can still reach this season
function reach(a) {
  const cw = MV.cw, ch = MV.ch, cp = MV.cprov, cc = MV.ccost, g = MV.g, st = MV.st, stamp = ++MV.stamp, ok = okMask(a.f), sc = cellAt(a.x, a.y), out = [], mp = a.mp;
  HK.length = 0; HV.length = 0; g[sc] = 0; st[sc] = stamp; hpush(0, sc);
  while (HK.length) {
    const c = hpop(), gc = g[c]; out.push(c); const cx = c % cw, cy = (c / cw) | 0;
    for (let k = 0; k < 8; k++) {
      const nx = cx + DX8[k], ny = cy + DY8[k]; if (nx < 0 || ny < 0 || nx >= cw || ny >= ch) continue;
      const nc = ny * cw + nx, pr = cp[nc]; if (pr === 0xFFFF || !ok[pr]) continue;
      const ng = gc + (k < 4 ? CS : CS * 1.414) * (cc[c] + cc[nc]) * .5; if (ng > mp || (st[nc] === stamp && g[nc] <= ng)) continue;
      g[nc] = ng; st[nc] = stamp; hpush(ng, nc);
    }
  }
  return Array.from(new Set(out));
}
function villOut(i) { const v = W.vill[i], st = G.vill[i]; if (st.d) return 0; const f = G.prov[v.p].o, T = F(f) ? F(f).tech : {}, r = v.res; let rm = 1; if (T.seri && (r === 'silk' || r === 'cotton' || r === 'madder')) rm += .3; if (T.naphtha && (r === 'oil' || r === 'salt' || r === 'copper' || r === 'iron')) rm += .4; return RES[r][1] * .36 * VILL_OUT[st.l] * rm * (1 + .3 * (G.prov[v.p].b.works || 0)); }
function sackVillage(i, by) { const v = W.vill[i], st = G.vill[i], s = G.prov[v.p]; if (st.d) return 0; const loot = Math.round((12 + RES[v.res][1] * 4 * st.l) * (1 + (by === 'ind' ? 0 : natV(by, 'loot')))); st.d = 8; s.rd = G.turn; if (by !== 'ind' && F(by)) F(by).gold += loot; const vn = (v.real ? '' : 'the ') + v.name; if (by === G.player) plog(`Our men sack ${vn} (+${loot} gold).`, 'war'); if (s.o === G.player) plog(`${fname(by)} ${have(by)} burned ${vn}!`, 'bad'); UI.hook('map'); return loot; }
function improveVillage(i) { const v = W.vill[i], st = G.vill[i], f = G.prov[v.p].o; if (st.d || st.l >= 3 || F(f).gold < VILL_COST[st.l]) return false; F(f).gold -= VILL_COST[st.l]; st.l++; UI.hook('map'); return true; }
function repairVillage(i) { const v = W.vill[i], st = G.vill[i], f = G.prov[v.p].o; if (!st.d || F(f).gold < 50) return false; F(f).gold -= 50; st.d = 0; UI.hook('map'); return true; }
function place(a, p) { a.x = W.P[p].x; a.y = W.P[p].y; a.city = p; a.p = p; }
const ARMY_MAX = 80; // the player's armies; the others keep to 20
function armyMax(f) { return f === G.player ? ARMY_MAX : 20; }
function rejoin(a, b) { for (const id in G.armies) { const x = G.armies[id]; if (x.join === a) { x.join = b; x.dest = { army: b }; } } } // recruits on the road follow the army their own has become
function mergeInto(main, b) { // as many units as fit join `main`; the rest stay where they are
  if (main.tag || b.tag) return false; const room = armyMax(main.f) - main.units.length; if (room <= 0) return false;
  main.units.push(...b.units.splice(0, room)); main.mp = Math.min(main.mp, b.mp);
  if (!b.units.length) { const g = b.gen && G.chars[b.gen]; if (g) { const mg = main.gen && G.chars[main.gen]; if (!mg || cst(g, 'cmd') > cst(mg, 'cmd')) setGeneral(g, main); else g.army = null; } rejoin(b.id, main.id); delete G.armies[b.id]; }
  return true;
}
// walk along a cell path, paying movement; stops at enemy zones of control
function walkPath(a, cells, o) {
  const cw = MV.cw, cc = MV.ccost, foes = [], near0 = {}, trail = [[a.x, a.y]], res = { arrived: false, contact: false, blocked: null, trail, moved: false };
  for (const id in G.armies) { const b = G.armies[id]; if (b !== a && atWar(b.f, a.f)) { foes.push(b); if (Math.hypot(b.x - a.x, b.y - a.y) < ZOC) near0[b.id] = 1; } }
  if (o.target && Math.hypot(o.target.x - a.x, o.target.y - a.y) < ZOC) { res.contact = true; return res; }
  if (cells.length <= 1) { res.arrived = true; return res; }
  for (let i = 1; i < cells.length; i++) {
    const c0 = cells[i - 1], c = cells[i], diag = (c0 % cw !== c % cw) && (((c0 / cw) | 0) !== ((c / cw) | 0)), step = (diag ? CS * 1.414 : CS) * (cc[c0] + cc[c]) * .5;
    if (a.mp < step) break;
    a.mp -= step; a.x = cellX(c); a.y = cellY(c); trail.push([a.x, a.y]); res.moved = true;
    let hit = null;
    for (const b of foes) if (Math.hypot(b.x - a.x, b.y - a.y) < ZOC) {
      if (o.target && b.id === o.target.id) { res.contact = true; hit = b; break; }
      if (o.city != null && b.city === o.city) { res.arrived = true; hit = b; break; }
      if (!near0[b.id]) { res.blocked = b; hit = b; break; }
    }
    if (hit) break;
    if (i === cells.length - 1) res.arrived = true;
  }
  return res;
}
// order an army toward a city, an army or a point. Fights whatever it was sent against.
function marchTo(a, tgt) {
  if (!G.armies[a.id]) return { fail: 'gone' };
  if (besiegedInside(a)) return { fail: 'inside' };
  let tx, ty, tb = null, tcity = null;
  if (tgt.army != null) { tb = G.armies[tgt.army]; if (!tb) return { fail: 'gone' }; if (tb.city != null) { tcity = tb.city; tb = null; } else { tx = tb.x; ty = tb.y; } }
  if (tgt.city != null) tcity = tgt.city;
  if (tcity != null) { if (a.city === tcity) return { arrived: true, trail: [[a.x, a.y]] }; tx = W.P[tcity].x; ty = W.P[tcity].y; }
  if (tx == null) { tx = tgt.x; ty = tgt.y; }
  const sc = cellAt(a.x, a.y), tc = cellAt(tx, ty), cells = sc === tc ? [sc] : astar(sc, tc, okMask(a.f), tgt.maxExp || 80000);
  if (!cells) return { fail: 'nopath' };
  const from = a.city, r = walkPath(a, cells, { target: tb, city: tcity });
  if (r.moved) {
    a.city = null; const pr = MV.cprov[cellAt(a.x, a.y)]; if (pr !== 0xFFFF) a.p = pr;
    if (from != null) { const s = G.prov[from]; if (s.siege && s.siege.f === a.f && !armiesAt(from).some(b => b.f === a.f)) s.siege = null; }
  }
  if (r.arrived && tcity != null) { place(a, tcity); r.trail.push([a.x, a.y]); resolveProvince(a); }
  else if (tb && G.armies[tb.id]) {
    if (r.contact && atWar(a.f, tb.f)) fieldBattle(a, tb);
    else if (r.arrived && tb.f === a.f) { if (mergeInto(tb, a)) r.merged = tb.id; }
  }
  UI.hook('map'); return r;
}
function fieldBattle(a, b) {
  const R = 26, fa = a.f, fb = b.f, As = [a], Ds = [b];
  for (const id in G.armies) {
    const c = G.armies[id]; if (c === a || c === b || c.city != null || Math.hypot(c.x - b.x, c.y - b.y) > R) continue;
    if (c.f === fa || (friendly(c.f, fa) && atWar(c.f, fb))) As.push(c); else if (c.f === fb || (friendly(c.f, fb) && atWar(c.f, fa))) Ds.push(c);
  }
  const rep = battle(mkSide(fa, As), mkSide(fb, Ds), b.p, {});
  for (const c of (rep.win === 'A' ? Ds : As)) if (G.armies[c.id]) retreat(c);
  for (const c of As.concat(Ds)) if (G.armies[c.id] && !c.units.length) destroyArmy(c);
  return rep;
}
// what the player remembers: a land once seen stays known, with the realm that held it at the last look. G.memo = { f, o: { p: realm } }; a save without it begins from what is seen now.
// A town of ours that has been lost is known to be lost, whether we see it or not
function memoSeen(me) { const see = seenBy(me), M = G.memo && G.memo.f === me ? G.memo : (G.memo = { f: me, o: {} }); for (let p = 0; p < see.length; p++) if (see[p] || M.o[p] === me) M.o[p] = G.prov[p].o; return see; }
// ---------- what the enemy may take before the next season ----------
function seenBy(me) { // the lands a realm sees: its own and those of its friends, their neighbours whole, and the country round its armies. The fog on the map keeps to the same rule
  const n = W.P.length, s = new Uint8Array(n), own = { [me]: 1 }; for (const f in G.fac) if (f !== me && f !== 'ind' && alive(f) && friendly(f, me)) own[f] = 1;
  const states = Object.assign({}, own); for (let p = 0; p < n; p++) if (own[G.prov[p].o]) { s[p] = 1; for (const q of W.P[p].adj) { s[q] = 1; const o = G.prov[q].o; if (o !== 'ind') states[o] = 1; } }
  for (let p = 0; p < n; p++) if (states[G.prov[p].o]) s[p] = 1;
  for (const a of armiesOf(me)) { s[a.p] = 1; for (const q of W.P[a.p].adj) s[q] = 1; } return s;
}
// Our towns that may fall before the next season, the surest first. It only reads: { p, f: the enemy, armies: [ids], str: his strength, need: what holds the town,
// how: 'open' no walls, 'gates' hunger opens them this season, 'storm' he is strong enough for the walls, help: [{ id, str, when: 0 now, 1 next season }], saved: whether the help that comes now is enough,
// first: this is the town he would rather take, being richer, nearer and weaker; an army takes one or two in a season, not all it can }
function threats(f) {
  const see = seenBy(f), foes = Object.values(G.armies).filter(a => a.f !== f && a.f !== 'ind' && a.units.length && atWar(a.f, f) && see[a.p]), mine = provsOf(f), out = [], cell = p => cellAt(W.P[p].x, W.P[p].y);
  if (!foes.length || !mine.length) return out;
  const near = foes.map(a => a.city != null && G.prov[a.city].siege && G.prov[a.city].siege.f === a.f ? null : new Set(reach(a))), ours = armiesOf(f).filter(a => a.units.length && !besiegedInside(a)), go = {};
  const comes = a => go[a.id] || (go[a.id] = [new Set(reach(a)), new Set(reach({ f: a.f, x: a.x, y: a.y, mp: a.mp + armyMP(a) }))]);
  for (const p of mine) {
    const s = G.prov[p], by = {};
    if (s.siege) { // a siege under way
      const e = s.siege.f; if (!see[p] || !atWar(e, f)) continue; const l = armiesAt(p).filter(a => a.f === e), str = l.reduce((t, a) => t + aStr(a), 0), need = defStr(p, e), left = siegeNeed(p) - s.siege.t; if (!l.length) continue;
      if (left <= 1) by[e] = { how: 'gates', str, need, armies: l.map(a => a.id) }; else if (str > need * 1.7 || str > need * 1.2 && left > 3) by[e] = { how: 'storm', str, need, armies: l.map(a => a.id) };
    } else if (!(s.b.fort > 0)) for (let i = 0; i < foes.length; i++) { // an open town falls on the day he comes
      const a = foes[i]; if (!near[i] || !near[i].has(cell(p))) continue; const str = aStr(a), need = defStr(p, a.f); if (str < need * 1.15) continue;
      const t = by[a.f]; if (!t) by[a.f] = { how: 'open', str, need, armies: [a.id] }; else { t.armies.push(a.id); t.str = Math.max(t.str, str); }
    }
    for (const e in by) {
      const t = by[e], help = ours.filter(a => a.city !== p || a.relief).map(a => ({ id: a.id, str: aStr(a), when: comes(a)[0].has(cell(p)) ? 0 : comes(a)[1].has(cell(p)) ? 1 : 2 })).filter(h => h.when < 2).sort((x, y) => x.when - y.when || y.str - x.str);
      const now = help.reduce((n, h) => n + (h.when ? 0 : h.str), 0); out.push(Object.assign({ p, f: e }, t, { help, saved: now > 0 && (t.how === 'open' ? t.str < (t.need + now) * 1.15 : now > t.str * RELIEF) }));
    }
  }
  const best = {}, dist = {}; for (const t of out) { t.first = t.how !== 'open'; if (t.first) continue; for (const id of t.armies) { const a = G.armies[id], d = (dist[id] || (dist[id] = bfs(a.f, a.p).dist))[t.p], s = G.prov[t.p], str = aStr(a); if (d < 0) continue;
    const v = (W.P[t.p].pop0 + (F(f).cap === t.p ? 10 : 0) + (s.prevO === a.f ? 8 : 0) + 3) / (d + .5) / (1 + t.need / (str + 1)); if (!best[id] || v > best[id][0]) best[id] = [v, t]; } }
  for (const id in best) best[id][1].first = true;
  return out.sort((x, y) => (y.how === 'gates') - (x.how === 'gates') || y.first - x.first || y.str / y.need - x.str / x.need);
}
if (typeof module !== 'undefined') module.exports = {};
