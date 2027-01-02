'use strict';
// ===================== THE APPROVED LOOK: its size, its signs, the frame every big screen stands in (styles: ui.css) =====================
// one tile of a Karabakh carpet, for an event without a painting and for the border of the curtain
const CARPET = `url("data:image/svg+xml,${encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48"><rect width="48" height="48" fill="#7c2320"/><path d="M24 3 45 24 24 45 3 24z" fill="#27344f" stroke="#d9a441" stroke-width="1.5"/><path d="M24 11h4v4h4v4h4v10h-4v4h-4v4h-8v-4h-4v-4h-4V19h4v-4h4v-4z" fill="#d9a441"/><path d="M24 19l5 5-5 5-5-5z" fill="#7c2320"/><path d="M0 0l7 0-7 7zM48 0h-7l7 7zM0 48h7l-7-7zM48 48h-7l7-7z" fill="#f0dfb8"/></svg>')}")`;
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
function roadEnd(cx, x, y, n, u = 1) { cx.beginPath(); cx.arc(x, y, 14 * u, 0, 7); cx.fillStyle = '#8f1d16'; cx.fill(); cx.lineWidth = 3 * u; cx.strokeStyle = '#d9a24a'; cx.stroke(); cx.fillStyle = '#ffe6b0'; cx.font = `600 ${19 * u}px Text`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(n, x, y + u); }

