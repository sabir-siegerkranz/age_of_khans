'use strict';
// ===================== GOVERNMENT OF THE REALM: what the buttons of the book do (the book itself: ledger.js and lands.js), and a province told beside the map =====================
const RV = { tab: 'divan', sort: 'pop', dir: -1, filt: '', sel: null, bey: null, marks: {}, open: {}, wb: 'farm', vb: 500, leaf: null, many: false, naib: false, raze: null, ord: null }; // many: he is choosing several towns; naib: the orders of the naibs lie open; raze: the town whose buildings may be pulled down; ord: the order of the buildings while one page is open
const sgn = (v, d) => { const t = Math.abs(v).toFixed(d == null ? 0 : d); return (+t ? v > 0 ? '+' : '−' : '') + t; };
const incOf = p => { const i = provIncome(p); return i.tax + i.res + i.trade; };
const realmOpen = () => $('modal').style.display === 'flex' && modal.kind === 'realm';
function rr() { refresh(); if (realmOpen()) A.realm(); } // redraw whatever is open, without closing or jumping
A.hireGov = p => { const fs = F(G.player); if (fs.gold < 150) return; if (charsOf(G.player).filter(c => !c.fam && c.role !== 'ruler').length >= courtCap(G.player)) { toast('Every place at court is taken: dismiss someone, or enlarge the palace.'); return; } fs.gold -= 150; const o = HIRE[1][3], c = mkChar(G.player, { cmd: ri(...o.cmd), adm: ri(...o.adm), cun: ri(...o.cun) }); toast(`${c.n} enters your service. Now appoint him.`); rr(); };
A.rank = () => { const me = G.player, r = rankOf(me) + 1, n = rankNeeds(me); if (!n) return;
  sheet('rank', `The rank of ${rankNames(me)[r][0]}`, `<p>A new rank is not given, it is taken. ${ruler(me) ? esc(ruler(me).n) : 'The ruler'} would be called <b>${rankNames(me)[r][1]}</b>, and the realm the <b>${esc(rankedName(me, r))}</b>.</p>${n.map(x => `<div class="k-row ${x[3] ? 'good' : 'bad'}"><span>${x[3] ? '✓ ' : ''}${x[0]}</span><b>${x[1]}${x[2] !== '' ? ' of ' + x[2] : ''}</b></div>`).join('')}
  <p>It gives: the divan can govern ${[0, 1, 4][r]} more province${r === 1 ? '' : 's'}, ${r} more place${r > 1 ? 's' : ''} at court, prestige +${[0, 10, 25][r]}${r === 2 ? ', and the right to appoint beylerbeys' : ''}.</p><p class="dim">It costs: neighbours grow wary${r === 2 ? ', other shahs see a rival' : ''}, vassals expect gifts. If the realm shrinks below ${RANK_MIN[r]} provinces for three years, the rank is lost with a blow to prestige.</p>`,
    (canRaise(me) ? [['Hold the coronation, ' + RANK_GOLD[r] + ' gold', () => { raiseRank(me); mapDirty = true; }]] : []).concat([['Back', () => A.realm('off')]]), { side: true }); };

// ---------- finances ----------
A.taxSet = t => { F(G.player).tax = t; if ($('ledger')) $('ledger').innerHTML = ledger(); taxShow(t); mapDirty = true; refresh(); };

