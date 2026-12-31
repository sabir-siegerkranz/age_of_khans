'use strict';
// ===================== A TALE: a picture over the whole window, the words at its right, the answers spoken by the ruler himself =====================
const taleEnd = t => /[.!?…”"]$/.test(t) ? t : t + '.', TALE_ILL = /unrest|anger|upkeep|cost|price|theft|grudge|risk/i;
// what an answer brings, cut into its parts: a gain is green, a loss is red, the rest is plain
function taleWorth(t) {
  if (!t) return ''; const cut = String(t).split(/(?<=[^\d][.;])\s+|(?<=\d[.;])\s+(?=[^\d])|,\s+(?=[+−-]\d)(?![^(]*\))/).map(x => x.trim().replace(/[.;]$/, '')).filter(Boolean);
  return cut.map(x => { const y = x.replace(/\s*\([^)]*\)/g, ''), m = /^[+−-]/.exec(y) || /\s[+−-]\d/.exec(y), up = m && m[0].includes('+'), ill = TALE_ILL.test(x); return `<span class="${!m ? '' : up !== ill ? 'good' : 'bad'}">${x}</span>`; }).join('');
}
const taleSay = t => /^[“"]/.test(t) ? t : `“${taleEnd(t)}”`;
const talePic = o => (typeof PICS !== 'undefined' && (PICS['ev_' + o.id] || PICS['ev_' + o.pic])) || (o.hall ? 'hall' : typeof PICS !== 'undefined' && PICS.ev_kover || ''); // only paintings of our own workshop, ev_*; where there is none, a painted carpet (ev_kover), and until that is ready a woven pattern in the dark
// o: { id, pic: the picture it may share with others, face: a portrait, place, title, tone, text: [html], warn, more: html under the text, opts: [[words, what it brings, deed, why not, attributes of the button]] }
function tale(o, how) {
  const u = talePic(o), long = o.title.length > 34 ? ' lng' : '', seat = F(G.player).cap >= 0 ? W.P[F(G.player).cap].name : landName(G.player), opts = o.opts && o.opts.length ? o.opts : [['Go on', '', null]];
  const at = document.activeElement; if (at && at.blur) at.blur(); // Enter must not press a button left in focus by the last window
  const back = u === 'hall' ? 'background-image:var(--k-divan);background-size:cover;background-position:50% 40%' : u ? `background-image:url(${u});background-size:cover;background-position:30% ${o.top || 20}%` : `background-image:radial-gradient(46% 76% at 25% 46%,#ff9a3c1c,#0b060300 70%),radial-gradient(42% 72% at 25% 46%,#0b060396 0,#0b0603c2 45%,#0b0603ec 80%,#0b0603f8 100%),${ornURL('nomad').replace(/"/g, "'").replace(/'/g, '&quot;')};background-size:auto,auto,14rem`;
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
