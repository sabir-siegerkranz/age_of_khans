'use strict';
// ===================== MOVEMENT =====================
function besiegedInside(a) { if (a.city == null || a.relief) return false; const s = G.prov[a.city]; return !!(s.siege && (s.o === a.f || friendly(s.o, a.f)) && s.siege.f !== a.f && armiesAt(a.city).some(b => b.f === s.siege.f)); }
function bfs(f, from) {
  const n = G.prov.length, dist = new Int16Array(n).fill(-1), first = new Int16Array(n).fill(-1), q = [from], ok = okMask(f), foe = {}; dist[from] = 0;
  for (let h = 0; h < q.length; h++) {
    const c = q[h], o = G.prov[c].o; if (foe[o] === undefined) foe[o] = hostileTo(f, c); if (c !== from && foe[o]) continue;
    for (const nb of W.P[c].adj) { if (dist[nb] >= 0 || !ok[nb]) continue; dist[nb] = dist[c] + 1; first[nb] = c === from ? nb : first[c]; q.push(nb); }
  }
  return { dist, first };
}
function enemiesOf(f) { const r = []; for (const k in G.war) { const [a, b] = k.split('|'); if (a === f && alive(b)) r.push(b); else if (b === f && alive(a)) r.push(a); } return r; }
function neighborsOf(f) { const set = {}; for (const p of provsOf(f)) for (const q of W.P[p].adj) { const o = G.prov[q].o; if (o !== f && o !== 'ind') set[o] = 1; } return Object.keys(set); }

