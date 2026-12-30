'use strict';
// ===================== THE APPROVED LOOK: its size, its signs, the frame every big screen stands in (styles: ui.css) =====================
// 1rem = 10px on 1600 by 900. The setting "Interface size" is one of .9, 1, 1.15, 1.3
const userScale = () => { try { return clamp(+localStorage.getItem('kh_ui') || 1, .9, 1.3); } catch (e) { return 1; } };
const fitUI = () => { const px = clamp(Math.min(innerWidth / 1600, innerHeight / 900), .7, 1.8) * 10 * userScale(), s = document.documentElement.style; s.fontSize = px + 'px'; s.setProperty('--min', 14 / px + 'rem'); }; // a book is as tall as the screen, so on a low window the unit goes down to .7; --min keeps the small letters at 14 points there
window.addEventListener('resize', fitUI); fitUI();
const KIC = {
  coin: ['20', 1.6, '<circle cx="10" cy="10" r="7.2"/><circle cx="10" cy="10" r="4" stroke-width="1"/><path d="M10 7.2v5.6M8.4 8.6h3.2M8.4 11.4h3.2" stroke-width="1"/>'],
  swords: ['20', 1.6, '<path d="M3 3l9.5 9.5M17 3 7.5 12.5M11.2 14.4l3.2-3.2M5.6 11.2l3.2 3.2M13.6 13.6 17 17M6.4 13.6 3 17"/>'],
  people: ['20', 1.5, '<circle cx="7" cy="6.5" r="2.6"/><path d="M2.5 16.5c.4-3.4 2.2-5 4.5-5s4.1 1.6 4.5 5M13 4.2a2.4 2.4 0 0 1 0 4.6M14.4 11.8c1.8.5 2.8 2 3.1 4.7"/>'],
  crown: ['20', 1.5, '<path d="M3 15.5h14M3.6 13.2 2.6 6l4.2 3.4L10 4l3.2 5.4L17.4 6l-1 7.2z"/>'],
  banner: ['20', 1.6, '<path d="M5 2.5v15M5 3.5h10.5l-2.6 3.4 2.6 3.4H5"/>'],
  scroll: ['20', 1.5, '<path d="M5 3.5h9.5a2 2 0 0 1 0 4H14v7a2 2 0 0 1-2 2H4.5a2 2 0 0 1 0-4H5z"/><path d="M7.5 7h4M7.5 9.6h4" stroke-width="1.1"/>'],
  book: ['20', 1.5, '<path d="M10 5C8 3.5 5.5 3.2 2.5 3.5v11.5c3-.3 5.5 0 7.5 1.5 2-1.5 4.5-1.8 7.5-1.5V3.5C14.5 3.2 12 3.5 10 5zM10 5v11.5"/>'],
  musket: ['60', 3.6, '<path d="M6 50L50 9l5-5M6 50l-3 6 8-2 9-10M24 33l3 6M44 15l3 4M14 44l7 7"/>'],
  sabre: ['60', 3.6, '<path d="M12 52C34 46 50 30 53 6 46 26 32 38 9 46zM5 43l13 14M8 53l-4 5"/>'],
  horse: ['60', 3.6, '<path d="M16 54C2 34 8 6 30 6s28 28 14 48h-9c10-16 9-38-5-38S15 38 25 54z"/><path d="M15 26h.1M45 26h.1M19 15h.1M41 15h.1"/>'],
  shield: ['60', 3.6, '<circle cx="30" cy="30" r="24"/><circle cx="30" cy="30" r="6"/><path d="M30 6v12M30 42v12M6 30h12M42 30h12"/>'],
  cannon: ['60', 3.6, '<path d="M8 22l38-10 3 10-36 14z"/><circle cx="24" cy="42" r="13"/><path d="M24 29v26M11 42h26M37 44l18 8"/>'],
};
const kic = k => `<svg class="ic" viewBox="0 0 ${KIC[k][0]} ${KIC[k][0]}" stroke-width="${KIC[k][1]}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${KIC[k][2]}</svg>`;
// the road of an army on the overlay canvas, and the wax at its end with the number of seasons
function road(cx, pts, col, u = 1) { const line = () => { cx.beginPath(); pts.forEach((p, i) => i ? cx.lineTo(p[0], p[1]) : cx.moveTo(p[0], p[1])); cx.stroke(); }; cx.lineCap = cx.lineJoin = 'round'; cx.setLineDash([]); cx.strokeStyle = 'rgba(10,5,2,.5)'; cx.lineWidth = 7 * u; line(); cx.strokeStyle = col; cx.lineWidth = 4 * u; cx.setLineDash([1, 11 * u]); line(); cx.setLineDash([]); }
function roadEnd(cx, x, y, n, u = 1) { cx.beginPath(); cx.arc(x, y, 14 * u, 0, 7); cx.fillStyle = '#8f1d16'; cx.fill(); cx.lineWidth = 3 * u; cx.strokeStyle = '#d9a24a'; cx.stroke(); cx.fillStyle = '#ffe6b0'; cx.font = `600 ${19 * u}px Text`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(n, x, y + u); }

