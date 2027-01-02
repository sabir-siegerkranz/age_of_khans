'use strict';
// ===================== THE TOWN BESIDE THE MAP: a narrow slip of what it is, and a second slip for the reasons and the deeds =====================
// the slip of reasons is the tip made short: no heading, no lesson at the foot, a line for a cause; the tip under the cursor tells it in full
const BRIEF = [[/^A realm the divan can truly govern$/, 'A compact realm'], [/^The ulema preach.*/, 'The ulema'], [/^Men of wisdom at court$/, 'Wise men at court'], [/^Overextension.*/, 'More land than we can rule'], [/^Newly conquered.*/, 'Newly conquered'], [/^(Still \w+):.*/, '$1'], [/^(\w+) people under an? (\w+) ruler$/, '$1 under a $2 ruler'], [/^The son sits.*/, 'The old bey’s son rules'], [/^The old beylerbey.*/, 'The old bey’s kin'], [/^Governor .*/, 'The governor'], [/^Beylerbey .*/, 'The beylerbey'], [/^(\w+ taxes) \(.*/, '$1']];
const reasonSlip = t => t.replace(/^<b>[^]*?<\/b>/, '').replace(/(?:<br>)?<span class="dim">(?:(?!<\/span>)[^])*<\/span>$/, '').replace(/<td>([^<]*)<\/td>/g, (m, l) => { for (const [a, b] of BRIEF) if (a.test(l)) return `<td>${l.replace(a, b)}</td>`; return m; });
const TW = { p: null, open: '', ord: null }; // open: 'build', 'men', 'vill', 'gov', or a list of reasons: 'pop', 'order', 'income', 'supply'
const siegeLeft = p => { const s = G.prov[p]; return Math.max(1, siegeNeed(p) - (s.siege ? s.siege.t : 0)); }; // the seasons until hunger opens the gates, this one counted
const fallsBare = n => n > 1 ? `falls in ${n} seasons` : 'falls this season';
// will our own give battle before the walls when the season ends: they stand there waiting for it, or are ordered there and come in time
const battleAt = p => { const me = G.player, s = G.prov[p]; if (!s.siege || s.o !== me) return false; const go = a => a && a.f === me && (a.relief && a.city === p || a.dest && a.dest.city === p), t = dangers().find(t => t.p === p); return armiesAt(p).some(a => a.relief && go(a)) || !!t && t.help.some(h => !h.when && go(G.armies[h.id])); };
const fallsIn = (p, n = siegeLeft(p)) => fallsBare(n) + (battleAt(p) ? ' unless we win' : ''); // one wording wherever a siege is told of: the map, the slips, the letters, the book
const garMen = p => garrison(p).reduce((t, u) => t + u.men, 0);
A.town = k => { TW.open = TW.open === k ? '' : k; $('tip').style.display = 'none'; if (TW.open && V.alist) { V.alist = false; renderTop(); } renderPanel(); }; // never more than two slips at once: the list of armies gives way
// our own garrison by the same parts as garrison() in sim.js: so many units, each of so many men
function garTip(p) {
  const s = G.prov[p], us = garrison(p), men = us[0].men, fort = s.b.fort || 0, guns = us.filter(u => UNITS[u.t].c === 'art').length;
  const parts = [['The watch of the town', men], ['Raised from its people', Math.floor(s.pop / 7) * men], ['Men for the walls', fort * men], ['Gunners on the walls', guns * men]].filter(x => x[1]);
  return sumTip('Garrison', { parts, total: garMen(p) }, 'Men', 0, men < 100 ? `A unit holds ${men} men of 100 here: low order and war damage leave gaps.` : '').replace(/\+(?=\d)/g, '');
}
// how many units can still be raised this season, and what the ceiling is made of
function recTip(p) {
  const s = G.prov[p], more = recMax(p) - 1 - (s.b.barracks || 0), parts = [['Any town', 1], [BUILD.barracks.n[(s.b.barracks || 1) - 1], s.b.barracks || 0], ['Custom of our people, in the capital', more], ['Raised already this season', -(recMax(p) - Math.max(0, recMax(p) - s.rec))]].filter(x => x[1]);
  return sumTip('Units to raise', { parts, total: Math.max(0, recMax(p) - s.rec) }, 'Can be raised now', 0);
}
function provHtml(p) {
  const me = G.player, s = G.prov[p], P = W.P[p], own = s.o === me, ind = s.o === 'ind', cap = !ind && F(s.o).cap === p, g = own && govOf(p), b0 = own && inBey(p); if (TW.p !== p) { TW.p = p; TW.open = V.vill != null ? 'vill' : ''; }
  const row = (l, v, k, c, tip) => `<div class="k-row"${tip ? ` data-tip="${tip}"` : ''}><span>${k ? `<button class="k-why ${TW.open === k ? 'on' : ''}" onclick="A.town('${k}')" ${['pop', 'order', 'income', 'supply'].includes(k) ? `data-tipf="${k}:${p}"` : ''}>${l}</button>` : l}</span><b class="${c || ''}">${v}</b></div>`, act = (l, t, k) => `<div class="k-row"><span>${l}</span><button class="act ${TW.open === k ? 'on' : ''}" onclick="A.town('${k}')">${t}</button></div>`;
  const as = Object.values(G.armies).filter(a => a.p === p && armySeen(a)), burnt = P.vill.filter(i => G.vill[i].d).length, gi = !ind && growthInfo(p), way = d => d > .8 ? ', rising' : d < -.8 ? ', falling' : '';
  let h = `<div class="k-slip k-town"><div class="k-tname"><span class="t">${esc(P.name)}</span>${own ? `<button class="dim ${TW.open === 'gov' ? 'on' : ''}" onclick="A.town('gov')">${g ? esc(g.n) : b0 ? 'no beylerbey' : '<span class="bad">no governor</span>'}</button>` : `<small class="dim">${ind ? 'a free district' : esc(fname(s.o))}</small>`}</div>`;
  const dt = own && dangers().find(t => t.p === p); if (dt) { const d = dangerWords(dt); h += `<div class="${dt.saved ? '' : 'bad'} k-dang" data-tip="${d.tip}">${d.what}. ${d.aid}</div>`; }
  if (s.siege) h += `<div class="bad">Besieged by ${esc(theRealm(s.siege.f))}: it ${fallsIn(p)}</div>`; if (own && s.conq) h += `<div class="bad">Newly conquered, ${s.conq} more season${s.conq > 1 ? 's' : ''} of unrest</div>`;
  h += row('People', bigNum(s.pop * 1000), 'pop'); if (gi) h += row('Order' + way((orderTarget(p) - s.order) / 2), r0(s.order), 'order', riseIn(p) ? 'bad' : '');
  if (own) { h += row('Gold', sgn(incOf(p)), 'income', incOf(p) < 0 ? 'bad' : 'good') + row('Garrison', bigNum(garMen(p)), '', '', garTip(p)); }
  else h += row('Garrison', 'about ' + bigNum(Math.round(garMen(p) / 50) * 50)) + (ind ? '' : row('To us', sgn(rel(me, s.o)), '', rel(me, s.o) < 0 ? 'bad' : 'good', relTip(s.o)));
  const wall = s.b.fort ? BUILD.fort.n[s.b.fort - 1] : 'No walls'; if (!own) h += row(wall, ''); if (!s.siege) h += row(`<span data-tip="${esc(wall + '. How long the town can stand a siege before hunger opens the gates.')}">Walls hold</span>`, `${siegeLeft(p)} season${siegeLeft(p) > 1 ? 's' : ''}`); h += '<hr>';
  if (own) {
    const qq = queued(p); if (s.q) h += row(bName(s.q.b, (s.b[s.q.b] || 0) + 1, P.rel, p), `${s.q.t} season${s.q.t > 1 ? 's' : ''}`); else if (qq.length) h += row(bName(qq[0], (s.b[qq[0]] || 0) + 1, P.rel, p), 'waits for gold', '', 'bad');
    const fr = freeSlots(p); h += act(fr ? `Room to build: ${fr}` : 'No free place', fr ? 'Build' : 'Raise', 'build') + act(`Villages${burnt ? `, <span class="bad">${burnt} burnt</span>` : ''}`, 'Improve', 'vill') + row(unitsIn(p, me) > supplyOf(p, me) ? 'Men fed' : 'Bread for', unitsIn(p, me) > supplyOf(p, me) ? `${bigNum(supplyOf(p, me) * 100)} of ${bigNum(unitsIn(p, me) * 100)}` : `${bigNum(supplyOf(p, me) * 100)} men`, 'supply', unitsIn(p, me) > supplyOf(p, me) ? 'bad' : '');
  } else h += `<div>${Object.keys(s.b).filter(b => b !== 'fort').map(b => bName(b, s.b[b], P.rel, p)).join(', ') || 'No buildings'}</div>${SIGHT_NAME[P.key] ? `<div class="dim">${SIGHT_NAME[P.key]}</div>` : ''}<div class="k-row"><button class="k-why" onclick="A.town('vill')">Villages</button><b>${P.vill.length}</b></div>${ind ? '<div class="dim">It treats with no one, and any army may march on it.</div>' : `<button class="act" style="margin-top:.8rem" onclick="A.diplo('${s.o}')">Diplomacy</button>`}`;
  if (as.length) h += '<hr>' + as.map(a => `<button class="k-row k-pick" onclick="A.selArmy('${a.id}')"><span>${a.f === me ? a.gen && G.chars[a.gen] ? esc(G.chars[a.gen].n) : 'Our army' : esc(fname(a.f))}</span><b>${menSaid(a)}</b></button>`).join('');
  if (own) h += `<div class="k-row" style="margin-top:.8rem"><button class="act" onclick="A.town('men')" data-tip="${recTip(p)}">Recruit</button><button class="act" onclick="RV.sel=${p};RV.bey=null;A.realm('prov','')">In the book</button></div>`;
  return h + '</div>' + townSlip(p);
}
// what is said about a building. Pastures: which horsemen they open depends on the people, and with some only after an art is mastered
const sayOf = B => { if (B !== BUILD.stable) return B.d; const me = G.player, l = ROSTER[FACTIONS[me][3]].filter(t => (UNITS[t].b || [])[0] === 'stable'), later = l.filter(t => UNITS[t].t && !hasTech(me, UNITS[t].t)); return (l.length > later.length ? 'Unlocks elite cavalry; horsemen cost 15% less in this town.' : 'Horsemen cost 15% less in this town.') + later.map(t => ` ${UNITS[t].n} can be raised here once we master the ${TECH[UNITS[t].t].n}.`).join(''); };
const gainOf = B => { const t = sayOf(B).replace(/^(Capital|Coastal) only\. /, '').split(/;| and a |\.(?= |$)/)[0].split(', ').slice(0, 2).join(', ').replace(/( \/ \+[\d.]+)+/, ''); return t[0].toLowerCase() + t.slice(1); }; // the first words of what is said about the building
const canRaze = p => { const s = G.prov[p]; return s.siege ? [] : Object.keys(BUILD).filter(b => s.b[b] && !(s.q && s.q.b === b)); }; // what stands and may be pulled down
const byPurse = (p, busy) => { const s = G.prov[p], can = b => (s.b[b] || 0) < BUILD[b].n.length && !(busy ? canQueue(p, b) : canBuild(p, b)); return Object.keys(BUILD).sort((a, b) => can(b) - can(a)); }; // the buildings, what he can pay for first
// what the next level adds to a building that already stands, in the words of its rules
const RAISE = { market: 'more income from trade', works: 'more income from the villages', fort: 'a larger garrison, longer sieges', barracks: 'better troops, more recruits', stable: 'the nobles will be pleased', faith: 'more order', court: 'better taxes, more knowledge and order', lib: 'one more place for a protégé', port: 'more trade by sea' };
const raiseOf = (b, n) => b === 'school' ? (k => `knowledge: +${+(k[n - 1] - (k[n - 2] || 0)).toFixed(1)} a season`)(BUILD.school.d.match(/\+[\d.]+/g)) : RAISE[b] || gainOf(BUILD[b]);
// the list of buildings shows three whole rows, the rest lies under More: a row is never cut in two
function townList() {
  const e = document.querySelector('#panel .k-tl'), m = document.querySelector('#panel .k-tmore'); if (!e || !m) return; const r = e.children, n = 3;
  if (r.length > n) e.style.height = r[n].getBoundingClientRect().top - r[0].getBoundingClientRect().top + 'px'; const foot = () => m.classList.toggle('end', e.scrollTop + e.clientHeight >= e.scrollHeight - 3); e.onscroll = foot; foot();
}
const townMore = () => { const e = document.querySelector('#panel .k-tl'); if (e) e.scrollBy({ top: e.clientHeight, behavior: 'smooth' }); };
function townSlip(p) {
  const k = TW.open, me = G.player, s = G.prov[p], P = W.P[p], own = s.o === me; if (k !== 'build') TW.ord = null; if (!k) return ''; const box = (t, h) => `<div class="k-slip k-town2"><div class="t">${t}</div>${h}</div>`;
  if (['pop', 'order', 'income', 'supply'].includes(k)) return `<div class="k-slip k-town2 k-reason">${reasonSlip(liveTip(k + ':' + p))}</div>`;
  if (k === 'vill') return box('Villages', P.vill.map(i => { const v = W.vill[i], st = G.vill[i], g = own && !st.d && villGain(i), gold = own ? F(me).gold : 0; return `<div class="k-row k-call ${i === V.vill ? 'on' : ''}"><span ${g ? `data-tip="The cost comes back in ${Math.ceil(g.pay)} seasons"` : ''}><b>${esc(v.name)}</b><small>${RES[v.res][0]}${st.d ? ', <span class="bad">burnt</span>' : own ? g ? `, ${g.now.toFixed(1)}, then ${g.next.toFixed(1)}` : `, ${villOut(i).toFixed(1)}` : `, level ${st.l}`}</small></span>${!own ? '' : st.d ? `<button class="act" ${gold < 50 ? 'disabled' : ''} onclick="A.vrep(${i})">Rebuild, 50</button>` : g ? `<button class="act" ${gold < g.cost ? 'disabled' : ''} onclick="A.vimp(${i})">Improve, ${g.cost}</button>` : '<span class="dim">full</span>'}</div>`; }).join(''));
  if (!own) return '';
  if (k === 'gov') {
    const g = govOf(p), b0 = inBey(p); if (b0) return box('Beylerbeylik of ' + esc(b0.n), `<div>${g ? `${esc(g.n)} governs here and builds by his own plan.` : '<span class="bad">There is no beylerbey.</span>'}</div><button class="act" onclick="RV.bey='${b0.id}';RV.sel=null;A.realm('prov')">Open</button>`);
    const cs = freeChars(me).filter(c => c.role !== 'ruler' && c.id !== s.gov).map(c => [c, govGain(c, p)]).sort((a, b) => (!!(a[0].army || a[0].gov != null)) - (!!(b[0].army || b[0].gov != null)) || b[1].gold - a[1].gold), gain = v => [Math.abs(v.gold) >= .05 ? sgn(v.gold, 1) + ' gold' : '', Math.abs(v.order) >= .5 ? sgn(v.order) + ' order' : ''].filter(Boolean).join(', ') || 'nothing';
    let now = ''; if (g) { const x = s.gov; s.gov = null; const v = govGain(g, p); s.gov = x; now = `<div class="k-row"><span><b>${esc(g.n)}</b><br>brings ${gain(v)}</span><button onclick="A.setGov(${p},'-')">Recall him</button></div><hr>`; }
    return box('Governor', now + (cs.map(x => `<button class="k-row k-pick" onclick="TW.open='';A.setGov(${p},'${x[0].id}')"><span>${esc(x[0].n)}${x[0].army ? ', a general' : x[0].gov != null ? ', governs ' + esc(W.P[x[0].gov].name) : ''}</span><b>${gain(x[1])}</b></button>`).join('') || `<div>No one at our court is free to govern.</div><button class="act" ${F(me).gold < 150 ? 'disabled' : ''} onclick="A.hireGov(${p})">Hire a steward, 150</button>`) + (bestGovernor(p) ? `<button class="act" style="margin-top:.8rem" onclick="TW.open='';A.bestGov(${p})">Send the best</button>` : ''));
  }
  if (k === 'men') {
    if (!ownPeople(me, p)) return box('Recruits', `<div>The people here are ${PPL_NAME[peopleOf(p)]}. They will not serve in our army.</div>`);
    return box('Recruits', ROSTER[FACTIONS[me][3]].map(t => { const T = UNITS[t], why = canRecruit(p, t); return why && /Requires/.test(why) && T.t && !hasTech(me, T.t) && TECH[T.t].tier === 3 ? '' : `<button class="k-row k-pick" ${why ? 'disabled' : ''} onclick="A.recruit(${p},'${t}')" data-tip="${esc(`<b>${T.n}</b><br>${unitNums(T)}${why ? '<br><span class=bad>' + why + '</span>' : ''}`)}"><span>${T.n}</span><b>${unitCost(me, t, p)}</b></button>`; }).join(''));
  }
  const qq = queued(p), busy = s.q || qq.length; let h = qq.map((b, i) => `<div class="k-row"><span>then ${bName(b, Math.min(BUILD[b].n.length, (s.b[b] || 0) + (s.q && s.q.b === b ? 1 : 0) + qq.slice(0, i).filter(x => x === b).length + 1), P.rel, p)}</span><button onclick="A.deq(${p},${i})">Remove</button></div>`).join(''); if (h) h += '<hr>'; const head = h; h = '';
  if (!TW.ord) TW.ord = byPurse(p, busy); // what he can pay for stands first; the order holds while the slip is open
  for (const b of TW.ord) {
    const lvl = s.b[b] || 0, B = BUILD[b], nx = lvl + (s.q && s.q.b === b ? 1 : 0) + qq.filter(x => x === b).length + 1, max = nx > B.n.length, why = max ? null : busy ? canQueue(p, b) : canBuild(p, b); if (!lvl && (why === 'Capital only' || why === 'Coastal only')) continue; const likes = estLikes(b).filter(e => estList(me).includes(e));
    h += `<div class="k-row k-call"><span data-tip="${esc(`<b>${bName(b, Math.max(1, lvl), P.rel, p)}</b><br>${sayOf(B)}${likes.length ? '<br><span class=good>It will please: ' + likes.map(e => estName(me, e)).join(', ') + '</span>' : ''}${why ? '<br><span class=bad>' + why + '</span>' : ''}`)}"><b>${bName(b, Math.max(1, lvl), P.rel, p)}</b> ${lvls(lvl, B.n.length)}<small>${lvl && !max ? raiseOf(b, nx) : gainOf(B)}</small></span>${max ? '<span class="dim">complete</span>' : nx === 3 && THIRD[b] ? deeds3(p, b, busy) : `<button class="act" ${why ? 'disabled' : ''} onclick="A.enq(${p},'${b}')">${busy ? nx > 1 ? `Queue level ${nx}` : 'Queue' : lvl ? 'Raise' : 'Build'}, ${buildCost(me, b, nx, p)}</button>`}</div>`;
  }
  return box('<span class="k-row">Build<button class="k-tmore" onclick="townMore()">More</button></span>', head + `<div class="k-tl">${h}` + (canRaze(p).length ? `<button style="margin-top:.8rem" onclick="RV.sel=${p};RV.bey=null;RV.marks={};RV.lp='build';RV.men=false;A.realm('prov','');RV.raze=${p};A.realm()">Pull down a building for good…</button>` : '') + '</div>');
}
