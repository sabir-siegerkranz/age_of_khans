'use strict';
// ===================== WHAT THE STRIP SAYS: the reasons behind its figures, the news of the roads, the end of the season (the strip itself: hud.js) =====================
function topTips() { // what stands behind the figures of the top bar, ready for data-tip
  const me = G.player, fs = F(me), inc = income(me), r = ruler(me);
  const row = (l, v, cls) => `<tr class="${cls || ''}"><td>${esc(l)}</td><td style="text-align:right">${v}</td></tr>`, sg = v => (v >= 0 ? '+' : '−') + Math.abs(v).toFixed(1);
  const goldTip = `<b>Treasury, per season</b><table>${row('Taxes', sg(inc.tax))}${row('Villages', sg(inc.res))}${row('Trade (' + partners(me) + ' partners)', sg(inc.trade))}${row('Court revenues', sg(inc.base))}${inc.lost >= .5 ? row('Stolen in the beylerbeyliks', sg(-inc.lost), 'bad') : ''}${inc.kept >= .5 ? row('Left to the beylerbeys', sg(-inc.kept)) : ''}${inc.tribIn ? row('Tribute from vassals', sg(inc.tribIn)) : ''}${inc.tribOut ? row('Tribute to ' + fname(fs.over), sg(-inc.tribOut), 'bad') : ''}${inc.debtIn ? row('Debts paid back to us', sg(inc.debtIn)) : ''}${inc.debtOut ? row('Payment of our debt', sg(-inc.debtOut), 'bad') : ''}${row('Army upkeep', sg(-inc.up), 'bad')}${row('Stipends', sg(-inc.sal), 'bad')}${inc.est ? row('Payments to the estates', sg(-inc.est), 'bad') : ''}${inc.art ? row('Our protégés', sg(-inc.art), 'bad') : ''}${(x => Math.abs(x) >= .1 ? row(x > 0 ? 'Own coin and custom' : 'Hard times', sg(x), x < 0 ? 'bad' : '') : '')(inc.net - (inc.tax + inc.res + inc.trade + inc.base - (inc.lost || 0) - (inc.kept || 0) + (inc.tribIn || 0) - (inc.tribOut || 0) - inc.up - inc.sal - (inc.est || 0) - (inc.art || 0) + (inc.debtIn || 0) - (inc.debtOut || 0)))}${row('Net', sg(inc.net), 'tot')}</table>`;
  if (!G.est && G.player) estAll(); const knowTip = `${unesc(sumTip('Knowledge', knowWhy(me), 'Each season', 1))}${fs.res ? `Studying <b>${esc(TI(fs.res).n)}</b>${techSpeed(me, fs.res) < 1 ? ` <span class="bad">at ×${techSpeed(me, fs.res)} speed: no source for this foreign art</span>` : ''}` : '<span class="bad">Nothing is being studied.</span>'}`;
  const pw = presWhy(me), presTip = `${pw.parts.length ? unesc(sumTip('Prestige', pw, 'The next new year', 1)) : '<b>Prestige</b><br>'}<span class="dim">Earned by victories, conquests, new buildings, new arts and the deeds of your Chronicle; a little each year for the size of the realm and the splendour of the court.<br>It steadies the loyalty of your courtiers and counts toward the final reckoning.</span>`;
  return { gold: esc(goldTip), know: esc(knowTip), pres: esc(presTip), who: esc('<b>' + fname(me) + '</b><br>' + (r ? r.n + ', ' + titleIn(me) : '') + (fs.over ? '<br>Vassal of ' + fname(fs.over) : '') + natHtml(me)) };
}
function idleCanBuild(p) { for (const b in BUILD) if (!canBuild(p, b)) return true; return false; }
function renderPanel() {
  const el = $('panel'), ar = V.army && G.armies[V.army]; if (V.sel == null || ar) { el.style.display = 'none'; el.dataset.p = ''; el.innerHTML = ''; return; }
  const L = ['.k-town', '.k-town2', '.k-tl'], same = el.dataset.p === String(V.sel), fresh = [!same, !same || el.dataset.o !== TW.open], at = L.map(q => same && el.querySelector(q) ? el.querySelector(q).scrollTop : 0); el.style.display = 'block'; el.dataset.p = V.sel; el.dataset.o = TW.open; el.innerHTML = provHtml(V.sel); townList(); L.forEach((q, i) => { const e = el.querySelector(q); if (!e) return; e.scrollTop = at[i]; if (fresh[i]) e.classList.add('k-rise'); }); // only a slip that has just been opened rises, not one drawn anew
}
// our towns that may fall before the next season. Reckoned anew only when an army, a siege or a wall has changed
function dangers() {
  if (!started || !G.player || G.over || !alive(G.player)) return []; const me = G.player; let k = G.turn + me + enemiesOf(me).join(); for (const id in G.armies) { const a = G.armies[id]; k += `|${id},${r0(a.x)},${r0(a.y)},${r0(a.mp)},${a.units.length},${a.city}`; } for (const p of provsOf(me)) { const s = G.prov[p]; k += `;${p}${s.siege ? s.siege.f + s.siege.t : ''}${s.b.fort || 0}`; }
  if (dangers.g !== G || dangers.k !== k) { dangers.g = G; dangers.k = k; dangers.l = threats(me).filter(t => t.first); } return dangers.l;
}
function dangerWords(t) { // who comes, how strong, and whether our own can be there in time
  const n = esc(W.P[t.p].name), who = esc(theRealm(t.f)), now = t.help.filter(h => !h.when), late = t.help.filter(h => h.when), nm = h => { const a = G.armies[h.id], g = a && a.gen && G.chars[a.gen]; return g ? esc(g.n) : 'our army ' + (a && a.relief && a.city === t.p ? 'at ' : a && a.city != null ? 'in ' : 'near ') + esc(W.P[a.p].name); }, cap = x => x[0].toUpperCase() + x.slice(1);
  // all who reach the town this season give one battle together (relieve() in sim.js), in an open town with its watch beside them; RELIEF: a smaller advantage is no promise
  const own = t.how === 'open' ? t.need : 0, sum = now.reduce((n, h) => n + h.str, 0), L = now.length && own + now[0].str > t.str * RELIEF ? now.slice(0, 1) : now, k = L.length - 1, r = (own + sum) / t.str, A0 = L.length && G.armies[L[0].id], all = f => L.every(h => G.armies[h.id] && f(G.armies[h.id])), here = all(a => a.relief && a.city === t.p), goes = all(a => a.relief && a.city === t.p || a.dest && a.dest.city === t.p); // an army goes only by order: one given earlier is carried out before the enemy moves
  const send = L.length ? `${cap(nm(L[0]))}${k ? ` and ${k > 1 ? numWord(k) + ' more armies' : 'one more army'} of ours` : ''} ${here ? `${k ? 'are' : 'is'} there and will fight when the season ends` : goes ? `${k ? 'are' : 'is'} already on the way and will come in time` : `can come in time if you send ${k ? 'them' : A0.gen && G.chars[A0.gen] ? 'him' : 'it'}`}` : '';
  const aid = !now.length ? late.length ? `${cap(nm(late[0]))} would likely come too late.` : 'No army of ours can come in time.' : r > RELIEF ? `${send}, and that is enough.` : r >= 1 ? `${send}, but it will be a near thing.` : `${send}, but that is not enough.`;
  const what = t.how === 'gates' ? `${now.length ? 'Without help ' : ''}<b>${n}</b> ${fallsBare(siegeLeft(t.p))}: hunger opens its gates to ${who}` : t.how === 'storm' ? `${cap(who)} can storm <b>${n}</b> this season` : `${cap(who)} can take <b>${n}</b> this season: it has no walls`;
  // of an army nobody has counted only its number is told, as from afar: then all the rows speak of men and not of strength, and the words above still come of the true reckoning
  const host = (t.armies || []).map(id => G.armies[id]).filter(Boolean).sort((a, b) => aStr(b) - aStr(a)), come = { f: t.f, units: (t.how === 'open' ? host.slice(0, 1) : host).flatMap(a => a.units) }, seen = !host.length || armyKnown(come), ours = garMen(t.p) + armiesAt(t.p).filter(a => a.f === G.player && !t.help.some(h => h.id === a.id)).reduce((m, a) => m + armyMen(a), 0);
  const tip = esc(`<b>${n} in danger</b><table><tr class="bad"><td>${esc(fname(t.f))}</td><td>${seen ? r0(t.str) : menSaid(come)}</td></tr><tr><td>${seen ? t.how === 'open' ? 'The town' : 'The town and its walls' : 'In the town'}</td><td>${seen ? r0(t.need) : bigNum(ours)}</td></tr>${t.help.slice(0, 4).map(h => `<tr${h.when ? ' class="dim"' : ''}><td>${nm(h)}, ${h.when ? 'next season' : 'in time'}</td><td>${seen || !G.armies[h.id] ? r0(h.str) : bigNum(armyMen(G.armies[h.id]))}</td></tr>`).join('')}</table>${seen ? 'Strength is men, arms and command together.' : 'These are men. Arms, command and walls count as well.'}`);
  return { what, aid, tip };
}
const dangerRow = t => { const d = dangerWords(t); return `<button class="go thr ${t.saved ? '' : 'bad'}" data-tip="${d.tip}" onclick="A.selProv(${t.p})">${d.what}. ${d.aid}</button>`; };
// in a quiet season the caravans still bring word of the neighbours
function worldNews() {
  if (!G.player || !alive(G.player)) return ''; const my = fname(G.player), N = new Set(neighborsOf(G.player)); for (const f of [...N]) if (f !== 'ind') for (const g of neighborsOf(f)) N.add(g); N.delete('ind'); N.delete(G.player);
  const nm = [...N].map(fname), seen = new Set(G.notes.map(x => x.m)), L = G.log.filter(l => l.t >= G.turn - 1 && l.c === 'war' && !l.m.includes(my) && !seen.has(l.m) && nm.some(n => l.m.includes(n)) && !/^We |^Our | ours|to us/.test(l.m)), top = L.filter(l => /declares war|has taken/.test(l.m)).concat(L.filter(l => !/declares war|has taken/.test(l.m))).slice(0, Math.max(0, 4 - G.notes.length));
  return top.length ? `<div class="lsub">Word from the roads</div>` + top.map(l => `<div class="dim">${l.m}</div>`).join('') : '';
}
const goodNews = x => x.c === 'good' || /^Our men sack /.test(x.m); // plunder is written down as war, but it is our gain
const newsRank = x => /We have lost|captured and put to death|has declared war on us/.test(x.m) ? 0 : !goodNews(x) && (x.c === 'bad' || x.c === 'war') ? 1 : 2; // losses first, then the other bad news, the rest after them; the newest on top

