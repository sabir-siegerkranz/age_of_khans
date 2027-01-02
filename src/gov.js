'use strict';
// ===================== GOVERNMENT: peoples, taxes, building queues, ranks, provinces above provinces =====================
// Everything here sits on top of the rules in sim.js and can be retuned in this one file.

// ---------- peoples ----------
// The people of a district: that of the house which held it in 1748; free districts take after the neighbours they have most of.
function peopleOf(p) {
  if (!W.ppl) {
    const N = W.P.length, a = W.ppl = new Array(N).fill(null); for (let i = 0; i < N; i++) if (W.P[i].o0 !== 'ind') a[i] = FACTIONS[W.P[i].o0][3];
    for (let pass = 0; pass < 12; pass++) { let left = 0; const add = []; for (let i = 0; i < N; i++) { if (a[i]) continue; const n = {}; let best = null; for (const q of W.P[i].adj) if (a[q]) { n[a[q]] = (n[a[q]] || 0) + 1; if (!best || n[a[q]] > n[best]) best = a[q]; } if (best) add.push([i, best]); else left++; } for (const x of add) a[x[0]] = x[1]; if (!left) break; }
    for (let i = 0; i < N; i++) if (!a[i]) a[i] = W.P[i].rel === 'ch' || W.P[i].rel === 'ar' ? 'ge' : 'az';
  }
  return W.ppl[p];
}
function ownPeople(f, p) { return peopleOf(p) === FACTIONS[f][3]; }

// ---------- taxes on a smooth scale: 0–100, the four old rates are the marks at 25, 50, 75 and 100 ----------
const TAX_M = [0, .7, 1, 1.3, 1.6], TAX_O = [14, 8, 0, -10, -24], TAX_G = [.5, .3, 0, -.4, -1], TAX_B = [10, 6, 0, -8, -18];
const TAX_MARKS = [[25, 'Light'], [50, 'Customary'], [75, 'Heavy'], [100, 'Extortionate']];
function taxAt(arr, t) { t = clamp(t == null ? 50 : t, 0, 100); const i = Math.min(3, Math.floor(t / 25)), u = (t - i * 25) / 25; return arr[i] + (arr[i + 1] - arr[i]) * u; }
function taxName(t) { return t < 6 ? 'No' : t < 38 ? 'Light' : t < 63 ? 'Customary' : t < 88 ? 'Heavy' : 'Extortionate'; }
// what a rate would bring and cost, without touching the game
function taxForecast(f, t) {
  const fs = F(f), t0 = fs.tax; fs.tax = t; const inc = income(f); let minO = 101, risk = 0, low = 0, gr = 0, n = 0, worst = -1;
  for (const p of provsOf(f)) { const o = orderTarget(p); if (o < minO) { minO = o; worst = p; } if (o < 22) risk++; if (o < 30) low++; gr += growthParts(p).rate; n++; }
  fs.tax = t0; return { net: inc.net, tax: inc.tax, minO, worst, risk, low, growth: n ? gr / n : 0, bazaar: Math.round(taxAt(TAX_B, t)) };
}

// ---------- old saves ----------
function rankBySize(n) { return n > 12 ? 2 : n >= 5 ? 1 : 0; }
function migrate(g) {
  if (!g.taxv) { for (const f in g.fac) { const t = g.fac[f].tax; g.fac[f].tax = [25, 50, 75, 100][t] != null ? [25, 50, 75, 100][t] : 50; } g.taxv = 2; }
  if (!g.bey) g.bey = [];
  { const turn = o => { if (o.n) o.n = azText(o.n); if (o.f === 'qaj') o.n = o.n.replace(/, son of Muhammad Hasan$/, ', son of Məhəmmədhəsən xan'); }; Object.values(g.chars).forEach(turn); (g.reigns || []).forEach(turn); for (const k of Object.keys(g.kids || {})) if (azText(k) !== k) { g.kids[azText(k)] = g.kids[k]; delete g.kids[k]; } } for (const l of [g.log, g.notes]) for (const x of l || []) if (x.m) x.m = azText(x.m); // every man and every house under the one spelling, in the chronicle too: what the stories look for by name is found in an old save too
  for (const r of g.reigns || []) { const c = g.chars[r.c]; if (c && c.alive && c.role !== 'ruler') c.left = 1; } // games saved before a man who gave up the throne was kept from it
  if (g.est && g.est.arts) { if (!g.cult) g.cult = {}; const v = g.est.arts.v; if (g.player && !g.cult[g.player]) g.cult[g.player] = { v: clamp(v * .7, 10, 60), pro: [], works: [] }; delete g.est.arts; }
  for (const f in g.fac) if (g.fac[f].rank == null) { let n = 0; for (const s of g.prov) if (s.o === f) n++; g.fac[f].rank = rankBySize(n); }
  rusNamed(g);
}
function govInit() { G.taxv = 2; G.bey = []; for (const f in G.fac) { G.fac[f].tax = 50; G.fac[f].rank = rankBySize(nProv(f)); } }