// ===================== AI =====================
function aiTurn(f) {
  const fs = F(f); if (!fs.alive || f === 'ind') return;
  const inc = income(f), en = enemiesOf(f);
  fs.tax = fs.gold < 0 ? 75 : 50;
  if (!fs.res) { const av = availTech(f); if (av.length) { av.sort((a, b) => TECH[a].cost / techSpeed(f, a) - TECH[b].cost / techSpeed(f, b)); fs.res = av[Math.min(av.length - 1, ri(0, 2))]; } }
  aiChars(f); aiLargess(f); aiDiplo(f, en); aiBuild(f); if (fs.gold > 900) { aiBuild(f); aiBuild(f); } aiRecruit(f, inc, en.length > 0); aiArmies(f, enemiesOf(f));
}
function aiLargess(f) {
  const fs = F(f), over = Math.round((fs.gold - RICH.keep) * RICH.share); if (over <= 0) return; fs.gold -= over;
  const l = neighborsOf(f).filter(o => o !== G.player && alive(o) && !atWar(f, o) && rel(f, o) < 40); if (l.length) addRel(f, pick(l), RICH.rel, 'Gifts');
}
function aiChars(f) {
  const fs = F(f), cs = charsOf(f).filter(c => age(c) >= 16 && !c.mis);
  for (const a of armiesOf(f).sort((x, y) => y.units.length - x.units.length)) {
    if (a.gen && G.chars[a.gen] && G.chars[a.gen].alive) continue; a.gen = null;
    const fr = cs.filter(c => !c.army && !c.bey && !c.guard).sort((x, y) => cst(y, 'cmd') - cst(x, 'cmd'))[0]; if (fr && a.units.length >= 3) setGeneral(fr, a);
  }
  const free = cs.filter(c => !c.army && c.gov == null && !c.bey && !c.guard && c.role !== 'ruler'), ps = provsOf(f).filter(p => !G.prov[p].gov && !inBey(p)).sort((a, b) => G.prov[b].pop - G.prov[a].pop);
  free.forEach((c, i) => { if (ps[i] != null) setGovernor(c, ps[i]); });
  if (cs.length < 2 + nProv(f) / 6 && fs.gold > 350 && rnd() < .1) { fs.gold -= 150; mkChar(f, {}); }
}
function aiDiplo(f, en) {
  const fs = F(f), my = fStr(f);
  for (const e of en) {
    const k = K(f, e); if (G.swar[k] > G.turn || G.war[k] === undefined) continue; const wage = G.turn - G.war[k]; if (wage < 6) continue;
    const es = fStr(e), mine = G.ws[f + '>' + e] || 0, theirs = G.ws[e + '>' + f] || 0;
    if (!((my < es * .7) || wage > 20 || theirs > mine + 8) || rnd() > .3) continue;
    if (e === G.player) { if (!G.pend.some(x => x.k === 'peace' && x.from === f)) G.pend.push({ k: 'peace', from: f, gold: theirs > mine + 6 ? Math.round(clamp(fs.gold * .3, 0, 400)) : 0 }); }
    else if (GREAT[e] || GREAT[f]) makePeace(f, e, 16);
    else if (es < my * 1.5 || wage > 9) { if (my < es * .4 && nProv(f) <= 4 && rnd() < .5 && !fs.over) setVassal(f, e); else makePeace(f, e, 12); }
    else if (my < es * .5 && rnd() < .4 && !F(e).over) setVassal(f, e);
  }
  if (GREAT[f] || f === 'azd') return;
  if (fs.over) { const o = fs.over; if (!GREAT[o] && isAI(o) && rnd() < .01 && my > fStr(o) * .9 && rel(f, o) < 10) freeVassal(f); return; }
  const nbs = neighborsOf(f);
  if (!enemiesOf(f).length && G.turn - fs.lastWar >= 8 && G.turn > 3 && rnd() < FACTIONS[f][6] * .07 / (1 + nProv(f) / 10)) {
    let best = null, bs = 0, bts = 1;
    for (const nb of nbs) {
      if (friendly(f, nb) || hostageOf(nb, f) || guards(f, nb) || GREAT[nb] || (G.truce[K(f, nb)] || 0) > G.turn || !alive(nb)) continue;
      let ts = fStr(nb); const o = F(nb).over; if (o && o !== f) { if (GREAT[o]) continue; ts += fStr(o) * .8; }
      for (const id in G.fac) if (alive(id) && (allied(id, nb) || guards(id, nb))) ts += fStr(id) * .4;
      const sc = my / ts - 1.35 - rel(f, nb) / 120 + (nb === G.player ? [-.3, 0, .25][G.diff] : 0) + (FACTIONS[nb][2] !== FACTIONS[f][2] ? .1 : 0) + rnd() * .2 - (G.year < EARLY.until && nProv(nb) <= EARLY.provs ? EARLY.less : 0);
      if (sc > bs) { bs = sc; best = nb; bts = ts; }
    }
    if (best) { if (best === G.player && my > bts * 1.8 && !F(G.player).over && rnd() < .6) G.pend.push({ k: 'demand', from: f }); else declareWar(f, best, best === G.player ? { why: { k: 'ai', r: my / bts, rel: rel(f, best), help: bts > fStr(best), faith: FACTIONS[best][2] !== FACTIONS[f][2] } } : null); }
  }
  if (G.season === 0 && rnd() < .5) for (const nb of nbs) {
    if (trading(f, nb) || embargoed(f, nb) || atWar(f, nb) || rel(f, nb) < -5 || (nb === G.player && refused(f, 'trade'))) continue;
    if (nb === G.player) { if (rnd() < .3 && rel(f, nb) >= 0) { G.pend.push({ k: 'offer', from: f, what: 'trade' }); asked(f, 'trade', 1); } } else G.trade[K(f, nb)] = 1; break;
  }
  if (G.season === 2 && rnd() < .25) {
    const threat = nbs.find(t => fStr(t) > my * 1.6 && rel(f, t) < 0);
    if (threat) { const pal = nbs.find(t => t !== threat && rel(f, t) > 25 && !allied(f, t) && !atWar(f, t) && !GREAT[t] && isAI(t) && !F(t).over); if (pal) { G.ally[K(f, pal)] = 1; log(`${fname(f)} and ${fname(pal)} form an alliance.`); } }
  }
}
function aiBuild(f) {
  const fs = F(f); if (fs.gold < 200 || (fs.gold < 900 && rnd() < .4)) return; const ps = provsOf(f).filter(p => !G.prov[p].q && !G.prov[p].siege); if (!ps.length) return;
  let best = null, bs = 0;
  for (let k = 0; k < 4; k++) {
    const p = pick(ps), s = G.prov[p], cap = fs.cap === p;
    for (const b in BUILD) {
      if (canBuild(p, b)) continue; const c = buildCost(f, b, (s.b[b] || 0) + 1, p); if (c > fs.gold - 60) continue;
      const w = { farm: 2.5, market: 3, works: RES[W.P[p].res][1] * .5, fort: cap ? 3 : 1.2, barracks: cap ? 3.2 : 1, stable: cap ? 1.5 : .5, faith: s.order < 55 ? 5 : 2, school: 2.8, court: 3.5, lib: 1.6, mint: 4.5, port: 2.5, mission: 3.5 }[b];
      const v = w * (s.pop / 8 + .5) / Math.sqrt(c / 100) * (.8 + rnd() * .4); if (v > bs) { bs = v; best = [p, b]; }
    }
  }
  if (best) { const [p, b] = best; if (THIRD[b] && G.prov[p].b[b] === 2) choose3(p, b, fs.gold > THIRD[b].cost + 600 && (fs.gold > RICH.keep || (p + G.turn) % 2 === 0)); startBuild(p, b); }
  if (fs.gold > 320 && rnd() < .35) { const p = pick(ps), vs = W.P[p].vill.filter(i => !G.vill[i].d && G.vill[i].l < 3); if (vs.length) improveVillage(pick(vs)); }
}
function aiRecruit(f, inc, atw) {
  const fs = F(f), cul = FACTIONS[f][3], lim = (inc.gross + inc.tribIn) * (atw ? (GREAT[f] ? .75 : .7) : (GREAT[f] ? .3 : .42)) * (fs.gold > 1500 ? 1.25 : 1); let up = inc.up;
  const sc = p => (G.prov[p].b.barracks || 0) * 10 + (G.prov[p].b.stable || 0) * 3 + (fs.cap === p ? 5 : 0);
  const ps = provsOf(f).filter(p => !G.prov[p].siege && ownPeople(f, p)).sort((a, b) => sc(b) - sc(a)).slice(0, atw ? 2 : 1); if (!ps.length) return;
  let art = 0, tot = 0; for (const a of armiesOf(f)) for (const u of a.units) { tot++; if (UNITS[u.t].c === 'art') art++; }
  for (let i = 0; i < 6 && fs.gold > (atw ? 40 : 160); i++) {
    const p = ps[i % ps.length];
    const opts = ROSTER[cul].filter(t => !canRecruit(p, t) && up + UNITS[t].up <= lim && !(UNITS[t].c === 'art' && art > tot * .2));
    if (!opts.length) continue;
    opts.sort((a, b) => uStr({ t: b, men: 100 }) - uStr({ t: a, men: 100 })); if (opts.length > 1 && opts[opts.length - 1] === 'levy') opts.pop();
    const t = opts[Math.min(opts.length - 1, ri(0, 2))]; recruit(p, t); up += UNITS[t].up; tot++; if (UNITS[t].c === 'art') art++;
  }
}
// A besieged town that no army of the realm can save alone: those who can come this season go together, the strongest first, no more than are needed
function aiRelief(f) {
  for (const p of provsOf(f)) {
    const s = G.prov[p]; if (!s.siege || !atWar(f, s.siege.f)) continue; let bes = 0, sum = 0; for (const b of armiesAt(p)) if (atWar(b.f, f)) bes += aStr(b); else if (b.f === f) sum += aStr(b);
    const cell = cellAt(W.P[p].x, W.P[p].y), near = armiesOf(f).filter(a => a.units.length && a.city !== p && a.mp >= 8 && !a.relief && !besiegedInside(a) && !(a.city != null && G.prov[a.city].siege && G.prov[a.city].siege.f === f) && Math.hypot(a.x - W.P[p].x, a.y - W.P[p].y) < 200).sort((x, y) => aStr(y) - aStr(x));
    if (near.length < 2 || sum + aStr(near[0]) > bes * RELIEF) continue; const go = []; for (const a of near) { if (sum > bes * RELIEF) break; if (reach(a).includes(cell)) { go.push(a); sum += aStr(a); } }
    if (go.length > 1 && sum > bes * RELIEF) for (const a of go) marchTo(a, { city: p });
  }
}
function aiArmies(f, en) {
  const raid = !GREAT[f] && rnd() < FACTIONS[f][6] * .25; if (en.length) aiRelief(f);
  for (const a of armiesOf(f)) for (let st = 0; st < 3; st++) { if (!G.armies[a.id] || a.mp < 8 || a.relief) break; if (!aiMove(a, en, raid)) break; }
  relieve(f);
  const seen = {}; for (const a of armiesOf(f)) if (a.city != null && !seen[a.city]) { seen[a.city] = 1; if (!hostileTo(f, a.city) || (G.prov[a.city].siege && G.prov[a.city].siege.f === f)) mergeArmies(a.city, f); }
}
function stormMind(c, f) { // will the host under these walls storm them, or wait for hunger: 2 it storms, 1 it may, 0 it waits
  const all = armiesAt(c).filter(b => b.f === f).reduce((t, b) => t + aStr(b), 0), need = defStr(c, f); return all > need * 1.7 ? 2 : all > need * 1.2 && siegeNeed(c) - G.prov[c].siege.t > 3 ? 1 : 0;
}
function aiMove(a, en, raid) {
  const f = a.f, c = a.city, my = aStr(a), fs = F(f);
  if (!a.units.length) { destroyArmy(a); return false; }
  if (c != null) {
    const s = G.prov[c];
    if (s.siege && s.siege.f === f) {
      if (!atWar(f, s.o)) s.siege = null; else {
        const m = stormMind(c, f); if (m === 2 || (m === 1 && rnd() < .25)) assault(c); return false;
      }
    }
    if (besiegedInside(a)) { const bes = armiesAt(c).filter(b => b.f === s.siege.f).reduce((t, b) => t + aStr(b), 0), ins = armiesAt(c).filter(b => b.f === f).reduce((t, b) => t + aStr(b), 0); if (ins > bes * 1.15) sally(c); return false; }
  }
  // enemy armies loose in the field near us or on our land
  let tb = null, tv = 0;
  for (const e of en) for (const b of armiesOf(e)) { if (b.city != null) continue; const d = Math.hypot(b.x - a.x, b.y - a.y); if (d > 170 || (G.prov[b.p].o !== f && d > 60) || my < aStr(b) * 1.15) continue; const v = 50 / (d / 40 + 1); if (v > tv) { tv = v; tb = b; } }
  if (tb) { const r = marchTo(a, { army: tb.id, maxExp: 9000 }); return !r.fail && r.moved && !!G.armies[a.id] && a.mp >= 8; }
  const p = a.p, { dist, first } = bfs(f, p), foe = {}; let best = -1, bv = 0;
  for (let q = 0; q < G.prov.length; q++) {
    if (dist[q] < 0 || q === c) continue; const t = G.prov[q]; let v = 0;
    if (t.o === f) {
      if (t.siege) { let bes = 0, ins = 0; for (const b of armiesAt(q)) { if (atWar(b.f, f)) bes += aStr(b); else if (b.f === f) ins += aStr(b); } if (my + ins > bes * 1.05) v = 60 / (dist[q] + 1); }
    } else if (foe[t.o] === undefined ? foe[t.o] = hostileTo(f, q) : foe[t.o]) {
      if (t.o === 'ind' && (!raid || dist[q] > 1 || en.length)) continue;
      if (f === 'ott' && !a.tag && W.P[q].o0 !== 'ott' && t.o !== G.player) continue; // the Porte holds its frontier; only expeditions go beyond it
      if (dist[q] > 6) continue;
      let fr = 0; for (const b of armiesAt(q)) if (b.f === f) fr += aStr(b);
      const need = defStr(q, f); if (my + fr < need * 1.15) continue;
      v = (W.P[q].pop0 + (F(t.o) && F(t.o).cap === q ? 10 : 0) + (t.prevO === f ? 8 : 0) + 3) / (dist[q] + .5) / (1 + need / (my + 1));
      if (t.siege && t.siege.f === f) v *= 2;
    }
    if (v > bv) { bv = v; best = q; }
  }
  let next;
  if (best < 0) {
    const home = fs.cap; if (home < 0 || c === home || !(G.prov[p].o !== f || en.length === 0 || my < 30)) return false;
    if (p === home) next = home; else if (dist[home] > 0) next = dist[home] === 1 ? home : first[home]; else return false;
  } else next = (best === p || dist[best] <= 1) ? best : first[best];
  const r = marchTo(a, { city: next, maxExp: 14000 });
  if (r.fail || !G.armies[a.id]) return false;
  if (r.blocked && G.armies[r.blocked.id] && my > aStr(r.blocked) * 1.1) { marchTo(a, { army: r.blocked.id, maxExp: 3000 }); return false; }
  return !!r.moved && a.mp >= 8 && next !== best;
}
function dipBonus(from) { const r = ruler(from); return (hasTech(from, 'marry') ? 10 : 0) + (r ? cst(r, 'cun') : 0) + natV(from, 'dip'); }
const bound = k => `Too much is staked on this war: there will be no peace before ${SEASONS[G.swar[k] % 4]} ${1748 + (G.swar[k] >> 2)}.`; // a war of the great events has its own end
function wouldAccept(type, from, to, arg) {
  const r = rel(from, to) + dipBonus(from) + (G.majdip && G.majdip.t > G.turn && from === G.player && G.majdip.f.includes(to) ? 15 : 0), a = fStr(from), b = fStr(to), k = K(from, to), sw = G.swar[k] > G.turn;
  const mine = G.ws[from + '>' + to] || 0, theirs = G.ws[to + '>' + from] || 0, wage = G.war[k] !== undefined ? G.turn - G.war[k] : 0;
  if (from === G.player && (type === 'subdue' || type === 'vassalize')) { if (!nProv(to)) return 'They hold no land: there is nothing to submit.'; const fr = G.freed && G.freed[to]; if (fr != null && G.turn - fr < 40) return `We set them free ourselves. Our word stands until ${1748 + ((fr + 40) >> 2)}.`; }
  switch (type) {
    case 'trade': return r >= -5 ? 1 : 'They do not trust us enough (relations too low).';
    case 'ally': if (GREAT[to]) return 'Great powers take protectorates, not allies.'; return r >= 50 || (r >= 30 && enemiesOf(from).some(e => atWar(to, e))) ? 1 : 'Relations are not warm enough (50 needed, or 30 with a common enemy).';
    case 'peace': if (sw) return bound(k); return wage >= 3 && (b < a * 1.3 || mine >= theirs || wage > 16) ? 1 : wage < 3 ? 'The war has only begun: they will not talk for its first three seasons.' : 'They believe they are winning.';
    case 'tribute': if (sw) return bound(k); return mine - theirs >= 8 + arg / 40 && F(to).gold >= arg ? 1 : 'We have not beaten them badly enough.';
    case 'subdue': if (GREAT[to]) return 'An empire does not kneel.'; if (sw) return bound(k); return (b < a * .4 && mine - theirs >= 12) || nProv(to) <= 1 ? 1 : `They are not yet broken. We must be two and a half times stronger (now ${(a / Math.max(1, b)).toFixed(1)}) and 12 ahead in the war (now ${Math.round(mine - theirs)}), or leave them a single province.`;
    case 'vassalize': if (GREAT[to] || F(to).over) return 'Impossible.'; return (b < a * .3 && r >= 25) || b < a * .15 ? 1 : 'They see no reason to bow to us.';
    case 'protect': if (F(from).over) return 'We already have an overlord.'; return b > a * 1.2 || GREAT[to] ? (r >= -30 || atWar(from, to) ? 1 : 'They despise us.') : 'They are too weak to protect anyone.';
    case 'pass': return r >= (GREAT[to] ? 40 : 20) ? 1 : 'Relations of ' + (GREAT[to] ? 40 : 20) + ' or more are needed.';
    case 'marry': return r >= 15 && !(F(from).marr[to] > G.turn - 80) ? 1 : 'No suitable match can be arranged now.';
    case 'mission': return (GREAT[to] || Object.keys(F(to).tech).length > Object.keys(F(from).tech).length + 2) ? (r >= 30 ? 1 : 'Relations of 30 or more are needed.') : 'They have nothing to teach us.';
  }
  return 'Impossible.';
}
function doDiplo(type, to, arg) {
  const me = G.player, fs = F(me);
  if (type === 'war') { if ((G.truce[K(me, to)] || 0) > G.turn) { fs.pres -= 10; for (const id in G.fac) addRel(me, id, -8, 'We broke a truce'); plog('We have broken a truce. Our word is worth less now.', 'bad'); } declareWar(me, to); return { ok: 1 }; }
  if (type === 'gift') { if (fs.gold < 100) return { msg: 'Not enough gold.' }; fs.gold -= 100; addRel(me, to, rel(me, to) > 50 ? 6 : 12, 'Gifts'); return { ok: 1, msg: 'The gifts are received with pleasure.' }; }
  if (type === 'free') { (G.freed = G.freed || {})[to] = G.turn; freeVassal(to); addRel(me, to, 30, 'We gave them their freedom'); return { ok: 1 }; }
  if (type === 'break') { const o = fs.over; fs.over = null; addRel(me, o, -40, 'We threw off their rule'); plog(`We have renounced the suzerainty of ${fname(o)}.`, 'war'); if (isAI(o) && fStr(o) > fStr(me) * .8) declareWar(o, me, { why: { k: 'free' } }); return { ok: 1 }; }
  if (type === 'cancelTrade') { delete G.trade[K(me, to)]; addRel(me, to, -10, 'We ended the trade'); return { ok: 1 }; }
  if (type === 'cancelAlly') { delete G.ally[K(me, to)]; if (G.league) delete G.league[K(me, to)]; addRel(me, to, -25, 'We left the alliance'); return { ok: 1 }; }
  const cost = { marry: 150, mission: 300, pass: 100 }[type] || 0; if (fs.gold < cost) return { msg: 'Not enough gold.' };
  const w = wouldAccept(type, me, to, arg); if (w !== 1) { return { msg: w }; }
  fs.gold -= cost;
  switch (type) {
    case 'trade': G.trade[K(me, to)] = 1; addRel(me, to, 5, 'Trade between us'); return { ok: 1, msg: 'Caravans will now pass freely between our lands.' };
    case 'ally': if (G.league) delete G.league[K(me, to)]; G.ally[K(me, to)] = 1; addRel(me, to, 10, 'Our alliance'); return { ok: 1, msg: 'An alliance is sworn.' };
    case 'peace': makePeace(me, to, 12); return { ok: 1 };
    case 'tribute': F(to).gold -= arg; fs.gold += arg; makePeace(me, to, 16); return { ok: 1, msg: `They pay ${arg} gold for peace.` };
    case 'subdue': case 'vassalize': setVassal(to, me); fs.pres += 8; return { ok: 1 };
    case 'protect': setVassal(me, to); return { ok: 1, msg: `We are now under the protection of ${fname(to)}.` };
    case 'pass': if (!G.pass) G.pass = {}; G.pass[K(me, to)] = G.turn + 20; return { ok: 1, msg: 'Our armies may cross their land for five years.' };
    case 'marry': fs.marr[to] = G.turn; addRel(me, to, 25, 'Marriage of our houses'); return { ok: 1, msg: `Our house and the house of ${ruler(to) ? ruler(to).n : fname(to)} are joined by marriage. The wedding is celebrated for seven days.` };
    case 'mission': fs.spec = G.turn + 16; addRel(me, to, -5, 'The officers we asked for'); return { ok: 1, msg: 'Officers, gun-founders and engineers arrive at court. For four years, foreign technologies can be studied at full speed (+3 Knowledge).' };
  }
}

