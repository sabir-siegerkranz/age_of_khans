#!/usr/bin/env node
// Выпуск в dev: новая сборка должна быть лучше прошлой. Запускать в папке khanates-vypusk, всё слито и закоммичено.
//   node vypusk.js otchet UI-44 MAP-40   заготовка отчёта: что было, что стало, чем лучше
//   node vypusk.js otchet START          первый выпуск, отправная точка: только пока ветки start нет в dev
//   node vypusk.js proverka              можно ли выпускать; ничего не отправляет
//   node vypusk.js pusk                  то же и выпуск: ветка dev, страница dev.html на сайте, файл на рабочем столе
// Главную страницу сайта (index.html, Khanates.html в main) не меняет никогда: в main попадает только dev.html.
const fs = require('fs'), path = require('path'), os = require('os'), { execFileSync } = require('child_process');
const TEAM = process.env.KH_TEAM || path.join(__dirname, '..'), REV = path.join(TEAM, 'reviews');
const run = (a, env) => execFileSync('git', a, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], env: { ...process.env, ...env } }).trim();
const git = (...a) => run(a), ok = (...a) => { try { git(...a); return true; } catch (e) { return false; } };
const [cmd, ...ids] = process.argv.slice(2), die = t => { console.log('СТОП: ' + t); process.exit(1); };
const ROWS = ['Полная проверка tools/check.sh: ALL CLEAN на этом коммите', 'Тесты окон tools/ui*-test.js: все с кодом 0', 'Старое сохранение открылось, три сезона без ошибок в журнале',
  'Восемь кадров прошлой и новой сборки рядом: ни один не стал хуже', 'Скорость zhivo.js и загрузка: не хуже прошлой сборки, в пределах ТЗ', 'Вес сборки: не вырос без причины, меньше 40 МБ', 'Опись: ничего, что умела прошлая сборка, не пропало'];