// ---------- provinces ----------
// ---------- what every screen counts alike: the divan, the treasury, the book and the letters all ask here, so that no two lines name different towns or different numbers ----------
// in how many seasons the town may rise, 0 if it will not: below 22 the people may revolt (turn.js), and order goes three tenths of its way in a season. A town under siege does not rise
function riseIn(p) { const s = G.prov[p], t = orderTarget(p); if (s.siege) return 0; let o = s.order, n = 0; do { o += (t - o) * .3; n++; } while (o >= 22 && n < 40 && t < 22); return o < 22 ? n : 0; }
const orderWay = p => { const d = orderTarget(p) - G.prov[p].order; return trend(d / 2).replace(/ class="\w+"/, riseIn(p) ? ' class="bad"' : d > 0 && G.prov[p].order >= 50 ? ' class="good"' : ''); }; // red only where the town may rise
const risings = () => provsOf(G.player).map(p => [p, riseIn(p)]).filter(x => x[1]).sort((a, b) => a[1] - b[1] || G.prov[a[0]].order - G.prov[b[0]].order).map(x => x[0]); // the one that may rise first stands first
const byPeople = l => l.sort((a, b) => G.prov[b].pop - G.prov[a].pop), ungoverned = () => byPeople(provsOf(G.player).filter(FILTF.nogov)), idleTowns = () => byPeople(provsOf(G.player).filter(FILTF.idle));
const goldFor = l => { let g = F(G.player).gold, n = 0; for (const c of l.map(p => Math.min(...Object.keys(BUILD).filter(b => !canBuild(p, b)).map(b => buildCost(G.player, b, (G.prov[p].b[b] || 0) + 1, p)))).sort((a, b) => a - b)) { if (c > g) break; g -= c; n++; } return n; }; // in how many of these towns the gold is enough to begin at once, the cheapest work in each
const goldWord = l => { const n = goldFor(l); return l.length === 1 ? 'could build and we have the gold' : `could build and we have gold for ${n < l.length ? numWord(n) : l.length > 2 ? 'all' : 'both'}`; };
const hungryArmy = a => unitsIn(a.p, a.f) > supplyOf(a.p, a.f) && !(a.gen && G.chars[a.gen] && ctr(G.chars[a.gen], 'logis')); // a quartermaster's men never go hungry
const naibCould = () => { const me = G.player, keep = G.auto && G.auto.keep != null ? G.auto.keep : 500; return provsOf(me).some(p => !inBey(p) && !queued(p).length && planPick(p, AUTO_PLANS.bal, me, keep)); }; // is there gold for one building above what the naibs leave us
const nWord = n => numWord(n)[0].toUpperCase() + numWord(n).slice(1), postsEmpty = n => n === 1 ? 'One office stands empty' : `${nWord(n)} offices stand empty`, townsEmpty = n => n === 1 ? 'One town has no governor' : `${nWord(n)} towns have no governor`; // an office is a seat at court or the head of an army; a town is a town
const FILT = [['', 'All'], ['idle', 'Idle'], ['nogov', 'No governor'], ['rise', 'Near revolt'], ['low', 'Low order'], ['burnt', 'Burnt']];
const FILTF = { '': () => true, idle: p => !G.prov[p].q && !G.prov[p].siege && idleCanBuild(p), nogov: p => !govOf(p) && !inBey(p), rise: riseIn, low: p => G.prov[p].order < 50, burnt: p => W.P[p].vill.some(i => G.vill[i].d) };
const upVills = p => W.P[p].vill.filter(i => !G.vill[i].d && G.vill[i].l < 3).length;
const freeSlots = p => { const s = G.prov[p], n = {}; if (s.q) n[s.q.b] = 1; for (const b of queued(p)) n[b] = 1; for (const b in s.b) n[b] = 1; return Math.max(0, slots(p) - Object.keys(n).length); };
const SORTF = { name: p => W.P[p].name, pop: p => G.prov[p].pop, order: p => G.prov[p].order, inc: incOf, gov: p => { const g = govOf(p); return g ? cst(g, 'adm') : -1; }, q: p => G.prov[p].q ? G.prov[p].q.t : 0, slots: freeSlots, vill: upVills };
function trouble(p) { if (G.prov[p].order >= 50) return ''; let w = null; for (const x of orderParts(p)) if (x[1] < 0 && (!w || x[1] < w[1])) w = x; if (!w) return ''; const l = w[0]; return /taxes/.test(l) ? 'taxes' : /people under/.test(l) ? 'other faith' : /Burnt/.test(l) ? 'burnt villages' : /Newly/.test(l) ? 'new conquest' : /Overext/.test(l) ? 'overextension' : /siege/.test(l) ? 'siege' : /ulema/.test(l) ? 'the ulema' : 'unrest'; }
A.bsel = id => { RV.bey = id; RV.sel = null; RV.men = false; A.realm('prov'); };
A.rsort = k => { if (RV.sort === k) RV.dir = -RV.dir; else { RV.sort = k; RV.dir = k === 'name' ? 1 : -1; } RV.leaf = 0; A.realm(); };
A.mark = (p, on) => { if (on) RV.marks[p] = 1; else delete RV.marks[p]; bulkSum(); };
A.markAll = on => { RV.marks = {}; if (on) for (const p of provsOf(G.player)) if ((FILTF[RV.filt] || FILTF[''])(p)) RV.marks[p] = 1; A.realm(); };
A.auto1 = (k, v) => { if (!G.auto) G.auto = { plan: '', keep: 500 }; G.auto[k] = v; refresh(); }; A.auto = (k, v) => { A.auto1(k, v); A.realm(); };
const landsBack = o => { const k = Object.assign({ marks: RV.marks, many: RV.many, leaf: RV.leaf, raze: RV.raze }, o); return () => { A.realm('prov'); Object.assign(RV, k); A.realm(); }; }; // a question has taken the place of the book: open it again as it lay
A.many = on => { RV.many = on; if (!on) RV.marks = {}; A.realm(); };
const manyOn = () => RV.many || marked().length > 0;
const marked = () => Object.keys(RV.marks).map(Number);
// a town already at work takes the order behind the work in hand, as on its own page; its price is paid when its turn comes. Where this very building is under way or waits its turn, nothing more is ordered
const atWork = p => !!G.prov[p].q || queued(p).length > 0;
const bulkWhy = (p, b) => { const s = G.prov[p]; return !atWork(p) ? refuses(p, b) : s.siege ? 'Under siege' : s.q && s.q.b === b ? 'Already building' : queued(p).includes(b) ? 'Already in the queue' : refuses(p, b, 1); };
const bulkQueue = ps => ps.filter(p => atWork(p) && !bulkWhy(p, RV.wb)).map(p => [p, buildCost(G.player, RV.wb, (G.prov[p].b[RV.wb] || 0) + 1, p)]);
function bulkBuild(ps) { const me = G.player; return ps.filter(p => { if (atWork(p)) return false; const w = canBuild(p, RV.wb); return !w || w === 'Not enough gold' && !G.prov[p].siege; }).map(p => [p, buildCost(me, RV.wb, (G.prov[p].b[RV.wb] || 0) + 1, p)]).sort((a, b) => a[1] - b[1]); }
A.bulk = k => {
  const me = G.player, ps = marked(); let n = 0;
  if (k === 'build') { const now = bulkBuild(ps), then = bulkQueue(ps); let w = 0; for (const x of now) if (startBuild(x[0], RV.wb)) n++; for (const x of then) if (enqueue(x[0], RV.wb)) w++; const t = k => `${k} town${k === 1 ? '' : 's'}`; toast(n ? `Work begun in ${t(n)}${w ? `, queued in ${w}` : ''}.` : `Queued in ${t(w)}.`); }
  else if (k === 'vill') { for (const x of villPlan(ps, Math.min(RV.vb, Math.max(0, F(me).gold)))) if (improveVillage(x[0])) n++; toast(`${n} village${n === 1 ? '' : 's'} improved.`); }
  else { const b = burntIn(ps.length ? ps : provsOf(me)).sort((x, y) => RES[W.vill[y].res][1] * G.vill[y].l - RES[W.vill[x].res][1] * G.vill[x].l); for (const i of b) if (repairVillage(i)) n++; toast(n === b.length ? `${n} village${n === 1 ? '' : 's'} rebuilt.` : `${n} of ${b.length} rebuilt — the treasury is empty.`); }
  mapDirty = true; rr();
};
// ---------- one province: beside the map; in the book it is told by bookLand ----------
A.enq = (p, b, k) => { if (enqueue(p, b, k)) rr(); }; A.deq = (p, i) => { dequeue(p, i); rr(); };
A.bestGov = p => { const c = bestGovernor(p); if (!c) { toast('No free man at court would do better.'); return; } setGovernor(c, p); toast(`${c.n} goes to govern ${W.P[p].name}.`); rr(); };
A.setGov = (p, c) => { if (c === '-') { const g = G.chars[G.prov[p].gov]; if (g) freeChar(g); } else if (c) setGovernor(G.chars[c], p); rr(); };
A.vimp = i => { improveVillage(i); mapDirty = true; rr(); }; A.vrep = i => { repairVillage(i); mapDirty = true; rr(); };
A.recruit = (p, t) => { recruit(p, t); rr(); };
A.beyNew = () => { const b = createBey(G.player, marked()); if (!b) return; RV.marks = {}; RV.bey = b.id; RV.sel = null; RV.open[b.id] = true; rr(); };
// what a beylerbey may do when his seat is taken from him
function beyRisk(b, o) {
  const k = beyDismissRisk(b), names = b.ps.map(p => W.P[p].name).join(', '); if (k <= .02) return '<p>He will go quietly. His loyalty falls by 12.</p>';
  return `<p>${r0(k * 100)}% that he resists. ${o.loy < 25 ? `Then he breaks away and takes with him: ${names}.` : `Then order falls by 25 in ${names}, the ${bigNum(b.fund)} gold of his purse are gone, and his loyalty falls by 30.`} If he goes quietly, his loyalty falls by 12.</p><p>His loyalty is ${r0(o.loy)}. Gifts, or a larger share for him, lower the danger; so does a smaller purse.</p>`;
}
A.beyOut = (id, c) => { const b = beyById(id), o = b && b.gov && G.chars[b.gov]; if (!o) return; const n = c && G.chars[c]; sheet('ask', n ? `Put ${esc(n.n)} in the place of ${esc(o.n)}?` : `Dismiss ${esc(o.n)}?`, beyRisk(b, o), [[n ? 'Replace him' : 'Dismiss him', () => { if (n) A.beySet(id, c, 1); else A.beyDo(id, 'dismiss'); }, '', 1], ['Leave him in the post', () => A.realm('prov')]]); };
A.beySet = (id, c, sure) => { const b = beyById(id), old = b.gov; if (old && !sure) return A.beyOut(id, c); if (old) { const r = beyDismiss(id); if (r === 'secede') { mapDirty = true; toast('He refused, and took his lands with him.'); rr(); return; } if (r === 'revolt') toast('He resisted: his lands are in turmoil and his purse is gone.'); } if (beyById(id)) setBey(b, G.chars[c], old ? 'new' : 'app'); rr(); };
A.beyEnd = id => { const b = beyById(id); if (!b) return; const c = b.gov && G.chars[b.gov]; sheet('ask', `Dissolve ${b.n ? 'the beylerbeylik of ' + esc(b.n) : 'the beylerbeylik'}?`, `<p>Its ${b.ps.length} provinces return under our own divan${c ? `, and ${esc(c.n)} loses his seat` : ''}. The divan will carry the burden of all of them again.</p>${c ? beyRisk(b, c) : ''}`, [['Dissolve it', () => { A.beyDo(id, 'end'); }, '', 1], ['Keep it', () => A.realm('prov')]]); };
A.beyDo = (id, k, v) => { const b = beyById(id); if (!b) return;
  if (k === 'plan') b.plan = v; else if (k === 'keep') b.keep = v; else if (k === 'grant') beyGrant(id, v); else if (k === 'add') beyAdd(id, v); else if (k === 'rem' || k === 'end') { const rest = b.ps.filter(x => x !== v), all = k === 'end' || rest.length < 2 || !connected(rest); if (all && b.gov) { const r = beyDismiss(id); mapDirty = true; if (r !== 'ok') { toast(r === 'secede' ? 'He refused, and took his lands with him.' : 'He resisted: his lands are in turmoil and his purse is gone.'); rr(); return; } } if (k === 'rem') beyRemove(id, v); else dissolveBey(id); }
  else if (k === 'inspect') { const r = beyInspect(id); if (r) toast(`The auditors recovered ${r.back} gold.`); } else if (k === 'dismiss') { const r = beyDismiss(id); mapDirty = true; toast(r === 'secede' ? 'He refused, and took his lands with him.' : r === 'revolt' ? 'He resisted: his lands are in turmoil and his purse is gone.' : 'He has laid down his seal.'); } rr(); };
