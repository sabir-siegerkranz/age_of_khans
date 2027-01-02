const { open } = require('/Users/orkhangaribov/Desktop/Khanates_kod/khanates-ui/tools/cdp');
(async () => { const B = await open({ w: 1600, h: 900 }), { ev } = B; await B.load(); await B.start('shr'); await B.sleep(500);
console.log(JSON.stringify(await ev(`(()=>{const a=armiesOf('shr')[0];const out=[];for(let p=0;p<G.prov.length;p++){const o=G.prov[p].o;if(o==='shr'||!nearDagestan(p))continue;const c=r0(Math.hypot(W.P[p].x-a.x,W.P[p].y-a.y));out.push([p,W.P[p].name,o,canEnter('shr',p),c])}return {a:W.P[a.p].name,out:out.sort((x,y)=>x[4]-y[4]),lz:['lezgi','tuf','elat','levy'].map(t=>[t,uStr({t,men:100}),unitCost('shr',t),UNITS[t].up]),mp:armyMP(a),nd:nearDagestan(a.p),inc:income('shr').net,gold:F('shr').gold}})()`)));
console.log(B.errs); await B.close(); })();
