// How the courts are dressed: node tools/portraits/court.js. Every az realm, twelve games, a court of ten: among the first eight no outline of a hat may be seen more than three times (six outlines: tall papakha of any colour, low papakha, wide fur, turban, cap with a wrap, skullcap)
const fs = require('fs'), vm = require('vm'), D = __dirname + '/../../';
const src = ['data', 'sim', 'move', 'turn', 'gov', 'muster', 'story', 'estates', 'culture', 'intrigue', 'flavor', 'az'].map(f => fs.readFileSync(D + 'src/' + f + '.js', 'utf8')).join('\n');
const M = JSON.parse(fs.readFileSync(D + 'src/img/por/manifest.json', 'utf8')), c = vm.createContext({ console, Math, Date }), ev = s => vm.runInContext(s, c);
ev(src + '\nbuildWorld();buildMoveGrid();var SIL={brown:"black",shag:"furhat"},PORM=' + JSON.stringify(M) + ",POR={},portrait=()=>'';\n" + fs.readFileSync(D + 'src/faces.js', 'utf8').replace("'use strict';", ''));
const court = (f, seed) => JSON.parse(ev(`newGame('${f}',1,${seed});while(charsOf('${f}').length<10)mkChar('${f}',{});JSON.stringify(charsOf('${f}').sort((a,b)=>(b.role==='ruler')-(a.role==='ruler')||(G.fac['${f}'].heir===b.id)-(G.fac['${f}'].heir===a.id)||b.cmd-a.cmd).map(x=>{const m=pickFace(x);return{id:m.id,hat:SIL[m.hat]||m.hat||'none',look:(SIL[m.hat]||m.hat)+' '+m.beard,role:x.fam&&age(x)<30?"heir":innateRole(x),grown:age(x)>=16,prince:!!x.fam&&age(x)<30,as:m.role,bare:m.beard}}))`));
const most = l => { const o = {}; for (const x of l) o[x] = (o[x] || 0) + 1; return Math.max(...Object.values(o)); };
let n = 0, bad = 0, kin = 0, pens = {}, seen = { kar: {}, gan: {} }, twice = 0, alike = {}; const hats = {}, no = M.filter(m => /^(az|ir)$/.test(m.people) && m.role !== 'child' && !m.hat).map(m => m.id);
if (no.length) console.log('no hat in the manifest (named rulers of Iran may have none):', no.join(' '));
for (const f of JSON.parse(ev(`JSON.stringify(Object.keys(FACTIONS).filter(f=>FACTIONS[f][3]==='az'&&f!=='azd'))`))) for (let s = 1; s <= 12; s++) {
  const r = court(f, s), h = most(r.slice(0, 8).map(x => x.hat)); n++; hats[h] = (hats[h] || 0) + 1; if (h > 3) { bad++; console.log('TOO MANY OF ONE HAT', f, s, r.slice(0, 8).map(x => x.id + ' ' + x.hat).join(', ')); }
  const l = most(r.slice(0, 8).filter(x => x.grown).map(x => x.look)); alike[l] = (alike[l] || 0) + 1;
  if (most(r.map(x => x.id)) > 1) { bad++; console.log('ONE PORTRAIT TWICE', f, s); } if (r.some(x => x.id === 'p_ir_04') && r.some(x => x.id === 'p_az_04')) { kin++; bad++; } if (seen[f]) r.forEach(x => seen[f][x.id] = 1); for (const x of r) { if (x.role === 'scribe' && /^(c_|p_az_25$|p_ir_07$)/.test(x.id) || x.id === 'p_ir_04' && x.role !== 'mullah') { bad++; console.log('WRONG FACE FOR THE TRADE', f, s, x.id, x.role); } } for (const x of r) if (x.role === 'scribe' && !x.prince) { const k = !x.grown ? 'child' : /^(scribe|poet)$/.test(x.as) ? 'pen' : x.as; pens[k] = (pens[k] || 0) + 1; if (/^(heir|agent)$/.test(k)) bad++; } twice += r.filter(x => x.grown && x.as === 'mullah' && x.role !== 'mullah').length;
}
// whoever is shown first, a heir or any man under twenty keeps a young face: each grown courtier in turn is asked before him
let old = 0, young = 0; for (const f of ['kar', 'gan', 'shk', 'shr', 'bak', 'qub']) for (let s = 1; s <= 20; s++) for (let k = 0; k < 10; k++) {
  const r = JSON.parse(ev(`newGame('${f}',1,${s});while(charsOf('${f}').length<10)mkChar('${f}',{});(()=>{const l=charsOf('${f}'),g=l.filter(x=>age(x)>=20),y=l.filter(x=>age(x)>=16&&age(x)<20);for(let i=0;i<g.length;i++)pickFace(g[(i+${k})%g.length]);return JSON.stringify(y.map(x=>{const m=pickFace(x);return[m.id,m.age,age(x),x.n]}))})()`));
  for (const x of r) { young++; if (x[1] > 25) { old++; bad++; if (old < 6) console.log('OLD FACE ON A YOUTH', f, s, k, x.join(' ')); } }
}
console.log('youths', young, 'with an old face', old);
const both = Object.keys(seen.kar).filter(x => seen.gan[x]); if (both.length) { bad++; console.log('KARABAKH AND GANJA SHARE', both.join(' ')); }
console.log('courts', n, 'most of one hat among eight', JSON.stringify(hats), 'most of one hat and beard', JSON.stringify(alike), 'scribes look like', JSON.stringify(pens), 'two white-bearded brothers', kin, 'laymen dressed as clerics', twice, 'faults', bad); process.exit(bad ? 1 : 0);
