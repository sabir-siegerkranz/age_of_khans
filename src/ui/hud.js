'use strict';
// ===================== THE STRIP OVER THE MAP: letters that ask for his eye, the list of armies, the small map with its words, the wax of the season =====================
// a letter: [key, war or good, its first line, how many, what the slip says, [word, deed]]; the same matters lie in one envelope
function letterList() {
  const me = G.player, fs = F(me), L = [], add = (k, c, t, n, body, act) => L.push([k, c, t, n, body, act]), ps = provsOf(me), as = armiesOf(me).filter(a => !a.join), nm = p => esc(W.P[p].name), few = (l, f) => { const m = new Map(); for (const x of l) { const n = f(x); m.set(n, (m.get(n) || 0) + 1); } const w = [...m].map(([n, k]) => k > 1 ? `${n} (${k})` : n), more = [...m].slice(5).reduce((t, x) => t + x[1], 0); return w.slice(0, 5).join(', ') + (more ? ` and ${more} more` : ''); }; // one place is named once, with how many wait there
  const sg = ps.filter(p => G.prov[p].siege), en = enemiesOf(me), hungry = as.filter(a => unitsIn(a.p, me) > supplyOf(a.p, me)), idle = ps.filter(p => !G.prov[p].q && !G.prov[p].siege && idleCanBuild(p)), emp = emptyOffices(), until = e => G.swar[K(me, e)] > G.turn ? `, until the treaty of ${1748 + (G.swar[K(me, e)] >> 2)}` : '';
  if (sg.length) add('siege', 'war', sg.length > 1 ? `${numWord(sg.length)} of our towns are under siege` : `${nm(sg[0])} is under siege`, sg.length, sg.map(p => `${nm(p)}: ${esc(fname(G.prov[p].siege.f))} at the walls, season ${G.prov[p].siege.t} of ${siegeNeed(p)}.`).join('<br>'), ['Go to the walls', `A.selProv(${sg[0]})`]);
  const dg = dangers(); if (dg.length) add('danger', 'war', dg.length > 1 ? `${numWord(dg.length)} of our towns may fall this season` : `${nm(dg[0].p)} may fall this season`, dg.length, dg.slice(0, 5).map(dangerRow).join(''), ['See the town', `A.selProv(${dg[0].p})`]);
  if (en.length) add('war', 'war', `We are at war with ${en.length === 1 ? esc(fname(en[0])) : numWord(en.length) + ' realms'}`, en.length, en.map(e => esc(fname(e)) + until(e)).join('<br>'), ['Send word', `A.diplo('${en[0]}')`]);
  if (hungry.length) add('hunger', 'war', 'Our men go hungry', hungry.length, `Near ${few(hungry, a => nm(a.p))} there is not enough bread for all who stand there.`, ['Go to them', `A.selArmy('${hungry[0].id}')`]);
  const loss = G.notes.filter(x => x.c === 'bad' || x.c === 'war'); if (loss.length) add('loss', 'war', 'Bad news this season', loss.length, noteLines(loss), ['The whole season', 'A.chron()']);
  if (!fs.res) add('res', 'war', 'Nothing is being studied', 1, 'The scribes sit idle and the lamp still burns.', ['Choose what to learn', 'A.tech()']);
  if (idle.length) add('idle', 'war', idle.length === 1 ? `${nm(idle[0])} is building nothing` : `${numWord(idle.length)} towns are building nothing`, idle.length, `The masons wait in ${few(idle, nm)}.`, ['See them', "RV.lp='build';RV.men=false;A.realm('prov','idle')"]);
  if (emp.length) add('post', 'war', emp.length === 1 ? 'One office stands empty' : `${numWord(emp.length)} offices stand empty`, emp.length, `${few(emp, x => x[0] === 'heir' ? 'no heir is named' : x[0] === 'army' ? `the army near ${nm(x[1].p)}` : nm(x[1]))}.`, ['To the offices', "A.realm('off')"]);
  const good = G.notes.filter(x => x.c === 'good'), other = G.notes.filter(x => !['good', 'bad', 'war'].includes(x.c)), roads = worldNews(); if (good.length) add('good', 'good', 'Good news this season', good.length, noteLines(good), ['The whole season', 'A.chron()']);
  if (other.length) add('note', 'good', 'Word of the season', other.length, noteLines(other), ['The whole season', 'A.chron()']); if (roads) add('road', 'good', 'Word from the roads', 1, roads.replace(/<div class="lsub">.*?<\/div>/, ''), ['The whole season', 'A.chron()']);
  return L.filter(x => (V.read || {})[x[0]] !== G.turn + ':' + x[3]);
}
const noteLines = all => { const seen = {}, l = all.filter(x => !seen[x.m] && (seen[x.m] = 1)); return l.slice().reverse().sort((a, b) => newsRank(a) - newsRank(b)).slice(0, 6).map(x => x.a || x.p != null ? `<button class="go" onclick="${x.a ? `A.selArmy('${x.a}')` : `A.selProv(${x.p})`}">${x.m}</button>` : `<div>${x.m}</div>`).join('') + (l.length > 6 ? `<div class="dim">and ${l.length - 6} more</div>` : ''); }; // the same words are read once
function letters() {
  const L = letterList(), shown = L.length > 6 ? L.slice(0, 5) : L, env = (x, n) => `<button class="${x[1]}" data-letter="${x[0]}" data-tip="${esc(`<b>${x[2][0].toUpperCase() + x[2].slice(1)}</b><br><span class="dim">Click to read, right click to put it away.</span>`)}" onclick="A.letter('${x[0]}',this)" oncontextmenu="event.preventDefault();A.putAway('${x[0]}')" aria-label="${esc(x[2])}">${n ? `<i>${n}</i>` : ''}</button>`;
  return shown.map(x => env(x, x[3] > 1 ? x[3] : '')).join('') + (L.length > 6 ? `<button class="war" onclick="A.letter('more',this)" aria-label="More letters" data-tip="${L.length - 5} more letters"><i>+${L.length - 5}</i></button>` : '');
}
const slipOff = () => { for (const e of document.querySelectorAll('.k-letter')) e.remove(); };
A.letter = (k, el) => { // the slip lies under its envelope, on whatever screen he looks at
  const open = document.querySelector('.k-letter'), same = open && open.dataset.k === k; slipOff(); if (same) return; const L = letterList(), x = L.find(q => q[0] === k), root = el.closest('.k'), r = el.getBoundingClientRect(), d = document.createElement('div'); if (!x && k !== 'more') return; $('tip').style.display = 'none';
  d.className = 'k-slip k-letter hit'; d.dataset.k = k; d.style.left = r.left + 'px'; d.style.top = r.bottom + 10 + 'px';
  d.innerHTML = x ? `<div class="t">${x[2][0].toUpperCase() + x[2].slice(1)}</div><div class="k-lt">${x[4]}</div><button class="act" onclick="slipOff();${esc(x[5][1])}">${x[5][0]}</button>` : `<div class="t">More letters</div>${L.slice(5).map(q => `<button class="go" onclick="slipOff();${esc(q[5][1])}">${q[2][0].toUpperCase() + q[2].slice(1)}</button>`).join('')}`;
  root.appendChild(d);
};
// in the first year of a new game a letter opens by itself, one at a time and only over the bare map: first the news of the season, then the first matter in order; the next one waits until this one is dealt with
const NEWS = ['loss', 'good', 'note', 'road'], lettersOwn = () => { try { return localStorage.getItem('kh_letters') !== '0'; } catch (e) { return true; } };
let selfT = 0; const letterSoon = ms => { clearTimeout(selfT); if (started && G && G.flags.first && G.turn < 4 && lettersOwn()) selfT = setTimeout(letterSelf, ms || 350); };
function letterSelf() {
  if (!started || !G || G.over) return; if (turning > performance.now() || Object.keys(anims).length) { letterSoon(500); return; }
  if (G.pend.length || G.reports.length || $('modal').style.display === 'flex' || $('curtain') || V.army || V.sel != null || V.vill != null || V.alist || GOAL || document.querySelector('.k-letter')) return; // refresh and pump call again
  const o = G.flags.own || (G.flags.own = { seen: {} }), L = letterList(), news = G.turn && o.news !== G.turn && L.find(x => NEWS.includes(x[0])); let x = news;
  if (news) o.news = G.turn;
  else {
    const last = L.find(q => q[0] === o.k); if (o.t === G.turn && (String((V.read || {})[o.k]).startsWith(G.turn + ':') || last && last[3] >= o.n)) return; // still to be done, or put away by his hand
    x = L.find(q => !NEWS.includes(q[0]) && !o.seen[q[0]]); if (!x) return; o.seen[x[0]] = 1; o.k = x[0]; o.n = x[3]; o.t = G.turn;
  }
  const el = document.querySelector(`#top [data-letter="${x[0]}"]`); if (el) A.letter(x[0], el);
}
A.putAway = k => { const x = letterList().find(q => q[0] === k); if (!x) return; (V.read || (V.read = {}))[k] = G.turn + ':' + x[3]; slipOff(); $('tip').style.display = 'none'; for (const e of document.querySelectorAll('.k-letters')) e.innerHTML = letters(); };
window.addEventListener('resize', slipOff); window.addEventListener('pointerdown', e => { if (!e.target.closest || !e.target.closest('.k-letter,.k-letters')) slipOff(); }, true);
// ---------- the list of armies ----------
function armySlip() {
  const as = armiesOf(G.player); return `<div class="k-slip k-alist hit"><div class="t">Armies</div>${as.map(a => { const g = a.gen && G.chars[a.gen], men = a.units.reduce((t, u) => t + u.men, 0); return `<button class="${a.id === V.army ? 'on' : ''} ${a.mp >= 6 ? '' : 'spent'}" onclick="A.selArmy('${a.id}')"><span class="k-row"><b>${a.join ? 'Recruits' : g ? esc(g.n) : 'No general'}</b><b>${bigNum(men)}</b></span><small>${a.city != null ? 'in' : 'near'} ${esc(W.P[a.p].name)}${a.join ? ', on their way' : a.dest ? ', marching' : ''}</small><u><i style="width:${clamp(a.mp / Math.max(1, armyMP(a)) * 100, 0, 100)}%"></i></u></button>`; }).join('') || '<div class="dim">We have no army in the field.</div>'}</div>`;
}
A.showArmies = () => { const w = $('modal').style.display === 'flex'; if (w) closeModal(); V.alist = w || !V.alist; refresh(); if (w) pump(); };
// ---------- the strip itself, the small map, the seal ----------
function renderTop() { const sl = document.querySelector('#top .k-letter'); $('top').innerHTML = kFrame(V.alist ? 'arm' : '', V.army && G.armies[V.army] && G.armies[V.army].f === G.player ? 'arm' : V.sel != null && G.prov[V.sel].o === G.player ? 'realm' : '') + (V.alist ? armySlip() : ''); if (sl) $('top').appendChild(sl); }
function renderHud() {
  const ar = V.army && G.armies[V.army]; if (V.army && !ar) V.army = null; const lg = modeLegend(), on = MODES.find(m => m[0] === V.mode);
  $('modes').className = 'k-modes sh' + (lg ? ' show' : ''); $('modes').innerHTML = `<div class="k-word">${MODES.map(m => `<button class="${V.mode === m[0] ? 'btn on' : ''}" onclick="A.mode('${m[0]}')" data-tip="${esc(`<b>${m[1]}</b><br>${m[4]}<br><span class="dim">Key ${m[3]}</span>`)}">${m[1]}</button>`).join('')}</div>${lg ? `<div class="legend" aria-label="${on ? on[1] : ''}">${lg}</div>` : ''}`;
  if (!$('endw').firstChild) $('endw').innerHTML = kSeal();
  if (GOAL && GOAL.a !== V.army) osOff(); $('armyw').innerHTML = ar ? armyWin(ar) : '';
}
