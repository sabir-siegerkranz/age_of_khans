'use strict';
// ===================== THE MAIN MENU AND THE CHOICE OF A REALM, over the living land =====================
let pickF = 'kar', pickD = 1;
const MN = { scr: null, tab: 'camp', cam: null, to: null, tour: 0, tourT: 0, raf: 0, last: 0 };
const TOUR = [['Shusha', 95, -.25], ['Baku', 105, .35], ['Tiflis', 100, .2], ['Nukha', 95, -.3], ['Derbent', 110, .5], ['Erivan', 105, -.2], ['Tabriz', 105, .25]];
const PLAYABLE = () => Object.keys(FACTIONS).filter(f => !NONPLAY[f]);
const shortName = f => FACTIONS[f][0].replace(/ Khanate|Kingdom of |Principality of | Realm| Communities| Sultanate| Utsmiate| Remnant| Lands| Horde/g, '').replace('Shamkhalate of ', '');
const housesLands = f => W.P.filter(P => P.o0 === f);
function menuWorld() { // the country as it stood in 1748, seen but not yet played
  if (MN.world && G === MN.world) return; newGame(null, 1, 1748); MN.world = G; started = false; V.sel = null; V.army = null; V.vill = null; V.hov = -1; V.polSig = null; mapDirty = true; gfxSeason(0);
}
function frameOf(f) { // where to stand to see the whole of a realm, with the side columns kept clear
  const ps = housesLands(f); let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (const P of ps) { x0 = Math.min(x0, P.x); x1 = Math.max(x1, P.x); y0 = Math.min(y0, P.y); y1 = Math.max(y1, P.y); }
  const d = clamp(Math.max((x1 - x0) * 2.5, (y1 - y0) * 2.4) + 95, 170, 1150), z = (y0 + y1) / 2 + 8; return { x: (x0 + x1) / 2, z: Math.min(Math.max(z, d * .42), z + d * .13), d, yaw: 0 }; // the far edge of the map stays out of sight where it can
}
function menuFly(t, slow) { MN.from = { x: V.tx, z: V.tz, d: V.dist, yaw: V.yaw }; MN.to = t; MN.t0 = performance.now(); MN.dur = slow ? 1 : 1500; menuLoop(); }
function menuLoop() { if (!MN.raf) MN.raf = requestAnimationFrame(menuTick); }
function menuTick(now) {
  MN.raf = 0; if (!MN.scr || document.hidden) { if (MN.scr) setTimeout(menuLoop, 500); return; }
  if (now - MN.last >= 31) { MN.last = now; let move = false;
    if (MN.to) { const u = clamp((now - MN.t0) / MN.dur, 0, 1), e = u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2, a = MN.from, b = MN.to, up = Math.sin(Math.PI * e) * Math.min(260, Math.hypot(b.x - a.x, b.z - a.z) * .35); V.tx = a.x + (b.x - a.x) * e; V.tz = a.z + (b.z - a.z) * e; V.dist = a.d + (b.d - a.d) * e + up; V.yaw = a.yaw + (b.yaw - a.yaw) * e; move = true; if (u >= 1) { MN.to = null; MN.drift = now; } }
    else if (MN.scr === 'main' && GFX.anim) { V.yaw += .00045; V.dist += .012; move = true; if (now - MN.drift > 24000) menuTour(); }
    if (move || GFX.anim) { clampView(); camUpdate(); reqDraw(); } }
  if (MN.to || GFX.anim) menuLoop();
}
function menuTour(first) { const T = TOUR[MN.tour++ % TOUR.length], P = W.P[pid(T[0])], t = { x: P.x + 14, z: P.y, d: T[1], yaw: T[2] }; if (first) { V.tx = t.x; V.tz = t.z; V.dist = t.d; V.yaw = t.yaw; MN.to = null; MN.drift = performance.now(); clampView(); camUpdate(); menuLoop(); } else { menuFly(t); MN.dur = 6500; } }
function showMenu(scr) {
  scr = scr || MN.scr || 'main'; const same = MN.scr === scr, m = $('menu'), st = same && m.querySelector('.plistm') ? m.querySelector('.plistm').scrollTop : null; if (started) { started = false; } menuWorld();
  $('game').style.display = 'block'; $('game').classList.add('inmenu'); $('armyw').style.display = $('panel').style.display = 'none'; m.style.display = 'block'; m.className = 'scr-' + scr; $('tip').style.display = 'none';
  const was = MN.scr; MN.scr = scr; V.mode = scr === 'pick' ? 'pick' : 'pol'; mapDirty = true; if (!same) resize();
  m.innerHTML = typo(scr === 'pick' ? pickHtml() : mainHtml()); if (scr === 'main' && !same) menuTour(was == null || was === undefined); if (scr === 'pick' && !same) menuFly(frameOf(pickF));
  if (st != null) m.querySelector('.plistm').scrollTop = st; else { const on = m.querySelector('.rrow.on'); if (on) on.scrollIntoView({ block: 'center' }); } menuLoop(); reqDraw();
}
function mainHtml() {
  const auto = saveInfo('auto'), any = [1, 2, 3].some(i => saveInfo(i)), it = (n, a, d) => `<button onclick="${a}"><b>${n}</b>${d ? `<span>${d}</span>` : ''}</button>`;
  return `<div class="k"><div class="k-shade k-mshade"></div><div class="mm sh"><h1>Khanates</h1><p class="dim">After Nadir, 1748–1829</p><nav>${auto ? it('Continue', 'A.goCont()', esc(auto)) : ''}${it('New game', "showMenu('pick')", 'Choose a realm and begin in the spring of 1748')}${it('Load game', 'A.loadMenu()', any || auto ? 'Saved games and files' : 'From a file')}${it('Settings', 'A.settings()', '')}${it('How to play', 'A.help()', '')}</nav></div></div>`;
}
const STORY = { // the thirty realms without a written campaign: where they stand in the spring of 1748
  bak: 'A walled town on a bare cape, rich in neft and salt and poor in soldiers. Everyone who wants the Caspian wants Baku, and the strongest of them live an easy ride away.',
  der: 'Whoever holds the wall between the mountain and the sea can bar the road of nations. The townsmen know it too, and choose their masters with care.',
  jav: 'A small khanate where the Kura meets the Araz: fish, pasture, and the road over the Mughan steppe on which Nadir was crowned. Its neighbours are larger, and hungry.',
  nax: 'The Kəngərli guard the middle Araz, between Erivan, Karabakh and Tabriz. Good horsemen, a famous old town, and no neighbour who can be left unwatched.',
  ili: 'A sultanate in the high valleys above Sheki, living by its passes. Whoever crosses the Caucasus here pays, or fights men who know every stone.',
  jar: 'No khan at all: villages that rule themselves, vote for war, and have beaten the armies of shahs. Can free men remain free when kingdoms grow around them?',
  tab: 'The old capital of Azerbaijan, with a great bazaar and proud quarters. It is worth more than any other city in the north, and is harder to hold.',
  khy: 'The Dünbüli emirs keep the road from Tabriz to the Ottoman border. They build and trade, and they need friends on both sides of it.',
  mak: 'A castle under an overhanging cliff at the edge of two empires. Almost nobody can take it. The question is what to do with the rest of the world.',
  qdg: 'Forested mountains north of Tabriz, with copper under them. Small and stubborn, between Karabakh over the river and the great city to the south.',
  ard: 'The city of the Safavids, now in the hands of the Shahsevan. Pilgrims still come to the shrine, and the name of the place still weighs more than its army.',
  sar: 'The Şəqaqi tribe on the road between Tabriz and Ardabil. Many sons, little land, and the habit of solving that in the saddle.',
  mar: 'Orchards under Mount Sahand and the ruins of a famous observatory. A quiet khanate, in a century that has no patience with quiet.',
  zan: 'The gate between Azerbaijan and the Persian plateau. Every claimant to Nadir\'s crown marches through here, and each expects to be fed.',
  gil: 'Silk, rice and rain between the mountains and the Caspian. The merchants of three empires come to Rasht; the claimants to the throne come for the merchants\' gold.',
  ime: 'A kingdom behind mountains, torn by its own great houses and by the slave trade that feeds the coast. A king who could master the first might end the second.',
  min: 'The Dadiani hold the lowland of Colchis, half in the Ottoman shadow, never quite obedient to anyone.',
  abk: 'A green coast between the sea and the snow, where the Shervashidze princes balance the Porte against the clans of the valleys.',
  sha: 'The shamkhal is the oldest title in Daghestan, and the Kumyk plain its best land. Shah and Tsar have both written to Tarki. Both expect an answer.',
  ava: 'The nutsals of Khunzakh rule the high plateau, and half of Georgia bars its doors when they ride. Strong men, thin soil: the plains look very green from here.',
  gaz: 'The Laks of Kumukh gave Nadir some of his worst years. The old lion Surkhay is gone, but the swords and the silversmiths remain.',
  kai: 'The Utsmi rules by a written code older than his house, over hills that watch the coast road. The armourers of Kubachi live next door.',
  kab: 'Princes, uorks and the best horses of the North Caucasus. Russia already has forts on the lower Terek and will want more, and the princes cannot agree what to do about it.',
  che: 'Towers, forests and free villages that own no prince. When they stand together no one passes. They seldom stand together.',
  cir: 'A land of many princes from the Kuban to the sea, courteous, warlike and divided. The Khan of Crimea claims it, and so will others.',
  nog: 'What remains of a great horde still moves with its herds between the Kuma and the Kuban. Ploughs and forts are closing the grass from every side.',
  kal: 'Buddhists on the Volga, far from the pastures of their fathers. The Tsaritsa\'s officials grow bolder, and the old men speak of the road back to the Ili.',
  adl: 'The Valis of Ardalan have governed the Kurdish hills for four centuries by knowing when to bow. Between the Ottomans and three Persian claimants, it is time to know it again.',
  znd: 'Karim Khan leads a modest tribe and a small host, and will not call himself shah. Of all who fight over Nadir\'s inheritance, he alone seems to want peace afterwards.',
  afs: 'You hold what is left of Nadir\'s empire: a title, some treasure, and governors who no longer answer letters. It was all yours a year ago.',
};
const DIFF = [['Gentle', 'Richer revenues, calmer towns, 300 gold to begin with.'], ['Historical', 'As it was.'], ['Harsh', 'Leaner revenues, restless towns, bolder neighbours.']];
const NAT_TXT = { tax: v => pct(v) + ' taxes', res: v => pct(v) + ' from villages', trade: v => pct(v) + ' trade', port: v => pct(v) + ' from harbours', growth: v => pct(v) + ' growth of the people', upkeep: v => pct(v) + ' army upkeep', build: v => pct(v) + ' cost of buildings', fort: v => pct(v) + ' cost of walls', inf: v => pct(v) + ' cost of foot', cav: v => pct(v) + ' cost of horse', art: v => pct(v) + ' cost of guns', merc: v => pct(v) + ' cost of hired swords', order: v => num(v) + ' order everywhere', know: v => num(v) + ' knowledge a season', pres: v => num(v) + ' prestige a year', dip: v => num(v) + ' in every negotiation', loy: v => num(v) + ' loyalty at court', cap: v => num(v) + ' provinces the divan can govern', rec: v => num(v) + ' recruit' + (Math.abs(v) > 1 ? 's' : '') + ' a season in the capital', mp: v => num(v) + ' to every march', cvn: v => num(v) + ' caravan', gold: v => num(v) + ' gold at the start', winter: () => 'winter does not slow our armies', faith: v => 'other faiths resent us ' + Math.round(v * 100) + '% less', loot: v => pct(v) + ' plunder from villages' };
const pct = v => (v > 0 ? '+' : '−') + Math.round(Math.abs(v) * 100) + '%', num = v => (v > 0 ? '+' : '−') + Math.abs(v);
function natHtml(f) { return (NATION[f] || []).map(x => `<div class="k-nat" data-tip="${esc(x[1])}"><b>${esc(x[0])}</b> <span class="${x[3] ? 'bad' : 'good'}">${Object.keys(x[2]).map(k => NAT_TXT[k](x[2][k])).join(', ')}</span></div>`).join(''); }
function pickHtml() {
  const f = pickF, C = CAMPAIGNS.find(c => c.f === f), R = RULERS[f], ps = housesLands(f), qn = questsFor(f), ach = getAch(), done = qn.filter(q => ach.includes(f + ':' + q[0])).length, col = PLAYABLE().sort((a, b) => shortName(a).localeCompare(shortName(b), 'az'));
  const row = (x, a, b) => `<button class="rrow ${x === f ? 'on' : ''}" onclick="A.pick('${x}')"><img src="${FLAGPNG[x] || flagURL(x)}" alt=""><span><b>${esc(a)}</b><small>${esc(b)}</small></span></button>`, trs = R[5] || [];
  return `<div class="k pk"><div class="k-shade k-pshade"></div><div class="pkl sh"><button class="btn" onclick="showMenu('main')">Back to the menu</button><div class="pkt k-word"><button class="${MN.tab === 'camp' ? 'btn' : ''}" onclick="A.pickTab('camp')">Campaigns</button><button class="${MN.tab === 'all' ? 'btn' : ''}" onclick="A.pickTab('all')">All ${col.length} realms</button></div>
  <div class="plistm scroll hit">${MN.tab === 'camp' ? CAMPAIGNS.map(c => row(c.f, c.title, shortName(c.f) + ', ' + c.diff)).join('') : col.map(x => row(x, shortName(x), RULERS[x][0])).join('')}</div></div>
  <div class="k-slip pkr"><div class="pkname"><img src="${FLAGPNG[f] || flagURL(f)}" alt=""><h1 class="t">${esc(FACTIONS[f][0])}</h1></div>
  <div class="pkruler">${kMin(portrait({ id: 'menu_' + f, n: R[0], f, role: 'ruler', tr: trs, _age: 1748 - R[1] }))}<div><h2 class="t">${esc(R[0])}</h2><small class="dim">${FACTIONS[f][5]}, ${1748 - R[1]} years old</small>${[['Command', R[2]], ['Stewardship', R[3]], ['Cunning', R[4]]].map(x => `<div class="k-row"><span>${x[0]}</span><b>${x[1]}</b></div>`).join('')}<div>${trs.map(t => `<span class="k-why" data-tip="${esc('<b>' + TRAITS[t].n + '</b><br>' + traitSaid(t, f))}">${TRAITS[t].n}</span>`).join(', ')}</div></div></div>
  <div class="k-facts">${kLed('Lands', `${ps.length} province${ps.length > 1 ? 's' : ''} around ${W.P[pid(FACTIONS[f][4])].name}`)}${kLed('People', bigNum(r0(ps.reduce((t, P) => t + P.pop0, 0)) * 1000))}${kLed('Faith', REL_NAME[FACTIONS[f][2]])}</div>
  <div class="pktxt scroll">${C ? `<h3 class="t">${esc(C.title)}</h3><p>${esc(C.txt)}</p>` : `<p>${esc(azText(STORY[f] || ''))}</p>`}${natHtml(f)}<p class="dim">${done ? `${done} of ${qn.length} deeds done in earlier games.` : `${qn.length} deeds to be done.`}</p></div>
  <div class="pkgo"><div class="pkd k-word">${DIFF.map((d, i) => `<button class="${pickD === i ? 'on' : ''}" onclick="A.diff(${i})" data-tip="${esc('<b>' + d[0] + '</b><br>' + d[1])}">${d[0]}</button>`).join('')}</div><button class="k-seal begin" onclick="A.goNew()" data-tip="${esc('<b>Begin</b><br>Spring 1748')}">Begin</button></div></div></div>`;
}
A.pickTab = t => { MN.tab = t; showMenu('pick'); };
A.pick = f => { if (f === pickF) return; pickF = f; if (MN.tab === 'camp' && !CAMPAIGNS.some(c => c.f === f)) MN.tab = 'all'; V.polSig = null; showMenu('pick'); menuFly(frameOf(f)); };
A.diff = d => { pickD = d; showMenu('pick'); };
A.start = () => { newGame(pickF, pickD); enter(true); };
A.cont = () => { if (load('auto')) enter(); else loadFail(); };
A.loadMenu = () => sheet('load', 'Load a game', ['auto', 1, 2, 3].map(i => [i, saveInfo(i)]).map(x => `<div class="k-row sv"><span><b>${x[0] === 'auto' ? 'Saved by the game' : 'Slot ' + x[0]}</b><small>${x[1] ? esc(x[1]) : 'empty'}</small></span>${deed('Load', `A.goLoad('${x[0]}')`, !x[1])}</div>`).join(''), [['Load from a file', () => $('imp').click()], ['Close', null]]);
const UISIZE = [[.9, 'Small'], [1, 'Usual'], [1.15, 'Large'], [1.3, 'Largest']];
function settingsHtml() {
  const line = (n, l) => `<div class="k-row"><span>${n}</span><span class="k-word">${l}</span></div>`;
  return `<h3 class="t">Settings</h3>${line('Picture', words(QUAL.map((q, i) => [i, q.n, ['No shadows, thinner woods, lower resolution: coolest and longest on battery', 'Shadows and full woods at moderate resolution', 'Sharp shadows at full resolution'][i]]), GFX.q, i => `A.qual(${i})`))}<p class="dim">Changing it reloads the page${started ? '; the game is saved first' : ''}.</p>
  ${line('Interface size', words(UISIZE, userScale(), v => `A.uiSize(${v})`))}${line('Living land', words([[true, 'on', 'Caravans, riders, shepherds, eagles and boats move about and banners stir. It uses more battery.'], [false, 'off']], !!GFX.anim, v => v === !!GFX.anim ? '0' : 'A.living()'))}${line('Letters open by themselves in the first year', words([[true, 'on'], [false, 'off']], lettersOwn(), v => `A.lettersOwn(${v})`))}`;
}
const setAgain = () => { if (started) A.menu(); else A.settings(); };
A.uiSize = v => { try { localStorage.setItem('kh_ui', v); } catch (e) { } fitUI(); if (started) refresh(); setAgain(); };
A.settings = () => sheet('set', 'Settings', settingsHtml(), [['Close', null]]);
A.qual = i => { try { localStorage.setItem('kh_q', i); } catch (e) { } if (started) save('auto'); location.reload(); };
A.lettersOwn = v => { try { localStorage.setItem('kh_letters', v ? '1' : '0'); } catch (e) { } if (!v) slipOff(); setAgain(); };
A.living = () => { GFX.anim = !GFX.anim; try { localStorage.setItem('kh_anim', GFX.anim ? '1' : '0'); } catch (e) { } gfxAnim(); setAgain(); if (!started) menuLoop(); };
const bookWord = (sign, name, go) => `<button onclick="closeModal();A.${go}()"><span class="k-in">${kic(sign)}</span>${name}</button>`; // the word with its sign from the right edge of the map; it opens the book
function enter(fresh) {
  MN.scr = null; MN.world = null; $('armyw').style.display = $('panel').style.display = ''; $('menu').style.display = 'none'; $('game').classList.remove('inmenu'); $('game').style.display = 'block'; started = true; V.read = {}; V.sel = null; V.army = null; V.vill = null; V.hov = -1; V.mode = 'pol'; V.polSig = null; V.reachKey = null; mapDirty = true; resize();
  V.dist = 105; V.yaw = 0; gfxSeason(G.season); const me = G.player; center(F(me).cap >= 0 ? F(me).cap : provsOf(me)[0] ?? Math.max(0, homeOf(me))); refresh();
  if (fresh) { G.flags.first = 1; const C = CAMPAIGNS.find(c => c.f === me); tale({ pic: 'throne', hall: 1, place: `${esc(fname(me))}, spring 1748`, title: C ? esc(C.title) : esc(fname(me)), text: [C ? esc(C.txt) : esc(azText(STORY[me] || '')), `Choose what to study under ${bookWord('scroll', 'Knowledge', 'tech')}. Click a town to build in it. The deeds your house may be remembered for stand in the ${bookWord('book', 'Chronicle', 'chron')}.`], opts: [['Let us begin', '', null], ['Tell me first how a realm is ruled', '', () => A.help()]] }, { force: 0 }); }
  else pump();
  idleWarm();
}
let flagsT = 0;
function flagsLoaded(f) { delete TX['fu_' + f]; clearTimeout(flagsT); flagsT = setTimeout(() => { if (started) refresh(); else if (MN.scr) showMenu(); }, 60); }
// how long a piece of work took last time on this computer: the bars of both waiting screens run by it
function lastMs(k, d) { try { const v = +localStorage.getItem(k); return v > 200 && v < 180000 ? v : d; } catch (e) { return d; } }
function keepMs(k, v) { try { localStorage.setItem(k, Math.round(v)); } catch (e) { } }
// the bar moves by transform alone, so it goes on while the page is busy; it slows toward the end and is full only when the work is done
function runBar(s, ms) { s.style.transition = 'none'; s.style.transform = 'scaleX(0)'; s.getBoundingClientRect(); s.style.transition = `transform ${Math.round(ms * 1.15)}ms cubic-bezier(.3,.55,.6,1)`; s.style.transform = 'scaleX(.96)'; }
const weaveHtml = () => { const o = CARPET; return `<b>${`<img alt="" src='${o.replace(/^url\(["']?|["']?\)$/g, '')}'>`.repeat(16)}</b>`; };
window.addEventListener('load', () => { // the title is already there (index.tpl.html); now the long work of raising the mountains
  const ff = /Firefox/.test(navigator.userAgent), ms = lastMs('kh_boot', ff ? 20000 : 6000);
  $('menu').innerHTML = `<div class="splash"><h1>Khanates</h1><p>The land is being drawn</p><i>${weaveHtml()}</i><u><s></s></u><small>${ms > 12000 ? `About ${ms > 50000 ? 'a minute' : ms > 25000 ? 'half a minute' : 'a quarter of a minute'}${ff ? ' in Firefox; Chrome, Edge and Safari are quicker' : ''}.` : 'This takes a few seconds.'}</small></div>`; // the ornament must be on the screen before the long work begins: afterwards the page has no moment to draw it
  Promise.race([Promise.all([...document.querySelectorAll('.splash img')].map(i => i.decode()).concat(['400 9px Title', '400 9px TitleX', '500 9px Text', '500 9px TextX'].map(f => document.fonts.load(f, 'aə')))), /* the letters of both waiting screens */ new Promise(r => setTimeout(r, 500))]).catch(() => 0).then(() => { runBar(document.querySelector('.splash s'), ms); requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(() => { const t = performance.now(); boot(); /* the first picture of the map is a long work too */ if (GFX.on) requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(() => keepMs('kh_boot', performance.now() - t), 0))); }, 30))); });
});
// ---------- the curtain before a game: it hides the towns while they are being built and goes when the map runs smoothly ----------
const TIPS = ['Almost every number explains itself: rest the pointer on it.', 'A right click sends the army: to march, to besiege, to attack or to join.', 'Give every army a general and every rich province a governor.', 'Below 50 order eats income; below 22 a town may rise.', 'Under Diplomacy what they would agree to stands in a strong hand, the rest in a pale one.', 'A library, a school and a great mosque or church draw poets and scholars.', 'The strongest arts are foreign: a friend who knows them is the best teacher.', 'Only our own people will serve: recruit where they live.', 'Walls must be besieged or stormed; open towns fall with their defenders.', 'The keys Q to U colour the map in seven ways.'];
function curtainFill(f, sub) {
  const c = $('curtain'); if (!c) return; if (f) { const H = hallOf(f); c.querySelector('.cpic').style.backgroundImage = H.pic; c.classList.toggle('chall', !!H.own); }
  if (f) c.querySelector('.cwho').innerHTML = `<img src="${flagURL(f)}" alt=""><h1>${esc(started && G && G.player === f ? fname(f) : FACTIONS[f][0])}</h1>`;
  if (sub) c.querySelector('p').textContent = sub;
}
function go(fn, f, sub) { // fn starts the game and tells whether it did
  if ($('curtain')) return; const c = document.createElement('div'), t0 = performance.now(); c.id = 'curtain'; c.innerHTML = `<div class="cpic" style="background-image:var(--k-divan)"></div><div class="cbox"><div class="cwho"><h1>Khanates</h1></div><p></p><i>${weaveHtml()}</i><u><s></s></u><small>${TIPS[Math.random() * TIPS.length | 0]}</small></div>`; document.body.appendChild(c); curtainFill(f, sub); runBar(c.querySelector('s'), lastMs('kh_enter', 2200));
  const off = () => { const s = c.querySelector('s'); s.style.transition = 'transform .2s'; s.style.transform = 'scaleX(1)'; c.classList.add('off'); setTimeout(() => c.remove(), 420); };
  requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(() => {
    let ok = false; try { ok = fn(); } catch (e) { console.error(e); c.remove(); toast('The game could not be opened.'); return; } if (!ok) { c.remove(); return; }
    curtainFill(G.player, sub || dateStr()); let last = performance.now(), calm = 0; const t1 = last;
    const look = () => { const n = performance.now(), d = n - last; last = n; calm = d < 90 ? calm + 1 : 0; reqDraw(); if (n - t1 > 1300 && calm >= 10 || n - t1 > 12000) { keepMs('kh_enter', n - t0); off(); } else requestAnimationFrame(look); }; requestAnimationFrame(look);
  }, 30)));
}
window.addEventListener('keydown', e => { if ($('curtain')) { e.stopImmediatePropagation(); e.preventDefault(); } }, true);
const loaded = fn => () => { const g = G; fn(); return G !== g; };
A.goNew = () => go(() => { A.start(); return true; }, pickF, 'Spring 1748');
const savedAt = i => (saveInfo(i) || '').replace(/^[^,]*, /, ''); // the name of the realm stands above already
A.goCont = () => go(loaded(A.cont), null, savedAt('auto'));
A.goLoad = i => go(loaded(() => A.load(i)), null, savedAt(i));
function boot() {
  cv = $('map'); ov = $('ovl'); cx = ov.getContext('2d');
  try { initMap(); } catch (e) { console.error(e); const gl = (() => { try { return !!document.createElement('canvas').getContext('webgl2'); } catch (x) { return false; } })(); $('menu').innerHTML = `<div class="nogl"><h1>Khanates</h1><p>${gl ? 'The map could not be drawn, so the game cannot start.' : 'This browser cannot draw the map: it has no WebGL 2, or it is switched off.'}</p><p>Try a current Chrome, Edge, Firefox or Safari and turn on hardware acceleration in its settings.</p><p class="dim">${esc(String(e.message || e)).slice(0, 160)}</p></div>`; return; }
  for (const f in FACTIONS) if (f !== 'ind') flagCanvas(f); initInput(); $('menu').addEventListener('mousemove', e => tipFrom(e)); showMenu('main');
}
