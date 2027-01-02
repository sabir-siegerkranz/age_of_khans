'use strict';
// ===================== MUSTER: soldiers called straight to an army; the towns they come from are the clerks' business =====================
const MUSTER_SEASONS = 2; // how far, in seasons of marching, an army may call for men
const seasonMP = () => 82 * (G.season === 3 ? .85 : 1);
function recruitsFor(a) { return armiesOf(a.f).filter(b => b.join === a.id); }
function musterTowns(a) { // our own towns near enough, nearest first: [{ p, d, t }] — t seasons on the road, 0 if the army stands there
  const f = a.f, mp = seasonMP(), out = []; reach({ x: a.x, y: a.y, f, mp: mp * MUSTER_SEASONS }); const g = MV.g, st = MV.st, stamp = MV.stamp;
  for (const p of provsOf(f)) { const s = G.prov[p]; if (!ownPeople(f, p) || s.siege || s.order < 22) continue; if (a.city === p) { out.push({ p, d: 0, t: 0 }); continue; } const c = cellAt(W.P[p].x, W.P[p].y); if (st[c] !== stamp) continue; out.push({ p, d: g[c], t: Math.max(1, Math.ceil(g[c] / mp)) }); }
  return out.sort((x, y) => x.d - y.d);
}
function canLevy(p, t) { const w = canRecruit(p, t); return !w || w === 'Not enough gold'; }
function musterOffers(a) { // what can be had, as one list: [{ t, n, cost, t0, t1, from }]
  const towns = musterTowns(a), room = musterRoom(a), out = [];
  for (const t of ROSTER[FACTIONS[a.f][3]]) { let n = 0, t0 = 9, t1 = 0, cost = 1e9, from = []; for (const x of towns) { if (!canLevy(x.p, t)) continue; const left = recMax(x.p) - G.prov[x.p].rec; if (left <= 0) continue; n += left; t0 = Math.min(t0, x.t); t1 = Math.max(t1, x.t); from.push([x.p, left, x.t, x.d]); } from.sort((x, y) => x[2] - y[2] || unitCost(a.f, t, x[0]) - unitCost(a.f, t, y[0]) || x[3] - y[3]); if (n) cost = unitCost(a.f, t, from[0][0]); /* the price of the man who comes first, not of the cheapest far away */ if (n) out.push({ t, n: Math.min(n, room), cost, t0, t1, from }); }
  return out;
}
function musterRoom(a) { let n = a.units.length; for (const b of recruitsFor(a)) n += b.units.length; return Math.max(0, armyMax(a.f) - n); }
function supplyRoom(a) { let n = unitsIn(a.p, a.f); for (const b of recruitsFor(a)) if (b.p !== a.p) n += b.units.length; return Math.max(0, supplyOf(a.p, a.f) - n); }
function musterOne(a, t, towns) { // the nearest town first, the cheaper of two equally near
  const f = a.f; if (besiegedInside(a) || musterRoom(a) <= 0) return false; const c = (towns || musterTowns(a)).filter(x => !canRecruit(x.p, t)); if (!c.length) return false;
  c.sort((x, y) => x.t - y.t || unitCost(f, t, x.p) - unitCost(f, t, y.p) || x.d - y.d); const x = c[0], s = G.prov[x.p], u = { t, men: 100, xp: (s.b.barracks || 0) >= 3 ? 1 : 0 };
  F(f).gold -= unitCost(f, t, x.p); s.rec++; s.pop -= .1; if (x.t === 0) { a.units.push(u); return true; }
  let b = armiesAt(x.p).find(q => q.f === f && q.join === a.id); if (!b) { b = mkArmy(f, x.p, []); b.join = a.id; b.dest = { army: a.id }; } b.units.push(u); b.mp = armyMP(b); return true;
}
function musterMany(a, t, n) { const tw = musterTowns(a); let k = 0; while (k < n && musterOne(a, t, tw)) k++; return k; }
// hillmen hired on the spot, in a land that is not ours: they stand in the ranks at once, cost more, and go home the first season the treasury cannot pay them
const HIRE_ABROAD = { t: 'lezgi', price: 1.5, max: 2 }; // price against a man raised at home; so many units a season for the whole realm
const hireCost = f => Math.round(unitCost(f, HIRE_ABROAD.t) * HIRE_ABROAD.price);
const hiredLeft = f => HIRE_ABROAD.max - (F(f).hireT === G.turn ? F(f).hireN : 0);
const hiredPay = f => armiesOf(f).reduce((s, a) => s + a.units.reduce((n, u) => n + (u.hired ? UNITS[u.t].up : 0), 0), 0);
const hireAbroad = a => ROSTER[FACTIONS[a.f][3]].includes(HIRE_ABROAD.t) && G.prov[a.p].o !== a.f; // is there anything to speak of here
function hireWhy(a) {
  if (!hireAbroad(a)) return 'Only in a land that is not ours';
  if (!hasTech(a.f, 'merc') && !nearDagestan(a.p)) return 'No hillmen within reach: Highland Contracts, or a border with Dagestan';
  if (besiegedInside(a)) return 'No one can come through the ring of the siege';
  if (a.units.length >= armyMax(a.f) || musterRoom(a) <= 0) return 'The army is full';
  if (hiredLeft(a.f) <= 0) return 'No more will come this season';
  if (F(a.f).gold < hireCost(a.f)) return 'Not enough gold';
  return null;
}
function hire(a) {
  if (hireWhy(a)) return false; const fs = F(a.f), n = HIRE_ABROAD.max - hiredLeft(a.f); fs.gold -= hireCost(a.f); fs.hireT = G.turn; fs.hireN = n + 1;
  a.units.push({ t: HIRE_ABROAD.t, men: 100, xp: 0, hired: 1 }); return true;
}
function hiredLeave(f) { // at the reckoning of the season, after the income
  const pay = hiredPay(f); if (!pay || F(f).gold >= pay) return 0; let n = 0;
  for (const a of armiesOf(f)) { const left = a.units.filter(u => !u.hired); if (left.length === a.units.length) continue; n += a.units.length - left.length; if (left.length) a.units = left; else destroyArmy(a); }
  if (f === G.player) plog(`${n} unit${n > 1 ? 's' : ''} of hired hillmen ha${n > 1 ? 've' : 's'} gone home unpaid: the treasury held less than their ${pay} gold of pay for a season.`, 'bad');
  return n;
}
// ready-made hosts: shares of foot, horse and guns
const HOSTS = { raid: ['Raiders', { cav: 1 }, 'All on horseback: half again as fast on the march.'], siege: ['Siege train', { inf: .55, art: .3, cav: .15 }, 'Guns to break the walls, foot to climb them.'], guard: ['Defenders', { inf: .75, art: .15, cav: .1 }, 'Musketeers and a few guns to hold a town or a pass.'] };
function hostPlan(a, k) { // what is missing for a host of this kind, up to what the land can feed: { units: [[type, n]], cost }
  const sh = HOSTS[k][1], have = { inf: 0, cav: 0, art: 0 }; for (const b of [a].concat(recruitsFor(a))) for (const u of b.units) have[UNITS[u.t].c]++; const now = have.inf + have.cav + have.art, size = Math.min(armyMax(a.f), Math.max(now, 6) + supplyRoom(a)), off = musterOffers(a), out = [], miss = []; let cost = 0, want = 0, got = 0, poor = false, gold = F(a.f).gold;
  const left = {}; for (const o of off) for (const x of o.from) left[x[0]] = x[1];
  for (const c of ['art', 'cav', 'inf']) { let need = Math.round(size * (sh[c] || 0)) - have[c]; if (need <= 0) continue; want += need; const need0 = need, o = off.filter(x => UNITS[x.t].c === c).sort((x, y) => uStr({ t: y.t, men: 100 }) / Math.sqrt(y.cost) - uStr({ t: x.t, men: 100 }) / Math.sqrt(x.cost)); for (const x of o) { let n = 0; for (const fr of x.from) while (need > 0 && left[fr[0]] > 0 && cost + unitCost(a.f, x.t, fr[0]) <= gold) { left[fr[0]]--; need--; n++; cost += unitCost(a.f, x.t, fr[0]); } if (n) out.push([x.t, n]); got += n; }
    if (need > 0) { const w = { inf: 'foot', cav: 'horse', art: 'guns' }[c]; if (!o.length) { const tw = musterTowns(a), why = tw.length && ROSTER[FACTIONS[a.f][3]].filter(t => UNITS[t].c === c && !UNITS[t].special).map(t => canRecruit(tw[0].p, t)).find(q => q && q !== 'Not enough gold'); miss.push(`No ${w} to be had within reach${why ? ': ' + why[0].toLowerCase() + why.slice(1) : ''}.`); } else if (o.some(x => x.from.some(fr => left[fr[0]] > 0))) { poor = true; miss.push(`Not enough gold for ${need} more unit${need > 1 ? 's' : ''} of ${w}.`); } else miss.push(`The towns can give only ${need0 - need} of ${need0} units of ${w} this season.`); } }
  return { units: out, cost, miss, want, n: got, poor, full: want === 0 };
}
function hostOrder(a, k) { let n = 0; for (const x of hostPlan(a, k).units) n += musterMany(a, x[0], x[1]); return n; }
// gaps in the ranks filled for money, on the land of one's own people only
function refillWhy(a) { if (!a.units.some(u => u.men < 100)) return 'The ranks are full'; const s = G.prov[a.p]; if (s.o !== a.f) return 'Only on our own land'; if (!ownPeople(a.f, a.p)) return 'The people here will not serve us'; if (s.siege) return 'Under siege'; if (a.refT === G.turn) return 'Already done this season'; return null; }
function refillCost(a) { let c = 0; for (const u of a.units) c += UNITS[u.t].cost * (100 - u.men) / 100; return Math.round(c * .8); }
function refill(a) { const c = refillCost(a); if (refillWhy(a) || F(a.f).gold < c) return false; F(a.f).gold -= c; let m = 0; for (const u of a.units) { m += 100 - u.men; if (u.men < 60) u.xp = Math.max(0, (u.xp || 0) - 1); u.men = 100; } G.prov[a.p].pop = Math.max(1, G.prov[a.p].pop - m / 1000); a.refT = G.turn; return true; }
// the recruits march after their army wherever it goes; if it is lost or the road is shut, they wait in the nearest town of ours
function nearestTown(a) { let b = -1, bd = 1e9; for (const p of provsOf(a.f)) { if (G.prov[p].siege) continue; const d = Math.hypot(W.P[p].x - a.x, W.P[p].y - a.y); if (d < bd) { bd = d; b = p; } } return b; }
function recruitsMarch() {
  for (const b of armiesOf(G.player)) {
    if (!b.join || !G.armies[b.id]) continue; const a = G.armies[b.join], wait = () => { const p = nearestTown(b); b.dest = null; if (p >= 0 && b.city !== p) marchTo(b, { city: p }); };
    if (!a || a.f !== b.f) { b.join = null; const p = nearestTown(b); plog(`${b.units.length} recruits have lost their army and wait at ${p >= 0 ? W.P[p].name : 'the roadside'}.`, 'bad'); wait(); continue; }
    if (b.mp < 6 || besiegedInside(b)) continue; if (besiegedInside(a) || (a.city != null && G.prov[a.city].o === a.f && armiesAt(a.city).some(x => atWar(x.f, a.f)))) { wait(); if (G.armies[b.id]) b.dest = { army: a.id }; continue; } // no fighting through a siege ring
    const r = marchTo(b, a.city != null ? { city: a.city } : { army: a.id }); if (!G.armies[b.id]) { if (r.merged) plog(`Recruits have joined the army ${a.city != null ? 'in' : 'near'} ${W.P[a.p].name}.`, 'good'); continue; }
    if (r.fail) { wait(); if (G.armies[b.id]) b.dest = { army: a.id }; continue; }
    if (G.armies[a.id] && ((a.city != null && b.city === a.city) || (a.city == null && Math.hypot(a.x - b.x, a.y - b.y) < ZOC))) { const n = b.units.length; if (mergeInto(a, b)) plog(`${n} recruit unit${n > 1 ? 's have' : ' has'} joined the army ${a.city != null ? 'in' : 'near'} ${W.P[a.p].name}.`, 'good'); if (G.armies[b.id]) b.join = null; } else b.dest = { army: a.id };
  }
}
if (typeof module !== 'undefined') module.exports = {};
