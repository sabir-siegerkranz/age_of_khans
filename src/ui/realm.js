'use strict';
// ===================== GOVERNMENT OF THE REALM: what the buttons of the book do (the book itself: ledger.js and lands.js), and a province told beside the map =====================
const RV = { tab: 'divan', sort: 'pop', dir: -1, filt: '', sel: null, bey: null, marks: {}, open: {}, wb: 'farm', vb: 500, leaf: null };
const sgn = (v, d) => (v >= 0 ? '+' : '−') + Math.abs(v).toFixed(d == null ? 0 : d);
const incOf = p => { const i = provIncome(p); return i.tax + i.res + i.trade; };
const realmOpen = () => $('modal').style.display === 'flex' && modal.kind === 'realm';
function rr() { refresh(); if (realmOpen()) A.realm(); } // redraw whatever is open, without closing or jumping
A.hireGov = p => { const fs = F(G.player); if (fs.gold < 150) return; if (charsOf(G.player).filter(c => !c.fam && c.role !== 'ruler').length >= courtCap(G.player)) { toast('Every place at court is taken: dismiss someone, or enlarge the palace.'); return; } fs.gold -= 150; const o = HIRE[1][3], c = mkChar(G.player, { cmd: ri(...o.cmd), adm: ri(...o.adm), cun: ri(...o.cun) }); toast(`${c.n} enters your service. Now appoint him.`); rr(); };
A.rank = () => { const me = G.player, r = rankOf(me) + 1, n = rankNeeds(me); if (!n) return;
  modal(`<h2>The rank of ${rankNames(me)[r][0]}</h2><p>A new rank is not given, it is taken. ${ruler(me) ? esc(ruler(me).n) : 'The ruler'} would be called <b>${rankNames(me)[r][1]}</b>, and the realm the <b>${esc(rankedName(me, r))}</b>.</p><table class="led">${n.map(x => `<tr><td>${x[3] ? '<b class="good">✓</b>' : '<b class="bad">✗</b>'} ${x[0]}</td><td>${x[1]}${x[2] !== '' ? ' of ' + x[2] : ''}</td></tr>`).join('')}</table>
  <p><b>It gives:</b> the divan can govern ${[0, 1, 4][r]} more province${r === 1 ? '' : 's'}, ${r} more place${r > 1 ? 's' : ''} at court, prestige +${[0, 10, 25][r]}${r === 2 ? ', and the right to appoint beylerbeys' : ''}.</p><p class="dim"><b>It costs:</b> neighbours grow wary${r === 2 ? ', other shahs see a rival' : ''}, vassals expect gifts. If the realm shrinks below ${RANK_MIN[r]} provinces for three years, the rank is lost with a blow to prestige.</p>`,
    (canRaise(me) ? [['Hold the coronation (' + RANK_GOLD[r] + ' gold)', () => { raiseRank(me); mapDirty = true; }]] : []).concat([['Back', () => A.realm('off')]]), { cls: 'firman' }); };

// ---------- finances ----------
// three small charts over the same years: each measure keeps a scale of its own
function yearCharts() {
  const H = G.hist || []; if (H.length < 3) return `<h3>The years</h3><p class="dim">The treasurer has just opened his book. After two years it will show here how treasury, income and lands have changed.</p>`;
  const w = 372, h = 92, px = 6, py = 12, x = i => px + i * (w - px * 2) / (H.length - 1), S = [['Treasury', 1, v => r0(v) + ' gold'], ['Income a season', 2, v => sgn(v) + ' gold'], ['Provinces', 3, v => String(v)]], ty = [H[0][0], H[H.length - 1][0]];
  return `<h3>The years ${ty[0]}–${ty[1]}</h3><div class="yrs">${S.map(([n, k, fm]) => { const v = H.map(r => r[k]), lo = Math.min(0, ...v), hi = Math.max(1, ...v), y = q => h - py - (q - lo) / (hi - lo) * (h - py * 2), last = v[v.length - 1], step = (w - px * 2) / (H.length - 1); return `<figure><figcaption><span>${n}</span><b>${fm(last)}</b></figcaption><svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${n}, ${ty[0]} to ${ty[1]}, now ${fm(last)}"><path class="base" d="M${px} ${y(0)}H${w - px}"/><path class="ln" d="M${v.map((q, i) => x(i).toFixed(1) + ' ' + y(q).toFixed(1)).join('L')}"/><circle cx="${x(v.length - 1)}" cy="${y(last)}" r="4"/>${H.map((r, i) => `<rect x="${(x(i) - step / 2).toFixed(1)}" y="0" width="${step.toFixed(1)}" height="${h}" data-tip="${esc(`<b>${r[0]}</b><br>Treasury ${r[1]} gold<br>Income ${sgn(r[2])} a season<br>${r[3]} provinces`)}"/>`).join('')}</svg></figure>`; }).join('')}</div>`;
}
A.taxSet = t => { F(G.player).tax = t; if ($('ledger')) $('ledger').innerHTML = ledger(); taxShow(t); mapDirty = true; refresh(); };

