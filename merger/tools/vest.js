// KADRY=<folder with bylo.html, stalo.html and kadry/> node vest.js <bylo|stalo> <1600x900>: the loss of one town and of two (UI-57), told by the rules themselves
const path = require('path'), S = process.env.KADRY, [R, Z] = process.argv.slice(2), [w, h] = Z.split('x').map(Number);
const { open } = require(path.join(__dirname, '../../../khanates-vypusk/tools/cdp.js'));
(async () => { const B = await open({ w, h }), { ev, sleep, cdp } = B;
  await cdp('Page.addScriptToEvaluateOnNewDocument', { source: 'let __s=12345;Math.random=()=>{__s=(__s*1103515245+12345)%2147483648;return __s/2147483648}' });
  await cdp('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: false });
  await B.load(path.join(S, R + '.html')); await B.start('kar'); await ev('DAY.fix=.16;0'); await sleep(1200);
  const n = await ev(`(()=>{const me=G.player,f='gnc';if(!atWar(me,f))declareWar(me,f,{noCall:1});G.pend=[];G.reports=[];G.notes=[];
    const l=provsOf(me).filter(p=>!(G.prov[p].b.fort>0)&&p!==F(me).cap).slice(0,2),u=[{t:'line',men:4000,xp:0},{t:'line',men:4000,xp:0}];
    for(const p of l){battle({f,armies:[],units:u.map(x=>({...x})),gen:null,men0:8000,st:0},mkSide(me,[],garrison(p)),p,{});capture(p,f,'stormed')}window.__two=G.reports.slice();gatherNotes();return l.length+' '+__two.length})()`); console.log('towns, reports', n);
  for (const k of [1, 2]) { await ev(`closeModal();G.pend=[];G.reports=__two.slice(0,${k});pump();0`); await sleep(1500); console.log(k, (await ev("document.getElementById('mbody').innerText")).replace(/\s+/g, ' ').slice(0, 260)); await B.shot(path.join(S, 'kadry', `${R}-${Z}-poterya-${k}.jpg`), { jpg: 1 }); }
  console.log(R, 'errors', B.errs.length, B.errs.slice(0, 3).join('\n')); await B.close(); process.exit(n === '2 2' && !B.errs.length ? 0 : 1); })().catch(e => { console.log('DRIVER', e); process.exit(2); });
