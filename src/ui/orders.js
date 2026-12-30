'use strict';
// ===================== ORDERS TO AN ARMY: the march, the attack and the odds, dividing and joining =====================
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
A.selArmy = id => { const a = G.armies[id]; if (!a) return; closeModal(); V.army = id; V.sel = null; V.vill = null; V.alist = false; V.reachKey = null; centerAt(a.x, a.y); refresh(); };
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
