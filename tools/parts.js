// What the time of a frame is made of: the same view is drawn with one part after another taken away, turn and turn about, and the middle of the times is compared.
//   ALONE=1 bash ../khanates-team/heavy.sh node tools/parts.js [places=Şuşa,Tiflis] [dists=9,26,105,700] [reps=7] [only=shadows,land]
const { open } = require('./cdp');
const a = Object.fromEntries(process.argv.slice(2).map(x => { const i = x.indexOf('='); return i < 0 ? [x, '1'] : [x.slice(0, i), x.slice(i + 1)]; }));
(async () => {
  const B = await open(); await B.cdp('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 2, mobile: false });
  await B.load(); await B.ev(`localStorage.setItem('kh_q', 2); 0`); await B.load(); await B.ev(`pickF='shr'; A.start(); closeModal(); 0`); await B.sleep(1500);
  const r = await B.ev(`(async()=>{const R=GFX.r,gl=R.getContext(),px=new Uint8Array(4),wait=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px),only=${JSON.stringify(a.only ? a.only.split(',') : null)};clearInterval(GFX.timer);DAY.fix=.3;POST.fix=1;
    const hide=f=>{let off=[];return [()=>{off=f().filter(o=>o&&(o.layers.mask&1));for(const o of off)o.layers.disable(0);},()=>{for(const o of off)o.layers.enable(0);}];};
    const sm=R.shadowMap,sr=sm.render,rr=R.render,plain=new THREE.ShaderMaterial({uniforms:{tS:{value:null}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'uniform sampler2D tS;varying vec2 u;void main(){gl_FragColor=texture2D(tS,u);}',depthTest:false});let om=null;
    const Vr={whole:[()=>{},()=>{}],'JS only':[()=>{R.render=()=>{};},()=>{R.render=rr;}],shadows:[()=>{sm.render=()=>{};},()=>{sm.render=sr;}],'last pass':[()=>{om=POST.mOut;plain.uniforms.tS.value=POST.rt.texture;plain.uniforms=Object.assign({},om.uniforms,{tS:om.uniforms.tS});POST.mOut=plain;},()=>{POST.mOut=om;}],
      'half the points':[()=>{POST.fix=.7071;},()=>{POST.fix=1;}],land:hide(()=>[...TR.chunks,TR.beyond]),water:hide(()=>[TR.water]),'towns, houses, yards':hide(()=>[...Object.values(CT.mesh).flatMap(m=>m?[m,...m.children]:[]),...Object.values(CT.far),...PR.yards,...Object.values(PR.inst).flatMap(i=>[i,i.userData.mid,i.userData.cs])]),trees:hide(()=>[...PR.treeLo,...PR.treeHi]),'grass and stones':hide(()=>[SW.im,...PR.clutter.map(c=>c.im)]),'roads and fields':hide(()=>[...PR.roads,...PR.fields]),armies:hide(()=>Object.values(HO.cr).map(c=>c.me))};
    const names=Object.keys(Vr).filter(n=>n==='whole'||!only||only.includes(n)),med=L=>L.slice().sort((x,y)=>x-y)[L.length>>1],out=[];
    for(const n of ${JSON.stringify((a.places || 'Şuşa,Tiflis').split(','))}){const P=W.P.find(P=>P&&P.name===n);for(const d of ${JSON.stringify((a.dists || '9,26,105,700').split(',').map(Number))}){V.tx=P.x;V.tz=P.y;V.dist=d;V.yaw=0;for(let i=0;i<30;i++){gfxRender(performance.now());await new Promise(r=>setTimeout(r,10));}
      const T={};for(const k of names)T[k]=[];for(let rep=0;rep<${+(a.reps || 7)};rep++)for(const k of names){Vr[k][0]();gfxRender(performance.now());gfxRender(performance.now());wait();const t=performance.now();for(let i=0;i<8;i++){gfxRender(performance.now()+i*33);gl.flush();}wait();T[k].push((performance.now()-t)/8);Vr[k][1]();}
      const w=med(T.whole);out.push(n+' @'+d+': whole '+w.toFixed(1)+' ms (from '+Math.min(...T.whole).toFixed(1)+' to '+Math.max(...T.whole).toFixed(1)+'); without: '+names.slice(1).map(k=>k==='JS only'?'JS alone takes '+med(T[k]).toFixed(1):k+' −'+(w-med(T[k])).toFixed(1)).join(', '));await new Promise(r=>setTimeout(r,300));}}
    return out;})()`);
  for (const l of r) console.log(l); if (B.errs.length) console.log('ERRS', B.errs.slice(0, 3)); await B.close();
})();
