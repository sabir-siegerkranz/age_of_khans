// Идёт ли войско сквозь деревья. Без браузера, из папки игры: node <khanates-team>/tools/derevya.js [подробно]
// Каждый третий город и все его соседи: путь находит сама игра (astar, marchCurve), войско выходит с места стоянки и приходит на место стоянки (высота 60).
// Дерево на пути: treeHit(x, y, .6) под серединой войска, шаг полклетки. Предел — сколько было в dev 001eb657 на тех же местах: 48 походов, 92 дерева.
// Длину пути печатает для сведения: в dev 25629, у 78b106b 23278. Число сезонов правила считают отдельно, здесь его нет.
const fs = require('fs'), path = require('path'), RUN = require(path.join(process.cwd(), 'tools/world.js'))(), loud = process.argv[2] === 'подробно', MAX = [48, 92];
const r = JSON.parse(RUN(`(() => { const ok = new Uint8Array(W.P.length).fill(1), out = [], k = clamp(60 / 190, .26, 3.2) * 1.375; AR.spot = AR.spot || {};
  W.P.forEach((A, i) => { if (i % 3) return; for (const j of A.adj) { if (j < A.id) continue; const Z = W.P[j], c = astar(cellAt(A.x, A.y), cellAt(Z.x, Z.y), ok, 30000); if (!c) continue; const f = armyStand(A.id, 1, k), t = armyStand(Z.id, 1, k), C = marchCurve([[A.x, A.y], ...c.slice(1, -1).map(q => [cellX(q), cellY(q)]), [Z.x, Z.y]], [f[0], f[1]], [t[0], t[1]], A, Z);
    let L = 0, h = 0, was = false, at = []; for (let i = 1; i < C.length; i++) { const a = C[i - 1], b = C[i], d = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(1, Math.ceil(d * 2)); for (let u = 0; u < n; u++) { const x = a[0] + (b[0] - a[0]) * u / n, y = a[1] + (b[1] - a[1]) * u / n, q = !!treeHit(x, y, .6); L += d / n; if (q && !was) { h++; at.push(Math.round(x) + ',' + Math.round(y)); } was = q; } }
    out.push([A.name + '–' + Z.name, h, L, at]); } }); return JSON.stringify(out); })()`));
const bad = r.filter(x => x[1]).sort((a, b) => b[1] - a[1]), trees = r.reduce((s, x) => s + x[1], 0), no = bad.length > MAX[0] || trees > MAX[1];
for (const x of loud ? bad : bad.slice(0, 10)) console.log(`  ${x[0]}: деревьев ${x[1]}, у ${x[3].slice(0, 5).join('; ')}`);
console.log(`походов ${r.length}, с деревом на пути ${bad.length} (предел ${MAX[0]}), деревьев ${trees} (предел ${MAX[1]}), длина ${Math.round(r.reduce((s, x) => s + x[2], 0))}`);
console.log(no ? 'ДЕРЕВЬЯ: НЕЧИСТО' : 'ДЕРЕВЬЯ: ЧИСТО'); process.exit(no ? 1 : 0);
