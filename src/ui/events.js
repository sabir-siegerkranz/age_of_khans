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
  const gc = S.gen && (G.chars[S.gid] || Object.values(G.chars).find(c => c.n === S.gen)); return `<div class="side ${won ? 'won' : 'lost'}">${gc ? `<img class="sgen ${S.died ? 'dead' : ''}" src="${portrait(gc)}" alt="">` : ''}<h3>${fl(S.f)}</h3><div>${S.gen ? `${esc(S.gen)} <span class="dim">(Command ${S.cmd})</span>${S.died ? ' <b class="bad">— slain</b>' : ''}` : '<span class="dim">no general</span>'}</div>
  <div class="big">${S.m0} → ${S.m0 - S.lost} men</div><table>${Object.values(agg).map(a => `<tr><td>${a.n}× ${UNITS[a.t].n}${a.gar ? ' <span class="dim">(garrison)</span>' : ''}</td><td>${a.b}</td><td>→ ${a.a}</td></tr>`).join('')}</table></div>`;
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
  return `<p class="whyw"><b>What decided it.</b> ${f.length ? cap(f.map(c => c[1]).join('; ')) + '.' : 'Courage and luck: on paper it should have gone the other way.'}${g.length ? ` Against that, ${g.map(c => c[1]).join('; ')}.` : ''}</p>`;
}
const isSmall = R => R.D.f === G.player && R.win === 'A' && !R.D.gen && R.D.b.every(u => u.gar);
function showLosses(L) { evWin({ t: `${L.length} towns fell`, k: 'war', seed: L[0].p, x: `<p>They had only the town watch on their walls. An army within reach, or stronger walls, would have made the enemy think again.</p><table class="led">${L.map(R => `<tr><td><b>${W.P[R.p].name}</b></td><td>${fl(R.A.f)}</td><td>${R.D.m0} of the watch against ${R.A.m0}</td><td>${G.prov[R.p].o === G.player ? 'ours again' : 'lost'}</td></tr>`).join('')}</table>`, cls: 'btl' }, [['Continue', null]]); }
function showGates(p) { // a town won by patience deserves its picture
  const P = W.P[p.p], s = G.prov[p.p]; evWin({ t: `${P.name} ${steppeTown(p.p) ? 'submits' : 'opens its gates'}`, sub: `${dateStr()}, after ${p.t} season${p.t > 1 ? 's' : ''} of siege`, k: 'treaty', x: `<p>${steppeTown(p.p) ? `The elders rode out at dawn with kumis and a white felt, and spread it before your horse. The riders${p.f !== 'ind' ? ' of ' + fl(p.f) : ''} have given up their bows, and not a tent was burnt.` : `The elders came out at dawn with bread, salt and the keys on a tray. The garrison${p.f !== 'ind' ? ' of ' + fl(p.f) : ''} has laid down its arms, and not a house was burnt.`}</p><p>${s.pop.toFixed(1)} thousand people are now ours. Order stands at ${r0(s.order)}: a governor and a garrison would settle them sooner.</p>` }, [['See the town', () => { A.selProv(p.p); }], ['Continue', null]]);
}
function showReport(R) {
  const me = G.player, iw = (R.win === 'A' ? R.A.f : R.D.f) === me;
  evWin({ t: `${iw ? 'Victory' : 'Defeat'}: ${R.assault ? 'the assault on' : 'the battle of'} ${W.P[R.p].name}`, sub: `${R.date}, ${TER_NAME[W.P[R.p].ter]}${R.assault ? ', walls ×' + R.wall.toFixed(2) : ''}, ${R.rounds} clash${R.rounds > 1 ? 'es' : ''}`, k: 'war', seed: R.p, cls: 'btl', x: `<div class="sides">${sideHtml(R.A, R.win === 'A')}${sideHtml(R.D, R.win === 'D')}</div>${whyWon(R)}` }, [['Continue', null]]);
}
function showCapital(p) {
  // the court may have fled more than once in a season: one window tells of the lost capital and of the place where the court sits today
  const me = G.player, now = F(me).cap, on = G.pend.filter(x => x.k === 'capital'), via = [...new Set([p.to, ...on.map(x => x.to)])].filter(x => x !== now && x !== p.p); G.pend = G.pend.filter(x => x.k !== 'capital'); if (now < 0 || now === p.p) return pump();
  const s = G.prov[p.p], b = Object.keys(s.b).filter(k => s.b[k]).map(k => bName(k, s.b[k], W.P[p.p].rel)), camp = steppeTown(p.p);
  evWin({ t: `${W.P[p.p].name}, our capital, is lost`, k: 'war', seed: p.p, x: `<p>${fl(p.by)} ${p.how === 'siege' ? 'waited until the bread was gone' : 'took it sword in hand'}. The court left by night with the ${camp ? 'white felts' : 'archive'} and what the mules could carry, and sits now in <b>${W.P[now].name}</b>.${via.length ? ` ${via.map(x => W.P[x].name).join(' and ')}, where it first took refuge, fell in the same season.` : ''}</p>`, note: b.length ? `Left behind: ${esc(b.join(', '))}. A palace, a mint or a great house of prayer must be built anew in the new capital, or the old one won back.` : '' }, [['See the new capital', () => { A.selProv(now); }], ['Continue', null]]);
}
function showCrisis(p) { // nobody of the blood was ready: the player may soften the blow
  const me = G.player, c = G.chars[p.c], g = F(me).gold, n = 60 + nProv(me) * 15, all = v => { for (const q of provsOf(me)) G.prov[q].order = clamp(G.prov[q].order + v, 0, 100); };
  evWin({ t: 'A disputed succession', k: 'throne', seed: 1, face: c, post: c ? `${titleOf(me)} of ${landName(me)}` : '', x: `<p>${esc(p.x)}</p>`, note: 'There was no grown heir of the blood. Order has fallen by 20 in every province, and the courtiers trust the new ruler less.', force: 1,
    a: [['Open the treasury to the elders', `−${n} gold. +12 order everywhere.`, goldNo(n)], ['Seize the loudest of the doubters', '+7 order everywhere. −10 prestige; the courtiers\' loyalty −8.'], ['Let time prove him', 'Nothing more is lost, nothing is mended.']] },
    [['Pay', () => { if (F(me).gold < n) return; F(me).gold -= n; all(12); plog('The elders have sworn to the new ruler.', 'good'); }, '', 1], ['Seize them', () => { all(7); F(me).pres = Math.max(0, F(me).pres - 10); for (const x of charsOf(me)) if (!x.fam) x.loy = Math.max(0, x.loy - 8); }, '', 1], ['Wait', null, '', 1]]);
}
const steppeTown = p => peopleOf(p) === 'st' && !(G.prov[p].b.fort > 0);
function showPend(p) {
  const me = G.player;
  if (p.k === 'fl') { const e = FLAVOR.find(x => x.id === p.id); if (!e) return pump(); const a = e.o.map((o, i) => { const no = flavorNo(p.id, i); return [esc(o[0]), esc(o[1]), /^Not enough gold/.test(no) ? goldNo(o[3]) : no, `A.flav('${p.id}',${i},${p.n ? `'${p.n}'` : 'null'})`]; }); if (a.every(x => x[2])) a.push([e.o.every(o => o[3] && F(me).gold < o[3]) ? 'The treasury is empty; let it pass' : 'Nothing can be done; let it pass', '−2 prestige.', '', 'closeModal();FV.pres(-2);after()']); evWin({ id: p.id, t: esc(p.t), k: e.img, seed: p.id.length, old: PIC_FL[p.id], x: `<p>${esc(p.x)}</p>`, a, force: 1 }, []); return; }
  if (p.k === 'news') { const c = p.c && G.chars[p.c]; evWin({ t: esc(p.t), k: /^(A Coronation|A New Ruler)$/.test(p.t) ? 'throne' : artKeyFor(p.t), seed: p.t.length, old: p.id && PIC_EV[p.id], face: c, post: c && c.role === 'ruler' ? `${titleOf(c.f)} of ${landName(c.f)}` : '', x: `<p>${esc(p.x)}</p>`, note: p.war && esc(p.war) }, [['Continue', null]]); }
  else if (p.k === 'capital') showCapital(p);
  else if (p.k === 'crisis') showCrisis(p);
  else if (p.k === 'gates') showGates(p);
  else if (p.k === 'quest') evWin({ t: esc(p.t), sub: 'A deed for the Chronicle', k: 'feast', seed: 1, x: `<p>${esc(p.x)}</p>`, more: `<p class="good"><b>Accomplished.</b> ${esc(p.r)}</p>` }, [['Continue', null]]);
  else if (p.k === 'ev') { const e = EVENTS.find(x => x.id === p.id); evWin({ t: esc(p.t), k: e.img || artKeyFor(p.t), seed: p.t.length, old: PIC_EV[p.id], x: `<p>${esc(p.x)}</p>`, note: p.war && esc(p.war), a: e.ch.opts.map(o => [esc(o[0]), esc(o[1])]), force: 1 }, e.ch.opts.map((o, i) => [o[0], () => evChoose(p.id, i)])); }
  else if (p.k === 'skill') { const c = G.chars[p.c]; if (!c || !c.alive) return pump(); p.opts = p.opts.filter(t => !c.tr.includes(t)); evWin({ t: `${esc(c.n)} has grown in renown`, face: c, post: 'Level ' + c.lvl, x: '<p>He has seen much and buried many. What has he learned from it?</p>', a: p.opts.map(t => [TRAITS[t].n, esc(TRAITS[t].d)]).concat([['Simply a better commander', '+1 Command']]), force: 1 }, p.opts.map(t => [TRAITS[t].n, () => c.tr.push(t)]).concat([['+1 Command', () => { c.cmd = Math.min(10, c.cmd + 1); }]])); }
  else if (p.k === 'peace') { if (!alive(p.from) || !atWar(p.from, me)) return pump(); evWin({ t: `An envoy from ${esc(fname(p.from))}`, k: 'treaty', x: `<p>They sue for peace${p.gold ? ` and offer <b>${p.gold} gold</b>` : ''}.</p>`, a: [['Accept peace', `${p.gold ? `+${p.gold} gold. ` : ''}A truce of three years.`], ['Send him away', 'The war goes on.']] }, [['Accept peace', () => { if (p.gold) { F(p.from).gold -= p.gold; F(me).gold += p.gold; } makePeace(me, p.from, 12); }], ['Send him away', null]]); }
  else if (p.k === 'demand') { if (!alive(p.from) || atWar(p.from, me)) return pump(); evWin({ t: `${esc(fname(p.from))} demands your submission`, k: 'treaty', x: `<p>"Swear the oath and send us 15% of your revenue, or we come and take all of it."</p>`, a: [['Refuse — it is war', 'They march on us at once.'], ['Bow the head (become their vassal)', `15% of our revenue goes to them, and their wars are ours. +15 relations.${oathTip(me, p.from)}${freeTip()}`]], force: 1 }, [['Refuse — it is war', () => declareWar(p.from, me)], ['Bow the head (become their vassal)', () => setVassal(me, p.from)]]); }
  else if (p.k === 'offer') { if (!alive(p.from) || atWar(p.from, me) || trading(p.from, me)) return pump(); evWin({ t: `A proposal from ${esc(fname(p.from))}`, k: 'caravan', x: `<p>They propose a trade agreement: caravans to pass freely between our lands.</p>`, a: [['Agree', 'Income from trade every season. +5 relations.'], ['Decline', 'Nothing changes between us.']] }, [['Agree', () => { G.trade[K(me, p.from)] = 1; addRel(me, p.from, 5, 'Trade between us'); }], ['Decline', null]]); }
  else if (p.k === 'call') { if (!alive(p.ally) || !alive(p.foe) || atWar(me, p.foe)) return pump(); evWin({ t: `A call to arms`, k: 'war', x: `<p>${p.guar ? 'We have sworn to protect' : 'Our ally'} ${fl(p.ally)}${p.guar ? ', and' : ' is at war with'} ${fl(p.foe)}${p.guar ? ' has marched on them. They ask us to keep our word.' : ' and asks us to honour the alliance.'}</p>`, a: [['Join the war', `War with ${esc(fname(p.foe))}.`], ['Abandon them', `${allied(p.ally, me) ? 'The alliance ends. ' : 'Our word to them is broken. '}−30 relations with ${esc(fname(p.ally))}, −5 prestige.`]], force: 1 }, [['Join the war', () => declareWar(me, p.foe, { noCall: 1 })], ['Abandon them', () => { delete G.ally[K(me, p.ally)]; if (G.guar) delete G.guar[me + '>' + p.ally]; addRel(me, p.ally, -30, 'We did not come to their aid'); F(me).pres -= 5; }]]); }
  else if (p.k === 'spy' || p.k === 'ransom' || p.k === 'asklend') pendSpy(p);
  else if (p.k === 'arrive' || p.k === 'cult' || p.k === 'invite') pendCult(p);
  else if (p.k === 'beysucc' || p.k === 'beydemand') pendBey(p);
  else if (p.k === 'end') showOver(true);
  else pump();
}
// the towns that fell last, in the season the house fell: who took each and what stood on its walls
function lastTowns() {
  const me = G.player, l = G.prov.map((s, p) => [s, p]).filter(x => x[0].prevO === me && x[0].o !== me && x[0].capT >= 0), t = Math.max(...l.map(x => x[0].capT)); if (!l.length) return '';
  const now = l.filter(x => x[0].capT === t).sort((a, b) => G.prov[b[1]].pop - G.prov[a[1]].pop), rows = now.slice(0, 5).map(([s, p]) => { const R = G.reports.filter(r => r.p === p && r.D.f === me && r.win === 'A').pop(); return `<tr><td><b>${W.P[p].name}</b></td><td>${s.o === 'ind' ? 'its own elders' : fl(s.o)}</td><td>${R ? `${R.D.m0} of ours against ${R.A.m0}` : ''}</td></tr>`; });
  return `<h3>The last to fall</h3><table class="led">${rows.join('')}${now.length > 5 ? `<tr><td class="dim">and ${now.length - 5} more</td><td></td><td></td></tr>` : ''}</table>`;
}
function showOver(fin) {
  const me = G.player, sc = score(me), fs = F(me), q = Object.values(fs.q).filter(x => x === 'done').length;
  const rank = sc > 900 ? 'Shadow of God upon the Caucasus' : sc > 600 ? 'A Second Nadir' : sc > 400 ? 'Great Khan' : sc > 250 ? 'Renowned Prince' : sc > 120 ? 'A Survivor' : 'A Footnote';
  const head = G.over === 'lost' ? ['Your house has fallen', 'The last of your lands is gone. Your name will be a line in another man\'s chronicle.'] : G.over === 'pension' ? ['A Pension and a Quiet House', 'You lived out your days comfortably, watched by polite officers. Your country became a province.'] : G.over === 'exodus' ? ['The Great Return', 'Seven months and three thousand versts. Of the hundred and seventy thousand who left the Volga, barely a third reached the Ili. But they reached it.'] : ['1830 — The Age of the Khanates Ends', 'Eighty-two years after the death of Nadir Shah, the map has been redrawn. This is what you made of it.'];
  const R = reigns(), W_ = cultOf(me).works, st = fs.st, cell = (v, t) => `<div><b>${v}</b><span>${t}</span></div>`;
  modal(`${G.over === 'lost' ? artImg('death', 1) : artImg('court', 1)}<h2>${head[0]}</h2><p>${head[1]}</p>
  <div class="finr"><div class="finm"><figure><img src="${realmMap(1)}" alt=""><figcaption>1748</figcaption></figure><figure><img src="${realmMap(0)}" alt=""><figcaption>${G.year}${G.over === 'pension' ? ', a Russian province' : G.over === 'exodus' ? ', the camps are empty' : ''}</figcaption></figure></div><div><div class="frank"><b>${rank}</b><span>${esc(fname(me))}, ${sc} points</span></div><div class="fcell">${cell(nProv(me), G.over === 'pension' ? 'provinces given up' : G.over === 'exodus' ? 'provinces left behind' : 'province' + (nProv(me) === 1 ? '' : 's'))}${cell(vassalsOf(me).length, 'vassals')}${cell(st.wins, 'battles won')}${cell(st.taken || 0, 'towns taken')}${cell(Object.keys(fs.tech).length, 'arts mastered')}${cell(q, 'deeds of the Chronicle')}</div></div></div>
  ${G.over === 'lost' ? lastTowns() : ''}
  ${(G.hist || []).length > 2 ? yearCharts() : ''}
  <h3>The house</h3><div class="freign">${R.slice(-9).map((x, i, a) => { const c = G.chars[x.c]; return `<div>${c ? `<img src="${portrait(c)}" alt="">` : ''}<b>${esc(x.n)}</b><span>${x.y || 'before'}–${a[i + 1] ? a[i + 1].y : G.over === 'lost' ? G.year : ''}</span></div>`; }).join('')}</div>
  ${W_.length ? `<h3>What remains</h3><p>${W_.slice(-14).map(w => `${esc(w.n)} by ${esc(w.by)} (${w.y})`).join('; ')}.</p>` : ''}`,
    G.over ? [['Main menu', () => { started = false; showMenu('main'); }]] : [['Keep playing', null], ['Main menu', () => { started = false; showMenu('main'); }]], { force: 1, wide: 1 });
}
// our lands picked out on a small map: as they were in 1748, or as they are
function realmMap(then) { const w = MV.cw, h = MV.ch, c = mkCanvas(w, h), x = c.getContext('2d'), im = x.createImageData(w, h), d = im.data, g = W.grid, me = G.player, c0 = hex(FACTIONS[me][1]), gone = !then && G.over === 'pension' ? [62, 96, 78] : !then && G.over === 'exodus' ? [206, 188, 146] : null, pale = Math.abs(c0[0] - 228) + Math.abs(c0[1] - 214) + Math.abs(c0[2] - 178) < 130, col = gone || (pale ? [160, 52, 38] : c0); for (let y = 0, k = 0; y < h; y++) for (let i = 0; i < w; i++, k += 4) { const id = g[Math.min(MAP.H - 1, y * CS + 3) * MAP.W + Math.min(MAP.W - 1, i * CS + 3)], sea = id === SEA || id === BSEA || id === LAKE, mine = v => v < 0xFFF0 && (then ? W.P[v].o0 : G.prov[v].o) === me, own = mine(id), at = (a, b) => g[clamp((y + b) * CS + 3, 0, MAP.H - 1) * MAP.W + clamp((i + a) * CS + 3, 0, MAP.W - 1)], rim = !sea && !own && (mine(at(1, 0)) || mine(at(-1, 0)) || mine(at(0, 1)) || mine(at(0, -1)) || mine(at(1, 1)) || mine(at(-1, -1)) || mine(at(2, 0)) || mine(at(-2, 0)) || mine(at(0, 2)) || mine(at(0, -2))), q = rim ? [58, 30, 20] : sea ? [142, 168, 178] : own ? col : id === WASTE ? [216, 201, 160] : [228, 214, 178]; d[k] = q[0]; d[k + 1] = q[1]; d[k + 2] = q[2]; d[k + 3] = 255; } x.putImageData(im, 0, 0); return c.toDataURL(); }