// ---------- a big screen: the whole window belongs to it; the old window underneath keeps the keys, the tips and the scrolling ----------
const kMin = (src, st) => `<span class="k-min"${st ? ` style="${st}"` : ''}>${src ? `<img src="${src}" alt="">` : ''}</span>`;
const kLed = (l, v, c, tip) => `<div class="k-led"${tip || ''}><span>${l}</span><i></i><b class="${c || ''}">${v}</b></div>`;
const titleIn = f => titleOf(f).replace(/^X[aə]n$/, 'Khan'); // one word for him in our sentences; in his own name he stays xan
const lordOf = () => { const t = titleOf(G.player); return /^x[aə]n$|^khan$/i.test(t) ? 'khan' : /governor|viceroy|commander/i.test(t) ? 'lord' : t.toLowerCase(); }; // how his own people speak to him
const bigNum = n => String(r0(Math.abs(n))).replace(/\B(?=(\d{3})+$)/g, ',');
function letters() { // what asks for his eye: a red seal for trouble, a green one for good news
  const me = G.player, L = [], add = (k, t, n, go) => L.push([k, t, n, go]), idle = provsOf(me).filter(p => !G.prov[p].q && !G.prov[p].siege && idleCanBuild(p)).length, en = enemiesOf(me), sg = provsOf(me).filter(p => G.prov[p].siege);
  if (sg.length) add('war', `<b>Under siege</b><br>${sg.map(p => esc(W.P[p].name)).join(', ')}`, sg.length, `A.selProv(${sg[0]})`);
  if (en.length) add('war', `<b>At war with</b><br>${en.map(e => esc(fname(e)) + (G.swar[K(me, e)] > G.turn ? ', until the treaty of ' + (1748 + (G.swar[K(me, e)] >> 2)) : '')).join('<br>')}`, en.length, `A.diplo('${en[0]}')`);
  if (!F(me).res) add('war', '<b>Nothing is being studied.</b><br>The scribes are idle. Click to choose what to learn.', 1, 'A.tech()');
  if (idle) add('war', `<b>${idle} town${idle > 1 ? 's' : ''} with nothing in hand</b><br>They could be building. Click to see them.`, idle, `A.realm('prov','idle')`);
  const good = G.notes.filter(x => x.c === 'good'); if (good.length) add('good', good.slice(0, 5).map(x => x.m).join('<br>'), good.length, 'A.chron()');
  return L.slice(0, 6).map(x => `<button class="${x[0]}" data-tip="${esc(x[1])}" onclick="${x[3]}" aria-label="${esc(x[1].replace(/<[^>]*>/g, ' '))}">${x[2] > 1 ? `<i>${x[2]}</i>` : ''}</button>`).join('');
}
const RAIL = ['crown', 'people', 'banner', 'scroll', 'book'];
function flagFit(i) { const r = i.naturalWidth / i.naturalHeight, c = i.parentNode.classList; if (r < .95) c.add('tall'); else if (r > 1.1) c.add('flat'); } // a tall cloth hangs from above the screen, a wide one is shown whole
function kFrame(on) { // the flag, the name, the figures of the realm, the date, the signs of the other screens
  const me = G.player, T = topTips(), n = income(me).net, as = armiesOf(me), men = as.reduce((t, a) => t + a.units.reduce((q, u) => q + u.men, 0), 0), full = as.reduce((t, a) => t + a.units.length * 100, 0), ps = provsOf(me), nog = ps.filter(p => !govOf(p) && !inBey(p)).length;
  return `<div class="k-top"></div><div class="k-flag hit ${FLAG_SHAPED[me] ? 'cut' : ''} f-${me}" data-tip="${T.who}"><img src="${FLAGPNG[me] || flagURL(me)}" onload="flagFit(this)" alt=""></div><div class="k-id"><button class="k-name t sh" onclick="A.realm('divan')" data-tip="${T.who}">${esc(landName(me).replace(/^the /, 'The '))}</button><div class="k-letters">${letters()}</div></div>
  <div class="k-res sh"><button onclick="A.realm('fin')" data-tip="${T.gold}">${kic('coin')}${F(me).gold < 0 ? '−' : ''}${bigNum(F(me).gold)} <small class="${n < 0 ? 'bad' : 'good'}">${sgn(n)}</small></button><button onclick="A.showArmies()" data-tip="${esc(`<b>Men under arms</b><table>${as.slice(0, 12).map(a => `<tr><td>${a.gen && G.chars[a.gen] ? esc(G.chars[a.gen].n) : 'No general'}, ${a.city != null ? 'in' : 'near'} ${esc(W.P[a.p].name)}</td><td>${bigNum(a.units.reduce((q, u) => q + u.men, 0))}</td></tr>`).join('')}</table>${as.length ? '' : 'We have no army in the field.'}`)}">${kic('swords')}${bigNum(men)} <small class="dim">/ ${bigNum(full)}</small></button><button onclick="A.realm('prov','')" data-tip="${esc(`<b>${ps.length} province${ps.length === 1 ? '' : 's'}</b><br>${nog ? `${nog} without a governor` : 'Every one has its governor'}`)}">${kic('people')}${ps.length}</button><button onclick="A.chron()" data-tip="${T.pres}">${kic('crown')}${bigNum(F(me).pres)}</button></div><div class="k-date t sh">${dateStr()}</div>
  <div class="k-rail-bg"></div><div class="k-rail sh">${STATE_KEYS.map((s, i) => `<button class="${on === s[0] ? 'on' : ''}" onclick="${on === s[0] ? 'A.mb(0)' : `A.${s[0]}()`}" aria-label="${s[1]}" data-tip="${s[0] === 'tech' ? T.know : esc(`<b>${s[1]}</b><br>${s[4]}<br><span class=dim>Key ${s[2]} or ${s[3].slice(5)}</span>`)}">${kic(RAIL[i])}</button>`).join('')}<button onclick="A.showArmies()" aria-label="Armies" data-tip="${esc('<b>Armies</b><br>The list of our armies on the map.')}">${kic('swords')}</button></div>`;
}
const kTabs = (l, on, go) => `<div class="k-tabs sh">${l.map(x => `<button class="${on === x[0] ? 'btn on' : ''}" onclick="${go}('${x[0]}')">${x[1]}</button>`).join('')}</div>`;
const kSeal = () => `<button class="k-seal k-end" onclick="closeModal();A.endTurn()" data-tip="${esc('<b>End the season</b><br>Armies with standing orders march on, towns build, the year turns.')}">End<br>season</button>`;
const HALL = `<div class="k-scene" style="background-image:var(--k-hall);background-size:200rem;background-position:100% 40%"></div><div class="k-shade" style="background:linear-gradient(90deg,#120a05 20%,#120a05cc 45%,#120a0500 74%),linear-gradient(#0b0603d0,#0b060300 26%,#0b060300 48%,#0b0603d8 66%,#0b0603f5)"></div>`;
function big(kind, html, fresh) { modal(`<div class="k ${fresh ? 'fresh' : ''}">${html}</div>`, [['Close', null]], { cls: 'kfull', kind, fresh }); $('tip').className = 'kt'; }
A.showArmies = () => { closeModal(); V.alist = true; refresh(); pump(); };
