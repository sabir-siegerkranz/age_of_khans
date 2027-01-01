// Помощь осаждённому городу: проверка RUL-55 и слов «that is enough». Только правила, без Chrome, несколько секунд.
// node pomoshch.js <папка игры>     папка, где лежит src/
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
}`, ctx);
