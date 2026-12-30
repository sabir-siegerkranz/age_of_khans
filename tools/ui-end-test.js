'use strict';
// The end of a house and the flight of its court: what the windows say must hold on the day they are read.
const { open } = require('./cdp.js');
(async () => {
  const B = await open({ w: 1366, h: 768 }), { ev, sleep } = B, out = process.argv[2]; let bad = 0; const ok = (n, v, d) => { console.log((v ? 'ok   ' : 'FAIL ') + n + (d ? ': ' + d : '')); if (!v) bad++; };
  const text = () => ev(`document.getElementById('modal').style.display==='flex'?document.getElementById('mbody').textContent.replace(/\\s+/g,' '):''`), shown = async () => { for (let i = 0; i < 20 && !(await text()); i++) await sleep(300); return text(); }, fresh = async () => { await B.load(process.env.KH_FILE); await B.start('kar'); await sleep(300); };
  // the court flees twice in one season
  await fresh(); await ev(`(()=>{closeModal();const me=G.player;G.reports=[];G.pend=[];const n0=F(me).cap;window.c0=n0;capture(n0,'qub');window.c1=F(me).cap;capture(c1,'qub');window.c2=F(me).cap;G.reports=[];/* the ruler may die in the storm: his window is another tale */G.pend=G.pend.filter(x=>x.k==='capital');pump();})();0`); const t1 = await shown(); /* the window waits for the marches to end */
  const names = await ev(`[c0,c1,c2].map(p=>p>=0?W.P[p].name:'none')`); ok('the lost capital is named', t1.includes(names[0] + ', our capital, is lost'), names.join(' > ')); ok('the court sits where it is today', t1.includes('sits now in ' + names[2])); ok('the refuge that fell is told', t1.includes(names[1] + ', where it first took refuge, fell')); if (out) await B.shot(out + '/ui-10-twice.jpg', { jpg: 1 });
  ok('no second window of the capital', !(await ev(`G.pend.some(x=>x.k==='capital')`)));
  // the house falls: its end is told, not the flight of the court, and no envoy waits
  await fresh(); await ev(`(()=>{closeModal();const me=G.player;window.c0=F(me).cap;G.reports=[];G.pend=[];for(const p of provsOf(me))capture(p,'qub');G.pend.push({k:'peace',from:'sha'});pump();})();0`); const t2 = await shown();
  ok('the house is lost', (await ev('G.over')) === 'lost'); ok('the end is told at once', t2.includes('Your house has fallen'), t2.slice(0, 60)); const n = await ev('W.P.filter((P,p)=>G.prov[p].prevO===G.player).length'); ok('the last losses stand on it', t2.includes('The last to fall') && t2.includes(await ev('W.P[c0].name')), n + ' towns'); if (out) await B.shot(out + '/ui-10-fallen.jpg', { jpg: 1 });
  // the save of a fallen house opens on its end, not on the windows of its last season
  await ev(`(()=>{const g=JSON.stringify(G);started=false;closeModal();G=JSON.parse(g);enter();})();0`); const t3 = await shown(); ok('a loaded game tells the end first', t3.includes('Your house has fallen') && t3.includes('The last to fall'), t3.slice(0, 60));
  ok('the only way on is the main menu', (await ev(`[...document.querySelectorAll('.k-ends button')].map(b=>b.textContent).join()`)) === 'Main menu');
  ok('no errors on the page', !B.errs.length, B.errs.slice(0, 2).join(' | ')); console.log(bad ? 'END TEST FAILED ' + bad : 'END TEST CLEAN'); await B.close(); process.exit(bad ? 1 : 0);
})();
