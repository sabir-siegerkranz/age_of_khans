'use strict';
// ===================== THE SCREEN OF THE GAME: the top bar, the buttons of the map, the side panel, the news, the end of the season =====================
function topTips() { // what stands behind the figures of the top bar, ready for data-tip
  const me = G.player, fs = F(me), inc = income(me), r = ruler(me);
  const row = (l, v, cls) => `<tr class="${cls || ''}"><td>${esc(l)}</td><td style="text-align:right">${v}</td></tr>`, sg = v => (v >= 0 ? '+' : '−') + Math.abs(v).toFixed(1);
  const goldTip = `<b>Treasury, per season</b><table>${row('Taxes', sg(inc.tax))}${row('Villages', sg(inc.res))}${row('Trade (' + partners(me) + ' partners)', sg(inc.trade))}${row('Court revenues', sg(inc.base))}${inc.lost >= .5 ? row('Stolen in the beylerbeyliks', sg(-inc.lost), 'bad') : ''}${inc.kept >= .5 ? row('Left to the beylerbeys', sg(-inc.kept)) : ''}${inc.tribIn ? row('Tribute from vassals', sg(inc.tribIn)) : ''}${inc.tribOut ? row('Tribute to ' + fname(fs.over), sg(-inc.tribOut), 'bad') : ''}${row('Army upkeep', sg(-inc.up), 'bad')}${row('Stipends', sg(-inc.sal), 'bad')}${inc.est ? row('Payments to the estates', sg(-inc.est), 'bad') : ''}${inc.art ? row('Our protégés', sg(-inc.art), 'bad') : ''}${(x => Math.abs(x) >= .1 ? row(x > 0 ? 'Own coin and custom' : 'Hard times', sg(x), x < 0 ? 'bad' : '') : '')(inc.net - (inc.tax + inc.res + inc.trade + inc.base - (inc.lost || 0) - (inc.kept || 0) + (inc.tribIn || 0) - (inc.tribOut || 0) - inc.up - inc.sal - (inc.est || 0) - (inc.art || 0)))}${row('Net', sg(inc.net), 'tot')}</table>`;
  if (!G.est && G.player) estAll(); const knowTip = `${unesc(sumTip('Knowledge', knowWhy(me), 'Each season', 1))}${fs.res ? `Studying <b>${esc(TI(fs.res).n)}</b>${techSpeed(me, fs.res) < 1 ? ` <span class="bad">at ×${techSpeed(me, fs.res)} speed: no source for this foreign art</span>` : ''}` : '<span class="bad">Nothing is being studied.</span>'}`;
  const pw = presWhy(me), presTip = `${pw.parts.length ? unesc(sumTip('Prestige', pw, 'The next new year', 1)) : '<b>Prestige</b><br>'}<span class="dim">Earned by victories, conquests, new buildings, new arts and the deeds of your Chronicle; a little each year for the size of the realm and the splendour of the court.<br>It steadies the loyalty of your courtiers and counts toward the final reckoning.</span>`;
  return { gold: esc(goldTip), know: esc(knowTip), pres: esc(presTip), who: esc('<b>' + fname(me) + '</b><br>' + (r ? r.n + ', ' + titleIn(me) : '') + (fs.over ? '<br>Vassal of ' + fname(fs.over) : '') + natHtml(me)) };
}
function renderTop() {
  const me = G.player, fs = F(me), inc = income(me), r = ruler(me), en = enemiesOf(me), T = topTips();
  const ps = provsOf(me), as = armiesOf(me), idle = ps.filter(p => !G.prov[p].q && !G.prov[p].siege && idleCanBuild(p)).length;
  const alerts = (!fs.res ? `<div class="stat alert" onclick="A.tech()" data-tip="${esc('<b>Nothing is being studied.</b><br>The scribes are idle. Click to choose what to learn.')}">${IC.scroll}<b>!</b></div>` : '') + (idle ? `<div class="stat alert soft" onclick="A.realm('prov','idle')" data-tip="${esc('<b>' + idle + ' town' + (idle > 1 ? 's' : '') + ' with nothing in hand</b><br>They could be building. Click to see them.')}">${IC.hammer}<b>${idle}</b></div>` : '');
  $('top').innerHTML = `<div class="who" onclick="A.realm()" data-tip="${T.who}"><img class="tflag" src="${flagURL(me)}"><div><b>${esc(fname(me).length > 21 ? fname(me).replace(/^(United Kingdom|Kingdom|Principality|Shamkhalate|Grand Principality) of /, "") : fname(me))}</b><span class="dim">${r ? esc(r.n) : ''}${fs.over ? ' · vassal of ' + esc(fname(fs.over)) : ''}</span></div></div>
  <div class="stat" data-tip="${T.gold}" onclick="A.realm('fin')">${IC.coin}<b>${r0(fs.gold)}</b><span class="${inc.net >= 0 ? 'good' : 'bad'}">${inc.net >= 0 ? '+' : ''}${r0(inc.net)}</span></div>
  <div class="stat" data-tip="${T.know}" onclick="A.tech()">${IC.scroll}<b>+${knowRate(me).toFixed(1)}</b>${fs.res ? `<span class="dim">${r0((fs.tp[fs.res] || 0) / TI(fs.res).cost * 100)}%</span>` : ''}</div>
  <div class="stat" data-tip="${T.pres}">${IC.crown}<b>${r0(fs.pres)}</b></div>
  ${en.length ? `<div class="stat war" data-tip="${esc('<b>At war with</b><br>' + en.map(e => fname(e) + (G.swar[K(me, e)] > G.turn ? ' — until the treaty of ' + (1748 + (G.swar[K(me, e)] >> 2)) : '')).join('<br>'))}" onclick="A.diplo('${en[0]}')">${IC.swords}${en.slice(0, 4).map(e => `<img class="mflag" src="${flagURL(e)}">`).join('')}${en.length > 4 ? '<b>+' + (en.length - 4) + '</b>' : ''}</div>` : ''}${alerts}
  <div class="tnav">${STATE_KEYS.map(k => `<button onclick="A.${k[0]}()" data-tip="${esc('<b>' + k[1] + '</b> — ' + k[4] + '<br><span class=dim>Key ' + k[2] + ' or ' + k[3].slice(5) + '</span>')}"><span>${k[1]}</span><kbd>${k[2]}</kbd></button>`).join('')}</div>
  <div class="sp"></div>
  <div class="tarm ${V.alist ? 'on' : ''}" onclick="A.alist()" data-tip="${esc('<b>Our armies</b><br>Click for the list. Space selects the next army that can still march.')}">${IC.banner}<b>${as.filter(a => !a.join).length}</b><span class="dim">${as.filter(a => a.mp >= 6 && !a.join).length} can march</span></div>
  <button class="tsys" onclick="A.menu()" data-tip="Save, load, graphics">Menu</button><button class="tsys q" onclick="A.help()" data-tip="How to play (H)">?</button>
  ${V.alist ? `<div id="alist">${as.length ? as.map(a => { const g = a.gen && G.chars[a.gen], men = a.units.reduce((t, u) => t + u.men, 0); return `<div class="arow ${a.id === V.army ? 'on' : ''} ${a.mp >= 6 ? '' : 'spent'}" onclick="A.selArmy('${a.id}')"><b>${a.units.length}</b><span>${a.city != null ? 'in ' : 'near '}${W.P[a.p].name}<br><span class="dim">${a.join ? 'recruits on their way' : g ? esc(g.n) : 'no general'} · ${men} men${a.dest ? ' · marching' : ''}</span></span><i style="width:${clamp(a.mp / Math.max(1, armyMP(a)) * 100, 0, 100)}%"></i></div>`; }).join('') : '<div class="dim" style="padding:8px">We have no army in the field.</div>'}</div>` : ''}`;
  const nv = document.querySelector('#top .tnav'); $('top').className = ''; if (nv && (nv.scrollWidth > nv.clientWidth + 1 || $('top').scrollWidth > innerWidth + 1)) $('top').className = 'tight'; // many wars take room: the hints of keys give way first
}
A.alist = () => { V.alist = !V.alist; renderTop(); };
function idleCanBuild(p) { for (const b in BUILD) if (!canBuild(p, b)) return true; return false; }
function renderHud() {
  const me = G.player, ar = V.army && G.armies[V.army]; if (V.army && !ar) V.army = null;
  const lg = modeLegend();
  $('modes').innerHTML = MODES.map(m => `<button class="${V.mode === m[0] ? 'on' : ''}" onclick="A.mode('${m[0]}')" data-tip="${esc('<b>' + m[1] + '</b> — ' + m[4] + '<br><span class=dim>Key ' + m[3] + '</span>')}"><kbd>${m[3]}</kbd>${m[1]}</button>`).join('') + (lg ? `<div class="legend">${lg}</div>` : '');
  $('endw').innerHTML = `<button class="pri endb" onclick="A.endTurn()" data-tip="${esc('<b>End the season</b><br>Armies with standing orders march on, towns build, the year turns.<br><span class=dim>Key Enter</span>')}"><span class="season s${G.season}">${['❀', '☀', '❦', '❄'][G.season]}</span><span><b>${SEASONS[G.season]} ${G.year}</b><br>End season ▸</span></button>`;
  const w = $('armyw'); if (ar) { w.style.display = 'flex'; const v = themeVars(courtStyle(ar.f)); for (const k in v) w.style.setProperty(k, v[k]); const sc = w.dataset.a === ar.id && w.querySelector('.awbody') ? w.querySelector('.awbody').scrollTop : 0; w.dataset.a = ar.id; w.innerHTML = armyWin(ar); if (sc) w.querySelector('.awbody').scrollTop = sc; } else w.style.display = 'none';
  $('game').classList.toggle('witharmy', !!ar);
}
function renderPanel() {
  const me = G.player, el = $('panel'), ar = V.army && G.armies[V.army];
  if (V.sel != null && !ar) { const st = el.dataset.p === String(V.sel) ? el.scrollTop : 0; el.style.display = 'block'; el.dataset.p = V.sel; el.innerHTML = `<button class="xbtn" onclick="A.desel()" data-tip="Close (Esc)">${IC.close}</button>` + provHtml(V.sel); el.scrollTop = st; } else { el.style.display = 'none'; el.dataset.p = ''; }
  $('game').classList.toggle('withpanel', el.style.display === 'block');
}
function renderLog() { const n = G.notes.length, el = $('log'); el.className = V.logOpen ? '' : 'shut'; el.innerHTML = `<div class="lhead" onclick="V.logOpen=!V.logOpen;renderLog()"><span>This season${n ? ' · ' + n : ''}</span><span>${V.logOpen ? '▾' : '▸'}</span></div>` + (V.logOpen ? `<div class="lbody">${G.notes.slice(-40).reverse().sort((a, b) => newsRank(a) - newsRank(b)).map(x => `<div class="${x.c}${x.a || x.p != null ? ' go' : ''}"${x.a ? ` onclick="A.selArmy('${x.a}')"` : x.p != null ? ` onclick="A.selProv(${x.p})"` : ''}>${x.m}</div>`).join('') || '<div class="dim">All is quiet in our lands.</div>'}${worldNews()}</div>` : ''); const b = el.querySelector('.lbody'); if (b) b.scrollTop = 0; }
// in a quiet season the caravans still bring word of the neighbours
function worldNews() {
  if (!G.player || !alive(G.player)) return ''; const my = fname(G.player), N = new Set(neighborsOf(G.player)); for (const f of [...N]) if (f !== 'ind') for (const g of neighborsOf(f)) N.add(g); N.delete('ind'); N.delete(G.player);
  const nm = [...N].map(fname), seen = new Set(G.notes.map(x => x.m)), L = G.log.filter(l => l.t >= G.turn - 1 && l.c === 'war' && !l.m.includes(my) && !seen.has(l.m) && nm.some(n => l.m.includes(n)) && !/^We |^Our | ours|to us/.test(l.m)), top = L.filter(l => /declares war|has taken/.test(l.m)).concat(L.filter(l => !/declares war|has taken/.test(l.m))).slice(0, Math.max(0, 4 - G.notes.length));
  return top.length ? `<div class="lsub">Word from the roads</div>` + top.map(l => `<div class="dim">${l.m}</div>`).join('') : '';
}
const newsRank = x => /We have lost|captured and put to death|has declared war on us/.test(x.m) ? 0 : x.c === 'bad' || x.c === 'war' ? 1 : 2; // losses first, then the other bad news, the rest after them; the newest on top