// ===================== AGENTS =====================
const MISSIONS = {
  steal: { n: 'Steal Secrets', cost: 80, t: 3, d: 'Bring back progress on a technology they know and we do not.' },
  unrest: { n: 'Incite Unrest', cost: 70, t: 2, d: 'Stir the bazaar and the tribes of a province against its master.' },
  sabotage: { n: 'Sabotage', cost: 90, t: 2, d: 'Ruin a building — or open a gate, if we are besieging the place.' },
  kill: { n: 'Assassinate', cost: 150, t: 3, d: 'Remove their best general, or the ruler himself if no one leads an army. Dangerous.' },
};
function missionChance(c, type, tf) { const tr = ruler(tf); let p = .35 + cst(c, 'cun') * .06 + (hasTech(c.f, 'spies') ? .2 : 0) - (tr ? cst(tr, 'cun') * .03 : 0) - (hasTech(tf, 'spies') ? .15 : 0) - (type === 'kill' ? .2 : 0); return clamp(p, .08, .92); }
function startMission(c, type, tf, tp) { const M = MISSIONS[type], fs = F(c.f); if (fs.gold < M.cost) return false; fs.gold -= M.cost; freeChar(c); c.mis = { type, f: tf, p: tp, t: M.t }; return true; }
function resolveMission(c) {
  const m = c.mis; c.mis = null; if (!alive(m.f)) return; const me = c.f === G.player, ok = rnd() < missionChance(c, m.type, m.f), tn = fname(m.f);
  if (!ok) { if (rnd() < .35) { addRel(c.f, m.f, -15, 'Spies caught'); if (me) plog(`${c.n} was caught in ${tn} and executed.`, 'bad'); killChar(c, 'was executed as a spy'); } else if (me) plog(`${c.n} returns from ${tn} empty-handed.`, 'bad'); return; }
  c.xp += 2; if (rnd() < .3 && c.cun < 10) c.cun++;
  if (m.type === 'steal') { const cand = Object.keys(F(m.f).tech).filter(t => !hasTech(c.f, t) && reqOk(c.f, t)); if (!cand.length) { if (me) plog(`${c.n} found nothing in ${tn} worth stealing.`); return; } const t = pick(cand); F(c.f).tp[t] = (F(c.f).tp[t] || 0) + TECH[t].cost * .45; if (me) plog(`${c.n} returns from ${tn} with the secrets of <b>${TECH[t].n}</b> (+45%).`, 'good'); checkTech(c.f, t); }
  else if (m.type === 'unrest') { const s = G.prov[m.p]; s.order = Math.max(0, s.order - 35); if (me) plog(`${c.n} has set ${W.P[m.p].name} seething.`, 'good'); }
  else if (m.type === 'sabotage') { const s = G.prov[m.p]; if (s.siege && s.siege.f === c.f) { s.siege.t += 3; if (me) plog(`${c.n} bribed a gatekeeper in ${W.P[m.p].name}. The siege will be shorter.`, 'good'); } else { const bs = Object.keys(s.b); if (bs.length) { const b = pick(bs), was = builtName(b, s.b[b], m.p); s.b[b]--; if (s.b[b] <= 0) delete s.b[b]; if (me) plog(`${c.n} destroyed the ${was} in ${W.P[m.p].name}.`, 'good'); } } }
  else if (m.type === 'kill') { const t = charsOf(m.f).filter(x => x.army).sort((a, b) => cst(b, 'cmd') - cst(a, 'cmd'))[0] || ruler(m.f); if (t) { if (me) plog(`${c.n}'s dagger found ${t.n}.`, 'good'); if (m.f === G.player) plog(`${t.n} was murdered by an unknown hand.`, 'bad'); killChar(t, 'was assassinated'); } }
}

