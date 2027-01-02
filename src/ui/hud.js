'use strict';
// ===================== THE STRIP OVER THE MAP: letters that ask for his eye, the list of armies, the small map with its words, the wax of the season =====================
// where the war with this realm is to be seen: its army in sight that stands nearest to a town of ours, or our own town on its border; nothing is told of what lies under the fog
function foeAt(e) {
  const me = G.player, see = seenBy(me), ps = provsOf(me); let b = null, bd = 1e18; for (const a of armiesOf(e)) if (see[a.p] && a.units.length) for (const p of ps) { const d = (W.P[p].x - a.x) ** 2 + (W.P[p].y - a.y) ** 2; if (d < bd) { bd = d; b = a; } }
  if (b) return [`seen near ${esc(W.P[b.p].name)}`, `A.selArmy('${b.id}')`]; const p = ps.filter(p => W.P[p].adj.some(q => G.prov[q].o === e)).sort((x, y) => G.prov[y].pop - G.prov[x].pop)[0]; return p == null ? null : [`no army in sight, our border is at ${esc(W.P[p].name)}`, `A.selProv(${p})`];
}
// a great realm always has idle towns and empty seats: they lie in one letter, the last of the row. Once read it comes back in spring, or when things have grown worse.
// Not in the first year of a new game: some realms begin great, and there each matter is taught by a letter of its own
const CARE_AT = 10, firstYear = () => !!G.flags.first && G.turn < 4;
function careOf(idle, empty) {
  if (G.auto && G.auto.plan) idle = 0; /* the naibs see to them */ if (!idle && !empty) return null; const c = G.flags.care; careOf.n = [idle, empty];
  if (c && c.t !== G.turn && c.t >> 2 === G.turn >> 2 && idle <= c.i + 2 && empty <= c.e) return null;
  const act = (w, d) => `<button class="act" onclick="slipOff();${d}">${w}</button>`;
  return ['The towns wait for our word', () => { const n = empty ? govPlan().length : 0; return (idle ? `<p>${nWord(idle)} town${idle > 1 ? 's' : ''} ${goldWord(idleTowns())}.${naibCould() ? '<br>' + act('Let our naibs, the deputies, build', 'A.naibs()') : ''}</p>` : '') + (empty ? `<p>${townsEmpty(empty)}.<br>${n ? act(n > 1 ? `Send our ${numWord(n).toLowerCase()} free men` : 'Send our one free man', 'A.govAll()') : '<span class="dim">No one at our court is free to govern.</span>'}</p>` : ''); }];
} // its words are reckoned only when it is opened
const careSeen = k => { if (k === 'care') G.flags.care = { t: G.turn, i: careOf.n[0], e: careOf.n[1] }; };
A.naibs = () => { // they spend every season: what they build, with what and what they leave is said before the word is given
  const keep = G.auto && G.auto.keep != null ? G.auto.keep : 500, g = Math.max(0, r0(F(G.player).gold)), go = plan => () => { A.auto1('plan', plan); toast('The naibs will build in every idle town.'); };
  sheet('naibs', 'Let our naibs build?', `<p>The naibs are our deputies in the towns. At the end of every season they begin one building in each idle town: fields, bazaars, ${bName('faith', 1, FACTIONS[G.player][2]).toLowerCase().replace(/ch$/, 'che')}s, walls and the rest, whatever the town lacks most.</p><div class="k-row"><span>In the treasury</span><b>${bigNum(g)}</b></div><div class="k-row"><span>They always leave us</span><b>${bigNum(keep)}</b></div><div class="k-row"><span>They may spend now</span><b class="${g > keep ? '' : 'bad'}">${bigNum(Math.max(0, g - keep))}</b></div><p>Whatever comes in above ${bigNum(keep)} gold will go into building every season, until we stop them. The sum they leave, and what they build, can be changed in the book of provinces.</p>`, [['Let them build', go('bal')], ['Open the book', () => A.realm('prov')], ['Not now', null]], { side: true });
};
// a letter: [key, war or good, its first line, how many, what the slip says or what reckons it, [word, deed]]; the same matters lie in one envelope
function letterList() {
  const me = G.player, fs = F(me), L = [], add = (k, c, t, n, body, act) => L.push([k, c, t, n, body, act]), ps = provsOf(me), as = armiesOf(me).filter(a => !a.join), nm = p => esc(W.P[p].name), few = (l, f) => { const m = new Map(); for (const x of l) { const n = f(x); m.set(n, (m.get(n) || 0) + 1); } const w = [...m].map(([n, k]) => k > 1 ? `${n} (${k})` : n), more = [...m].slice(5).reduce((t, x) => t + x[1], 0); return w.slice(0, 5).join(', ') + (more ? ` and ${more} more` : ''); }; // one place is named once, with how many wait there
  const sg = ps.filter(p => G.prov[p].siege), en = enemiesOf(me), hungry = as.filter(hungryArmy), idle = idleTowns(), emp = emptyOffices(), bare = ungoverned(), big = ps.length >= CARE_AT && !firstYear(), towns = big ? [] : bare, until = e => G.swar[K(me, e)] > G.turn ? `, until the treaty of ${1748 + (G.swar[K(me, e)] >> 2)}` : '';
  if (sg.length) add('siege', 'war', sg.length > 1 ? `${numWord(sg.length)} of our towns are under siege` : `${nm(sg[0])} is under siege`, sg.length, sg.map(p => `${nm(p)} ${fallsIn(p)}: ${esc(theRealm(G.prov[p].siege.f))} at the walls.`).join('<br>'), ['Go to the walls', `A.selProv(${sg[0]})`]);
  const dg = dangers(); if (dg.length) add('danger', 'war', dg.length > 1 ? `${numWord(dg.length)} of our towns are in danger` : `${nm(dg[0].p)} ${dg[0].saved ? 'is in danger' : dg[0].how === 'gates' && !dg[0].help.some(h => !h.when) ? 'falls this season' : 'may fall this season'}`, dg.length, dg.slice(0, 5).map(dangerRow).join(''), ['See the town', `A.selProv(${dg[0].p})`]);
  if (en.length) add('war', 'war', `We are at war with ${en.length === 1 ? esc(fname(en[0])) : numWord(en.length) + ' realms'}`, en.length, en.map(e => { const at = foeAt(e); return at ? `<button class="go" onclick="slipOff();${at[1]}">${esc(fname(e))}${until(e)}<br><span>${at[0]}</span></button>` : `<div>${esc(fname(e))}${until(e)}<br><span>no army in sight</span></div>`; }).join(''), ['Send word', `A.diplo('${en[0]}')`]);
  if (hungry.length) add('hunger', 'war', 'Our men go hungry', hungry.length, `Near ${few(hungry, a => nm(a.p))} there is not enough bread for all who stand there.`, ['Go to them', `A.selArmy('${hungry[0].id}')`]);
  const loss = G.notes.filter(x => !goodNews(x) && (x.c === 'bad' || x.c === 'war')); if (loss.length) add('loss', 'war', 'Bad news this season', loss.length, noteLines(loss), ['The whole season', 'A.chron()']);
  if (!fs.res) add('res', 'war', 'Nothing is being studied', 1, 'The scribes sit idle and the lamp still burns.', ['Choose what to learn', 'A.tech()']);
  if (idle.length && !big) add('idle', 'war', idle.length === 1 ? `${nm(idle[0])} ${goldWord(idle)}` : `${numWord(idle.length)} towns ${goldWord(idle)}`, idle.length, `The masons wait in ${few(idle, nm)}.${idle.some(p => !freeSlots(p)) ? ' Where no ground is empty, they would raise what stands.' : ''}`, ['See them', "RV.lp='build';RV.men=false;A.realm('prov','idle')"]);
  if (emp.length || towns.length) add('post', 'war', towns.length ? townsEmpty(towns.length) : postsEmpty(emp.length), emp.length + towns.length, [towns.length && `${few(towns, nm)}.`, emp.length && `${towns.length ? postsEmpty(emp.length) + ': ' : ''}${few(emp, x => x[0] === 'heir' ? 'no heir is named' : `the army near ${nm(x[1].p)}`)}.`].filter(Boolean).join('<br>'), ['To the offices', "A.realm('off')"]);
  const good = G.notes.filter(goodNews), other = G.notes.filter(x => !goodNews(x) && x.c !== 'bad' && x.c !== 'war'), roads = worldNews(); if (good.length) add('good', 'good', 'Good news this season', good.length, noteLines(good), ['The whole season', 'A.chron()']);
  if (other.length) add('note', 'good', 'Word of the season', other.length, noteLines(other), ['The whole season', 'A.chron()']); if (roads) add('road', 'good', 'Word from the roads', 1, roads.replace(/<div class="lsub">.*?<\/div>/, ''), ['The whole season', 'A.chron()']);
  if (big) { const c = careOf(idle.length, bare.length); if (c) add('care', 'war', c[0], 1, c[1], ['To the provinces', "RV.men=false;A.realm('prov','')"]); }
  return L.filter(x => (V.read || {})[x[0]] !== G.turn + ':' + x[3]);
}
const noteLines = all => { const seen = {}, l = all.filter(x => !seen[x.m] && (seen[x.m] = 1)); return l.slice().reverse().sort((a, b) => newsRank(a) - newsRank(b)).slice(0, 6).map(x => x.a || x.p != null ? `<button class="go" onclick="${x.a ? `A.selArmy('${x.a}')` : `A.selProv(${x.p})`}">${x.m}</button>` : `<div>${x.m}</div>`).join('') + (l.length > 6 ? `<div class="dim">and ${l.length - 6} more</div>` : ''); }; // the same words are read once
function letters() {
  const L = letterList(), shown = L.length > 6 ? L.slice(0, 5) : L, env = (x, n) => `<button class="${x[1]}" data-letter="${x[0]}" data-tip="${esc(`<b>${x[2][0].toUpperCase() + x[2].slice(1)}</b><br><span class="dim">Click to read, right click to put it away.</span>`)}" onclick="A.letter('${x[0]}',this)" oncontextmenu="event.preventDefault();A.putAway('${x[0]}')" aria-label="${esc(x[2])}">${n ? `<i>${n}</i>` : ''}</button>`;
  return shown.map(x => env(x, x[3] > 1 ? x[3] : '')).join('') + (L.length > 6 ? `<button class="war" onclick="A.letter('more',this)" aria-label="More letters" data-tip="${L.length - 5} more letters"><i>+${L.length - 5}</i></button>` : '');
}
const slipOff = () => { for (const e of document.querySelectorAll('.k-letter')) e.remove(); };
A.letter = (k, el) => { // the slip lies under its envelope, on whatever screen he looks at
  const open = document.querySelector('.k-letter'), same = open && open.dataset.k === k; slipOff(); if (same) return; const L = letterList(), x = L.find(q => q[0] === k), root = el.closest('.k'), r = el.getBoundingClientRect(), d = document.createElement('div'); if (!x && k !== 'more') return; $('tip').style.display = 'none'; careSeen(k);
  // beside an open town it is the second slip: the town's own second slip and the list of armies are put away, and it lies to the right of the town, not over it
  let left = r.left; const town = $('modal').style.display !== 'flex' && document.querySelector('#panel .k-town'); if (town) { if (TW.open) { TW.open = ''; renderPanel(); } if (V.alist) { V.alist = false; renderTop(); } left = Math.max(left, document.querySelector('#panel .k-town').getBoundingClientRect().right + 10); }
  d.className = 'k-slip k-letter hit'; d.dataset.k = k; d.style.left = left + 'px'; d.style.top = r.bottom + 10 + 'px';
  d.innerHTML = x ? `<div class="t">${x[2][0].toUpperCase() + x[2].slice(1)}</div><div class="k-lt">${typeof x[4] === 'function' ? x[4]() : x[4]}</div><button class="act" onclick="slipOff();${esc(x[5][1])}">${x[5][0]}</button>` : `<div class="t">More letters</div>${L.slice(5).map(q => `<button class="go" onclick="slipOff();${esc(q[5][1])}">${q[2][0].toUpperCase() + q[2].slice(1)}</button>`).join('')}`;
  root.appendChild(d);
};
// in the first year of a new game a letter opens by itself, one at a time and only over the bare map: first the news of the season, then the first matter in order; the next one waits until this one is dealt with
const NEWS = ['loss', 'good', 'note', 'road'], lettersOwn = () => { try { return localStorage.getItem('kh_letters') !== '0'; } catch (e) { return true; } };
let selfT = 0; const letterSoon = ms => { clearTimeout(selfT); if (started && G && firstYear() && lettersOwn()) selfT = setTimeout(letterSelf, ms || 350); };
function letterSelf() {
  if (!started || !G || G.over) return; if (Math.max(turning, holdTill) > performance.now() || Object.keys(anims).length) { letterSoon(500); return; }
  if (G.pend.length || G.reports.length || $('modal').style.display === 'flex' || $('curtain') || V.army || V.sel != null || V.vill != null || V.place || V.alist || GOAL || document.querySelector('.k-letter')) return; // refresh and pump call again
  const o = G.flags.own || (G.flags.own = { seen: {} }), L = letterList(), news = G.turn && o.news !== G.turn && L.find(x => NEWS.includes(x[0])); let x = news;
  if (news) o.news = G.turn;
  else {
    const last = L.find(q => q[0] === o.k); if (o.t === G.turn && (String((V.read || {})[o.k]).startsWith(G.turn + ':') || last && last[3] >= o.n)) return; // still to be done, or put away by his hand
    x = L.find(q => !NEWS.includes(q[0]) && !o.seen[q[0]]); if (!x) return; o.seen[x[0]] = 1; o.k = x[0]; o.n = x[3]; o.t = G.turn;
  }
  const el = document.querySelector(`#top [data-letter="${x[0]}"]`); if (el) A.letter(x[0], el);
}
A.putAway = k => { const x = letterList().find(q => q[0] === k); if (!x) return; (V.read || (V.read = {}))[k] = G.turn + ':' + x[3]; careSeen(k); slipOff(); $('tip').style.display = 'none'; for (const e of document.querySelectorAll('.k-letters')) e.innerHTML = letters(); };
window.addEventListener('resize', slipOff); window.addEventListener('pointerdown', e => { if (!e.target.closest || !e.target.closest('.k-letter,.k-letters')) slipOff(); }, true);
// ---------- the list of armies ----------
function armySlip() {
  const as = armiesOf(G.player); return `<div class="k-slip k-alist hit"><div class="t">Armies</div>${as.map(a => { const g = a.gen && G.chars[a.gen], men = a.units.reduce((t, u) => t + u.men, 0); return `<button class="${a.id === V.army ? 'on' : ''} ${a.mp >= 6 ? '' : 'spent'}" onclick="A.selArmy('${a.id}')"><span class="k-row"><b>${a.join ? 'Recruits' : g ? esc(g.n) : 'No general'}</b><b>${bigNum(men)}</b></span><small>${a.city != null ? 'in' : 'near'} ${esc(W.P[a.p].name)}${a.join ? ', on their way' : a.dest ? ', marching' : ''}</small><u><i style="width:${clamp(a.mp / Math.max(1, armyMP(a)) * 100, 0, 100)}%"></i></u></button>`; }).join('') || '<div class="dim">We have no army in the field.</div>'}</div>`;
}
A.showArmies = () => { const w = $('modal').style.display === 'flex'; if (w) closeModal(); V.alist = w || !V.alist; if (V.alist) TW.open = ''; refresh(); if (w) pump(); };
// ---------- the strip itself, the small map, the seal ----------
function renderTop() { const sl = document.querySelector('#top .k-letter'); $('top').innerHTML = kFrame(V.alist ? 'arm' : '', V.army && G.armies[V.army] && G.armies[V.army].f === G.player ? 'arm' : V.sel != null && G.prov[V.sel].o === G.player ? 'realm' : '') + (V.alist ? armySlip() : ''); if (sl) $('top').appendChild(sl); }
function renderHud() {
  const ar = V.army && G.armies[V.army]; if (V.army && !ar) V.army = null; const lg = modeLegend(), on = MODES.find(m => m[0] === V.mode);
  $('modes').className = 'k-modes sh' + (lg ? ' show' : ''); $('modes').innerHTML = `<div class="k-word">${MODES.map(m => `<button class="${V.mode === m[0] ? 'btn on' : ''}" onclick="A.mode('${m[0]}')" data-tip="${esc(`<b>${m[1]}</b><br>${m[4]}<br><span class="dim">Key ${m[3]}</span>`)}">${m[1]}</button>`).join('')}</div>${lg ? `<div class="legend" aria-label="${on ? on[1] : ''}">${lg}</div>` : ''}`;
  if (!$('endw').firstChild) $('endw').innerHTML = kSeal();
  if (GOAL && GOAL.a !== V.army) osOff(); $('armyw').innerHTML = ar ? armyWin(ar) : '';
}
