const { open } = require(process.env.ROOT + '/tools/cdp'), path = require('path');
const OUT = process.argv[2], W_ = +process.argv[3] || 1600, H_ = +process.argv[4] || 900;
(async () => { const B = await open({ w: W_, h: H_ }), { ev, click, sleep, cdp } = B; await B.load(); await cdp('Emulation.setDeviceMetricsOverride', { width: W_, height: H_, deviceScaleFactor: 1, mobile: false }); await B.start('shr'); await sleep(800);
  const key = async code => { await cdp('Input.dispatchKeyEvent', { type: 'keyDown', code, key: code }); await cdp('Input.dispatchKeyEvent', { type: 'keyUp', code, key: code }); await sleep(150); };
  const shot = n => B.shot(path.join(OUT, n + '.png'));
  const say = (k, v) => console.log(k + ': ' + JSON.stringify(v));
  const at = expr => ev(`(()=>{const e=${expr};if(!e)return null;const r=e.getBoundingClientRect();return r.width?[r.x+r.width/2,r.y+r.height/2]:null})()`);
  const press = async expr => { const q = await at(expr); if (!q) return false; await click(q[0], q[1]); await sleep(500); return true; };
  const look = (x, y, d) => ev(`V.dist=${d};V.tx=${x};V.tz=${y};camUpdate();refresh();draw();0`);
  const find = test => ev(`(()=>{const R=cv=>0;const b=$('map').getBoundingClientRect();let l=[];for(let y=120;y<b.height-160;y+=6)for(let x=250;x<b.width-330;x+=6){const e=document.elementFromPoint(x+b.x,y+b.y);if(!e||(e.id!=='map'&&e.id!=='ovl'))continue;if(${test})l.push([x+b.x,y+b.y]);}return l.length?l[l.length>>1]:null})()`);
  const id = await ev(`armiesOf('shr')[0].id`);
  const selArmy = async () => { await key('Escape'); const a = await ev(`(()=>{const a=G.armies['${id}'];return a&&[a.x,a.y]})()`); if (!a) return false; await look(a[0], a[1], 160); await sleep(700); let q = await find(`(armyHit(x,y)||{}).id==='${id}'`); if (!q) return false; await ev('V.army=null;refresh();0'); await click(q[0], q[1]); await sleep(600); return await ev(`V.army==='${id}'`); };
  const clear = async () => { for (let i = 0; i < 12; i++) { const m = await ev(`$('modal').style.display==='flex'?modal.kind+'|'+$('modal').innerText.slice(0,80):(document.querySelector('.tale')?'tale':'')`); if (!m) return; say('window', m); if (!await press(`[...document.querySelectorAll('#modal .opt, #modal .k-pick, #modal button.act, #modal .btn')].find(b=>!b.disabled)`)) await key('Escape'); await sleep(500); } };
  const turn = async () => { const t = await ev('G.turn'); await key('Enter'); for (let i = 0; i < 40 && await ev('G.turn') === t; i++) { await sleep(400); await clear(); } await sleep(1200); await clear(); };
  const state = () => ev(`(()=>{const a=G.armies['${id}'];return {t:G.turn,gold:r0(F('shr').gold),net:r0(income('shr').net),pay:hiredPay('shr'),p:a&&W.P[a.p].name,n:a&&a.units.length,hired:a&&a.units.filter(u=>u.hired).length,why:a&&hireWhy(a),abroad:a&&hireAbroad(a),notes:G.notes.filter(x=>/hired|hillm/i.test(x.m)).map(x=>x.m)}})()`);
  say('select', await selArmy()); say('start', await state()); await shot('0-home');
  await press(`[...document.querySelectorAll('.k-acts button')].find(b=>/Recruit/.test(b.textContent))`); await shot('1-home-recruit'); say('home recruit', await ev(`document.querySelector('.k-aslip')&&document.querySelector('.k-aslip').innerText.slice(0,300)`));
  const order = async () => { await selArmy(); const c = await ev(`[W.P[210].x,W.P[210].y]`); await look(c[0], c[1], 300); await sleep(700); const q = await find(`cityHit(x,y)===210`) || await find(`(()=>{const w=pickGround(x,y);return w&&provAt(w[0],w[1])===210&&villHit(x,y)<0})()`); say('target', q); await B.mouse('mouseMoved', q[0], q[1]); await sleep(900); say('tip', await ev(`$('tip').style.display==='block'&&$('tip').innerText`)); await shot('2-order'); await click(q[0], q[1], 'right'); await sleep(900); };
  await order();
  for (let i = 0; i < 6; i++) { const s = await state(); say('state', s); if (s.p === 'Axtı') break; await turn(); if (i && !(await ev(`!!G.armies['${id}'].dest`)) && (await state()).p !== 'Axtı') await order(); }
  say('arrived', await state()); await selArmy(); await sleep(500); await shot('3-abroad-card');
  say('card', await ev(`document.querySelector('.k-army')&&document.querySelector('.k-army').innerText`));
  await press(`[...document.querySelectorAll('.k-acts button')].find(b=>/Recruit/.test(b.textContent))`); await shot('4-recruit');
  say('recruit', await ev(`document.querySelector('.k-aslip')&&document.querySelector('.k-aslip').innerText.slice(0,500)`));
  { const q = await at(`document.querySelector('.k-call span[data-tip]')`); if (q) { await B.mouse('mouseMoved', q[0], q[1]); await sleep(1200); say('tip hire', await ev(`$('tip').innerText`)); await shot('5-tip'); } }
  for (let i = 0; i < 3; i++) { say('plus', await press(`[...document.querySelectorAll('.k-call button')].find(b=>/hireHere/.test(b.getAttribute('onclick'))&&!b.disabled)`)); }
  say('hired', await state()); await shot('6-hired');
  await press(`[...document.querySelectorAll('.k-units button')][0]`); await shot('7-men'); say('men', await ev(`document.querySelector('.k-aslip')&&document.querySelector('.k-aslip').innerText.slice(0,300)`));
  await turn(); say('season1', await state()); await selArmy(); await shot('8-season');
  await ev(`F('shr').gold=${'-income("shr").net+5'};renderHud();refresh();0`); say('emptied', await state()); await selArmy(); await sleep(300); await shot('9-poor');
  say('hud', await ev(`$('hud').innerText.slice(0,600)`));
  await turn(); say('after', await state()); await shot('a-after'); say('hud', await ev(`$('hud').innerText.slice(0,600)`));
  say('errs', B.errs); await B.close(); })().catch(e => { console.log(e); process.exit(1); });