// ===================== END OF TURN =====================
const SUCC = [[1758, 'qub', 'Fətəli'], [1763, 'kar', 'İbrahimxəlil'], [1762, 'geo', 'Erekle'], [1759, 'shk', 'Məhəmmədhüseyn'], [1780, 'shk', 'Əbdülqadir'], [1783, 'shk', 'Məhəmmədhəsən'], [1779, 'qaj', 'Ağa Məhəmməd'], [1786, 'gan', 'Cavad'], [1777, 'ava', 'Umma'], [1789, 'znd', 'Lütfəli'], [1797, 'qaj', 'Fətəli'], [1761, 'kal', 'Ubashi'], [1754, 'adl', 'Khosrow'], [1785, 'che', 'Mansur'], [1786, 'tal', 'Mir Mustafa'], [1792, 'shr', 'Mustafa'], [1752, 'ime', 'Solomon I'], [1765, 'urm', 'İmamqulu'], [1763, 'khy', 'Əhməd xan'], [1753, 'gil', 'Hedayatollah'], [1751, 'kai', 'Amir Hamza'], [1789, 'gaz', 'Surkhay'], [1784, 'eri', 'Məhəmməd xan'], [1807, 'eri', 'Hüseynqulu'], [1798, 'geo', 'Giorgi XII'], [1780, 'nax', 'Kəlbəli'], [1763, 'tab', 'Nəcəfqulu'], [1768, 'bak', 'Məlik Məhəmməd'], [1757, 'min', 'Katsia']];
function endTurn() {
  G.notes = []; armyFell = false; const held = G.player ? provsOf(G.player) : [];
  if (G.pass) for (const k of Object.keys(G.pass)) if (G.pass[k] <= G.turn + 1) { delete G.pass[k]; const me = G.player, o = k.split('|').find(x => x !== me); if (o && alive(me) && !friendly(me, o) && !atWar(me, o)) { plog(`Our right of passage through the lands of ${fname(o)} has run out.`, 'bad'); for (const ar of armiesOf(me)) if (G.prov[ar.p].o === o) { if (F(me).cap >= 0) { place(ar, F(me).cap); ar.dest = null; ar.mp = 0; } } } }
  if (G.player && alive(G.player)) { autoMove(); autoBuild(); } // standing orders are carried out only now, so the player had the whole season to change them
  for (const f of Object.keys(G.fac)) if (f !== G.player && alive(f) && f !== 'ind') aiTurn(f);
  // economy & research
  for (const f in G.fac) {
    const fs = G.fac[f]; if (!fs.alive || f === 'ind') continue;
    const inc = income(f); fs.gold += inc.net - inc.debtIn + inc.debtOut; /* debts are paid once, in intrigueTick */ for (const b of beysOf(f)) { const R = inc.rows[b.id]; if (R) { b.fund += R.kept; b.sentY += R.sent; b.stolenY = (b.stolenY || 0) + R.lost; } }
    hiredLeave(f);
    if (fs.gold < -150) { const as = armiesOf(f).filter(a => a.units.length); if (as.length) { const a = pick(as), u = a.units.splice(ri(0, a.units.length - 1), 1)[0]; if (f === G.player) plog(`Unpaid soldiers desert: ${u.men} of our men near ${W.P[a.p].name} have gone home. We owe ${Math.round(-fs.gold)} gold, and more will go until the debt is under 150.`, 'bad'); } fs.gold = Math.max(fs.gold, -400); }
    const kr = knowRate(f);
    if (fs.res && !fs.tech[fs.res]) { fs.tp[fs.res] = (fs.tp[fs.res] || 0) + kr * techSpeed(f, fs.res); checkTech(f, fs.res); } else { fs.res = null; fs.know = Math.min(80, fs.know + kr); }
  }
  // provinces
  countOnce(() => { for (let p = 0; p < G.prov.length; p++) {
    const s = G.prov[p], P = W.P[p], f = s.o; s.rec = 0; if (s.conq > 0) s.conq--; s.gdm = Math.max(0, s.gdm - .2);
    if (s.siege) {
      const sf = s.siege.f; if (!armiesAt(p).some(a => a.f === sf) || !atWar(sf, f)) s.siege = null;
      else { s.siege.t++; s.pop = siegeLoss(s.pop); if (s.siege.t >= siegeNeed(p)) { if (f === G.player) plog(`${P.name} has surrendered after a long siege.`, 'bad'); if (sf === G.player) { plog(`${P.name} opens its gates to us.`, 'good'); G.pend.push({ k: 'gates', p, f, t: s.siege.t }); } capture(p, sf, 'siege'); countAgain(); }
        else if (sf === G.player || f === G.player) { const n = siegeNeed(p) - s.siege.t; noteAt(`${sf === G.player ? 'The siege of ' + P.name + ' goes on' : P.name + ' is under siege by ' + fname(sf)}: ${pick(sf === G.player ? ['bread is dear inside', 'the wells are watched', 'deserters come over the wall by night', 'the garrison eats its horses'] : ['the gates hold', 'bread is counted out by the loaf', 'the watch looks for our banners on the road'])}. ${sf !== G.player && stormMind(p, sf) === 2 ? 'They are strong enough to storm it and will not wait for hunger: without help they will be over the walls this season' : `It falls ${n > 1 ? `in ${n} seasons` : 'this season'}${sf !== G.player && stormMind(p, sf) ? ', if they do not storm it first' : ''}`}.`, sf === G.player ? '' : 'bad', null, p); } }
    }
    if (s.o === 'ind') { s.order = 60; continue; }
    const fs = F(s.o);
    const late = s.q && !s.siege ? overload(s.o) : 0; if (s.q && !s.siege && !(late > 0 && rnd() < Math.min(.5, late * .04)) && --s.q.t <= 0) { s.b[s.q.b] = (s.b[s.q.b] || 0) + 1; fs.pres += 1; if (s.o === G.player) { const w = builtName(s.q.b, s.b[s.q.b], p); plog(`${w} completed in ${P.name}.`, 'good'); G.notes[G.notes.length - 1].built = [w, P.name]; } s.q = null; }
    if (!s.q && s.qq) queueNext(p);
    const cap = popCap(p);
    if (s.order > 35 && !s.siege && s.pop < cap && s.o !== 'ind') s.pop += s.pop * growthParts(p).rate; else if (s.order > 35 && !s.siege && s.pop < cap) s.pop += s.pop * .004;
    s.order += (orderTarget(p) - s.order) * .3;
    if (s.order < 22 && !s.siege && rnd() < .15) { revolt(p); countAgain(); }
  } });
  beyTick();
  // armies
  const hungry = {}; // the armies that go hungry, by the place: one line of news for each
  for (const id in G.armies) {
    const a = G.armies[id];
    if (!a.units.length || (a.tag && a.tag <= G.turn + 1 && isAI(a.f))) { const ct = a.city; destroyArmy(a); if (ct != null) { const sg = G.prov[ct].siege; if (sg && sg.f === a.f && !armiesAt(ct).some(b => b.f === a.f)) G.prov[ct].siege = null; } continue; }
    const s = G.prov[a.p], P = W.P[a.p], g = a.gen && G.chars[a.gen], hostile = s.o !== 'ind' && atWar(a.f, s.o);
    let n = 0; for (const i2 in G.armies) { const b = G.armies[i2]; if (b.f === a.f && b.p === a.p) n += b.units.length; }
    const sup = supplyOf(a.p, a.f);
    if (n > sup && !(g && ctr(g, 'logis')) && !GREAT[a.f]) { for (const u of a.units) u.men = Math.round(u.men * .94); a.attr = 1; const h = a.hun, on = h && h.p === a.p && G.turn - h.l === 1; if (h) { h.l = G.turn; h.p = a.p; } if (a.f === G.player && !(h && G.turn - h.t < 4)) { a.hun = { p: a.p, t: G.turn, l: G.turn }; (hungry[a.p] = hungry[a.p] || []).push({ a, on, sup, n }); } } /* told when it begins, then no more than once a year, wherever the army goes */ else a.attr = 0;
    if (hostile) { // an enemy army on the land burns the nearest village each season
      let bi = -1, bd = a.city != null ? 1e9 : 400; for (const vi of P.vill) { if (G.vill[vi].d) continue; const v = W.vill[vi], d = (v.x - a.x) * (v.x - a.x) + (v.y - a.y) * (v.y - a.y); if (d < bd) { bd = d; bi = vi; } }
      if (bi >= 0) { const loot = sackVillage(bi, a.f); if (g && ctr(g, 'loot')) F(a.f).gold += loot; } s.rd = G.turn;
    }
    if (s.o === a.f && !s.siege) for (const u of a.units) u.men = Math.min(100, u.men + Math.ceil((a.city != null ? 10 + lvOf(s, 'barracks') * 5 : 5) * (ownPeople(a.f, a.p) ? 1 : .5))); // among a foreign people the gaps close slowly
    else if (friendly(s.o, a.f) && !s.siege) for (const u of a.units) u.men = Math.min(100, u.men + 4);
    { const left = a.units; a.units = left.filter(u => u.men >= 12); if (!a.units.length) { a.units = left; destroyArmy(a); continue; } }
  }
  for (const p in hungry) { const l = hungry[p], h = l[0], on = l.every(x => x.on); noteAt(`${l.length > 1 ? `${l.length} armies of ours ${on ? 'are still' : 'go'} hungry` : `${armyCalled(h.a)} ${on ? 'is still' : 'goes'} hungry`} near ${W.P[p].name}: the land feeds ${h.sup} units, ${h.n} are camped there.`, 'bad', h.a.id); }
  for (let i = 0; i < G.vill.length; i++) { const st = G.vill[i]; if (st.d > 0 && G.prov[W.vill[i].p].rd !== G.turn) st.d--; } // burnt villages are rebuilt once the enemy is gone
  for (const id in G.chars) { const c = G.chars[id]; if (c.alive && c.mis && --c.mis.t <= 0) resolveMission(c); }
  // date
  G.turn++; G.season = G.turn % 4; G.year = 1748 + (G.turn >> 2);
  for (const id in G.armies) G.armies[id].mp = armyMP(G.armies[id]);
  peaceTold(() => { for (const k of Object.keys(G.swar)) if (G.swar[k] <= G.turn) { const [a, b] = k.split('|'); delete G.swar[k]; if (alive(a) && alive(b)) makePeace(a, b, 20); } }, 'the great war has run its course');
  for (const f in G.fac) if (G.fac[f].alive && f !== 'ind' && !nProv(f) && !armiesOf(f).length) destroyFaction(f);
  for (const f in G.fac) if (f !== 'ind') goHome(f);
  rusNamed(); if (G.season === 0) yearly();
  runEvents();
  for (const f of ['rus', 'ott']) reinforce(f);
  cultTick(); intrigueTick();
  if (G.player && alive(G.player)) { estTick(); checkQuests(); flavorTick(); }
  if (G.year >= 1830 && !G.flags.ended) { G.flags.ended = 1; G.pend.push({ k: 'end' }); }
  for (const p of G.pend) if (p.oath) p.x = oathText(p.oath); // the season may have brought a peace since
  estSettle(); gatherNotes();
  if (armyFell || held.some(p => G.prov[p].o !== G.player) || G.pend.some(isTrouble)) { G.loss = G.turn; for (const x of G.notes.concat(G.log.filter(x => x.t === G.turn))) if (x.m.includes('A Bountiful Harvest')) x.m = harvestInLoss(x.m); } // a season of loss: see pendRank
}
// The town p has fallen: the strongest army of ours that stood still all the season without an order, though it could have come there in time and saved the town. { a: its id, who: with how many men and where } or null, for idleSay.
// foe, hold: the strength that came against the town and what held it, taken before the fight (see capture); open: it has no walls. Not spoken of: an army on the march, at a siege, shut up in a town, of fewer than IDLE_MEN, one whose order ended this season
// because the way was barred or there was no road (a.halt), one that an enemy army would have stopped on the road, and armies that even all together with the town were weaker than the enemy: the same count as in threats()
function idleNear(p, foe, hold, open) {
  const me = G.player, to = cellAt(W.P[p].x, W.P[p].y), men = a => Math.round(a.units.reduce((s, u) => s + u.men, 0)), busy = a => a.dest || a.join || a.halt === G.turn || a.city === p || besiegedInside(a) || (a.city != null && G.prov[a.city].siege && G.prov[a.city].siege.f === me);
  const l = armiesOf(me).filter(a => a.units.length && !busy(a) && a.mp >= armyMP(a) && openRoad(a, to, p)).sort((x, y) => aStr(y) - aStr(x)), now = l.reduce((t, a) => t + aStr(a), 0), a = l.find(a => men(a) >= IDLE_MEN);
  if (!a || !(open ? foe < (hold + now) * 1.15 : now > foe * RELIEF)) return null;
  const g = a.gen && G.chars[a.gen]; return { a: a.id, who: `${g ? comma(g.n) : 'An army of ours'} stood with ${men(a)} men ${a.city != null ? 'at' : 'near'} ${W.P[a.p].name}` };
}
function openRoad(a, to, p) { // could this army come to the town in one season, or would an enemy army stop it on the road: walked as marchTo walks it, but by a shadow. Those at the town itself are the ones it was to fight
  if (!reach(a).includes(to)) return false; const sc = cellAt(a.x, a.y), cells = sc === to ? [sc] : astar(sc, to, okMask(a.f), 80000); return !!cells && walkPath({ f: a.f, x: a.x, y: a.y, mp: a.mp }, cells, { city: p }).arrived;
}
const idleSay = (x, towns) => ` ${x.who}, within a season's march of ${andList(towns)}, and had no orders.`;
// Works finished and towns lost in one season are told in one line each; the chronicle keeps every one of them
function gatherNotes() {
  const one = (k, say) => { const l = G.notes.filter(x => x[k]); if (l.length < 2) return; const i = G.notes.indexOf(l[0]); const gone = [...new Set(l.flatMap(x => x.gone || []))]; G.notes[i] = { m: say(l.map(x => x[k])), c: l[0].c, ...(gone.length && { gone }) }; G.notes = G.notes.filter(x => !x[k]); };
  one('built', l => `Completed this season: ${andList(l.map(x => `${x[0]} in ${x[1]}`))}.`);
  one('lost', l => { const by = {}; for (const [n, f] of l) (by[f] = by[f] || new Set()).add(n); return `We have lost ${new Set(l.map(x => x[0])).size > 1 ? 'these towns this season: ' : ''}${Object.keys(by).map(f => `${andList([...by[f]])} to ${fname(f)}`).join(', ')}!${[...new Set(l.filter(x => x[2]).map(x => x[2].a))].map(a => { const q = l.filter(x => x[2] && x[2].a === a); return idleSay(q[0][2], [...new Set(q.map(x => x[0]))]); }).join('')}`; });
}
function reinforce(f) {
  if (!alive(f) || !enemiesOf(f).length) return; const fs = F(f); let n = 0; for (const a of armiesOf(f)) n += a.units.length;
  const cap = f === 'rus' ? 24 + (G.year - 1748) / 3 : 26; if (n >= cap || fs.cap < 0 || G.prov[fs.cap].o !== f || G.prov[fs.cap].siege) return;
  const T = START_ARMY[FACTIONS[f][3]]; mkArmy(f, fs.cap, [T[G.turn % T.length], T[(G.turn + 3) % T.length]]); mergeArmies(fs.cap, f);
}
function revolt(p) {
  const s = G.prov[p], f = s.o, P = W.P[p], n = 2 + Math.floor(s.pop / 5); let cul = FACTIONS[P.o0][3]; if (cul === 'ru' || cul === 'ot') cul = 'az';
  const reb = { f: 'ind', armies: [], units: START_ARMY[cul].slice(0, n).map(t => ({ t, men: 90, xp: 0 })), gen: null, men0: n * 90, st: 0 };
  const defs = armiesAt(p).filter(a => a.f === f), rep = battle(reb, mkSide(f, defs, garrison(p)), p, {});
  if (rep.win === 'A') {
    const back = s.prevO && s.prevO !== f && s.prevO !== 'ind' && alive(s.prevO) && !atWar(s.prevO, f) ? 'ind' : (s.prevO && s.prevO !== f && s.prevO !== 'ind' && alive(s.prevO) ? s.prevO : 'ind');
    for (const a of defs) if (G.armies[a.id]) retreat(a, null);
    if (f === G.player) { plog(`Rebels have seized ${P.name}!`, 'bad'); G.notes[G.notes.length - 1].gone = [p]; }
    capture(p, back, 'revolt'); s.order = 60; s.conq = 0;
  } else { s.order = Math.min(100, s.order + 25); if (f === G.player) plog(`A revolt in ${P.name} was put down.`, 'war'); }
}
function yearly() {
  scriptChars();
  for (const s of SUCC) if (s[0] === G.year && alive(s[1]) && isAI(s[1])) {
    if (s[1] === 'qaj' && s[0] === 1797) { const h = babaKhan(); if (h && evIs('qaj', RX.agha)) { F('qaj').heir = h.id; continue; } if (!h) continue; } // the Shah lives until the summer: the murder at Shusha makes the heir
    const c = charsOf(s[1]).find(x => bare(x.n).includes(s[2])); // the man himself, not "Zurab, son of Erekle"
    if (c && F(s[1]).ruler !== c.id) { F(s[1]).heir = c.id; killChar(ruler(s[1]), 'has died'); } }
  for (const k in G.rel) { const [a, b] = k.split('|'); if (atWar(a, b)) continue; let v = G.rel[k]; if (v > 0) { v -= 2; relFade(a, b, -2); } else if (v < 0) { v += 2; relFade(a, b, 2); } if (trading(a, b) && v < 50) { v += 3; relNote(a, b, 3, 'Trade between us'); } if (allied(a, b) && v < 80) { v += 4; relNote(a, b, 4, 'Our alliance'); } G.rel[k] = v; }
  for (const k of Object.keys(G.truce)) if (G.truce[k] <= G.turn) delete G.truce[k];
  for (const f in G.fac) {
    const fs = G.fac[f]; if (!fs.alive || f === 'ind' || f === 'azd') continue; const r = ruler(f);
    fs.pres += presYear(f);
    if (fs.ob) fs.ob = Math.round(fs.ob * .6);
    rankYear(f); beyYear(f); if (!fs.alive) continue;
    const cs = charsOf(f);
    for (const c of cs) {
      const a = age(c); fs.pres += presMan(c);
      if (GREAT[f] && c.role === 'ruler') continue;
      const dc = a < 50 ? .004 : a < 60 ? .03 : a < 70 ? .07 : .16; if (a >= 16 && rnd() < dc) { killChar(c, 'has died of ' + pick(['a fever', a < 55 ? 'a chill caught on the road' : 'old age', 'an illness', a < 12 ? 'the smallpox' : 'a fall from his horse'])); continue; }
      if (c.gov != null && rnd() < .15 && c.adm < 9) c.adm++;
      if (!c.fam && c.role !== 'ruler' && r) {
        const tgt = loyAim(c, null, r); c.loy = clamp(c.loy + (tgt - c.loy) * .25, 0, 100);
        if (c.loy < 20 && c.army && G.armies[c.army] && rnd() < .3) { const ar = G.armies[c.army]; G.prov[ar.p].order = Math.max(0, G.prov[ar.p].order - 20); if (f === G.player) G.pend.push({ k: 'news', t: 'Betrayal!', x: `${c.n} has deserted with his whole army and fled abroad. You should have kept him closer — or further.`, bad: 1 }); delete G.armies[ar.id]; c.alive = false; }
      }
    }
    if (r && !GREAT[f] && !/^Ağa Məhəmməd/.test(r.n) && age(r) >= 18 && age(r) <= 58 && cs.filter(c => c.fam).length < 5 && rnd() < .14) { const k = mkChar(f, { fam: 1, born: G.year, n: pick(namesOf(f)[0]) + ', son of ' + fatherName(r.n) }); if (f === G.player) plog(`A son is born to ${bare(r.n)}: ${k.n.split(',')[0]}.`, 'good'); } // Agha Mohammad was made a eunuch as a boy: his house goes on through his nephew
    if (!heirFit(f, G.chars[fs.heir])) fs.heir = nextHeir(f);
  }
  yearBook(); if (G.player && alive(G.player) && rnd() < .45) randomEvent();
}
const SHORE = { // the sea feeds in more ways than one: what the place lives by, then the nets, the ships, and on Absheron the gardens
  nets: 'Last autumn the nets came up full at $, and there was grain left over to sell to the ships. The people are content.', ships: 'Last autumn the ships came in to $ before the storms, one behind another, and every one of them paid. The people are content.',
  salt: 'Last summer was long and dry, and the salt lay white in the pans of $ until the first rain. The people are content.', oil: 'The wells of $ gave more neft last year than there were skins to carry it in. The people are content.',
  garden: 'Last autumn the figs and the grapes ripened in the sand gardens of $, and the cellars are not yet empty. The people are content.' };
