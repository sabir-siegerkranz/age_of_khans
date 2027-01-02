'use strict';
// ===================== THE COMMON GROUND OF EVERY SCREEN: the state of the view, the window, the tip, the drawn signs =====================
const $ = id => document.getElementById(id);
const V = { tx: 800, tz: 900, dist: 420, yaw: 0, sel: null, army: null, mode: 'pol', labels: [], hov: -1, alist: false, logOpen: true };
const A = {};
let cv, ov, cx, dpr = 1, dirty = false, mapDirty = true, FC = {}, started = false;
const hex = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const r0 = v => Math.round(v);
// a straight apostrophe in the words becomes a printed one; what stands inside the tags is left alone
const typo = h => h.includes("'") ? h.replace(/<(?:"[^"]*"|'[^']*'|[^>"'])*>|([\p{L}\d])'/gu, (m, l) => l ? l + '’' : m) : h;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const sw = f => `<i class="sw" style="background:${FACTIONS[f][1]}"></i>`;
const fl = f => `${sw(f)}${esc(fname(f))}`;
function reqDraw() { if (!dirty) { dirty = true; requestAnimationFrame(draw); } }
UI.on = true;
UI.hook = (k, v) => { if (k === 'map' || k === 'diplo') { mapDirty = true; reqDraw(); } if (k === 'ach') addAch(v); };
function getAch() { try { return JSON.parse(localStorage.getItem('kh_ach') || '[]'); } catch (e) { return []; } }
function addAch(id) { try { const a = getAch(); if (!a.includes(id)) { a.push(id); localStorage.setItem('kh_ach', JSON.stringify(a)); } } catch (e) { } }

function after() { refresh(); pump(); }
function toast(m) { const t = $('toast'); t.textContent = m; t.style.display = 'block'; clearTimeout(toast.t); toast.t = setTimeout(() => t.style.display = 'none', 3200); }

