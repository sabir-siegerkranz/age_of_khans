// The inspector: rides round the map, lets the land live, and runs the game's own audit (src/gfx/audit.js) at every stop.
//   node tools/inspect.js [--fac shr] [--stops 200] [--out DIR] [--only town|village|road] [--noshots] [--seed N] [--levels]
// The life at each stop is drawn from a seeded sequence, so a run can be repeated exactly; other seeds show other parties and scenes.
const fs = require('fs'), path = require('path'), { open, ROOT } = require('./cdp');
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i < 0 ? d : (process.argv[i + 1] && !process.argv[i + 1].startsWith('--') ? process.argv[i + 1] : true); };
(async () => {
  const out = arg('out', require('path').join(require('os').tmpdir(), 'kh-inspect')), fac = arg('fac', 'shr'), maxStops = +arg('stops', 200), only = arg('only', null), shots = !arg('noshots', false), seed = +arg('seed', 1);
  fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
  const B = await open(); await B.load(); await B.start(fac);
  const res = { static: [], life: [], stops: [], errs: [] }, key = v => v.t + '|' + v.s + '|' + Math.round(v.x / 2) + '|' + Math.round(v.y / 2);
  // 1. the still world, the whole map at once
  res.static = await B.ev('auditStatic().concat(auditScene(), auditArmies(), auditRigs(), auditMeshes())');
  // 2. the stops: every capital, villages of every land and trade, roads
  let stops = await B.ev(`(()=>{const out=[];for(const f in G.fac){if(f==='ind')continue;const c=F(f).cap;if(c<0)continue;const P=W.P[c],g=CT.gate[c]||[P.x,P.y+6];out.push({k:'town',n:P.name,x:P.x,y:P.y,cx:g[0],cy:g[1]+3,r:5,q:.57,qw:.1});}
    const seen={};W.vill.forEach((v,i)=>{const P=W.P[v.p],k=P.ter+v.res;if(seen[k])return;seen[k]=1;out.push({k:'village',n:v.name+' ('+v.res+','+P.ter+')',x:v.x,y:v.y,q:.69,qw:.17});});
    let n=0;for(let i=0;i<W.roads.length&&n<8;i+=Math.ceil(W.roads.length/8)){const rp=roadPts(i);if(rp.len<30)continue;const p=rp.pts[rp.pts.length>>1];out.push({k:'road',n:'road '+i,x:p[0],y:p[1],q:0,qw:.55});n++;}
    return out;})()`);
  if (only) stops = stops.filter(s => s.k === only); stops = stops.slice(0, maxStops);
  const seenL = new Set(); let si = 0;
  for (const s of stops) {
    si++; const r = await B.ev(`(()=>{const s=${JSON.stringify(s)};let sd=(${seed}*2654435761+${si}*7919)>>>0;const rnd0=Math.random;Math.random=()=>{sd|=0;sd=sd+0x6D2B79F5|0;let t=Math.imul(sd^sd>>>15,1|sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};try{const real=window.__lu||(window.__lu=lifeUpdate);lifeUpdate=function(){};for(let i=LF.list.length-1;i>=0;i--)lifeDrop(i);
      V.tx=s.cx||s.x;V.tz=s.cy||s.y;V.dist=42;V.yaw=${((si % 5) * .22 - .44).toFixed(2)};camUpdate();LF.focus={x:s.x,y:s.y,r:s.r||(s.k==='road'?40:9),q:s.q,qw:s.qw};
      const bad=[],kinds={};let t=window.__lt=(window.__lt||5e6)+1e5;motionStart();for(let i=0;i<1500;i++){t+=50;real(t);motionStep(t);if(i%15===14){for(const v of auditLife())bad.push(v);}}for(const v of motionEnd())bad.push(v);
      for(const e of LF.list)kinds[e.kind]=(kinds[e.kind]||0)+1;window.__lt=t;
      return {bad,n:LF.list.length,kinds};}finally{Math.random=rnd0;}})()`);
    const fresh = []; for (const v of r.bad) { const k = v.t + '|' + v.s; if (!seenL.has(s.n + k)) { seenL.add(s.n + k); v.at = s.n; fresh.push(v); } }
    res.life.push(...fresh); res.stops.push({ n: s.n, k: s.k, life: r.n, faults: fresh.length });
    if (shots) { for (const [d, tag] of [[30, 'a'], [62, 'b']]) { await B.ev(`V.dist=${d};camUpdate();window.__lu(window.__lt+=50);draw();0`); await B.sleep(140); await B.shot(path.join(out, String(si).padStart(2, '0') + tag + '_' + s.k + '_' + s.n.replace(/[^\w]+/g, '_').slice(0, 24) + '.jpg'), { jpg: 1 }); } }
    process.stdout.write(`\r${si}/${stops.length} ${s.n.slice(0, 30).padEnd(30)} life ${String(r.n).padStart(3)} faults ${fresh.length}   `);
  }
  const lv = arg('levels', false) ? await B.ev('auditLevels(9)') : null; // every building at every level, last of all: it rebuilds the towns
  res.errs = B.errs.slice(); await B.close();
  const tally = a => { const t = {}; for (const v of a) t[v.t] = (t[v.t] || 0) + 1; return t; };
  const sum = { static: tally(res.static), life: tally(res.life), jsErrors: res.errs.length, stops: stops.length };
  fs.writeFileSync(path.join(out, 'report.json'), JSON.stringify(res, null, 1));
  console.log('\n=== STATIC (whole map) ==='); console.log(sum.static); console.log('=== LIFE (' + stops.length + ' stops) ==='); console.log(sum.life); if (res.errs.length) console.log('JS ERRORS', res.errs.slice(0, 5));
  const ex = {}; for (const v of res.static.concat(res.life)) (ex[v.t] = ex[v.t] || []).push(v); for (const t in ex) console.log(' ', t, '→', ex[t].slice(0, 4).map(v => `${v.s}${v.at ? ' @' + v.at : ''} (${v.x},${v.y}) ${v.v}`).join(' | '));
  if (lv) { console.log('LEVELS ' + (lv.length ? 'FAULTS ' : 'CLEAN ') + lv.length); for (const x of lv.slice(0, 12)) console.log('  ' + x.t + ' ' + x.s + ' ' + x.v); }
  const total = res.static.length + res.life.length + res.errs.length; console.log(total ? `FAULTS: ${total}` : 'CLEAN: 0 faults'); console.log('report and frames in ' + out); process.exit(total ? 1 : 0);
})().catch(e => { console.error('INSPECT FAILED', e); process.exit(2); });
