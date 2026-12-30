'use strict';
// ===================== THE COMMON GROUND OF EVERY SCREEN: the state of the view, the window, the tip, the drawn signs =====================
const $ = id => document.getElementById(id);
const V = { tx: 800, tz: 900, dist: 420, yaw: 0, sel: null, army: null, mode: 'pol', labels: [], hov: -1, alist: false, logOpen: true };
const A = {};
let cv, ov, cx, dpr = 1, dirty = false, mapDirty = true, FC = {}, started = false;
const hex = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const r0 = v => Math.round(v);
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
  o = Object.assign({ cls: 'firman' }, o); modalBtns = btns || [['Close', null]]; modalCloseable = !o.force;
  const open = $('modal').style.display === 'flex', keep = !o.fresh && open && o.kind && o.kind === modal.kind ? [$('mbody').scrollTop, ...[...$('mbody').querySelectorAll('.scroll')].map(e => e.scrollTop)] : null; modal.kind = o.kind || null;
  $('mbox').className = (o.wide === 2 ? 'wide2' : o.wide ? 'wide' : '') + (o.cls ? ' ' + o.cls : ''); if (o.cls === 'firman') { const v = themeVars(courtStyle(o.style || G.player)); for (const k in v) $('mbox').style.setProperty(k, v[k]); } $('tip').style.display = 'none'; $('mbody').innerHTML = html;
  $('mbtn').innerHTML = modalBtns.map((b, i) => `<button class="${i === 0 && modalBtns.length > 1 || b[3] ? 'pri' : ''}" ${b[2] ? `title="${esc(b[2])}"` : ''} onclick="A.mb(${i})">${b[0]}</button>`).join('');
  $('modal').style.display = 'flex'; $('mbody').scrollTop = keep ? keep[0] : 0; if (keep) [...$('mbody').querySelectorAll('.scroll')].forEach((e, i) => { e.scrollTop = keep[i + 1] || 0; });
}
function closeModal() { $('modal').style.display = 'none'; modal.kind = null; }
A.mb = i => { const f = modalBtns[i][1]; closeModal(); if (f) f(); after(); };
// ---------- redrawing ----------
function refresh() { if (!G || !started) return; renderTop(); renderHud(); renderPanel(); renderLog(); reqDraw(); }
// ---------- signs ----------
// small drawn signs instead of pictures from the keyboard: they take the colour of the text around them
const IC = (() => { const w = d => `<svg class="ic" viewBox="0 0 20 20" aria-hidden="true">${d}</svg>`; return {
  coin: w('<circle cx="10" cy="10" r="7.2" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="10" cy="10" r="4" fill="none" stroke="currentColor" stroke-width="1"/><path d="M10 7.2v5.6M8.4 8.6h3.2M8.4 11.4h3.2" stroke="currentColor" stroke-width="1" fill="none"/>'),
  scroll: w('<path d="M5 3.5h9.5a2 2 0 0 1 2 2v0a2 2 0 0 1-2 2H14v7a2 2 0 0 1-2 2H4.5a2 2 0 0 1-2-2v0a2 2 0 0 1 2-2H5z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M7.5 7h4M7.5 9.6h4M7.5 12.2h2.6" stroke="currentColor" stroke-width="1.1"/>'),
  crown: w('<path d="M3 15.5h14M3.6 13.2 2.6 6l4.2 3.4L10 4l3.2 5.4L17.4 6l-1 7.2z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>'),
  swords: w('<path d="M3 3l9.5 9.5M17 3 7.5 12.5M11.2 14.4l3.2-3.2M5.6 11.2l3.2 3.2M13.6 13.6 17 17M6.4 13.6 3 17" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>'),
  hammer: w('<path d="M4 16.5 11 9.5M9.2 4.2l6.6 6.6 1.8-1.8-2-2 .8-.8-2.6-2.6-.8.8-2-2z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>'),
  banner: w('<path d="M5 2.5v15M5 3.5h10.5l-2.6 3.4 2.6 3.4H5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/>'),
  people: w('<circle cx="7" cy="6.5" r="2.6" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M2.5 16.5c.4-3.4 2.2-5 4.5-5s4.1 1.6 4.5 5M13 4.2a2.4 2.4 0 0 1 0 4.6M14.4 11.8c1.8.5 2.8 2 3.1 4.7" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>'),
  order: w('<path d="M10 2.5 16.5 5v4.6c0 4-2.6 6.6-6.5 8-3.9-1.4-6.5-4-6.5-8V5z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="m7 10 2.2 2.2L13.2 8" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>'),
  cmd: w('<path d="M15.8 2.6c.6 5.6-3 10.2-8.6 12.4l-1.1-1.5C10.7 11.300 14 7.600 15.8 2.600zM4.200 12.200l4 4.400M5.600 14.600 3 17.400" fill="none" stroke="currentColor" stroke-width="1.500" stroke-linejoin="round" stroke-linecap="round"/>'),
  adm: w('<path d="M10 3v13.500M6.500 16.800h7M3.600 5.600h12.800M3.600 5.600 1.500 11h4.200zM16.400 5.600 14.300 11h4.200z" fill="none" stroke="currentColor" stroke-width="1.400" stroke-linejoin="round" stroke-linecap="round"/><path d="M1.500 11a2.100 2.100 0 0 0 4.200 0zM14.300 11a2.100 2.100 0 0 0 4.200 0z" fill="currentColor"/>'),
  cun: w('<circle cx="6" cy="6.500" r="3.400" fill="none" stroke="currentColor" stroke-width="1.500"/><path d="m8.500 9 7.800 7.800M13 13.500l1.900-1.900M15 15.500l1.700-1.700" fill="none" stroke="currentColor" stroke-width="1.500" stroke-linecap="round"/>'),
  close: w('<path d="M5 5l10 10M15 5 5 15" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'),
}; })();
function flagURL(f) { return TX['fu_' + f] || (TX['fu_' + f] = flagCanvas(f).toDataURL()); }
// ---------- tips ----------
let tipFrom = () => { };
// a tip never leaves the screen and never lies under the pointer
function placeTip(x, y) { const t = $('tip'), w = t.offsetWidth, h = t.offsetHeight; t.style.left = (x + 16 + w > innerWidth - 6 ? Math.max(6, x - w - 12) : x + 16) + 'px'; t.style.top = (y + 18 + h > innerHeight - 6 ? Math.max(6, y - h - 12 < 6 ? innerHeight - h - 6 : y - h - 12) : y + 18) + 'px'; }
// tips worked out only when they are looked at: "kind:number"
const unesc = t => t.replace(/&lt;/g, '<').replace(/&quot;/g, '"').replace(/&amp;/g, '&');
function liveTip(k) { const [a, b] = k.split(':'); return a === 'pop' ? unesc(popTip(+b)) : a === 'order' ? unesc(orderTip(+b)) : a === 'income' ? unesc(incomeTip(+b)) : a === 'supply' ? unesc(supplyTip(+b, G.player)) : a === 'char' && typeof charTip === 'function' ? charTip(b) : ''; }
function tipTable(title, parts, total, note) { const sg = v => (v >= 0 ? '+' : '−') + (Math.abs(v) % 1 ? Math.abs(v).toFixed(1) : Math.abs(v)); return `<b>${title}</b><table>${parts.map(x => `<tr class="${x[1] < 0 ? 'bad' : ''}"><td>${esc(x[0])}</td><td style="text-align:right">${sg(x[1])}</td></tr>`).join('')}${total != null ? `<tr class="tot"><td>Heading for</td><td style="text-align:right">${total}</td></tr>` : ''}</table>${note || ''}`; }
function orderTip(p) { const s = G.prov[p], t = orderTarget(p); return esc(tipTable('Public order: ' + r0(s.order), orderParts(p), r0(t), `Order moves a third of the way toward this each season. Below 50 income falls, below 30 it halves, below 22 the town may rise in revolt.`)); }
function popTip(p) { const s = G.prov[p], g = growthInfo(p), sl = slots(p), cap = G.prov[p].o !== 'ind' && F(G.prov[p].o).cap === p; return esc(`<b>Population ${s.pop.toFixed(1)}k</b><br>${g.rate ? 'Growing ' + (g.rate * 100).toFixed(2) + '% a season (+' + (s.pop * g.rate * 4).toFixed(2) + 'k a year)' + (() => { const gp = growthParts(p); return '<table>' + gp.add.map(x => `<tr><td>${x[0]}</td><td style="text-align:right">${x[1] >= 0 ? '+' : '−'}${Math.abs(x[1]).toFixed(2)}%</td></tr>`).join('') + gp.mul.map(x => `<tr><td>${x[0]}</td><td style="text-align:right">×${(1 + x[1]).toFixed(2)}</td></tr>`).join('') + '</table>'; })() : '<span class="bad">' + g.why + '</span>'}<br><b>Ceiling ${g.cap.toFixed(1)}k</b> = ${W.P[p].pop0.toFixed(1)}k at the start ×<table>${popCapParts(p).map(x => `<tr><td>${x[0]}</td><td style="text-align:right">${x[1].toFixed(2)}</td></tr>`).join('')}</table>Building slots: ${sl} of 10 — 3, one more for every 7k people${cap ? ', +2 for the capital' : ''}.${sl < 10 ? (g.next <= g.cap ? ' Next slot at ' + g.next + 'k.' : ' <span class="bad">The next slot needs ' + g.next + 'k, above the ceiling: build irrigation.</span>') : ''}`); }
function incomeTip(p) { const s = G.prov[p], P = W.P[p], f = s.o, fs = F(f), g = govOf(p), r = ruler(f), i = provIncome(p), rows = []; const ord = s.order < 30 ? .5 : s.order < 50 ? .8 : 1, cc = fs.cap >= 0 ? (G.prov[fs.cap].b.court || 0) : 0, pc = v => (v >= 0 ? '+' : '−') + Math.abs(Math.round(v * 100)) + '%';
  rows.push(`Tax ${i.tax.toFixed(1)}: ${s.pop.toFixed(1)}k people × ${taxName(fs.tax).toLowerCase()} rate (${Math.round(fs.tax)}%)`); if (s.b.farm) rows.push('&nbsp; irrigation ' + pc(.08 * s.b.farm)); if (fs.tech.survey) rows.push('&nbsp; Land Survey +12%'); if (fs.tech.taxcode) rows.push('&nbsp; Codified Taxation +8%'); if (advLvl(f, 'a_land')) rows.push('&nbsp; Husbandry ' + pc(advLvl(f, 'a_land') * .03)); if (cc) rows.push('&nbsp; court ' + pc(cc * .04)); if (g) rows.push('&nbsp; governor ' + pc(cst(g, 'adm') * .04 + ctr(g, 'taxg'))); if (r) rows.push('&nbsp; ruler ' + pc(cst(r, 'adm') * .015));
  rows.push(`Villages ${i.res.toFixed(1)}: ${P.vill.filter(v => !G.vill[v].d).length} of ${P.vill.length} working${s.b.works ? ', workshops ' + pc(.3 * s.b.works) : ''}`);
  rows.push(`Trade ${i.trade.toFixed(1)}: ${s.b.market ? 'market level ' + s.b.market + ', ' + partners(f) + ' trade partners' : 'no market'}${s.b.port ? ', port' : ''}`);
  if (ord < 1) rows.push(`<span class="bad">Low order: all income ${pc(ord - 1)}</span>`); if (s.siege) rows.push('<span class="bad">Under siege: −70%</span>'); const rz = razedShare(p); if (rz) rows.push(`<span class="bad">Burnt villages: ${pc(-.2 * rz)}</span>`);
  if (provCor(p) > .005) rows.push(`<span class="bad">Stolen on the way: ${pc(-provCor(p))}</span>`);
  return esc('<b>Income of ' + P.name + '</b><br>' + rows.join('<br>')); }
