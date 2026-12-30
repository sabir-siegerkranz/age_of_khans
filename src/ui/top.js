'use strict';
// ===================== WHAT THE STRIP SAYS: the reasons behind its figures, the news of the roads, the end of the season (the strip itself: hud.js) =====================
function topTips() { // what stands behind the figures of the top bar, ready for data-tip
  const me = G.player, fs = F(me), inc = income(me), r = ruler(me);
  const row = (l, v, cls) => `<tr class="${cls || ''}"><td>${esc(l)}</td><td style="text-align:right">${v}</td></tr>`, sg = v => (v >= 0 ? '+' : '−') + Math.abs(v).toFixed(1);
  const goldTip = `<b>Treasury, per season</b><table>${row('Taxes', sg(inc.tax))}${row('Villages', sg(inc.res))}${row('Trade (' + partners(me) + ' partners)', sg(inc.trade))}${row('Court revenues', sg(inc.base))}${inc.lost >= .5 ? row('Stolen in the beylerbeyliks', sg(-inc.lost), 'bad') : ''}${inc.kept >= .5 ? row('Left to the beylerbeys', sg(-inc.kept)) : ''}${inc.tribIn ? row('Tribute from vassals', sg(inc.tribIn)) : ''}${inc.tribOut ? row('Tribute to ' + fname(fs.over), sg(-inc.tribOut), 'bad') : ''}${row('Army upkeep', sg(-inc.up), 'bad')}${row('Stipends', sg(-inc.sal), 'bad')}${inc.est ? row('Payments to the estates', sg(-inc.est), 'bad') : ''}${inc.art ? row('Our protégés', sg(-inc.art), 'bad') : ''}${(x => Math.abs(x) >= .1 ? row(x > 0 ? 'Own coin and custom' : 'Hard times', sg(x), x < 0 ? 'bad' : '') : '')(inc.net - (inc.tax + inc.res + inc.trade + inc.base - (inc.lost || 0) - (inc.kept || 0) + (inc.tribIn || 0) - (inc.tribOut || 0) - inc.up - inc.sal - (inc.est || 0) - (inc.art || 0)))}${row('Net', sg(inc.net), 'tot')}</table>`;
  if (!G.est && G.player) estAll(); const knowTip = `${unesc(sumTip('Knowledge', knowWhy(me), 'Each season', 1))}${fs.res ? `Studying <b>${esc(TI(fs.res).n)}</b>${techSpeed(me, fs.res) < 1 ? ` <span class="bad">at ×${techSpeed(me, fs.res)} speed: no source for this foreign art</span>` : ''}` : '<span class="bad">Nothing is being studied.</span>'}`;
  const pw = presWhy(me), presTip = `${pw.parts.length ? unesc(sumTip('Prestige', pw, 'The next new year', 1)) : '<b>Prestige</b><br>'}<span class="dim">Earned by victories, conquests, new buildings, new arts and the deeds of your Chronicle; a little each year for the size of the realm and the splendour of the court.<br>It steadies the loyalty of your courtiers and counts toward the final reckoning.</span>`;
  return { gold: esc(goldTip), know: esc(knowTip), pres: esc(presTip), who: esc('<b>' + fname(me) + '</b><br>' + (r ? r.n + ', ' + titleOf(me) : '') + (fs.over ? '<br>Vassal of ' + fname(fs.over) : '') + natHtml(me)) };
}
function idleCanBuild(p) { for (const b in BUILD) if (!canBuild(p, b)) return true; return false; }
function renderPanel() {
  const me = G.player, el = $('panel'), ar = V.army && G.armies[V.army];
  if (V.sel != null && !ar) { const st = el.dataset.p === String(V.sel) ? el.scrollTop : 0; el.style.display = 'block'; el.dataset.p = V.sel; el.innerHTML = `<button class="xbtn" onclick="A.desel()" data-tip="Close (Esc)">${IC.close}</button>` + provHtml(V.sel); el.scrollTop = st; } else { el.style.display = 'none'; el.dataset.p = ''; }
  $('game').classList.toggle('withpanel', el.style.display === 'block');
}
// in a quiet season the caravans still bring word of the neighbours
function worldNews() {
  if (!G.player || !alive(G.player)) return ''; const my = fname(G.player), N = new Set(neighborsOf(G.player)); for (const f of [...N]) if (f !== 'ind') for (const g of neighborsOf(f)) N.add(g); N.delete('ind'); N.delete(G.player);
  const nm = [...N].map(fname), seen = new Set(G.notes.map(x => x.m)), L = G.log.filter(l => l.t >= G.turn - 1 && l.c === 'war' && !l.m.includes(my) && !seen.has(l.m) && nm.some(n => l.m.includes(n)) && !/^We |^Our | ours|to us/.test(l.m)), top = L.filter(l => /declares war|has taken/.test(l.m)).concat(L.filter(l => !/declares war|has taken/.test(l.m))).slice(0, Math.max(0, 4 - G.notes.length));
  return top.length ? `<div class="lsub">Word from the roads</div>` + top.map(l => `<div class="dim">${l.m}</div>`).join('') : '';
}
const newsRank = x => /We have lost|captured and put to death|has declared war on us/.test(x.m) ? 0 : x.c === 'bad' || x.c === 'war' ? 1 : 2; // losses first, then the other bad news, the rest after them; the newest on top

A.endTurn = () => {
  if (!G || G.over || $('modal').style.display === 'flex') return; const me = G.player;
  if (G.reports.length || G.pend.length) { for (const k in anims) delete anims[k]; reqDraw(); pump(); if ($('modal').style.display === 'flex') return; } // what has happened is read before the next season begins
  if (!F(me).res && !G.flags.resWarned) { G.flags.resWarned = 1; modal('<h2>Nothing is being studied</h2><p>Your scribes are idle. Choose something to learn in the Knowledge window.</p>', [['Open Knowledge', () => A.tech()], ['End the season anyway', () => A.endTurn()]]); return; }
  $('busy').style.display = 'flex';
  setTimeout(() => { const before = {}; for (const id in G.armies) before[id] = [G.armies[id].x, G.armies[id].y]; try { endTurn(); save('auto'); gfxSeason(G.season); } catch (e) { console.error(e); toast('Error: ' + e.message); } $('busy').style.display = 'none'; if (V.army && !G.armies[V.army]) V.army = null; V.reachKey = null; mapDirty = true; let any = false; for (const id in G.armies) { const a = G.armies[id], b = before[id]; if (b && Math.hypot(a.x - b[0], a.y - b[1]) > 5) { startAnim(id, [b, [a.x, a.y]]); anims[id].dur = 700; any = true; } } refresh(); if (any) setTimeout(pump, 760); else pump(); }, 20);
};