// while an army walks before the eye the letters of the season wait two seconds and a half; a press of the mouse or of a key opens them at once and presses nothing else
let holdTill = 0, holdT = 0;
const marchInView = (a, b) => { for (let i = 0; i <= 6; i++) { const x = a[0] + (b[0] - a[0]) * i / 6, y = a[1] + (b[1] - a[1]) * i / 6, q = proj(x, gAt(x, y), y); if (q && q[0] > 0 && q[0] < GFX.w && q[1] > 0 && q[1] < GFX.h && placeSeen(x, y)) return true; } return false; };
const lettersWait = () => holdTill > performance.now() && !!(G && (G.reports.length || G.pend.length || G.over));
function holdLetters(ms) { clearTimeout(holdT); holdTill = performance.now() + ms; holdT = setTimeout(holdEnd, ms, false); }
function holdEnd(press) { clearTimeout(holdT); holdTill = 0; if (press) for (const k in anims) if (G && G.armies[k]) delete anims[k]; /* the march itself goes on under the letter */ pump(); }
{ let eat = 0; // the rest of the press that opened a letter belongs to nobody
  const stop = e => { e.preventDefault(); e.stopImmediatePropagation(); };
  window.addEventListener('pointerdown', e => { eat = 0; if (!lettersWait()) return; stop(e); eat = 1; holdEnd(true); }, true);
  for (const t of ['mousedown', 'pointerup', 'mouseup', 'click', 'contextmenu']) window.addEventListener(t, e => { if (!eat) return; stop(e); if (t === 'pointerup') setTimeout(() => { eat = 0; }, 50); }, true);
  window.addEventListener('keydown', e => { if (!lettersWait() || e.metaKey || e.ctrlKey || e.altKey || ['Shift', 'Meta', 'Control', 'Alt', 'CapsLock'].includes(e.key)) return; stop(e); if (!e.repeat) holdEnd(true); }, true); }
