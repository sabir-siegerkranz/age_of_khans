// Things out of their place, found from the reckoning of the map alone, without a browser, in some twenty seconds: node tools/place.js
// node tools/place.js break — the check of the check: one boat is carried inland, one moored boat set on land and one tree put in a road; each must be found
const say = (...a) => console.log(...a), T0 = Date.now(), RUN = require('./world')();
const broken = process.argv[2] === 'break', before = RUN('auditPlace()'), sum = L => { const c = {}; for (const e of L) (c[e.t] || (c[e.t] = [])).push(e); return c; }; let bad = before.length;
say('things by the water:', JSON.stringify(RUN("(OCC.things || []).reduce((c, t) => (c[t.k] = (c[t.k] || 0) + 1, c), {})")), '· fishing villages', RUN("W.vill.filter(v => v.res === 'fish').length"), '· reckoned in', ((Date.now() - T0) / 1000).toFixed(0) + ' s');
if (broken) { RUN("{ const b = OCC.things.find(t => t.k === 'boat'), v = W.vill.find(v => !shoreAt(v.x, v.y, 20)); b.x = v.x; b.y = v.y; const m = OCC.things.find(t => t.k === 'afloat'); m.x = v.x; m.y = v.y; const p = roadLine(0)[2]; treeAdd(p[0], p[1], .2); }"); const a = sum(RUN('auditPlace()')), b = sum(before), found = ['boat-away-from-water', 'moored-boat-aground', 'tree-on-road'].filter(k => (a[k] || []).length === (b[k] || []).length + 1); bad = 3 - found.length; say('found of the three misplaced:', found.join(', ') || 'none'); }
else for (const [k, L] of Object.entries(sum(before))) say(k + ':', L.length, '—', L.slice(0, 3).map(e => `${e.x}, ${e.y} ${e.s} (${e.v})`).join('; '));
say('lonely places:', RUN("typeof WILDS === 'undefined' ? '' : WILDS.map(w => w[2] + (w.on ? ' ' + w[0].toFixed(0) + ',' + w[1].toFixed(0) : ' NO GROUND')).join('; ')"));
say(bad ? 'PLACE FAULTS ' + bad : 'PLACE OK'); process.exit(bad ? 1 : 0);
