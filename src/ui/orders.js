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
  if (!canEnter(me, tp)) { const o = G.prov[tp].o; orderSlip(a, tgt, tb, `${esc(fname(o))} is at peace with us. To march in we must declare war.`, [['Send word', () => A.diplo(o)]]); return; }
  const hostile = tb ? tb.f !== me : (tgt.city != null && hostileTo(me, tgt.city) && !(G.prov[tgt.city].siege && G.prov[tgt.city].siege.f === me));
  if (hostile) { if (GOAL && GOAL.a === a.id && GOAL.key === JSON.stringify(tgt)) { A.os(0); return; } foreSlip(a, tgt, tb); return; } // the second right click says yes
  if (tgt.vill != null && !G.vill[tgt.vill].d && atWar(me, G.prov[W.vill[tgt.vill].p].o)) { if (GOAL && GOAL.a === a.id && GOAL.key === JSON.stringify(tgt)) { A.os(0); return; } const v = W.vill[tgt.vill]; orderSlip(a, tgt, tb, '', [['Raid the village', () => doMarch(a, tgt), 'The army burns the village and carries off what it finds. This ends its march for the season.'], [`March on ${esc(W.P[v.p].name)}`, () => order(a, { city: v.p })], ['Send word', () => A.diplo(G.prov[v.p].o)]]); return; }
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
// ---------- the slip beside the goal: what may be done there, or how the battle would end ----------
let GOAL = null; // { a, x, y (the goal on the land), rows or fore, go }
const slipAt = (a, tgt, tb) => tb ? [tb.x, tb.y] : tgt.city != null ? [W.P[tgt.city].x, W.P[tgt.city].y] : [tgt.x, tgt.y];
const osOff = () => { if (!GOAL) return; GOAL = null; V.path = null; reqDraw(); const e = $('oslip'); if (e) e.innerHTML = ''; };
function osPlace(now) { // follows the goal while the map moves; to the right of it, or to the left where there is no room or an army stands on the right
  const e = $('oslip'); if (!GOAL || !e || !e.firstChild) return; const q = proj(GOAL.x, gAt(GOAL.x, GOAL.y), GOAL.y), s = e.firstChild; if (!q || q[0] < 0 || q[0] > innerWidth || q[1] < 0 || q[1] > innerHeight) { if (!now) osOff(); return; } // now: just opened, the eye may not have reached the place yet
  const w = s.offsetWidth, h = s.offsetHeight, u = parseFloat(getComputedStyle(document.documentElement).fontSize), top = clamp(q[1] - h / 2, 9 * u, innerHeight - h - 13 * u), R = q[0] + 5 * u, L = R - 10 * u - w, room = R + w < innerWidth - 6 * u, hid = x => (V.hitA || []).filter(t => t[0] > x - t[2] * .5 && t[0] < x + w + t[2] * .5 && t[1] > top - t[2] * .5 && t[1] < top + h + t[2] * .5).length;
  if (!now && GOAL.left == null) GOAL.left = L > u && hid(R) > hid(L); // chosen once: a slip that hides no army, and that does not jump from side to side
  s.style.left = Math.max(u, room && !GOAL.left ? R : L) + 'px'; s.style.top = top + 'px';
}
function osShow(o, html) { GOAL = o; if (AW.open) { AW.open = ''; renderHud(); } let e = $('oslip'); if (!e) { e = document.createElement('div'); e.id = 'oslip'; e.className = 'k'; $('game').appendChild(e); } e.innerHTML = html; if (e.firstChild) e.firstChild.classList.add('k-rise'); tipHide(); osPlace(1); reqDraw(); }
A.os = i => { const r = GOAL && GOAL.rows[i]; if (!r) return; osOff(); r[1](); };
function orderSlip(a, tgt, tb, note, rows) { const [x, y] = slipAt(a, tgt, tb); osShow({ a: a.id, x, y, key: JSON.stringify(tgt), rows }, `<div class="k-slip k-orders ${note ? 'wide' : ''}">${note ? `<div class="note">${note}</div>` : ''}${rows.map((r, i) => `<button onclick="A.os(${i})" ${r[2] ? `data-tip="${esc(r[2])}"` : ''}><span class="${i ? '' : 'act'}">${r[0]}</span>${!i && !note && V.way ? `<span class="dim">${V.way}</span>` : ''}</button>`).join('')}</div>`); }
const FOREW = { overwhelming: 'We cannot lose', favourable: 'We should win', even: 'It could go either way', poor: 'We should lose', hopeless: 'We will be destroyed' };
function foreSlip(a, tgt, tb, o) { // o: { storm }
  const at = slipAt(a, tgt, tb), storm = !!(o && o.storm), F0 = forecast(a, tb ? { army: tb.id } : storm ? { city: tgt.city, storm: true } : tgt), s = tgt.city != null && G.prov[tgt.city], left = storm && s.siege ? Math.max(1, siegeNeed(tgt.city) - s.siege.t) : 0, go = storm ? () => { assault(tgt.city); after(); } : () => doMarch(a, tgt), cap = t => esc(t[0].toUpperCase() + t.slice(1));
  const lay = F0.kind === 'siege' && !storm, his = lay && s.siege && s.siege.f !== a.f && !atWar(a.f, s.siege.f) ? s.siege.f : '', wait = lay && !his && !F0.blind ? Math.max(1, siegeNeed(tgt.city) - (s.siege && s.siege.f === a.f ? s.siege.t : 0)) : 0; // no battle comes of it: the word and the losses below are for a storm, and the slip says so
  const kind = lay ? '' : F0.kind === 'out' ? 'They will come out to meet us.' : left ? `If we wait, hunger opens the gates in ${left} season${left > 1 ? 's' : ''}.` : '', num = `${F0.about ? '<small>about</small> ' : ''}${bigNum(F0.men[1])}`, brief = (l, c) => l.slice(0, 2).map(t => `<span class="${c}" data-tip="${esc(cap(t))}">${cap(t.replace(/\s*\([^)]*\)/g, '').split(', ')[0])}</span><br>`).join('');
  const tip = `<b>${cap(F0.odds)}</b><br>We win ${F0.share < .05 ? 'hardly ever' : F0.share > .95 ? 'almost every time' : `about ${clamp(Math.round(F0.share * 10), 1, 9)} times of 10`}. Our strength ${r0(F0.my)} against ${F0.about ? 'about ' : ''}${r0(F0.his)}.${F0.blind ? '<br>We do not see the place: only its garrison is counted.' : ''}${F0.kind === 'siege' ? '<br>This word is for a storm of the walls.' : ''}${F0.for.concat(F0.against).length ? '<br>' + F0.for.concat(F0.against).map(cap).join('.<br>') + '.' : ''}`;
  osShow({ a: a.id, x: at[0], y: at[1], key: JSON.stringify(tgt), rows: [['Attack', go], ['Cancel', () => {}]] }, `<div class="k-slip k-fore ${F0.about || F0.odds === 'hopeless' || F0.odds === 'even' ? 'wide' : ''}">${lay ? `<div class="k-fsiege">${his ? `${esc(theRealm(his, 1))} ${many(his) ? 'are' : 'is'} already besieging it: the town will go to them.` : F0.blind ? 'We cannot see whether they will come out.' : 'They will stay behind the walls: we lay siege.'}${wait ? ` Hunger opens the gates in ${wait} season${wait > 1 ? 's' : ''} or sooner.` : ''}<div class="dim">${his ? 'If it came to a storm' : 'If we storm'}</div></div>` : ''}<div class="k-row"><b>${bigNum(F0.men[0])}</b><span class="t" data-tip="${esc(tip)}">${FOREW[F0.odds]}</span><b class="${F0.about ? 'k-abt' : ''}">${num}</b></div><div class="k-bar"><i style="width:${clamp(F0.my / Math.max(1, F0.my + F0.his) * 100, 2, 98)}%"></i></div><div class="k-fw">${F0.blind ? '<span class="bad">We do not see the place: only its garrison is counted.</span><br>' : ''}${brief(F0.for, 'good')}${brief(F0.against, 'bad')}${F0.lose != null ? `${F0.lose ? `We lose about ${bigNum(F0.lose)}` : 'We lose hardly a man'}<br>` : ''}${kind ? `<span class="dim">${kind}</span>` : ''}</div><button class="k-seal" onclick="A.os(0)">${storm ? 'Storm' : his ? 'March<br>here' : lay && !F0.blind ? 'Lay<br>siege' : 'Attack'}</button></div>`);
}
A.selArmy = id => { const a = G.armies[id]; if (!a) return; closeModal(); slipOff(); /* by the mouse a letter is put away by the press itself, by the keys here */ V.army = id; V.sel = null; V.vill = null; V.alist = false; V.reachKey = null; centerAt(a.x, a.y); refresh(); };
A.setGen = (id, c) => { if (c) setGeneral(G.chars[c], G.armies[id]); refresh(); };
A.stance = (id, v) => { G.armies[id].st = +v; };
A.assault = p => { const a = (V.army && G.armies[V.army] && G.armies[V.army].city === p && G.armies[V.army]) || armiesAt(p).find(b => b.f === G.player); if (a) foreSlip(a, { city: p }, null, { storm: true }); };
A.sally = p => { sally(p); after(); };
A.halt = id => { G.armies[id].dest = null; refresh(); };
A.halve = id => { const a = G.armies[id]; if (!a || a.units.length < 2) return; if (besiegedInside(a)) { toast('The army is shut inside the walls.'); return; } const ord = a.units.map((u, i) => i).sort((x, y) => (a.units[x].t < a.units[y].t ? -1 : a.units[x].t > a.units[y].t ? 1 : a.units[y].men - a.units[x].men)), take = {}; ord.forEach((i, k) => { if (k % 2) take[i] = 1; }); const b = mkArmy(a.f, a.p, []); b.x = a.x + (a.city == null ? 7 : 0); b.y = a.y; b.city = a.city; b.refT = a.refT; if (a.relief) b.relief = a.relief; b.st = a.st; b.units = a.units.filter((u, i) => take[i]); a.units = a.units.filter((u, i) => !take[i]); b.mp = Math.min(a.mp, armyMP(b)); a.mp = Math.min(a.mp, armyMP(a)); V.reachKey = null; mapDirty = true; refresh(); toast(`Divided: ${a.units.length} and ${b.units.length} units.`); };
A.split = id => { const a = G.armies[id], ix = checked(); if (!ix.length || ix.length >= a.units.length) { toast('Click some of the units, not all, then Detach.'); return; } const b = mkArmy(a.f, a.p, []); b.x = a.x + (a.city == null ? 7 : 0); b.y = a.y; b.city = a.city; b.refT = a.refT; if (a.relief) b.relief = a.relief; b.units = a.units.filter((u, i) => ix.includes(i)); a.units = a.units.filter((u, i) => !ix.includes(i)); b.mp = Math.min(a.mp, armyMP(b)); a.mp = Math.min(a.mp, armyMP(a)); V.army = b.id; V.reachKey = null; refresh(); };
A.disband = id => { const a = G.armies[id], ix = checked(); if (!ix.length) { toast('Click the units to disband first.'); return; } a.units = a.units.filter((u, i) => !ix.includes(i)); if (!a.units.length) { destroyArmy(a); V.army = null; } refresh(); };
