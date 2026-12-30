// Чистая карта игры без окон, подложка для макетов меню и экрана карты: node art/style/fon.js [путь к Khanates.html]  -> out/fon-*.jpg
const { open, sleep } = require('../../tools/cdp.js'), path = require('path'), O = path.join(__dirname, 'out');
(async () => {
  const c = await open({ w: 1440, h: 900 }), J = s => c.ev(s + ';0');
  await c.cdp('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 2, mobile: false });
  await c.cdp('Page.navigate', { url: 'file://' + path.resolve(process.argv[2] || path.join(__dirname, '../../Khanates.html')) });
  for (let n = 0; n < 240 && !await c.ev('typeof MN!=="undefined"&&MN.scr==="main"'); n++) await sleep(500);
  await J("GFX.anim=false;var st=document.createElement('style');st.textContent='#menu>*{visibility:hidden!important}#menu{background:none!important}#menu:before,#menu:after{display:none!important}';document.head.appendChild(st)");
  const snap = async n => { await sleep(2500); await J('reqDraw()'); await sleep(800); await c.shot(path.join(O, `fon-${n}.jpg`), { jpg: true }); console.log(n); };
  // настоящие данные всех держав: для списка и листа правителя
  const D = await c.ev(`JSON.stringify(PLAYABLE().map(f=>{const R=RULERS[f],C=CAMPAIGNS.find(c=>c.f===f),ps=housesLands(f);return {f,n:FACTIONS[f][0],s:shortName(f),flag:flagURL(f),cap:W.P[pid(FACTIONS[f][4])].name,title:FACTIONS[f][5],r:R[0],age:1748-R[1],st:[R[2],R[3],R[4]],tr:(R[5]||[]).map(t=>TRAITS[t].n),camp:C&&C.title,diff:C&&C.diff,txt:C?C.txt:azText(STORY[f]||''),nat:(NATION[f]||[]).map(x=>[x[0],Object.keys(x[2]).map(k=>NAT_TXT[k](x[2][k])).join(', '),x[3]?1:0]),pr:ps.length,pop:r0(ps.reduce((t,P)=>t+P.pop0,0)),rel:REL_NAME[FACTIONS[f][2]],q:questsFor(f).length}}))`);
  require('fs').writeFileSync(path.join(O, 'derzhavy.js'), 'const REALMS = ' + D.replace(/\},\{/g, '},\n{') + ';\n');
  await snap('menu');
  for (const f of ['kar', 'geo', 'shk']) { await J(f === 'kar' ? "pickF='kar';showMenu('pick')" : `A.pick('${f}')`); await sleep(2500); await snap(f); }
  // партия: чистая карта, карта с выбранным войском, мини-карта, карточки отрядов, вид города
  await J("st.textContent='#top,#dock,#log,#endw,#panel,#armyw,#modal,#tip,#toast{visibility:hidden!important}#game{--x:0}';if(typeof FOG!=='undefined')FOG.off=true;localStorage.clear();pickF='kar';A.start();closeModal()"); await sleep(6000); await J("closeModal()");
  await snap('igra');
  await J("A.selArmy(Object.values(G.armies).find(a=>a.f==='kar').id)"); await snap('voysko');
  const H = await c.ev(`JSON.stringify({units:Object.values(G.armies).find(a=>a.f==='kar').units.map(u=>({t:u.t,n:UNITS[u.t].n,men:u.men,xp:u.xp||0})),mini:$('mini').toDataURL('image/jpeg',.9),cards:Object.fromEntries(['cav','musket','jazayir','zan','top','levy','sarbaz','noker'].concat(Object.keys(UNITS)).filter(k=>UNITS[k]).map(k=>[k,[UNITS[k].n,unitCard(k,'kar')]])),city:paintCity(pid('Shusha')),ic:IC,bic:BIC})`);
  require('fs').writeFileSync(path.join(O, 'igra.js'), 'const IGRA = ' + H + ';\n'); await J("V.army=null;A.selProv(pid('Shusha'))"); await snap('gorod');
  if (c.errs.length) console.log(c.errs); await c.close();
})();
