// One frame of the map: node tools/view.js OUT.jpg [prov=Bakı] [dist=120] [yaw=0] [season=0] [fac=shr] [dx=0] [dz=0]
const { open } = require('./cdp');
const a = Object.fromEntries(process.argv.slice(3).map(x => { const i = x.indexOf('='); return i < 0 ? [x, ''] : [x.slice(0, i), x.slice(i + 1)]; }));
(async () => {
  const B = await open(); await B.load(); await B.start(a.fac || 'shr');
  const r = await B.ev(`(()=>{const n=${JSON.stringify(a.prov || 'Bakı')};let p=W.P.findIndex(P=>P&&P.name===n);if(p<0)p=W.P.findIndex(P=>P&&P.name&&P.name.indexOf(n)>=0);const P=W.P[p];if(!P)return 'no province';const q=typeof CT!=='undefined'&&CT.pos&&CT.pos[p]?CT.pos[p]:P;V.tx=(q.x||P.x)+${+a.dx || 0};V.tz=(q.y||P.y)+${+a.dz || 0};V.dist=${+a.dist || 120};V.yaw=${+a.yaw || 0};if(${a.season != null ? 1 : 0})gfxSeason(${+a.season || 0});reqDraw();return P.name+' '+p;})()`);
  console.log(r); await B.sleep(+a.wait || 2500); await B.shot(process.argv[2], { jpg: /jpg$/.test(process.argv[2]) }); if (B.errs.length) console.log('ERRS', B.errs.slice(0, 3)); await B.close();
})();
