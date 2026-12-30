'use strict';
// ===================== SAVES, THE MENU OF THE GAME AND THE HELP =====================
function save(slot) { try { G.at = Date.now(); localStorage.setItem('kh_save_' + slot, JSON.stringify(G)); return true; } catch (e) { return false; } }
function load(slot) { try { const s = localStorage.getItem('kh_save_' + slot); if (!s) return false; const g = JSON.parse(s); if (!saveOk(g)) return false; G = g; return true; } catch (e) { return false; } }
function saveOk(g) { if (!g || !g.prov || !g.fac || (g.v !== 2 && g.v !== 3) || g.prov.length !== W.P.length) return false; if (!g.vill || g.vill.length !== W.vill.length) g.vill = W.vill.map(() => ({ l: 1, d: 0 })); g.v = 3; migrate(g); return true; }
function saveInfo(slot) { try { const s = localStorage.getItem('kh_save_' + slot); if (!s) return null; const m = s.match(/"turn":(\d+)/), p = s.match(/"player":"(\w+)"/), at = s.match(/"at":(\d{12,})/), d = at && new Date(+at[1]), two = n => String(n).padStart(2, '0'); return p ? `${fname(p[1])}, ${SEASONS[m[1] % 4]} ${1748 + (m[1] >> 2)}${d ? `, saved ${d.toDateString() === new Date().toDateString() ? 'today' : `${two(d.getDate())}.${two(d.getMonth() + 1)}.${d.getFullYear()}`} at ${two(d.getHours())}:${two(d.getMinutes())}` : ''}` : null; } catch (e) { return null; } }
A.menu = () => {
  modal(`${MBD}<h2>Menu</h2><p class="dim">The game saves itself at the end of every season and when you leave it.</p>
  <h3>Saved games</h3>${[1, 2, 3].map(i => { const v = saveInfo(i), [a, ...b] = (v || '').split(', '); return `<div class="sv"><span>${v ? `${esc(a)}<br><span class="dim">${esc(b.join(', '))}</span>` : `<span class="dim">Slot ${i} is empty</span>`}</span><span class="row"><button onclick="A.save(${i})">Save</button><button ${v ? '' : 'disabled'} onclick="A.goLoad(${i})">Load</button></span></div>`; }).join('')}
  <div class="row fls"><button onclick="A.exp()">Save to a file</button><button onclick="$('imp').click()">Load from a file</button></div>
  ${settingsHtml()}`, [['Resume', null], ['How to play', () => A.help()], ['Save and quit to main menu', () => { if (!G.over) save('auto'); started = false; showMenu('main'); }]], { cls: 'mnd mid', kind: 'gmenu' });
};
A.save = i => { toast(save(i) ? 'Saved.' : 'Could not save.'); A.menu(); };
A.load = i => { if (load(i)) { closeModal(); enter(); } else loadFail(); };
function loadFail() { modal('<h2>The save could not be read</h2><p>It is damaged or was made by an incompatible version of the game.</p>', [['Close', null]]); }
A.exp = () => { const b = new Blob([JSON.stringify(G)], { type: 'application/json' }), a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = `khanates-${G.player}-${G.year}.json`; a.click(); };
A.imp = inp => { const f = inp.files[0]; if (!f) return; const r = new FileReader(); r.onload = () => { try { const g = JSON.parse(r.result); if (!saveOk(g)) throw 0; go(() => { G = g; closeModal(); enter(); return true; }); } catch (e) { toast('Not a valid save file.'); } }; r.readAsText(f); inp.value = ''; };
// the help: four sheets, each seen whole, nothing to scroll; two parts in each column
const HELP = (() => { const k = (...a) => a.map(x => `<kbd>${x}</kbd>`).join(' '), S = (t, ...p) => `<section><h3>${t}</h3>${p.map(x => `<p>${x}</p>`).join('')}</section>`, K = (t, l) => `<section><h3>${t}</h3><dl>${l.map(([a, b]) => `<dt>${k(...a)}</dt><dd>${b}</dd>`).join('')}</dl></section>`; return [
  ['The first season', [
    S('What to do first', 'Open <b>Knowledge</b> and give the scribes something to study.', 'Open <b>Realm</b>, choose a province and press <b>Find the best</b> for a governor. A court without a free man must first hire one.', 'Give the town something to build, then end the season.'),
    S('Numbers', 'Almost every number explains itself: rest the pointer on it.'),
    S('The land', 'Drag to move, scroll or pinch to come closer, drag with the right button to turn.', 'Click anywhere: our province opens its page, a foreign land its diplomacy, the sea closes everything.', 'We see our own lands, those of allies, vassals and neighbours, and the country round our armies. Over the rest lies a haze.'),
    S('History', 'The great events of 1748–1829 arrive in their time. How they end for you is not written. The Chronicle lists the deeds your house may be remembered for.')]],
  ['The keys', [
    K('Windows', [[['F1', '1'], 'Realm'], [['F2', '2'], 'Court'], [['F3', '3'], 'Diplomacy'], [['F4', '4'], 'Knowledge'], [['F5', '5'], 'Chronicle'], [['Esc'], 'close what is open'], [['H'], 'this help']]),
    K('The season', [[['Enter'], 'end the season'], [['Space'], 'the next army that can march']]),
    K('Colours of the map', [[['Q'], 'land'], [['W'], 'realms'], [['E'], 'relations'], [['R'], 'faith'], [['T'], 'peoples'], [['Y'], 'order'], [['U'], 'income']]),
    K('The view', [[['←', '→', '↑', '↓'], 'move'], [['+', '−'], 'closer, farther'], [['[', ']'], 'turn'], [['N'], 'face north']])]],
  ['War and money', [
    S('Armies', 'Click an army and its window opens. Right-click the land to march, a town to enter or besiege, an enemy to attack, one of ours to join. The lit ground is this season’s reach.', 'Under <b>Recruit</b> the clerks find men in all our towns within two seasons’ march, and the recruits come by themselves. Only our own people will serve.'),
    S('War', 'Numbers, arms, ground, walls and above all the general decide a battle. Open towns fall with their defenders; walls must be besieged or stormed. An army on enemy land burns a village every season.'),
    S('Money and order', 'The tax slider shows what every rate would bring and cost. Below 50 order a town pays a fifth less, below 30 only half, and below 22 it may rise and gives no men.', 'Villages, markets, workshops and caravans bring the rest.'),
    S('A growing realm', 'The divan can govern only so many provinces. Beyond that order falls and works are late. A higher rank widens its reach; a shah may put distant provinces under beylerbeys, who build by themselves, keep a share and steal a little.')]],
  ['Court and neighbours', [
    S('Court and estates', 'Give every army a general and every rich province a governor. The five estates are won with buildings, laws and appointments as well as gold, and one’s joy is often another’s grievance.'),
    S('Culture', 'A library, a school and a great house of prayer draw poets, scholars and masters. Protect them: their works remain for ever. Once a year you may call a gathering; those who enjoyed it are easier to talk to.'),
    S('Diplomacy and secrets', 'A green mark means they would agree; the hint shows why. Under <b>Secret work</b> settle a man in a foreign land, let his web grow, and darker things become possible. Others do the same to us: set someone on watch.'),
    S('Borrowed arts', 'The strongest arts are foreign. Trade, alliance or vassalage with one who knows them gives you a teacher; without one the work crawls.')]]]; })();
A.help = (n = 0) => modal(`${MBD}<h2>How to play</h2><div class="htab">${HELP.map((x, i) => `<button class="${i === n ? 'pri' : ''}" onclick="A.help(${i})">${x[0]}</button>`).join('')}</div><div class="hlp2">${[0, 2].map(i => `<div>${HELP[n][1].slice(i, i + 2).join('')}</div>`).join('')}</div><p class="dim cred">Horse model: “Bay Horse” by vinish.dev (vinish.dev/free-3d-models), CC BY 4.0, adapted.</p>`, [['Close', null, null, 1]], { cls: 'mnd mid hlpw', kind: 'help' });
