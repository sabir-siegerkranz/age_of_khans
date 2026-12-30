'use strict';
// ===================== WHAT THE PLAYER MUST SEE: battles, losses, events, the end of the reign =====================
function artImg(key, seed, pic) { // an old master where we have one, otherwise a scene painted from the living land
  if (pic && typeof PICS !== 'undefined' && PICS[pic]) return `<figure class="evpic"><img src="${PICS[pic]}" alt=""><figcaption>${esc(PIC_CAP[pic] || '')}</figcaption></figure>`;
  if (key === 'throne') { const u = courtPic(G.player); if (u) return `<div class="evscene throne" style="background-image:url(${u})"></div>`; key = 'court'; }
  const k0 = 'S' + key + ((seed || 0) % 3) + G.season + G.player; if (CP.cache[k0]) return `<div class="evscene" style="background-image:url(${CP.cache[k0]})"></div>`;
  const id = 'sc' + (artImg.n = (artImg.n || 0) + 1); setTimeout(() => { const e = $(id); if (!e || !started) return; const u = paintScene(key, seed || 0); if (u) { e.style.backgroundImage = `url(${u})`; e.classList.add('in'); } else { const c = courtPic(G.player); if (c) { e.style.backgroundImage = `url(${c})`; e.classList.add('throne'); } else e.remove(); } }, 40); return `<div class="evscene" id="${id}"></div>`; }
