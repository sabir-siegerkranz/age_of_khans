// KADRY=<folder with bylo.html, stalo.html and kadry/> node okna.js <bylo|stalo> <1600x900|1366x768> [frame,frame...]: the eight frames of etalon and the windows, one seed and one camera for both builds
const path = require('path'), S = process.env.KADRY, [R, Z, ONLY] = process.argv.slice(2), [w, h] = Z.split('x').map(Number);
const { open } = require(path.join(__dirname, '../../../khanates-vypusk/tools/cdp.js'));
(async () => { const B = await open({ w, h }), { ev, sleep, cdp } = B; let bad = 0;
  await cdp('Page.addScriptToEvaluateOnNewDocument', { source: 'let __s=12345;Math.random=()=>{__s=(__s*1103515245+12345)%2147483648;return __s/2147483648}' });
  await cdp('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: false });
  const begin = async k => { await B.load(path.join(S, R + '.html')); await B.start(k); await ev('DAY.fix=.16;0'); await sleep(1200); };
  const go = async (n, js, wait = 1300) => { if (ONLY && !ONLY.split(',').includes(n)) return; try { await ev('closeModal();slipOff();A.desel();' + js + ';0'); } catch (e) { bad++; console.log('FAIL', n, String(e).slice(0, 200)); } await sleep(wait); await B.shot(path.join(S, 'kadry', `${R}-${Z}-${n}.jpg`), { jpg: 1 }); };
  const cam = d => `(()=>{const P=W.P[F(G.player).cap];V.tx=P.x;V.tz=P.y+6;V.dist=${d};reqDraw()})()`, cap = 'F(G.player).cap', ar = 'armiesOf(G.player)[0]';
  await begin('kar');
  await go('1-karta-armiya', `A.selArmy(${ar}.id);` + cam(100), 2500); await go('2-karta-gorod', `A.selProv(${cap});A.town('order');` + cam(100), 1500);
  await go('4-divan', "A.realm('divan')"); await go('5-kazna', "A.realm('fin')"); await go('6-dvor', "A.court('men')"); await go('8-podopechnye', "A.court('pat')");
  await go('7-sobytie', "{const f=FLAVOR.find(q=>/affron/.test(JSON.stringify([q.t,String(q.x)])))||FLAVOR[0];showPend({k:'fl',id:f.id,t:f.t,x:typeof f.x==='function'?f.x():f.x})}", 1500);
  for (const d of [100, 200, 320, 800]) await go('imena-' + d, cam(d), 2500);
  await go('letopis', "A.chron('h')"); await go('dela', "A.chron('q')"); await go('derzhavy', "A.chron('s')");
  await go('tajnye', "A.diplo(null,null,'secret')"); await go('diplomatiya', "A.diplo(null,null,'open')");
  await go('vopros-o-vojne', "A.diplo('gan',null,'open');A.dip('war','gan');if(!document.querySelector('#mbody .k-event'))throw new Error('the question did not open')"); await go('ultimatum', "A.diplo('gan',null,'open');A.dip('ultim','gan');if(!document.querySelector('#mbody .k-event'))throw new Error('the question did not open')");
  await go('rasskaz', `RV.sel=${cap};A.realm('prov');A.lpage('town')`); await go('provincii', `F(G.player).gold=900;RV.sel=${cap};A.realm('prov')`); await go('gorod-stroit', `F(G.player).gold=900;A.selProv(${cap});A.town('build')`);
  // the pointer over a town with the army in hand: the line of the march and the tip at the lower edge
  const hover = async (n, name, low) => { if (ONLY && !ONLY.split(',').includes(n)) return; await ev(`closeModal();slipOff();A.desel();A.selArmy(${ar}.id);` + cam(100) + ';0'); await sleep(1500);
    const at = () => ev(`(()=>{const P=W.P[pid('${name}')];if(!P)return null;const q=proj(P.x,typeof hAt==='function'?hAt(P.x,P.y):0,P.y);return q&&[q[0],q[1]]})()`); let q = await at(); if (q && low) { for (let i = 0; i < 40 && q && q[1] < h - 60; i++) { await ev('V.tz-=3;reqDraw();0'); await sleep(120); q = await at(); } }
    if (!q) { bad++; console.log('FAIL', n, 'no town on the screen'); return; } await cdp('Input.dispatchMouseEvent', { type: 'mouseMoved', x: q[0] - 3, y: q[1] - 3 }); await sleep(200); await cdp('Input.dispatchMouseEvent', { type: 'mouseMoved', x: q[0], y: q[1] }); await sleep(900); console.log(n, 'at', q.map(Math.round).join(), 'path', await ev('!!V.path'), 'tip', await ev("document.getElementById('tip').style.display")); await B.shot(path.join(S, 'kadry', `${R}-${Z}-${n}.jpg`), { jpg: 1 }); };
  await hover('pohod-dizaq', 'Dizak'); await hover('podskazka-kraj', 'Dizak', 1); await cdp('Input.dispatchMouseEvent', { type: 'mouseMoved', x: w / 2, y: 5 });
  await go('soobshchenie', cam(100) + ";toast('These lands are unknown to us.');document.getElementById('tip').style.display='none'", 700); await go('sezon', cam(100) + ";document.getElementById('busy').style.display='flex';document.getElementById('toast').style.display='none';document.getElementById('tip').style.display='none'", 500); await ev("document.getElementById('busy').style.display='none';0");
  await go('3-prognoz', "(()=>{const o='shk';declareWar(G.player,o,{noCall:1});G.pend=[];const a=armiesOf(G.player)[0];V.army=a.id;center(F(o).cap);V.dist=100;refresh();foreSlip(a,{city:F(o).cap})})()", 2500);
  await go('karta-vojna', cam(200), 2500);
  if (!ONLY || /geo/.test(ONLY)) await begin('geo'); await go('letopis-geo', "A.chron('h')"); await go('imena-geo', cam(200), 2500);
  console.log(R, Z, 'failed', bad, 'errors', B.errs.length, B.errs.slice(0, 3).join('\n')); await B.close(); process.exit(bad || B.errs.length ? 1 : 0); })().catch(e => { console.log('DRIVER', e); process.exit(2); });