// ---------- what the beylerbeys bring to the ruler ----------
function pendBey(p) {
  const b = beyById(p.id), me = G.player; if (!b) return pump();
  if (p.k === 'beysucc') { const old = b.lastGov && G.chars[b.lastGov], fr = charsOf(me).filter(c => c.role !== 'ruler' && age(c) >= 16 && !c.army && !c.mis && !c.bey && c.id !== F(me).heir), best = l => l.sort((x, y) => cst(y, 'adm') - cst(x, 'adm'))[0], nw = best(fr.filter(c => !c.fam)), kin = best(fr.filter(c => c.fam));
    tale({ hall: 1, face: old ? portrait(old) : '', title: `The beylerbey of ${esc(b.n)} is dead`, text: [`${esc(p.old)} is buried, and his seal lies before you. Who shall take it up?`], opts: [['His son', `Order at once for three years. +3 prestige. Theft jumps by ${12 * (b.dyn + 1)}%${b.dyn ? ', more with every inheritance: the house begins to think the land its own' : ''}`, () => setBey(b, beySon(b, old), 'son')], nw && [`${esc(nw.n)}, of our court`, `Stewardship ${cst(nw, 'adm')}. Theft falls almost to nothing. The old house will nurse a grudge for two years`, () => setBey(b, nw, 'new')], kin && [`${esc(kin.n)}, of our own blood`, `Stewardship ${cst(kin, 'adm')}. Loyal beyond doubt. Some theft, and the other courtiers grumble`, () => setBey(b, kin, 'kin')], ['A local chief', 'The people are glad of one of their own. His loyalty is another matter', () => setBey(b, beyChief(b), 'chief')]].filter(Boolean) }); return; }
  const c = b.gov && G.chars[b.gov]; if (!c) return pump(); const ask = Math.round(100 + b.ps.length * 40);
  tale({ hall: 1, face: portrait(c), title: `${esc(c.n)} makes demands`, text: [`The beylerbey of ${esc(b.n)} has ${bigNum(b.fund)} gold in his purse and no great love for you: his loyalty is ${r0(c.loy)}. He asks for ${ask} gold and a freer hand.`], opts: [['Pay him', `−${ask} gold. +20 loyalty`, () => { if (F(me).gold < ask) return; F(me).gold -= ask; b.fund += ask; c.loy = Math.min(100, c.loy + 20); }, F(me).gold < ask ? 'We have not that much gold' : ''], ['Let him keep more', 'He keeps 15% more of what he collects. +12 loyalty', () => { b.keep = Math.min(.8, b.keep + .15); c.loy = Math.min(100, c.loy + 12); }], ['He will have nothing', '−12 loyalty', () => { c.loy = Math.max(0, c.loy - 12); }]] });
}
if (typeof module !== 'undefined') module.exports = {};
