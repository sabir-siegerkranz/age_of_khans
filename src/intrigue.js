'use strict';
// ===================== INTRIGUE AND THE FINER DIPLOMACY =====================
// ---------- networks, watchers, secret work ----------
Object.assign(MISSIONS, {
  scout: { n: 'Count Their Armies', cost: 40, t: 1, d: 'For two years we know their treasury, their armies and their plans.', easy: .25 },
  caravan: { n: 'Waylay a Caravan', cost: 60, t: 2, d: 'Their merchants lose a season of trade; the gold comes to us.', easy: .05 },
  rumour: { n: 'Spread Rumours', cost: 80, t: 2, net: 15, d: 'Set them against their best friend. An alliance may break.' },
  bribe: { n: 'Buy a Commander', cost: 170, t: 2, net: 25, d: 'Their least loyal general, or a governor if there is none, leaves his post; if he loves his master little, he comes over to us. The ruler\'s own blood cannot be bought.' },
  claimant: { n: 'Raise a Claimant', cost: 280, t: 4, net: 45, d: 'A cousin with a better claim appears, and gold behind him. Order collapses in all their towns.' },
});
const MIS_ORDER = ['scout', 'steal', 'caravan', 'rumour', 'unrest', 'sabotage', 'bribe', 'claimant', 'kill'];
const netOf = (f, t) => G.net && G.net[f + '>' + t] || 0;
function netAdd(f, t, v) { if (!G.net) G.net = {}; const k = f + '>' + t, n = clamp((G.net[k] || 0) + v, 0, 100); if (n > .5) G.net[k] = n; else delete G.net[k]; }
const netMan = (f, t) => charsOf(f).find(c => c.mis && c.mis.type === 'net' && c.mis.f === t);
function plantNet(c, t) { freeChar(c); c.guard = 0; c.mis = { type: 'net', f: t, p: F(t).cap >= 0 ? F(t).cap : 0, t: 1 }; }
const watcher = f => charsOf(f).filter(c => c.guard && !c.mis && !c.army && c.gov == null && !c.bey).sort((a, b) => cst(b, 'cun') - cst(a, 'cun'))[0];
function setWatch(c) { for (const x of charsOf(c.f)) x.guard = 0; freeChar(c); c.guard = 1; }
function chanceParts(c, type, tf) { // the same sum the game rolls against
  const tr = ruler(tf), w = watcher(tf), out = [['Any man\'s luck', .35], [c.n + '\'s Cunning ' + cst(c, 'cun'), cst(c, 'cun') * .06]]; if (hasTech(c.f, 'spies')) out.push(['Our Network of Informers', .2]); const n = netOf(c.f, tf); if (n) out.push(['Our people there (' + Math.round(n) + ')', n * .0025]); if (MISSIONS[type].easy) out.push(['Simple work', MISSIONS[type].easy]);
  if (tr) out.push([tr.n + '\'s Cunning', -cst(tr, 'cun') * .03]); if (hasTech(tf, 'spies')) out.push(['Their informers', -.15]); if (w) out.push(['A man watches over their court', -cst(w, 'cun') * .025]); if (type === 'kill') out.push(['Guards and food-tasters', -.2]); if (type === 'claimant') out.push(['A great undertaking', -.1]); return out;
}
missionChance = function (c, type, tf) { let p = 0; for (const x of chanceParts(c, type, tf)) p += x[1]; return clamp(p, .05, .95); };
const caughtOdds = (c, tf) => clamp(.35 + (watcher(tf) ? cst(watcher(tf), 'cun') * .03 : 0) - netOf(c.f, tf) * .002, .1, .7);
const canBuy = tf => charsOf(tf).filter(x => (x.army || x.gov != null) && !x.fam && x.role !== 'ruler').sort((a, b) => (b.army ? 1 : 0) - (a.army ? 1 : 0) || a.loy - b.loy)[0];
const bestFriend = (f, tf) => Object.keys(G.fac).filter(o => alive(o) && o !== f && o !== tf && o !== 'ind' && rel(o, tf) > 5).sort((a, b) => rel(b, tf) - rel(a, tf))[0];
const FRIENDS = 15; // what a successful errand brings when there was nothing to win: people of ours in that land
function misVain(f, type, tf, p) { // why an errand cannot bring what it is meant for today even if the man succeeds, and wins us only FRIENDS; '' when it can
  if (type === 'steal') return Object.keys(F(tf).tech).some(t => !hasTech(f, t) && reqOk(f, t)) ? '' : 'They know nothing we could learn now.';
  if (type === 'rumour') return bestFriend(f, tf) ? '' : 'They have no friends to lose.';
  if (type === 'bribe') return canBuy(tf) ? '' : 'They have no commander we could buy.';
  if (type === 'sabotage') { const s = G.prov[p]; return !s || s.siege && s.siege.f === f || Object.keys(s.b).length ? '' : 'There is nothing to burn in this town.'; }
  return '';
}
const knowsOf = (f, t) => f === t || vassalOf(t, f) || allied(f, t) || (G.intel && G.intel[f + '>' + t] > G.turn);
function hitByUnknown(c, what) { const w = watcher(c.f === G.player ? c.mis0.f : G.player); plog(`${what}${w && rnd() < .3 + cst(w, 'cun') * .06 ? ` ${w.n} has found the hand behind it: ${fname(c.f)}.` : ' No one knows whose hand it was.'}`, 'bad'); }
const oldResolve = resolveMission;
resolveMission = function (c) {
  const m = c.mis, me = c.f === G.player, tn = m && fname(m.f), vic = m && m.f === G.player; if (!m) return; if (!alive(m.f) || !alive(c.f)) { c.mis = null; return; } c.mis0 = { f: m.f };
  if (m.type === 'jail') { c.mis = null; return; }
  if ((m.type === 'unrest' || m.type === 'sabotage') && (!G.prov[m.p] || G.prov[m.p].o !== m.f)) { const l = provsOf(m.f); if (!l.length) { c.mis = null; return; } m.p = pick(l); } // the town has changed hands since he set out
  if (m.type === 'net') { const risk = .012 + (watcher(m.f) ? cst(watcher(m.f), 'cun') * .004 : 0); if (rnd() < risk) { c.mis = null; netAdd(c.f, m.f, -25); return caught(c, m.f); } netAdd(c.f, m.f, 3 + cst(c, 'cun') * .7); m.t = 1; return; }
  if (rnd() >= missionChance(c, m.type, m.f)) { c.mis = null; if (rnd() < caughtOdds(c, m.f)) return caught(c, m.f); if (me) plog(`${c.n} returns from ${tn} empty-handed.`, 'bad'); netAdd(c.f, m.f, -4); return; }
  c.mis = null; c.xp += 2; if (rnd() < .3 && c.cun < 10) c.cun++; const vain = misVain(c.f, m.type, m.f, m.p); netAdd(c.f, m.f, vain ? FRIENDS : 3); const s = G.prov[m.p], fs = F(c.f), ts = F(m.f);
  if (vain) { if (me) plog(`${c.n} is back from ${tn}. ${vain} But he has made friends there: our web grows by ${FRIENDS}.`, 'good'); return; }
  if (m.type === 'scout') { if (!G.intel) G.intel = {}; G.intel[c.f + '>' + m.f] = G.turn + 8; if (me) plog(`${c.n} is back from ${tn} with every regiment and every chest counted.`, 'good'); }
  else if (m.type === 'caravan') { const g = Math.round(clamp(95 + income(m.f).trade * 3, 95, Math.max(95, ts.gold * .4 + 60))); fs.gold += g; ts.gold -= g * .7; if (me) plog(`A caravan of ${tn} did not arrive. We have ${g} gold that nobody will ask about.`, 'good'); if (vic) hitByUnknown(c, 'One of our caravans was robbed on the road.'); }
  else if (m.type === 'rumour') { const fr = bestFriend(c.f, m.f); addRel(fr, m.f, -30, 'Evil rumours'); const br = allied(fr, m.f) && rnd() < .5; if (br) delete G.ally[K(fr, m.f)]; if (me) plog(`${fname(fr)} ${have(fr)} begun to hear strange things about ${tn}${br ? ', and their alliance is broken' : ''}.`, 'good'); if (vic) hitByUnknown(c, `Letters in our name, which we never wrote, have reached ${fname(fr)}.`); if (br) UI.hook('diplo'); }
  else if (m.type === 'bribe') { const g = canBuy(m.f); freeChar(g); if (g.loy < 55) { g.f = c.f; g.loy = 45; if (me) plog(`${g.n} has left ${tn} and entered our service.`, 'good'); } else { g.loy = Math.max(5, g.loy - 40); if (me) plog(`${g.n} has taken our gold and gone home to his village.`, 'good'); } if (vic) hitByUnknown(c, `${g.n} has abandoned his post.`); }
  else if (m.type === 'claimant') { for (const p of provsOf(m.f)) G.prov[p].order = Math.max(0, G.prov[p].order - 26); ts.pres = Math.max(0, ts.pres - 12); for (const x of charsOf(m.f)) if (!x.fam) x.loy = Math.max(0, x.loy - 12); if (me) plog(`Half of ${tn} is speaking of the true heir. We know him well: we pay for his horses.`, 'good'); if (vic) G.pend.push({ k: 'news', t: 'A Claimant', x: 'A man who calls himself the rightful heir is riding from town to town with money in his saddlebags. Order collapses, and courtiers look at one another.' }); }
  else { const lost = m.type === 'steal' ? null : 1; c.mis = m; const was = c.mis; const r0_ = rnd; let n = 0; rnd = function () { return n++ === 0 ? 0 : r0_(); }; const xp = c.xp, cu = c.cun; try { oldResolve(c); } finally { rnd = r0_; } c.xp = xp; c.cun = cu; if (vic) { if (m.type === 'steal') { if (watcher(G.player)) hitByUnknown(c, 'Papers are missing from the divan.'); } else if (m.type === 'unrest') hitByUnknown(c, `Strangers with full purses have been stirring up ${W.P[m.p].name}.`); else if (m.type === 'sabotage') hitByUnknown(c, `A fire in ${W.P[m.p].name}, and not by accident.`); } }
};
function caught(c, tf) { if (F(c.f).heir === c.id) F(c.f).heir = null; // a spy in the captor's hands
  addRel(c.f, tf, -12, 'Spies caught'); if (tf === G.player) { G.pend.push({ k: 'spy', c: c.id }); c.jail = tf; c.mis = { type: 'jail', f: tf, p: 0, t: 99 }; return; }
  if (c.f === G.player) { c.mis = { type: 'jail', f: tf, p: 0, t: 99 }; G.pend.push({ k: 'ransom', c: c.id, f: tf, g: 90 + c.lvl * 20 + cst(c, 'cun') * 8 }); return; }
  if (rnd() < .6) killChar(c, 'was executed as a spy');
}
function aiSpy(f) { // the others play the same game, against us as well
  if (GREAT[f] && rnd() < .6) return; const fs = F(f); if (fs.gold < 220 || rnd() > .1) return; const men = charsOf(f).filter(c => c.role !== 'ruler' && age(c) >= 18 && !c.army && !c.mis && !c.bey && c.id !== fs.heir).sort((a, b) => cst(b, 'cun') - cst(a, 'cun')); if (!watcher(f) && men.length > 2 && rnd() < .4) { setWatch(men[1]); return; } const c = men[0]; if (!c || cst(c, 'cun') < 4) return;
  const en = enemiesOf(f).filter(x => x !== 'ind'), t = en.length ? pick(en) : neighborsOf(f).filter(o => rel(f, o) < 5 && !friendly(f, o)).sort((a, b) => rel(f, a) - rel(f, b))[0]; if (!t || !alive(t) || F(t).cap < 0) return; if (t === G.player) { if ((G.spyT || 0) > G.turn) return; G.spyT = G.turn + 7; }
  const n = netOf(f, t); if (n < 45 && rnd() < .4) { plantNet(c, t); c.mis.t = 1; c.mis.until = G.turn + 9; return; } const o = MIS_ORDER.filter(k => fs.gold > MISSIONS[k].cost + 80 && n >= (MISSIONS[k].net || 0) && (en.includes(t) || (k === 'claimant' ? rel(f, t) < -25 : !['kill', 'sabotage'].includes(k))) && !(t === G.player && k === 'scout')); if (!o.length) return; const ps = provsOf(t), dark = o.filter(k => ['claimant', 'bribe', 'sabotage', 'kill', 'rumour'].includes(k)); const k = dark.length && rnd() < .55 ? pick(dark) : pick(o), p = pick(ps); if (!misVain(f, k, t, p)) startMission(c, k, t, p); // no one is sent where there is nothing to win
}
// ---------- treaties of a finer kind ----------
const TRT = { // cost, how long (seasons)
  guar: [0, 40], league: [0, 24], host: [0, 40],
};
const kDir = (a, b) => a + '>' + b;
const gmap = k => G[k] || (G[k] = {});
const guards = (a, b) => (gmap('guar')[kDir(a, b)] || 0) > G.turn; // a has sworn to defend b
const hostageOf = (a, b) => (gmap('host')[kDir(a, b)] || 0) > G.turn; // a holds a son of b
const embargoed = (a, b) => (gmap('emb')[K(a, b)] || 0) > G.turn;
const provPrice = p => Math.round(120 + G.prov[p].pop * 34 + incOf0(p) * 9 + Object.keys(G.prov[p].b).length * 45);
const incOf0 = p => { const i = provIncome(p); return i.tax + i.res + i.trade; };
const tradeable = (f, t) => provsOf(f).filter(p => p !== F(f).cap && !G.prov[p].siege && !inBey(p) && W.P[p].adj.some(q => G.prov[q].o === t));
function attitude(from, to) { // what stands behind every answer: [label, points]
  const out = [['Relations', Math.round(rel(from, to))]], r = ruler(from); if (r) out.push([r.n + '\'s Cunning', cst(r, 'cun')]); if (hasTech(from, 'marry')) out.push(['Dynastic marriages', 10]); if (natV(from, 'dip')) out.push([(NATION[from].find(x => x[2].dip) || [''])[0], natV(from, 'dip')]); if (G.majdip && G.majdip.t > G.turn && from === G.player && G.majdip.f.includes(to)) out.push(['He was our guest', 15]); return out;
}
const NEED = { trade: -5, ally: 50, pass: 20, marry: 15, mission: 30, guar: 0, league: 20, loan: 12, lend: -20, buy: 10, sell: -30, med: 0 };
function answer(type, from, to, arg) { // { ok, need, parts, why }
  const L = attitude(from, to), a = fStr(from), b = fStr(to), add = (n, v) => L.push([n, Math.round(v)]); let need = NEED[type], why = null;
  if (type === 'pass' && GREAT[to]) need = 40; if (type === 'ally') { if (GREAT[to]) why = 'Great powers take protectorates, not allies.'; if (enemiesOf(from).some(e => atWar(to, e))) add('A common enemy', 20); }
  if (type === 'marry' && F(from).marr[to] > G.turn - 80) why = 'There has been a wedding between us already.';
  if (type === 'mission' && !(GREAT[to] || Object.keys(F(to).tech).length > Object.keys(F(from).tech).length + 2)) why = 'They have nothing to teach us.';
  if (type === 'call') { need = 40; const e = arg; if (!allied(from, to) && !vassalOf(to, from)) why = 'They are not bound to us.'; else if (!e || !alive(e) || atWar(to, e)) why = 'They are fighting already.'; else { if (hostageOf(from, to)) add('We hold his son', 20); add('Sworn alliance', 15); add('What they think of ' + fname(e), clamp(-rel(to, e) / 2, -25, 25)); add('Strength of the enemy', -clamp((fStr(e) / Math.max(1, a + b) - .6) * 40, -15, 40)); if (enemiesOf(to).length) add('They have wars of their own', -25); if (GREAT[e]) add('An empire', -30); } }
  if (type === 'guar') { if (GREAT[to] || b > a) why = 'They do not need our protection.'; else if (guards(from, to)) why = 'We have sworn it already.'; }
  if (type === 'league') { const e = arg; if (GREAT[to]) why = 'Empires do not join leagues.'; else if (!e || !alive(e)) why = 'There is no common danger.'; else { add('Fear of ' + fname(e), clamp((fStr(e) / Math.max(1, b) - 1) * 14, 0, 35)); add('What they think of ' + fname(e), clamp(-rel(to, e) / 3, -30, 25)); if (allied(to, e) || F(to).over === e) why = 'They stand with ' + fname(e) + '.'; } }
  if (type === 'loan') { if (F(to).gold < 420) why = 'Their own chests are light.'; if (gmap('loans').l && G.loans.l.some(x => x.d === from)) why = why || 'We already owe one debt.'; }
  if (type === 'lend') { if (F(from).gold < 300) why = 'We have not enough gold.'; if (F(to).gold > 900) why = 'They have no need of it.'; if (from === G.player && refused(to, 'loan')) why = why || 'We turned their envoy away. They will not take our gold now.'; }
  if (type === 'buy') { const p = arg; if (p == null || G.prov[p].o !== to) why = 'No province of theirs borders ours.'; else { if (F(from).gold < provPrice(p)) why = 'We have not the ' + provPrice(p) + ' gold.'; add(ownPeople(to, p) ? 'Their own people live there' : 'A foreign people lives there', ownPeople(to, p) ? -45 : 15); if (F(to).gold < 100) add('They need money', 25); if (nProv(to) < 5) add('They have few lands', -30); if (G.prov[p].order < 35) add('It is a restless land', 12); if (GREAT[to]) add('Empires do not sell', -60); } }
  if (type === 'sell') { const p = arg; if (p == null || G.prov[p].o !== from) why = 'No province of ours borders theirs.'; else { if (F(to).gold < provPrice(p) * .8) why = 'They cannot pay ' + Math.round(provPrice(p) * .8) + ' gold.'; add(ownPeople(to, p) ? 'Their own people live there' : 'A foreign people lives there', ownPeople(to, p) ? 30 : -30); if (G.prov[p].order < 35) add('It is a restless land', -15); } }
  if (type === 'med') { const e = arg; if (!e || !alive(e)) why = 'They are at war with no one we could speak to.'; else { const w = G.turn - (G.war[K(to, e)] ?? G.turn); need = 25; add('Weariness of war', clamp(w * 3, 0, 40)); add('What the other side thinks of us', clamp(rel(from, e) / 2, -30, 30)); if (G.swar[K(to, e)] > G.turn) why = 'This war is bound to great events.'; } }
  if (type === 'host') { need = 0; if (hostageOf(from, to)) why = 'His son is at our court already.'; else if (GREAT[to]) why = 'An empire sends no hostages.'; else { L.length = 0; add('Our strength against theirs', clamp((a / Math.max(1, b) - 1.5) * 30, -40, 50)); if (vassalOf(to, from)) add('Our vassal', 40); add('Relations', rel(from, to) / 3); } }
  if (type === 'ultim') { need = 0; if (F(to).gold < 60) why = 'Their treasury is empty: there is nothing to take.'; else if ((G.truce[K(from, to)] || 0) > G.turn) why = 'A truce binds us.'; else if (GREAT[to]) why = 'An empire does not take ultimatums.'; else { L.length = 0; add('Our strength against theirs', clamp((a / Math.max(1, b) - 1.7) * 40, -60, 60)); for (const o in G.fac) if (alive(o) && o !== from && (allied(o, to) || guards(o, to) || F(to).over === o)) add(fname(o) + ' stands behind them', -clamp(fStr(o) / Math.max(1, a) * 40, 5, 50)); if (enemiesOf(to).length) add('They have wars already', 15); add('Relations', rel(from, to) / 5); } }
  let t = 0; for (const x of L) t += x[1]; return { ok: !why && t >= need, need, sum: t, parts: L, why };
}
function danger(me, sel) { return neighborsOf(sel).concat(neighborsOf(me)).filter((e, i, a) => a.indexOf(e) === i && e !== me && e !== sel && !friendly(me, e) && fStr(e) > fStr(me) * .9).sort((x, y) => fStr(y) - fStr(x) + rel(sel, x) - rel(sel, y))[0]; }
const medFoe = (me, sel) => enemiesOf(sel).filter(e => e !== me && e !== 'ind' && !atWar(me, e) && !(G.swar[K(sel, e)] > G.turn)).sort((a, b) => rel(me, b) - rel(me, a))[0];
function treat(type, from, to, arg) { // carries it out for anyone; returns { ok, msg }
  const A_ = answer(type, from, to, arg), fs = F(from), ts = F(to), me = from === G.player;
  if (type === 'ultim') { if (A_.why) return { msg: A_.why }; if (A_.ok) { const g = Math.round(clamp(ts.gold * .6, 0, 600)); ts.gold -= g; fs.gold += g; fs.pres += 5; addRel(from, to, -25, 'An ultimatum'); G.truce[K(from, to)] = G.turn + 8; return { ok: 1, msg: `They bow and pay ${g} gold.` }; } declareWar(from, to, to === G.player ? { why: { k: 'refused' } } : null); return { ok: 1, msg: 'They tore up the letter. It is war.' }; }
  if (!A_.ok) return { msg: A_.why || 'They refuse.' };
  switch (type) {
    case 'call': declareWar(to, arg, { noCall: 1, why: { k: 'called', of: from } }); addRel(from, to, -4, 'Called to a war not their own'); return { ok: 1, msg: `They will ride with us against ${fname(arg)}.` };
    case 'guar': gmap('guar')[kDir(from, to)] = G.turn + TRT.guar[1]; addRel(from, to, 15, 'A promise to defend them'); for (const o of neighborsOf(to)) if (o !== from && rel(o, to) < 0) addRel(from, o, -4, 'We defend their enemy'); return { ok: 1, msg: 'Whoever attacks them in the next ten years will answer to us.' };
    case 'league': G.ally[K(from, to)] = 1; gmap('league')[K(from, to)] = G.turn + TRT.league[1]; addRel(from, to, 8, 'A league sworn'); addRel(from, arg, -15, 'A league against them'); addRel(to, arg, -15, 'A league against them'); return { ok: 1, msg: `A league against ${fname(arg)} is sworn for six years.` };
    case 'loan': ts.gold -= 300; fs.gold += 300; lend(to, from); return { ok: 1, msg: '300 gold now; 45 a season for eight seasons in return.' };
    case 'lend': fs.gold -= 300; ts.gold += 300; lend(from, to); addRel(from, to, 10, 'Gold lent in need'); return { ok: 1, msg: 'They take 300 gold and will pay back 45 a season for eight seasons.' };
    case 'buy': { const c = provPrice(arg); fs.gold -= c; ts.gold += c; transfer(arg, from); G.prov[arg].conq = 2; return { ok: 1, msg: `${W.P[arg].name} is ours for ${c} gold.` }; }
    case 'sell': { const c = Math.round(provPrice(arg) * .8); ts.gold -= c; fs.gold += c; transfer(arg, to); addRel(from, to, 10, 'A town sold'); return { ok: 1, msg: `${W.P[arg].name} is sold for ${c} gold.` }; }
    case 'med': makePeace(to, arg, 12); fs.pres += 8; addRel(from, to, 12, 'Peace made in our tent'); addRel(from, arg, 12, 'Peace made in our tent'); return { ok: 1, msg: `Peace between ${fname(to)} and ${fname(arg)} is signed in our tent.` };
    case 'host': gmap('host')[kDir(from, to)] = G.turn + TRT.host[1]; addRel(from, to, vassalOf(to, from) ? -4 : -10, 'A son held as hostage'); return { ok: 1, msg: 'His son will grow up at our court. While he is here, they will not march on us of their own will; an ally or an overlord may still call them.' };
  }
  return { msg: 'Impossible.' };
}
function embargo(from, to) { delete G.trade[K(from, to)]; gmap('emb')[K(from, to)] = G.turn + 12; addRel(from, to, -20, 'An embargo'); let n = 0; for (const o in G.fac) if (alive(o) && o !== from && trading(o, to) && (F(o).over === from || allied(o, from) || rel(o, from) > rel(o, to) + 25)) { delete G.trade[K(o, to)]; addRel(o, to, -10, 'An embargo'); n++; } if (to === G.player) G.pend.push({ k: 'news', t: 'The Roads Are Shut', x: `${fname(from)} ${many(from) ? 'have forbidden their' : 'has forbidden its'} merchants to deal with us${n ? `, and ${n} other realm${n > 1 ? 's have' : ' has'} followed` : ''}.` }); return n; }
function lend(cr, d, v, n) { const L = gmap('loans'); (L.l = L.l || []).push({ c: cr, d, n: n || 8, v: v || 45 }); }
const debtDue = x => x.n > 0 && !x.late && alive(x.c) && alive(x.d) && !atWar(x.c, x.d) ? x.v : 0; // what comes of a loan this season. late: the debtor's chest was empty last season and he has let it be known that he will not pay now
const owes = (d, c) => ((G.loans && G.loans.l) || []).find(x => x.d === d && x.c === c);
const oldWar = declareWar;
declareWar = function (a, b, o) { // treaties of protection wake up when war begins
  const k = K(a, b), was = G.war[k] !== undefined; if (!was) { for (const m of ['league', 'emb']) if (G[m]) delete G[m][k]; const bad = guards(a, b); if (G.guar) { delete G.guar[kDir(a, b)]; delete G.guar[kDir(b, a)]; } if (hostageOf(b, a) && alive(a)) { delete G.host[kDir(b, a)]; F(a).pres = Math.max(0, F(a).pres - 10); if (a === G.player) plog('Our son was in their hands. The court does not speak of it.', 'bad'); } if (bad && alive(a)) { F(a).pres = Math.max(0, F(a).pres - 12); } }
  oldWar(a, b, o); if (was || G.war[k] === undefined || (o && o.noCall)) return;
  for (const g in G.fac) if (g !== a && g !== b && alive(g) && guards(g, b) && !atWar(g, a) && !friendly(g, a)) { if (g === G.player) { if (!G.pend.some(x => x.k === 'call' && x.ally === b)) G.pend.push({ k: 'call', ally: b, foe: a, guar: 1 }); } else if (fStr(g) + fStr(b) > fStr(a) * .8) oldWar(g, a, { noCall: 1, why: { k: 'guard', of: b } }); else { delete G.guar[kDir(g, b)]; F(g).pres = Math.max(0, F(g).pres - 8); } }
};
// Who of our neighbours has a reason to send to us in time of peace: [what, who, the realm it touches]. pass: he is at war with a neighbour of ours and would march through our land; marry: a friendly house; ally: a friend afraid of somebody
const ELDERS = { jar: 1, che: 1 }; // free communities: elders speak for them, and there is no ruling house to marry into
const realmIn = (f, up) => typeof theRealm === 'function' ? theRealm(f, up) : fname(f); // the name with its article inside a sentence; theRealm is in src/ui/core.js
function embassyWho() {
  const me = G.player, out = [], calm = (f, k) => !refused(f, k) && !atWar(f, me) && !friendly(f, me), nb = neighborsOf(me).filter(alive);
  for (const f of nb) {
    const r = rel(f, me), foes = enemiesOf(f).filter(e => e !== 'ind' && e !== me && alive(e) && !friendly(e, me));
    if (calm(f, 'pass') && r > EMB.pass.rel && !hasPass(f, me)) { const e = foes.find(e => nb.includes(e)); if (e) out.push(['pass', f, e]); }
    if (GREAT[f]) continue; const worst = neighborsOf(f).filter(e => e !== me && alive(e) && rel(f, e) < 0 && !friendly(e, me)).sort((a, b) => rel(f, a) - rel(f, b))[0] || null;
    if (!ELDERS[f] && calm(f, 'marry') && r > EMB.marry.rel && F(me).gold >= -EMB.marry.yes[0] && !(F(me).marr[f] > G.turn - 80) && !(F(f).marr[me] > G.turn - 80)) out.push(['marry', f, worst]);
    const foe = foes.slice().sort((a, b) => fStr(b) - fStr(a))[0], fear = [foe, worst].find(e => e && fStr(e) >= fStr(f)) || null; /* nobody seeks help against a weaker man */ if (calm(f, 'ally') && r > EMB.ally.rel && fear && !F(f).over && !F(me).over) out.push(['ally', f, fear]);
    const deal = (what, e) => { if (calm(f, what) && !(G.turn - ((G.dealT || {})[what] ?? -999) < EMB.rep)) out.push([what, f, e]); }; // an elder sells no fugitive and has one just as a khan does
    if (F(f).gold >= EMB.grain.yes[0]) deal('grain', null); if (foe && F(f).gold >= EMB.men.yes[0]) deal('men', foe); if (F(f).gold >= EMB.builders.yes[0]) deal('builders', null); deal('fled', null);
  }
  return out;
}
const DEALS = { grain: 1, men: 1, builders: 1, fled: 1 };
function embassy() { // no more than one in EMB.gap seasons, and only while we are at peace and nobody else asks
  const me = G.player; if (GREAT[me] || G.turn - (G.embT || 0) < EMB.gap || enemiesOf(me).some(e => e !== 'ind') || G.pend.some(p => ASKS[p.k])) return;
  const l = embassyWho(); if (!l.length || rnd() > EMB.chance) return; const [what, f, e] = pick(l); G.embT = G.turn; if (DEALS[what]) (G.dealT || (G.dealT = {}))[what] = G.turn; asked(f, what); G.pend.push({ k: 'envoy', what, from: f, foe: e });
}
// The window of an envoy for the screen: { title, text, opts: [[answer, its price, what it does, why not]] }, or null if he has nothing left to ask
function envoyAsk(p) {
  const me = G.player, f = p.from, e = p.foe, C = EMB[p.what]; if (!C || !alive(f) || atWar(me, f) || p.what === 'marry' && ELDERS[f]) return null; const n = realmIn(f, 1), do_ = (one, all) => n + ' ' + (many(f) ? all : one), on = e && alive(e) && !friendly(me, e) ? e : null, sg = v => (v > 0 ? '+' : '−') + Math.abs(v), [g, r, x] = C.yes || C.keep;
  const price = more => [g ? sg(g) + ' gold' : '', `${sg(r)} relations`, on ? `${sg(x)} relations with ${realmIn(on)}` : '', more].filter(Boolean).join('. '), no = why => [`${sg(C.no)} relations`, () => addRel(me, f, C.no, why)];
  const yes = (why, hurt, go) => () => { F(me).gold += g; if (g > 0) F(f).gold -= g; if (G.nay) delete G.nay[f + ' ' + p.what]; go(); addRel(me, f, r, why); if (on) addRel(me, on, x, hurt); };
  if (DEALS[p.what]) return dealAsk(p, C, n, do_, on, sg);
  if (p.what === 'pass') { if (!on || !atWar(f, on) || hasPass(f, me)) return null; return { title: do_('asks for the road', 'ask for the road'), text: [`The elçi lays a sealed letter and a gift before you. ${ELDERS[f] ? 'The elders who sent him are' : 'His master is'} at war with ${realmIn(on)} and ${ELDERS[f] ? 'ask' : 'asks'} leave to march through our land.`], opts: [['Let them pass', price('Their armies may cross our land for two years, and ours theirs'), yes('We gave them the road', 'We let their enemy pass', () => { (G.pass || (G.pass = {}))[K(me, f)] = G.turn + C.t; })], ['The road stays shut', ...no('We refused them the road')]] }; }
  if (p.what === 'marry') return { title: do_('seeks a marriage', 'seek a marriage'), text: ['The elçi brings gifts and a letter under his master\'s seal: let a son of one house marry a daughter of the other.' + (on ? ` ${realmIn(on, 1)} will not like it.` : '')], opts: [['Let there be a wedding', price(''), yes('Marriage of our houses', 'We married into the house of their rival', () => { F(me).marr[f] = F(f).marr[me] = G.turn; }), F(me).gold < -g ? 'We have not that much gold' : ''], ['Our house will wait', ...no('We refused them a marriage')]] };
  if (p.what === 'loan') { const [v, k] = C.back; return { title: do_('asks for a loan', 'ask for a loan'), text: [`War${on ? ' with ' + realmIn(on) : ''} has emptied their chests. They ask for ${-g} gold and promise ${v} a season for ${k} seasons. If their realm falls, our gold is lost with it.`], opts: [['Lend it', price(`They give back ${v * k} gold`), yes('Gold we lent them', 'We paid for the war of their enemy', () => { F(f).gold -= g; lend(me, f, v, k); }), F(me).gold < -g ? 'We have not that much gold' : ''], ['We have none to spare', ...no('We refused them a loan')]] }; }
  if (!on || friendly(me, f)) return null; return { title: do_('seeks an alliance', 'seek an alliance'), text: [`They fear ${realmIn(on)} and do not wish to stand alone. The elçi has brought a Quran to swear upon.`.replace('a Quran', FACTIONS[f][2] === 'ch' ? 'a Gospel' : FACTIONS[f][2] === 'bu' ? 'a holy book' : 'a Quran')], opts: [['Swear the alliance', price('Their wars may call us'), yes('Our alliance', 'We swore an alliance with their rival', () => { G.ally[K(me, f)] = 1; })], ['We stand alone', ...no('We refused them an alliance')]] };
}
// The dealings of neighbours (DEALS): the same shape as envoyAsk, the first answer takes what is asked and the last one refuses it
function dealAsk(p, C, n, do_, on, sg) {
  const me = G.player, f = p.from, rn = v => `${sg(v)} relations`, say = (...l) => l.filter(Boolean).join('. ');
  const take = (gold, r, why, go) => () => { F(me).gold += gold; if (gold > 0) F(f).gold -= gold; addRel(me, f, r, why); if (go) go(); }, poor = g => F(me).gold < -g ? 'We have not that much gold' : '';
  const refuse = why => ['Send the elçi home with nothing', rn(C.no), () => addRel(me, f, C.no, why)];
  if (p.what === 'grain') { const [g, r] = C.yes, ord = () => addMod(me, 'order', C.order, C.t, 'Bread is dear: our grain went to a neighbour'), dear = `${sg(C.order)} order everywhere for a year`;
    return { title: do_('asks for bread', 'ask for bread'), text: ['Their harvest has failed, and the elçi asks for grain from our barns. Whatever leaves them, bread will be dearer in our own bazaars.'], opts: [['Sell them the grain', say(`${sg(g)} gold`, rn(r), dear), take(g, r, 'We sold them bread in a hungry year', ord)], ['Send it as a gift', say(rn(C.gift), dear), take(0, C.gift, 'Our gift of bread in a hungry year', ord)], refuse('We would sell them no bread')] }; }
  if (p.what === 'men') { if (!on || !atWar(f, on)) return null; const [g, r, x] = C.yes, k = C.pop;
    return { title: do_('asks for fighting men', 'ask for fighting men'), text: [`They are at war with ${realmIn(on)} and would pay our young men to march under their banner. Not all of them will come home.`], opts: [['Let them go', say(`${sg(g)} gold`, rn(r), `${sg(x)} relations with ${realmIn(on)}`, `The capital loses ${Math.round(k * 100)}% of its people`), take(g, r, 'Our men fought for them', () => { addRel(me, on, x, 'Our men fought against them'); const c = G.prov[F(me).cap]; if (c) c.pop = Math.max(1, c.pop * (1 - k)); })], refuse('We gave them no men')] }; }
  if (p.what === 'builders') { const [g, r] = C.yes;
    return { title: do_('asks for our master builders', 'ask for our master builders'), text: ['Their walls are cracked and they have nobody to raise them. The elçi asks us to lend our masters for a year. What our masters would have learned at home will wait.'], opts: [['Lend the masters', say(`${sg(g)} gold`, rn(r), `${sg(-C.know)} Knowledge`), take(g, r, 'Our masters built for them', () => { const fs = F(me); if (fs.res) fs.tp[fs.res] = Math.max(0, (fs.tp[fs.res] || 0) - C.know); else fs.know = Math.max(0, fs.know - C.know); })], refuse('We would not lend them our masters')] }; }
  const [r1, p1] = C.give, [g, r2, p2] = C.keep;
  return { title: do_('demands a fugitive', 'demand a fugitive'), text: ['A man of rank has fled from them with his family and asks for our roof. The elçi has come after him and asks that he be handed over.'], opts: [['Hand him over', say(rn(r1), `${sg(p1)} prestige`), take(0, r1, 'We gave up their fugitive', () => { F(me).pres = Math.max(0, F(me).pres + p1); })], ['Give him a house and our protection', say(`${sg(g)} gold`, rn(r2), `${sg(p2)} prestige`), take(g, r2, 'We shelter their fugitive', () => { F(me).pres += p2; }), poor(g)]] };
}
// A realm at war whose chests are near empty asks us for gold: a neighbour or one we trade with, if it does not hate us and we have gold to spare. One such request in LOAN.gap seasons
function askLoan() {
  const me = G.player; if (F(me).gold < LOAN.ours || G.loanT && G.turn - G.loanT < LOAN.gap) return;
  const l = Object.keys(G.fac).filter(f => f !== me && f !== 'ind' && f !== 'azd' && !GREAT[f] && alive(f) && !atWar(f, me) && F(f).gold < LOAN.purse && enemiesOf(f).some(e => e !== 'ind') && (trading(f, me) || neighborsOf(f).includes(me)) && rel(f, me) > LOAN.rel && !(G.loans && G.loans.l || []).some(x => x.d === f) && !refused(f, 'loan'));
  if (l.length) { const f = l.sort((a, b) => rel(b, me) - rel(a, me))[0]; const foe = enemiesOf(f).filter(e => e !== 'ind' && alive(e) && !friendly(e, me)).sort((a, b) => fStr(b) - fStr(a))[0] || null; G.loanT = G.turn; G.pend.push({ k: 'envoy', what: 'loan', from: f, foe }); asked(f, 'loan'); }
}
function aiTreat(f) { // the computer uses the same treaties, each where it pays
  if (GREAT[f] || f === 'azd' || rnd() > .09) return; const fs = F(f), nb = neighborsOf(f).filter(o => alive(o)), my = fStr(f), en = enemiesOf(f), ai = nb.filter(o => o !== G.player), r = rnd();
  if (en.length) { const al = Object.keys(G.fac).find(o => o !== G.player && alive(o) && allied(f, o) && !atWar(o, en[0]) && en[0] !== 'ind' && answer('call', f, o, en[0]).ok); if (al) { treat('call', f, al, en[0]); return; } if (fs.gold < 60) { const l = ai.find(o => answer('loan', f, o).ok); if (l) { treat('loan', f, l); return; } } }
  if (r < .2) { const w = nb.find(o => !GREAT[o] && !friendly(f, o) && rel(f, o) < -45 && !embargoed(f, o) && !atWar(f, o)); if (w) embargo(f, w); }
  else if (r < .36) { const w = ai.find(o => rel(f, o) > 25 && fStr(o) < my * .6 && answer('guar', f, o).ok); if (w) treat('guar', f, w); }
  else if (r < .52 && rnd() < .6) { for (const o of ai) { const d = danger(f, o); if (d && !allied(f, o) && answer('league', f, o, d).ok) { treat('league', f, o, d); break; } } }
  else if (r < .64) { const v = vassalsOf(f).find(o => o !== G.player && answer('host', f, o).ok); if (v) treat('host', f, v); }
  else if (r < .74) { for (const o of ai) { const e = medFoe(f, o); if (e && e !== G.player && answer('med', f, o, e).ok) { treat('med', f, o, e); break; } } }
  else if (r < .86 && !en.length && fs.lastWar < G.turn - 8) { const o = ai.find(x => !friendly(f, x) && rel(f, x) < 0 && (G.truce[K(f, x)] || 0) <= G.turn && answer('ultim', f, x).ok); if (o) treat('ultim', f, o); } // the weak pay and are left alone for two years
  else if (fs.gold > 500) { for (const o of ai) { const p = tradeable(o, f).filter(q => provPrice(q) < fs.gold - 150 && answer('buy', f, o, q).ok)[0]; if (p != null) { treat('buy', f, o, p); break; } } }
}
function termOver(m, k) { // a term that has run out is told to him whom it concerned: a blockade, a promise of defence, a hostage
  const me = G.player, [a, b] = k.split(/[|>]/); if (!me || (a !== me && b !== me) || !alive(a) || !alive(b)) return; const o = a === me ? b : a, n = fname(o);
  if (m === 'emb') plog(`The roads between us and ${n} are open again. The merchants wait for a new agreement on trade.`, 'good');
  else if (m === 'guar') plog(a === me ? `Our promise to defend ${n} has run its term.` : `${n}'s promise to defend us has run its term.`, a === me ? '' : 'bad');
  else if (m === 'host') plog(a === me ? `The hostage from ${n} has gone home to his father. Nothing holds back their armies now.` : `Our son has come home from ${n}, where he was held as a hostage.`, a === me ? 'bad' : 'good');
}
function intrigueTick() {
  for (const f in G.fac) if (alive(f) && f !== 'ind' && f !== G.player && G.turn > 4) { aiSpy(f); aiTreat(f); }
  if (G.player && alive(G.player) && G.turn > 4) { askLoan(); embassy(); }
  for (const id in G.chars) { const c = G.chars[id]; if (c.alive && c.mis && c.mis.until && c.mis.until <= G.turn) c.mis = null; }
  if (G.net) for (const k of Object.keys(G.net)) { const [f, t] = k.split('>'); if (!alive(f) || !alive(t)) delete G.net[k]; else if (!netMan(f, t)) netAdd(f, t, -1.2); }
  for (const m of ['guar', 'host', 'emb', 'intel']) if (G[m]) for (const k of Object.keys(G[m])) if (G[m][k] <= G.turn) { delete G[m][k]; termOver(m, k); }
  if (G.league) for (const k of Object.keys(G.league)) if (G.league[k] <= G.turn) { delete G.league[k]; const [a, b] = k.split('|'); if (rel(a, b) < 40) delete G.ally[k]; if (k.split('|').includes(G.player)) plog(`The league with ${fname(a === G.player ? b : a)} has run its term${allied(a, b) ? ' and has become an alliance' : ''}.`); }
  if (G.loans && G.loans.l) for (const x of G.loans.l.slice()) { if (!alive(x.c) || !alive(x.d) || --x.n < 0) { G.loans.l.splice(G.loans.l.indexOf(x), 1); continue; } if (atWar(x.c, x.d)) { x.n++; continue; } // a war delays a debt, it does not forgive it
    if (x.late) { delete x.late; addRel(x.c, x.d, -6, 'A debt unpaid'); x.n++; continue; } F(x.d).gold -= x.v; F(x.c).gold += x.v; if (x.n === 0 && (x.c === G.player || x.d === G.player)) plog(x.d === G.player ? `Our debt to ${fname(x.c)} is paid.` : `${fname(x.d)} ${have(x.d)} paid ${many(x.d) ? 'their' : 'its'} debt.`, 'good'); if (x.n > 0 && x.d !== G.player && F(x.d).gold < x.v && rnd() < .3) { x.late = 1; if (x.c === G.player) plog(`${realmIn(x.d, 1)} cannot pay ${many(x.d) ? 'their' : 'its'} debt next season. The chests there are empty; the payment is put off, not forgiven.`, 'bad'); } }
}
if (typeof module !== 'undefined') module.exports = {};