// ---------- a big screen: the whole window belongs to it; the old window underneath keeps the keys, the tips and the scrolling ----------
const kMin = (src, st) => `<span class="k-min"${st ? ` style="${st}"` : ''}>${src ? `<img src="${src}" alt="">` : ''}</span>`;
// what may be told of an army: a stranger's is seen from afar, so neither its leader nor its true number is known until a man of ours has counted it. The tip of the map, its cloth, the line at the foot and the lists all ask here
const armyKnown = a => !!G.player && (a.f === G.player || knowsOf(G.player, a.f)), armyMen = a => a.units.reduce((t, u) => t + u.men, 0);
const menSaid = a => armyKnown(a) ? bigNum(armyMen(a)) : 'about ' + bigNum(Math.max(50, Math.round(armyMen(a) / 50) * 50));
// one word for a chance, in every window: the steps are those of the forecast of a battle, and its wide middle is parted at one half
const ODDW = { overwhelming: 'Almost sure', favourable: 'Good odds', even: 'Fair odds', poor: 'Poor odds', hopeless: 'Slim odds' }, oddsWord = x => { const s = Math.round(x * 100) / 100, k = oddsSay(s); return k === 'even' && s < .5 ? 'Doubtful odds' : ODDW[k]; };
const kLed = (l, v, c, tip) => `<div class="k-led"${tip || ''}><span>${l}</span><i></i><b class="${c || ''}">${v}</b></div>`;
const titleIn = f => titleOf(f).replace(/^X[aə]n$/, 'Khan'); // one word for him in our sentences; in his own name he stays xan
// what a trait gives, in the words of his own people: princes and priests in Georgia, noyons and lamas on the Volga
const traitSaid = (t, f) => { const e = estName(f, 'ulema'), n = estName(f, 'nobles').split(' and ')[0].replace(/^(?!Talysh)./, x => x.toLowerCase()).replace(/ [A-Z]/g, x => x.toLowerCase()); return TRAITS[t].d.replace(/the (beys|nobles)/, 'the ' + n).replace('the ulema', 'the ' + (e === 'The Lamas' ? 'lamas' : e === 'The Church' ? 'priests' : 'ulema')); };
const lordOf = () => { const t = titleOf(G.player); return /^x[aə]n$|^khan$/i.test(t) ? 'khan' : /governor|viceroy|commander/i.test(t) ? 'lord' : t.toLowerCase(); }; // how his own people speak to him
const NUMW = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'], TENW = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
const numWord = n => n < 20 ? NUMW[n] : n < 100 ? TENW[n / 10 | 0] + (n % 10 ? '-' + NUMW[n % 10] : '') : String(n);
const bigNum = n => String(r0(Math.abs(n))).replace(/\B(?=(\d{3})+$)/g, ',');
const grouped = t => t.replace(/\d{4,}(?= against )|(?<= against (?:about )?)\d{4,}/g, bigNum); // the same in words that the rules have written: 8,000 against 300. Only the two sides of “against”: a year stays a year
const RAIL = ['crown', 'people', 'banner', 'scroll', 'book'];
function flagFit(i) { const r = i.naturalWidth / i.naturalHeight, c = i.parentNode.classList; if (r < .95) c.add('tall'); else if (r > 1.1) c.add('flat'); } // a tall cloth hangs from above the screen, a wide one is shown whole
function kFrame(on, mark) { // the flag, the name, the figures of the realm, the date, the signs of the other screens. mark: the sign that is lit where no screen is open
  const me = G.player, T = topTips(), n = income(me).net, as = armiesOf(me), men = as.reduce((t, a) => t + a.units.reduce((q, u) => q + u.men, 0), 0), full = as.reduce((t, a) => t + a.units.length * 100, 0), ps = provsOf(me), nog = ungoverned().length;
  return `<div class="k-top"></div><div class="k-flag hit ${FLAG_SHAPED[me] ? 'cut' : ''} f-${me}" data-tip="${T.who}"><img src="${FLAGPNG[me] || flagURL(me)}" onload="flagFit(this)" alt=""></div><div class="k-id"><button class="k-name t sh" onclick="A.realm('divan')" data-tip="${T.who}">${esc(landName(me).replace(/^the /, 'The '))}</button><div class="k-letters">${letters()}</div></div>
  <div class="k-res sh"><button onclick="A.realm('fin')" data-tip="${T.gold}">${kic('coin')}${F(me).gold < 0 ? '−' : ''}${bigNum(F(me).gold)} <small class="${n < 0 ? 'bad' : 'good'}">${sgn(n)}</small></button><button onclick="A.showArmies()" data-tip="${esc(`<b>Men under arms</b><table>${as.slice(0, 12).map(a => `<tr><td>${a.gen && G.chars[a.gen] ? esc(G.chars[a.gen].n) : 'No general'}, ${a.city != null ? 'in' : 'near'} ${esc(W.P[a.p].name)}</td><td>${bigNum(a.units.reduce((q, u) => q + u.men, 0))}</td></tr>`).join('')}</table>${as.length ? '' : 'We have no army in the field.'}`)}">${kic('swords')}${bigNum(men)} <small class="dim">/ ${bigNum(full)}</small></button><button onclick="A.realm('prov','')" data-tip="${esc(`<b>${ps.length} province${ps.length === 1 ? '' : 's'}</b><br>${nog ? `${nog} without a governor` : 'Every one has its governor'}`)}">${kic('people')}${ps.length}</button><button onclick="A.chron()" data-tip="${T.pres}">${kic('crown')}${bigNum(F(me).pres)}</button></div><button class="k-date t sh hit" onclick="A.menu()" data-tip="${esc('<b>Menu</b><br>Save, load, settings and how to play. Esc on the bare map opens it too, H the help, Space finds the next army that can march.')}">${dateStr()}</button>
  <div class="k-rail-bg"></div><div class="k-rail sh">${STATE_KEYS.map((s, i) => `<button class="${(mark || on) === s[0] ? 'on' : ''}" onclick="${on === s[0] ? 'A.mb(0)' : `A.${s[0]}()`}" aria-label="${s[1]}" data-tip="${s[0] === 'tech' ? T.know : esc(`<b>${s[1]}</b><br>${s[4]}<br><span class=dim>Key ${s[2]} or ${s[3].slice(5)}</span>`)}">${kic(RAIL[i])}</button>`).join('')}<button class="${(mark || on) === 'arm' ? 'on' : ''}" onclick="A.showArmies()" aria-label="Armies" data-tip="${esc('<b>Armies</b><br>The list of our armies on the map.')}">${kic('swords')}</button></div>`;
}
const kTabs = (l, on, go) => `<div class="k-tabs sh">${l.map(x => `<button class="${on === x[0] ? 'btn on' : ''}" onclick="${go}('${x[0]}')">${x[1]}</button>`).join('')}</div>`;
const kSeal = () => `<button class="k-seal k-end" onclick="closeModal();A.endTurn()" data-tip="${esc('<b>End the season</b><br>Armies with standing orders march on, towns build, the year turns.')}">End<br>season</button>`;
const HALL = `<div class="k-scene" style="background-image:var(--k-hall);background-size:200rem;background-position:100% 40%"></div><div class="k-shade" style="background:linear-gradient(90deg,#120a05 20%,#120a05cc 45%,#120a0500 74%),linear-gradient(#0b0603d0,#0b060300 26%,#0b060300 48%,#0b0603d8 66%,#0b0603f5)"></div>`;
// a sheet in the middle of the screen: settings, saves, a short word. acts: [[words, deed, attributes]]
function sheet(kind, title, html, acts, o) { const again = $('modal').style.display === 'flex' && modal.kind === kind; modal(`<div class="k"><div class="k-shade k-veil"></div><div class="k-slip k-sheet ${again ? '' : 'k-rise'}"><div class="t">${title}</div><div class="scroll">${html}</div><div class="k-word k-sacts">${acts.map((x, i) => `<button class="${x[2] ? '' : 'act'}" onclick="A.mb(${i})">${x[0]}</button>`).join('')}</div></div></div>`, acts, Object.assign({ cls: 'kfull k-clear', kind }, o)); $('tip').className = 'kt'; }
// a page longer than the paper: no row is cut in half at its head or its foot, and under it stands a word that there is more
function pageMarks() {
  const u = parseFloat(getComputedStyle(document.documentElement).fontSize);
  for (const e of document.querySelectorAll('#mbody .k-book .scroll')) {
    if (e.scrollHeight <= e.clientHeight + 3 || e.closest('.k-chron') && CH.tab !== 'h') continue; // the deeds and the powers are dealt out over pages of their own
    const at = e.scrollTop, h = e.offsetHeight - 2.8 * u, m = document.createElement('button'), root = e.offsetParent; e.style.height = h / u + 'rem'; e.style.flex = 'none'; if (e.nextElementSibling && e.nextElementSibling.matches('.k-acts')) e.nextElementSibling.style.marginTop = '3.2rem'; /* More stands between the page and its deeds */ e.scrollTop = at;
    m.className = 'k-more'; m.innerHTML = 'More <svg class="ic" viewBox="0 0 24 24" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 8l7 8 7-8"/></svg>'; m.style.left = e.offsetLeft / u + 'rem'; m.style.top = (e.offsetTop + h) / u + .2 + 'rem'; root.appendChild(m); let next = 0; m.onclick = () => e.scrollTo({ top: next, behavior: 'smooth' });
    const y0 = e.getBoundingClientRect().top - e.scrollTop, rows = [], w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT), g = document.createRange(), put = (r, k) => { if (r.height > 1) rows.push([r.top - y0 + r.height * k, r.bottom - y0 - r.height * k]); }; // k: the box of a line is taller than its letters, and the boxes of two lines overlap
    while (w.nextNode()) if (w.currentNode.textContent.trim()) { g.selectNodeContents(w.currentNode); for (const r of g.getClientRects()) put(r, .16); } for (const i of e.querySelectorAll('.k-call,.k-bld')) put(i.getBoundingClientRect(), .05); /* a deed is not parted from its odds and its price, nor a building from what it gives and why it cannot be had */ for (const i of e.querySelectorAll('img')) put(i.getBoundingClientRect(), 0);
    const heads = [...e.querySelectorAll('h3')].map(i => { let n = i.nextElementSibling; while (n && n.children.length > 1 && getComputedStyle(n).display !== 'inline' && n.offsetHeight > 6 * u) n = n.firstElementChild; return n && [i.getBoundingClientRect().top - y0, n.getBoundingClientRect().bottom - y0]; }).filter(Boolean); /* nor does a heading stand last, without a row under it */
    const foot = () => { const a = e.scrollTop, H = e.clientHeight, z = a + H; let b = z, x; while ((x = heads.concat(rows).find(r => r[0] < b - 1 && r[1] > b + 1))) b = x[0]; if (b < a + H * .55) b = z; next = b - .4 * u; let t = a; while ((x = rows.find(r => r[0] < t - 1 && r[1] > t + 1))) t = x[1]; if (t > a + H * .3) t = a; if (t > a) t = Math.min(t + .6 * u, ...rows.filter(r => r[0] >= t - 1).map(r => r[0])); /* with the line drawn under the words */ e.style.setProperty('--cut', (z - b) / u + 'rem'); e.style.setProperty('--top', (t - a) / u + 'rem'); m.classList.toggle('end', z >= e.scrollHeight - 3); };
    e.addEventListener('scroll', foot, { passive: true }); foot();
  }
}
function big(kind, html, fresh) { modal(`<div class="k ${fresh ? 'fresh' : ''}">${html}</div>`, [['Close', null]], { cls: 'kfull', kind, fresh }); $('tip').className = 'kt'; }
