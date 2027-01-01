'use strict';
// ===================== THE COURT AS AN ALBUM: the people, the estates, and those who live by the ruler's bread =====================
Object.assign(CV, { who: null, pg: 0, ppg: 0, give: false });
const CTABS = [['men', 'People'], ['est', 'Estates'], ['pat', 'Protégés']];
const nameCls = n => ['', 'l1', 'l2', 'l3'][['', 'l1', 'l2', 'l3'].indexOf(longName(n))] || '';
function postOf(c) { // his place in a word or two, as it stands under his picture
  const d = duty(c); return c.role === 'ruler' ? 'the ' + lordOf() : c.id === F(G.player).heir ? 'the heir' : c.gov != null ? 'governor of ' + esc(W.P[c.gov].name) : c.bey && beyById(c.bey) ? 'beylerbey of ' + esc(beyById(c.bey).n) : age(c) < 16 ? `child, ${age(c)}` : d[2] === 'free' ? (c.fam ? 'of the house' : 'without a post') : d[0].toLowerCase();
}
const joyWord = x => x.joy >= 55 ? ['happy here', 'good'] : x.joy > 30 ? ['restless', ''] : ['may leave', 'bad'];
// the size of the letters at which a name stands whole in two lines, or in three of the smallest
const longName = n => { const fits = (w, m) => { let l = 1, x = 0; for (const t of n.split(/(?<=[\s-])/)) { const k = t.trim().length; if (k > w) return false; if (x + k > w) { l++; x = 0; } x += t.length; } return l <= m; }; return fits(11, 2) ? '' : fits(12, 2) ? 'l1' : fits(13, 2) ? 'l2' : 'l3'; };
const albumSay = (t, who) => `<div class="sh" style="left:119rem;top:61rem;width:38rem"><div class="t" style="font-size:3.4rem;line-height:1.08">${quoted(t)}</div><small class="dim" style="font-size:2.3rem">${who}</small></div><button class="btn sh" style="left:119rem;top:83.6rem;font-size:2.7rem" onclick="A.mb(0)">Close the album</button>`;
function manSays(c) { // one sentence out of his own state; the same man says the same all season
  const L = lordOf(), i = (G.turn + (c.n.length * 7) + c.born) % 2, two = (a, b) => i ? a : b;
  if (c.role === 'ruler') return two('A house stands on those who eat at its table.', 'They all bow. I count those who look up first.');
  if (age(c) < 16) return two('When I am grown, I will have a horse taller than my uncle’s.', 'Why may I not sit in the divan? I would be quiet.');
  if (!c.fam && c.loy < 30) return two(`A man may serve one house, my ${L}, and be remembered by another.`, 'My horse stands saddled. It is only a habit.');
  if (c.army) return two('Give me men who have eaten, and I will give you a road.', 'I do not count the enemy. I ask where he sleeps.');
  if (c.gov != null) return two(`${esc(W.P[c.gov].name)} pays what it can, my ${L}. I ask no more, and it knows.`, 'A province is like a mill. Leave it alone and it stops.');
  if (c.id === F(G.player).heir) return two(`I listen, my ${L}, and I say little. I learned that in this room.`, 'They greet me lower every year. I notice who began it.');
  if (c.tr.includes('ambit')) return two('I have sat too long near the door.', 'Others were given less and did less with it.');
  if (c.tr.includes('greedy')) return 'Gold does not spoil a man. It only shows him.';
  if (c.fam) return two('Blood opens the door. After that a man walks by himself.', `I ask for work, my ${L}, not for bread.`);
  const b = ['cmd', 'adm', 'cun'].sort((x, y) => cst(c, y) - cst(c, x))[0]; return { cmd: two('A sword in its sheath rusts. So does a captain.', 'Give me forty horsemen and one bad road.'), adm: two('Show me the book, and I will show you the thief.', 'I can make a poor province honest. A rich one takes longer.'), cun: two(`People talk to me, my ${L}. I cannot tell you why.`, 'There is always a second door. I look for it first.') }[b];
}
const reigning = c => c.role === 'ruler' || c.id === F(G.player).heir; // what a trait does on the throne is told only of him who sits there or will
function traitSays(c, t) {
  let d = TRAITS[t].d; if (c.role === 'ruler') d = d.replace(/If he rules, (.)/, (m, x) => x.toUpperCase()).replace(/ if he rules$/, ''); else if (!reigning(c)) d = d.replace(/\.\s*If he rules.*$/, '').replace(/,[^,.;]* if he rules$/, '');
  if (c.fam) d = d.replace(/,? ?[+-]\d+ loyalty\b/, '').replace(/^\./, ''); /* the loyalty of his own house never moves */ return d.replace(/-(?=\d)/g, '−').trim();
}
// The page of a man is read at a glance: his trait, his work and the one thing he is best for, his loyalty and its chief cause, his blood or his past. Everything else stands in the tip
function traitWords(c) { // the trait that serves him where he stands; the others by name
  const fit = t => c.army ? (TRAITS[t].g ? 1 : 0) : c.gov != null || c.bey ? (/where he governs/.test(TRAITS[t].d) ? 1 : 0) : 0, l = c.tr.slice().sort((a, b) => fit(b) - fit(a)); if (!l.length) return ''; const d = traitSays(c, l[0]);
  return `<p data-tipf="char:${c.id}"><b>${TRAITS[l[0]].n}.</b>${d ? ` ${esc(d)}.` : ''}${l.length > 1 ? ` Also ${andWords(l.slice(1).map(t => TRAITS[t].n))}.` : ''}</p>`.replace('..', '.');
}
const andWords = l => l.length > 1 ? l.slice(0, -1).join(', ') + ' and ' + l[l.length - 1] : l[0];
function workWords(c, best) { // what he does, and of all he is good for the strongest, with one number
  const me = G.player, a = c.army && G.armies[c.army], ad = cst(c, 'adm'), cu = cst(c, 'cun'), cm = cst(c, 'cmd'), y = 16 - age(c), one = x => Math.abs(x.gold) >= .05 ? sgn(x.gold, 1) + ' gold a season' : Math.abs(x.order) >= .5 ? sgn(x.order) + ' order' : '', does = a ? `Leads ${bigNum(a.units.reduce((t, u) => t + u.men, 0))} men ${a.city != null ? 'at' : 'near'} ${esc(W.P[a.p].name)}.` : esc(duty(c)[1]) + '.'; let use = '';
  if (c.role === 'ruler') use = a && cm > ad && cm > cu ? `His Command adds ${cm * 5}% to their strength.` : cu > ad ? `His Cunning adds ${cu * 2} to the loyalty of all who serve him.` : `His Stewardship adds ${(ad * 1.5).toFixed(1).replace('.0', '')}% to taxes everywhere.`;
  else if (y > 0) use = `In ${y === 1 ? 'a year' : numWord(y).toLowerCase() + ' years'}, at sixteen, he may take a post.`;
  else if (a) use = `His Command adds ${cm * 5}% to their strength.`;
  else if (c.gov != null) { const s = G.prov[c.gov]; s.gov = null; const w = one(govGain(c, c.gov)); s.gov = c.id; use = w && `His hand brings it ${w}.`; } // against the same place without a governor
  else if (c.guard) use = `Foreign agents here have ${(cu * 2.5).toFixed(1).replace('.0', '')}% less chance.`;
  else if (!c.mis && !c.bey) {
    const nb = neighborsOf(me).filter(o => !vassalOf(o, me)).sort((x, y) => rel(me, x) - rel(me, y))[0], w = best && one(best[1]);
    use = w && ad >= cm && ad >= cu ? `Would bring ${esc(W.P[best[0]].name)} ${w}.` : nb && cu > cm ? `Sent to ${esc(theRealm(nb))}, he would steal its secrets ${r0(missionChance(c, 'steal', nb) * 100)} times in a hundred.` : `Would add ${cm * 5}% to the strength of an army.`;
  }
  return `<p data-tipf="char:${c.id}">${does}${use ? ' ' + use : ''}</p>`;
}
function loyWords(c) { // where his loyalty goes and the chief cause that draws it there; the figures are in the tip
  const L = lordOf(); if (c.role === 'ruler') return ''; if (c.fam) { const r = ruler(c.f); return `<p>${r && c.n.endsWith(', son of ' + fatherName(r.n)) ? `The ${L}’s own son` : `Of the ${L}’s own house`}: his loyalty is not in question.</p>`; }
  const w = loyWhy(c), n = r0(w.total), to = r0(w.target), d = Math.abs(w.target - w.total) < 2 ? 0 : w.target > w.total ? 1 : -1, r = ruler(c.f), say = { 'No post': 'he has no post', 'He has a post': 'he has a post', 'His own nature': d < 0 ? 'it is not in his nature' : 'it is his nature', 'A dull court': 'our court is dull', 'A brilliant court': 'our court is brilliant', 'The ruler is despised': `the ${L} is despised`, "The ruler's prestige": `the ${L} is renowned` };
  const why = w.parts.filter(x => x[2] !== 'way' && x[0] !== 'Service' && !/^It cannot/.test(x[0]) && Math.abs(x[1]) >= 1 && (!d || x[1] * d > 0)).sort((x, y) => Math.abs(y[1]) - Math.abs(x[1]))[0], word = why && (say[why[0]] || (r && why[0] === r.n + "'s Cunning" ? `the ${L} is cunning` : esc(why[0][0].toLowerCase() + why[0].slice(1))));
  return `<p data-tipf="char:${c.id}"><b>Loyalty ${n}</b>, ${d ? `${d > 0 ? 'rising' : 'falling'} toward ${to}` : 'and steady'}${word ? ': ' + word : ''}.${c.loy < 40 ? ` <span class="bad">${c.army ? 'Below 20 he may desert with his army.' : c.bey ? 'Below 20 he may break away with his lands.' : 'A disloyal man is easily bought.'}</span>` : ''}</p>`;
}
function pastWords(c) { // the rolls of the realm remember only who was beylerbey
  const was = (G.bey || []).filter(b => b.f === c.f && b.gov !== c.id).map(b => [b, b.hist.filter(h => h.n === c.n).pop()]).filter(x => x[1]).sort((x, y) => y[1].t - x[1].t)[0]; return was ? `<p>Was named beylerbey of ${esc(was[0].n)} in ${1748 + (was[1].t >> 2)}.</p>` : '';
}
const bestPost = c => provsOf(G.player).filter(p => !govOf(p) && !inBey(p)).map(p => [p, govGain(c, p)]).sort((a, b) => b[1].gold - a[1].gold)[0];
function menScreen() {
  const me = G.player, fs = F(me), all = charsOf(me), r = ruler(me), h = heirOf(), cap = courtCap(me), hired = all.filter(c => !c.fam && c.role !== 'ruler').length, left = Math.max(0, cap - hired), key = { cmd: c => cst(c, 'cmd'), adm: c => cst(c, 'adm'), cun: c => cst(c, 'cun'), loy: c => c.fam ? 101 : c.loy, age: c => age(c) }[CV.sort];
  const men = [r, h].filter(c => c && c.alive).concat(all.filter(c => c !== r && c !== h && (!CV.free || duty(c)[2] === 'free')).sort((a, b) => (age(a) < 16) - (age(b) < 16) || key(b) - key(a))), N = Math.max(1, Math.ceil(men.length / 8));
  let who = G.chars[CV.who]; if (!who || !who.alive || who.f !== me) who = h || r || men[0]; if (CV.pg == null) CV.pg = Math.max(0, men.indexOf(who)) / 8 | 0; CV.pg = clamp(CV.pg, 0, N - 1); CV.who = who && who.id;
  const poor = fs.gold < 150, hire = (i, t) => `<button class="act" ${poor || !left ? 'disabled' : ''} onclick="A.hire(${i})" data-tip="${esc(`<b>${HIRE[i][1]}</b><br>${HIRE[i][2]}. He costs 150 gold now and four gold a season.${!left ? '<br><span class=bad>Every place at court is taken.</span>' : poor ? '<br><span class=bad>There is not enough gold.</span>' : ''}`)}">${t}</button>`;
  return `<div class="l"><h2 class="k-row" style="align-items:baseline">The Court${N > 1 ? `<span class="k-word k-small"><span class="dim">${CV.pg + 1} of ${N}</span><button ${CV.pg ? '' : 'disabled'} onclick="CV.pg--;A.court()">Back</button><button ${CV.pg < N - 1 ? '' : 'disabled'} onclick="CV.pg++;A.court()">Next</button></span>` : ''}</h2><div class="k-album">${men.slice(CV.pg * 8, CV.pg * 8 + 8).map(c => { const loy = c.fam || c === r ? 100 : c.loy; return `<button class="${c === who ? 'on' : ''}" onclick="A.who('${c.id}')" data-tipf="char:${c.id}">${kMin(portrait(c))}<span class="t ${nameCls(c.n)}">${esc(c.n)}</span><small>${postOf(c)}</small><span class="k-loy"><i class="${loy < 40 ? 'low' : ''}" style="width:${loy}%"></i></span></button>`; }).join('')}</div>
  <div class="k-foot"><div class="k-hire"><span class="dim" data-tip="${courtCapTip(me)}">${left ? `${left} place${left === 1 ? '' : 's'} free` : 'No place free'}. Hire for 150:</span>${hire(0, 'a captain')}${hire(1, 'a steward')}${hire(2, 'an agent')}</div>
  <div class="k-word k-sort"><span class="dim">By</span>${[['cmd', 'Command'], ['adm', 'Stewardship'], ['cun', 'Cunning'], ['loy', 'Loyalty'], ['age', 'Age']].map(x => `<button class="${CV.sort === x[0] ? 'on' : ''}" onclick="CV.sort='${x[0]}';CV.pg=0;A.court()">${x[1]}</button>`).join('')}<button class="${CV.free ? 'on' : ''}" style="margin-left:auto" onclick="CV.free=!CV.free;CV.pg=0;A.court()" aria-pressed="${CV.free}">Only the free</button></div></div></div>
  <div class="r">${who ? CV.give && freeChars(me).includes(who) && who !== r ? givePage(who) : manPage(who) : ''}</div>`;
}
A.who = id => { CV.who = id; CV.give = false; A.court('men'); };
function manPage(c) {
  const me = G.player, fs = F(me), r = c.role === 'ruler', kid = age(c) < 16, heir = c.id === fs.heir, a = c.army && G.armies[c.army], free = !r && freeChars(me).includes(c), idle = free && !a && c.gov == null && !c.guard, best = idle ? bestPost(c) : null, tip = ` data-tipf="char:${c.id}"`, act = (t, f, dis, k) => `<button class="${k == null ? 'act' : k}" ${dis ? 'disabled' : ''} onclick="${f}">${t}</button>`;
  const post = (r ? titleIn(me) + ' of ' + esc(landName(me)) : postOf(c)) + `, ${age(c)}${c.fam && !r && !heir && !kid ? ', of the ruling house' : ''}${c.lvl > 1 ? ', renown ' + c.lvl : ''}`;
  const acts = [best && act(`Give him ${esc(W.P[best[0]].name)}`, `A.post('${c.id}',${best[0]})`), free && act(best || !idle ? 'Another post' : 'Give him a post', 'CV.give=true;A.court()'), !r && !kid && !c.fam && act('Reward him, 50', `A.gift('${c.id}')`, fs.gold < 50), c.fam && !heir && !kid && heirFit(me, c) && act('Name him heir', `A.heir('${c.id}')`), !r && (c.army || c.gov != null || c.guard) && act('Recall', `A.recall('${c.id}')`, 0, ''), !r && !kid && !c.fam && act('Dismiss', `A.dismiss('${c.id}')`, 0, '')].filter(Boolean);
  return `<div class="k-man"><div style="display:flex;gap:2.4rem">${kMin(portrait(c), 'width:20rem;flex:none')}<div style="flex:1;min-width:0"><h2 style="font-size:3.9rem;margin-bottom:.4rem">${esc(c.n)}</h2><div class="dim" style="margin-bottom:1rem;line-height:1.2" data-tip="Born in ${c.born}.">${post}</div>${kLed('Command', cst(c, 'cmd'), '', tip)}${kLed('Stewardship', cst(c, 'adm'), '', tip)}${kLed('Cunning', cst(c, 'cun'), '', tip)}${c.fam || r ? '' : kLed('Loyalty', r0(c.loy), c.loy < 40 ? 'bad' : c.loy >= 60 ? 'good' : '', tip)}</div></div>
  <div class="scroll k-told">${traitWords(c)}${workWords(c, best)}${loyWords(c)}${pastWords(c)}</div><div class="k-acts">${acts.join('')}</div></div>`;
}
const gainWords = v => [Math.abs(v.gold) >= .05 && sgn(v.gold, 1) + ' gold', Math.abs(v.order) >= .5 && sgn(v.order) + ' order'].filter(Boolean).join(', ') || 'no better than now'; // what a man would add to a province
function givePage(c) { // every post he could take, with what he would bring to it
  const me = G.player, ps = provsOf(me).filter(p => !inBey(p) && G.prov[p].gov !== c.id).map(p => [p, govGain(c, p), govOf(p)]).sort((a, b) => !!a[2] - !!b[2] || b[1].gold - a[1].gold), as = armiesOf(me).filter(a => !a.join && a.gen !== c.id);
  return `<h2 style="font-size:3.9rem">A post for ${esc(c.n)}</h2><div class="scroll" style="height:46.5rem">${as.length ? `<h3 class="t" style="margin-top:0">Armies</h3>${as.map(a => `<div class="k-led"><span>${esc(W.P[a.p].name)}${a.gen && G.chars[a.gen] ? `, now ${esc(G.chars[a.gen].n)}` : ', no general'}</span><i></i><button class="act" onclick="A.postArmy('${c.id}','${a.id}')" data-tip="${esc(`<b>${bigNum(a.units.reduce((t, u) => t + u.men, 0))} men</b><br>${a.gen && G.chars[a.gen] ? `${esc(G.chars[a.gen].n)} leads them with Command ${cst(G.chars[a.gen], 'cmd')}.` : 'No one leads them.'}`)}">Command ${cst(c, 'cmd')}</button></div>`).join('')}` : ''}<h3 class="t">Provinces</h3>${ps.map(x => `<div class="k-led"><span>${esc(W.P[x[0]].name)}${x[2] ? `, now ${esc(x[2].n)}` : ''}</span><i></i><button class="act" onclick="A.post('${c.id}',${x[0]})">${gainWords(x[1])}</button></div>`).join('') || '<p class="dim">No province is ruled directly.</p>'}</div><div class="k-acts"><button onclick="CV.give=false;A.court()">Leave him as he is</button></div>`;
}
A.post = (id, p) => { const c = G.chars[id]; setGovernor(c, p); CV.give = false; toast(`${c.n} goes to govern ${W.P[p].name}.`); refresh(); A.court(); };
A.postArmy = (id, a) => { const c = G.chars[id]; setGeneral(c, G.armies[a]); CV.give = false; toast(`${c.n} takes command of the army.`); refresh(); A.court(); };
// ---------- the estates ----------
function estBlock(k) {
  const me = G.player, u = estUnit(me), e = estAll()[k], tg = estTarget(k), L = estLaw(), why = estTargetParts(k).slice(1).sort((a, b) => Math.abs(b[1]) - Math.abs(a[1])).slice(0, 4);
  return `<section class="k-est ${CV.est === k ? 'on' : ''}"><div class="k-row" style="align-items:baseline"><span class="t">${esc(estName(me, k))}</span><b class="${moodCls(e.v)}">${moodOf(e.v).toLowerCase()}, ${r0(e.v)}</b></div><div data-tip="${esc(`<b>Favour ${r0(e.v)}</b><br>${EST[k].d}${EST[k].likes.length ? `<br>Glad of: ${EST[k].likes.map(b => bName(b, 1, FACTIONS[me][2]).toLowerCase()).join(', ')}.` : ''}${whyWay(estWhy(k), 'Favour today')}`)}"><span class="k-loy"><i class="${e.v < 40 ? 'low' : ''}" style="width:${e.v}%"></i><u style="left:${tg}%"></u></span><small>${k === 'others' ? `${otherFaiths(me).map(x => REL_NAME[x]).join(', ')}, ${r0(otherShare(me) * 100)}% of the people; ` : ''}${Math.abs(tg - e.v) < 1.5 ? 'steady' : (tg > e.v ? 'rising to ' : 'falling to ') + r0(tg)}. ${estEffects(k).filter(x => noZero(x[0]) && !/ 0% /.test(x[0])).map(x => `<em class="${x[1] < -.004 ? 'bad' : x[1] > .004 ? 'good' : ''}">${x[0]}</em>`).join(', ')}</small></div>
  <div class="k-whys">${why.map(x => `<span>${esc(x[0])} <b class="${x[1] < 0 ? 'bad' : 'good'}">${sgn(x[1])}</b></span>`).join('') || '<span class="dim">Nothing has moved them yet.</span>'}</div>
  <div class="k-word"><span class="dim">We pay</span>${EST_PAY.map((n, i) => `<button class="${e.pay === i ? 'on' : ''}" onclick="A.estPay('${k}',${i})" data-tip="${esc(i ? `<b>${n} payment</b><br>${r0(EST_PAYC[i] * u)} gold a season, +${EST_PAYT[i]} to where their favour is heading.` : '<b>No payment</b>')}">${i ? `${n.toLowerCase()}, ${r0(EST_PAYC[i] * u)}` : 'nothing'}</button>`).join('')}</div>${k === 'others' ? `<div class="k-word"><span class="dim">The law</span>${Object.keys(LAW).map(x => `<button class="${x === L ? 'on' : ''}" onclick="G.estLaw='${x}';A.court();refresh()" data-tip="${esc(`<b>${LAW[x][0]}</b><br>${LAW[x][1]}`)}">${LAW[x][0].toLowerCase()}</button>`).join('')}</div>` : ''}</section>`;
}
function estScreen() {
  const l = estList(G.player), n = l.length > 4 ? 3 : 2; return `<div class="l"><h2>Estates</h2><div class="scroll k-ests">${l.slice(0, n).map(estBlock).join('')}</div></div><div class="r"><h2>&nbsp;</h2><div class="scroll k-ests">${l.slice(n).map(estBlock).join('')}</div></div>`;
}
// ---------- those who live by his bread ----------
const noZero = t => !/^[+−]0(\.0)?(?![.\d])/.test(t); // what does nothing is not shown
const effShort = x => effTxt(x).filter(noZero).map(t => t.replace(' a year', '').replace(' at court', '')).map(t => `<em class="${t[0] === '−' ? 'bad' : 'good'}">${t}</em>`).join(', ');
function whoComes(f) { // which building of the capital draws whom, in the words of this people
  const by = {}; for (const k in rolesOf(f)) { const R = rolesOf(f)[k], b = R[4]; if (b) (by[b] = by[b] || []).push(R[1]); }
  return Object.keys(by).slice(0, 3).map(b => `${bName(b, 1, FACTIONS[f][2])}: ${by[b].slice(0, 2).join(', ')}.`).join(' ');
}
function patScreen() {
  const me = G.player, c = cultOf(me), n = cultSlots(me), tg = cultTarget(me), why = majWhy(), g = F(me).gold, abroad = neighborsOf(me).filter(o => !GREAT[o]).concat(allies(me)).filter((o, i, a) => a.indexOf(o) === i).flatMap(o => cultOf(o).pro.map(x => [o, x])).filter(x => x[1].ck === cultKey(me)).sort((a, b) => b[1].skill - a[1].skill).slice(0, 5), loy = cultLoy(me), cult = ` data-tip="${esc(tipTable('Culture ' + r0(c.v), cultParts(me), r0(tg), 'It moves slowly, year by year.'))}"`;
  const pro = x => { const R = roleOf(x), j = joyWord(x), tip = esc(`<b>${R[0]}</b>, ${R[1]}<br>${R[2]}<br>${TEMPER[x.tm][0]}: ${TEMPER[x.tm][1]}`); return `<div class="k-pro"><span class="k-min" data-tip="${tip}"><img src="${pPort(x)}" alt=""></span><div><span class="t">${esc(x.n)}</span><small data-tip="${tip}">${R[1]}, mastery ${x.skill}, <em class="${j[1]}">${j[0]}</em></small><b>${effShort(x)}</b><span class="k-loy" data-tip="${esc(`Working on ${R[5]}: ${r0(Math.min(100, x.prog / 60 * 100))}%`)}"><i style="width:${Math.min(100, x.prog / 60 * 100)}%"></i></span></div><div class="do"><button class="act" ${g < 40 ? 'disabled' : ''} onclick="A.proGift('${x.id}')">Gift 40</button><button onclick="A.proGo('${x.id}')">Send away</button></div></div>`; };
  return `<div class="l"><h2>Protégés <small class="dim" style="font:500 2.1rem var(--text)">${c.pro.length > n ? `${c.pro.length}, with places for ${n}` : `${c.pro.length} of ${n} places`}</small></h2><div class="scroll" style="height:57rem;margin-right:-1.2rem;padding-right:1.2rem">${c.pro.map(pro).join('')}${c.pro.length < n ? `<div class="k-pro vac"><span class="k-min"></span><div><span class="t">An empty cushion</span><small>${arrivalAny(me) ? `Someone may come: ${r0((1 - Math.pow(1 - arrivalChance(me), 4)) * 100)}% within a year. ` : ''}${whoComes(me)}</small></div></div>` : ''}</div></div>
  <div class="r"><h2>Culture of the realm</h2><div class="scroll" style="height:57rem;margin-right:-1.2rem;padding-right:1.2rem">${kLed(`Culture, ${Math.abs(tg - c.v) < 1.5 ? 'steady' : (tg > c.v ? 'rising to ' : 'falling to ') + r0(tg)}`, r0(c.v), 'good', cult)}${[['Prestige a year', cultPres(me)], ['Loyalty at court', loy], ['Knowledge a season', cultKnow(me)]].filter(x => Math.abs(x[1]) >= .05).map(x => kLed(x[0], sgn(x[1], 1).replace('.0', ''), x[1] < 0 ? 'bad' : 'good')).join('')}<button class="act" style="font-size:2.9rem;margin:1.6rem 0 ${why ? '0' : '2.4rem'}" ${why ? 'disabled' : ''} onclick="A.majlis()">Call ${majName(me)[1]}…</button>${why ? `<p class="dim tell" style="font-size:2rem;margin:.4rem 0 1.4rem">${why}.</p>` : ''}
  ${abroad.length ? `<h3 class="t">Known at other courts</h3>${abroad.map(([o, x]) => `<div class="k-led"><span>${esc(x.n)}, ${esc(landName(o))}, ${roleOf(x)[1]} ${x.skill}</span><i></i><button class="act" ${g < poachCost(x) || c.pro.length >= n ? 'disabled' : ''} onclick="A.poach('${o}','${x.id}')" data-tip="His patron will not like it.${c.pro.length >= n ? ' Every cushion of ours is taken.' : ''}">Tempt, ${poachCost(x)}: ${r0(poachChance(o) * 100)}%</button></div>`).join('')}` : ''}
  ${c.works.length ? `<h3 class="t">Works that remain</h3>${c.works.slice().reverse().map(w => kLed(`${esc(w.n[0].toUpperCase() + w.n.slice(1))}, ${esc(w.by)}, ${w.y}`, w.t, 'good')).join('')}` : ''}</div></div>`;
}
A.court = tab => {
  const fresh = !courtOpen(), turn = (tab && tab !== CV.tab) || fresh; if (tab) CV.tab = tab; if (turn) CV.pg = null;
  const pro = cultOf(G.player).pro.slice().sort((a, b) => b.skill - a.skill)[0], tr = treasurer(); let say, by;
  const html = CV.tab === 'est' ? estScreen() : CV.tab === 'pat' ? patScreen() : menScreen(), c = G.chars[CV.who];
  if (CV.tab === 'men') { say = c ? manSays(c) : 'The court is empty.'; by = c ? esc(c.n) : ''; } else if (CV.tab === 'est') { say = `Each of them holds one end of the carpet you sit on, my ${lordOf()}.`; by = tr ? esc(tr.n) : 'an old scribe'; } else { say = pro ? `Feed a poet, my ${lordOf()}, and your name will eat for a hundred years.` : 'A court without a song is only a guardroom.'; by = pro ? esc(pro.n) : tr ? esc(tr.n) : 'an old scribe'; }
  big('court', `${HALL}${kFrame('court')}${kTabs(CTABS, CV.tab, 'A.court')}<div class="k-book">${html}</div>${albumSay(say, by)}`, fresh);
};
