// Живая игра: время настоящих кадров, пока игрок что-то делает. Без поправок на занятый компьютер: игрок их не получает.
//   из папки игры: node <khanates-team>/tools/zhivo.js [kachestvo=0|1|2] [plyonka=папка]
// tools/perf.js меряет лучший случай на стоящей карте, а fly.js пропускает кадры до 60 мс. Лаги видно только здесь. Мерь на остывшем компьютере, первым делом.
// plyonka=папка сохраняет 12 снимков марша через 0,1 с: по ним глазами смотрят шаг, прорисовку и дрожание.
const path = require('path'), { open } = require(path.join(process.cwd(), 'tools/cdp.js')), os = require('os');
const a = Object.fromEntries(process.argv.slice(2).map(x => x.split('='))), LIMIT = 33, HITCH = 100;
const DO = { // что делает игрок; каждое — тело кадра k из n
  'стоит у города, вблизи': [120, 'V.dist = 26;'], 'стоит, обычная высота': [120, 'V.dist = 90;'],
  'тянет карту': [180, 'V.dist = 90; V.tx = C.x + Math.sin(k / 30) * 90; V.tz = C.y + Math.cos(k / 30) * 90 - 90;'],
  'приближает и отдаляет': [180, 'V.tx = C.x; V.tz = C.y; V.dist = 163 - 137 * Math.cos(k / 28.6);'],
  'смотрит на марш': [240, 'V.dist = 40; if (k === 0) go(); const p = id && AR.pos[id]; if (p) { V.tx = p[0]; V.tz = p[2]; }'] };
(async () => {
  const B = await open({ w: 1440, h: 900 }); let bad = 0;
  try {
    await B.cdp('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 2, mobile: false });
    await B.load(); await B.start('kar'); if (a.kachestvo) { await B.ev(`localStorage.setItem('kh_q', ${+a.kachestvo}); 0`); await B.load(); await B.ev(`pickF = 'kar'; A.start(); closeModal(); 0`); await B.sleep(1500); }
    await B.ev(`window.ZH = { id: Object.keys(G.armies).find(i => G.armies[i].f === G.player), C: W.P[G.armies[Object.keys(G.armies).find(i => G.armies[i].f === G.player)].city ?? 0] };
      ZH.go = () => { const { id, C } = ZH; if (!id) return; const Z = W.P[C.adj[0]], a = G.armies[id]; a.x = Z.x; a.y = Z.y; a.city = null; startAnim(id, [[C.x, C.y], [(C.x + Z.x) / 2, (C.y + Z.y) / 2], [Z.x, Z.y]]); }; 0`);
    console.log(`Качество ${await B.ev('GFX.q')}, загрузка компьютера ${os.loadavg()[0].toFixed(1)} на ${os.cpus().length} ядер`);
    const run = (n, body) => B.ev(`(async () => { const { id, C, go } = ZH, fr = []; let last = 0; for (let k = 0; k < ${n}; k++) { ${body} reqDraw(); const t = await new Promise(requestAnimationFrame); if (k > 1) fr.push(t - last); last = t; } fr.sort((a, b) => a - b); const q = p => fr[Math.min(fr.length - 1, fr.length * p | 0)]; return [q(.5), q(.95), q(1), fr.filter(x => x > ${LIMIT}).length / fr.length]; })()`);
    for (const [name, [n, body]] of Object.entries(DO)) { const [m, p, w, s] = await run(n, body), no = p > LIMIT || w > HITCH; bad += no ? 1 : 0; console.log(`${no ? 'НЕТ' : ' да'}  ${name}: обычно ${m.toFixed(0)} мс, каждый двадцатый дольше ${p.toFixed(0)}, худший ${w.toFixed(0)}; медленных ${(s * 100).toFixed(0)}%`); }
    if (a.plyonka) { await B.ev(`V.dist = 26; ZH.go(); 0`); for (let i = 0; i < 12; i++) { await B.ev(`{ const p = ZH.id && AR.pos[ZH.id]; if (p) { V.tx = p[0]; V.tz = p[2]; } reqDraw(); } 0`); await B.shot(path.join(a.plyonka, `marsh-${String(i).padStart(2, '0')}.jpg`), { jpg: true, clip: { x: 420, y: 200, width: 600, height: 500 } }); await B.sleep(60); } console.log('Плёнка: ' + a.plyonka); }
    if (B.errs.length) { bad++; console.log('Ошибки страницы: ' + JSON.stringify(B.errs.slice(0, 3))); }
    console.log(bad ? 'ЖИВО: НЕЧИСТО' : 'ЖИВО: ЧИСТО');
  } catch (e) { bad = 1; console.log('ЖИВО: не измерено, ' + String(e).slice(0, 300)); }
  await B.close(); process.exit(bad ? 1 : 0);
})();
