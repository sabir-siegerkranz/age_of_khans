#!/usr/bin/env node
// Очередь к продакту и присмотр за командой. Кто раньше встал, тому раньше отвечают.
// Гагаш:   node ochered.js zhdu <имя> "вопрос, черновик или «сдал UI-41»"
//          node ochered.js zapusk <имя> "что это" -- команда …    долгая команда под присмотром
// Продакт: node ochered.js obhod          все, кто ждёт, упал или молчит, самые старые первыми
//          node ochered.js otvet <имя>    ответил: снять его самый старый запрос
//          node ochered.js snyal <имя>    разобрался с его упавшей или зависшей командой
const fs = require('fs'), path = require('path'), { execFileSync, spawn } = require('child_process');
const TEAM = process.env.KH_TEAM || path.join(__dirname, '..'), DIR = path.join(TEAM, '.ochered');
const MIN = 60000, SILENT = +(process.env.KH_SILENT || 25), QUIET_LOG = +(process.env.KH_QUIET_LOG || 20), GRACE = +(process.env.KH_GRACE || 3);
const ensure = () => { fs.mkdirSync(DIR, { recursive: true }); const g = path.join(DIR, '.gitignore'); if (!fs.existsSync(g)) fs.writeFileSync(g, '*\n'); };
const load = kind => { try { return fs.readdirSync(DIR).filter(f => f.startsWith(kind) && f.endsWith('.json')).map(f => { try { return { file: path.join(DIR, f), ...JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8')) }; } catch (e) { return null; } }).filter(Boolean).sort((a, b) => a.t - b.t); } catch (e) { return []; } };
const alive = pid => { try { process.kill(pid, 0); return true; } catch (e) { return e.code === 'EPERM'; } };
const mtime = f => { try { return fs.statSync(f).mtimeMs; } catch (e) { return 0; } };
const git = (d, ...a) => { try { return execFileSync('git', ['-C', d, ...a], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], timeout: 8000 }); } catch (e) { return ''; } };
const last = f => { try { return fs.readFileSync(f, 'utf8').trim().split('\n').pop().slice(0, 140); } catch (e) { return ''; } };

function cards() {
  const out = []; let col = '', txt = ''; try { txt = fs.readFileSync(path.join(TEAM, 'BOARD.md'), 'utf8'); } catch (e) { }
  for (const l of txt.split('\n')) { let m; if ((m = l.match(/^## (.+)/))) col = m[1].trim(); else if ((m = l.match(/^### ([A-Z]+-\d+)/))) out.push({ id: m[1], col, who: '' }); else if (out.length && !out[out.length - 1].who && (m = l.match(/^Кто:\s*([\w-]+)/))) out[out.length - 1].who = m[1]; }
  return out;
}
// когда гагаш последний раз что-то сделал: коммит, правка файла, заметки
function seen(who) {
  const two = /-2$/.test(who), base = { designer: 'art', 'dev-ui': 'ui', 'dev-map': 'map', 'dev-rules': 'rules' }[who.replace(/-2$/, '')], key = base && (two ? '2-' + base : base); let t = Math.max(mtime(path.join(TEAM, who, 'notes.md')), mtime(path.join(DIR, 'zhiv-' + who)));
  if (!key) return t;
  for (const b of git(TEAM, 'worktree', 'list', '--porcelain').split('\n\n')) {
    const d = (b.match(/^worktree (.+)$/m) || [])[1], br = (b.match(/^branch refs\/heads\/(.+)$/m) || [])[1]; if (!d || !br || !br.startsWith('work/' + key)) continue;
    t = Math.max(t, 1000 * +git(d, 'log', '-1', '--format=%ct'));
    for (const l of git(d, 'status', '--porcelain', '-uall').split('\n').slice(0, 300)) if (l) t = Math.max(t, mtime(path.join(d, l.slice(3).replace(/^"|"$/g, '').split(' -> ').pop())));
  }
  return t;
}
// всё, что требует продакта: { t, who, key, text }, самые старые первыми
function look(now = Date.now()) {
  const out = [], runs = load('run-'), asks = load('ask-'), min = t => Math.max(0, Math.round((now - t) / MIN));
  for (const a of asks) out.push({ t: a.t, kind: 'ask', who: a.who, key: 'ask' + a.t + a.who, text: `${a.who}, ждёт ${min(a.t)} мин: ${a.text}` });
  const busy = new Set();
  for (const r of runs) {
    const log = r.file.replace(/json$/, 'log'), lt = Math.max(mtime(log), r.t);
    if (r.exit === undefined && alive(r.pid)) { if (now - lt < (/^жду очередь/.test(last(log)) ? 3 : 1) * QUIET_LOG * MIN) busy.add(r.who); /* в очереди heavy.sh журнал молчит законно: тревога через час */ else out.push({ t: lt, kind: 'run', who: r.who, key: 'q' + r.t, text: `${r.who}: «${r.what}» идёт ${min(r.t)} мин, журнал молчит ${min(lt)} мин. Последняя строка: ${last(log) || 'пусто'}. Посмотри, не зависла ли` }); }
    else { const t = r.end || lt; if (now - t >= GRACE * MIN) out.push({ t, kind: 'run', who: r.who, key: 'f' + r.t, text: `${r.who}: «${r.what}» упала ${min(t)} мин назад (${r.exit === undefined ? 'процесс пропал' : 'код ' + r.exit}). ${last(log)}. Напиши ему: он может не знать` }); }
  }
  const work = cards().filter(c => c.col === 'В работе');
  for (const who of new Set(work.map(c => c.who))) {
    if (!who || who === 'product-manager' || busy.has(who) || out.some(o => o.who === who)) continue;
    const t = seen(who); if (t && now - t >= SILENT * MIN) out.push({ t, kind: 'silent', who, key: 's' + who + Math.round(t / MIN), text: `${who}: ${min(t)} мин без действий, карточка ${work.filter(c => c.who === who).map(c => c.id).join(', ')}. Посмотри, всё ли в порядке` });
  }
  return out.sort((a, b) => a.t - b.t);
}
module.exports = { look, load };
if (require.main === module) {
  const [cmd, who, ...rest] = process.argv.slice(2), t = Date.now();
  if (cmd === 'zhdu' && who && rest.length) {
    ensure(); fs.writeFileSync(path.join(DIR, `ask-${t}-${who}.json`), JSON.stringify({ t, who, text: rest.join(' ') }));
    console.log(`Ты в очереди, перед тобой ${load('ask-').length - 1}. Теперь напиши продакту то же сообщением и бери другое дело.`);
  } else if (cmd === 'otvet' && who) {
    const a = load('ask-').find(x => x.who === who); if (a) { fs.unlinkSync(a.file); console.log('Снято: ' + a.text); } else console.log('Он ничего не ждёт.');
    const n = look()[0]; console.log(n ? 'Следующий: ' + n.text : 'Больше никто не ждёт.');
  } else if (cmd === 'snyal' && who) {
    let n = 0; for (const r of load('run-')) if (r.who === who && (r.exit !== undefined || !alive(r.pid) || t - Math.max(mtime(r.file.replace(/json$/, 'log')), r.t) >= QUIET_LOG * MIN)) { fs.unlinkSync(r.file); try { fs.unlinkSync(r.file.replace(/json$/, 'log')); } catch (e) { } n++; }
    console.log('Снято команд: ' + n);
  } else if (cmd === 'obhod') {
    const l = look(); console.log(l.length ? l.map((x, i) => `${i + 1}. ${x.text}`).join('\n') : 'Никто не ждёт, ничего не упало, все на связи.');
  } else if (cmd === 'zapusk' && who && rest.indexOf('--') > 0) {
    if (fs.existsSync(path.join(DIR, 'PAUZA'))) { console.log('Пауза: долгую команду не запускаю. Сохранись и закончи ход.'); process.exit(3); }
    ensure(); const i = rest.indexOf('--'), what = rest.slice(0, i).join(' '), c = rest.slice(i + 1), f = path.join(DIR, `run-${t}-${process.pid}.json`), log = f.replace(/json$/, 'log');
    for (const r of load('run-')) if (r.who === who && r.what === what && (r.exit !== undefined || !alive(r.pid))) { fs.unlinkSync(r.file); try { fs.unlinkSync(r.file.replace(/json$/, 'log')); } catch (e) { } }
    const me = { t, who, what, pid: process.pid }; fs.writeFileSync(f, JSON.stringify(me)); const w = fs.createWriteStream(log);
    const p = spawn(c[0], c.slice(1), { stdio: ['ignore', 'pipe', 'pipe'] }); for (const s of ['stdout', 'stderr']) p[s].on('data', d => { w.write(d); process[s].write(d); });
    const done = code => { if (code === 0) { for (const x of [f, log]) try { fs.unlinkSync(x); } catch (e) { } } else try { fs.writeFileSync(f, JSON.stringify({ ...me, exit: code, end: Date.now() })); } catch (e) { } process.exit(typeof code === 'number' ? code : 1); };
    p.on('error', e => { w.write(String(e)); console.error(String(e)); done(127); }); p.on('close', (code, sig) => done(code === null ? 'сигнал ' + sig : code));
    for (const s of ['SIGTERM', 'SIGINT', 'SIGHUP']) process.on(s, () => p.kill(s));
  } else { console.log(fs.readFileSync(__filename, 'utf8').split('\n').slice(1, 8).join('\n')); process.exitCode = 1; }
}
