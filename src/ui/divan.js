'use strict';
// ===================== THE DIVAN: the hall where the people of the realm sit; each of them opens what he answers for =====================
const moodOf = v => v < 20 ? 'Seething' : v < 35 ? 'Discontented' : v < 50 ? 'Patient' : v < 70 ? 'Content' : 'Devoted', moodCls = v => v < 40 ? 'bad' : 'good';
const DTABS = [['divan', 'The divan'], ['fin', 'Treasury'], ['prov', 'Provinces'], ['est', 'Estates'], ['off', 'Offices']];
A.dtab = k => k === 'est' ? A.court('est') : A.realm(k, k === 'prov' ? '' : null);
const treasurer = () => charsOf(G.player).filter(c => c.role !== 'ruler' && c.id !== F(G.player).heir && age(c) >= 16).sort((a, b) => cst(b, 'adm') - cst(a, 'adm'))[0] || [heirOf()].filter(c => c && age(c) >= 16)[0]; // the best steward keeps the book; the heir has a seat of his own and takes the pen only when there is no one else
const topGeneral = () => armiesOf(G.player).filter(a => a.gen && G.chars[a.gen]).sort((a, b) => aStr(b) - aStr(a)).map(a => G.chars[a.gen])[0];
const heirOf = () => { const h = G.chars[F(G.player).heir]; return h && h.alive ? h : null; };
function emptyOffices() { // [what stands empty, its deed]; the towns without a governor are counted apart (ungoverned)
  const me = G.player, l = armiesOf(me).filter(a => !a.join && !(a.gen && G.chars[a.gen])).map(a => ['army', a]); if (!heirOf()) l.unshift(['heir']); return l;
}
function divanPeople() {
  const me = G.player, n = income(me).net, tr = treasurer(), gen = topGeneral(), h = heirOf(), pro = cultOf(me).pro.slice().sort((a, b) => b.skill - a.skill)[0], emp = emptyOffices().length, bare = ungoverned().length, wait = G.pend.length + G.reports.length, est = (k, seat) => { const e = estAll()[k]; return { k: seat, t: estName(me, k).replace(/^The [A-Z]/, x => x.toLowerCase().replace('t', 'T')), n: `favour ${r0(e.v)}`, s: moodOf(e.v).toLowerCase(), c: moodCls(e.v), go: `CV.est='${k}';A.court('est')`, w: Math.abs(e.v - 50) }; };
  const L = [
    { k: 'khan', t: `The ${lordOf()}’s seat`, n: bare ? `${bare > 9 ? bare : numWord(bare)} town${bare === 1 ? '' : 's'} without a governor` : 'offices of the realm', s: emp ? postsEmpty(emp).toLowerCase() : bare ? '' : 'every office is filled', c: emp ? 'bad' : 'good', go: "A.realm('off')", on: 1 },
    { k: 'ledger', t: 'The ledger', n: tr ? esc(tr.n) + ', treasurer' : 'no one keeps the book', s: `${sgn(n)} every season`, c: n < 0 ? 'bad' : 'good', go: "A.realm('fin')", on: 1 },
    est('bazaar', 'bazaar'), est('ulema', 'ulema'), est('nobles', 'bek'),
    { k: 'poet', t: 'Protégés', n: pro ? esc(pro.n) : 'an empty cushion', s: pro ? joyWord(pro)[0] : 'no one lives by our bread', c: pro ? joyWord(pro)[1] : '', go: "A.court('pat')", w: pro ? Math.abs(pro.joy - 50) * .6 : 0 },
    { k: 'general', t: 'The army', n: gen ? esc(gen.n) + ', general' : armiesOf(me).length ? 'no general leads our men' : 'we have no army', s: gen ? (gen.fam ? 'of our own house' : gen.loy < 35 ? 'his loyalty is failing' : gen.loy >= 60 ? 'loyal' : 'serves for his pay') : '', c: gen && !gen.fam && gen.loy < 35 ? 'bad' : gen ? 'good' : armiesOf(me).length ? 'bad' : '', go: gen ? `A.char('${gen.id}','court')` : 'A.showArmies()', w: gen && !gen.fam && gen.loy < 35 ? 40 : 0 },
    { k: 'heir', t: 'The heir', n: h ? esc(h.n) : 'no one is named', s: h ? (age(h) < 16 ? `${age(h)} years old` : '') : 'the seat is empty', c: h ? '' : 'bad', go: h ? `A.char('${h.id}','court')` : "A.court('men')", w: h ? 0 : 45 },
    { k: 'petition', t: 'A petition', n: wait ? `${numWord(wait)} matter${wait === 1 ? '' : 's'} to hear` : 'no one asks for a hearing', s: wait ? 'waits for your word' : '', c: wait ? 'bad' : '', go: wait ? 'A.mb(0)' : '', w: wait ? 60 : 0 }];
  const loud = L.filter(x => !x.on && x.w).sort((a, b) => b.w - a.w).slice(0, 2); for (const x of loud) x.on = 1; return L; // never more than four names over the heads at once
}
const quoted = t => `“${t}”`;
// in the first years many courts have no grown man but the ruler. Of debt, an empty chest, revolt and siege somebody must speak all the same: then the scribe reads it out, and he has no face to show
const SCRIBE = { n: 'the scribe', scribe: 1 }, READ = ['siege', 'debt', 'bare', 'tax', 'low', 'war'];
// what weighs most on the realm now, and who says it: [key, who, words]. The first that has not been heard in the last two seasons is spoken
function counsel() {
  const me = G.player, fs = F(me), L = lordOf(), n = income(me).net, ps = provsOf(me), tr = treasurer(), led = topGeneral(), gen = led && led.role !== 'ruler' ? led : null, any = charsOf(me).filter(c => c.role !== 'ruler' && age(c) >= 16), wise = any.slice().sort((a, b) => cst(b, 'cun') - cst(a, 'cun'))[0], nm = p => esc(W.P[p].name), out = [], add = (k, c, t) => out.push([k, c || tr || (READ.includes(k) ? SCRIBE : null), t]);
  const sg = ps.find(p => G.prov[p].siege), low = risings()[0], tax = low != null ? orderParts(low).find(x => /taxes/.test(x[0]) && x[1] < -3) : null, dis = any.filter(c => !c.fam && c.loy < 30).sort((a, b) => a.loy - b.loy)[0], idle = idleTowns()[0], bare = armiesOf(me).find(a => !a.join && !a.gen), gov = ungoverned()[0], e = estAll(), sour = estList(me).filter(k => e[k].v < 35).sort((a, b) => e[a].v - e[b].v)[0];
  if (sg != null) add('siege', gen, `${nm(sg)} is shut in, my ${L}. Hunger opens gates that guns cannot.`);
  const owed = r0(-fs.gold), war = enemiesOf(me).length, still = !war && sg == null && !dangers().length; // an empty chest is spoken of as it is, not as a thing to come; below 150 of debt the soldiers go home (turn.js)
  if (fs.gold < 1 && (n < 0 || owed > 0)) add('debt', tr, `The chest is empty${owed > 0 ? ` and we owe ${bigNum(owed)} gold` : ''}, my ${L}. ${fs.gold + n < -150 && armiesOf(me).length ? 'Unpaid soldiers will go home.' : n < 0 ? 'Every season takes more than it brings.' : n >= 1 && owed > 0 ? (k => k > 1 ? `In ${numWord(k)} seasons we may be clear of it.` : 'This season may clear it.')(Math.ceil(-fs.gold / n)) : 'It fills slowly.'}`);
  else if (n < 0 && fs.gold < -n * 4) add('bare', tr, `We spend more than we gather, my ${L}. Within the year the chest will be bare.`);
  if (tax) add('tax', tr, `${nm(low)} can bear no more this year, my ${L}. Ease the tax, or send soldiers.`); else if (low != null) add('low', wise, `${nm(low)} mutters in the evenings, my ${L}. A good governor would hear it sooner.`);
  const teller = dis && [wise, tr, ...any].find(c => c && c !== dis); if (teller) add('dis', teller, `Watch ${esc(dis.n)}, my ${L}. He has stopped asking for favours.`);
  if (!heirOf()) add('heir', wise, `Men ask who will sit here after you, my ${L}. I have no answer for them.`);
  if (sour) add('sour', tr, { ulema: `The men of God preach with one eye on this house, my ${L}.`, bazaar: `The bazaar counts its losses aloud, my ${L}. It wants us to hear.`, crafts: `The guilds work slowly, my ${L}, and they do it on purpose.`, nobles: `The nobles ride past our gate and do not dismount, my ${L}.`, others: `They pray otherwise, my ${L}, but they pay as others do. Let them live.` }[sour]);
  if (!fs.res) add('res', wise, `The scribes sit idle and the lamp still burns, my ${L}. Give them something to learn.`);
  if (bare) add('gen', gen || wise, `An army without a general is a crowd, my ${L}.`);
  if (gov != null) add('gov', tr, `${nm(gov)} has no governor, my ${L}. Its stewards are growing fat.`);
  if (idle != null) add('idle', tr, `The masons of ${nm(idle)} ask for work, my ${L}.`);
  if (war) { add('war', gen, `War eats first and asks the price afterwards, my ${L}.`); add('war2', tr, `Every caravan asks me whether the road is safe, my ${L}. I do not know what to tell them.`); }
  if (n <= -.5 && fs.gold >= -n * 4) add('less', tr, `We spend more than we gather, my ${L}. The chest bears it for now.`);
  if (still && n >= 0 && fs.gold >= 0) add('calm', tr, `The roads are quiet and the book is balanced, my ${L}. Use such a year well.`); if (still && !G.pend.length && !G.reports.length) add('calm2', wise, `No one has come to complain today, my ${L}. That is news too.`); if (still && n >= 0 && fs.gold >= 0 && !armiesOf(me).some(hungryArmy)) add('calm3', tr, `Bread is cheap and the wells are full, my ${L}.`);
  const l = out.filter(x => x[1]); if (!l.length) return null; const s = G.say || (G.say = { t: -1, k: '', was: [] }); // kept with the game: the same words all season, and none of them three seasons running
  if (s.t !== G.turn || !l.some(x => x[0] === s.k)) { if (s.t !== G.turn) s.was = s.was.concat(s.k).slice(-2); s.t = G.turn; s.k = (l.find(x => !s.was.includes(x[0])) || l[0])[0]; }
  return l.find(x => x[0] === s.k);
}
function divanScreen(fresh) {
  const c = counsel(); // the ruler never speaks here: he would call himself my khan
  const hall = hallOf(G.player); big('realm', `<div class="k-cover"><div class="k-scene" style="background-image:${hall.pic}"></div></div><div class="k-shade" style="background:linear-gradient(#0b0603d8 0,#0b060366 15%,#0b060300 28%,#0b060300 74%,#0b0603e0 96%)"></div>
  <div class="k-cover">${divanPeople().map(x => { const s = hall.seats[x.k], hd = hall.head[x.k]; return `<button class="k-who sh ${x.on ? 'on' : ''}" data-who="${x.k}" style="left:${s[0] / 1.6}%;top:${s[1] / .9}%;height:${s[2] / .9}%;width:${s[3] / 1.6}%" onclick="${x.go}"><span ${hd ? `style="left:${(hd[0] - s[0]) / s[3] * 100 + 50}%"` : ''}><i class="t">${esc(x.t)}</i><small>${x.n}</small>${x.s ? `<b class="${x.c}">${x.s}</b>` : ''}</span></button>`; }).join('')}</div>
  ${kFrame('realm')}${kTabs(DTABS, 'divan', 'A.dtab')}${c && c[1].scribe ? `<div class="k-say t sh" style="left:4rem">${quoted(c[2])}<small>${c[1].n}</small></div>` : c ? `<button class="k-min sayer hit" style="position:absolute;left:4rem;bottom:2.6rem;width:8rem" onclick="A.char('${c[1].id}','court')" data-tipf="char:${c[1].id}" aria-label="${esc(c[1].n)}"><img src="${portrait(c[1])}" alt=""></button><div class="k-say t sh" style="left:14rem">${quoted(c[2])}<small>${esc(c[1].n)}${c[1] === treasurer() ? ', treasurer' : ', ' + postOf(c[1])}</small></div>` : ''}${kSeal()}`, fresh); seatNames();
}
// a name over a man at the edge of the hall is moved in, so that all of it is on the screen
function seatNames() { for (const e of document.querySelectorAll('.k-who>span')) { e.style.marginLeft = ''; const r = e.getBoundingClientRect(), u = parseFloat(document.documentElement.style.fontSize), d = r.left < u ? u - r.left : Math.min(0, innerWidth - 5 * u - r.right); if (d) e.style.marginLeft = d + 'px'; }
  // where two names that always stand would touch, they part: each half the way, as far as the screen lets it; the name over the ruler stays above his seat and the other goes aside alone. Between two names a gap of 1.6 rem
  const on = [...document.querySelectorAll('.k-who.on>span')], u = parseFloat(document.documentElement.style.fontSize), pad = 1.6 * u, box = e => { const r = e.getBoundingClientRect(); return [r.left + pad, r.top, r.right - pad, r.bottom]; }, mv = (e, d) => { const r = e.getBoundingClientRect(), x = Math.max(u - r.left, Math.min(innerWidth - 5 * u - r.right, d)); e.style.marginLeft = (parseFloat(e.style.marginLeft) || 0) + x + 'px'; return x; };
  for (let k = 0; k < 3; k++) for (let i = 0; i < on.length; i++) for (let j = i + 1; j < on.length; j++) { let [a, b] = [on[i], on[j]], A = box(a), B = box(b); if (A[1] >= B[3] || B[1] >= A[3]) continue; if (A[0] + A[2] > B[0] + B[2]) { [a, b] = [b, a]; [A, B] = [B, A]; } const o = A[2] + 1.6 * u - B[0], K = e => e.parentNode.dataset.who === 'khan'; if (o > 0) { if (K(a)) mv(b, o); else if (K(b)) mv(a, -o); else { const d = -mv(a, -o / 2); mv(b, o - d); } } }
}
window.addEventListener('resize', () => { if (document.querySelector('.k-who')) seatNames(); });
// while a man is pointed at, the standing words of a neighbour give way if the two would touch
function seatClear() {
  const box = e => e.querySelector('span').getBoundingClientRect(), all = [...document.querySelectorAll('.k-who')], h = all.find(e => e.matches(':hover')) || all.find(e => e.matches(':focus-visible')), r = h && box(h);
  for (const e of all) { const b = r && e !== h && box(e); e.classList.toggle('hush', !!b && b.left < r.right + 6 && b.right > r.left - 6 && b.top < r.bottom + 4 && b.bottom > r.top - 4); }
}
for (const k of ['mouseover', 'focusin']) document.addEventListener(k, e => { if (document.querySelector('.k-who')) seatClear(); });
// ---------- the offices: who holds what, and what stands empty ----------
const big1 = v => typeof v === 'number' || /^\d+$/.test(v) ? (+v < 0 ? '−' : '') + bigNum(+v) : v;
function officesScreen(fresh) {
  const me = G.player, h = heirOf(), as = armiesOf(me).filter(a => !a.join), ps = provsOf(me).filter(p => !inBey(p)), beys = beysOf(me), need = rankNeeds(me), can = need && canRaise(me), load = adminLoad(me), cap = adminCap(me);
  const row = (l, c, go, none) => `<div class="k-led k-post"><span>${l}</span><i></i><button ${c ? `data-tipf="char:${c.id}"` : 'class="bad"'} onclick="${c ? `A.char('${c.id}','court')` : go}">${c ? esc(c.n) : none || 'empty'}</button></div>`;
  big('realm', `${HALL}${kFrame('realm')}${kTabs(DTABS, 'off', 'A.dtab')}<div class="k-book"><div class="l"><h2>Offices</h2><div class="scroll" style="height:56rem">${row('The heir', h, "A.court('men')", 'no one is named')}${as.map(a => row(`The army ${a.city != null ? 'in' : 'near'} ${esc(W.P[a.p].name)}`, a.gen && G.chars[a.gen], `A.selArmy('${a.id}')`)).join('')}${beys.map(b => row(`Beylerbeylik of ${esc(b.n)}`, b.gov && G.chars[b.gov], `RV.bey='${b.id}';RV.sel=null;A.realm('prov')`)).join('')}${ps.slice().sort((a, b) => !!govOf(a) - !!govOf(b)).map(p => row(`Governor of ${esc(W.P[p].name)}`, govOf(p), `RV.sel=${p};RV.bey=null;A.realm('prov')`)).join('')}</div></div>
  <div class="r"><h2>${esc(rankName(me))}</h2>${kLed('The divan carries', `${load.toFixed(1).replace('.0', '')} of ${cap}`, load > cap ? 'bad' : '', ` data-tip="${esc(DIVAN_TIP(cap))}"`)}${kLed('Places at court', `${charsOf(me).filter(c => !c.fam && c.role !== 'ruler').length} of ${courtCap(me)}`, '', ` data-tip="${courtCapTip(me)}"`)}${need ? `<h3 class="t">The rank of ${rankNames(me)[rankOf(me) + 1][0]}</h3>${need.map(x => kLed(x[0].replace("'", '’'), `${big1(x[1])}${x[2] !== '' ? ' of ' + big1(x[2]) : ''}`, x[3] ? 'good' : 'bad')).join('')}<button class="act" style="font-size:2.9rem;margin-top:1.8rem" onclick="A.rank()">${can ? 'Take the rank' : 'What it gives and costs'}</button>` : ''}</div></div>${kSeal()}`, fresh);
}
const DIVAN_TIP = cap => `<b>What the divan can govern</b><br>Every province ruled directly weighs 1, every mahal under a beylerbey ${BEY_LOAD}. Beyond ${cap} order falls everywhere and works take longer. The palace, the ruler's Stewardship, Divan and Naibs, a higher rank and beylerbeyliks all help.`;
