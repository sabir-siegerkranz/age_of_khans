// Checks of the reworked interface, by real mouse and keyboard events: node tools/ui2-test.js [outdir]
const { open } = require('./cdp'), path = require('path');
const OUT = process.argv[2] || path.join(require('os').tmpdir(), 'kh-ui2');
(async () => {
  const B = await open({ w: 1366, h: 768 }), { ev, click, sleep, cdp } = B; let bad = 0; const fails = [];
  const ok = (name, cond, extra) => { if (!cond) { bad++; fails.push(name + (extra ? ' — ' + extra : '')); } console.log((cond ? 'ok   ' : 'FAIL ') + name + (extra ? ' — ' + extra : '')); };
  const key = async code => { await cdp('Input.dispatchKeyEvent', { type: 'keyDown', code, key: code }); await cdp('Input.dispatchKeyEvent', { type: 'keyUp', code, key: code }); await sleep(120); };
  await B.load(); await cdp('Emulation.setDeviceMetricsOverride', { width: 1366, height: 768, deviceScaleFactor: 1, mobile: false }); await B.start('kar'); await sleep(800);
  // 4.5 nothing solid across the bottom of the map
  const strip = await ev(`(()=>{const out=[];for(let x=20;x<1366;x+=30){const e=document.elementFromPoint(x,760);out.push(e&&(e.id==='map'||e.id==='ovl')?0:1);}return out.reduce((a,b)=>a+b,0)/out.length;})()`);
  ok('bottom of the map is open (share covered ' + strip.toFixed(2) + ')', strip < .5);
  // 4.6 map modes by physical key
  for (const [code, mode] of [['KeyW', 'own'], ['KeyE', 'dip'], ['KeyR', 'rel'], ['KeyT', 'ppl'], ['KeyY', 'ord'], ['KeyU', 'inc'], ['KeyQ', 'pol']]) { await key(code); ok('key ' + code + ' → mode ' + mode, await ev('V.mode') === mode); }
  ok('one button per map mode', await ev(`document.querySelectorAll('#modes button').length`) === 7);
  for (const [code, kind] of [['F1', 'realm'], ['F2', 'court'], ['F3', 'diplo'], ['F4', 'tech'], ['F5', 'chron'], ['Digit1', 'realm']]) { await key(code); ok('key ' + code + ' opens ' + kind, await ev('modal.kind') === kind); }
  await ev(`window.__log=G.log;G.log=[];A.chron('h');0`); ok('the annals of a young realm fill both pages', await ev(`[...document.querySelectorAll('.k-chron .scroll')].every(e=>{const b=e.parentElement.getBoundingClientRect();return e.lastElementChild&&e.lastElementChild.getBoundingClientRect().bottom-b.top>b.height*.5&&e.scrollHeight<=e.clientHeight+1})`));
  await ev(`G.log=[1,5,9,13].map(t=>({t,m:'A town has fallen',c:'war'}));A.chron('h');A.cyear(0);0`); ok('later its first page is turned to like a year', await ev(`/Spring 1748/.test(document.querySelector('.k-years .on').textContent)&&!!document.querySelector('.k-chron .r .k-opening')&&!document.querySelector('.k-chron .l .k-opening')`)); await ev(`G.log=__log;CH.year=null;A.chron('h');0`);
  await key('Escape'); ok('Esc closes the window', await ev(`document.getElementById('modal').style.display`) !== 'flex');
  // 4.9 fifty clicks on dry land at three heights
  let n = 0, good = 0; const wrong = [];
  for (const dist of [70, 240, 700]) {
    for (let i = 0; i < 17; i++) {
      await ev(`(()=>{V.army=null;V.sel=null;V.vill=null;closeModal();V.dist=${dist};const ps=provsOf(G.player);const c=W.P[ps[${i}%ps.length]];V.tx=c.x+${(i * 37) % 260 - 130};V.tz=c.y+${(i * 53) % 200 - 100};camUpdate();refresh();draw();})();0`); await sleep(120);
      const x = 380 + (i * 97) % 600, y = 110 + (i * 61) % 380;
      const exp = await ev(`(()=>{const r=document.getElementById('map').getBoundingClientRect(),sx=${x}-r.left,sy=${y}-r.top;if(armyHit(sx,sy))return 'army';const hc=cityHit(sx,sy),hv=hc>=0?-1:villHit(sx,sy),wp=pickGround(sx,sy);let p=hc>=0?hc:hv>=0?W.vill[hv].p:wp?provAt(wp[0],wp[1]):-1;if(p<0)return 'sea';const o=G.prov[p].o;return (o===G.player?'own':o==='ind'?'ind':'for:'+o)+'|'+p;})()`);
      if (exp === 'army' || exp === 'sea') continue;
      await click(x, y); await sleep(160);
      const got = await ev(`(()=>{const m=document.getElementById('modal').style.display==='flex',pn=document.getElementById('panel').offsetHeight>0;return (m?'modal:'+modal.kind+':'+(V.dprov!=null?G.prov[V.dprov].o:''):'')+'|'+(pn?'panel:'+V.sel:'');})()`);
      const [kind, p] = exp.split('|'); let fine;
      if (kind === 'own' || kind === 'ind') fine = got === '|panel:' + p; else fine = got.indexOf('modal:diplo:' + kind.slice(4)) === 0;
      n++; if (fine) good++; else wrong.push(exp + ' → ' + got);
    }
  }
  ok(`clicks on the land open the right window (${good} of ${n})`, n >= 40 && good === n, wrong.slice(0, 4).join('; '));
  // an army in hand: first click only lets it go
  await ev(`closeModal();A.selArmy(armiesOf(G.player)[0].id);V.dist=120;camUpdate();refresh();draw();0`); await sleep(300);
  ok('army window is shown', await ev(`!!document.querySelector('#armyw>*')&&document.querySelector('#armyw>*').offsetHeight>0`));
  await click(500, 600); await sleep(200); ok('a click on the land lets the army go and opens nothing', await ev(`V.army===null&&V.sel===null&&document.getElementById('modal').style.display!=='flex'`));
  // army window with eighty units fits and scrolls inside
  await ev(`(()=>{const a=armiesOf(G.player)[0];while(a.units.length<80)a.units.push({t:a.units[0].t,men:100,xp:0});A.selArmy(a.id);A.aw('men:'+armOf(a.units[0].t));})();0`); await sleep(300);
  const fit = await ev(`(()=>{const w=document.querySelector('#armyw .k-aslip').getBoundingClientRect(),c=document.querySelector('#armyw .k-men');return [w.top>=0&&w.bottom<=768,!!c&&getComputedStyle(document.querySelector('#armyw .k-aslip')).overflowY==='auto',Math.round(w.top)];})()`);
  ok('army window with 80 units stays on screen (top ' + fit[2] + ') and scrolls inside', fit[0] && fit[1]); await B.shot(path.join(OUT, 'army80.jpg'), { jpg: 1 });
  await key('Escape'); ok('Esc closes the army window', await ev(`!document.querySelector('#armyw>*')`));
  // a road is drawn only while the pointer shows it: gone with the pointer, gone with the season
  const land = JSON.parse(await ev(`(()=>{A.selArmy(armiesOf(G.player)[0].id);for(let y=150;y<620;y+=40)for(let x=250;x<1050;x+=50)if(document.elementFromPoint(x,y).id==='map'&&!armyHit(x,y)){const g=pickGround(x,y),p=g?provAt(g[0],g[1]):-1;if(p>=0&&canEnter(G.player,p)&&G.prov[p].o===G.player)return JSON.stringify([x,y]);}return '[0,0]';})()`));
  const aim = async (x, y) => { await cdp('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y }); await sleep(400); return ev('!!V.path'); };
  const seal = JSON.parse(await ev(`(()=>{const r=document.querySelector('.k-seal').getBoundingClientRect();return JSON.stringify([r.left+r.width/2,r.top+r.height/2])})()`));
  const seen = await aim(...land), gone = !await aim(...seal), again = await aim(...land); ok('the road follows the pointer and leaves the map with it', seen && gone && again, [seen, gone, again].join());
  await ev(`A.desel();0`); const led = await ev(`(()=>{const l=letterList().find(x=>x[0]==='idle');if(!l)return 'no letter';RV.lp='town';(0,eval)(l[5][1]);const on=document.querySelector('.k-book .r .k-sort .on');return on?on.textContent:'nothing chosen';})()`); ok('the letter of the idle towns opens their buildings', led === 'Buildings', led); await key('Escape');
  ok('a short letter has no scroll bar', await ev(`(()=>{A.letter('idle',document.querySelector('[data-letter="idle"]'));const e=document.querySelector('.k-lt'),r=!!e&&e.scrollHeight<=e.clientHeight;slipOff();return r;})()`));
  // a message and the turning season are written in the letters of the game, whole on the screen
  const look = id => ev(`(()=>{const e=$('${id}'),c=getComputedStyle(e),r=e.getBoundingClientRect();return [c.fontFamily.split(',')[0],parseFloat(c.fontSize),c.borderRadius,c.backgroundColor,r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight]})()`);
  await ev(`toast('Every place at court is taken: dismiss someone, or enlarge the palace. The caravan masters of the northern road ask that the ruler himself should look into it.');0`); const ts = await look('toast'); await B.shot(path.join(OUT, 'toast.jpg'), { jpg: 1 }); await ev(`$('toast').style.display='none';$('busy').style.display='flex';0`); const bs = await look('busy'); await B.shot(path.join(OUT, 'busy.jpg'), { jpg: 1 }); await ev(`$('busy').style.display='none';0`);
  ok('a message in the letters of the game, on paper, whole on the screen', ts[0] === 'Text' && ts[1] >= 14 && ts[2] === '0px' && ts[3] === 'rgba(0, 0, 0, 0)' && ts[4], ts.join()); ok('the season turns in the letters of the game', bs[0] === 'Title' && bs[1] >= 14, bs.join());
  // the keys put a letter away as the mouse does
  await ev(`closeModal();A.desel();document.querySelector('#top [data-letter]').click();0`); const lt0 = await ev(`!!document.querySelector('.k-letter')`); await key('Space'); await sleep(200);
  ok('Space chooses an army and puts the open letter away', lt0 && await ev(`!!V.army&&!document.querySelector('.k-letter')`));
  // the town with Build open hides no more than 15 of every 100 points of the window: paper, the small map, the seal, the flag, the signs
  await ev(`closeModal();A.desel();A.selProv(F(G.player).cap);A.town('build');0`); await sleep(200); const part = await ev(`(()=>{let s=0;for(const q of ['#panel .k-town','#panel .k-town2','.k-mini','.k-end','.k-flag','.k-rail'])for(const e of document.querySelectorAll(q)){const r=e.getBoundingClientRect();s+=r.width*r.height;}return s/innerWidth/innerHeight*100})()`); ok('the town and Build hide at most 15% of the window', part > 3 && part <= 15, part.toFixed(1) + '%');
  const cut = () => ev(`(()=>{const e=document.querySelector('#panel .k-tl'),t=e.getBoundingClientRect(),p=e.closest('.k-slip');return [...e.children].filter(r=>{const b=r.getBoundingClientRect();return b.top<t.bottom-2&&b.bottom>t.bottom+2||b.top<t.top-2&&b.bottom>t.top+2}).length+(p.scrollHeight>p.clientHeight+2?10:0)})()`);
  ok('no building is cut in two', await cut() === 0); await ev(`townMore();0`); await sleep(700); ok('More shows the next ones, whole again', await ev(`document.querySelector('#panel .k-tl').scrollTop>20`) && await cut() === 0);
  // a letter beside an open town: two slips at most, and neither lies over the other
  const slips = () => ev(`(()=>{const l=[...document.querySelectorAll('.k-slip')].filter(e=>e.offsetHeight>0).map(e=>[e.className,e.getBoundingClientRect()]);let over=0;for(let i=0;i<l.length;i++)for(let j=i+1;j<l.length;j++){const a=l[i][1],b=l[j][1];if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)over++;}return [l.length,over,l.map(x=>x[0].replace(/k-slip|hit/g,'').trim()).join('+')]})()`);
  await ev(`closeModal();A.desel();A.selProv(F(G.player).cap);A.town('build');0`); const poor = await ev(`[...document.querySelectorAll('.k-town2 .k-call')].filter(r=>r.querySelector('small').textContent.trim().length<5||/^level/.test(r.querySelector('small').textContent)).length`);
  ok('a building that can be raised tells what that would give', poor === 0, poor + ' silent'); for (const k of await ev(`letterList().slice(0,5).map(x=>x[0])`)) { await ev(`A.desel();slipOff();A.selProv(F(G.player).cap);A.town('build');A.letter('${k}',document.querySelector('#top [data-letter="${k}"]'));0`); await sleep(250); const s = await slips(); ok('letter ' + k + ' over an open town and Build', s[0] === 2 && !s[1], s.join(' ')); await ev(`slipOff();0`); }
  await B.shot(path.join(OUT, 'town-letter.jpg'), { jpg: 1 }); await ev(`slipOff();A.town('build');A.showArmies();0`); await sleep(250); const s3 = await slips(); ok('the list of armies over an open town and Build', s3[0] === 2 && !s3[1], s3.join(' ')); await ev(`A.town('build');0`); const s4 = await slips(); ok('Build puts the list of armies away', s4[0] === 2, s4.join(' ')); await ev(`V.alist=false;A.desel();0`);
  // the research warning appears once, then only the sign in the top bar
  await key('Enter'); await sleep(300); const w1 = await ev(`document.getElementById('mbody').textContent.includes('Nothing is being studied')`); await ev(`closeModal();0`);
  await ev(`A.endTurn();0`); await sleep(3300); let g = 0; while (await ev(`document.getElementById('modal').style.display==='flex'`) && g++ < 10) { await ev(`(()=>{const b=document.querySelector('#mbody .k-event .opt:not(:disabled),#mbody .k-sacts button:not(:disabled),#mbtn button')||document.querySelector('#mbody button.close');if(b)b.click();})();0`); await sleep(400); }
  await ev(`A.endTurn();0`); await sleep(3300); const w2 = await ev(`document.getElementById('modal').style.display==='flex'&&document.getElementById('mbody').textContent.includes('Nothing is being studied')`);
  ok('idle scribes: warned once, then a sign in the top bar', w1 && !w2 && await ev(`!!document.querySelector('[data-letter="res"]')`));
  const q = await ev(`(()=>{closeModal();G.reports=[];G.pend=[{k:'news',t:'Test tidings',x:'x'}];const id=armiesOf(G.player)[0].id,a=G.armies[id];startAnim(id,[[a.x-40,a.y],[a.x,a.y]]);const t=G.turn;pump();const hid=document.getElementById('modal').style.display!=='flex';A.endTurn();return hid&&G.turn===t&&document.getElementById('modal').style.display==='flex'&&document.getElementById('mbody').textContent.includes('Test tidings');})()`); ok('a season cannot be ended over tidings not yet read', q);
  const q2 = await ev(`(()=>{closeModal();G.pend=[{k:'news',t:'Late tidings',x:'x'}];const id=armiesOf(G.player)[0].id,a=G.armies[id];startAnim(id,[[a.x-40,a.y],[a.x,a.y]]);anims[id].dur=300;pump();return true;})()`); await sleep(900); ok('tidings wait for the march and then come by themselves', q2 && await ev(`document.getElementById('modal').style.display==='flex'&&document.getElementById('mbody').textContent.includes('Late tidings')`)); await ev('closeModal();0');
  // the length of a siege: the same number in the same words on the map, in the slip of the town, in the letter, in the book and in the order
  for (const [t, want] of [[1, 'second'], [99, 'last']]) {
    const r = await ev(`(()=>{const me=G.player,c=F(me).cap,s=G.prov[c],o=neighborsOf(me).find(f=>f!=='ind'),was=s.siege,out={};const say=h=>{const d=document.createElement('div');d.innerHTML=h;return (d.textContent.match(/falls (?:in \\d+ seasons|this season)/g)||[]).join('|');};s.siege={f:o,t:${t}};const left=siegeLeft(c);
      const real=plaque;let note='';plaque=(n,x,y,q)=>{if(n===W.P[c].name)note=q.note||note;return real(n,x,y,q);};A.desel();A.selProv(c);center(c);refresh();camUpdate();drawOverlay();plaque=real;
      out.map=say(note);out.town=say(document.querySelector('#panel .k-town').innerHTML);const L=letterList().find(x=>x[0]==='siege');out.letter=say(L[4]);RV.sel=c;RV.bey=null;A.realm('prov','');out.book=say(document.querySelector('#mbody').innerHTML);closeModal();A.desel();s.siege=was;
      const e=F(o).cap,es=G.prov[e],ew=es.siege,a=armiesOf(me)[0];if(!atWar(o,me))declareWar(me,o,{noCall:1});G.pend=[];es.siege={f:me,t:${t}};V.army=a.id;foreSlip(a,{city:e});out.order=say(document.querySelector('.k-fore').innerHTML);out.orderLeft=siegeLeft(e);slipOff();es.siege=ew;refresh();return [left,out];})()`);
    const w = n => n > 1 ? `falls in ${n} seasons` : 'falls this season', [left, o] = r; ok('a siege in its ' + want + ' season is told alike in every place', ['map', 'town', 'letter', 'book'].every(k => o[k] === w(left)) && o.order === w(o.orderLeft), JSON.stringify(r));
  }
  // after the season turns the letters let an army be seen on its way: two seconds and a half before the eye, at once when nobody walks there, when the land is still, or when he presses
  { await ev(`window.END0=endTurn;window.T61=(near,anim)=>{closeModal();A.desel();for(const k in anims)delete anims[k];holdTill=0;turning=0;GFX.anim=anim;G.flags.resWarned=1;G.reports=[];G.pend=[];const a=armiesOf(G.player)[0];V.dist=90;V.yaw=0;centerAt(a.x+(near?0:600),a.y);camUpdate();window.N61=0;endTurn=()=>{N61++;const b=W.P[a.p].adj.map(p=>W.P[p])[0];a.city=null;const d=Math.hypot(b.x-a.x,b.y-a.y);a.x+=(b.x-a.x)/d*20;a.y+=(b.y-a.y)/d*20;G.pend=[{k:'news',t:'Tidings of the season',x:'x'}]};A.endTurn();window.S61=performance.now();window.O61=0;const w=setInterval(()=>{if($('modal').style.display==='flex'){O61=performance.now()-S61;clearInterval(w)}},20);setTimeout(()=>clearInterval(w),5000)};0`);
    const held = async (near, anim) => { await ev(`T61(${near},${anim});0`); await sleep(3400); return Math.round(await ev('O61')); }; let t = await held(true, true); ok('an army on its way before the eye: the letter waits two seconds and a half', t > 2300 && t < 2720, t + ' ms');
    t = await held(false, true); ok('nobody walks before the eye: the letter comes as before', t > 600 && t < 1050, t + ' ms'); t = await held(true, false); ok('the land is still: no waiting', t > 600 && t < 1050, t + ' ms');
    for (const [n, f] of [['mouse', async () => { const p = await ev(`(()=>{const r=document.querySelector('#endw .k-end').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()`); for (const type of ['mousePressed', 'mouseReleased']) await cdp('Input.dispatchMouseEvent', { type, x: p[0], y: p[1], button: 'left', clickCount: 1 }); }], ['key', () => key('Enter')]]) { await ev('T61(true,true);0'); await sleep(1100); const before = await ev(`$('modal').style.display!=='flex'`); await f(); await sleep(250); ok('a press of the ' + n + ' on End season opens the letter at once and ends no second season', before && await ev(`$('modal').style.display==='flex'&&N61===1&&O61<1700`), JSON.stringify(await ev('[N61,Math.round(O61)]'))); await ev('closeModal();0'); await sleep(900); ok('the ' + n + ' pressed nothing under the letter', await ev('N61===1&&!V.army&&V.sel==null')); }
    await ev('endTurn=END0;GFX.anim=true;closeModal();G.pend=[];G.reports=[];0'); }
  ok('no page errors', !B.errs.length, B.errs.slice(0, 3).join(' | '));
  console.log(bad ? 'UI2 TEST: ' + bad + ' FAILED' : 'UI2 TEST CLEAN'); await B.close(); process.exit(bad ? 1 : 0);
})();
