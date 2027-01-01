// KADRY=<folder with two builds and kadry/> node pravila.js <build name> <1600x900>: the sheet of Russia in 1790 (RUL-52), the windows of a season when the capital fell, in the order the game shows them (RUL-53), and the name of the house of prayer in it (RUL-51)
const fs = require('fs'), path = require('path'), S = process.env.KADRY, [R, Z] = process.argv.slice(2), [w, h] = Z.split('x').map(Number), G0 = path.join(__dirname, '../../../khanates-vypusk');
const { open } = require(path.join(G0, 'tools/cdp.js'));
(async () => { const B = await open({ w, h }), { ev, sleep, cdp } = B, shot = n => B.shot(path.join(S, 'kadry', `${R}-${Z}-${n}.jpg`), { jpg: 1 }), text = () => ev("(document.getElementById('mbody')||{innerText:''}).innerText").then(t => t.replace(/\s+/g, ' ')); let bad = 0;
  await cdp('Page.addScriptToEvaluateOnNewDocument', { source: 'let __s=12345;Math.random=()=>{__s=(__s*1103515245+12345)%2147483648;return __s/2147483648}' });
  await cdp('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: false });
  await B.load(path.join(S, R + '.html')); await ev(`localStorage.setItem('kh_save_1',${JSON.stringify(fs.readFileSync(path.join(G0, 'tools/late-1790.json'), 'utf8'))});A.load(1);0`); await sleep(1500);
  await ev("closeModal();A.diplo('rus',null,'open');0"); await sleep(1300); let t = await text(); console.log('russia', (t.match(/Russian Empire.{0,90}/g) || ['NO SHEET']).pop()); if (!/Russian Empire/.test(t)) bad++; await shot('rossiya-1790');
  if (process.argv[4] === 'rus') { console.log(R, 'bad', bad, 'errors', B.errs.length); await B.close(); process.exit(bad || B.errs.length ? 1 : 0); }
  await B.load(path.join(S, R + '.html')); await B.start('kar'); await ev('DAY.fix=.16;0'); await sleep(1200);
  await ev(`(()=>{const me=G.player,f='gan',cap=F(me).cap;if(!atWar(me,f))declareWar(me,f,{noCall:1});closeModal();G.reports=[];G.notes=[];G.pend=[{k:'news',t:'A Bountiful Harvest',x:'The people are content.'}];G.prov[cap].b.faith=1;
    battle({f,armies:[],units:[{t:'line',men:4000,xp:0},{t:'line',men:4000,xp:0}],gen:null,men0:8000,st:0},mkSide(me,[],garrison(cap)),cap,{});capture(cap,f,'stormed');G.loss=G.turn;gatherNotes();pump()})();0`); await sleep(1500);
  for (let k = 1; k <= 4; k++) { t = await text(); if (!t) break; console.log('window', k, t.slice(0, 330)); await shot('stolica-' + k); await ev('closeModal();pump();0'); await sleep(1300); }
  console.log(R, 'bad', bad, 'errors', B.errs.length, B.errs.slice(0, 3).join('\n')); await B.close(); process.exit(bad || B.errs.length ? 1 : 0); })().catch(e => { console.log('DRIVER', e); process.exit(2); });