// ---------- provinces ----------
const FILT = [['', 'All'], ['idle', 'Idle'], ['nogov', 'No governor'], ['low', 'Low order'], ['burnt', 'Burnt']];
const FILTF = { '': () => true, idle: p => !G.prov[p].q, nogov: p => !govOf(p), low: p => G.prov[p].order < 45, burnt: p => W.P[p].vill.some(i => G.vill[i].d) };
const upVills = p => W.P[p].vill.filter(i => !G.vill[i].d && G.vill[i].l < 3).length;
const freeSlots = p => { const s = G.prov[p], n = {}; if (s.q) n[s.q.b] = 1; for (const b of queued(p)) n[b] = 1; for (const b in s.b) n[b] = 1; return Math.max(0, slots(p) - Object.keys(n).length); };
const SORTF = { name: p => W.P[p].name, pop: p => G.prov[p].pop, order: p => G.prov[p].order, inc: incOf, gov: p => { const g = govOf(p); return g ? cst(g, 'adm') : -1; }, q: p => G.prov[p].q ? G.prov[p].q.t : 0, slots: freeSlots, vill: upVills };
function trouble(p) { if (G.prov[p].order >= 50) return ''; let w = null; for (const x of orderParts(p)) if (x[1] < 0 && (!w || x[1] < w[1])) w = x; if (!w) return ''; const l = w[0]; return /taxes/.test(l) ? 'taxes' : /people under/.test(l) ? 'other faith' : /Burnt/.test(l) ? 'burnt villages' : /Newly/.test(l) ? 'new conquest' : /Overext/.test(l) ? 'overextension' : /siege/.test(l) ? 'siege' : /ulema/.test(l) ? 'the ulema' : 'unrest'; }
const arrow = d => d > .8 ? '<i class="ar up">▲</i>' : d < -.8 ? '<i class="ar dn">▼</i>' : '';
A.rsel = p => { RV.sel = p; RV.bey = null; RV.men = false; A.realm(); }; A.bsel = id => { RV.bey = id; RV.sel = null; RV.men = false; A.realm('prov'); };
A.rsort = k => { if (RV.sort === k) RV.dir = -RV.dir; else { RV.sort = k; RV.dir = k === 'name' ? 1 : -1; } RV.leaf = 0; A.realm(); };
A.mark = (p, on) => { if (on) RV.marks[p] = 1; else delete RV.marks[p]; bulkSum(); };
A.markAll = on => { RV.marks = {}; if (on) for (const p of provsOf(G.player)) if ((FILTF[RV.filt] || FILTF[''])(p)) RV.marks[p] = 1; A.realm(); };
A.auto = (k, v) => { if (!G.auto) G.auto = { plan: '', keep: 500 }; G.auto[k] = v; A.realm(); };
const marked = () => Object.keys(RV.marks).map(Number);
function bulkBuild(ps) { const me = G.player; return ps.filter(p => { const w = canBuild(p, RV.wb); return !w || w === 'Not enough gold'; }).map(p => [p, buildCost(me, RV.wb, (G.prov[p].b[RV.wb] || 0) + 1, p)]).sort((a, b) => a[1] - b[1]); }
A.bulk = k => {
  const me = G.player, ps = marked(); let n = 0;
  if (k === 'build') { for (const x of bulkBuild(ps)) if (startBuild(x[0], RV.wb)) n++; toast(`Work begun in ${n} town${n === 1 ? '' : 's'}.`); }
  else if (k === 'vill') { for (const x of villPlan(ps, Math.min(RV.vb, Math.max(0, F(me).gold)))) if (improveVillage(x[0])) n++; toast(`${n} village${n === 1 ? '' : 's'} improved.`); }
  else { const b = burntIn(ps.length ? ps : provsOf(me)).sort((x, y) => RES[W.vill[y].res][1] * G.vill[y].l - RES[W.vill[x].res][1] * G.vill[x].l); for (const i of b) if (repairVillage(i)) n++; toast(n === b.length ? `${n} village${n === 1 ? '' : 's'} rebuilt.` : `${n} of ${b.length} rebuilt — the treasury is empty.`); }
  mapDirty = true; rr();
};
// ---------- one province: beside the map; in the book it is told by bookLand ----------
A.enq = (p, b) => { if (enqueue(p, b)) rr(); }; A.deq = (p, i) => { dequeue(p, i); rr(); };
A.bestGov = p => { const c = bestGovernor(p); if (!c) { toast('No free man at court would do better.'); return; } setGovernor(c, p); toast(`${c.n} goes to govern ${W.P[p].name}.`); rr(); };
A.setGov = (p, c) => { if (c === '-') { const g = G.chars[G.prov[p].gov]; if (g) freeChar(g); } else if (c) setGovernor(G.chars[c], p); rr(); };
A.vimp = i => { improveVillage(i); mapDirty = true; rr(); }; A.vrep = i => { repairVillage(i); mapDirty = true; rr(); };
A.build = (p, b) => { startBuild(p, b); rr(); }; A.recruit = (p, t) => { recruit(p, t); rr(); };
A.beyNew = () => { const b = createBey(G.player, marked()); if (!b) return; RV.marks = {}; RV.bey = b.id; RV.sel = null; RV.open[b.id] = true; rr(); };
// what a beylerbey may do when his seat is taken from him
function beyRisk(b, o) {
  const k = beyDismissRisk(b), names = b.ps.map(p => W.P[p].name).join(', '); if (k <= .02) return '<p>He will go quietly. His loyalty falls by 12.</p>';
  return `<p class="wnote">${r0(k * 100)}% that he resists. ${o.loy < 25 ? `Then he breaks away and takes with him: ${names}.` : `Then order falls by 25 in ${names}, the ${r0(b.fund)} gold of his purse are gone, and his loyalty falls by 30.`} If he goes quietly, his loyalty falls by 12.</p><p>His loyalty is ${r0(o.loy)}. Gifts, or a larger share for him, lower the danger; so does a smaller purse.</p>`;
}
A.beyOut = (id, c) => { const b = beyById(id), o = b && b.gov && G.chars[b.gov]; if (!o) return; const n = c && G.chars[c]; modal(`<h2>${n ? `Put ${esc(n.n)} in the place of ${esc(o.n)}?` : `Dismiss ${esc(o.n)}?`}</h2>${beyRisk(b, o)}`, [[n ? 'Replace him' : 'Dismiss him', () => { if (n) A.beySet(id, c, 1); else A.beyDo(id, 'dismiss'); }, '', 1], ['Leave him in the post', () => A.realm('prov')]], { cls: 'firman' }); };
A.beySet = (id, c, sure) => { const b = beyById(id), old = b.gov; if (old && !sure) return A.beyOut(id, c); if (old) { const r = beyDismiss(id); if (r === 'secede') { mapDirty = true; toast('He refused, and took his lands with him.'); rr(); return; } if (r === 'revolt') toast('He resisted: his lands are in turmoil and his purse is gone.'); } if (beyById(id)) setBey(b, G.chars[c], old ? 'new' : 'app'); rr(); };
A.beyEnd = id => { const b = beyById(id); if (!b) return; const c = b.gov && G.chars[b.gov]; modal(`<h2>Dissolve ${b.n ? 'the beylerbeylik of ' + esc(b.n) : 'the beylerbeylik'}?</h2><p>Its ${b.ps.length} provinces return under our own divan${c ? `, and ${esc(c.n)} loses his seat` : ''}. The divan will carry the burden of all of them again.</p>${c ? beyRisk(b, c) : ''}`, [['Dissolve it', () => { A.beyDo(id, 'end'); }, '', 1], ['Keep it', () => A.realm('prov')]], { cls: 'firman' }); };
A.beyDo = (id, k, v) => { const b = beyById(id); if (!b) return;
  if (k === 'plan') b.plan = v; else if (k === 'keep') b.keep = v; else if (k === 'grant') beyGrant(id, v); else if (k === 'add') beyAdd(id, v); else if (k === 'rem' || k === 'end') { const rest = b.ps.filter(x => x !== v), all = k === 'end' || rest.length < 2 || !connected(rest); if (all && b.gov) { const r = beyDismiss(id); mapDirty = true; if (r !== 'ok') { toast(r === 'secede' ? 'He refused, and took his lands with him.' : 'He resisted: his lands are in turmoil and his purse is gone.'); rr(); return; } } if (k === 'rem') beyRemove(id, v); else dissolveBey(id); }
  else if (k === 'inspect') { const r = beyInspect(id); if (r) toast(`The auditors recovered ${r.back} gold.`); } else if (k === 'dismiss') { const r = beyDismiss(id); mapDirty = true; toast(r === 'secede' ? 'He refused, and took his lands with him.' : r === 'revolt' ? 'He resisted: his lands are in turmoil and his purse is gone.' : 'He has laid down his seal.'); } rr(); };
