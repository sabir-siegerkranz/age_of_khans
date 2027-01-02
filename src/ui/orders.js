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
// what the slip must leave in sight, as boxes on the screen with their weight: the goal, its name and its men, our army; then the other men and towns
function osSeen() {
  const me = G.armies[GOAL.a], t = JSON.parse(GOAL.key), out = [];
  for (const h of V.hitA || []) { const c = (V.plA || []).find(r => r[1] === h[3]), b = [h[0] - h[2], h[1] - h[2], h[0] + h[2], h[1] + h[2]]; out.push([c ? [Math.min(b[0], c[0][0]), Math.min(b[1], c[0][1]), Math.max(b[2], c[0][2]), Math.max(b[3], c[0][3])] : b, h[3] === t.army ? 9 : me && h[3] === me.id ? 6 : 2, h[3] === t.army]); }
  for (const h of V.hitC || []) out.push([[h[0] - h[2], h[1] - h[2], h[0] + h[2], h[1] + h[2] * .7], h[3] === t.city ? 9 : 1, h[3] === t.city]);
  for (const [r, p] of V.plC || []) out.push([r, p === t.city ? 9 : 2, p === t.city]);
  return out;
}
function osPlace(now) { // follows the goal while the map moves. It stands below the goal, above or beside it: where it hides the least
  const e = $('oslip'); if (!GOAL || !e || !e.firstChild) return; const q = proj(GOAL.x, gAt(GOAL.x, GOAL.y), GOAL.y), s = e.firstChild; if (!q || q[0] < 0 || q[0] > innerWidth || q[1] < 0 || q[1] > innerHeight) { if (!now) osOff(); return; } // now: just opened, the eye may not have reached the place yet
  const w = s.offsetWidth, h = s.offsetHeight, u = parseFloat(getComputedStyle(document.documentElement).fontSize), all = osSeen(), T = [q[0] - 2 * u, q[1] - 2 * u, q[0] + 2 * u, q[1] + 2 * u], gap = 1.6 * u;
  for (const [r, , goal] of all) if (goal) for (const k of [0, 1, 2, 3]) T[k] = k < 2 ? Math.min(T[k], r[k]) : Math.max(T[k], r[k]);
  const my = (T[1] + T[3] - h) / 2, at = [[q[0] - w * .85, T[3] + gap], [q[0] - w * .5, T[3] + gap], [q[0] - w * .15, T[3] + gap], [T[2] + gap, my], [T[0] - gap - w, my], [T[2] + gap, T[3] - h * .3], [T[0] - gap - w, T[3] - h * .3], [T[2] + gap, T[1] - h * .7], [T[0] - gap - w, T[1] - h * .7], [q[0] - w * .5, T[1] - gap - h]].map(([x, y]) => [clamp(x, u, innerWidth - w - 6 * u), clamp(y, 9 * u, innerHeight - h - 13 * u)]);
  let n = GOAL.at; if (n == null) { let least = 1e9; at.forEach(([x, y], i) => { let c = i * .004; for (const [r, v] of all) c += v * Math.max(0, Math.min(r[2], x + w + u) - Math.max(r[0], x - u)) * Math.max(0, Math.min(r[3], y + h + u) - Math.max(r[1], y - u)) / (w * h); if (c < least) { least = c; n = i; } }); if (!now) GOAL.at = n; } // chosen once, so that it does not jump about while the map moves
  s.style.left = at[n][0] + 'px'; s.style.top = at[n][1] + 'px';
}
function osShow(o, html) { GOAL = o; if (AW.open) { AW.open = ''; renderHud(); } let e = $('oslip'); if (!e) { e = document.createElement('div'); e.id = 'oslip'; e.className = 'k'; $('game').appendChild(e); } e.innerHTML = html; if (e.firstChild) e.firstChild.classList.add('k-rise'); tipHide(); osPlace(1); reqDraw(); }
A.os = i => { const r = GOAL && GOAL.rows[i]; if (!r) return; osOff(); r[1](); };
function orderSlip(a, tgt, tb, note, rows) { const [x, y] = slipAt(a, tgt, tb); osShow({ a: a.id, x, y, key: JSON.stringify(tgt), rows }, `<div class="k-slip k-orders ${note ? 'wide' : ''}">${note ? `<div class="note">${note}</div>` : ''}${rows.map((r, i) => `<button onclick="A.os(${i})" ${r[2] ? `data-tip="${esc(r[2])}"` : ''}><span class="${i ? '' : 'act'}">${r[0]}</span>${!i && !note && V.way ? `<span class="dim">${V.way}</span>` : ''}</button>`).join('')}</div>`); }
const FOREW = { overwhelming: 'We cannot lose', favourable: 'We should win', even: 'It could go either way', poor: 'We should lose', hopeless: 'We will be beaten back' };
const foreWord = F0 => F0.odds === 'hopeless' && F0.lose >= F0.men[0] * .8 ? 'We will be destroyed' : FOREW[F0.odds]; // the word must not quarrel with the losses under it: most lost battles leave half of the army alive
// the causes of a battle to come in a few words, one line each: [for us, against us]. The whole sentence stands in the hint
const WHYW = { numbers: ['We have more men', 'They have more men'], arms: ['Our troops are better', 'Their troops are better'], walls: ['Our walls are strong', 'Their walls are strong'], ground: ['We hold the heights', 'They hold the heights'], woods: ['We hold the woods', 'They hold the woods'],
  horse: ['Their horse is little use', 'Our horse is little use'], pikes: ['Our foot holds their horse', 'Their foot holds our horse'], overrun: ['Our horse reaches their guns', 'Their horse reaches our guns'], shot: ['Our guns tear their ranks', 'Their guns tear our ranks'], plain: ['The ground suits our horse', 'The ground suits their horse'], command: ['Our command is better', 'Their command is better'], talent: ['Our generals are gifted', 'Their generals are gifted'], arts: ['Our muskets are better', 'Their muskets are better'],
  seasoned: ['Our men are seasoned', 'Their men are seasoned'], stance: ['Our order is better', 'Their order is better'], winter: ['They attack through snow', 'We attack through snow'], home: ['We fight on our own land', 'They fight on their own land'] };