function supplyTip(p, f, free) { const s = G.prov[p], P = W.P[p], own = s.o === f, n = unitsIn(p, f), sup = supplyOf(p, f), rows = [['Base', '6'], ['Population ' + s.pop.toFixed(1) + 'k', '+' + (s.pop / 2).toFixed(1)]]; if (s.b.farm) rows.push([BUILD.farm.n[s.b.farm - 1], '+' + s.b.farm * 2]); rows.push([own ? 'Our own land' : 'Foreign land', own ? '×1.6' : '×0.8']); if (G.season === 3 && P.ter === 'm' && !own) rows.push(['Winter in foreign mountains', '×0.5']);
  return esc(`<b>Supply in the district of ${P.name}</b><table>${rows.map(r => `<tr><td>${r[0]}</td><td style="text-align:right">${r[1]}</td></tr>`).join('')}<tr class="tot"><td>Units the land can feed</td><td style="text-align:right">${sup}</td></tr><tr><td>Our units here (all armies)</td><td style="text-align:right">${n}</td></tr></table>${free ? 'The general is a Quartermaster: his army never starves.' : n > sup ? '<span class="bad">Every unit loses 6% of its men each season.</span> Split the host between districts, move to a richer one, or build irrigation.' : 'Beyond this number every unit loses 6% of its men each season.'}`); }
function bName(b, lvl, rel) { const r = rel === 'ar' ? 'ch' : rel; return b === 'faith' ? (FAITH_NAMES[r] || FAITH_NAMES.sh)[lvl - 1] : b === 'school' ? (SCHOOL_NAMES[r] || SCHOOL_NAMES.sh)[lvl - 1] : BUILD[b].n[lvl - 1]; }
