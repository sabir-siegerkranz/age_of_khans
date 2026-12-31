// A comment in the middle of a line that has swallowed the code after it: node tools/lint-comments.js
// Whatever follows '//' is tried as code; words do not parse, statements do. Every tail of the comment is tried, so that prose followed by code is caught too.
const fs = require('fs'), path = require('path'), D = path.join(__dirname, '..', 'src', 'gfx'); let bad = 0;
for (const f of fs.readdirSync(D).filter(f => f.endsWith('.js'))) fs.readFileSync(path.join(D, f), 'utf8').split('\n').forEach((l, i) => {
  const m = /(^|[\s;{}])\/\/ ?(.*)$/.exec(l); if (!m || /^\s*\/\//.test(l)) return;
  const c = m[2], re = /\b(?:mb|m|out|t|g|x|scene)\.\w+\(|\b(?:const|let|var) \w+ =|\b(?:if|for) \(|\b\w+(?:\.\w+)? [-+*]?= [\w.]+\(/g; let k;
  while ((k = re.exec(c))) { const tail = c.slice(k.index); if (!/[;}]\s*$/.test(tail)) break; console.log(f + ':' + (i + 1) + ' code after a comment: ' + tail.slice(0, 110)); bad++; break; }
});
// every source shares one space of names: the same name at the top of two files stops the whole game, though each file by itself is sound
const S = path.join(__dirname, '..', 'src'), all = ['', 'gfx', 'ui'].flatMap(d => fs.existsSync(path.join(S, d)) ? fs.readdirSync(path.join(S, d)).filter(f => f.endsWith('.js')).map(f => path.join(S, d, f)) : []);
try { new (require('vm').Script)(all.map(f => fs.readFileSync(f, 'utf8')).join('\n')); } catch (e) { console.log('THE SOURCES DO NOT STAND TOGETHER: ' + e.message); process.exit(1); }
console.log(bad ? 'COMMENTS SWALLOW CODE: ' + bad : 'COMMENTS OK'); process.exit(bad ? 1 : 0);
