// Помощь осаждённому городу: проверка RUL-55 и слов «that is enough». Только правила, без Chrome, несколько секунд.
// node pomoshch.js <папка игры>     папка, где лежит src/
// По RUL-55 ждём: 2 по 1000 и вторая не пришла — город не устоял, вторая цела; 2 по 1600 и вторая не пришла — первая справляется одна, вторая цела.
// Главное: «приказ обеим, сезон закончен». Сейчас 2 по 1000 против 1200 дают 0 из 20; по RUL-55 должно быть почти 20, а 2 по 500 нет.
const fs = require('fs'), vm = require('vm'), D = process.argv[2];
if (!D || !fs.existsSync(D + '/src/sim.js')) { console.log('Нужна папка игры: node pomoshch.js <папка>'); process.exit(1); }
const src = ['data', 'sim', 'move', 'turn', 'gov', 'muster', 'story', 'estates', 'culture', 'intrigue', 'flavor', 'az'].map(f => fs.readFileSync(D + '/src/' + f + '.js', 'utf8')).join('\n');
const ctx = { console, Date, Math, module: undefined }; vm.createContext(ctx);
vm.runInContext(src + `
;{ buildWorld(); buildMoveGrid();
const WE = 'kar', FOE = 'gan';
function siege(ours, his) { // осада столицы Карабаха в последний сезон; наши армии стоят в соседних городах
  newGame(WE, 1, 5); for (const id in G.armies) delete G.armies[id]; G.pend = []; const p = F(WE).cap; declareWar(FOE, WE, { noCall: 1 });
  const q = provsOf(WE).filter(x => W.P[p].adj.includes(x)), ids = ours.map((n, i) => { const a = mkArmy(WE, q[i], Array(n).fill('levy')); a.mp = armyMP(a); return a.id; });
  mkArmy(FOE, p, Array(his).fill('levy')); G.prov[p].siege = { f: FOE, t: siegeNeed(p) - 1 }; const t = threats(WE).find(t => t.p === p); return { p, ids, says: t && t.saved, save: JSON.stringify(G) };
}
function tries(n, S, act) { let w = 0; for (let k = 0; k < n; k++) { G = JSON.parse(S.save); for (let z = 0; z < k; z++) rnd(); if (act(S)) w++; } return w + ' из ' + n; }
const stand = S => !G.prov[S.p].siege, order = S => { for (const id of S.ids) G.armies[id].dest = { city: S.p }; endTurn(); return G.prov[S.p].o === WE; };
const march = l => S => { for (const id of l(S)) if (G.armies[id]) marchTo(G.armies[id], { city: S.p }); return stand(S); };
const merged = S => { const [a, ...r] = S.ids.map(i => G.armies[i]); for (const b of r) { a.units.push(...b.units); delete G.armies[b.id]; } marchTo(a, { city: S.p }); return stand(S); };
console.log('Враг 1200 у стен столицы Карабаха');
for (const n of [5, 8, 10, 12, 14]) { const S = siege([n, n], 12); console.log('2 по ' + n * 100 + ': письмо «enough» ' + S.says + '; приказ обеим, сезон закончен: город наш ' + tries(20, S, order) + '; осада снята: одна ' + tries(60, S, march(S => S.ids.slice(0, 1))) + ', порознь ' + tries(60, S, march(S => S.ids)) + ', слитые ' + tries(60, S, merged)); }
for (const n of [12, 13, 14, 16]) { const S = siege([n], 12); console.log('Одна ' + n * 100 + ': письмо «enough» ' + S.says + ', осада снята ' + tries(60, S, march(S => S.ids))); }

// Опоздавшая и уведённая: в бою их быть не должно. Смотрим и город, и людей этой армии: кто не дрался, тот никого не потерял
const menOfA = id => G.armies[id] ? G.armies[id].units.reduce((t, u) => t + u.men, 0) : 0;
function pair(n, before, act) { const S = siege([n, n], 12); let whole = 0; G = JSON.parse(S.save); before(S); S.save = JSON.stringify(G); const town = tries(20, S, S => { act(S); endTurn(); if (menOfA(S.ids[1]) >= n * 92) whole++; /* голод берёт до 6 из 100, бой больше */ return G.prov[S.p].o === WE; }); return 'город наш ' + town + ', вторая цела ' + whole + ' из 20'; }
const to = (id, p) => { G.armies[id].dest = { city: p }; }, far = S => provsOf(WE).slice().sort((a, b) => Math.hypot(W.P[b].x - W.P[S.p].x, W.P[b].y - W.P[S.p].y) - Math.hypot(W.P[a].x - W.P[S.p].x, W.P[a].y - W.P[S.p].y))[0];
for (const n of [10, 16]) {
  console.log('2 по ' + n * 100 + ', вторая далеко и не успевает: ' + pair(n, S => { const a = G.armies[S.ids[1]]; place(a, far(S)); a.mp = Math.min(a.mp, 10); }, S => { to(S.ids[0], S.p); to(S.ids[1], S.p); }));
  console.log('2 по ' + n * 100 + ', второй приказ отменён до конца сезона: ' + pair(n, () => {}, S => { to(S.ids[0], S.p); to(S.ids[1], S.p); G.armies[S.ids[1]].dest = null; }));
  console.log('2 по ' + n * 100 + ', вторая подошла в свой ход и уведена до конца сезона: ' + pair(n, S => { for (const id of S.ids) G.armies[id].mp *= 3; }, S => { const home = G.armies[S.ids[1]].city; marchTo(G.armies[S.ids[1]], { city: S.p }); if (G.armies[S.ids[1]]) marchTo(G.armies[S.ids[1]], { city: home }); if (G.armies[S.ids[0]]) to(S.ids[0], S.p); }));
}
}`, ctx);