function shoreHarvest(P) { const l = [P.res === 'salt' || P.res === 'oil' ? P.res : null, P.o0 === 'bak' ? 'garden' : null, 'nets', 'ships'].filter(Boolean), had = G.shore || [], k = l.slice().sort((a, b) => had.lastIndexOf(a) - had.lastIndexOf(b))[0]; G.shore = had.concat(k).slice(-8); return SHORE[k]; } // the one told longest ago
const HARVEST = { hill: 'Last autumn the barley on the terraces above $ was cut before the first snow, and the lofts have lasted the winter. The people are content.', steppe: 'The rains came in time last year to the steppe of $: the hay lasted the winter, no herd went hungry and the people are content.', garden: 'Last autumn the boughs in the gardens of $ had to be propped under the fruit, and the granaries are not yet empty. The people are content.' }; // told in spring, of the year that is over
const harvestInLoss = s => s.replace(', no herd went hungry and the people are content.', ' and no herd went hungry. The people are content.').replace('The people are content.', 'It is good news, and it has come in a bad season.'); // nobody is content in the season when a town or an army is lost
function randomEvent() {
  const me = G.player, fs = F(me), ps = provsOf(me), p = pick(ps), s = G.prov[p], P = W.P[p], r = rnd();
  if (r < .2) { const g = Math.round(40 + ps.length * 6); fs.gold += g; for (const q of ps) G.prov[q].order = Math.min(100, G.prov[q].order + 5); news('A Bountiful Harvest', `${(P.coast ? shoreHarvest(P) : HARVEST[/[mh]/.test(P.ter) ? 'hill' : /[sd]/.test(P.ter) ? 'steppe' : 'garden']).replace('$', P.name)} +${g} gold.`); }
  else if (r < .38) { const k = fs.tech.medic ? .92 : .84; s.pop = Math.max(1, s.pop * k); s.order -= 8; news('Plague', `Sickness has come to ${P.name} with the caravans. Many have died.`); }
  else if (r < .52) { let m = 0; for (const q of ps) m += G.prov[q].b.market || 0; const g = 30 + m * 18; fs.gold += g; news('A Rich Caravan', `Merchants from Hind and Rum paid heavy dues in our bazaars. +${g} gold.`); }
  else if (r < .62) { const bs = Object.keys(s.b).filter(b => b !== 'court'); if (bs.length) { const b = pick(bs); s.b[b]--; if (s.b[b] <= 0) delete s.b[b]; s.pop *= .95; { const was = builtName(b, (s.b[b] || 0) + 1, p); news('Earthquake', `The earth shook at ${P.name}. The ${was} ${/s$/.test(was) ? 'lie' : 'lies'} in ruins.`); }; } }
  else if (r < .74) { fs.tp; const g = 25; if (fs.res) fs.tp[fs.res] = (fs.tp[fs.res] || 0) + g; else fs.know += g; news('A Wandering Scholar', `A learned man from ${pick(['Isfahan', 'Istanbul', 'Najaf', 'Bukhara', owns(me, 'Tiflis') ? 'Echmiadzin' : 'Tiflis', owns(me, 'Astrakhan') ? 'Kazan' : 'Həştərxan'])} has settled at court. +${g} Knowledge.`); }
  else if (r < .86) { if (!(s.b.fort > 0) && fs.cap !== p) { const g = Math.min(Math.max(0, fs.gold), Math.round(s.pop * 5)); fs.gold -= g; s.pop *= .96; s.order -= 6; news('Raiders', `Horsemen swept through ${P.name}, carrying off cattle and captives${g ? ` (−${g} gold)` : ''}. Walls would have stopped them.`); } }
  else { s.order = Math.max(0, s.order - 18); news('Blood Feud', `Two clans of ${P.name} are at each other's throats. Order suffers.`); }
}
const AUTO_PLANS = { bal: ['farm', 'market', 'faith', 'works', 'school', 'barracks', 'fort', 'port'], eco: ['farm', 'market', 'works', 'port', 'school', 'faith'], ord: ['faith', 'farm', 'fort', 'market'], mil: ['barracks', 'fort', 'stable', 'farm', 'faith'] };
function autoBuild() { // the naibs keep the towns building by the plan the divan gave them, and never touch the reserve
  const me = G.player, au = G.auto; if (!au) return; const fs = F(me); if (au.vill) { const v = naibVillages(me, au.keep == null ? 500 : au.keep); if (v[0]) plog(`The naibs have seen to ${v[0]} village${v[0] > 1 ? 's' : ''} (${v[1]} gold).`, 'good'); }
  if (!au.plan || !AUTO_PLANS[au.plan]) return; const plan = AUTO_PLANS[au.plan]; let n = 0, spent = 0;
  for (const p of provsOf(me).sort((a, b) => G.prov[b].pop - G.prov[a].pop)) {
    const s = G.prov[p]; if (s.q || s.siege || inBey(p) || queued(p).length) continue; let best = null, bl = 99;
    const list = s.order < 45 && plan.includes('faith') ? ['faith'].concat(plan) : plan;
    for (const b of list) { const lvl = s.b[b] || 0; if (lvl >= bl || lvl >= BUILD[b].n.length) continue; const why = canBuild(p, b); if (why) continue; if (fs.gold - buildCost(me, b, lvl + 1, p) < (au.keep || 0)) continue; if (!lvl && Object.keys(s.b).length >= slots(p) - (au.plan === 'bal' ? 0 : 0)) continue; best = b; bl = lvl; if (b === 'faith' && s.order < 45) break; }
    if (best) { const c = buildCost(me, best, bl + 1, p); if (startBuild(p, best)) { n++; spent += c; } }
  }
  if (n) plog(`The naibs have begun work in ${n} town${n > 1 ? 's' : ''} (${spent} gold).`, 'good');
}
function autoMove() { // the player's armies carry on with the orders left from earlier seasons (marches, and attacks the player ordered)
  const me = G.player;
  for (const a of armiesOf(me)) {
    const d = a.dest; if (!d || a.join || !G.armies[a.id]) continue; if (a.mp < 6 || besiegedInside(a)) continue;
    if (d.city != null && a.city === d.city) { a.dest = null; continue; }
    if (d.army != null) { const b = G.armies[d.army]; if (!b || (b.f !== me && !atWar(me, b.f))) { a.dest = null; a.halt = G.turn; continue; } }
    const r = marchTo(a, d); if (!G.armies[a.id]) continue;
    if (r.fail || r.arrived || r.contact || r.merged || r.blocked) a.dest = null;
    if ((r.blocked || r.fail) && !r.contact && !r.arrived) { a.halt = G.turn; const b = r.blocked && G.armies[r.blocked.id]; noteAt(`${armyCalled(a)} has halted near ${W.P[a.p].name}: ${b ? 'an army of ' + fname(b.f) + ' bars the way' : 'there is no open road'}. The order to march is ended.`, 'bad', a.id); }
    if (d.vill != null && r.arrived && atWar(me, G.prov[W.vill[d.vill].p].o)) { sackVillage(d.vill, me); a.mp = 0; }
  }
  relieve(me); recruitsMarch(); relieve(me);
}
const armyCalled = a => a.gen && G.chars[a.gen] ? 'The army of ' + comma(G.chars[a.gen].n) : 'Our army';
function noteAt(m, c, army, p) { m = azText(m); log(m, G.player, c); G.notes.push({ m, c, a: army, p }); } // a line of the season's news that leads to its place on the map
// what an event has done to our peace: the text of the event tells the story, this tells the player where he stands
function warNews(was, wars) {
  const me = G.player; if (!me || !alive(me)) return ''; const now = enemiesOf(me).filter(e => e !== 'ind' && !was.includes(e)); if (!now.length) return '';
  const al = Object.keys(G.fac).filter(f => f !== 'ind' && alive(f) && (allied(f, me) || vassalOf(f, me)) && now.some(e => !atWar(f, e) && e !== f));
  const m = warText(now.map(e => { const w = wars.find(w => w.a === e || w.b === e) || { a: me, b: e }; return Object.assign(w, { till: G.swar[K(me, e)] > G.turn ? G.swar[K(me, e)] : 0 }); }));
  plog(m, 'war'); return m + (al.length ? ` ${andList(al.map(fname))} may be called to our side: Diplomacy, "Call them against…".` : '');
}
// The order in which a season is read: the wars and the events of the age, the battles (G.reports), our troubles (the capital lost, a betrayal, a beylerbey or a vassal gone), the other news, and last those who ask something of us.
// In a season of loss (G.loss: a town, the capital or an army is gone) an event of the age that brings us no war waits until the battles and the troubles are told.
const ASKS = { peace: 1, demand: 1, offer: 1, call: 1, spy: 1, ransom: 1, asklend: 1, envoy: 1, arrive: 1, cult: 1, invite: 1, beysucc: 1, beydemand: 1, fl: 1 };
const isTiding = p => p.k === 'ev' || (p.k === 'news' && !!(p.war || p.oath || p.wars || p.t === 'War!' || (p.id && EVENTS.some(e => e.id === p.id))));
const isWarNews = p => !!(p.war || p.wars || p.t === 'War!');
const isTrouble = p => p.k === 'capital' || (p.k === 'news' && !!(p.bad || p.t === 'Betrayal!' || p.t === 'A Beylerbey Breaks Away' || p.t === 'A Vassal Has Left Us')); // bad: the mark of a trouble in the news itself; the titles are for saves made before it
const pendRank = p => isTiding(p) && (isWarNews(p) || G.loss !== G.turn) ? 0 : p.k === 'end' ? 4 : ASKS[p.k] ? 3 : isTrouble(p) ? 1 : 2;
function takePend(tidings) { // takes the next window out of G.pend, or null; with `tidings` only what is to be read before the battles
  const me = G.player; G.pend = G.pend.filter(p => p.k !== 'call' || !(atWar(me, p.ally) || friendly(me, p.foe))); // an ally whom an oath of this very season has made our enemy asks nothing more of us
  let n = -1, best = 9; G.pend.forEach((p, i) => { const r = pendRank(p); if (r < best && !(tidings && r > 0)) { best = r; n = i; } }); return n < 0 ? null : G.pend.splice(n, 1)[0];
}
// A realm remembers our no: it does not ask for the same thing again for eight seasons, unless it has come to like us better by 15. G.nay: { 'realm trade': { t, r } }
const NAY = 8, NAY_REL = 15;
const asked = (f, what, next) => { (G.nay || (G.nay = {}))[f + ' ' + what] = { t: G.turn + (next || 0), r: rel(f, G.player) }; }; // written when the envoy sets out, not when his letter is read: reading changes nothing in the game. next: he is heard in the season to come. A yes strikes it out
const refused = (f, what) => { const x = G.nay && G.nay[f + ' ' + what]; return !!x && G.turn + 1 - x.t < NAY && rel(f, G.player) < x.r + NAY_REL; }; // what is decided in this turn is read in the next
// All who offer trade this season, in one window. Takes the other offers out of G.pend; p is the first of them. gain: gold a season the agreement would bring today
function tradeOffers(p) {
  const me = G.player, l = [...new Set([p, ...G.pend.filter(x => x.k === 'offer')].map(x => x.from))].filter(f => alive(f) && !atWar(f, me) && !trading(f, me)); G.pend = G.pend.filter(x => x.k !== 'offer');
  return l.map(f => { const k = K(me, f), n0 = income(me).net; G.trade[k] = 1; const gain = income(me).net - n0; delete G.trade[k]; return { f, gain, rel: rel(me, f) }; });
}
function tradeAccept(fs) { for (const f of fs) if (alive(f) && !atWar(f, G.player) && !trading(f, G.player)) { G.trade[K(G.player, f)] = 1; if (G.nay) delete G.nay[f + ' trade']; addRel(G.player, f, 5, 'Trade between us'); } } // our yes to each of these; the rest go home with nothing, and nothing changes between us
function runEvents() {
  for (const e of EVENTS) {
    if (G.ev[e.id] || e.y !== G.year || (e.s || 0) !== G.season) continue; G.ev[e.id] = 1;
    if (e.if && !e.if()) continue;
    const was = G.player ? enemiesOf(G.player) : [], b = e.pre ? e.pre() : null; relDeed = typeof e.t === 'string' ? e.t : 'Events of the age'; const wars = eventWar = []; try { if (e.do) e.do(b); } finally { eventWar = null; } relDeed = null; const wn = warNews(was, wars), oaths = G.pend.filter(p => p.oath), n0 = (G.pend = G.pend.filter(p => !p.oath)).length, say = v => typeof v === 'function' ? v(b) : v;
    if (e.ch && G.player && alive(G.player) && e.ch.who()) G.pend.push({ k: 'ev', id: e.id, t: say(e.t), x: say(e.x) });
    else if (e.t && (!e.show || e.show(b))) news(say(e.t), say(e.x), e.major !== false || !!wn, e.id);
    if (wn) { const q = G.pend[n0]; if (q) q.war = wn; else G.pend.push({ k: 'news', t: 'War!', x: wn }); }
    G.pend.push(...oaths); // first the story, then what it has done to our oath
  }
}
function evChoose(id, i) { const e = EVENTS.find(x => x.id === id); const me = G.player, was = enemiesOf(me), men = () => armiesOf(me).reduce((n, a) => n + a.units.length, 0), m0 = men(), o0 = F(me).over, g0 = F(me).gold; relDeed = typeof e.t === 'string' ? e.t : 'Events of the age'; const wars = eventWar = []; try { e.ch.opts[i][2](); } finally { eventWar = null; } relDeed = null; if (G.over) { G.pend = []; G.reports = []; return; } // the campaign has ended by this answer: nothing else is asked
  if (men() < m0) plog(`${m0 - men()} of our ${m0} companies are gone.`, 'bad'); if (F(me).over && F(me).over !== o0) plog(`${fname(F(me).over)} is now our overlord and takes 15% of our revenue.`, 'war'); if (Math.abs(F(me).gold - g0) >= 1) plog(`The treasury ${F(me).gold > g0 ? 'gains' : 'loses'} ${Math.round(Math.abs(F(me).gold - g0))} gold.`, F(me).gold > g0 ? 'good' : 'bad');
   const wn = warNews(was, wars); if (wn) G.pend.unshift({ k: 'news', t: 'War!', x: wn }); UI.hook('map'); }