A.flav = (id, i, n) => { closeModal(); flavorChoose(id, i, n); mapDirty = true; after(); };
// queue of things the player must see
function pump() {
  if (!G || !started || $('modal').style.display === 'flex') return;
  const now = performance.now(); let wait = 0; for (const k in anims) { const left = anims[k].t0 + anims[k].dur - now; if (left <= 0) delete anims[k]; else wait = Math.max(wait, left); } // a march is over when its time is over, drawn or not
  if (wait) { if (G.reports.length || G.pend.length || G.over) { clearTimeout(pump.t); pump.t = setTimeout(pump, Math.min(wait, 700) + 20); } return; } // wait for the armies to finish marching, then try again
  if (G.over === 'lost') { showOver(); return; } // a fallen house has no court to move and no envoys to answer: only its end is left to tell, now and whenever the save is opened
  const small = G.reports.filter(isSmall); if (small.length > 1) { G.reports = G.reports.filter(r => !isSmall(r)); showLosses(small); return; } // towns held only by their watch: one window for all
  if (G.reports.length) { showReport(G.reports.shift()); return; }
  if (G.pend.length) { showPend(G.pend.shift()); return; }
  if (G.over) showOver();
}
function sideHtml(S, won) {
  const agg = {}; S.b.forEach((u, i) => { const k = u.t + (u.gar ? '*' : ''); const a = agg[k] || (agg[k] = { t: u.t, gar: u.gar, n: 0, b: 0, a: 0 }); a.n++; a.b += u.men; a.a += S.a[i]; });
  return `<div class="k-side ${won ? 'won' : ''}"><div class="t">${esc(fname(S.f))}</div><div class="dim">${S.gen ? `${esc(S.gen)}, command ${S.cmd}${S.died ? ', <span class="bad">slain</span>' : ''}` : 'no general'}</div><div class="k-row k-big"><span>${bigNum(S.m0)} men</span><b class="bad">−${bigNum(S.lost)}</b></div>${Object.values(agg).map(a => `<div class="k-row"><span>${a.n} ${UNITS[a.t].n}${a.gar ? ', the garrison' : ''}</span><b>${a.b}, now ${a.a}</b></div>`).join('')}</div>`;
}
// why the day went as it did, read back from the report by the weights of the battle itself: each cause with its pull, + for the attacker
function whyWon(R) {
  const me = G.player, us = R.A.f === me ? 1 : -1, ter = W.P[R.p].ter, L = Math.log, C = [], cmd = S => S.gen ? S.cmd : 2, tot = S => Math.max(1, S.b.reduce((t, u) => t + u.men, 0)), share = (S, k) => S.b.reduce((t, u) => t + (UNITS[u.t].c === k ? u.men : 0), 0) / tot(S), arms = S => S.b.reduce((t, u) => t + (UNITS[u.t].f + UNITS[u.t].m + UNITS[u.t].d) * u.men, 0) / tot(S);
  const gn = S => S.gen ? S.cmd : 'no general', own = x => x > 0 === us > 0; // is this cause on our side?
  const add = (v, ours, theirs) => { if (Math.abs(v) > .07) C.push([v, own(v) ? ours : theirs]); }, n = L(R.A.m0 / Math.max(1, R.D.m0)), a = R.A.f === me ? R.A : R.D, b = a === R.A ? R.D : R.A;
  add(n, `we were more, ${a.m0} against ${b.m0}`, `they were more, ${b.m0} against ${a.m0}`);
  if (R.assault && R.wall > 1.05) add(-L(R.wall), `our walls broke the force of the assault (blows on us ${R.wall.toFixed(1)} times weaker)`, `the walls broke the force of our assault (blows on them ${R.wall.toFixed(1)} times weaker)`);
  add(L((1 + cmd(R.A) * .05) / (1 + cmd(R.D) * .05)), `our command was better (${gn(a)} against ${gn(b)})`, `their command was better (${gn(b)} against ${gn(a)})`);
  const td = { m: 1.25, h: 1.12, f: 1.1 }[ter]; if (td) add(-L(td), 'we held the high or wooded ground', 'they held the high or wooded ground');
  const ct = { m: .6, h: .85, f: .7, s: 1.2, p: 1.05, d: 1 }[ter], cf = (S, att) => L(1 - share(S, 'cav') * (1 - ct * (R.assault ? (att ? .35 : .6) : 1))), ca = cf(R.A, 1), cd = cf(R.D, 0), bad = R.assault ? 'horsemen are of little use at a wall' : ct < 1 ? 'horsemen are of little use on such ground' : 'the open ground suited horsemen';
  add(ca - cd, ct > 1 && !R.assault ? `${bad}, and they were a larger part of our force` : `${bad}, and they were a larger part of the enemy`, ct > 1 && !R.assault ? `${bad}, and they were a larger part of the enemy` : `${bad}, and they were a larger part of our force`);
  add(L(arms(R.A) / arms(R.D)), 'our men were better armed', 'their men were better armed');
  C.sort((x, y) => Math.abs(y[0]) - Math.abs(x[0])); const w = R.win === 'A' ? 1 : -1, f = C.filter(c => c[0] * w > 0).slice(0, 3), g = C.filter(c => c[0] * w < 0).slice(0, 2), cap = t => t[0].toUpperCase() + t.slice(1);
  return `<p class="k-whyw"><b>What decided it.</b> ${f.length ? cap(f.map(c => c[1]).join('; ')) + '.' : 'Courage and luck: on paper it should have gone the other way.'}${g.length ? ` Against that, ${g.map(c => c[1]).join('; ')}.` : ''}</p>`;
}
const isSmall = R => R.D.f === G.player && R.win === 'A' && !R.D.gen && R.D.b.every(u => u.gar);
function showLosses(L) { tale({ title: `${numWord(L.length)[0].toUpperCase() + numWord(L.length).slice(1)} towns fell`, tone: 'bad', pic: 'battle', text: ['They had only the town watch on their walls. An army within reach, or stronger walls, would have made the enemy think again.'], more: `<div class="k-trows">${L.slice(0, 9).map(R => `<div class="k-row"><span>${esc(W.P[R.p].name)}, to ${esc(fname(R.A.f))}</span><b>${R.D.m0} against ${R.A.m0}${G.prov[R.p].o === G.player ? ', ours again' : ''}</b></div>`).join('')}${L.length > 9 ? `<div class="dim">and ${L.length - 9} more</div>` : ''}</div>` }); }
function showGates(p) { // a town won by patience
  const P = W.P[p.p], s = G.prov[p.p], st = steppeTown(p.p), of = p.f !== 'ind' ? ' of ' + esc(fname(p.f)) : '';
  tale({ title: `${esc(P.name)} ${st ? 'submits' : 'opens its gates'}`, place: `${esc(P.name)}, ${dateStr().toLowerCase()}, after ${p.t} season${p.t > 1 ? 's' : ''} of siege`, text: [st ? `The elders rode out at dawn with kumis and a white felt, and spread it before your horse. The riders${of} have given up their bows, and not a tent was burnt.` : `The elders came out at dawn with bread, salt and the keys on a tray. The garrison${of} has laid down its arms, and not a house was burnt.`, `${bigNum(s.pop * 1000)} people are now ours. Order stands at ${r0(s.order)}: a governor and a garrison would settle them sooner.`], opts: [['Show me the town', '', () => { A.selProv(p.p); }], ['Good. Go on', '', null]] }, { force: 0 });
}
function showReport(R) {
  const me = G.player, iw = (R.win === 'A' ? R.A.f : R.D.f) === me;
  tale({ title: `${iw ? 'Victory' : 'Defeat'} ${R.assault ? 'on the walls of' : 'at'} ${esc(W.P[R.p].name)}`, tone: iw ? '' : 'bad', pic: 'battle', place: `${esc(W.P[R.p].name)}, ${esc(R.date).toLowerCase()}, ${TER_NAME[W.P[R.p].ter]}, ${R.rounds} clash${R.rounds > 1 ? 'es' : ''}`, more: `<div class="k-sides">${sideHtml(R.A, R.win === 'A')}${sideHtml(R.D, R.win === 'D')}</div>${whyWon(R)}` });
}
function showCapital(p) {
  // the court may have fled more than once in a season: one window tells of the lost capital and of the place where the court sits today
  const me = G.player, now = F(me).cap, on = G.pend.filter(x => x.k === 'capital'), via = [...new Set([p.to, ...on.map(x => x.to)])].filter(x => x !== now && x !== p.p); G.pend = G.pend.filter(x => x.k !== 'capital'); if (now < 0 || now === p.p) return pump();
  const s = G.prov[p.p], b = Object.keys(s.b).filter(k => s.b[k]).map(k => bName(k, s.b[k], W.P[p.p].rel)), camp = steppeTown(p.p);
  tale({ title: `${esc(W.P[p.p].name)}, our capital, is lost`, tone: 'bad', pic: 'battle', text: [`${esc(fname(p.by))} ${p.how === 'siege' ? 'waited until the bread was gone' : 'took it sword in hand'}. The court left by night with the ${camp ? 'white felts' : 'archive'} and what the mules could carry, and sits now in ${esc(W.P[now].name)}.${via.length ? ` ${esc(via.map(x => W.P[x].name).join(' and '))}, where it first took refuge, fell in the same season.` : ''}`, b.length ? `Left behind: ${esc(b.join(', '))}. A palace, a mint or a great house of prayer must be built anew, or the old capital won back.` : ''], opts: [['Show me the new capital', '', () => { A.selProv(now); }], ['We will return', '', null]] }, { force: 0 });
}
function showCrisis(p) { // nobody of the blood was ready: the player may soften the blow
  const me = G.player, c = G.chars[p.c], g = F(me).gold, n = 60 + nProv(me) * 15, all = v => { for (const q of provsOf(me)) G.prov[q].order = clamp(G.prov[q].order + v, 0, 100); };
  tale({ title: 'A disputed succession', hall: 1, face: c && portrait(c), text: [esc(p.x)], warn: 'There was no grown heir of the blood. Order has fallen by 20 in every province, and the courtiers trust the new ruler less.', opts: [['Open the treasury to the elders', `−${n} gold. +12 order everywhere`, () => { if (F(me).gold < n) return; F(me).gold -= n; all(12); plog('The elders have sworn to the new ruler.', 'good'); }, g < n ? `${n} gold are needed` : ''],
    ['Seize the loudest of the doubters', '+7 order everywhere. −10 prestige. −8 loyalty at court', () => { all(7); F(me).pres = Math.max(0, F(me).pres - 10); for (const x of charsOf(me)) if (!x.fam) x.loy = Math.max(0, x.loy - 8); }], ['Let time prove him', 'Nothing more is lost, nothing is mended', null]] });
}
const optP = (t, d) => `<p class="opt"><b>${t}</b><br>${d}</p>`; // what an answer brings, told above the buttons
const steppeTown = p => peopleOf(p) === 'st' && !(G.prov[p].b.fort > 0);
function showPend(p) {
  const me = G.player;
  const env = (f, o) => tale(Object.assign({ hall: 1, face: ruler(f) ? portrait(ruler(f)) : FLAGPNG[f] || flagURL(f) }, o)), nm = f => esc(fname(f));
  if (p.k === 'fl') { const e = FLAVOR.find(x => x.id === p.id); if (!e) return pump(); const g = F(me).gold, opts = e.o.map((o, i) => [esc(o[0]), esc(o[1]), null, esc(flavorNo(p.id, i) || ''), `onclick="A.flav('${p.id}',${i},${p.n ? `'${p.n}'` : 'null'})"`]); if (e.o.every((o, i) => flavorNo(p.id, i))) opts.push([e.o.every(o => o[3] && g < o[3]) ? 'The treasury is empty. Let it pass' : 'Nothing can be done. Let it pass', '−2 prestige', null, '', 'onclick="closeModal();FV.pres(-2);after()"']); tale({ id: p.id, pic: PIC_FL[p.id], title: esc(p.t), text: [esc(p.x)], opts }); return; }
  if (p.k === 'news') { const c = p.c && G.chars[p.c]; tale({ id: p.id, pic: p.id && PIC_EV[p.id], hall: c || /^(A Coronation|A New Ruler)$/.test(p.t), face: c && portrait(c), title: esc(p.t), text: [esc(p.x)], warn: p.war ? esc(p.war) : '' }); }
  else if (p.k === 'capital') showCapital(p);
  else if (p.k === 'crisis') showCrisis(p);
  else if (p.k === 'gates') showGates(p);
  else if (p.k === 'quest') tale({ title: esc(p.t), place: 'A deed for the Chronicle', text: [esc(p.x), `<span class="good">Accomplished. ${esc(p.r)}</span>`] });
  else if (p.k === 'ev') { const e = EVENTS.find(x => x.id === p.id); tale({ id: p.id, pic: PIC_EV[p.id], title: esc(p.t), text: [esc(p.x)], warn: p.war ? esc(p.war) : '', opts: e.ch.opts.map((o, i) => [esc(o[0]), esc(o[1]), () => evChoose(p.id, i)]) }); }
  else if (p.k === 'skill') { const c = G.chars[p.c]; if (!c || !c.alive) return pump(); p.opts = p.opts.filter(t => !c.tr.includes(t)); tale({ hall: 1, face: portrait(c), title: `${esc(c.n)} has grown in renown`, text: [`He has reached level ${c.lvl}. What has he learned?`], opts: p.opts.map(t => [TRAITS[t].n, TRAITS[t].d, () => c.tr.push(t)]).concat([['He is simply a better commander', '+1 Command', () => { c.cmd = Math.min(10, c.cmd + 1); }]]) }); }
  else if (p.k === 'peace') { if (!alive(p.from) || !atWar(p.from, me)) return pump(); env(p.from, { title: `An envoy from ${nm(p.from)}`, text: [`They sue for peace${p.gold ? ` and offer ${p.gold} gold` : ''}.`], opts: [['Let there be peace', `${p.gold ? `+${p.gold} gold. ` : ''}A truce of three years`, () => { if (p.gold) { F(p.from).gold -= p.gold; F(me).gold += p.gold; } makePeace(me, p.from, 12); }], ['Send him away', 'The war goes on', null]] }); }
  else if (p.k === 'demand') { if (!alive(p.from) || atWar(p.from, me)) return pump(); env(p.from, { title: `${nm(p.from)} demands our submission`, text: ['“Swear the oath and send us 15% of your revenue, or we come and take all of it.”'], opts: [['Then it is war', 'They march on us at once', () => declareWar(p.from, me)], ['We bow the head', `15% of our revenue goes to them, and their wars are ours. +15 relations.${oathTip(me, p.from)}${freeTip()}`, () => setVassal(me, p.from)]] }); }
  else if (p.k === 'offer') { if (!alive(p.from) || atWar(p.from, me) || trading(p.from, me)) return pump(); env(p.from, { title: `A proposal from ${nm(p.from)}`, text: ['They propose a trade agreement: caravans to pass freely between our lands.'], opts: [['Let the caravans pass', 'Income from trade every season. +5 relations', () => { G.trade[K(me, p.from)] = 1; addRel(me, p.from, 5, 'Trade between us'); }], ['Not now', 'Nothing changes between us', null]] }); }
  else if (p.k === 'call') { if (!alive(p.ally) || !alive(p.foe) || atWar(me, p.foe)) return pump(); env(p.ally, { title: 'A call to arms', text: [`${p.guar ? 'We have sworn to protect' : 'Our ally'} ${nm(p.ally)}${p.guar ? ', and' : ' is at war with'} ${nm(p.foe)}${p.guar ? ' has marched on them. They ask us to keep our word.' : ' and asks us to honour the alliance.'}`], opts: [['Saddle the horses', `War with ${nm(p.foe)}`, () => declareWar(me, p.foe, { noCall: 1 })], ['They must stand alone', `${allied(p.ally, me) ? 'The alliance ends. ' : 'Our word to them is broken. '}−30 relations with ${nm(p.ally)}. −5 prestige`, () => { delete G.ally[K(me, p.ally)]; if (G.guar) delete G.guar[me + '>' + p.ally]; addRel(me, p.ally, -30, 'We did not come to their aid'); F(me).pres -= 5; }]] }); }
  else if (p.k === 'spy' || p.k === 'ransom' || p.k === 'asklend') pendSpy(p);
  else if (p.k === 'arrive' || p.k === 'cult' || p.k === 'invite') pendCult(p);
  else if (p.k === 'beysucc' || p.k === 'beydemand') pendBey(p);
  else if (p.k === 'end') showOver(true);
  else pump();
}
// the towns that fell last, in the season the house fell: who took each and what stood on its walls
function lastTowns() {
  const me = G.player, l = G.prov.map((s, p) => [s, p]).filter(x => x[0].prevO === me && x[0].o !== me && x[0].capT >= 0), t = Math.max(...l.map(x => x[0].capT)); if (!l.length) return '';
  const now = l.filter(x => x[0].capT === t).sort((a, b) => G.prov[b[1]].pop - G.prov[a[1]].pop), rows = now.slice(0, 5).map(([s, p]) => { const R = G.reports.filter(r => r.p === p && r.D.f === me && r.win === 'A').pop(); return `<div class="k-row"><b>${esc(W.P[p].name)}</b><span>${s.o === 'ind' ? 'its own elders' : esc(fname(s.o))}${R ? `, ${bigNum(R.D.m0)} of ours against ${bigNum(R.A.m0)}` : ''}</span></div>`; });
  return `<h3 class="t">The last to fall</h3>${rows.join('')}${now.length > 5 ? `<p class="dim">and ${now.length - 5} more</p>` : ''}`;
}
function showOver(fin) {
  const me = G.player, sc = score(me), fs = F(me), q = Object.values(fs.q).filter(x => x === 'done').length;
  const rank = sc > 900 ? 'Shadow of God upon the Caucasus' : sc > 600 ? 'A Second Nadir' : sc > 400 ? 'Great Khan' : sc > 250 ? 'Renowned Prince' : sc > 120 ? 'A Survivor' : 'A Footnote';
  const head = G.over === 'lost' ? ['Your house has fallen', 'The last of your lands is gone. Your name will be a line in another man\'s chronicle.'] : G.over === 'pension' ? ['A Pension and a Quiet House', 'You lived out your days comfortably, watched by polite officers. Your country became a province.'] : G.over === 'exodus' ? ['The Great Return', 'Seven months and three thousand versts. Of the hundred and seventy thousand who left the Volga, barely a third reached the Ili. But they reached it.'] : ['1830 — The Age of the Khanates Ends', 'Eighty-two years after the death of Nadir Shah, the map has been redrawn. This is what you made of it.'];
  const R = reigns(), W_ = cultOf(me).works, st = fs.st, cell = (v, t) => kLed(t, v), end = () => { started = false; showMenu('main'); };
  const maps = `<div class="k-maps">${[[1, '1748'], [0, G.year + (G.over === 'pension' ? ', a Russian province' : G.over === 'exodus' ? ', the camps are empty' : '')]].map(x => `<figure><img src="${realmMap(x[0])}" alt=""><figcaption>${x[1]}</figcaption></figure>`).join('')}</div>`;
  const acts = G.over ? [['Main menu', end]] : [['Keep playing', null], ['Main menu', end]];
  modal(`<div class="k fresh">${HALL}<div class="k-book k-over"><div class="l"><h2>${head[0]}</h2><div class="scroll"><p>${head[1]}</p><h3 class="t">${rank}</h3><p class="dim">${esc(fname(me))}, ${bigNum(sc)} points</p>${cell(nProv(me), G.over === 'pension' ? 'Provinces given up' : G.over === 'exodus' ? 'Provinces left behind' : 'Provinces')}${cell(vassalsOf(me).length, 'Vassals')}${cell(st.wins, 'Battles won')}${cell(st.taken || 0, 'Towns taken')}${cell(Object.keys(fs.tech).length, 'Arts mastered')}${cell(q, 'Deeds of the Chronicle')}${G.over === 'lost' ? lastTowns() : ''}</div></div>
  <div class="r"><div class="scroll">${maps}<h3 class="t">The house</h3><div class="k-house">${R.slice(-8).map((x, i, a) => { const c = G.chars[x.c]; return `<div>${c ? kMin(portrait(c)) : ''}<b>${esc(x.n)}</b><small>${x.y || 'before'}–${a[i + 1] ? a[i + 1].y : G.over === 'lost' ? G.year : ''}</small></div>`; }).join('')}</div>
  ${(G.hist || []).length > 2 ? yearCharts() : ''}${W_.length ? `<h3 class="t">What remains</h3><p>${W_.slice(-14).map(w => `${esc(w.n)} by ${esc(w.by)} (${w.y})`).join('; ')}.</p>` : ''}</div></div></div>
  <div class="k-ends sh">${acts.map((x, i) => `<button class="btn" onclick="A.mb(${i})">${x[0]}</button>`).join('')}</div></div>`, acts, { force: 1, cls: 'kfull', kind: 'over' }); $('tip').className = 'kt';
}
// our lands picked out on a small map: as they were in 1748, or as they are
function realmMap(then) { const w = MV.cw, h = MV.ch, c = mkCanvas(w, h), x = c.getContext('2d'), im = x.createImageData(w, h), d = im.data, g = W.grid, me = G.player, c0 = hex(FACTIONS[me][1]), gone = !then && G.over === 'pension' ? [62, 96, 78] : !then && G.over === 'exodus' ? [206, 188, 146] : null, pale = Math.abs(c0[0] - 228) + Math.abs(c0[1] - 214) + Math.abs(c0[2] - 178) < 130, col = gone || (pale ? [160, 52, 38] : c0); for (let y = 0, k = 0; y < h; y++) for (let i = 0; i < w; i++, k += 4) { const id = g[Math.min(MAP.H - 1, y * CS + 3) * MAP.W + Math.min(MAP.W - 1, i * CS + 3)], sea = id === SEA || id === BSEA || id === LAKE, mine = v => v < 0xFFF0 && (then ? W.P[v].o0 : G.prov[v].o) === me, own = mine(id), at = (a, b) => g[clamp((y + b) * CS + 3, 0, MAP.H - 1) * MAP.W + clamp((i + a) * CS + 3, 0, MAP.W - 1)], rim = !sea && !own && (mine(at(1, 0)) || mine(at(-1, 0)) || mine(at(0, 1)) || mine(at(0, -1)) || mine(at(1, 1)) || mine(at(-1, -1)) || mine(at(2, 0)) || mine(at(-2, 0)) || mine(at(0, 2)) || mine(at(0, -2))), q = rim ? [58, 30, 20] : sea ? [142, 168, 178] : own ? col : id === WASTE ? [216, 201, 160] : [228, 214, 178]; d[k] = q[0]; d[k + 1] = q[1]; d[k + 2] = q[2]; d[k + 3] = 255; } x.putImageData(im, 0, 0); return c.toDataURL(); }
