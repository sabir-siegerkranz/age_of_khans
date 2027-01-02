'use strict';
// ===================== THE CHRONICLE: deeds to be done, annals by year, the powers ranked =====================
const CH = { tab: 'q' };
// every condition of a deed as lines: [text, done, have, want]; the last two only where a count says more than yes or no
function deedLines(f, c) {
  const fs = F(f), L = [], yes = (t, k, v) => L.push([t, qCheck(f, { [k]: v })]), num = (t, have, want) => L.push([t, have >= want, Math.max(0, Math.floor(have)), want]);
  for (const k in c) {
    const v = c[k];
    if (k === 'own') for (const n of v) yes('Hold ' + W.P[pid(n)].name, 'own', [n]);
    else if (k === 'sub') for (const x of v) yes('Bring ' + fname(x) + ' to obedience', 'sub', [x]);
    else if (k === 'n') num('Provinces', nProv(f), v);
    else if (k === 'b') yes(bName(v[1], v[2], W.P[fs.cap] ? W.P[fs.cap].rel : 'sh') + (v[0] === '*' ? ' in any town' : ' at ' + W.P[pid(v[0])].name), k, v);
    else if (k === 'tech') yes('Learn ' + TK(G.player, v).n, k, v);
    else if (k === 'techs') num('Branches of knowledge', Object.keys(fs.tech).length, v);
    else if (k === 'gold') num('Gold in the treasury', fs.gold, v);
    else if (k === 'income') num('Income a season', income(f).net, v);
    else if (k === 'vassals') num('Vassals', vassalsOf(f).length, v);
    else if (k === 'ally') yes(fname(v) + ' as ally or vassal', k, v);
    else if (k === 'indep') yes('Be no one\'s vassal', k, v);
    else if (k === 'year') yes('Reach the year ' + v, k, v);
    else if (k === 'wins') num('Victories', fs.st.wins, v);
    else if (k === 'winsVs') yes('Defeat ' + fname(v[0]) + ' in battle', k, v);
    else if (k === 'taken') num('Towns taken', fs.st.taken, v);
    else if (k === 'units') num('Units under arms', armiesOf(f).reduce((n, a) => n + a.units.length, 0), v);
    else if (k === 'trade') num('Trade partners', partners(f), v);
    else if (k === 'tradeWith') yes('Trade with ' + fname(v), k, v);
    else if (k === 'pres') num('Prestige', fs.pres, v);
    else if (k === 'rel') num('Friendship of ' + fname(v[0]), rel(f, v[0]), v[1]);
    else if (k === 'dead') yes(fname(v) + ' destroyed', k, v);
    else if (k === 'pop') num('Thousands of people in ' + W.P[pid(v[0])].name, owns(f, v[0]) ? G.prov[pid(v[0])].pop : 0, v[1]);
    else yes(k === 'flag' && v === 'kalStay' ? 'Remain on the Volga when the others leave (1771)' : 'A deed of history', k, v);
  }
  return L;
}
function deedPrize(r) {
  r = r || {}; const o = []; if (r.gold) o.push(r.gold + ' gold'); if (r.pres) o.push(r.pres + ' prestige'); if (r.know) o.push(r.know + ' knowledge'); if (r.order) o.push(r.order + ' order');
  if (r.trait) o.push('the name of ' + TRAITS[r.trait].n); if (r.unit) o.push(r.unit[1] + ' × ' + UNITS[r.unit[0]].n); return o.join(', ');
}
function deedCard(q) {
  const me = G.player, s = F(me).q[q[0]], left = q[6] ? q[6] - G.year : 99, L = s ? [] : deedLines(me, q[3]);
  return `<section class="k-deed ${s || ''}"><div class="k-row"><span class="t">${esc(q[1])}</span><b class="${s === 'done' ? 'good' : s === 'fail' || left < 4 ? 'bad' : ''}">${s === 'done' ? 'done' : s === 'fail' ? 'missed' : q[6] ? `by ${q[6]}` : ''}</b></div><p>${esc(['sh', 'su'].includes((W.P[F(G.player).cap] || {}).rel) ? q[2] : q[2].replace('the khutba and the coin', 'the seal and the coin'))}</p>${s === 'fail' ? `<p class="bad">${esc(deedWhy(q[0]))}</p>` : ''}${L.map(x => `<div class="k-row ${x[1] ? 'good' : ''}"><span>${x[1] ? '✓ ' : ''}${esc(x[0])}</span>${x[3] ? `<b>${bigNum(x[2])} of ${bigNum(x[3])}</b>` : ''}</div>`).join('')}${s === 'fail' ? '' : `<div class="dim">${s ? 'It brought' : 'It will bring'} ${esc(deedPrize(q[4]) || 'glory')}</div>`}</section>`;
}
// the deeds, and the powers, are dealt out over the pages of the book by their real height: nothing is cut and nothing has to be scrolled
function deedLeaves(d) {
  const L = document.querySelector('.k-chron .l .scroll'), R = document.querySelector('.k-chron .r .scroll'); if (!L || !R || !L.clientHeight) return;
  if (!d || !CH.pages) { const all = [...L.children, ...R.children], pages = [[]], room = () => (pages.length % 2 ? L : R).clientHeight - 26; let used = 0; CH.pages = pages;
    const tall = e => { const c = getComputedStyle(e); return e.getBoundingClientRect().height / uiK() + parseFloat(c.marginTop) + parseFloat(c.marginBottom); }, H = all.map(tall);
    all.forEach((e, i) => { const need = H[i] + (e.tagName === 'H3' && H[i + 1] || 0); if (used && used + need > room()) { pages.push([]); used = 0; } pages[pages.length - 1].push(e); used += H[i]; }); CH.leaf = CH.leaf || 0; }
  const n = Math.ceil(CH.pages.length / 2); CH.leaf = clamp((CH.leaf || 0) + (d || 0), 0, n - 1); L.replaceChildren(...CH.pages[CH.leaf * 2]); R.replaceChildren(...(CH.pages[CH.leaf * 2 + 1] || [])); L.scrollTop = R.scrollTop = 0;
  const h = document.querySelector('.k-chron .l h2'); h.classList.add('k-row'); h.innerHTML = `${CH.tab === 'q' ? 'The Chronicle' : 'The Powers'}${leaves(CH.leaf, n, 'deedLeaves')}`;
}
const uiK = () => { const e = $('mbox'), w = e && e.offsetWidth; return w ? e.getBoundingClientRect().width / w : 1; }; // the window may be drawn larger than it is laid out
A.chwheel = e => { if (CH.tab === 'h' || !CH.pages || Math.abs(e.deltaY) < 4) return; e.preventDefault(); const now = performance.now(); if (now - (CH.wt || 0) < 220) return; CH.wt = now; deedLeaves(e.deltaY > 0 ? 1 : -1); };
function deedsHtml() {
  const q = questsFor(G.player), st = F(G.player).q, open = q.filter(x => !st[x[0]] && !(x[5] && G.year < x[5])), done = q.filter(x => st[x[0]] === 'done'), fail = q.filter(x => st[x[0]] === 'fail'), part = (t, a) => a.length ? `<h3 class="t">${t}</h3>${a.map(deedCard).join('')}` : '';
  const h = Math.ceil(open.length / 2); return [part('Still to be done', open.slice(0, h)), open.slice(h).map(deedCard).join('') + part('Done', done) + part('The hour has passed', fail)];
}
// how the book begins, in the spring of 1748: what the scribe knew then and nothing of what came after. The other realms have their STORY from the choice of a realm
const OPENING = {
  kar: 'Nadir Shah is not yet a year dead and his empire is carrion. Panah Ali of the Javanshir has gathered the tribes of Karabakh and declared himself khan, but he has no capital worth the name.',
  qub: 'Quba is a small khanate in the foothills, but its heir Fatali is the cleverest prince in the Caucasus.',
  shk: 'Haji Chalabi rose against Nadir himself and lived. Now the kings of Georgia and every neighbouring khan mean to finish what the Shah could not. Sheki has silk, mountains at its back, and the swords of Jar.',
  shr: 'Shirvan is the richest land between the mountains and the Kura, and therefore everybody\'s prey. Two cities named Shamakhi, two rival houses, and Quba and Sheki already sharpening their knives.',
  gan: 'The Ziyadoghlu Qacars have held Ganja for two centuries. Georgia claims it, Karabakh covets it.',
  geo: 'Teimuraz holds Kartli, his son Erekle holds Kakheti. Lezgin raiders bleed the land every summer; the Ottomans hold the west.',
  qaj: 'The Qacars hold Astarabad and little else. But the tribe is fierce, Mazandaran is rich, and a boy named Ağa Məhəmməd is growing up at court.',
  eri: 'Erivan\'s citadel on the Zangi is the strongest in the land, and three empires want it. Georgian kings demand tribute, Ottoman pashas watch from Kars.',
  tal: 'A strip of rice fields and rainforest between the mountains and the Caspian. Gilan presses from the south, the Shah demands obedience.',
  urm: 'Fath-Ali Khan Afshar commands the best army in Azerbaijan and means to rule it all, from Tabriz to Shusha.' };