// ===================== QUESTS =====================
function questsFor(f) { return (QUESTS[f] || []).concat(QUESTS_ALL.filter(q => q[0] !== 'g_neworder' || !artElse(f, 'nizam'))); } // a people with no such regiments is not asked to raise them
const WHOLE = { znd: 1, qaj: 1 }; // the houses that fight for all Iran: their capital alone does not break them
function sub(me, f) { return alive(f) && F(f).over === me || (WHOLE[f] ? !alive(f) : owns(me, FACTIONS[f][4])); } // a khanate is broken when it is sworn to us or its capital is ours; if another has destroyed it, the capital is still to be taken
function deedGone(f, c) { // the realm without which a deed can no longer be done, or null
  for (const k of ['ally', 'winsVs', 'tradeWith', 'rel']) if (c[k]) { const o = Array.isArray(c[k]) ? c[k][0] : c[k]; if (!alive(o) && !qCheck(f, { [k]: c[k] })) return o; } return null;
}
function deedWhy(id) { // why a deed of ours is missed, in words; '' if it is not
  const fs = F(G.player), q = questsFor(G.player).find(x => x[0] === id), o = fs.qGone && fs.qGone[id]; if (!q || fs.q[id] !== 'fail') return ''; return o ? fname(o) + (many(o) ? ' are' : ' is') + ' no more.' : 'The time for it ran out in ' + q[6] + '.';
}
function qCheck(f, c) {
  const fs = F(f);
  for (const k in c) {
    const v = c[k];
    switch (k) {
      case 'own': for (const n of v) if (!owns(f, n)) return false; break;
      case 'n': if (nProv(f) < v) return false; break;
      case 'b': { if (v[0] === '*') { let ok = false; for (const p of provsOf(f)) if ((G.prov[p].b[v[1]] || 0) >= v[2]) ok = true; if (!ok) return false; } else { const s = G.prov[pid(v[0])]; if (s.o !== f || (s.b[v[1]] || 0) < v[2]) return false; } break; }
      case 'tech': if (!fs.tech[v]) return false; break;
      case 'techs': if (Object.keys(fs.tech).length < v) return false; break;
      case 'gold': if (fs.gold < v) return false; break;
      case 'vassals': if (vassalsOf(f).length < v) return false; break;
      case 'sub': for (const x of v) if (!sub(f, x)) return false; break;
      case 'ally': if (!allied(f, v) && F(v).over !== f) return false; break;
      case 'indep': if (fs.over) return false; break;
      case 'year': if (G.year < v) return false; break;
      case 'wins': if (fs.st.wins < v) return false; break;
      case 'winsVs': if ((fs.st.vs[v[0]] || 0) < v[1]) return false; break;
      case 'units': { let n = 0; for (const a of armiesOf(f)) n += a.units.length; if (n < v) return false; break; }
      case 'trade': if (partners(f) < v) return false; break;
      case 'tradeWith': if (!trading(f, v)) return false; break;
      case 'pres': if (fs.pres < v) return false; break;
      case 'flag': if (!G.flags[v]) return false; break;
      case 'rel': if (rel(f, v[0]) < v[1]) return false; break;
      case 'dead': if (alive(v)) return false; break;
      case 'income': if (income(f).net < v) return false; break;
      case 'pop': if (G.prov[pid(v[0])].pop < v[1] || !owns(f, v[0])) return false; break;
      case 'taken': if (fs.st.taken < v) return false; break;
    }
  }
  return true;
}
function checkQuests() {
  const f = G.player, fs = F(f);
  for (const q of questsFor(f)) {
    const id = q[0], gone = fs.qGone && fs.qGone[id]; if (gone && alive(gone)) { delete fs.q[id]; delete fs.qGone[id]; } if (fs.q[id]) continue; // a realm that rises again opens its deed again
    if (q[5] && G.year < q[5]) continue;
    if (q[6] && G.year > q[6]) { fs.q[id] = 'fail'; plog(`Chronicle: the hour for "${q[1]}" has passed.`, 'bad'); continue; }
    if (!qCheck(f, q[3])) { const o = deedGone(f, q[3]); if (o) { fs.q[id] = 'fail'; (fs.qGone = fs.qGone || {})[id] = o; plog(`Chronicle: "${q[1]}" can no longer be done: ${fname(o)} ${many(o) ? 'are' : 'is'} no more.`, 'bad'); } continue; }
    fs.q[id] = 'done'; const r = q[4] || {}, bits = [];
    if (r.gold) { fs.gold += r.gold; bits.push('+' + r.gold + ' gold'); } if (r.pres) { fs.pres += r.pres; bits.push('+' + r.pres + ' prestige'); }
    if (r.know) { if (fs.res) fs.tp[fs.res] = (fs.tp[fs.res] || 0) + r.know; else fs.know += r.know; bits.push('+' + r.know + ' Knowledge'); }
    if (r.order) { fs.ob = (fs.ob || 0) + r.order; bits.push('+' + r.order + ' order for some years'); }
    if (r.trait && ruler(f) && !ruler(f).tr.includes(r.trait)) { ruler(f).tr.push(r.trait); bits.push(`${ruler(f).n} gains "${TRAITS[r.trait].n}"`); }
    if (r.unit) { const a = mkArmy(f, fs.cap, Array(r.unit[1]).fill(r.unit[0])); a.units.forEach(u => u.xp = 2); mergeArmies(fs.cap, f); bits.push(r.unit[1] + '× ' + UNITS[r.unit[0]].n); }
    G.pend.push({ k: 'quest', id, t: q[1], x: q[2], r: bits.join(', ') }); UI.hook('ach', f + ':' + id);
  }
}
function score(f) { const fs = F(f); let q = 0; for (const k in fs.q) if (fs.q[k] === 'done') q++; return Math.round(fs.pres + nProv(f) * 5 + vassalsOf(f).length * 10 + Object.keys(fs.tech).length * 3 + q * 15); }
if (typeof module !== 'undefined') module.exports = {};
