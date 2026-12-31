// T4 on a screen like the real one (1440x900 at 2x): time of a whole frame, GPU included, at several heights over several places.
// Frames are drawn in bursts of ten and the graphics card is waited for once at the end of each: its real throughput. Of four bursts the best counts (a view that seems too slow is tried a dozen times more, with pauses),
// because other programs on the machine can only ever make a burst slower, never faster.
//   node tools/perf.js [q=2] [limit=33]
const { open } = require('./cdp');
// the yardstick's best time ever seen on this machine: it can only be too long, and then the allowance made for other programs is too small, never too large
const REF_FILE = require('path').join(require('os').tmpdir(), 'kh-yardstick.json'); let REF_IDLE = 1e9; try { REF_IDLE = JSON.parse(require('fs').readFileSync(REF_FILE, 'utf8')).ms; } catch (e) { }
const a = Object.fromEntries(process.argv.slice(2).map(x => { const i = x.indexOf('='); return i < 0 ? [x, ''] : [x.slice(0, i), x.slice(i + 1)]; }));
(async () => {
  const B = await open(); await B.cdp('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 2, mobile: false });
  await B.cdp('Page.addScriptToEvaluateOnNewDocument', { source: `localStorage.setItem('kh_q', ${+(a.q || 2)})` }); await B.load(); await B.ev(`pickF='shr'; A.start(); closeModal(); 0`); await B.sleep(1500);
  const r = await B.ev(`(async()=>{${a.pre ? a.pre + ';' : ''}const gl=GFX.r.getContext(),px=new Uint8Array(4),out=[];
    // a yardstick that has nothing to do with the game: a fixed shader over a fixed frame and a fixed loop. How much slower it runs than on an idle machine (REF_IDLE) tells how much other programs are taking
    const rs=new THREE.Scene(),rc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),rt=new THREE.WebGLRenderTarget(1024,1024);rs.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 u;void main(){float a=0.;for(int i=0;i<60;i++)a+=sin(u.x*float(i)+a)*cos(u.y*float(i));gl_FragColor=vec4(a);}'})));
    const ref=()=>{let b=1e9;for(let k=0;k<3;k++){const t=performance.now();GFX.r.setRenderTarget(rt);for(let i=0;i<8;i++)GFX.r.render(rs,rc);let q=0;for(let i=0;i<4e6;i++)q+=i%7;gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);GFX.r.setRenderTarget(null);b=Math.min(b,performance.now()-t+(q>1?0:1));}return b;};const refs=[];
    const places=${JSON.stringify((a.places || 'Şuşa,Bakı,Tiflis,Təbriz').split(','))};let worst=0,wt=0,wc=0;
    for(const n of places){const P=W.P.find(P=>P&&P.name===n);if(!P)continue;for(const d of ${JSON.stringify((a.dists || '9,26,40,90,160,300,500,900').split(',').map(Number))}){V.tx=P.x;V.tz=P.y;V.dist=d;reqDraw();await new Promise(r=>setTimeout(r,450));gfxRender(performance.now());gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);let ms=1e9;for(let rep=0;rep<(ms>${+(a.limit || 33) * .9}?16:4);rep++){if(rep>=4)await new Promise(r=>setTimeout(r,700));const t0=performance.now();for(let i=0;i<10;i++){gfxRender(performance.now()+i*33);gl.flush();}gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);ms=Math.min(ms,(performance.now()-t0)/10);}const i=GFX.r.info.render,rf=ref();refs.push(rf);const raw=ms,load=Math.min(3.5,Math.max(1,rf/${+(a.idle || REF_IDLE)}));ms=ms/load;worst=Math.max(worst,ms);wt=Math.max(wt,i.triangles);wc=Math.max(wc,i.calls);out.push(n+' @'+d+': '+ms.toFixed(1)+' ms'+(load>1.05?' ('+raw.toFixed(1)+' raw, machine x'+load.toFixed(2)+' busy)':'')+', '+(i.triangles/1e6).toFixed(2)+'M tris, '+i.calls+' calls');}}
    return {ref:+Math.min(...refs).toFixed(2),px:GFX.r.domElement.width+'x'+GFX.r.domElement.height,q:GFX.q,out,worst:+worst.toFixed(1),tris:wt,calls:wc};})()`);
  if (r.ref < REF_IDLE) { REF_IDLE = r.ref; require('fs').writeFileSync(REF_FILE, JSON.stringify({ ms: r.ref })); } console.log(r.px + ' quality ' + r.q + ', yardstick ' + r.ref + ' ms (idle ' + REF_IDLE + ')'); for (const l of r.out) console.log('  ' + l);
  const lim = +(a.limit || 33); console.log((r.worst <= lim ? 'PERF OK' : 'PERF OVER') + ': worst frame ' + r.worst + ' ms (limit ' + lim + '), most triangles ' + (r.tris / 1e6).toFixed(2) + 'M, most calls ' + r.calls);
  if (B.errs.length) console.log('ERRS', B.errs.slice(0, 3)); await B.close(); process.exit(r.worst <= lim ? 0 : 1);
})();
