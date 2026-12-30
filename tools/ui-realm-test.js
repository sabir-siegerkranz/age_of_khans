// The government window by real clicks: node tools/ui-realm-test.js [outdir]
process.env.KH_PORT = process.env.KH_PORT || '9446'; process.env.KH_PROFILE = process.env.KH_PROFILE || require('path').join(require('os').tmpdir(), 'kh-ui-9446');
const { open } = require('./cdp'), path = require('path'), OUT = process.argv[2] || path.join(require('os').tmpdir(), 'kh-ui-realm');
// every tip of every province, read as it is printed: the rows must add up to the figure below them, and that to the figure on the screen; gives [tips read, faults]
const TIPS_ADD_UP = `(() => {
  const bad = []; let n = 0; const num = t => +t.replace('−', '-').replace('%', ''), read = h => { n++; const t = unesc(h).split('<b>Ceiling')[0]; return [...t.matchAll(/<tr class="(\\w*)"><td>([^]*?)<\\/td><td class="n">([^<]*)<\\/td>/g)].map(m => [m[1], m[2], num(m[3])]); };
  const same = (p, k, a, b) => { if (!(Math.abs(a - b) < 1e-6)) bad.push(W.P[p].name + ' ' + k + ': ' + a + ' against ' + b); };
  for (let p = 0; p < W.P.length; p++) { const s = G.prov[p], add = (l, k) => { let t = 0; for (const x of l) if (x[0] === 'tot') { same(p, k + ', ' + x[1], +t.toFixed(4), x[2]); } else if (x[0] !== 'grp') t += x[2]; return l.filter(x => x[0] === 'tot').pop()[2]; };
    same(p, 'order shown', add(read(orderTip(p)), 'order'), r0(s.order)); add(read(popTip(p)), 'growth');
    if (s.o !== 'ind') { const l = read(incomeTip(p)), t = add(l, 'income'); if (Math.abs(t - incOf(p)) > .0501) bad.push(W.P[p].name + ' income shown: ' + t + ' against ' + incOf(p)); same(p, 'income by kind', +l.filter(x => x[0] === 'grp').reduce((a, x) => a + x[2], 0).toFixed(4), t); } }
  return [n, bad]; })()`;