let turning = 0; // one press, one season: until this moment the seal, the key and the button do nothing
A.endTurn = () => {
  if (!G || G.over || $('modal').style.display === 'flex' || performance.now() < turning) return; const me = G.player;
  if (G.reports.length || G.pend.length) { for (const k in anims) delete anims[k]; reqDraw(); pump(); if ($('modal').style.display === 'flex') return; } // what has happened is read before the next season begins
  if (!F(me).res && !G.flags.resWarned) { G.flags.resWarned = 1; modal('<h2>Nothing is being studied</h2><p>Your scribes are idle. Choose something to learn in the Knowledge window.</p>', [['Open Knowledge', () => A.tech()], ['End the season anyway', () => A.endTurn()]]); return; }
  turning = Infinity; $('busy').style.display = 'flex';
  setTimeout(() => { const before = {}; for (const id in G.armies) before[id] = [G.armies[id].x, G.armies[id].y]; try { endTurn(); save('auto'); gfxSeason(G.season); } catch (e) { console.error(e); toast('Error: ' + e.message); } $('busy').style.display = 'none'; if (V.army && !G.armies[V.army]) V.army = null; V.reachKey = null; mapDirty = true; let any = false; for (const id in G.armies) { const a = G.armies[id], b = before[id]; if (b && Math.hypot(a.x - b[0], a.y - b[1]) > 5) { startAnim(id, [b, [a.x, a.y]]); anims[id].dur = 700; any = true; } } refresh(); if (any) setTimeout(pump, 760); else pump(); turning = performance.now() + 700; }, 20);
};