function yearBook() { // the accounts of our realm, year by year
  const f = G.player; if (!f || !alive(f)) return; const H = G.hist || (G.hist = []); if (H.length && H[H.length - 1][0] === G.year) return; H.push([G.year, Math.round(F(f).gold), Math.round(income(f).net), nProv(f)]);
}
function reigns() { if (!G.reigns) { const r = G.player && ruler(G.player); G.reigns = r ? [{ c: r.id, n: r.n, y: G.year === 1748 ? 1748 : null }] : []; } return G.reigns; } // who has sat on our throne, and since when
// ---------- a queue of works in every town ----------
function queued(p) { const s = G.prov[p]; return s.qq && s.qf === s.o ? s.qq : []; }
function canQueue(p, b) { // null if the building may be added behind the work in hand
  const s = G.prov[p], f = s.o, B = BUILD[b], qq = queued(p), lvl = (s.b[b] || 0) + (s.q && s.q.b === b ? 1 : 0) + qq.filter(x => x === b).length + 1;
  if (lvl > B.n.length) return 'Fully developed'; if (B.cap && F(f).cap !== p) return 'Capital only'; if (B.coast && !W.P[p].coast) return 'Coastal only';
  const t = B.t[lvl - 1]; if (t && !hasTech(f, t)) return 'Requires ' + TECH[t].n;
  const fresh = {}; if (s.q && !s.b[s.q.b]) fresh[s.q.b] = 1; for (const x of qq) if (!s.b[x]) fresh[x] = 1;
  if (!s.b[b] && !fresh[b] && Object.keys(s.b).length + Object.keys(fresh).length >= slots(p)) return 'No free building slot';
  if (qq.length >= 5) return 'The queue is full'; if (s.siege) return 'Under siege';
  return null;
}
function enqueue(p, b, k) { const s = G.prov[p]; if (THIRD[b] && (s.b[b] || 0) + (s.q && s.q.b === b ? 1 : 0) + queued(p).filter(x => x === b).length === 2) choose3(p, b, k); if (!s.q && !queued(p).length) return startBuild(p, b); if (canQueue(p, b)) return false; if (!s.qq || s.qf !== s.o) { s.qq = []; s.qf = s.o; } s.qq.push(b); return true; }
function dequeue(p, i) { const q = queued(p); if (i >= 0 && i < q.length) q.splice(i, 1); }
function queueNext(p) { // the next work begins when the last is done; its price is paid only now
  const s = G.prov[p]; if (s.qq && s.qf !== s.o) s.qq = null;
  while (!s.q && s.qq && s.qq.length) { const b = s.qq[0], why = canBuild(p, b); if (!why) { s.qq.shift(); startBuild(p, b); } else if (why === 'Not enough gold' || why === 'Under siege') break; else { s.qq.shift(); if (s.o === G.player) plog(`${W.P[p].name}: the ${builtName(b, Math.min(BUILD[b].n.length, (s.b[b] || 0) + 1), p)} was struck from the list (${why.toLowerCase()}).`, 'bad'); } }
}

// ---------- governors: what a man would bring to this very province ----------
function govOf(p) { const s = G.prov[p], b = inBey(p); if (b) { const c = b.gov && G.chars[b.gov]; return c && c.alive ? c : null; } const c = s.gov && G.chars[s.gov]; return c || null; }
function govGain(c, p) { const s = G.prov[p], g0 = s.gov, cur = g0 && G.chars[g0]; s.gov = null; const a = provIncome(p); s.gov = c.id; const b = provIncome(p); s.gov = g0; const base = cur ? (() => { const x = provIncome(p); return x.tax + x.res + x.trade; })() : a.tax + a.res + a.trade; return { gold: b.tax + b.res + b.trade - base, order: ctr(c, 'order') + cst(c, 'adm') - (cur ? ctr(cur, 'order') + cst(cur, 'adm') : 0) }; }
function bestGovernor(p) { const f = G.prov[p].o, s = G.prov[p]; let best = null, bv = 0; for (const c of charsOf(f)) { if (c.role === 'ruler' || age(c) < 16 || c.mis || c.army || c.gov != null || c.bey || (c.guard && f === G.player)) continue; const g = govGain(c, p), v = g.gold + g.order * (s.order < 45 ? .9 : .35); if (v > bv) { bv = v; best = c; } } return best; }