function openingHtml(first) { // the rock of Şuşa was built on about 1750, so Karabakh has no seat to name yet; everything here is the state of the first spring, so the page stays the same for the whole game; only the heir is named while it is still that spring
  const f = G.player, R = RULERS[f], c0 = G.chars[((G.reigns || [])[0] || {}).c], c = c0 && R && c0.n === R[0] ? c0 : null, ps = housesLands(f), h = first && F(f).heir && G.chars[F(f).heir];
  return `<div class="k-opening">${first ? '' : '<h3 class="t">Spring 1748</h3>'}${R ? `<div class="k-lord k-open">${kMin(portrait(c && first ? c : { id: 'menu_' + f, n: R[0], f, role: 'ruler', tr: R[5] || [], face: c && c.face, _age: 1748 - R[1] }))}<div><h2>${esc(R[0])}</h2><small class="dim">${esc(FACTIONS[f][5].replace(/^X[aə]n$/, 'Khan'))} of ${esc(landName(f))}, ${1748 - R[1]}</small></div></div>` : ''}<p>${esc(azText(OPENING[f] || STORY[f] || ''))}</p>
  ${f === 'kar' ? '' : kLed('The seat', esc(W.P[pid(FACTIONS[f][4])].name))}${kLed('Lands', `${ps.length} province${ps.length > 1 ? 's' : ''}`)}${kLed('People', bigNum(r0(ps.reduce((t, P) => t + P.pop0, 0)) * 1000))}${kLed('Faith', REL_NAME[FACTIONS[f][2]])}${h ? kLed('The heir', esc(h.n)) : ''}</div>`;
}
// our neighbours, the weightiest first: those at war with us, then the worst foes and the best friends; the page shows six at most, the rest stand in the list of realms
function aroundHtml(n) {
  const me = G.player, war = f => atWar(f, me) ? 1 : 0, nb = neighborsOf(me).filter(alive).sort((a, b) => war(b) - war(a) || Math.abs(rel(b, me)) - Math.abs(rel(a, me)) || fname(a).localeCompare(fname(b), 'az')), top = nb.slice(0, n), nat = natHtml(me);
  return `${nat ? `<h3 class="t">What is known of us</h3>${nat}` : ''}${top.length ? `<h3 class="t k-row">Who stands around us<button class="act k-small" id="nball" data-n="${nb.length}" onclick="A.diplo('${nb[0]}')">More</button></h3>${top.map(f => { const x = rel(f, me); return `<button class="k-realm" onclick="A.diplo('${f}')"><img src="${FLAGPNG[f] || flagURL(f)}" alt=""><span><b>${esc(fname(f))}</b></span><b class="${x < -20 || war(f) ? 'bad' : x > 20 ? 'good' : ''}">${sgn(x)}</b></button>`; }).join('')}<div class="k-word k-talk"><button class="act" onclick="A.diplo('${nb[0]}')">Open talks with ${esc(theRealm(nb[0]))}</button></div>` : ''}`;
}
// both pages of the annals end at one height. The weight of the realm stands as a sum at the foot of the page that has more room; neighbours who do not fit go, and what is left over is shared out between the parts of the shorter page
function annalsFit() {
  const B = document.querySelector('.k-ann'), L = B && B.querySelector('.l'), R = B && B.querySelector('.r'), foot = B && B.querySelector('.k-weigh'); if (!foot || !L.clientHeight) return;
  const rem = parseFloat(getComputedStyle(document.documentElement).fontSize), ls = L.querySelector('.scroll'), rs = R.querySelector('.scroll'), ROOM = 62 * rem; L.append(foot); let tall = foot.offsetHeight + 1.4 * rem; // outside a page it is hidden and has no height
  for (const m of B.querySelectorAll('.k-more')) m.remove(); for (const s of [ls, rs]) { s.style.height = 'auto'; s.style.maxHeight = 'none'; s.style.position = 'relative'; } // laid out anew, so what pageMarks cut before is undone
  const bottom = s => { const l = s.lastElementChild; return s.offsetTop + (l ? l.offsetTop + l.offsetHeight : 0); }, years = !!ls.querySelector('.k-years') && !ls.querySelector('.k-opening');
  let onL = years || bottom(ls) <= bottom(rs); const cut = () => { const l = rs.querySelectorAll('.k-realm'); if (l.length < 3) return false; l[l.length - 1].remove(); return true; }, lim = on => ROOM - (on ? tall : 0);
  if (ls.querySelector('.k-years') && bottom(onL ? ls : rs) + tall > ROOM) { foot.remove(); tall = 0; } // what happened is worth more than the sum: where years are told it stands only if there is room, and it is always under Deeds and Powers
  while (bottom(rs) > lim(!onL) && cut()); if (tall) (onL ? L : R).append(foot);
  for (const s of [ls, rs]) { let l; while (bottom(s) > lim(s === ls ? onL : !onL) && (l = s.querySelectorAll('.k-opening .k-led')).length) l[l.length - 1].remove(); s.style.maxHeight = (lim(s === ls ? onL : !onL) - s.offsetTop) / rem + 'rem'; }
  const all = $('nball'); if (all && rs.querySelectorAll('.k-realm').length >= +all.dataset.n) all.remove();
  const seen = s => Math.min(bottom(s), lim(s === ls ? onL : !onL)), lb = seen(ls) + (onL ? tall : 0), rb = seen(rs) + (onL ? 0 : tall), low = Math.max(lb, rb), sh = lb < rb ? ls : rs, over = low - Math.min(lb, rb), hs = [...sh.querySelectorAll('h3,.k-opening .k-led:first-of-type,.k-opening p,.k-talk')].filter(e => e !== sh.firstElementChild), own = tall > 0 && (sh === ls) === onL;
  const step = Math.min(over / (hs.length + (own ? 1 : 0) || 1), 3 * rem); for (const h of hs) h.style.marginTop = (parseFloat(getComputedStyle(h).marginTop) + step) / rem + 'rem';
  foot.style.marginTop = ((own ? over - step * hs.length : 0) / rem + 1.4).toFixed(2) + 'rem'; if (own) sh.style.maxHeight = (lim(true) - sh.offsetTop) / rem + 'rem';
  ls.scrollTop = CH.at || 0; CH.at = 0; pageMarks(); // the list of years stays where he had turned it
}
function annalsHtml() {
  const my = fname(G.player), Y = new Map(); for (const l of G.log.filter(l => l.c === 'hist' || l.c === 'war').slice(-200).reverse()) { const y = 1748 + (l.t >> 2); if (!Y.has(y)) Y.set(y, []); Y.get(y).push(l); }
  const line = l => `<p class="${['from ', 'defeated ', 'war on '].some(w => l.m.includes(w + my)) ? 'bad' : ''}">${l.m.includes(my) ? `<b>${esc(l.m)}</b>` : esc(l.m)}</p>`, ys = [...Y.keys()]; if (!ys.length) return [openingHtml(true), aroundHtml(6)]; if (!Y.has(CH.year) && CH.year !== 0) CH.year = ys[0]; // the year 0 is the first page
  // while the book is young its first page lies open under the years; later it is turned to like any other year
  const young = ys.length < 3; if (young && CH.year === 0) CH.year = ys[0]; const now = Y.get(CH.year) || [];
  return [`<div class="k-years">${ys.map(y => `<button class="k-row ${y === CH.year ? 'on' : ''}" onclick="A.cyear(${y})"><b>${y}</b><span class="dim">${Y.get(y).length} event${Y.get(y).length > 1 ? 's' : ''}</span></button>`).join('')}${young ? '' : `<button class="k-row ${CH.year === 0 ? 'on' : ''}" onclick="A.cyear(0)"><b>Spring 1748</b><span class="dim">how it began</span></button>`}</div>${young ? openingHtml() : ''}`, CH.year === 0 ? openingHtml() : `${now.map(line).join('')}${now.length < 9 ? aroundHtml(now.length < 4 ? 4 : 0) : ''}`];
}
function powersHtml() {
  const me = G.player, a = Object.keys(G.fac).filter(f => alive(f) && f !== 'ind').map(f => [f, score(f)]).sort((x, y) => y[1] - x[1]), top = Math.max(1, a[0][1]);
  const row = ([f, s], i) => `<button class="k-realm ${f === me ? 'on' : ''}" ${f === me ? '' : `onclick="A.diplo('${f}')"`}><b class="n">${i + 1}</b><img src="${FLAGPNG[f] || flagURL(f)}" alt=""><span><b>${esc(fname(f))}</b><small>${nProv(f)} province${nProv(f) === 1 ? '' : 's'}${vassalsOf(f).length ? `, ${vassalsOf(f).length} vassal${vassalsOf(f).length > 1 ? 's' : ''}` : ''}</small><u><i style="width:${Math.max(1, s / top * 100)}%"></i></u></span><b>${bigNum(s)}</b></button>`, L = a.map(row), h = Math.ceil(L.length / 2); return [L.slice(0, h).join(''), L.slice(h).join('')];
}
A.chron = tab => {
  const me = G.player, was = CH.tab, open = $('modal').style.display === 'flex' && modal.kind === 'chron'; CH.tab = tab || (open ? CH.tab : 'q'); const q = questsFor(me), dn = q.filter(x => F(me).q[x[0]] === 'done').length, al = Object.keys(G.fac).filter(f => alive(f) && f !== 'ind'), sc = score(me), place = al.sort((x, y) => score(y) - score(x)).indexOf(me) + 1;
  const [l, r] = CH.tab === 'q' ? deedsHtml() : CH.tab === 'h' ? annalsHtml() : powersHtml();
  const ann = CH.tab === 'h', first = ann && !/k-years/.test(l), rt = !ann || first || CH.year === 0 ? '' : CH.year, weigh = `<div class="k-weigh" data-tip="${esc('<b>Weight in the world</b><br>Prestige, 5 for a province, 10 for a vassal, 3 for a branch of knowledge, 15 for a deed done.')}">${kLed('Weight in the world', bigNum(sc))}${kLed('Place among the powers', `${place} of ${al.length}`)}${kLed('Deeds done', `${dn} of ${q.length}`)}</div>`;
  big('chron', `${HALL}${kFrame('chron')}${kTabs([['q', 'Deeds'], ['h', 'Annals'], ['s', 'Powers']], CH.tab, 'A.chron')}<div class="k-book k-chron${CH.tab === 'h' ? ' k-ann' : ''}" onwheel="A.chwheel(event)"><div class="l"><h2${first ? ' class="k-row"' : ''}>${{ q: 'The Chronicle', h: 'The Annals', s: 'The Powers' }[CH.tab]}${first ? '<span class="k-small">Spring 1748</span>' : ''}</h2><div class="scroll">${l}</div></div><div class="r">${ann ? (rt ? `<h2>${rt}</h2>` : '') : weigh}<div class="scroll">${r}</div></div>${ann ? weigh : ''}</div>${albumSay('I write what happened. What was meant, I leave to the poets.', 'the chronicler').replace('Close the album', 'Close the book')}`, !open || was !== CH.tab);
  if (CH.tab === 'h') annalsFit();
  if (CH.tab !== 'h') { if (!open || was !== CH.tab) CH.leaf = 0; CH.pages = null; deedLeaves(0); }
};
A.cyear = y => { const s = document.querySelector('.k-ann .l .scroll'); CH.at = s ? s.scrollTop : 0; CH.year = y; A.chron('h'); };
