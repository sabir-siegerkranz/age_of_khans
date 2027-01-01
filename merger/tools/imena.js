// node imena.js <git ref>: one name declared at the top level of two files of src (or twice in one), and whether all files of build.sh put together are still a program
// build.sh joins the files into one script but checks each of them alone, so this is not seen there. Exit 1 when something is found.
const vm = require('vm'), path = require('path'), { execFileSync } = require('child_process'), ref = process.argv[2], V = path.join(__dirname, '../../../khanates-vypusk');
const git = (...a) => execFileSync('git', ['-C', V, ...a], { encoding: 'utf8', maxBuffer: 1 << 28 }), show = f => git('show', `${ref}:${f}`);
const order = [...show('build.sh').match(/for f in \[('data'[^\]]*)\]/)[1].matchAll(/'([^']+)'/g)].map(m => 'src/' + m[1] + '.js');
const tops = src => { let c = new Set([...src.matchAll(/([A-Za-z_$][\w$]*)\s*(?==(?![=>])|[,}\]:;\n])/g)].map(m => m[1]).concat([...src.matchAll(/\b(?:function\*?|class)\s+([A-Za-z_$][\w$]*)/g)].map(m => m[1]), [...src.matchAll(/\b(?:let|var|const)\s+([A-Za-z_$][\w$]*)/g)].map(m => m[1]))), out = []; // whatever could be a name; the parser decides
  c = [...c].filter(n => { try { new vm.Script(`'use strict';let ${n};`); return true; } catch (e) { return false; } });
  while (c.length) { try { new vm.Script(src + '\n;let ' + c.join(',') + ';'); break; } catch (e) { const m = /Identifier '(.+?)' has already been declared/.exec(e.message); if (!m || !c.includes(m[1])) throw e; out.push(m[1]); c.splice(c.indexOf(m[1]), 1); } } return out; };
const where = {}, all = []; let bad = 0; for (const f of order) { const s = show(f); all.push(s); for (const n of tops(s)) (where[n] = where[n] || []).push(f); }
for (const n in where) if (where[n].length > 1) { bad++; console.log('TWICE', n, where[n].join(', ')); }
let whole = 'ok'; try { new vm.Script(all.join('\n')); } catch (e) { bad++; whole = e.name + ': ' + e.message; }
console.log(ref, 'files', order.length, 'names', Object.keys(where).length, 'twice', Object.values(where).filter(x => x.length > 1).length, '| put together:', whole); process.exit(bad ? 1 : 0);