// ---------- villages: what an improvement brings and when it pays for itself ----------
function villGain(i) { const st = G.vill[i]; if (st.d || st.l >= 3) return null; const a = villOut(i); st.l++; const b = villOut(i); st.l--; const cost = VILL_COST[st.l]; return { now: a, next: b, cost, pay: b - a > 0 ? cost / (b - a) : 999 }; }
function villPlan(ps, budget) { // the most profitable improvements that fit the purse, best first
  const c = []; for (const p of ps) for (const i of W.P[p].vill) { const g = villGain(i); if (g) c.push([i, g]); } c.sort((a, b) => a[1].pay - b[1].pay); const out = []; let left = budget;
  for (const x of c) if (x[1].cost <= left) { out.push(x); left -= x[1].cost; } return out;
}
function burntIn(ps) { const out = []; for (const p of ps) if (!G.prov[p].siege) for (const i of W.P[p].vill) if (G.vill[i].d) out.push(i); return out; }

// ---------- the rank of a state: it is taken, not given ----------
const RANK_MIN = [0, 5, 13], RANK_PRES = [0, 40, 150], RANK_COURT = [0, 1, 2], RANK_GOLD = [0, 300, 900];
const RANK_N = {
  az: [['Sultanate', 'Sultan'], ['Khanate', 'Khan'], ['Shahdom', 'Shah']], ir: [['Sultanate', 'Sultan'], ['Khanate', 'Khan'], ['Shahdom', 'Shah']], ku: [['Beylik', 'Bey'], ['Emirate', 'Vali'], ['Shahdom', 'Shah']],
  ge: [['Principality', 'Prince'], ['Kingdom', 'King'], ['United Kingdom', 'King of Kings']], dg: [['Bekdom', 'Bek'], ['Khanate', 'Khan'], ['Shamkhalate', 'Shamkhal']],
  nc: [['Princely House', 'Prince'], ['Grand Principality', 'Grand Prince'], ['Confederation', 'Supreme Prince']], st: [['Ulus', 'Murza'], ['Horde', 'Khan'], ['Great Horde', 'Great Khan']],
  ru: [['Province', 'Governor'], ['Governorate', 'Governor-General'], ['Viceroyalty', 'Viceroy']], ot: [['Sanjak', 'Bey'], ['Eyalet', 'Pasha'], ['Seraskerate', 'Serasker']],
};
function rankNames(f) { return RANK_N[FACTIONS[f][3]] || RANK_N.az; }
function rankOf(f) { const fs = G.fac[f]; return fs && fs.rank != null ? fs.rank : 1; }
function rankName(f) { return rankNames(f)[rankOf(f)][0]; }
function rusChief(g = G) { const y = g && g.year || 1748, l = RUS_CHIEF.filter(x => x[0] <= y && (!/Georgia/.test(x[2]) || g.prov[pid('Tiflis')].o === 'rus')); return l[l.length - 1]; } // g: the game, or a save that is being opened
Object.defineProperty(RULERS.rus, 0, { get: () => rusChief()[2], enumerable: true, configurable: true }); // he has no name of his own, only his post, and his portrait is found by it
const noName = c => !!c && c.f === 'rus' && c.role === 'ruler' && RUS_CHIEF.some(x => x[2] === c.n); // known by his post alone: several men held it in turn, so he has no age, and his title is his name
function rusNamed(g = G) { const r = g.fac.rus && g.chars[g.fac.rus.ruler], n = rusChief(g)[2]; if (r && r.n !== n && RUS_CHIEF.some(x => x[2] === r.n || AZ_OLD[x[2]] === r.n)) r.n = n; } // the post is renamed in its year, when a save is opened and when Tiflis changes hands: his name, his title and his portrait are always of one post
function titleOf(f) { const fs = G && G.fac[f]; if (f === 'rus' && G) return rusChief()[1]; return fs && fs.crowned ? rankNames(f)[fs.rank][1] : FACTIONS[f][5]; }
function rankedName(f, r) { // the name of the realm with the word of its new rank
  const base = FACTIONS[f][0], w = rankNames(f)[r][0]; let m = base.match(/^(.*) (Khanate|Sultanate|Realm|Utsmiate|Horde|Communities|Lands|Remnant)$/); if (m) return m[1] + ' ' + w;
  m = base.match(/^(Kingdom|Principality|Shamkhalate) of (.*)$/); if (m) return w + ' of ' + m[2]; return w + ' of ' + base;
}
function rankNeeds(f) { // what the next rank asks, as [label, have, need, met]; null at the top
  const fs = F(f), r = rankOf(f) + 1; if (r > 2 || GREAT[f] || f === 'ind') return null; const ct = fs.cap >= 0 ? (G.prov[fs.cap].b.court || 0) : 0, out = [];
  out.push(['Provinces', nProv(f), RANK_MIN[r], nProv(f) >= RANK_MIN[r]]); out.push(['Prestige', Math.round(fs.pres), RANK_PRES[r], fs.pres >= RANK_PRES[r]]);
  out.push([BUILD.court.n[RANK_COURT[r] - 1] + ' in the capital', ct ? BUILD.court.n[ct - 1] : 'none', '', ct >= RANK_COURT[r]]); out.push(['Gold for the ceremony', Math.round(fs.gold), RANK_GOLD[r], fs.gold >= RANK_GOLD[r]]);
  if (typeof estConsent === 'function' && f === G.player) { const c = estConsent(f); out.push(['Estates that consent (favour 45 or more)', c[0], c[1], c[0] >= c[1]]); }
  return out;
}
function canRaise(f) { const n = rankNeeds(f); return !!n && n.every(x => x[3]); }
function raiseRank(f) {
  if (!canRaise(f)) return false; const fs = F(f), r = fs.rank + 1, old = fname(f); fs.gold -= RANK_GOLD[r]; fs.rank = r; fs.crowned = 1; fs.rankLow = 0; fs.rname = rankedName(f, r); fs.pres += [0, 10, 25][r]; fs.ob = (fs.ob || 0) + 6;
  for (const nb of neighborsOf(f)) addRel(f, nb, r === 2 ? -10 : -4, 'A neighbour grown too great'); // the neighbours grow wary
  if (r === 2) for (const o in G.fac) if (o !== f && alive(o) && o !== 'ind' && rankOf(o) === 2 && !GREAT[o]) addRel(f, o, -15, 'Two shahs under one sky'); // another shah sees a rival
  for (const v of vassalsOf(f)) addRel(f, v, -5, 'The vassals waited for gifts'); // the vassals expect gifts
  const R = ruler(f), msg = `${R ? comma(R.n) : 'The ruler'} ${R && R.n.split(' ').includes(rankNames(f)[r][1]) ? 'is acknowledged as' : 'takes the title of'} ${rankNames(f)[r][1]}: ${old === fs.rname ? 'the neighbours grant the ' + old + ' its old rank again' : old + (/(Lands|Communities|Afghans)$/.test(old) ? ' are' : ' is') + ' henceforth the ' + fs.rname}.`;
  log(msg, null, 'hist'); if (f === G.player) G.pend.push({ k: 'news', t: 'A Coronation', x: msg + ' The neighbours grow wary' + (r === 2 ? ', other shahs see a rival' : '') + ', and our vassals expect gifts.' }); else if (G.player && alive(G.player) && neighborsOf(G.player).includes(f)) G.notes.push({ m: msg, c: 'hist' });
  UI.hook('diplo'); return true;
}
function rankYear(f) { // a realm that has shrunk keeps its rank a few years, then loses it with a blow to its name
  const fs = F(f); if (GREAT[f] || f === 'ind' || fs.rank == null) return;
  if (fs.rank > 0 && nProv(f) < RANK_MIN[fs.rank]) { fs.rankLow = (fs.rankLow || 0) + 1; if (fs.rankLow >= 3) { const oldR = rankNames(f)[fs.rank][0]; fs.rank--; fs.rankLow = 0; fs.pres = Math.max(0, fs.pres - 15); fs.rname = fs.crowned ? rankedName(f, fs.rank) : (rankBySize(W.P.filter(P => P.o0 === f).length) === fs.rank ? null : rankedName(f, fs.rank)); fs.crowned = fs.rname ? 1 : 0; const rn = rankNames(f)[fs.rank][0], msg = `Our neighbours no longer own us the rank of ${oldR}: for three years we have held fewer than ${RANK_MIN[fs.rank + 1]} provinces. We are now ${/^[AEIOU]/.test(rn) ? 'an' : 'a'} ${rn}.`.replace(/Our neighbours no longer own us|we have held|We are now/g, x => f === G.player ? x.replace('own us', 'grant us') : { 'Our neighbours no longer own us': fname(f) + ' has lost', 'we have held': 'it has held', 'We are now': 'It is now' }[x]); log(msg, null, 'hist'); if (f === G.player) G.pend.push({ k: 'news', t: 'A Lesser Title', x: msg + ' Prestige −15.' }); }
    else if (f === G.player) plog(`The rank of ${rankNames(f)[fs.rank][0]} asks for ${RANK_MIN[fs.rank]} provinces and we hold ${nProv(f)}. In ${3 - fs.rankLow} year${fs.rankLow < 2 ? 's' : ''} it will be lost.`, 'bad'); }
  else fs.rankLow = 0;
  if (f !== G.player && canRaise(f) && fs.gold > RANK_GOLD[fs.rank + 1] + 200 && rnd() < .5) raiseRank(f);
}