if (cmd === 'otchet') {
  if (!ids.length || !(ids.length === 1 && ids[0] === 'START') && !ids.every(x => /^[A-Z]+-\d+$/.test(x))) die('назови карточки: node vypusk.js otchet UI-44 MAP-40');
  git('fetch', '-q', 'origin'); const d = new Date(), z = n => String(n).padStart(2, '0'), f = path.join(REV, `vypusk-${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}-${z(d.getHours())}${z(d.getMinutes())}.md`);
  fs.mkdirSync(REV, { recursive: true });
  fs.writeFileSync(f, `# Выпуск\nКарточки: ${ids.join(', ')}\nБыло: ${git('rev-parse', '--short=10', 'origin/dev')}\nСтало: ${git('rev-parse', '--short=10', 'HEAD')}\nВердикт: НЕ ПРОВЕРЕНО\n\n## Чем лучше\nПо строке на карточку: что увидит игрок, снимок «было и стало» из shots/.\n\n## Не хуже\n${ROWS.map(r => `- [не проверено] ${r}`).join('\n')}\n\n## Вынуто из пачки\nкарточка → что сломала → кому вернул\n`);
  console.log(`Заготовка: ${f}\nСобрал и закоммитил заново — поправь строку «Стало».`); process.exit(0);
}
if (cmd !== 'proverka' && cmd !== 'pusk') { console.log(fs.readFileSync(__filename, 'utf8').split('\n').slice(1, 7).join('\n')); process.exit(1); }
const why = [], no = t => why.push(t);
if (!ok('fetch', '-q', 'origin')) die('GitHub не отвечает');
const head = git('rev-parse', 'HEAD'), dev = git('rev-parse', 'origin/dev'), again = head === dev;
if (git('status', '--porcelain', '--untracked-files=no')) no('есть незакоммиченное');
if (!ok('merge-base', '--is-ancestor', 'origin/dev', 'HEAD')) no('в dev появилось новое: влей origin/dev и проверь заново');
if (!ok('cat-file', '-e', 'HEAD:Khanates.html')) no('в коммите нет Khanates.html');
else if (!again && git('rev-parse', 'HEAD:Khanates.html') === git('rev-parse', 'origin/dev:Khanates.html')) no('Khanates.html тот же, что в прошлом выпуске: собери игру и закоммить');
const last = fs.existsSync(REV) ? fs.readdirSync(REV).filter(f => /^vypusk-\d.*\.md$/.test(f)).sort().pop() : null;
if (!last) no('нет отчёта: node vypusk.js otchet <карточки>');
else {
  const s = fs.readFileSync(path.join(REV, last), 'utf8'), h = (s.match(/^Стало:.*?\b([0-9a-f]{7,40})\b/m) || [])[1], cards = ((s.match(/^Карточки:(.*)$/m) || [])[1] || '').match(/[A-Z]+-\d+/g) || [];
  if (!h || !head.startsWith(h)) no(`${last} написан на ${h || '?'}, а выпускаем ${head.slice(0, 10)}`);
  if (!/^Вердикт:\s*ЛУЧШЕ\s*$/m.test(s)) no(`${last}: нет строки «Вердикт: ЛУЧШЕ»`);
  for (const m of s.matchAll(/^- \[(нет|не проверено)\]\s*(.*)$/gmi)) no(`${m[1]}: ${m[2]}`);
  const da = [...s.matchAll(/^- \[(да|разрешено)\]/gmi)].length; if (da < ROWS.length) no(`${last}: строк [да] или [разрешено] ${da}, а нужно ${ROWS.length}`);
  const better = (s.split(/^## /m).find(x => x.startsWith('Чем лучше')) || ''), shots = better.match(/shots\/[^\s)`,;]+\.(?:jpe?g|png|webp)/gi) || [];
  if (!shots.length) no(`${last}: в «Чем лучше» нет снимка «было и стало»`); for (const p of shots) if (!p.includes('*') && !fs.existsSync(path.join(TEAM, p))) no(`снимка нет: ${p}`);
  // картины: сколько нового для глаз; выпуск без них возможен, но причина названа вслух
  const pics = again ? [] : git('diff', '--name-only', '--diff-filter=AM', 'origin/dev', 'HEAD', '--', 'src/img').split('\n').filter(f => /\.(jpe?g|png|webp)$/i.test(f));
  console.log(`Новых и обновлённых картин в выпуске: ${pics.length}`);
  if (!again && !pics.length && !/^Без картин:\s*\S.{9,}/m.test(s)) no('в выпуске нет ни одной картины: добавь готовые или строку «Без картин: почему и когда будут»');
  const first = /^Карточки:\s*START\s*$/m.test(s), inDev = ok('merge-base', '--is-ancestor', 'origin/start', 'origin/dev');
  if (first) { if (!ok('rev-parse', '-q', '--verify', 'origin/start')) no('ветки start нет на GitHub: spasti.sh'); else if (!ok('merge-base', '--is-ancestor', 'origin/start', 'HEAD')) no('в сборке нет ветки start'); else if (inDev && !again) no('отправная точка уже вышла: называй карточки'); }
  else if (!cards.length) no(`${last}: не названы карточки`);
  const V = require('./vorota.js'); for (const id of cards) { const c = V.look(id); if (!c || !c.open) no(`${id}: ворота закрыты, смотри vorota.js ${id}`); else { if (!better.includes(id)) no(`${id}: не сказано, чем стало лучше`); if (!ok('merge-base', '--is-ancestor', c.sent, 'HEAD')) no(`${id}: сданного коммита ${c.sent} в сборке нет`); } }
}
if (why.length) { console.log('НЕ ВЫПУСКАТЬ'); for (const w of why) console.log('  ' + w); process.exit(1); }
if (cmd === 'proverka') { console.log('МОЖНО ВЫПУСКАТЬ'); process.exit(0); }
if (!again) { git('push', '-q', 'origin', 'HEAD:refs/heads/dev'); console.log(`dev: ${dev.slice(0, 10)} → ${head.slice(0, 10)}`); } else console.log('dev уже на этом коммите');
// Страница dev.html: коммит поверх main, в котором меняется ровно один файл
let bad = 0;
try {
  const blob = git('rev-parse', 'HEAD:Khanates.html'), idx = path.join(os.tmpdir(), `kh-vypusk-${process.pid}`), env = { GIT_INDEX_FILE: idx };
  let done = false; for (let i = 0; i < 2 && !done; i++) {
    git('fetch', '-q', 'origin', 'main'); const base = git('rev-parse', 'origin/main');
    run(['read-tree', base], env); run(['update-index', '--add', '--cacheinfo', `100644,${blob},dev.html`], env); const tree = run(['write-tree'], env); fs.rmSync(idx, { force: true });
    if (tree === git('rev-parse', base + '^{tree}')) { done = true; break; }
    const c = git('commit-tree', tree, '-p', base, '-m', `dev.html: сборка dev ${head.slice(0, 10)}`), diff = git('diff', '--name-only', base, c);
    if (diff !== 'dev.html') throw new Error('меняется не только dev.html: ' + diff);
    try { git('push', '-q', 'origin', `${c}:refs/heads/main`); done = true; } catch (e) { if (i) throw e; }
  }
  console.log('Страница dev.html отправлена, на сайте появится через несколько минут');
} catch (e) { bad = 1; console.log('ВНИМАНИЕ: dev выпущен, а dev.html на сайт не ушла: ' + String(e.stderr || e.message).trim().split('\n').slice(-3).join(' ')); }
try { console.log(execFileSync('bash', [path.join(__dirname, 'svezhaya.sh')], { encoding: 'utf8' }).trim()); } catch (e) { bad = 1; console.log('ВНИМАНИЕ: файл на рабочем столе не обновился'); }
console.log(bad ? 'ВЫПУЩЕНО НЕ ВЕЗДЕ' : 'ВЫПУЩЕНО'); process.exitCode = bad;
