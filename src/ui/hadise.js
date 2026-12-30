'use strict';
// ===================== THE SHEET OF AN EVENT: a miniature on the left, the tale and the answers on the right =====================
const MINI = true; // false brings back the old masters and the painted scenes of art.js
const MINI_OF = { court: 'dvor', throne: 'dvor', feast: 'dvor', poet: 'dvor', land: 'tebiet', mosque: 'din', dervish: 'din', church: 'kilse', bazaar: 'ticaret', caravan: 'ticaret', ship: 'ticaret', war: 'ceng', hunt: 'ceng', steppe: 'ceng', death: 'dvor', mountain: 'tebiet', quake: 'tebiet', plague: 'tebiet', fire: 'tebiet', treaty: 'elci' };
const MINI_EV = { qurban: 'qurban', locust: 'cekirtke', qacaq: 'qacaq', hunt: 'ov', ashiq: 'asiq', mugham: 'asiq', astrologer: 'ulduz', comet: 'ulduz', calligrapher: 'xettat', chronicle: 'xettat', mirza_camal: 'xettat', carpet: 'xalca', quba_carpet: 'xalca', hakim: 'hekim', cholera: 'hekim', inoculation: 'hekim', novruz: 'novruz', wedding: 'toy', avar_match: 'toy', kahriz: 'kahriz' }; // the events met most often have a miniature of their own
// figures in the colour of what they bring. A smaller price, upkeep or theft is a gain, so there the sign alone does not tell and no colour is given
const EV_AFTER = 'gold|prestige|order|knowledge|relations|loyalty|stewardship|command|cunning|trade|tax|culture', EV_BEFORE = 'ulema|nobles|church|bazaar|merchants|craftsmen|crafts|courtiers|culture|prestige|order|loyalty';
const evNum = s => s.replace(new RegExp(`(?:\\b(${EV_BEFORE}) )?([+−])(\\d+(?:\\.\\d+)?%?)((?: a season| a year)? (?:${EV_AFTER})\\b)?(?! ?(?:to |of |in )?(?:the )?(?:price|upkeep|cost|theft))`, 'gi'), (x, w, a, n, u, at, all) => /(?:price|cost|upkeep|theft)[^.;,]{0,14}$/i.test(all.slice(0, at)) ? x : `<b class="${a === '+' ? 'good' : 'bad'}">${x}</b>`);
// o: t title, sub the line under it, x the tale (html), note, more (html after the tale), k the kind of picture, id of the event if it has its own, or face: a man, a: answers [title, what it brings, why it is closed, onclick], cls, force, style
function evWin(o, btns) {
  const a = o.a || [], face = o.face, pic = face ? `<div class="evp rl"><div class="earch"><img src="${o.pic || portrait(face)}" alt=""></div><b>${esc(face.n)}</b>${o.post ? `<p>${esc(o.post)}</p>` : ''}</div>` : MINI ? `<div class="evp" style="background-image:var(--d-ev_${MINI_EV[o.id] || MINI_OF[o.k] || 'dvor'})"></div>` : `<div class="evp old">${artImg(o.k, o.seed, o.old)}</div>`;
  const ans = a.map((x, i) => { const m = /^−(\d+) gold\.\s*/.exec(x[1] || ''); return `<button class="opt flopt an" ${x[2] ? 'disabled' : ''} onclick="${x[3] || `A.mb(${i})`}"><u></u><span><b>${x[0]}</b> ${x[1] ? `<i>${m ? `<s>${m[0]}</s>` : ''}${evNum(m ? x[1].slice(m[0].length) : x[1])}</i> ` : ''}${x[2] ? `<em>${esc(x[2])}</em>` : ''}</span>${m ? `<strong data-g="${m[1]}"></strong>` : ''}</button>`; }).join('');
  modal(`<div class="dbd"><b></b><b></b><b></b><b></b><u></u><u></u><u></u><u></u></div>${pic}<div class="evt"><h2>${o.t}<small>${o.sub || dateStr()}</small></h2><div class="scroll evb">${o.x}${o.note ? `<p class="nt">${o.note}</p>` : ''}${o.more || ''}</div>${ans ? `<div class="eva">${ans}</div>` : ''}</div>`, btns, { wide: 2, kind: o.kind, force: o.force, style: o.style, cls: `dvor evn ${a.length ? 'ask' : 'nw'} ${o.cls || ''}` });
}
// a question before a deed: the same sheet, the deed itself in red on the right, the way back beside it. Enter does nothing here
const askWin = (o, btns) => { if (document.activeElement) document.activeElement.blur(); evWin(Object.assign({}, o, { cls: 'qn ' + (o.cls || '') }), btns); };
// say: the words between the two numbers, when the rules have their own forecast
const oddsBar = (my, need, say) => { const r = my / Math.max(1, need), w = clamp(my / Math.max(1, my + need) * 100, 3, 97); return `<div class="odd"><div><b>Ours ${r0(my)}</b>${say || `<strong class="${r > 1.35 ? 'good' : r > .95 ? '' : 'bad'}">the odds look ${oddsWord(r)}</strong>`}<b>Theirs, roughly ${r0(need)}</b></div><p><i style="width:${w}%"></i></p></div>`; };
const goldNo = n => F(G.player).gold < n ? `Not enough gold: we have ${r0(F(G.player).gold)}` : '';
// the keys 1 to 9 choose an answer, Enter turns the page of tidings
function evKey(e) {
  if (!$('mbox').classList.contains('evn')) return false; const n = /^(?:Digit|Numpad)([1-9])$/.exec(e.code), l = document.querySelectorAll('#mbody .an');
  if (n && l.length) { const b = l[n[1] - 1]; if (b && !b.disabled) b.click(); return true; }
  if ($('mbox').classList.contains('qn')) return false;
  if (/^(Numpad)?Enter$/.test(e.code) && !l.length && e.target.tagName !== 'BUTTON') { const b = $('mbtn').lastElementChild; if (b) b.click(); return true; }
  return false;
}
