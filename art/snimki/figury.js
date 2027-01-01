// ART-51: фигуры в самой игре. node art/snimki/figury.js ПАПКА [26,40]  -> voisko-26.jpg, karavan-26.jpg … (1600x900); krupno=1 — ещё и вплотную
const { open } = require('../../tools/cdp'); const dir = process.argv[2], hs = (process.argv[3] || '26,40').split(',').map(Number);
(async () => {
  const B = await open({ w: 1600, h: 900 }); await B.load(process.env.KH_FILE && require('path').resolve(process.env.KH_FILE)); await B.start('kar');
  const look = async (x, z, d, f) => { await B.ev(`V.tx=${x};V.tz=${z};V.dist=${d};V.yaw=0;camUpdate();reqDraw();0`); await B.sleep(2500); await B.ev(`V.tx=${x};V.tz=${z};V.dist=${d};camUpdate();reqDraw();0`); await B.sleep(500); await B.shot(dir + '/' + f, { jpg: 1 }); };
  const a = JSON.parse(await B.ev(`JSON.stringify(Object.keys(AR.g).map(i=>({i,x:AR.g[i].position.x,z:AR.g[i].position.z,f:(G.armies[i]||(G.armies.find&&G.armies.find(q=>q.id==i))||{}).f})))`)); console.log(JSON.stringify(a.slice(0, 6)));
  const P = JSON.parse(await B.ev(`(()=>{const p=W.P.find(P=>P&&P.name==='Şuşa');return JSON.stringify({x:p.x,z:p.y})})()`)), m = a.slice().sort((p, q) => Math.hypot(p.x - P.x, p.z - P.z) - Math.hypot(q.x - P.x, q.z - P.z))[0]; console.log('Şuşa', P, m);
  for (const h of hs) await look(m.x, m.z, h, `voisko-${h}.jpg`);
  const c = await B.ev(`(()=>{let b=-1,L=1e9;for(let i=0;i<W.roads.length;i++){const r=roadPts(i);if(r.len<70)continue;const q=r.pts[r.pts.length>>1],d=Math.hypot(q[0]-${P.x},q[1]-${P.z}),t=Math.min(...W.P.filter(Boolean).map(p=>Math.hypot(p.x-q[0],p.y-q[1])),...W.vill.map(v=>1.4*Math.hypot(v.x-q[0],v.y-q[1])));if(t>24&&d<L){b=i;L=d;}}if(b<0)return 'нет дороги';const r=roadPts(b),q=r.pts[r.pts.length>>1];V.tx=q[0];V.tz=q[1];V.dist=40;camUpdate();window.KAR=caravanParty(lifeParty(r,r.len*.5,1,1,caravanList(CVN.big?3:4,{guard:1,goods:1}),{wait0:1}));reqDraw();return 'дорога '+b+' людей '+KAR.length})()`); console.log(c); await B.sleep(9000);
  for (const h of hs) { const k = JSON.parse(await B.ev(`(()=>{const l=KAR.filter(e=>e.px!=null&&e.m&&e.m.visible),e=l[Math.min(2,l.length-1)];return JSON.stringify({x:e&&e.px,z:e&&e.py,n:l.length,k:l.map(q=>q.kind)})})()`)); console.log(JSON.stringify(k)); if (k.x) await look(k.x, k.z, h, `karavan-${h}.jpg`); }
  if (B.errs.length) console.log('ERRS', B.errs.slice(0, 3)); await B.close();
})();
