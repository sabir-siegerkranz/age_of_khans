// T3. Drives the real page with real mouse, wheel and key events, in real time: menu → orders → every window → seasons → save → reload → continue.
//   node tools/ui-test.js [outdir] [--noend]
const fs = require('fs'), path = require('path'), { open } = require('./cdp');
const OUT = process.argv[2] || require('path').join(require('os').tmpdir(), 'kh-ui'); fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const B = await open(), cdp = B.cdp, sleep = B.sleep, mouse = B.mouse, click = B.click; await B.load();
  const ev = async expr => { try { return await B.ev(expr); } catch (e) { return 'EXC ' + e.message; } };
  const shot = name => B.shot(path.join(OUT, name + '.jpg'), { jpg: 1 });
  const clickSel = async (sel, nth) => { const p = await ev(`(()=>{const e=[...document.querySelectorAll(${JSON.stringify(sel)})].filter(e=>e.offsetParent!==null)[${nth || 0}];if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2];})()`); if (!p) return false; await click(p[0], p[1]); return true; };
  const clickText = async (tag, text) => { const p = await ev(`(()=>{const e=[...document.querySelectorAll(${JSON.stringify(tag)})].filter(e=>e.offsetParent!==null&&(e.textContent.trim()||e.getAttribute('aria-label')||'').startsWith(${JSON.stringify(text)}))[0];if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2];})()`); if (!p) return false; await click(p[0], p[1]); return true; };
  const out = [], log = (k, v) => { out.push(k + ': ' + v); console.log(k + ': ' + v); };
  if (await ev(`Object.keys(localStorage).some(k=>!/^kh_(boot|enter)$/.test(k))`)) { await ev('localStorage.clear();0'); await cdp('Page.reload'); await sleep(1500); } /* a profile that has played before */ for (let i = 0; i < 120 && !(await ev(`[...document.querySelectorAll('#menu button')].some(e=>e.offsetParent!==null&&e.textContent.trim().startsWith('New game'))`)); i++) await sleep(250); await sleep(500); // the menu itself is waited for: on a busy machine the world takes longer to build
  await ev(`window.__errs=[];window.addEventListener('error',e=>window.__errs.push(e.message+' @'+e.lineno));window.addEventListener('unhandledrejection',e=>window.__errs.push('rej '+e.reason));0`);
  await shot('01_menu');
  // --- menu: pick Şirvan by its banner, begin
  log('menu buttons', await ev(`document.querySelectorAll('#menu button').length||false`));
  log('new game', await clickText('#menu button', 'New game')); await sleep(1900); log('all realms', await clickText('#menu button', 'All')); await sleep(200); await ev(`[...document.querySelectorAll('.rrow')].find(e=>e.textContent.startsWith('Şirvan')).scrollIntoView();0`);
  log('pick Şirvan', await clickText('#menu button', 'Şirvan'));
  await sleep(300); log('picked', await ev('pickF'));
  log('begin', await clickText('#menu button', 'Begin')); await sleep(2500); await shot('02_start');
  log('intro modal', await ev(`document.getElementById('modal').style.display`)); log('close intro', await clickText('#mbody button', '“Let us begin')); await sleep(600);
  // --- frame rate in real time with the living land
  const fps = await ev(`new Promise(res=>{let n=0,t0=performance.now();const g0=gfxRender;let rn=0;gfxRender=function(t){rn++;return g0(t);};const f=()=>{n++;if(performance.now()-t0<4000)requestAnimationFrame(f);else{gfxRender=g0;res('raf '+(n/4).toFixed(1)+'/s, scene renders '+(rn/4).toFixed(1)+'/s, life '+LF.list.length+', calls '+GFX.r.info.render.calls+', tris '+GFX.r.info.render.triangles);}};requestAnimationFrame(f);})`);
  log('frame rate', fps);
  // --- select our army with a left click, order a march with a right click
  const army = async () => JSON.parse(await ev(`(()=>{const a=Object.values(G.armies).find(a=>a.f===G.player);const p=AR.pos[a.id];const q=proj(p[0],p[1]+4*AR.k,p[2]);const r=document.getElementById('map').getBoundingClientRect();return JSON.stringify({id:a.id,x:a.x,y:a.y,mp:a.mp,sx:q[0]+r.left,sy:q[1]+r.top,sel:V.army});})()`));
  for (let i = 0; i < 40; i++) { if (await ev(`(()=>{const a=Object.values(G.armies).find(a=>a.f===G.player);const p=a&&AR.pos[a.id];return !!p&&!!proj(p[0],p[1]+4*AR.k,p[2])})()`) === true) break; await sleep(250); } // the first frame with the army on it
  let a0 = await army(); log('army on screen', Math.round(a0.sx) + ',' + Math.round(a0.sy));
  await mouse('mouseMoved', a0.sx, a0.sy); await sleep(300); log('hover tip', await ev(`document.getElementById('tip').style.display+' | '+document.getElementById('tip').textContent.slice(0,60)`));
  await click(a0.sx, a0.sy); let a1 = await army(); log('left click selects', a1.sel === a0.id); await shot('03_selected');
  // left click on open ground must NOT move it
  let gx = a0.sx + 170, gy = a0.sy + 120; for (const [dx, dy] of [[170, 120], [-170, 120], [170, -110], [-170, -110], [220, 10], [-220, 10]]) { const x = a0.sx + dx, y = a0.sy + dy; if (await ev(`(()=>{const e=document.elementFromPoint(${x},${y});return !!e&&/^(map|ov)$/.test(e.id)})()`)) { gx = x; gy = y; break; } } // open map, not a panel lying over it
  await click(gx, gy); let a2 = await army(); log('left click on ground: moved?', (a2.x !== a0.x || a2.y !== a0.y) + ', selection now ' + a2.sel);
  await click(a0.sx, a0.sy); await sleep(200);
  await mouse('mouseMoved', gx, gy); await sleep(400); log('path preview', await ev(`!!V.path`));
  // the page itself writes down every frame where the army is drawn, so a slow machine cannot hide the march: it is judged by the places between its beginning and its end
  await ev(`(()=>{const id=${JSON.stringify(a0.id)},R=window.__march={at:[],an:null,n:0,mv:0,figures:0,dust:0},go=now=>{const p=AR.pos[id],an=anims[id],g=AR.g[id],U=g&&g.userData;if(an&&!R.an)R.an=[an.t0,an.dur];if(R.an&&now<R.an[0]+R.an[1])R.n++;if(p){const l=R.at[R.at.length-1];if(!l||Math.hypot(p[0]-l[0],p[2]-l[1])>.02)R.at.push([p[0],p[2]]);}if(U){R.mv=Math.max(R.mv,U.mv);R.figures=U.trio.length;}R.dust=Math.max(R.dust,DUST.sp.filter(s=>s.visible).length);R.busy=!!an||!!(AR.march&&AR.march[id]);if(!R.stop)requestAnimationFrame(go);};requestAnimationFrame(go);return 0;})()`);
  await click(gx, gy, 'right'); await sleep(260); await shot('04_march_a'); await sleep(400); await shot('04_march_b');
  await sleep(500); for (let i = 0; i < 60 && await ev('__march.busy'); i++) await sleep(250); await sleep(300);
  const M = JSON.parse(await ev(`(__march.stop=1,JSON.stringify(__march))`)), E = M.at[M.at.length - 1] || [0, 0], far = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1]) > .5, way = M.at.filter(p => far(p, M.at[0]) && far(p, E)).length;
  log('during march', `places on the way ${way}, frames in its time ${M.n}, mv ${M.mv.toFixed(2)}, figures ${M.figures}, dust ${M.dust}`);
  log('march animates', way >= 2 || (M.an && M.n < 4 ? 'not judged, the machine drew only ' + M.n + ' frames in its time' : false));
  let a3 = await army(); log('right click marched', (Math.hypot(a3.x - a0.x, a3.y - a0.y)).toFixed(1) + ' units, mp ' + Math.round(a0.mp) + '→' + Math.round(a3.mp)); log('the army has left its place', a3.x !== a0.x || a3.y !== a0.y); await shot('05_arrived');
  // --- camera: wheel zoom, drag pan, keyboard
  const d0 = await ev('V.dist'); await mouse('mouseWheel', 700, 400, { deltaX: 0, deltaY: -400 }); await sleep(700); const d1 = await ev('V.dist'); log('wheel zoom', Math.round(d0) + '→' + Math.round(d1));
  const t0 = await ev('V.tx+","+V.tz'); await mouse('mouseMoved', 600, 400); await mouse('mousePressed', 600, 400, { button: 'left', buttons: 1, clickCount: 1 }); for (let i = 1; i <= 8; i++) { await mouse('mouseMoved', 600 + i * 20, 400 + i * 10, { button: 'left', buttons: 1 }); await sleep(20); } await mouse('mouseReleased', 760, 480, { button: 'left' }); await sleep(400); log('drag pan', t0 + ' → ' + await ev('V.tx.toFixed(0)+","+V.tz.toFixed(0)'));
  await shot('06_zoomed');
  // --- panels and windows by real clicks
  const win = async (label, check) => { const ok = await clickText('.k-rail button', label); await sleep(700); const r = await ev(check); await shot('w_' + label.toLowerCase()); return ok + ' | ' + r; };
  log('Divan', await win('Realm', `document.querySelectorAll('.k-who').length+' people'`)); await clickText('.k-tabs button', 'Treasury'); await sleep(400);
  log('Realm', await ev(`!!document.getElementById('ledger')+' beads '+document.querySelectorAll('#beads i').length`));
  log('caravans button', await clickText('.k-sort button', 'Caravans')); await sleep(600); await shot('w_caravans'); log('caravan window', await ev(`document.querySelectorAll('.k-road .act:not([disabled])').length+' send buttons'`));
  const g0 = await ev('F(G.player).gold'); log('send caravan', await clickSel('.k-road .act:not([disabled])', 0)); await sleep(600); log('gold after', Math.round(g0) + '→' + Math.round(await ev('F(G.player).gold')) + ', on road ' + await ev('(G.cv||[]).length'));
  await clickText('.k .btn', 'Close the book'); await sleep(1500); await shot('07_caravan_leaves'); log('own caravan figures', await ev(`LF.list.filter(e=>e.own).length`));
  log('Court', await win('Court', `document.querySelectorAll('.k-album img').length+' portraits'`));
  log('open character page', await clickSel('.k-album button', 0)); await sleep(600); await shot('w_char'); log('char page', await ev(`!!document.querySelector('.k-book .r .k-min')+' '+document.querySelector('.k-book .r h2').textContent`)); await clickText('.k .btn', 'Close the album'); await sleep(300);
  await clickText('.k-rail button', 'Court'); await sleep(400); log('Estates', await clickText('.k-tabs button', 'Estates')); await sleep(300); const er = await ev(`(()=>{const r=document.querySelector('.k-est .k-loy').getBoundingClientRect();return [r.left+30,r.top+2];})()`); await mouse('mouseMoved', er[0], er[1]); await sleep(500); log('estate tooltip', await ev(`document.getElementById('tip').style.display+' | '+document.getElementById('tip').textContent.slice(0,50)`)); log('close the court', await clickText('.k .btn', 'Close the album')); await sleep(300);
  log('Diplomacy', await win('Diplomacy', `document.querySelectorAll('.k-realm').length+' realms, portrait '+!!document.querySelector('.k-lord .k-min')`)); await clickText('.k .btn', 'Close the album'); await sleep(300);
  log('Knowledge', await win('Knowledge', `document.querySelectorAll('.k-arts .k-art').length+' arts of one branch'`)); log('another branch', await clickText('.k-tabs button', 'Trade and crafts')); await sleep(200);
  log('pick an art', await clickSel('.k-arts .k-art.avail', 0)); await sleep(200); log('study it', await clickText('.k-tdet button', 'Study this')); await sleep(400); log('studying', await ev('F(G.player).res')); await clickText('.k .btn', 'Close the album'); await sleep(300);
  log('Chronicle', await win('Chronicle', `document.getElementById('mbody').textContent.length+' chars'`)); await clickText('.k .btn', 'Close the book'); await sleep(300);
  // --- a town: click it, build with the real button
  await ev('A.desel();0'); const town = await ev(`(()=>{const p=F(G.player).cap,P=W.P[p];V.tx=P.x;V.tz=P.y;V.dist=70;camUpdate();draw();const q=proj(P.x,gAt(P.x,P.y)+2,P.y);const r=document.getElementById('map').getBoundingClientRect();return [q[0]+r.left,q[1]+r.top];})()`); await sleep(500); await click(town[0], town[1]); await sleep(500); log('town selected', await ev(`V.sel===F(G.player).cap`)); await shot('08_town');
  const q0 = await ev(`!!G.prov[F(G.player).cap].q`); await ev('F(G.player).gold=900;refresh();0'); await sleep(200); log('build click', await (async () => { await ev(`(()=>{if(TW.open!=='build')A.town('build');const b=document.querySelector('#panel .k-town2 .k-call>button.act:not([disabled])');if(b)b.scrollIntoView({block:'center'});})();0`); await sleep(150); return clickSel('#panel .k-town2 .k-call>button.act:not([disabled])', 0); })()); await sleep(400); log('construction queued', q0 + '→' + await ev(`!!G.prov[F(G.player).cap].q`));
  // --- Esc, then end the season with the real button and answer what comes up
  await cdp('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Escape', code: 'Escape', windowsVirtualKeyCode: 27 }); await cdp('Input.dispatchKeyEvent', { type: 'keyUp', key: 'Escape', code: 'Escape', windowsVirtualKeyCode: 27 }); await sleep(300); log('Esc clears selection', await ev('V.sel==null&&V.army==null'));
  // the first choice that can be taken; an event's choices are the .flopt boxes themselves, other windows have their buttons below
  const answer = async s => { let last = ''; for (let g = 0; g < 14 && await ev(`document.getElementById('modal').style.display==='flex'`); g++) { last = await ev(`(document.querySelector('#mbody h1,#mbody h2,#mbody .k-sheet>.t')||{}).textContent`); out.push('  season ' + s + ' window: ' + last);
    if (!await clickSel('#mbody button.flopt:not([disabled])', 0) && !await clickSel('#mbody .k-sacts button:not([disabled])', 0) && !await clickSel('#mbtn button:not([disabled])', 0) && !await clickText('.k .btn', 'Close the')) { await shot('stuck_' + s); return 'no button to answer "' + last + '"'; } await sleep(400); }
    if (await ev(`document.getElementById('modal').style.display==='flex'`)) { await shot('stuck_' + s); return 'windows do not end, the last is "' + last + '"'; } return ''; };
  for (let s = 0; s < 12; s++) { const t = await ev('G.turn'); let why = await answer(s);
    for (let k = 0; k < 6 && !why && await ev('G.turn') === t; k++) { await clickSel('#endw .k-end', 0); for (let i = 0; i < 40; i++) { await sleep(150); if (await ev(`document.getElementById('busy').style.display!=='flex'&&(document.getElementById('modal').style.display==='flex'||(G.turn>${t}&&!Object.keys(anims).length))`)) break; } await sleep(350); why = await answer(s); } // tidings left over from the last season are read before the next one begins, so the button may be needed again
    const n = await ev('G.turn'); log('season ' + s, t + '→' + n + ' ' + await ev('dateStr()') + (n === t + 1 && !why ? '' : ' ' + (why || 'the season did not turn') + ': false')); } // ': false' makes the whole test fail
  await shot('09_after_seasons');
  log('errors', JSON.stringify(await ev('window.__errs')));
  log('saved', await ev(`!!localStorage.getItem('kh_save_auto')`));
  // --- reload and continue from the autosave through the real button
  await ev('window.__old=1'); await cdp('Page.reload'); /* wait for the new page: the old one may still show a news window with a Continue button of its own */ for (let i = 0; i < 80; i++) { await sleep(500); try { if (await ev(`!window.__old&&document.readyState==='complete'&&typeof A==='object'&&!!Array.from(document.querySelectorAll('button')).find(b=>/^Continue/.test(b.textContent.trim()))`)) break; } catch (e) { } } { /* the menu may still shift while its letters and pictures load: click only when the button has stood still for a second (30.12.2026: a click went past it) */ let was = '', n = 0; for (let i = 0; i < 60 && n < 4; i++) { await sleep(250); const at = JSON.stringify(await ev(`(()=>{const b=Array.from(document.querySelectorAll('button')).find(b=>/^Continue/.test(b.textContent.trim()));if(!b)return null;const r=b.getBoundingClientRect();return [r.left|0,r.top|0,document.fonts.status]})()`)); n = at === was ? n + 1 : 0; was = at; } } log('continue button', await clickText('button', 'Continue')); for (let i = 0; i < 60; i++) { await sleep(500); try { if (await ev('typeof started!=="undefined"&&started&&!!G&&GFX.on')) break; } catch (e) { } } await sleep(800); log('continued at', await ev('started+" turn "+G.turn+" "+dateStr()')); await shot('10_continued');
  const ERRS = (await ev('window.__errs') || []).concat(B.errs);
  await B.close(); if (!process.argv.includes('--noend')) { const end = require('child_process').spawnSync(process.execPath, [path.join(__dirname, 'ui-end-test.js'), OUT], { encoding: 'utf8' }).stdout; log('the end of a house', /END TEST CLEAN/.test(end) || end.replace(/\n/g, '; ') + ': false'); } /* in a Chrome of its own; tools/check.sh runs it by itself, beside the inspector */
  const errs = ERRS, bad = out.filter(l => /: (false|null|undefined)$/.test(l) || /: EXC/.test(l));
  fs.writeFileSync(path.join(OUT, 'report.txt'), out.join('\n'));
  console.log(errs.length || bad.length ? `UI TEST: ${errs.length} JS errors, ${bad.length} failed steps: ` + bad.join(' | ') : 'UI TEST CLEAN: 0 JS errors, all steps done'); process.exit(errs.length || bad.length ? 1 : 0);
})().catch(e => { console.log('DRIVER ERROR', e); process.exit(2); });
