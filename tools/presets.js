// The lighter presets: one frame of each at the same place by day and by night, errors, and frame time. node tools/presets.js OUTDIR
const { open } = require('./cdp'), path = require('path');
(async () => { const B = await open(), O = process.argv[2] || require('os').tmpdir(); let bad = 0;
  await B.cdp('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 2, mobile: false });
  for (const q of [0, 1]) { await B.load(); await B.ev(`localStorage.clear();localStorage.setItem('kh_q',${q});0`); await B.load(); await B.ev(`pickF='shr';A.start();closeModal();0`); await B.sleep(1200);
    for (const p of [.3, .85]) { await B.ev(`(()=>{DAY.fix=${p};const P=W.P.find(P=>P.name==='Gəncə');V.tx=P.x;V.tz=P.y;V.dist=60;reqDraw();return 1})()`); await B.sleep(900); await B.shot(path.join(O, 'q' + q + '_' + p + '.jpg'), { jpg: 1 }); }
    const r = await B.ev(`(()=>{const gl=GFX.r.getContext(),px=new Uint8Array(4),o=[];for(const d of [45,160,500]){V.dist=d;gfxRender(performance.now());let ms=1e9;for(let k=0;k<4;k++){const t=performance.now();for(let i=0;i<8;i++)gfxRender(performance.now()+i*33);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);ms=Math.min(ms,(performance.now()-t)/8);}o.push(d+': '+ms.toFixed(1)+' ms');}return {q:GFX.q,size:gl.canvas.width+'x'+gl.canvas.height,o}})()`);
    console.log(JSON.stringify(r)); if (r.q !== q) bad++; }
  if (B.errs.length) { bad++; console.log('ERRS', B.errs.slice(0, 3)); } console.log(bad ? 'PRESETS BAD' : 'PRESETS OK'); await B.close(); process.exit(bad ? 1 : 0); })();