// ---------- beylerbeyliks: a few provinces under one governor, with his own purse and his own plan ----------
function beyById(id) { if (G.bey) for (const b of G.bey) if (b.id === id) return b; return null; }
function inBey(p) { const s = G.prov[p]; if (!s.bey) return null; const b = beyById(s.bey); return b && b.f === s.o ? b : null; }
function beysOf(f) { return (G.bey || []).filter(b => b.f === f); }
const BEY_LOAD = .4; // a mahal under a beylerbey weighs this much on the divan, a province ruled directly weighs 1
// The load of a realm is asked for once for every province it has, and each time all the land is counted. While a long count runs, it is remembered:
// only inside countOnce, and countAgain() must be called there as soon as land changes hands.
let loads = null;
function countOnce(job) { if (loads) return job(); loads = {}; try { return job(); } finally { loads = null; } }
function countAgain() { if (loads) loads = {}; }
function adminLoad(f) { if (loads && loads[f] !== undefined) return loads[f]; let n = 0; for (let p = 0; p < G.prov.length; p++) if (G.prov[p].o === f) n += inBey(p) ? BEY_LOAD : 1; if (loads) loads[f] = n; return n; }
function overload(f) { if (GREAT[f] || f === 'ind') return 0; return Math.max(0, adminLoad(f) - adminCap(f)); }
function connected(ps) { if (!ps.length) return false; const set = new Set(ps), seen = new Set([ps[0]]), q = [ps[0]]; while (q.length) { const c = q.pop(); for (const n of W.P[c].adj) if (set.has(n) && !seen.has(n)) { seen.add(n); q.push(n); } } return seen.size === ps.length; }
function beyCheck(f, ps) { // null if these provinces may be joined under one beylerbey
  if (rankOf(f) < 2) return 'Only a ' + rankNames(f)[2][1] + ' may appoint beylerbeys'; if (ps.length < 2) return 'Mark at least two provinces'; if (ps.length > 6) return 'No more than six provinces';
  for (const p of ps) { if (G.prov[p].o !== f) return 'Not all of them are ours'; if (inBey(p)) return W.P[p].name + ' already has a beylerbey'; if (F(f).cap === p) return 'The capital answers to the ruler alone'; }
  if (!connected(ps)) return 'The provinces must border one another'; return null;
}
function createBey(f, ps, name) {
  if (beyCheck(f, ps)) return null; const big = ps.slice().sort((a, b) => G.prov[b].pop - G.prov[a].pop)[0];
  const b = { id: 'b' + (G.nid++), f, n: name || W.P[big].name, ps: ps.slice(), gov: null, lastGov: null, plan: 'bal', keep: .25, fund: 0, since: G.turn, hist: [], cor: .02, dyn: 0, kin: 0, audit: 0, sentY: 0, sentP: 0, calm: 0, grudge: 0, chief: 0 };
  for (const p of ps) { const s = G.prov[p]; if (s.gov && G.chars[s.gov]) G.chars[s.gov].gov = null; s.gov = null; s.bey = b.id; } // the old governors come back to court
  G.bey.push(b); if (f === G.player) plog(`The beylerbeylik of ${b.n} is founded: ${ps.map(p => W.P[p].name).join(', ')}.`, 'good'); return b;
}
function dissolveBey(id) { const b = beyById(id); if (!b) return; for (const p of b.ps) if (G.prov[p].bey === id) G.prov[p].bey = null; const c = b.gov && G.chars[b.gov]; if (c) c.bey = null; if (b.fund > 0 && alive(b.f)) F(b.f).gold += b.fund; G.bey.splice(G.bey.indexOf(b), 1); }
function beyAdd(id, p) { const b = beyById(id); if (!b || G.prov[p].o !== b.f || inBey(p) || F(b.f).cap === p || b.ps.length >= 6 || !connected(b.ps.concat([p]))) return false; const s = G.prov[p]; if (s.gov && G.chars[s.gov]) G.chars[s.gov].gov = null; s.gov = null; s.bey = id; b.ps.push(p); return true; }
function beyRemove(id, p) { const b = beyById(id); if (!b || !b.ps.includes(p)) return false; const rest = b.ps.filter(x => x !== p); G.prov[p].bey = null; b.ps = rest; if (rest.length < 2 || !connected(rest)) dissolveBey(id); return true; }
function setBey(b, c, how) { // how: 'app' appointed, 'son', 'new', 'kin', 'chief'
  const old = b.gov && G.chars[b.gov]; if (old) old.bey = null; if (c) { freeChar(c); c.bey = b.id; b.gov = c.id; b.lastGov = c.id; } else b.gov = null;
  b.since = G.turn; b.vac = 0; if (c) b.hist.push({ n: c.n, t: G.turn, how: how || 'app' });
  if (how === 'son') { b.dyn++; b.kin = 0; b.calm = G.turn + 12; b.cor = Math.min(.6, b.cor + .12 * b.dyn); F(b.f).pres += 3; }
  else if (how === 'kin') { b.dyn = 0; b.kin = 1; b.cor = .07; for (const x of charsOf(b.f)) if (!x.fam && x.role !== 'ruler') x.loy = Math.max(0, x.loy - 4); }
  else if (how === 'chief') { b.dyn = 0; b.kin = 0; b.cor = .05; b.chief = G.turn + 16; }
  else if (how === 'new') { b.dyn = 0; b.kin = 0; b.cor = .02; b.grudge = G.turn + 8; }
  else if (how === 'app' && c) { b.kin = c.fam ? 1 : 0; if (old && old !== c) { b.dyn = 0; b.cor = Math.min(b.cor, .04); } }
}
function beyCorParts(b) { // what feeds the theft in one beylerbeylik, as [label, share]
  const c = b.gov && G.chars[b.gov], ten = G.turn - b.since, out = [['The way of every office', .02]];
  if (b.dyn) out.push([b.dyn > 1 ? 'The post has passed from father to son ' + b.dyn + ' times' : 'The post passed from father to son', .10 * b.dyn]); if (b.kin) out.push(['The ruler\'s own kin holds it', .05]);
  if (ten > 12) out.push(['Long in the same seat (' + (ten >> 2) + ' years)', Math.min(.12, (ten - 12) * .003)]);
  if (!c || !c.alive) out.push(['No beylerbey: the stewards help themselves', .06]); else { if (c.tr.includes('greedy')) out.push([c.n + ' is greedy', .08]); if (c.tr.includes('just')) out.push([c.n + ' is just', -.05]); }
  if (b.fund > 400) out.push(['A large purse that nobody counts', .03]); if (b.audit > .005) out.push(['A recent inspection', -b.audit]);
  return out;
}
function beyCorTarget(b) { let t = 0; for (const x of beyCorParts(b)) t += x[1]; return clamp(t, 0, .6); }
function beyInspectCost(b) { return 60 + 15 * b.ps.length; }
function beyInspect(id) { // the divan sends auditors: theft falls, some of it is recovered, the beylerbey is not grateful
  const b = beyById(id), fs = F(b.f), cost = beyInspectCost(b); if (fs.gold < cost) return null; fs.gold -= cost; const back = Math.round((b.stolenY || 0) * (b.cor > .1 ? .6 : .2)); fs.gold += back; b.audit = Math.min(.25, b.audit + .12); b.cor = Math.max(0, b.cor - .07); b.stolenY = 0;
  const c = b.gov && G.chars[b.gov]; if (c && !c.fam) c.loy = Math.max(0, c.loy - 8); return { back, cost };
}
function beyGrant(id, gold) { const b = beyById(id), fs = F(b.f); if (fs.gold < gold) return false; fs.gold -= gold; b.fund += gold; return true; }
// the beylerbey builds in his own mahals out of his own purse, by the plan he was given
function planPick(p, plan, f, keep) { const s = G.prov[p], fs = F(f); if (s.q || s.siege) return null; let best = null, bl = 99; const list = s.order < 45 && plan.includes('faith') ? ['faith'].concat(plan) : plan; for (const b of list) { const lvl = s.b[b] || 0; if (lvl >= bl || lvl >= BUILD[b].n.length) continue; if (canBuild(p, b)) continue; if (fs.gold - buildCost(f, b, lvl + 1, p) < keep) continue; best = b; bl = lvl; if (b === 'faith' && s.order < 45) break; } return best; }
function beyBuild(b) {
  const fs = F(b.f), plan = AUTO_PLANS[b.plan]; if (!plan || b.fund < 40) return; const g0 = fs.gold; fs.gold = b.fund; let n = 0, v = 0; // his purse stands in for the treasury while he spends
  for (const i of burntIn(b.ps)) if (repairVillage(i)) v++;
  for (const p of b.ps.slice().sort((x, y) => G.prov[y].pop - G.prov[x].pop)) { const k = planPick(p, plan, b.f, 0); if (k && startBuild(p, k)) n++; }
  if (b.plan !== 'mil') { let m = 0; for (const x of villPlan(b.ps, fs.gold)) { if (m >= 2 || x[1].pay > 60) break; if (improveVillage(x[0])) { m++; v++; } } }
  const spent = b.fund - fs.gold, lost = Math.min(fs.gold, spent * b.cor); b.fund = Math.max(0, fs.gold - lost); b.stolenY = (b.stolenY || 0) + lost; fs.gold = g0;
  if ((n || v) && b.f === G.player) plog(`${b.n}: the beylerbey has ${n ? 'begun ' + n + ' work' + (n > 1 ? 's' : '') : ''}${n && v ? ' and ' : ''}${v ? 'seen to ' + v + ' village' + (v > 1 ? 's' : '') : ''} (${Math.round(spent)} gold of his own purse).`, 'good');
}
function beyTick() { // every season: lost lands fall away, theft drifts, dead men are replaced, purses are spent
  if (!G.bey) G.bey = [];
  for (const b of G.bey.slice()) {
    if (!alive(b.f)) { dissolveBey(b.id); continue; }
    for (const p of b.ps.slice()) if (G.prov[p].o !== b.f || G.prov[p].bey !== b.id) { b.ps = b.ps.filter(x => x !== p); if (G.prov[p].bey === b.id) G.prov[p].bey = null; }
    if (b.ps.length < 2 && !(b.ps.length === 1 && G.turn - b.since < 2)) { if (b.ps.length < 2) { dissolveBey(b.id); if (b.f === G.player) plog(`The beylerbeylik of ${b.n} is no more: too little of it is left.`, 'bad'); continue; } }
    { const cp = F(b.f).cap; if (b.ps.includes(cp)) { beyRemove(b.id, cp); if (!beyById(b.id)) continue; } } // the court has moved here: the seat of the ruler answers to no beylerbey
    const c = b.gov && G.chars[b.gov]; if (c && (!c.alive || c.f !== b.f || c.bey !== b.id)) b.gov = null;
    if (!b.gov) { const last = b.lastGov && G.chars[b.lastGov], died = last && !last.alive; if (last && last.alive) b.lastGov = null; if (b.f !== G.player) beySuccAI(b, died ? last : null); else if (died && !b.vac) { b.vac = 1; G.pend.push({ k: 'beysucc', id: b.id, old: last.n }); } }
    b.audit *= .9; b.cor += (beyCorTarget(b) - b.cor) * .2;
    if (b.f !== G.player || G.turn > 0) beyBuild(b);
  }
}
function beySon(b, old) { const f = b.f, first = (old && old.n ? fatherName(old.n) : 'the old beylerbey'); const c = mkChar(f, { n: pick(namesOf(f)[0]) + ', son of ' + first, born: G.year - ri(19, 34), adm: clamp((old ? old.adm : 4) + ri(-2, 1), 1, 9), cmd: clamp((old ? old.cmd : 4) + ri(-2, 1), 1, 9), cun: ri(2, 6) }); c.loy = 70; return c; }
function beyChief(b) { const c = mkChar(b.f, { adm: ri(3, 6), cmd: ri(3, 7), cun: ri(2, 5) }); c.loy = ri(30, 48); return c; }
function beySuccAI(b, old) { // without a dead man there is no son to inherit
  const free = charsOf(b.f).filter(c => c.role !== 'ruler' && age(c) >= 16 && !c.army && c.gov == null && !c.bey && !c.mis).sort((x, y) => cst(y, 'adm') - cst(x, 'adm'))[0]; if (old && (rnd() < .55 || !free)) setBey(b, beySon(b, old), 'son'); else setBey(b, free || mkChar(b.f, {}), old ? 'new' : 'app'); }