// ---------- modal ----------
let modalCloseable = true, modalBtns = [];
function modal(html, btns, o) {
  o = Object.assign({ cls: 'kfull' }, o); modalBtns = btns || [['Close', null]]; modalCloseable = !o.force;
  const open = $('modal').style.display === 'flex', keep = !o.fresh && open && o.kind && o.kind === modal.kind ? [$('mbody').scrollTop, ...[...$('mbody').querySelectorAll('.scroll')].map(e => e.scrollTop)] : null; modal.kind = o.kind || null; $('tip').className = '';
  $('mbox').className = o.cls; $('tip').style.display = 'none'; $('mbody').innerHTML = typo(html);
  $('mbtn').innerHTML = modalBtns.map((b, i) => `<button class="${i === 0 && modalBtns.length > 1 || b[3] ? 'pri' : ''}" ${b[2] ? `title="${esc(b[2])}"` : ''} onclick="A.mb(${i})">${b[0]}</button>`).join('');
  $('modal').style.display = 'flex'; $('mbody').scrollTop = keep ? keep[0] : 0; if (keep) [...$('mbody').querySelectorAll('.scroll')].forEach((e, i) => { e.scrollTop = keep[i + 1] || 0; }); pageMarks();
}
function closeModal() { $('modal').style.display = 'none'; $('tip').className = 'kt'; modal.kind = null; }
A.mb = i => { const f = modalBtns[i][1]; closeModal(); if (f) f(); after(); };
// ---------- redrawing ----------
function refresh() { if (!G || !started) return; if (G.player && alive(G.player)) { const see = memoSeen(G.player), a = V.army && G.armies[V.army]; /* what has gone into the haze is not looked into any more */ if (V.sel != null && !see[V.sel] && !provSeen(V.sel)) V.sel = V.vill = null; if (a && !armySeen(a)) V.army = null; } renderTop(); renderHud(); renderPanel(); reqDraw(); letterSoon(); }
function flagURL(f) { return TX['fu_' + f] || (TX['fu_' + f] = flagCanvas(f).toDataURL()); }
// the flags that have no picture of their own are drawn and packed while nothing else goes on, one at a time: else the first look at the realms packed them all at once
function idleWarm() { if (!started || !G.player || typeof requestIdleCallback !== 'function') return; /* not every browser has idle moments: there they are drawn when first asked for, as before */ const f = Object.keys(G.fac).find(f => f !== 'ind' && !FLAGPNG[f] && !TX['fu_' + f] && alive(f)), old = !TX['rm_' + G.player]; if (f || old) requestIdleCallback(() => { if (!started || !G.player) return; if (f) flagURL(f); else realmOld(); idleWarm(); }); }
// a realm inside a sentence: "the Gəncə Khanate", "the Kingdom of Imereti", but "Ardalan"; up: at the head of a sentence
const theRealm = (f, up) => { const n = fname(f); return (/ of | (Khanate|Shahdom|Sultanate|Realm|Utsmiate|Horde|Communities|Lands|Remnant|Empire|Ulus|Bekdom|Kingdom|Emirate|Principality|Grand Principality|Beylik|Shamkhalate|Confederation|Princely House|Province|Governorate|Viceroyalty|Sanjak|Eyalet|Seraskerate)$/.test(n) ? up ? 'The ' : 'the ' : '') + n; };
// ---------- tips ----------
let tipFrom = () => { };
// a tip comes after a quarter of a second of pointing and goes at once. While one is seen, or has only just gone, the next comes without waiting: nothing blinks along a row of numbers
let tipDue = null, tipSeen = -1e9;
const tipStop = () => { if (tipDue) clearTimeout(tipDue.t); tipDue = null; };
function tipHide() { tipStop(); const t = $('tip'); if (t.style.display === 'block') tipSeen = performance.now(); t.style.display = 'none'; }
function tipSay(el, show) { // show() fills the tip and puts it in its place
  if ($('tip').style.display === 'block' || performance.now() - tipSeen < 300) { tipStop(); show(); tipSeen = performance.now(); return; }
  if (tipDue && tipDue.el === el) { tipDue.show = show; return; } tipStop();
  const d = tipDue = { el, show }; d.t = setTimeout(() => { tipDue = null; if (el.isConnected && el.matches(':hover')) { d.show(); tipSeen = performance.now(); } }, 250);
}
// a tip never leaves the screen and never lies under the pointer
function tipPlace(x, y, w, h, W_, H_, off, was) { // where a tip of w by h stands beside the pointer: the first place where all of it is seen and nothing in "off" is covered. "was" is its place a moment ago: it goes back to the right and below only when there is room to spare, so it does not jump along an edge
  if (off && x >= off.left && x <= off.right && y >= off.top && y <= off.bottom) return [clamp(off.right - w, 6, Math.max(6, W_ - w - 6)), Math.max(6, off.top - h - 6), 6]; // the pointer is on the seal itself: the tip stands still above it
  const R = x + 16, L = x - w - 12, D = y + 18, U = y - h - 12, side = clamp(D, 6, Math.max(6, H_ - h - 6)), at = [[R, D], [R, U], [L, D], [L, U], [R, side], [L, side], [L, off ? off.top - h - 6 : U]];
  const fits = ([a, b], m) => a >= 6 && b >= 6 && a + w + m <= W_ - 6 && b + h + m <= H_ - 6 && !(off && a < off.right && a + w + m > off.left && b < off.bottom && b + h + m > off.top);
  let i = at.findIndex((p, k) => fits(p, was && k < was ? 24 : 0)); if (i < 0) i = at.findIndex(p => fits(p, 0)); return i < 0 ? [Math.max(6, Math.min(R, W_ - w - 6)), side, 0] : [...at[i], i];
}
function placeTip(x, y, map) { // over the map it also keeps off the seal that ends the season, and the word of the seal itself never lies on it
  const t = $('tip'), on = r => x >= r.left && x <= r.right && y >= r.top && y <= r.bottom, r = [...document.querySelectorAll(map ? '#endw .k-end' : '.k-end')].map(e => e.getBoundingClientRect()).find(r => r.width && (map || on(r))), [l, u, k] = tipPlace(x, y, t.offsetWidth, t.offsetHeight, innerWidth, innerHeight, r || null, map ? placeTip.was : 0); placeTip.was = map ? k : 0; t.style.left = l + 'px'; t.style.top = u + 'px';
}
// whether the next level of a building can be had here at all, gold and the work in hand apart; and what would lift the ceiling of the people of a town of ours
const levelOpen = (p, b) => !/^(Fully|Capital|Coastal|Requires|No free)/.test(canQueue(p, b) || '');
const ceilWay = p => { const s = G.prov[p]; if (s.o !== G.player) return ''; for (const [b, now, more] of [['farm', 'build irrigation', 'widen the irrigation'], ['market', 'build a bazaar', 'enlarge the bazaar'], ['works', 'build workshops', 'enlarge the workshops'], ['port', 'build a harbour', 'enlarge the harbour']]) if (levelOpen(p, b)) return s.b[b] ? more : now; return upVills(p) ? 'improve the villages' : ''; };
// tips worked out only when they are looked at: "kind:number"
const unesc = t => t.replace(/&lt;/g, '<').replace(/&quot;/g, '"').replace(/&amp;/g, '&');
function liveTip(k) { const [a, b] = k.split(':'); return a === 'pop' ? unesc(popTip(+b)) : a === 'order' ? unesc(orderTip(+b)) : a === 'income' ? unesc(incomeTip(+b)) : a === 'supply' ? unesc(supplyTip(+b, G.player)) : a === 'char' && typeof charTip === 'function' ? charTip(b) : ''; }
function tipTable(title, parts, total, note) { const sg = v => (v >= 0 ? '+' : '−') + (Math.abs(v) % 1 ? Math.abs(v).toFixed(1) : Math.abs(v)); return `<b>${title}</b><table>${parts.map(x => `<tr class="${x[1] < 0 ? 'bad' : ''}"><td>${esc(x[0])}</td><td style="text-align:right">${sg(x[1])}</td></tr>`).join('')}${total != null ? `<tr class="tot"><td>Heading for</td><td style="text-align:right">${total}</td></tr>` : ''}</table>${note || ''}`; }
// rows of reasons as [label, amount], printed to d digits; the printed rows always add up to the printed figure (roundParts)
const roundTo = (v, d) => Math.round(v * Math.pow(10, d)) / Math.pow(10, d), signed = (v, d) => { v = roundTo(v, d || 0); return (v >= 0 ? '+' : '−') + Math.abs(v).toFixed(d || 0); };
const whyRows = (parts, d, u) => parts.map(x => `<tr class="${x[2] === 'way' ? 'dim' : x[1] < 0 ? 'bad' : ''}"><td>${esc(x[0])}</td><td class="n">${signed(x[1], d)}${u || ''}</td></tr>`).join('');
const sumRow = (l, v) => `<tr class="tot"><td>${l}</td><td class="n">${v}</td></tr>`;
// a figure still on its way: first what it is heading for and why, then where it stands today
function whyWay(w, now) { const way = w.parts.find(x => x[2] === 'way'), n = r0(w.total), to = r0(w.target), gap = n - to; return `<table class="why">${whyRows(roundParts(w.parts.filter(x => x !== way), w.target, 0))}${gap ? sumRow('Heading for', to) + whyRows([[way[0], gap, 'way']]) : ''}${sumRow(now, n)}</table>`; }
function sumTip(title, w, label, d, note) { return esc(`<b>${title}</b><table class="why">${whyRows(roundParts(w.parts, w.total, d), d)}${sumRow(label, signed(w.total, d))}</table>${note ? `<span class="dim">${note}</span>` : ''}`); }
// a long list of causes keeps its greatest and puts the rest in one line, so that it still adds up
const topParts = (parts, other, n = 9) => { const l = parts.filter(x => Math.abs(x[1]) > 1e-9).sort((a, b) => Math.abs(b[1]) - Math.abs(a[1])); return l.length <= n + 1 ? l : l.slice(0, n).concat([[other, l.slice(n).reduce((t, x) => t + x[1], 0)]]); };
const townTip = (title, ps, f, label) => { const parts = ps.map(p => [W.P[p].name, f(p)]); return sumTip(title, { parts: topParts(parts, 'The other towns'), total: parts.reduce((t, x) => t + x[1], 0) }, label, 0); };
// what a realm has left of a season, by the same sums as income()
function netTip(f) {
  const i = income(f), parts = [['Taxes', i.tax], ['Produce of the villages', i.res], ['Trade', i.trade], ['Court revenues', i.base], ['Own coin, custom or hard times', i.gross - (i.tax + i.res + i.trade - i.lost + i.base)], ['Stolen on the way', -i.lost], ['Left to the beylerbeys', -i.kept], ['Tribute from vassals', i.tribIn], ['Tribute to their overlord', -i.tribOut], ['Debts paid back to them', i.debtIn], ['Payment of their debt', -i.debtOut], ['Upkeep of the army', -i.up], ['Stipends', -i.sal], ['Payments to the estates', -i.est], ['Protégés', -i.art]];
  return sumTip(`${esc(fname(f))}: every season`, { parts: parts.filter(x => Math.abs(x[1]) >= .5), total: i.net }, 'Gold a season', 0);
}
function relTip(o) { const w = relWhy(o), rows = roundParts(w.parts, w.total, 0), top = rows.slice(0, 9), rest = rows.slice(9).reduce((a, x) => a + x[1], 0); if (rest) top.push(['Lesser deeds', rest]); return esc(`<b>${esc(fname(o))} toward us</b><table class="why">${whyRows(top)}${sumRow('Relations', signed(w.total))}</table><span class="dim">Gifts, treaties and marriages warm them; war, broken words and spies caught turn them away.</span>`); }
function orderTip(p) {
  const w = orderWhy(p), lost = G.prov[p].order < 50 ? (incomeParts(p).parts.find(x => /^Low order/.test(x[0])) || [0, 0])[1] : 0;
  return esc(`<b>Public order ${r0(w.total)}</b>${whyWay(w, 'Order today')}${lost ? `<span class="bad">At this order the town brings ${Math.abs(lost).toFixed(1)} gold a season less.</span><br>` : ''}<span class="dim">Taxes, the estates, the garrison and the governor move it. Below 50 income falls, below 30 it halves, below 22 the town may rise in revolt.</span>`);
}
function popTip(p) {
  const s = G.prov[p], w = growthWhy(p), sl = slots(p), ind = s.o === 'ind', cap = !ind && F(s.o).cap === p, top = popCap(p), next = (Math.floor(s.pop / 7) + 1) * 7;
  return esc(`<b>Population ${s.pop.toFixed(1)}k</b><table class="why">${whyRows(roundParts(w.parts, w.total, 2), 2, '%')}${sumRow('Growth a season', signed(w.total, 2) + '%')}</table>${w.stop ? '' : `<span class="dim">About +${(s.pop * w.total / 100 * 4).toFixed(2)}k people a year.</span><br>`}<b>Ceiling ${top.toFixed(1)}k</b> = ${W.P[p].pop0.toFixed(1)}k at the start ×<table class="why">${popCapParts(p).map(x => `<tr><td>${esc(x[0])}</td><td class="n">${x[1].toFixed(2)}</td></tr>`).join('')}</table>${ind ? '' : `Places for buildings: ${sl} of 10 — 3, one more for every 7k people${cap ? ', +2 for the capital' : ''}.${sl < 10 ? (next <= top ? ' The next place at ' + next + 'k.' : ' <span class="bad">The next place needs ' + next + 'k, above the ceiling' + (ceilWay(p) ? ': ' + ceilWay(p) : '') + '.</span>') : ''}`}`);
}
const INC_GROUP = [['tax', 'Taxes'], ['res', 'Villages'], ['trade', 'Trade'], ['all', 'Lost over all three']];
function incomeTip(p) {
  const w = incomeParts(p), rows = roundParts(w.parts, w.total, 1), s = G.prov[p], cor = provCor(p);
  return esc(`<b>Income of ${esc(W.P[p].name)}</b><table class="why">${INC_GROUP.map(([k, n]) => { const g = rows.filter(x => x[2] === k); return g.length ? `<tr class="grp"><td>${n}</td><td class="n">${signed(g.reduce((a, x) => a + x[1], 0), 1)}</td></tr>` + whyRows(g, 1) : ''; }).join('')}${sumRow('Gold a season', roundTo(w.total, 1).toFixed(1))}</table>${cor > .005 ? `<span class="bad">Of this the beylerbey's people steal ${Math.round(cor * 100)}%.</span><br>` : ''}<span class="dim">${s.order < 50 ? 'Bring order above 50 and nothing is lost to unrest. ' : ''}More people, irrigation, better villages, a bazaar and an able governor raise it.</span>`);
}
function supplyTip(p, f, free) { const s = G.prov[p], P = W.P[p], own = s.o === f, n = unitsIn(p, f), sup = supplyOf(p, f), rows = [['Base', '6'], ['Population ' + s.pop.toFixed(1) + 'k', '+' + (s.pop / 2).toFixed(1)]]; if (s.b.farm) rows.push([BUILD.farm.n[s.b.farm - 1], '+' + s.b.farm * 2]); rows.push([own ? 'Our own land' : 'Foreign land', own ? '×1.6' : '×0.8']); if (G.season === 3 && P.ter === 'm' && !own) rows.push(['Winter in foreign mountains', '×0.5']);
  return esc(`<b>Bread for armies in the district of ${P.name}</b><table>${rows.map(r => `<tr><td>${r[0]}</td><td style="text-align:right">${r[1]}</td></tr>`).join('')}<tr class="tot"><td>Units the land can feed</td><td style="text-align:right">${sup}</td></tr><tr><td>Our units here (all armies)</td><td style="text-align:right">${n}</td></tr></table>${free ? 'The general is a Quartermaster: his army never starves.' : n > sup ? '<span class="bad">Every unit loses 6% of its men each season.</span> Split the host between districts' + (G.prov[p].o === G.player && levelOpen(p, 'farm') ? ', move to a richer one, or ' + (G.prov[p].b.farm ? 'widen the' : 'build') + ' irrigation.' : ' or move to a richer one.') : 'Beyond this number every unit loses 6% of its men each season.'}`); }
function bName(b, lvl, rel, p) { const r = rel === 'ar' ? 'ch' : rel; if (lvl === 3 && p != null && G.prov[p].v3 && G.prov[p].v3[b]) return THIRD[b].n; return b === 'faith' ? (FAITH_NAMES[r] || FAITH_NAMES.sh)[lvl - 1] : b === 'school' ? (SCHOOL_NAMES[r] || SCHOOL_NAMES.sh)[lvl - 1] : BUILD[b].n[lvl - 1]; }
