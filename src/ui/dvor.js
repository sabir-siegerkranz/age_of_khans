'use strict';
// ===================== THE PAINTED COURT: the scene with its people, their faces below, and the tabs of the court =====================
// whose court looks like which scene. A new scene: put <name>.webp, <name>_men.webp, its places in seats.json and, if not a cushion, seat_<name>.svg into src/img/dvor/ and add a line here
const DVOR = {
  kar: 'kar jav qdg nog kal qaj', // the tent
  gaz: 'gaz ava sha kai ili jar kab che cir abk', // the mountain village
  geo: 'geo ime min', // the table under the vine
  rus: 'rus', // the viceroy's hall
  shr: '', // the palace: everybody else
};
const dvorOf = f => Object.keys(DVOR).find(k => DVOR[k].split(' ').includes(f)) || 'shr';
const DVOR_W = 1366, DVOR_H = 768; // the screen the picture was drawn for
const rulerSeal = () => { const r = ruler(G.player); return G.player === 'kar' && r && r.n === RULERS.kar[0]; }; // the seal bears the name of Pənahəli xan and is no one else's
function dvorFit() { const z = Math.min(innerWidth / DVOR_W, innerHeight / DVOR_H), s = $('mbox').style; s.setProperty('--z', z.toFixed(4)); s.setProperty('--iz', Math.max(1, 1 / z).toFixed(4)); } // --iz keeps the long texts readable in a small window
window.addEventListener('resize', dvorFit);
// those who sit on the carpet besides the ruler, who is painted in the scene: the farther ones first
function dvorRug(k, n) {
  return DVORSEAT[k].slice(0, n).map((s, i) => [s[1], `<i style="--x:${s[0]};--y:${s[1]};--s:${s[2]};--f:${s[3] ? -1 : 1};--i:${i % 6};--j:${i / 6 | 0}"></i>`]).sort((a, b) => a[0] - b[0]).map(x => x[1]).join('');
}
// the size of the letters at which a name stands whole in two lines of its card, or in three of the smallest
const longName = n => { const fits = (w, m) => { let l = 1, x = 0; for (const t of n.split(/(?<=[\s-])/)) { const k = t.trim().length; if (k > w) return false; if (x + k > w) { l++; x = 0; } x += t.length; } return l <= m; }; return fits(11, 2) ? '' : fits(12.5, 2) ? 'l1' : fits(14, 2) ? 'l2' : 'l3'; };
function beads(l) { const n = Math.round(l / 10); return `<div class="tas ${l < 30 ? 'low' : l < 50 ? 'mid' : ''}">${Array.from({ length: 10 }, (_, i) => `<i class="${i < n ? '' : 'o'}"></i>`).join('')}</div>`; }
function manCard(c) {
  const me = G.player, fs = F(me), d = duty(c), r = c.role === 'ruler', heir = c.id === fs.heir, kid = age(c) < 16, best = ['cmd', 'adm', 'cun'].sort((a, b) => cst(c, b) - cst(c, a))[0], lead = ABIL[CV.sort] ? CV.sort : best, tag = r ? titleOf(me) : heir ? (d[2] === 'free' ? 'Heir' : 'Heir, ' + d[0].toLowerCase()) : d[2] === 'free' ? '' : d[0];
  const acts = r || kid ? '' : (c.fam ? '' : `<button class="db" onclick="A.gift('${c.id}')" ${fs.gold < 50 ? 'disabled' : ''}>Reward<i>50</i></button>`) + (c.fam && !heir ? `<button class="db" onclick="A.heir('${c.id}')">Name heir</button>` : '') + (c.army || c.gov != null || c.guard ? `<button class="db" onclick="A.recall('${c.id}')">Recall</button>` : '') + (c.fam ? '' : `<button class="db dis" onclick="A.dismiss('${c.id}')">Dismiss</button>`);
  return `<div class="dm" tabindex="0" data-tipf="char:${c.id}" onclick="A.char('${c.id}','court')" onkeydown="if(event.key==='Enter'&&event.target===this){event.stopPropagation();A.char('${c.id}','court')}"><div class="nic"><img src="${portrait(c)}" alt=""></div><div class="dt"><span class="dtag ${r ? 'r' : tag ? '' : 'no'}">${esc(tag) || '&nbsp;'}</span><div class="dn ${longName(c.n)}">${esc(c.n)}</div>${kid ? `<div class="dp">${age(c)} years old</div>` : `<div class="dab">${Object.keys(ABIL).map(k => `<span class="${k === lead ? 'lead' : ''}">${IC[k]}${cst(c, k)}</span>`).join('')}</div>`}${beads(c.fam || r ? 100 : c.loy)}</div>${acts ? `<div class="dact" onclick="event.stopPropagation()">${acts}</div>` : ''}</div>`;
}
const SEAT = [['A captain', 'to lead the army'], ['A steward', 'to govern a province'], ['An agent', 'for secret affairs']];
function seatCard(i, poor) { // the first three empty cushions call a man of a kind, the others only show that there is room
  const s = SEAT[i]; if (!s) return '<div class="dm seat empty"><div class="nic"><b></b></div><div class="dt"><div class="dp">a free place</div></div></div>';
  return `<div class="dm seat" data-tip="${esc(`<b>${HIRE[i][1]}</b><br>${HIRE[i][2]}. He costs 150 gold now and four gold a season.${poor ? '<br><span class=bad>There is not enough gold.</span>' : ''}`)}"><div class="nic"><b></b></div><div class="dt"><div class="dn">${s[0]}</div><div class="dp">${s[1]}</div><button class="db" ${poor ? 'disabled' : ''} onclick="A.hire(${i})">Call<i>150</i></button></div></div>`;
}
function menHtml() {
  const me = G.player, fs = F(me), all = charsOf(me), r = ruler(me), h = fs.heir && G.chars[fs.heir] && G.chars[fs.heir].alive ? G.chars[fs.heir] : null, cap = courtCap(me), hired = all.filter(c => !c.fam && c.role !== 'ruler').length, key = { cmd: c => cst(c, 'cmd'), adm: c => cst(c, 'adm'), cun: c => cst(c, 'cun'), loy: c => c.fam ? 101 : c.loy, age: c => age(c) }[CV.sort];
  const l = all.filter(c => c !== r && c !== h && (!CV.free || duty(c)[2] === 'free')).sort((a, b) => (age(a) < 16) - (age(b) < 16) || key(b) - key(a)), men = [r, h].filter(c => c && c.alive).concat(l), left = Math.max(0, cap - hired), call = left ? 3 : 0, two = men.length + call > 7;
  const cards = men.map(manCard); for (let i = 0; i < call; i++) cards.push(seatCard(i, fs.gold < 150)); for (let i = 3; two && i < left && cards.length < 12; i++) cards.push(seatCard(i)); while (two && cards.length % 6) cards.push('<div class="dm none"></div>');
  return `<div class="dbar"><div class="dsort"><span>Seat them by</span>${[['cmd', 'Command'], ['adm', 'Stewardship'], ['cun', 'Cunning'], ['loy', 'Loyalty'], ['age', 'Age']].map(x => `<button class="${CV.sort === x[0] ? 'on' : ''}" onclick="CV.sort='${x[0]}';A.court()">${x[1]}</button>`).join('')}<label><input type="checkbox" ${CV.free ? 'checked' : ''} onchange="CV.free=this.checked;A.court()"> only the free</label></div><span class="dp hov" data-tip="${courtCapTip(me)}">${hired} of ${cap} places filled</span></div>
  <div class="dcel scroll ${two ? 'two' : 'one'} ${cards.length > 12 ? 'more' : ''}" style="--n:${cards.length}${DVORPIC[dvorOf(me)][2] ? `;--seat:url(${DVORPIC[dvorOf(me)][2]})` : ''}">${cards.join('')}</div>${cards.length > 12 ? `<button class="db dmore" onclick="const e=this.previousElementSibling,d=!e.scrollTop;e.scrollTop=d?9999:0;this.textContent=d?'Back to the first':'${men.length - 12} more below'">${men.length - 12} more below</button>` : ''}`;
}
A.court = tab => {
  const me = G.player, fresh = (tab && tab !== CV.tab) || !courtOpen(); if (tab) CV.tab = tab; const k = dvorOf(me), pic = DVORPIC[k], r = ruler(me), men = CV.tab === 'men';
  modal(`<div class="dbd"><b></b><b></b><b></b><b></b><u></u><u></u><u></u><u></u></div><div class="dpic ${men ? '' : 'low'}"><div class="dsc" style="background-image:url(${pic[0]});--men:url(${pic[1]})">${dvorRug(k, charsOf(me).filter(c => c !== r).length)}</div></div>
  <div class="dti ${men ? '' : 'low'}">${rulerSeal() ? '<b class="seal"></b>' : ''}<h1>The court of ${esc(r ? r.n.replace(/^(?=Governor|Viceroy)/, 'the ') : fname(me))}<small>${esc(titleOf(me))} of ${esc(landName(me))}</small></h1></div><button class="dx" onclick="A.mb(0)" aria-label="Close">×</button>
  <div class="dtabs ${men ? '' : 'low'}">${[['men', 'People'], ['est', 'Estates'], ['pat', 'Patronage']].map(x => `<button class="db ${CV.tab === x[0] ? 'on' : ''}" onclick="A.court('${x[0]}')">${x[1]}</button>`).join('')}</div>${men ? menHtml() : `<div class="firman dvin">${CV.tab === 'est' ? estHtml() : patHtml()}</div>`}`, [['Close', null]], { wide: 2, kind: 'court', cls: 'dvor', fresh }); dvorFit();
};
