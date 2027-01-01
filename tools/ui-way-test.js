// The way of an army on the map: it begins at the feet of the figures, touches no roof and no wall, and is the way the march really takes: node tools/ui-way-test.js [outdir]
const { open } = require('./cdp'), path = require('path');
const OUT = process.argv[2] || path.join(require('os').tmpdir(), 'kh-ui-way');
(async () => {
  require('fs').mkdirSync(OUT, { recursive: true }); const B = await open({ w: 1600, h: 900 }), { ev, sleep, cdp } = B; let bad = 0; const ok = (n, c, x) => { if (!c) bad++; console.log((c ? 'ok   ' : 'FAIL ') + n + (x != null && x !== '' ? ' — ' + x : '')); };
  await B.load(); await cdp('Emulation.setDeviceMetricsOverride', { width: 1600, height: 900, deviceScaleFactor: 1, mobile: false });
  for (const [f, goal] of [['kar', 'Dizaq'], ['geo', ''], ['gan', '']]) {
    await B.start(f); await sleep(2500); await ev(`closeModal();A.selArmy(armiesOf(G.player).sort((a,b)=>(b.city===F(G.player).cap)-(a.city===F(G.player).cap))[0].id);V.dist=190;V.yaw=0;camUpdate();0`); await sleep(1500);
    // the same reckoning as under the pointer
    await ev(`window.aim=p=>{const ar=G.armies[V.army],cells=astar(cellAt(ar.x,ar.y),cellAt(W.P[p].x,W.P[p].y),okMask(G.player),50000);V.path={cells,n:cells.length-1,foe:null,seasons:1};drawOverlay();return WAYS[ar.id]};window.lineOf=()=>{const ar=G.armies[V.army],pc=V.path.cells;return wayOf(ar,pc.length+':'+pc[0]+':'+pc[pc.length-1],()=>0,null)};0`);
    const t = JSON.parse(await ev(`JSON.stringify((()=>{const ar=G.armies[V.army],o={town:ar.city!=null?W.P[ar.city].name:'-',n:0,roof:[],far:0,ms:0};for(const p of W.P[ar.p].adj){if(!canEnter(G.player,p))continue;aim(p);const c=lineOf(),q=AR.pos[ar.id];o.n++;o.far=Math.max(o.far,Math.hypot(c[0][0]-q[0],c[0][1]-q[2])/(AR.k*.8));const hit=c.filter(x=>occHit(x[0],x[1],.1,OK_.bld|OK_.wall));if(hit.length)o.roof.push(W.P[p].name+' '+hit.length+' of '+c.length+' at '+hit.slice(0,2).map(x=>x.map(v=>v.toFixed(0)).join(',')+' by '+W.P.reduce((a,b)=>Math.hypot(a.x-x[0],a.y-x[1])<Math.hypot(b.x-x[0],b.y-x[1])?a:b).name).join(' '));}return o})())`));
    ok(f + ', ' + t.town + ': no point of the ways lies on a roof or a wall', t.n > 0 && !t.roof.length, t.n + ' ways' + (t.roof.length ? '; ' + t.roof.join('; ') : '')); ok(f + ': the way begins at the edge of the ring', t.far < 9, t.far.toFixed(1) + ' of 7.5');
    const g = await ev(goal ? `W.byName[${JSON.stringify(goal)}]??W.P.findIndex(P=>P.name===${JSON.stringify(goal)})` : `W.P[G.armies[V.army].p].adj.find(p=>canEnter(G.player,p))`);
    for (const [d, yaw] of [[190, 0], [90, .7], [330, -.9]]) { await ev(`V.dist=${d};V.yaw=${yaw};camUpdate();reqDraw();0`); await sleep(900); await ev(`aim(${g});0`); const r = await ev(`(()=>{const c=lineOf(),q=AR.pos[V.army];return [Math.hypot(c[0][0]-q[0],c[0][1]-q[2])/(AR.k*.8),c.length]})()`); ok(`${f}: at height ${d}, turned ${yaw}, it stays with the army`, r[0] < 9.5 && r[1] > 1, r.map(x => x.toFixed(1)).join(' ')); await B.shot(path.join(OUT, `${f}-${d}.jpg`), { jpg: 1 }); }
    // what zooming costs: the curve is reckoned anew while the figures shift
    const ms = await ev(`(()=>{let m=0;for(let i=0;i<8;i++){delete WAYS[V.army];const a=performance.now();aim(${g});m=Math.max(m,performance.now()-a)}return m})()`); ok(f + ': reckoned within a frame', ms < 16, ms.toFixed(1) + ' ms');
    // the march itself against the line
    await ev(`V.dist=190;V.yaw=0;camUpdate();0`); await sleep(900); await ev(`aim(${g});window.L0=lineOf();window.S0=[];window.ID=V.army;G.armies[ID].mp=99;doMarch(G.armies[ID],{city:${g}});closeModal();window.T0=setInterval(()=>{const q=AR.pos[ID];if(q&&anims[ID])S0.push([q[0],q[2]])},60);0`); await sleep(7000);
    const d = JSON.parse(await ev(`(()=>{clearInterval(T0);const e=L0[L0.length-1],s=L0[0],mid=S0.filter(q=>Math.hypot(q[0]-s[0],q[1]-s[1])>14&&Math.hypot(q[0]-e[0],q[1]-e[1])>14),off=mid.map(q=>Math.min(...L0.map(c=>Math.hypot(c[0]-q[0],c[1]-q[1]))));return JSON.stringify([mid.length,Math.max(0,...off)])})()`)); ok(f + ': the march goes by the line', d[0] > 3 && d[1] < 3, `${d[0]} places, off by ${d[1].toFixed(1)} at most`);
  }
  ok('no page errors', !B.errs.length, B.errs.slice(0, 3).join(' | ')); console.log(bad ? 'WAY TEST: ' + bad + ' FAILED' : 'WAY TEST CLEAN'); await B.close(); process.exit(bad ? 1 : 0);
})();