let turning = 0; // one press, one season: until this moment the seal, the key and the button do nothing
A.endTurn = () => {
  if (!G || G.over || $('modal').style.display === 'flex' || performance.now() < turning) return; const me = G.player;
  if (G.reports.length || G.pend.length) { clearTimeout(holdT); holdTill = 0; for (const k in anims) delete anims[k]; reqDraw(); pump(); if ($('modal').style.display === 'flex') return; } // what has happened is read before the next season begins
  if (!F(me).res && !G.flags.resWarned) { G.flags.resWarned = 1; sheet('ask', 'Nothing is being studied', '<p>The scribes sit idle. Choose something for them to learn.</p>', [['Open Knowledge', () => A.tech()], ['End the season anyway', () => A.endTurn()]]); return; }
  turning = Infinity; $('busy').style.display = 'flex';
  setTimeout(() => { const before = {}; for (const id in G.armies) before[id] = [G.armies[id].x, G.armies[id].y]; try { endTurn(); save('auto'); gfxSeason(G.season); } catch (e) { console.error(e); toast('Error: ' + e.message); } $('busy').style.display = 'none'; if (V.army && !G.armies[V.army]) V.army = null; osOff(); V.path = null; V.reachKey = null; mapDirty = true; let any = false, seen = false; for (const id in G.armies) { const a = G.armies[id], b = before[id]; if (b && Math.hypot(a.x - b[0], a.y - b[1]) > 5) { startAnim(id, [b, [a.x, a.y]]); anims[id].dur = 700; any = true; seen = seen || GFX.anim && marchInView(b, [a.x, a.y]); } } if (seen) holdLetters(2500); refresh(); if (!seen) { if (any) setTimeout(pump, 760); else pump(); } turning = performance.now() + 700; }, 20);
};
