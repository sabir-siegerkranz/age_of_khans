// The game is many files joined into one script, so names must not repeat between them: node tools/joined-check.js [built.html]
const fs = require('fs'), path = require('path'), vm = require('vm'), root = path.join(__dirname, '..');
const list = fs.readFileSync(path.join(root, 'build.sh'), 'utf8').match(/for f in \[([^\]]+)\]/)[1].match(/[\w/]+/g), seen = {}; let bad = 0;
for (const f of list) for (const m of fs.readFileSync(path.join(root, 'src', f + '.js'), 'utf8').matchAll(/^(?:async )?(?:function|const|let|class) ([A-Za-z_$][\w$]*)/gm)) { if (seen[m[1]] && m[1] !== "portrait") { // portrait: an old drawing in gfx/textures.js, overridden on purpose
    console.log(`${m[1]}: declared in ${seen[m[1]]}.js and ${f}.js`); bad++; } seen[m[1]] = f; }
const h = fs.readFileSync(process.argv[2] || path.join(root, 'Khanates.dev.html'), 'utf8'), i = h.lastIndexOf('<script>') + 8;
try { new vm.Script(h.slice(i, h.lastIndexOf('</script>'))); } catch (e) { console.log(String(e)); bad++; }
console.log(bad ? 'JOINED SCRIPT BROKEN' : 'joined script ok'); process.exit(bad ? 1 : 0);
