'use strict';
// ===================== THE CHRONICLE: deeds to be done, annals by year, the powers ranked =====================
const CH = { tab: 'q', sel: null, year: 0 }; // sel: the deed told of in the strip below, year: the year the annals are open at
// every condition of a deed as lines: [text, done, have, want]; the last two only where a count says more than yes or no
function deedLines(f, c) {
  const fs = F(f), L = [], yes = (t, k, v) => L.push([t, qCheck(f, { [k]: v })]), num = (t, have, want) => L.push([t, have >= want, Math.max(0, Math.floor(have)), want]);
  for (const k in c) {
    const v = c[k];
    if (k === 'own') for (const n of v) yes('Hold ' + W.P[pid(n)].name, 'own', [n]);
    else if (k === 'sub') for (const x of v) yes(landName(x) + (v.length > 1 ? ' obeys' : ' obeys us'), 'sub', [x]);
    else if (k === 'n') num('Provinces', nProv(f), v);
    else if (k === 'b') yes(bName(v[1], v[2], W.P[fs.cap] ? W.P[fs.cap].rel : 'sh') + (v[0] === '*' ? ' in any town' : ' at ' + W.P[pid(v[0])].name), k, v);
    else if (k === 'tech') yes('Learn ' + TECH[v].n, k, v);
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
    else yes(k === 'flag' && DEED_FLAG[v] || 'A deed of history', k, v);
  }
  return L;
}
const DEED_FLAG = { kalStay: 'Remain on the Volga when the others leave (1771)', gulistan: 'The Treaty of Gulistan is signed', shushaHeld: 'Hold Şuşa, unbowed, when the Shah dies', tiflisHeld: 'Hold Tiflis, unbowed, when the Shah dies' }; // turns of history, in words
function deedPrize(r) { // what a deed brings, word by word
  r = r || {}; const o = []; if (r.gold) o.push(r.gold + ' gold'); if (r.pres) o.push(r.pres + ' prestige'); if (r.know) o.push(r.know + ' knowledge'); if (r.order) o.push(r.order + ' order');
  if (r.trait) o.push('the name of ' + TRAITS[r.trait].n); if (r.unit) o.push(r.unit[1] + ' × ' + UNITS[r.unit[0]].n); return o.length ? o : ['glory'];
}
const deedText = q => ['sh', 'su'].includes((W.P[F(G.player).cap] || {}).rel) ? q[2] : q[2].replace('the khutba and the coin', 'the seal and the coin');
function deedPlace(q) { // the place on the map where the first condition still wanting is to be won; -1 if it is won elsewhere
  const me = G.player, seat = f => alive(f) ? F(f).cap : -1; for (const k in q[3]) {
    const v = q[3][k]; if (k === 'own') { for (const n of v) if (!qCheck(me, { own: [n] })) return pid(n); continue; } if (k === 'sub') { for (const f of v) if (!qCheck(me, { sub: [f] })) return seat(f); continue; }
    if (qCheck(me, { [k]: v })) continue; if (k === 'b' && v[0] !== '*') return pid(v[0]); if (/^(ally|tradeWith|dead)$/.test(k)) return seat(v); if (/^(winsVs|rel)$/.test(k)) return seat(v[0]);
  } return -1;
}
const CH_OK = '<svg viewBox="0 0 12 12"><path d="M2 6.5L5 9.5L10.5 2.5"/></svg>';
function deedCard(q) {
  const left = q[6] ? q[6] - G.year : 99;
  return `<button class="dd ${q[0] === CH.sel ? 'sel' : ''}" onclick="CH.sel='${q[0]}';A.chron()"><h5><span>${esc(q[1])}${q[6] ? `<em class="${left < 4 ? 'soon' : ''}">by ${q[6]}</em>` : ''}</span><i>${deedPrize(q[4]).map(esc).join(' · ')}</i></h5><ul>${deedLines(G.player, q[3]).map(x => `<li class="${x[1] ? 'ok' : ''}"><i>${x[1] ? CH_OK : ''}</i>${esc(x[0])}${x[3] ? `<u><s style="width:${clamp(x[2] / x[3] * 100, 0, 100)}%"></s></u><b>${x[2]} of ${x[3]}</b>` : ''}</li>`).join('')}</ul></button>`;
}
function deedsHtml() {
  const me = G.player, q = questsFor(me), st = F(me).q, open = q.filter(x => !st[x[0]] && !(x[5] && G.year < x[5])), done = q.filter(x => st[x[0]] === 'done'), fail = q.filter(x => st[x[0]] === 'fail');
  let s = open.concat(done, fail).find(x => x[0] === CH.sel); if (!s) { s = open[0] || done[0] || fail[0]; CH.sel = s ? s[0] : null; }
  const past = x => { const d = st[x[0]] === 'done'; return `<button class="ps ${d ? 'd' : 'f'} ${x[0] === CH.sel ? 'sel' : ''}" onclick="CH.sel='${x[0]}';A.chron()"><i>${d ? CH_OK : ''}</i><div><b>${esc(x[1])}</b><span class="${d ? '' : 'bad'}">${d ? 'It brought ' + esc(deedPrize(x[4]).join(', ')) : 'Missed. ' + esc(deedWhy(x[0]))}</span></div></button>`; };
  const L = s && !st[s[0]] ? deedLines(me, s[3]) : [], w = L.filter(x => !x[1]).length, at = L.length ? deedPlace(s) : -1;
  return `<div class="dl ${open.length ? '' : 'all'}">${open.length ? `<div class="op ${open.length > 10 ? 'many' : ''}"><h4>Still to be done<small>${open.length}</small></h4><div class="scroll g">${open.map(deedCard).join('')}</div></div>` : ''}
  <div class="scroll dpast"><h4>Done<small>${done.length}</small></h4>${done.map(past).join('') || '<p class="nil">Nothing yet.</p>'}${fail.length ? `<h4>The hour has passed<small>${fail.length}</small></h4>${fail.map(past).join('')}` : ''}</div></div>
  ${s ? `<div class="cans"><div><b>${esc(s[1])}</b><span>${st[s[0]] === 'done' ? 'Done' : st[s[0]] ? 'Missed' : w ? `${w} of ${L.length} still wanting` : 'All is ready'}</span></div><p>${esc(deedText(s))}</p>${at >= 0 ? `<button class="db" onclick="A.selProv(${at})">Show on the map</button>` : ''}</div>` : ''}`;
}
function annalsHtml() {
  const my = fname(G.player), Y = {}, war = {}; let y0 = G.year; for (const l of G.log) { const y = 1748 + (l.t >> 2); y0 = Math.min(y0, y); if (l.c === 'war') war[y] = (war[y] || 0) + 1; if (l.c === 'hist' || l.c === 'war') (Y[y] = Y[y] || []).push(l); }
  const ys = Array.from({ length: G.year - y0 + 1 }, (_, i) => y0 + i), top = Math.max(6, ...Object.values(war)); if (!ys.includes(CH.year)) CH.year = G.year; const at = Math.max(CH.year, Math.min(G.year, y0 + 2)), show = [at, at - 1, at - 2].filter(y => y >= y0);
  const line = l => `<p class="${l.c === 'war' ? 'w' : ''} ${l.m.includes(my) || /^(Our|We) | (our|us)\b/.test(l.m) ? 'm' : ''}">${esc(l.m.replace(/<[^>]*>/g, ''))}</p>`;
  const year = y => `<section class="scroll"><h4>${y}</h4>${[3, 2, 1, 0].map(s => { const a = (Y[y] || []).filter(l => (l.t & 3) === s).reverse(); return a.length ? `<div class="ssn"><i>${SEASONS[s]}</i><div>${a.map(line).join('')}</div></div>` : ''; }).join('') || '<p class="nil">Nothing worth the scribe\'s ink.</p>'}</section>`;
  return `<p class="lgy">Wars and battles, year by year</p><div class="yl">${ys.map(y => `<button class="${show.includes(y) ? 'on' : ''}" onclick="CH.year=${y};A.chron()" data-tip="${y}: ${war[y] || 'no'} ${war[y] === 1 ? 'line' : 'lines'} of war" aria-label="${y}"><u style="height:${(war[y] || 0) / top * 38}px"></u><b>${y % 5 && y !== at && ys.length > 14 ? '' : y}</b></button>`).join('')}</div><div class="yan">${show.map(year).join('')}</div>`;
}
function powersHtml(a) {
  const me = G.player, top = Math.max(1, a[0][1]), fs = F(me), n = nProv(me), v = vassalsOf(me).length, t = Object.keys(fs.tech).length, d = Object.values(fs.q).filter(x => x === 'done').length, sc = score(me), pl = (k, one, many) => `${k} ${k === 1 ? one : many || one + 's'}`;
  const parts = [[pl(n, 'province') + ', 5 each', n * 5], [pl(v, 'vassal') + ', 10 each', v * 10], [pl(t, 'branch', 'branches') + ' of knowledge, 3 each', t * 3], [pl(d, 'deed') + ' done, 15 each', d * 15]]; parts.unshift(['Prestige', sc - parts.reduce((x, y) => x + y[1], 0)]);
  return `<div class="pwd">${a.slice(0, 3).map(([f, s], i) => { const r = ruler(f); return `<button ${f === me ? 'disabled' : `onclick="A.diplo('${f}')"`}><div class="parch">${r ? `<img src="${portrait(r)}" alt="">` : ''}</div><b>${i + 1}. ${esc(fname(f))}</b><span>${s}</span></button>`; }).join('')}</div>
  <div class="wy"><h4>What our weight is made of<small>${sc}</small></h4>${parts.map(x => `<p>${x[0]}<b>${x[1]}</b></p>`).join('')}</div>
  <div class="scroll psc"><table class="pw"><tr><th></th><th>Realm</th><th colspan="2">Weight in the world</th><th>Provinces</th><th>Vassals</th></tr>${a.map(([f, s], i) => `<tr class="${f === me ? 'me' : 'go'}" ${f === me ? '' : `onclick="A.diplo('${f}')"`}><td>${i + 1}</td><td><img src="${flagURL(f)}" alt="">${esc(fname(f))}</td><td><s><i style="width:${Math.max(1, s / top * 100)}%"></i></s></td><td><b>${s}</b></td><td>${nProv(f)}</td><td>${vassalsOf(f).length || ''}</td></tr>`).join('')}</table></div>`;
}
A.chron = tab => {
  const me = G.player, was = CH.tab, open = $('modal').style.display === 'flex' && modal.kind === 'chron'; CH.tab = tab || (open ? CH.tab : 'q'); if (!open) CH.year = 0;
  const q = questsFor(me), dn = q.filter(x => F(me).q[x[0]] === 'done').length, a = Object.keys(G.fac).filter(f => alive(f) && f !== 'ind').map(f => [f, score(f)]).sort((x, y) => y[1] - x[1]), place = a.findIndex(x => x[0] === me) + 1, fresh = !open || was !== CH.tab;
  modal(`<div class="dbd"><b></b><b></b><b></b><b></b><u></u><u></u><u></u><u></u></div><div class="ctop"><div class="cttl"><img src="${flagURL(me)}" alt=""><h1>The Chronicle<small>${esc(fname(me))}, ${G.year}</small></h1></div><div class="cpic"></div></div><button class="dx" onclick="A.mb(0)" aria-label="Close">×</button>
  <div class="ctb"><div>${[['q', 'Deeds'], ['h', 'Annals'], ['s', 'Powers']].map(t => `<button class="db ${CH.tab === t[0] ? 'on' : ''}" onclick="A.chron('${t[0]}')">${t[1]}</button>`).join('')}</div><div class="cgs" data-tip="${esc('<b>Weight in the world</b><br>Prestige, 5 for a province, 10 for a vassal, 3 for a branch of knowledge, 15 for a deed done.')}"><span>Weight in the world <b>${score(me)}</b></span><span>Place among the powers <b>${place} of ${a.length}</b></span><span>Deeds done <b>${dn} of ${q.length}</b></span></div></div><div class="cbody">${CH.tab === 'q' ? deedsHtml() : CH.tab === 'h' ? annalsHtml() : powersHtml(a)}</div>`, [['Close', null]], { wide: 2, kind: 'chron', cls: 'dvor chrn', fresh });
  if (fresh && CH.tab === 's') { const m = document.querySelector('.pw .me'), sc = document.querySelector('.psc'); if (m) sc.scrollTop = Math.max(0, m.offsetTop - sc.clientHeight / 2); }
};