// ---------- what the beylerbeys bring to the ruler ----------
function pendBey(p) {
  const b = beyById(p.id), me = G.player; if (!b) return pump();
  if (p.k === 'beysucc') { const old = b.lastGov && G.chars[b.lastGov], fr = charsOf(me).filter(c => c.role !== 'ruler' && age(c) >= 16 && !c.army && !c.mis && !c.bey && c.id !== F(me).heir), nw = fr.filter(c => !c.fam).sort((x, y) => cst(y, 'adm') - cst(x, 'adm'))[0], kin = fr.filter(c => c.fam).sort((x, y) => cst(y, 'adm') - cst(x, 'adm'))[0], opt = (t, d) => `<p class="opt"><b>${t}</b><br>${d}</p>`;
    modal(`<h2>The beylerbey of ${esc(b.n)} is dead</h2><p>${esc(p.old)} is buried, and his seal lies before you. Who shall take it up?</p>${opt('His son', `Order at once for three years, prestige +3, the notables content. Theft jumps by ${12 * (b.dyn + 1)}%${b.dyn ? ', more with every inheritance: the house begins to think the land its own' : ''}.`)}${nw ? opt(esc(nw.n) + ', from the court ⚖' + cst(nw, 'adm'), 'Theft falls almost to nothing. The old house will nurse a grudge for two years.') : ''}${kin ? opt(esc(kin.n) + ', of your own blood ⚖' + cst(kin, 'adm'), 'Loyal beyond doubt. Some theft, and the other courtiers grumble.') : ''}${opt('A local chief', 'The people are glad of one of their own. His loyalty is another matter.')}`,
      [['His son', () => setBey(b, beySon(b, old), 'son')], nw && ['The courtier', () => setBey(b, nw, 'new')], kin && ['My kinsman', () => setBey(b, kin, 'kin')], ['A local chief', () => setBey(b, beyChief(b), 'chief')]].filter(Boolean).map(x => [x[0], x[1], '', 1]), { force: 1, cls: 'firman' }); return; }
  const c = b.gov && G.chars[b.gov]; if (!c) return pump(); const ask = Math.round(100 + b.ps.length * 40);
  modal(`<h2>${esc(c.n)} makes demands</h2><p>The beylerbey of ${esc(b.n)} has ${r0(b.fund)} gold in his purse and no great love for you. He asks for ${ask} gold and a freer hand.</p>`, [F(me).gold >= ask && ['Pay him ' + ask + ' (loyalty +20)', () => { F(me).gold -= ask; b.fund += ask; c.loy = Math.min(100, c.loy + 20); }], ['Let him keep 15% more (loyalty +12)', () => { b.keep = Math.min(.8, b.keep + .15); c.loy = Math.min(100, c.loy + 12); }], [`Refuse (loyalty −12, now ${r0(c.loy)})`, () => { c.loy = Math.max(0, c.loy - 12); }]].filter(Boolean).map(x => [x[0], x[1], '', 1]), { force: 1, cls: 'firman' });
}
if (typeof module !== 'undefined') module.exports = {};
