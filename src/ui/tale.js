'use strict';
// ---------- the hall of the court, shared by the divan and by the pages where people speak ----------
// where they sit on the picture of 160 by 90: [middle, top, height, width]
const SEATS = { khan: [80, 37.2, 19.1, 18.2], ledger: [101, 69, 17, 17], bazaar: [24.6, 49.3, 24, 22.8], ulema: [135.4, 49.6, 24, 22.8], poet: [152, 53, 29.7, 28.2], bek: [7.6, 53, 29.7, 28.2], general: [43.3, 47.4, 20.8, 19.8], heir: [118.3, 46.8, 20.5, 19.5], petition: [61.3, 34, 39.6, 16.6] };
// a court with a hall of its own: its painting is src/img/court_<realm>.jpg and the places of its people lie beside it in court_<realm>.json; every other court sits in the hall of Karabakh
// two who sit one before the other are told apart half way between their heads
const apart = (S, H) => { const o = {}; for (const k in S) { let l = S[k][0] - S[k][3] / 2, r = S[k][0] + S[k][3] / 2; for (const j in S) { if (j === k || !H[j] || !H[k] || Math.abs(H[j][0] - H[k][0]) > 11 || S[j][1] > S[k][1] + S[k][2] || S[j][1] + S[j][2] < S[k][1]) continue; const a = S[j][0] - S[j][3] / 2, b = S[j][0] + S[j][3] / 2, m = (H[k][0] + H[j][0]) / 2; if (a < r && b > l) { if (H[j][0] > H[k][0]) r = Math.min(r, m); else l = Math.max(l, m); } } o[k] = [(l + r) / 2, S[k][1], S[k][2], r - l]; } return o; };
const hallOf = f => { const H = typeof HALLS !== 'undefined' && HALLS['court_' + f], u = H && PICS['court_' + f]; return u ? { own: 1, seats: apart(H.SEATS, H.head), head: H.head, pic: `url(${u})` } : { seats: SEATS, head: {}, pic: 'var(--k-divan)' }; };
// ===================== A TALE: a picture over the whole window, the words at its right, the answers spoken by the ruler himself =====================
const taleEnd = t => /[.!?…”"]$/.test(t) ? t : t + '.', TALE_ILL = /unrest|anger|upkeep|cost|price|theft|grudge|risk/i;
// what an answer brings, cut into its parts: a gain is green, a loss is red, the rest is plain
function taleWorth(t) {
  if (!t) return ''; const cut = String(t).split(/(?<=[^\d][.;])\s+|(?<=\d[.;])\s+(?=[^\d])|,\s+(?=[+−-]\d)(?![^(]*\))/).map(x => x.trim().replace(/[.;]$/, '')).filter(Boolean);
  return cut.map(x => { const y = x.replace(/\s*\([^)]*\)/g, ''), m = /^[+−-]/.exec(y) || /\s[+−-]\d/.exec(y), up = m && m[0].includes('+'), ill = TALE_ILL.test(x); return `<span class="${!m ? '' : up !== ill ? 'good' : 'bad'}">${x}</span>`; }).join('');
}
const taleSay = t => /^[“"]/.test(t) ? t : `“${taleEnd(t)}”`;
// what is painted on the page of each event (docs/event-pictures.md): the scene's name; its picture is src/img/ev-<scene>.jpg and shows itself as soon as it is there
const EVPIC = { kuchuk: 'sulh', georgievsk: 'sulh', kurekchay: 'sulh', gulistan: 'sulh', turkmenchay: 'sulh', adrianople: 'sulh', dervish: 'dervish', sufileave: 'dervish', qazi: 'ipek', ashiq: 'ashiq', mugham: 'mugham', calligrapher: 'xettat', chronicle: 'xettat', astrologer: 'ulduz', novruz: 'novruz', indian: 'multan', carpet: 'xalca', locust: 'sarancha', hakim: 'hekim', kahriz: 'kehriz', coin: 'monety', vaqif: 'xettat', sheki_pal: 'sebeke', sheki_silk: 'ipek', baku_oil: 'neft', quba_carpet: 'xalca', nax_salt: 'duz', geo_sayat: 'mugham', kubachi: 'kubaci', caspian_ship: 'gemi', vidadi_vaqif: 'xettat', mirza_camal: 'xettat', zakir: 'xettat', vazeh: 'xettat', lahic: 'lahic', maragha_obs: 'ulduz', gilan_silk: 'ipek', shamkhal_pension: 'maas', madder: 'boya', saffron: 'multan', inoculation: 'hekim', comet: 'ulduz', cholera: 'hekim',
  'The Caravan Returns': 'multan', Plague: 'hekim', 'A Rich Caravan': 'multan', 'A Wandering Scholar': 'xettat' };
const evPic = k => typeof PICS !== 'undefined' && PICS['ev-' + k] || '', talePic = o => evPic(EVPIC[o.id] || EVPIC[o.title]) || (o.hall ? 'hall' : evPic('kover')); // only paintings of our own workshop; where an event has none, the dark carpet with a candle
// o: { id, face: a portrait, place, title, tone, text: [html], warn, more: html under the text, opts: [[words, what it brings, deed, why not, attributes of the button]] }
function tale(o, how) {
  const u = talePic(o), long = o.title.length > 34 ? ' lng' : '', seat = F(G.player).cap >= 0 ? W.P[F(G.player).cap].name : landName(G.player), opts = o.opts && o.opts.length ? o.opts : [['Go on', '', null]];
  const at = document.activeElement; if (at && at.blur) at.blur(); // Enter must not press a button left in focus by the last window
  const back = u === 'hall' ? `background-image:${hallOf(G.player).pic};background-size:cover;background-position:50% 40%` : u ? `background-image:url(${u});background-size:cover;background-position:30% ${o.top || 20}%` : `background-image:radial-gradient(46% 76% at 25% 46%,#ff9a3c1c,#0b060300 70%),radial-gradient(42% 72% at 25% 46%,#0b060396 0,#0b0603c2 45%,#0b0603ec 80%,#0b0603f8 100%),${ornURL('nomad').replace(/"/g, "'").replace(/'/g, '&quot;')};background-size:auto,auto,14rem`;
  modal(`<div class="k k-tale fresh"><div class="k-scene ${u ? '' : 'k-rug'}" style="${back}"></div><div class="k-shade" style="background:linear-gradient(90deg,#0b060300 48%,#0b0603e0 59%,#0b0603f2 76%)"></div>${o.face ? `<span class="k-min k-tface"><img src="${o.face}" alt=""></span>` : ''}<div class="k-event sh${long}"><div class="dim k-tplace">${o.place || `${esc(seat)}, ${dateStr().toLowerCase()}`}</div><h1 class="${o.tone || ''}">${o.title}</h1>${(o.text || []).filter(Boolean).map(t => `<p>${t}</p>`).join('')}${o.warn ? `<p class="bad">${o.warn}</p>` : ''}${o.more || ''}${opts.map((x, i) => `<button class="opt flopt" ${x[3] ? 'disabled' : ''} ${x[4] || `onclick="A.mb(${opts.slice(0, i).filter(y => !y[4]).length})"`}><span class="t">${o.opts && o.opts.length ? taleSay(x[0]) : x[0]}</span>${x[1] || x[3] ? `<small>${taleWorth(x[1])}${x[3] ? `<span class="bad">${x[3]}</span>` : ''}</small>` : ''}</button>`).join('')}</div></div>`,
    opts.filter(x => !x[4]).map(x => [x[0], x[2] || null, '', 1]), Object.assign({ cls: 'kfull', kind: 'tale', fresh: 1, force: o.opts && o.opts.length ? 1 : 0 }, how)); $('tip').className = 'kt';
  const e = document.querySelector('#mbody .k-event'); for (const c of ['tight', 'tightest']) if (e && e.scrollHeight > e.clientHeight + 2) e.classList.add(c); // every answer must be in sight without scrolling
}
// the keys 1 to 9 choose an answer, Enter turns the page where there is nothing to choose; in a question Enter does nothing
function taleKey(e) {
  if (modal.kind !== 'tale') return false; const n = /^(?:Digit|Numpad)([1-9])$/.exec(e.code), l = document.querySelectorAll('#mbody .k-event .opt');
  if (n) { const b = l[n[1] - 1]; if (b && !b.disabled && !e.repeat) b.click(); return true; }
  if (/^(Numpad)?Enter$/.test(e.code) && l.length === 1 && e.target.tagName !== 'BUTTON') { if (!e.repeat) l[0].click(); return true; }
  return false;
}
