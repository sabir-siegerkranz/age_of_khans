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
  return `<article class="deed ${s || ''}"><header><h4>${esc(q[1])}</h4>${s === 'done' ? '<em>Done</em>' : s === 'fail' ? '<em>Missed</em>' : q[6] ? `<em class="${left < 4 ? 'soon' : ''}">by ${q[6]}</em>` : ''}</header><p>${esc(['sh', 'su'].includes((W.P[F(G.player).cap] || {}).rel) ? q[2] : q[2].replace('the khutba and the coin', 'the seal and the coin'))}</p>${s === 'fail' ? `<p class="miss">${esc(deedWhy(q[0]))}</p>` : ''}${L.length ? `<ul>${L.map(x => `<li class="${x[1] ? 'ok' : ''}"><i>${x[1] ? '✓' : ''}</i><span>${esc(x[0])}</span>${x[3] ? `<u><s style="width:${clamp(x[2] / x[3] * 100, 0, 100)}%"></s></u><b>${x[2]} of ${x[3]}</b>` : ''}</li>`).join('')}</ul>` : ''}${s === 'fail' ? '' : `<footer>${s ? 'It brought' : 'It will bring'} ${esc(deedPrize(q[4]) || 'glory')}</footer>`}</article>`;
}
function deedsHtml() {
  const q = questsFor(G.player), st = F(G.player).q, open = q.filter(x => !st[x[0]] && !(x[5] && G.year < x[5])), done = q.filter(x => st[x[0]] === 'done'), fail = q.filter(x => st[x[0]] === 'fail'), part = (t, a) => a.length ? `<h3>${t}</h3><div class="deeds">${a.map(deedCard).join('')}</div>` : '';
  return part('Still to be done', open) + part('Done', done) + part('The hour has passed', fail);
}
function annalsHtml() {
  const my = fname(G.player), Y = new Map(); for (const l of G.log.filter(l => l.c === 'hist' || l.c === 'war').slice(-200).reverse()) { const y = 1748 + (l.t >> 2); if (!Y.has(y)) Y.set(y, []); Y.get(y).push(l); }
  return Y.size ? `<div class="ann">${[...Y].map(([y, a]) => `<section><b>${y}</b><div>${a.map(l => `<p class="${l.c === 'war' ? 'w' : ''}${l.m.includes(my) ? ' my' : ''}">${esc(l.m)}</p>`).join('')}</div></section>`).join('')}</div>` : '<p class="dim">Nothing worth the scribe\'s ink has happened yet.</p>';
}
function powersHtml() {
  const me = G.player, a = Object.keys(G.fac).filter(f => alive(f) && f !== 'ind').map(f => [f, score(f)]).sort((x, y) => y[1] - x[1]), top = Math.max(1, a[0][1]);
  return `<table class="pow"><tr><th></th><th></th><th>Realm</th><th>Weight in the world</th><th></th><th>Provinces</th><th>Vassals</th></tr>${a.map(([f, s], i) => `<tr class="${f === me ? 'me' : 'click'}" ${f === me ? '' : `onclick="A.diplo('${f}')"`}><td>${i + 1}</td><td><img src="${flagURL(f)}" alt=""></td><td>${esc(fname(f))}</td><td class="wgt"><u style="width:${Math.max(1, s / top * 100)}%"></u></td><td><b>${s}</b></td><td>${nProv(f)}</td><td>${vassalsOf(f).length || ''}</td></tr>`).join('')}</table>`;
}
A.chron = tab => {
  const me = G.player, was = CH.tab, open = $('modal').style.display === 'flex' && modal.kind === 'chron'; CH.tab = tab || (open ? CH.tab : 'q'); const q = questsFor(me), dn = q.filter(x => F(me).q[x[0]] === 'done').length, al = Object.keys(G.fac).filter(f => alive(f) && f !== 'ind'), sc = score(me), place = al.sort((x, y) => score(y) - score(x)).indexOf(me) + 1;
  modal(`<div class="fhead"><div class="ftitle"><img src="${flagURL(me)}" alt=""><div><h2>The Chronicle</h2><div class="fsub">${esc(fname(me))}, ${G.year}</div></div></div>
  <div class="ftabs">${[['q', 'Deeds'], ['h', 'Annals'], ['s', 'Powers']].map(t => `<button class="${CH.tab === t[0] ? 'on' : ''}" onclick="A.chron('${t[0]}')">${t[1]}</button>`).join('')}</div>
  <div class="fgauge" data-tip="${esc('<b>Weight in the world</b><br>Prestige, 5 for a province, 10 for a vassal, 3 for a branch of knowledge, 15 for a deed done.')}"><span>Weight in the world <b>${sc}</b></span><span>Place among the powers <b>${place} of ${al.length}</b></span><span>Deeds done <b>${dn} of ${q.length}</b></span></div></div><div class="scroll chr">${CH.tab === 'q' ? deedsHtml() : CH.tab === 'h' ? annalsHtml() : powersHtml()}</div>`, [['Close', null]], { wide: 2, kind: 'chron', cls: 'firman', fresh: !open || was !== CH.tab });
};
