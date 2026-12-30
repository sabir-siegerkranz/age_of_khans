'use strict';
// ===================== ORDERS TO AN ARMY: the march, the attack and the odds, dividing and joining =====================
// ---------- orders ----------
function order(a, tgt) {
  const me = G.player; if (a.f !== me) return; if (GOAL && GOAL.key !== JSON.stringify(tgt)) osOff();
  if (besiegedInside(a)) { toast('This army is shut inside the walls. Sally out to break the siege.'); return; }
  let tb = tgt.army != null ? G.armies[tgt.army] : null;
  if (tb && tb.f === me && (tb.city != null ? tb.city === a.city : Math.hypot(tb.x - a.x, tb.y - a.y) < ZOC)) { // already standing together: join on the spot
    if (!mergeInto(tb, a)) { toast(`That army is full (${ARMY_MAX} units).`); return; }
    if (G.armies[a.id]) toast(`The army is full: ${a.units.length} units stay behind.`); V.army = tb.id; V.reachKey = null; refresh(); return;
  }
  if (tb && tb.city != null) { tgt = { city: tb.city }; tb = null; }
  const tp = tgt.city != null ? tgt.city : tb ? tb.p : provAt(tgt.x, tgt.y); if (tp < 0) return;
  if (tb && tb.f !== me && !atWar(me, tb.f)) { toast('We are not at war with ' + fname(tb.f) + '.'); return; }
  if (!canEnter(me, tp)) { const o = G.prov[tp].o; orderSlip(a, tgt, tb, 'Foreign soil', `${esc(fname(o))} is at peace with us. To march in we must declare war.`, [['Send word', () => A.diplo(o)], ['Cancel', () => {}]]); return; }
  const hostile = tb ? tb.f !== me : (tgt.city != null && hostileTo(me, tgt.city) && !(G.prov[tgt.city].siege && G.prov[tgt.city].siege.f === me));
  if (hostile) { if (GOAL && GOAL.a === a.id && GOAL.key === JSON.stringify(tgt)) { A.os(0); return; } foreSlip(a, tgt, tb); return; } // the second right click says yes
  if (tgt.vill != null && !G.vill[tgt.vill].d && atWar(me, G.prov[W.vill[tgt.vill].p].o)) { if (GOAL && GOAL.a === a.id && GOAL.key === JSON.stringify(tgt)) { A.os(0); return; } const v = W.vill[tgt.vill]; orderSlip(a, tgt, tb, esc(v.name), 'The army will burn the village and carry off what it finds. This ends its march for the season.', [['Raid the village', () => doMarch(a, tgt)], [`March on ${esc(W.P[v.p].name)}`, () => order(a, { city: v.p })], ['Cancel', () => {}]]); return; }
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
function foreRough(a, tgt, tb) { // strength against strength, as marches have been weighed so far
  const me = G.player, men = l => l.reduce((t, b) => t + b.units.reduce((q, u) => q + u.men, 0), 0); let mine = [a], his = [], need = 0;
  if (tb) { for (const id in G.armies) { const c = G.armies[id]; if (c === a || c.city != null || Math.hypot(c.x - tb.x, c.y - tb.y) >= 26) continue; if (atWar(c.f, me)) his.push(c); else if (c.f === me) mine.push(c); } need = his.reduce((t, b) => t + aStr(b), 0); }
  else { const p = tgt.city; mine = mine.concat(armiesAt(p).filter(b => b.f === me && b !== a)); his = armiesAt(p).filter(b => atWar(b.f, me)); need = defStr(p, me); }
  const my = mine.reduce((t, b) => t + aStr(b), 0), r = my / Math.max(1, need), g = tb ? 0 : garrison(tgt.city);
  return { kind: tb ? 'field' : G.prov[tgt.city].b.fort ? 'siege' : 'town', word: oddsWord(r), good: r > 1.35, bad: r <= .95, my, his: need, men: [men(mine), men(his) + g] };
}
// ---------- the slip beside the goal: what may be done there, or how the battle would end ----------
let GOAL = null; // { a, x, y (the goal on the land), rows or fore, go }
const slipAt = (a, tgt, tb) => tb ? [tb.x, tb.y] : tgt.city != null ? [W.P[tgt.city].x, W.P[tgt.city].y] : [tgt.x, tgt.y];
const osOff = () => { if (!GOAL) return; GOAL = null; const e = $('oslip'); if (e) e.innerHTML = ''; };
function osPlace() { // follows the goal while the map moves; to the right of it, or to the left where there is no room
  const e = $('oslip'); if (!GOAL || !e || !e.firstChild) return; const q = proj(GOAL.x, gAt(GOAL.x, GOAL.y), GOAL.y), s = e.firstChild; if (!q || q[0] < 0 || q[0] > innerWidth || q[1] < 0 || q[1] > innerHeight) { osOff(); return; }
  const w = s.offsetWidth, h = s.offsetHeight, u = parseFloat(getComputedStyle(document.documentElement).fontSize), x = q[0] + 5 * u + w < innerWidth - 6 * u ? q[0] + 5 * u : q[0] - 5 * u - w; s.style.left = Math.max(u, x) + 'px'; s.style.top = clamp(q[1] - h / 2, 9 * u, innerHeight - h - 13 * u) + 'px';
}
function osShow(o, html) { GOAL = o; let e = $('oslip'); if (!e) { e = document.createElement('div'); e.id = 'oslip'; e.className = 'k'; $('game').appendChild(e); } e.innerHTML = html; $('tip').style.display = 'none'; osPlace(); }
A.os = i => { const r = GOAL && GOAL.rows[i]; if (!r) return; osOff(); r[1](); };
function orderSlip(a, tgt, tb, title, note, rows) { const [x, y] = slipAt(a, tgt, tb); osShow({ a: a.id, x, y, key: JSON.stringify(tgt), rows }, `<div class="k-slip k-orders"><div class="t">${title}</div>${note ? `<div>${note}</div>` : ''}${rows.map((r, i) => `<button class="${i ? '' : 'act'}" onclick="A.os(${i})">${r[0]}</button>`).join('')}</div>`); }
const FOREW = { overwhelming: 'We cannot lose', favourable: 'We should win', even: 'It could go either way', poor: 'We should lose', hopeless: 'We will be destroyed' };
function foreSlip(a, tgt, tb, o) { // o: { storm }
  const at = slipAt(a, tgt, tb), F0 = foreRough(a, tgt, tb), word = FOREW[F0.word], c = F0.good ? 'good' : F0.bad ? 'bad' : '', s = tgt.city != null && G.prov[tgt.city], left = s && s.siege ? Math.max(1, siegeNeed(tgt.city) - s.siege.t) : 0, go = o && o.storm ? () => { assault(tgt.city); after(); } : () => doMarch(a, tgt);
  const kind = F0.kind === 'siege' && !(o && o.storm) ? `They will stay behind the walls, and we lay siege: ${siegeNeed(tgt.city)} seasons. The word is for a storm.` : F0.kind === 'out' ? 'They will come out to meet us.' : o && o.storm ? `If we wait, hunger opens the gates in ${left} season${left > 1 ? 's' : ''}.` : '';
  osShow({ a: a.id, x: at[0], y: at[1], key: JSON.stringify(tgt), rows: [['Attack', go], ['Cancel', () => {}]] }, `<div class="k-slip k-fore"><div class="k-row"><b>${bigNum(F0.men[0])}</b><span class="t ${c}" data-tip="${esc('Our strength ' + r0(F0.my) + ' against ' + r0(F0.his) + '.')}">${word}</span><b>${bigNum(F0.men[1])}</b></div><div class="k-bar"><i style="width:${clamp(F0.my / Math.max(1, F0.my + F0.his) * 100, 2, 98)}%"></i></div><div class="k-fw">${(F0.for || []).length ? `<span class="good">${F0.for.join(', ')}</span><br>` : ''}${(F0.against || []).length ? `<span class="bad">${F0.against.join(', ')}</span><br>` : ''}${F0.lose != null ? `We lose about ${bigNum(F0.lose)}<br>` : ''}${kind}</div><button class="k-seal" onclick="A.os(0)">${o && o.storm ? 'Storm' : 'Attack'}</button></div>`);
}
A.selArmy = id => { const a = G.armies[id]; if (!a) return; closeModal(); V.army = id; V.sel = null; V.vill = null; V.alist = false; V.reachKey = null; centerAt(a.x, a.y); refresh(); };
A.setGen = (id, c) => { if (c) setGeneral(G.chars[c], G.armies[id]); refresh(); };
A.stance = (id, v) => { G.armies[id].st = +v; };
A.assault = p => { const a = (V.army && G.armies[V.army] && G.armies[V.army].city === p && G.armies[V.army]) || armiesAt(p).find(b => b.f === G.player); if (a) foreSlip(a, { city: p }, null, { storm: true }); };
A.sally = p => { sally(p); after(); };
A.joinMode = id => { V.join = true; toast('Now click the army to join.'); };
A.halt = id => { G.armies[id].dest = null; refresh(); };
A.halve = id => { const a = G.armies[id]; if (!a || a.units.length < 2) return; if (besiegedInside(a)) { toast('The army is shut inside the walls.'); return; } const ord = a.units.map((u, i) => i).sort((x, y) => (a.units[x].t < a.units[y].t ? -1 : a.units[x].t > a.units[y].t ? 1 : a.units[y].men - a.units[x].men)), take = {}; ord.forEach((i, k) => { if (k % 2) take[i] = 1; }); const b = mkArmy(a.f, a.p, []); b.x = a.x + (a.city == null ? 7 : 0); b.y = a.y; b.city = a.city; b.refT = a.refT; b.st = a.st; b.units = a.units.filter((u, i) => take[i]); a.units = a.units.filter((u, i) => !take[i]); b.mp = Math.min(a.mp, armyMP(b)); a.mp = Math.min(a.mp, armyMP(a)); V.reachKey = null; mapDirty = true; refresh(); toast(`Divided: ${a.units.length} and ${b.units.length} units.`); };
A.split = id => { const a = G.armies[id], ix = checked(); if (!ix.length || ix.length >= a.units.length) { toast('Click some (not all) unit cards to highlight them, then Detach.'); return; } const b = mkArmy(a.f, a.p, []); b.x = a.x + (a.city == null ? 7 : 0); b.y = a.y; b.city = a.city; b.refT = a.refT; b.units = a.units.filter((u, i) => ix.includes(i)); a.units = a.units.filter((u, i) => !ix.includes(i)); b.mp = Math.min(a.mp, armyMP(b)); a.mp = Math.min(a.mp, armyMP(a)); V.army = b.id; V.reachKey = null; refresh(); };
A.merge = id => { const a = G.armies[id]; if (a.city != null) { mergeArmies(a.city, a.f); V.army = armiesAt(a.city).find(x => x.f === a.f).id; } else for (const b of armiesOf(a.f)) if (b !== a && b.city == null && Math.hypot(b.x - a.x, b.y - a.y) < 16) mergeInto(a, b); V.reachKey = null; refresh(); };
A.disband = id => { const a = G.armies[id], ix = checked(); if (!ix.length) { toast('Click the unit cards to disband first.'); return; } a.units = a.units.filter((u, i) => !ix.includes(i)); if (!a.units.length) { destroyArmy(a); V.army = null; } refresh(); };
