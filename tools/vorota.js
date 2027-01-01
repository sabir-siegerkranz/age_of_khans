#!/usr/bin/env node
// Ворота перед dev: можно ли брать карточку в выпуск. Красоту не судит, только честность отчётов.
//   node vorota.js UI-44 [MAP-46 …]        ОТКРЫТО или ЗАКРЫТО и почему; код 0 — всё открыто
//   node vorota.js otchet UI-44 vid|igra   заготовка отчёта: каждая строка «не проверено», пока её не проверили
const fs = require('fs'), path = require('path');
const TEAM = process.env.KH_TEAM || path.join(__dirname, '..');
const read = f => { try { return fs.readFileSync(path.join(TEAM, f), 'utf8'); } catch (e) { return ''; } };
const GATES = { vid: { word: /вид/i, who: 'tester-2', name: 'Вид' }, igra: { word: /игр/i, who: 'tester', name: 'Игра' } };
const STANDARD = {
  vid: { 'А. Дизайн-система': ['Рядом с эталоном, тот же кадр: свет, цвет, материал не хуже', 'Увеличено и линейкой: стыки, опоры, руки, числа ТЗ', 'Серия и соседи: нет одинаковых и чужеродных', 'Правда эпохи: «Знание» и досье'],
    'Б. Техника': ['Файлы: ves.py', 'Движение: shag.js и плёнка', 'Прорисовка: ближе, дальше, вдоль', 'Живая скорость: zhivo.js', 'Исполнение: журнал чист, чужие окна целы'],
    'В. Удобство': ['Масштаб: пять размеров окна', 'Лица и глаза на местах, ничего не обрезано', 'Детализация к расстоянию', 'Главное видно сразу, отклик, закрывается', 'Длинные имена и числа, буквы ə ğ ı ş', 'Свежий судья, дословно'] },
  igra: ['Сливается с origin/dev, собирается, quick чистый на этом коммите', 'Путь игрока мышью и клавишами', 'Опись: всё, что умело старое, работает', 'Края: пусто, ноль, минус, много, длинное имя, чужая держава',
    'Соседи по vliyanie.md, не меньше трёх мест', 'Старое сохранение открылось, сезон заканчивается'] };