function whyBrief(F0, p, s) { // s: 0 for us, 1 against us; two lines at most, better troops under a better command are one of them
  const c = s ? F0.causes.against : F0.causes.for, full = s ? F0.against : F0.for, both = !s && c.includes('arms') && c.includes('command'), key = k => k === 'ground' && W.P[p].ter === 'f' ? 'woods' : k === 'horse' && / suits? /.test(full[c.indexOf(k)]) ? 'plain' : k, cap = t => t[0].toUpperCase() + t.slice(1);
  return c.map((k, i) => both && k === 'command' && c.indexOf('arms') < i || both && k === 'arms' && c.indexOf('command') < i ? null : both && (k === 'arms' || k === 'command') ? ['Better troops and command', [c.indexOf('arms'), c.indexOf('command')].map(j => full[j]).map(cap).join('.<br>')] : [WHYW[key(k)][s], cap(full[i])]).filter(Boolean).slice(0, 2).map(x => `<span class="k-cause ${s ? 'bad' : 'good'}" data-tip="${esc(grouped(x[1]) + '.')}">${x[0]}</span>`).join('');
}
function leadLine(F0) { // who leads us and what he gives in this battle, before it is fought
  const L = F0.lead; if (!L) return '<span class="k-cause bad" data-tip="No general leads this army.">No general leads us</span>';
  const first = L.gifts[0] || 'command ' + plusPct(L.cmd * LEAD.cmd), times = x => x < .05 ? 'hardly ever' : x > .95 ? 'almost every time' : `about ${clamp(Math.round(x * 10), 1, 9)} times of 10`;
  const tip = `<b>${esc(L.name)}</b><br>Command ${L.cmd}: ${plusPct(L.cmd * LEAD.cmd)}.${L.gifts.length ? '<br>' + esc(L.gifts.join(', ')) + '.' : '<br>No gift of his tells in this battle.'}${L.without != null && times(F0.share) !== times(L.without) ? `<br>With him we win ${times(F0.share)}, with no general ${times(L.without)}.` : ''}`;
  return `<span class="k-ink" data-tip="${esc(tip)}">${esc(L.name)}: ${esc(first)}</span>`;
}
function foreSlip(a, tgt, tb, o) { // o: { storm }
  const at = slipAt(a, tgt, tb), storm = !!(o && o.storm), F0 = forecast(a, tb ? { army: tb.id } : storm ? { city: tgt.city, storm: true } : tgt), s = tgt.city != null && G.prov[tgt.city], left = storm && s.siege ? siegeLeft(tgt.city) : 0, go = storm ? () => { assault(tgt.city); after(); } : () => doMarch(a, tgt), cap = t => esc(t[0].toUpperCase() + t.slice(1));
  const lay = F0.kind === 'siege' && !storm, his = lay && s.siege && s.siege.f !== a.f && !atWar(a.f, s.siege.f) ? s.siege.f : '', wait = lay && !his && !F0.blind ? Math.max(1, siegeNeed(tgt.city) - (s.siege && s.siege.f === a.f ? s.siege.t : 0)) : 0; // no battle comes of it: the word and the losses below are for a storm, and the slip says so
  const Z = tb ? null : storm ? stormSides(tgt.city, a.f, a) : marchSides(a, tgt, F0.blind), walls = !!Z && !!Z.gar && Z.Ds.length > 0 && garMen(tgt.city) > 0; // the cloth over their army tells its own men alone, the number here has the men of the walls in it too
  const kind = lay ? '' : F0.kind === 'out' ? 'They will meet us outside.' : left ? `If we wait, it ${fallsIn(tgt.city)}.` : '', num = `${F0.about ? '<small>about</small> ' : ''}${bigNum(F0.men[1])}`, place = tb ? tb.p : tgt.city != null ? tgt.city : G.armies[tgt.army].p;
  const tip = `<b>${oddsWord(F0.share)}</b><br>We win ${F0.share < .05 ? 'hardly ever' : F0.share > .95 ? 'almost every time' : `about ${clamp(Math.round(F0.share * 10), 1, 9)} times of 10`}. Our strength ${bigNum(F0.my)} against ${F0.about ? 'about ' : ''}${bigNum(F0.his)}.${F0.blind ? '<br>We do not see the place: only its garrison is counted.' : ''}${F0.kind === 'siege' ? '<br>This word is for a storm of the walls.' : ''}${F0.for.concat(F0.against).length ? '<br>' + grouped(F0.for.concat(F0.against).map(cap).join('.<br>')) + '.' : ''}`;
  osShow({ a: a.id, x: at[0], y: at[1], key: JSON.stringify(tgt), rows: [['Attack', go], ['Cancel', () => {}]] }, `<div class="k-slip k-fore">${lay ? `<div class="k-fsiege">${his ? `${esc(theRealm(his, 1))} ${many(his) ? 'are' : 'is'} already besieging it: the town will go to them.` : F0.blind ? 'We cannot see whether they will come out.' : 'They will stay behind the walls: we lay siege.'}${wait ? ` ${s.siege && s.siege.f === a.f ? `It ${fallsIn(tgt.city, wait)}` : `Once shut in, it ${fallsIn(tgt.city, wait)}${wait > 2 ? ' or sooner' : ''}`}.` : ''}<div class="k-ink">${his ? 'If it came to a storm' : 'If we storm'}</div></div>` : ''}<div class="k-row"><b>${bigNum(F0.men[0])}</b><span class="t" data-tip="${esc(tip)}">${foreWord(F0)}</span><b${F0.about ? ' class="k-abt" data-tip="About so many: we have no people there to count them."' : ''}>${num}</b></div><div class="k-bar"><i style="width:${clamp(F0.my / Math.max(1, F0.my + F0.his) * 100, 2, 98)}%"></i></div><div class="k-fw">${F0.blind ? '<span class="k-cause bad" data-tip="We do not see the place: only its garrison is counted.">We see only the garrison</span>' : ''}${walls ? '<span class="k-ink">Garrison included</span>' : ''}${leadLine(F0)}${whyBrief(F0, place, 0)}${whyBrief(F0, place, 1)}${F0.lose != null ? `<span class="k-cause">${F0.lose ? `We lose about ${bigNum(F0.lose)}` : 'We lose hardly a man'}</span>` : ''}${kind ? `<span class="k-ink">${kind}</span>` : ''}</div><button class="k-seal" onclick="A.os(0)">${storm ? 'Storm' : his ? 'March<br>here' : lay && !F0.blind ? 'Lay<br>siege' : 'Attack'}</button></div>`);
  const r = $('oslip').querySelector('.k-row'), t = r.querySelector('.t'); if (t.scrollWidth > t.clientWidth) { r.classList.add('long'); osPlace(1); } // a long word of the outcome takes the line above the numbers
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