function beySecede(b, why) { // a strong and faithless beylerbey takes his mahals with him
  const f = b.f, c = b.gov && G.chars[b.gov], names = b.ps.map(p => W.P[p].name).join(', '); for (const p of b.ps.slice()) transfer(p, 'ind'); if (c) { c.alive = false; c.bey = null; } const msg = `${c ? c.n : 'The beylerbey'} of ${b.n} has thrown off his allegiance. ${names} no longer answer to us.`;
  if (f === G.player) G.pend.push({ k: 'news', t: 'A Beylerbey Breaks Away', x: msg, bad: 1 }); else log(msg, null, 'hist'); b.fund = 0; /* his purse goes with him */ dissolveBey(b.id);
}
function beyDismissRisk(b) { const c = b.gov && G.chars[b.gov]; if (!c || c.fam) return 0; return clamp((55 - c.loy) / 100 * (b.ps.length / 3) * (1 + Math.min(1, b.fund / 600)), 0, .8); }
function beyDismiss(id) { const b = beyById(id), c = b.gov && G.chars[b.gov]; if (!c) return 'none'; const risk = beyDismissRisk(b); if (rnd() < risk) { if (c.loy < 25) { beySecede(b); return 'secede'; } for (const p of b.ps) G.prov[p].order = Math.max(0, G.prov[p].order - 25); b.fund = 0; c.bey = null; b.gov = null; b.lastGov = null; c.loy = Math.max(0, c.loy - 30); return 'revolt'; } c.bey = null; b.gov = null; b.lastGov = null; c.loy = Math.max(0, c.loy - 12); return 'ok'; }
function beyYear(f) { // once a year: yearly accounts, faithless governors, and computer shahs founding their own
  for (const b of beysOf(f)) {
    b.sentP = b.sentY; b.sentY = 0; b.stolenY = (b.stolenY || 0) * .5; /* old theft is harder to recover */ const c = b.gov && G.chars[b.gov]; if (!c || c.fam) continue;
    if (c.loy < 20 && rnd() < .3) { beySecede(b); continue; }
    if (c.loy < 38 && b.fund > 250 && f === G.player && rnd() < .35 && !G.pend.some(x => x.k === 'beydemand')) G.pend.push({ k: 'beydemand', id: b.id });
  }
  if (f === G.player || GREAT[f] || rankOf(f) < 2) return;
  for (let guard = 0; guard < 3; guard++) { // a computer shah gives away the farthest lands first
    const fs = F(f), direct = provsOf(f).filter(p => !inBey(p) && p !== fs.cap); if (direct.length <= 9 || fs.cap < 0) break; const C = W.P[fs.cap];
    const seed = direct.slice().sort((a, b) => Math.hypot(W.P[b].x - C.x, W.P[b].y - C.y) - Math.hypot(W.P[a].x - C.x, W.P[a].y - C.y))[0], ps = [seed];
    while (ps.length < 4) { let add = -1, bd = 1e9; for (const p of ps) for (const q of W.P[p].adj) if (direct.includes(q) && !ps.includes(q)) { const d = Math.hypot(W.P[q].x - W.P[seed].x, W.P[q].y - W.P[seed].y); if (d < bd) { bd = d; add = q; } } if (add < 0) break; ps.push(add); }
    if (ps.length < 2) break; const b = createBey(f, ps); if (!b) break; b.keep = .2;
    const man = charsOf(f).filter(c => c.role !== 'ruler' && age(c) >= 16 && !c.army && !c.bey && !c.mis).sort((x, y) => cst(y, 'adm') - cst(x, 'adm'))[0] || mkChar(f, {}); setBey(b, man, 'app');
  }
}
// the naibs' plan for the lands ruled directly: buildings as before, and now the villages too
function naibVillages(f, keep) { const ps = provsOf(f).filter(p => !inBey(p) && !G.prov[p].siege), fs = F(f); let n = 0, spent = 0; for (const i of burntIn(ps)) { if (fs.gold - 50 < keep) break; if (repairVillage(i)) { n++; spent += 50; } } let m = 0; for (const x of villPlan(ps, Math.max(0, fs.gold - keep))) { if (m >= 3 || x[1].pay > 48) break; if (fs.gold - x[1].cost < keep) continue; if (improveVillage(x[0])) { m++; n++; spent += x[1].cost; } } return [n, spent]; }
if (typeof module !== 'undefined') module.exports = {};
