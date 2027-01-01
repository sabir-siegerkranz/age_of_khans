// Партия на 40 сезонов мышью, кусками по пять: между кусками тестировщик смотрит снимки и сам решает, что делать дальше.
// Из папки со сборкой: bash <khanates-team>/heavy.sh node <khanates-team>/tester/partiya40.js <папка> <держава> <решения.json>
// Решения: по массиву на сезон, шаги по порядку, например
//   [[["key","F4"],["press","#mbody button","Study"],["esc"]], [["space"],["right","Salyan"],["press",".k-fore .k-seal",""]], [], [], []]
//   key F1…F5 | press селектор слова | right город (правый щелчок) | click город | space | esc | shot имя | answer слова (выбор в окне, когда оно встанет)
// План, записи и счёт худших мест: partiya40.md
const fs = require('fs'), path = require('path'), { step, run } = require('./igrok');
const [, , OUT, fac, file] = process.argv, SAVE = path.join(path.resolve(OUT || '.'), 'partiya.json'), plan = file ? JSON.parse(fs.readFileSync(file, 'utf8')) : [[], [], [], [], []];
const VK = { F1: 112, F2: 113, F3: 114, F4: 115, F5: 116 };
step('партия', `${fac}, ${plan.length} сезонов`, 'каждый сезон кончается, ошибок страницы нет', async P => {
  if (fs.existsSync(SAVE)) { P.save = fs.readFileSync(SAVE, 'utf8'); await P.old(1); } else await P.newGame(fac, 1);
  const J = e => P.ev(`JSON.stringify(${e})`).then(s => JSON.parse(s || 'null')), say = [], log = [], seen = {};
  const windows = async n => { let k = 0, choice = 0; for (; k < 16 && await P.open(); k++) { const t = await P.txt('#mbody'), o = await J(`[...document.querySelectorAll('#mbody .opt')].map(e=>[e.innerText.replace(/\\s+/g,' ').trim(),e.disabled])`); if (o.length > 1) choice++; log.push(`   окно: ${t.slice(0, 420)}`); await P.shot(`s${n}-okno${k + 1}`); const want = say.findIndex(w => o.some(x => x[0].includes(w) && !x[1])), i = want >= 0 ? o.findIndex(x => x[0].includes(say.splice(want, 1)[0])) : o.findIndex(x => !x[1]); if (o.length > 1) log.push(`   выбрал${want < 0 ? ' первое, решения не было' : ''}: ${o[i] && o[i][0]}`); if (i >= 0) await P.nth('#mbody .opt', 0, o[i][0].slice(0, 24)); else if (!await P.press('#mbody .k-sacts button', 'End the season')) await P.key('Escape', 27); await P.sleep(700); } return [k, choice]; };
  await windows('0');
  for (const todo of plan) {
    const n = await P.ev('G.turn') + 1, did = []; for (const [k, a, b] of todo) { let ok = true; if (k === 'key') await P.key(a, VK[a] || 0); else if (k === 'esc') await P.key('Escape', 27); else if (k === 'space') await P.key('Space', 32, ' '); else if (k === 'press') ok = await P.press(a, b || ''); else if (k === 'answer') say.push(a); else if (k === 'shot') await P.shot(`s${n}-${a}`); else if (k === 'right' || k === 'click') { const q = await P.town(a); ok = !!q; if (q) { await P.move(q[0], q[1], 700); log.push(`   подсказка: ${(await P.tip()).text}`); await P.click(q[0], q[1], k === 'right' ? 'right' : 'left'); await P.sleep(1400); } } if (k !== 'shot' && k !== 'esc') did.push([k, a, b].filter(Boolean).join(' ') + (ok ? '' : ' (НЕ ВЫШЛО)')); }
    for (let i = 0; i < 4 && (await P.open() || await P.ev(`V.army||V.sel!=null||document.querySelector('.k-letter')?1:0`)); i++) await P.key('Escape', 27);
    await P.shot(`s${n}-karta`); const t0 = await P.ev('G.turn'), g0 = await J('[Math.round(F(G.player).gold),provsOf(G.player).length]'); await P.press('#endw .k-end', ''); for (let i = 0; i < 40 && await P.ev('G.turn') === t0; i++) { await P.sleep(400); if (/End the season anyway/.test(await P.txt('#mbody'))) await P.press('#mbody button', 'End the season anyway'); } await P.sleep(1500);
    const [k, choice] = await windows(n), s = await J(`({d:dateStr(),g:Math.round(F(G.player).gold),net:Math.round(income(G.player).net),p:provsOf(G.player).length,pres:Math.round(F(G.player).pres),men:armiesOf(G.player).reduce((t,a)=>t+a.units.reduce((s,u)=>s+u.men,0),0),war:enemiesOf(G.player),L:letterList().map(x=>x[2]),N:G.notes.map(x=>x.m),over:!!G.over})`); for (const m of s.N) seen[m.replace(/\d[\d,]*/g, '#')] = (seen[m.replace(/\d[\d,]*/g, '#')] || 0) + 1;
    log.push(`СЕЗОН ${n} | ${s.d} | решал: ${did.join('; ') || 'ничего'} | окон ${k}, с выбором ${choice} | золото ${g0[0]} → ${s.g} (${s.net} в сезон), земли ${g0[1]} → ${s.p}, люди ${s.men}, престиж ${s.pres}, война ${s.war.join() || 'нет'} | письма: ${s.L.join('; ')} | вести: ${s.N.join(' / ')}`); await P.shot(`s${n}-posle`);
    if (await P.ev('G.turn') === t0) { log.push('СЕЗОН НЕ КОНЧИЛСЯ'); fs.writeFileSync(path.join(path.resolve(OUT), `kusok-${t0}.txt`), log.join('\n')); return [0, log.join('\n')]; } if (s.over) { log.push('ИГРА КОНЧЕНА'); break; }
  }
  fs.writeFileSync(SAVE, await P.ev('JSON.stringify(G)')); log.push('повторы: ' + Object.entries(seen).filter(x => x[1] > 2).map(x => x[1] + '× ' + x[0]).join(' / ')); return [1, '\n' + log.join('\n')]; });
run();
