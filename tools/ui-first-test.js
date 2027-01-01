// The first year of a new game, by real mouse: the letters that open by themselves, the words of a march, the order of buildings: node tools/ui-first-test.js [outdir]
const { open } = require('./cdp'), path = require('path');
const OUT = process.argv[2] || path.join(require('os').tmpdir(), 'kh-ui-first');
(async () => {
  require('fs').mkdirSync(OUT, { recursive: true });
  const B = await open({ w: 1366, h: 768 }), { ev, click, sleep, cdp } = B; let bad = 0; const ok = (n, c, x) => { if (!c) bad++; console.log((c ? 'ok   ' : 'FAIL ') + n + (x != null && x !== '' ? ' — ' + x : '')); };
  const move = async (x, y) => { await cdp('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y }); await sleep(350); }, slip = () => ev(`(()=>{const e=document.querySelector('.k-letter');return e?e.dataset.k:'';})()`), mid = s => ev(`(()=>{const e=${s};if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2];})()`), press = async s => { const p = await mid(s); if (!p) return false; await click(p[0], p[1]); await sleep(700); return true; };
  const shot = n => B.shot(path.join(OUT, n + '.jpg'), { jpg: 1 }), first = async f => { await ev(`(()=>{closeModal();FOG.off=true;localStorage.setItem('kh_letters','1');pickF='${f}';A.start();})();0`); await sleep(1200); };
  await B.load(); await cdp('Emulation.setDeviceMetricsOverride', { width: 1366, height: 768, deviceScaleFactor: 1, mobile: false });
  await first('kar'); await shot('1-intro');
  ok('no letter lies over the first page', await slip() === ''); ok('Knowledge in the first page opens the book', await press(`[...document.querySelectorAll('.k-event p button')].find(b=>b.textContent.includes('Knowledge'))`) && await ev(`modal.kind`) === 'tech', await ev(`modal.kind`));
  ok('no letter over a book', await slip() === ''); await ev(`closeModal();pump();0`); await sleep(700); ok('the first matter opens by itself over the bare map', await slip() === 'res', await slip()); await shot('2-letter');
  await ev(`slipOff();refresh();0`); await sleep(800); ok('closed by his hand it does not come back', await slip() === '');
  await ev(`F(G.player).res='levies';refresh();0`); await sleep(800); ok('the matter done, the next one opens', await slip() === 'idle', await slip());
  await ev(`slipOff();A.selProv(F(G.player).cap);A.town('build');0`); await sleep(600); await shot('3-build');
  const rows = () => ev(`[...document.querySelectorAll('.k-town2 .k-call')].map(r=>[r.querySelector('b').textContent,r.querySelector('small').textContent,r.querySelector('.act')?!r.querySelector('.act').disabled:false])`), r0 = await rows();
  const cut = r0.findIndex(r => !r[2]); ok('what he can pay for stands first', cut < 0 || r0.slice(cut).every(r => !r[2]), r0.map(r => r[0] + (r[2] ? '+' : '')).join(', ')); ok('an empty place tells what it would give', r0.length && !r0.some(r => /not built|undefined/.test(r[1])), r0.map(r => r[1]).join(' | '));
  ok('building', await press(`document.querySelector('.k-town2 .act:not(:disabled)')`)); const r1 = await rows(); ok('the order holds while the slip is open', r1.map(r => r[0]).join() === r0.map(r => r[0]).join()); ok('no letter over an open town', await slip() === '');
  await ev(`A.desel();0`); await sleep(800); ok('one town builds, the next matter opens', await slip() === 'post', await slip()); await ev(`slipOff();0`);
  const at = JSON.parse(await ev(`(()=>{const id=armiesOf(G.player)[0].id;A.selArmy(id);const a=G.armies[id];for(const p of W.P[a.p].adj){if(G.prov[p].o!==G.player)continue;const c=W.P[p],q=proj(c.x,gAt(c.x,c.y),c.y);if(q&&q[0]>200&&q[0]<1150&&q[1]>90&&q[1]<620&&cityHit(q[0],q[1])===p)return JSON.stringify([q[0],q[1]]);}return 'null';})()`)); ok('a town of ours to march to is in sight', !!at);
  if (at) { await move(at[0], at[1]); const t = await ev(`$('tip').style.display==='block'?$('tip').textContent:''`); ok('the tip says how to march and for how long', /Right-click: march here, \d+ seasons?/.test(t), t); await shot('4-march');
    await click(at[0], at[1]); await sleep(300); ok('the first plain click tells what a right click would do', await ev(`!V.army&&$('toast').textContent.includes('right click')`), await ev(`$('toast').textContent`)); }
  ok('no letter in a hurry after one was closed', await slip() === '');
  await ev(`A.desel();slipOff();A.endTurn();0`); for (let i = 0; i < 40 && await ev(`G.turn===0||turning>performance.now()||$('modal').style.display==='flex'`); i++) { await sleep(300); await ev(`(()=>{const b=document.querySelector('#mbody .opt:not(:disabled),#mbody .k-sacts button:not(:disabled),#mbtn button');if($('modal').style.display==='flex'&&b)b.click();})();0`); }
  await ev(`slipOff();G.flags.own.news=0;G.notes=[{c:'good',m:'The bazaar of our capital is full of silk.'}];refresh();0`); await sleep(900); ok('after the season its news opens by itself, before any other matter', await slip() === 'good', await slip()); await shot('5-news');
  await ev(`slipOff();refresh();0`); await sleep(800); ok('read once, it does not come back', await slip() !== 'good', await slip());
  await ev(`slipOff();localStorage.setItem('kh_letters','0');G.flags.own=null;refresh();0`); await sleep(800); ok('switched off in the settings, no letter opens', await slip() === '');
  await ev(`localStorage.setItem('kh_letters','1');G.flags.own=null;G.turn=4;refresh();0`); await sleep(800); ok('after the first year no letter opens', await slip() === '');
  const keys = () => ev(`letterList().map(x=>x[0])`), few = await ev(`provsOf(G.player).length`), y2 = await keys(); await ev(`G.turn=3;0`); const y1 = await keys();
  ok('a realm of ten towns or more: a letter for each matter in the first year, one for all its towns after it', few >= 10 && !y1.includes('care') && y1.includes('idle') && y1.includes('post') && y2.includes('care') && !y2.includes('idle'), few + ' towns: ' + y1.join(',') + ' | ' + y2.join(','));
  await ev(`G.turn=1;delete G.flags.first;refresh();0`); await sleep(800); ok('an older game is left alone', await slip() === '');
  await ev(`A.menu();0`); await sleep(300); await shot('6-settings'); ok('the switch stands in the settings', await ev(`$('modal').textContent.includes('Letters open by themselves in the first year')`));
  ok('no page errors', !B.errs.length, B.errs.slice(0, 3).join(' | ')); console.log(bad ? 'FIRST YEAR TEST: ' + bad + ' FAILED' : 'FIRST YEAR TEST CLEAN'); await B.close(); process.exit(bad ? 1 : 0);
})();