(async () => {
  const B = await open({ w: 1366, h: 768 }); try {
  const { ev, click, sleep, cdp, mouse } = B; let bad = 0; const ok = (n, c, x) => { if (!c) bad++; console.log((c ? 'ok   ' : 'FAIL ') + n + (x != null ? ' — ' + x : '')); };
  await B.load(); await cdp('Emulation.setDeviceMetricsOverride', { width: 1366, height: 768, deviceScaleFactor: 1, mobile: false }); await B.start('kar');
  let clicks = 0; const at = async sel => ev(`(()=>{const e=${sel};if(!e)return null;e.scrollIntoView({block:'nearest'});const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,t=document.elementFromPoint(x,y);return e.disabled||!(t===e||e.contains(t))?null:[x,y];})()`);
  const hit = async sel => { const p = await at(sel); if (!p) return false; clicks++; await click(p[0], p[1]); await sleep(120); return true; }; const btn = (root, t) => `[...document.querySelectorAll('${root} button')].find(b=>b.textContent.trim().startsWith('${t}')&&!b.disabled)`;
  await ev(`F(G.player).gold=3000;mkChar(G.player,{adm:8,tr:[]});mkChar(G.player,{adm:5,tr:[]});refresh();0`);
  const sums = await ev(TIPS_ADD_UP); ok('the reasons in ' + sums[0] + ' tips add up to their figures', sums[0] > 800 && !sums[1].length, sums[1].slice(0, 3).join('; '));
  // governor + building + village in one province
  const a = await hit(btn('.tnav', 'Realm')), b = await hit(btn('.k-tabs', 'Provinces')), c = await hit(btn('.kscr', 'Find the best')), d = await hit(btn('.kscr', 'Build')), e = await hit(btn('.kscr', 'Improve'));
  const st = await ev(`(()=>{const s=G.prov[F(G.player).cap];return [!!s.gov,!!s.q,W.P[F(G.player).cap].vill.some(i=>G.vill[i].l>1),realmOpen()];})()`);
  ok(`governor, building and village in ${clicks} clicks, the window still open`, a && b && c && d && e && st.every(Boolean) && clicks <= 6, [a, b, c, d, e].join() + ' ' + st.join());
  ok('a second building goes into the queue', await hit(btn('.kscr', 'Queue')) && await ev(`queued(F(G.player).cap).length`) === 1);
  // the same tips in every row as on the province's own page
  const tips = await ev(`(()=>{const out=[];for(const k of ['pop','order','income'])for(const p of provsOf(G.player)){const td=document.querySelector('.kpt [data-tipf="'+k+':'+p+'"]');out.push(!!td&&liveTip(k+':'+p).length>40);}return out.every(Boolean);})()`); ok('people, order and income explain themselves in every row', tips);
  const cell = await at(`document.querySelectorAll('.kpt [data-tipf^="order"]')[3]`); await mouse('mouseMoved', cell[0], cell[1]); await sleep(150); const tip = await ev(`(()=>{const t=document.getElementById('tip'),r=t.getBoundingClientRect();return [t.style.display,/Public order/.test(t.textContent),r.right<=1366&&r.bottom<=768&&r.top>=0];})()`); ok('the tip opens on hover and stays on the screen', tip[0] === 'block' && tip[1] && tip[2], tip.join()); await B.shot(path.join(OUT, 'tip.jpg'), { jpg: 1 });
  // sorting, filters, marks
  await hit(`[...document.querySelectorAll('.kpt th')].find(t=>t.textContent.startsWith('Income'))`); ok('sorting by a column', await ev(`(()=>{const v=[...document.querySelectorAll('.kpt tbody td[data-tipf^="income"]')].map(t=>parseInt(t.textContent));return v.every((x,i)=>!i||x<=v[i-1]);})()`));
  await hit(btn('.kch', 'No governor')); ok('filter: only provinces without a governor', await ev(`document.querySelectorAll('.kpt tbody tr:not(.em)').length===Math.min(10,provsOf(G.player).filter(p=>!govOf(p)).length)`)); await hit(btn('.kch', 'All'));
  for (let i = 1; i < 4; i++) await hit(`document.querySelectorAll('.kpt tbody input')[${i}]`); const g0 = await ev(`F(G.player).gold`), pr = await ev(`bulkBuild(marked()).reduce((t,x)=>t+x[1],0)`), shown = await ev(`document.getElementById('bulk').textContent.includes(String(Math.round(${pr})))`);
  ok('one order builds in all marked towns at the price shown', shown && await hit(btn('#bulk', 'Build in')) && Math.abs(g0 - pr - await ev(`F(G.player).gold`)) < .01);
  // the same board pulls down and mends; the list turns over leaf by leaf
  await ev(`RV.marks={};for(const p of provsOf(G.player).slice(0,3)){G.prov[p].b.farm=1;G.prov[p].q=null;RV.marks[p]=1;}RV.wb='farm';G.vill[W.P[F(G.player).cap].vill[0]].d=5;A.realm();0`); ok('the board pulls a building down in every marked town', await hit(btn('#bulk', 'Pull down')) && await hit(btn('#mbtn', 'Demolish')) && await ev(`marked().every(p=>!G.prov[p].b.farm)&&realmOpen()`));
  ok('burnt villages are rebuilt without marks', (await ev(`RV.marks={};A.realm();0`), await hit(btn('#bulk', 'Rebuild'))) && await ev(`burntIn(provsOf(G.player)).length`) === 0);
  // taxes
  await hit(btn('.ktabs', 'Finances')); const r = await ev(`(()=>{const r=document.querySelector('.ksl input').getBoundingClientRect();return [r.left,r.top+r.height/2,r.width];})()`), X = t => r[0] + 8 + (r[2] - 16) * t;
  await mouse('mouseMoved', X(.5), r[1]); await mouse('mousePressed', X(.5), r[1], { button: 'left', buttons: 1, clickCount: 1 }); for (let t = .5; t <= .9; t += .1) await mouse('mouseMoved', X(t), r[1], { button: 'left', buttons: 1 }); await sleep(100);
  const mid = await ev(`[F(G.player).tax,document.getElementById('taxv').textContent,document.getElementById('taxf').textContent]`); await mouse('mouseReleased', X(.9), r[1], { button: 'left', buttons: 0, clickCount: 1 }); await sleep(150); const end = await ev(`F(G.player).tax`);
  ok('the forecast moves with the slider, the rate changes when it is let go', mid[0] === 50 && mid[1] !== '50%' && end > 80, `${mid[0]} → ${mid[1]} → ${end}`); await B.shot(path.join(OUT, 'tax.jpg'), { jpg: 1 });
  // a great realm: a hundred provinces, beylerbeyliks
  const ms = await ev(`(()=>{const f=G.player;for(let i=0;i<G.prov.length&&nProv(f)<100;i++)if(G.prov[i].o!==f)G.prov[i].o=f;F(f).rank=2;F(f).gold=5000;const c=F(f).cap,ps=provsOf(f).filter(p=>p!==c),s=[ps[0]];for(const x of s)for(const q of W.P[x].adj)if(s.length<4&&ps.includes(q)&&!s.includes(q))s.push(q);const b=createBey(f,s);setBey(b,mkChar(f,{adm:7}),'app');b.fund=300;A.realm('prov','');const t=performance.now();A.realm('prov');const m=performance.now()-t;RV.bey=b.id;A.realm();return Math.round(m);})()`);
  ok('leaves are turned and the chosen land is on the open one', await ev(`!!document.querySelector('.kpt tr.on')&&document.querySelectorAll('.kpt tbody tr').length===10`) && await hit(`[...document.querySelectorAll('.klf button')].find(b=>!b.disabled&&b.textContent==='›')`) && await ev(`RV.leaf>0`));
  ok('a hundred provinces are drawn in ' + ms + ' ms', ms < 400); await sleep(150); await B.shot(path.join(OUT, 'bey.jpg'), { jpg: 1 }); await hit(btn('.ktabs', 'Finances')); ok('finances show what each land sends', await ev(`document.querySelectorAll('.ksn tr').length`) === 3); await B.shot(path.join(OUT, 'fin.jpg'), { jpg: 1 });
  await ev(`G.pend=[{k:'beysucc',id:G.bey[0].id,old:'Old man'}];G.bey[0].lastGov=G.bey[0].gov;closeModal();pump();0`); await sleep(150); ok('the succession of a beylerbey offers a choice', await ev(`document.querySelectorAll('#mbtn button').length`) >= 3); await B.shot(path.join(OUT, 'succ.jpg'), { jpg: 1 });
  ok('no page errors', !B.errs.length, B.errs.slice(0, 2).join(' | ')); console.log(bad ? 'REALM TEST: ' + bad + ' FAILED' : 'REALM TEST CLEAN'); process.exitCode = bad ? 1 : 0;
  } finally { await B.close(); }
})().catch(e => { console.log(String(e).slice(0, 400)); process.exit(1); });
