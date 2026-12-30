// Close-up studio: a row of figures on open ground, at the detail levels the game really uses.
//   node tools/studio.js OUT.jpg [fac=kar] [roles=lead_gen,bear,inf,cav,gun | none] [dist=13] [yaw=0.5] [life=kind1,kind2] [mv=0]
const { open } = require('./cdp');
// year=1807 shows the dress of that year; as=<realm> dresses the soldiers as another realm's (the great powers cannot be played)
const a = Object.fromEntries(process.argv.slice(3).map(x => { const i = x.indexOf('='); return i < 0 ? [x, ''] : [x.slice(0, i), x.slice(i + 1)]; }));
(async () => {
  const B = await open(); await B.load(); await B.start(a.fac || 'kar');
  const r = await B.ev(`(()=>{const roles=${JSON.stringify((a.roles === 'none' ? [] : (a.roles || 'lead_gen,bear,inf,cav,gun').split(',')))},life=${JSON.stringify(a.life ? a.life.split(',') : [])},P=W.P[F(G.player).cap],f=${JSON.stringify(a.as || '')}||G.player;G.year=${+a.year || 1748};
    let s=null;for(let d=20;d<160&&!s;d+=4)for(let k=0;k<12&&!s;k++){const x=P.x+Math.cos(k*.52)*d,y=P.y+Math.sin(k*.52)*d;if(slopeAt(x,y,7)<.05&&hAt(x,y)>1&&!occHit(x,y,13,255)&&!treeHit(x,y,9)&&roadD(x,y)>6&&!W.vill.some(v=>Math.hypot(v.x-x,v.y-y)<16))s=[x,y];}
    if(!s)s=[P.x+30,P.y+30];lifeUpdate=function(){};for(let i=LF.list.length-1;i>=0;i--)lifeDrop(i);for(const id in AR.g)AR.g[id].visible=false;
    const n=roles.length+life.length,out=[];LF.geo=LF.geo||lifeGeos();
    roles.forEach((ro,i)=>{const m=rigMesh(armyFig(f,ro,i%2));const x=s[0]+(i-(n-1)/2)*${+a.gap || 2.6},z=s[1];m.scale.setScalar(${+a.sc || .36});m.position.set(x,hAt(x,z),z);m.rotation.y=${+a.rot || .35};m.userData.gait.set(i*.9,${+a.mv || 0},5,0);GFX.scene.add(m);out.push(ro);});
    life.forEach((k,j)=>{const K=LF.geo[k];if(!K){out.push('NO '+k);return;}const i=roles.length+j,m=K.rig?rigMesh(K.geo):new THREE.Mesh(K.geo,GFX.pmat);const x=s[0]+(i-(n-1)/2)*${+a.gap || 2.6},z=s[1];m.scale.setScalar(OS*(K.sc||1.4)*(K.rig?1.4:1.15)*${+a.lsc || 1});m.position.set(x,hAt(x,z),z);m.rotation.y=${+a.rot || .35};if(K.rig)m.userData.gait.set(i*.9,${+a.mv || 0},5,0);GFX.scene.add(m);out.push(k);});
    V.tx=s[0];V.tz=s[1];V.dist=30;camUpdate();const h0=hAt(s[0],s[1]),D=${+a.dist || 13},cy=${+a.cy || 1.1};GFX.cam.position.set(s[0]+Math.sin(${+a.yaw || 0})*D,h0+cy+D*${+a.tilt || .28},s[1]+Math.cos(${+a.yaw || 0})*D);GFX.cam.lookAt(s[0],h0+cy,s[1]);GFX.cam.updateMatrixWorld();camUpdate=function(){};window.__cam=1;return out.join(' ')+' | dist '+V.dist;})()`);
  console.log(r); await B.sleep(500); await B.shot(process.argv[2], { jpg: /jpg$/.test(process.argv[2]) }); if (B.errs.length) console.log('ERRS', B.errs.slice(0, 3)); await B.close();
})();
