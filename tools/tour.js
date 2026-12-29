// Several frames in one Chrome, without interface: node tools/tour.js OUTDIR "Şuşa,dist=30,yaw=2;Bakı,dist=60" [season]   (each place may also have its own season=0..3 and hour=0..1)
const { open } = require('./cdp'), path = require('path');
(async () => { const B = await open(); await B.load(); await B.start('shr'); let i = 0; try {
  for (const it of process.argv[3].split(';')) { const [n, ...kv] = it.split(','), a = Object.fromEntries(kv.map(x => x.split('=')));
    const r = await B.ev(`(()=>{const P=W.P.find(P=>P.name===${JSON.stringify(n)})||W.P.find(P=>P.key===${JSON.stringify(n)});if(!P)return 'none';V.tx=P.x+${+a.dx || 0};V.tz=P.y+${+a.dz || 0};V.dist=${+a.dist || 40};V.yaw=${+a.yaw || 0};${a.season != null || process.argv[4] ? 'gfxSeason(' + (+(a.season != null ? a.season : process.argv[4])) + ');' : ''}${a.hour != null ? 'DAY.fix=' + (+a.hour) + ';' : ''}reqDraw();return P.name;})()`);
    await B.sleep(+a.wait || 1200); await B.shot(path.join(process.argv[2], String(++i).padStart(2, '0') + '.jpg'), { jpg: 1, clip: { x: 0, y: 42, width: 1440, height: 606 } }); console.log(i, r); }
  } catch (e) { console.log('FAILED', String(e).slice(0, 300)); }
  if (B.errs.length) console.log('ERRS', B.errs.slice(0, 3)); await B.close(); })();
