#!/usr/bin/env node
// Пауза команды. node pauza.js start | proverka | snyat
// start — хук перестаёт будить, субагенты получают просьбу сохраниться. proverka — что ещё не сохранено; код 0 — можно выключать.
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const TEAM = process.env.KH_TEAM || path.join(__dirname, '..'), DIR = path.join(TEAM, '.ochered'), F = path.join(DIR, 'PAUZA');
const git = (d, ...a) => { try { return execFileSync('git', ['-C', d, ...a], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], timeout: 15000 }).trim(); } catch (e) { return null; } };
const alive = pid => { try { process.kill(pid, 0); return true; } catch (e) { return e.code === 'EPERM'; } };
const cmd = process.argv[2];
if (cmd === 'start') { fs.mkdirSync(DIR, { recursive: true }); if (!fs.existsSync(path.join(DIR, '.gitignore'))) fs.writeFileSync(path.join(DIR, '.gitignore'), '*\n'); if (!fs.existsSync(F)) fs.writeFileSync(F, new Date().toISOString()); console.log('Пауза включена.'); }
else if (cmd === 'snyat') { try { fs.unlinkSync(F); console.log('Пауза снята.'); } catch (e) { console.log('Паузы не было.'); } process.exit(0); }
else if (cmd !== 'proverka') { console.log('node pauza.js start | proverka | snyat'); process.exit(1); }
let bad = 0; const no = t => { bad++; console.log('  НЕТ  ' + t); }, yes = t => console.log('  ок   ' + t);
const list = git(TEAM, 'worktree', 'list', '--porcelain'); if (!list) { no('git не отвечает'); process.exit(1); }
for (const b of list.split('\n\n')) {
  const d = (b.match(/^worktree (.+)$/m) || [])[1], br = (b.match(/^branch refs\/heads\/(.+)$/m) || [])[1] || 'без ветки', n = d && path.basename(d); if (!d || /^bare$/m.test(b)) continue;
  if (!fs.existsSync(d)) { no(`${n}: папки нет на месте, ${d}`); continue; }
  if (/^khanates-proverka/.test(n)) continue; // тестировщики ничего не отправляют: слитое там можно собрать заново
  const all = git(d, 'status', '--porcelain'), st = all === null ? null : all.split('\n').filter(l => l && !/Working folders/.test(l)).join('\n'), un = git(d, 'log', '--oneline', 'HEAD', '--not', '--remotes'); if (st === null || un === null) { no(`${n}: git не отвечает`); continue; }
  const g = git(d, 'rev-parse', '--absolute-git-dir') || '', half = ['MERGE_HEAD', 'rebase-merge', 'rebase-apply', 'CHERRY_PICK_HEAD'].filter(x => fs.existsSync(path.join(g, x)));
  const why = [half.length && 'слияние не закончено', st && `без коммита ${st.split('\n').length}`, un && `не на GitHub коммитов ${un.split('\n').length}`].filter(Boolean);
  why.length ? no(`${n} (${br}): ${why.join(', ')}`) : yes(`${n} (${br})`);
}
let runs = []; try { runs = fs.readdirSync(DIR).filter(f => /^run-.*\.json$/.test(f)).map(f => JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8'))).filter(r => r.exit === undefined && alive(r.pid)); } catch (e) { }
for (const r of runs) no(`${r.who}: ещё идёт «${r.what}»`);
console.log(bad ? 'ЕЩЁ НЕ ВСЁ СОХРАНЕНО' : 'МОЖНО ВЫКЛЮЧАТЬ'); process.exitCode = bad ? 1 : 0;