function card(id) {
  let on = false, col = ''; const out = [];
  for (const l of read('BOARD.md').split('\n')) {
    if (/^## /.test(l)) { if (on) break; col = l.slice(3).trim(); } else if (/^### /.test(l)) { if (on) break; on = l.slice(4).trim().split(/[\s.]/)[0] === id; }
    if (on) out.push(l);
  }
  if (!out.length) return null;
  const text = out.join('\n'), field = n => (text.match(new RegExp('^' + n + ':\\s*(.+)$', 'm')) || [])[1] || '';
  const sent = [...text.matchAll(/^Сдано:.*$/gm)].map(m => (m[0].match(/\b[0-9a-f]{7,40}\b/) || [])[0]).filter(Boolean).pop() || '';
  const g = field('Ворота'); let gates = Object.keys(GATES).filter(k => GATES[k].word.test(g)); if (!gates.length) gates = Object.keys(GATES);
  return { id, col, title: out[0].slice(4), gates, sent, done: field('Готово, когда'), src: field('Источник') };
}
const same = (a, b) => a && b && (a.startsWith(b) || b.startsWith(a));

// { state: 'net' | 'da' | 'vernut' | 'dyra', why: [], later: [] }
function report(c, gate) {
  const f = `reviews/${c.id}-${gate}.md`, s = read(f), why = [], later = []; if (!s) return { state: 'net', why: [`нет отчёта ${f}, его пишет ${GATES[gate].who}`], later };
  const v = (s.match(/^Вердикт:\s*(НЕ ПРОВЕРЕНО|ПРИНЯТЬ|ВЕРНУТЬ)\s*$/m) || [])[1], hash = (s.match(/^Коммит:.*?\b([0-9a-f]{7,40})\b/m) || [])[1];
  if (c.sent && !same(hash, c.sent)) return { state: 'net', why: [`${f} написан на ${hash || 'неизвестном коммите'}, а сдан ${c.sent}: проверить заново`], later };
  if (!hash) why.push(`${f}: нет строки «Коммит:»`);
  if (!v) why.push(`${f}: нет строки «Вердикт: ПРИНЯТЬ», «ВЕРНУТЬ» или «НЕ ПРОВЕРЕНО»`);
  const rows = [...s.matchAll(/^- \[(да|нет|не проверено|на выпуске|не касается|разрешено)\]\s*(.*)$/gmi)].map(m => ({ k: m[1].toLowerCase(), t: m[2] }));
  const bad = rows.filter(r => r.k === 'нет'), hole = rows.filter(r => r.k === 'не проверено');
  if (!rows.some(r => r.k === 'да')) why.push(`${f}: ни одной строки [да]`);
  for (const r of bad) why.push(`нет: ${r.t}`); for (const r of hole) why.push(`не проверено: ${r.t}`);
  for (const r of rows) { if (r.k === 'на выпуске') later.push(r.t); if (r.k === 'разрешено' && !/DECISIONS/.test(r.t)) why.push(`разрешено без строки в DECISIONS.md: ${r.t}`); }
  if (gate === 'vid') for (const h of Object.keys(STANDARD.vid)) { const part = (s.split(/^## /m).find(x => x.startsWith(h[0] + '.')) || ''); if (!/^- \[[^\]]+\]/m.test(part)) why.push(`${f}: нет раздела «${h}»`); }
  for (const r of rows) if (r.k === 'не касается' && !/\s[—–-]\s*\S/.test(r.t)) why.push(`не касается, а почему? ${r.t}`);
  const shots = [...new Set(s.match(/shots\/[^\s)`,;]+\.(?:jpe?g|png|webp)/gi) || [])];
  for (const p of shots) if (!fs.existsSync(path.join(TEAM, p))) why.push(`снимка нет: ${p}`);
  if (gate === 'vid' && !shots.some(p => path.basename(p).toLowerCase().startsWith(c.id.toLowerCase() + '-'))) why.push(`${f}: нет своего снимка этой карточки, shots/${c.id.toLowerCase()}-vid-1.jpg`);
  if (v === 'ВЕРНУТЬ' && !bad.length) why.push('вердикт ВЕРНУТЬ, но ни одного [нет]: за что вернули?');
  if (v === 'НЕ ПРОВЕРЕНО' && !hole.length) why.push('вердикт НЕ ПРОВЕРЕНО, но не сказано что');
  return { state: v === 'ВЕРНУТЬ' || bad.length ? 'vernut' : why.length ? 'dyra' : 'da', why, later };
}
function look(id) { const c = card(id); if (!c) return null; const r = {}; for (const g of c.gates) r[g] = report(c, g); return { ...c, r, open: !!c.sent && c.gates.every(g => r[g].state === 'da') }; }
module.exports = { look, card, GATES };

if (require.main === module) {
  const a = process.argv.slice(2);
  if (a[0] === 'otchet' && a[1] && GATES[a[2]]) {
    const c = card(a[1]), f = path.join(TEAM, 'reviews', `${a[1]}-${a[2]}.md`); if (!c) { console.error(`Карточки ${a[1]} нет на доске`); process.exit(1); }
    let n = 1; if (fs.existsSync(f)) { n = +((fs.readFileSync(f, 'utf8').match(/проход (\d+)/) || [])[1] || 1) + 1; fs.renameSync(f, f.replace(/\.md$/, `-p${n - 1}.md`)); }
    const done = c.done.split(/;\s*/).map(x => x.trim().replace(/\.$/, '')).filter(Boolean);
    fs.mkdirSync(path.dirname(f), { recursive: true });
    fs.writeFileSync(f, `# ${c.title} — ${GATES[a[2]].name}, проход ${n}\nКоммит: ${c.sent || '?'}\nПроверил: ${GATES[a[2]].who}\nВердикт: НЕ ПРОВЕРЕНО\nИсточник: ${c.src}\n\n## Готово, когда\n${done.map(x => `- [не проверено] ${x}`).join('\n')}\n\n${Object.entries(Array.isArray(STANDARD[a[2]]) ? { 'Обязательное': STANDARD[a[2]] } : STANDARD[a[2]]).map(([h, q]) => `## ${h}\n${q.map(x => `- [не проверено] ${x}`).join('\n')}`).join('\n\n')}\n\n## Вернуть\nгде → что вижу → как должно быть → источник → снимок\n\n## Сильное\n\n## Заметил\n`);
    console.log(`Заготовка: ${f}${n > 1 ? `. Прежний проход рядом, -p${n - 1}: начни с его списка` : ''}`);
  } else if (a.length && a.every(x => /^[A-Z]+-\d+$/.test(x))) {
    for (const id of a) {
      const c = look(id); if (!c) { console.log(`ЗАКРЫТО ${id}: нет на доске`); process.exitCode = 1; continue; }
      console.log(`${c.open ? 'ОТКРЫТО' : 'ЗАКРЫТО'} ${c.title}`); if (!c.open) process.exitCode = 1;
      if (!c.sent) console.log('  на доске нет «Сдано: <коммит>»');
      for (const g of c.gates) { const r = c.r[g]; console.log(`  ${GATES[g].name}: ${{ da: 'принято', vernut: 'вернуть', dyra: 'отчёт не закрыт', net: 'ждёт проверки' }[r.state]}`); for (const w of r.why) console.log('    ' + w); for (const w of r.later) console.log('    смотри на выпуске: ' + w); }
      if (c.open) console.log('  Теперь открой лист и посмотри сам.');
    }
  } else { console.log(fs.readFileSync(__filename, 'utf8').split('\n').slice(1, 4).join('\n')); process.exitCode = 1; }
}
