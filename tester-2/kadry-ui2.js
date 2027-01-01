// Кадры и замеры для ворот «Вид»: UI-44, UI-47, UI-54, UI-53.
// Из папки с собранным сданным коммитом: bash ../khanates-team/heavy.sh node ../khanates-team/tester-2/kadry-ui2.js <папка снимков> 44,47,54,53 (все одним запуском или часть)
const fs = require('fs'), path = require('path'), { open } = require(path.join(process.cwd(), 'tools/cdp.js')), O = process.argv[2], LIST = (process.argv[3] || '44,47,54,53').split(','); let N = '';
(async () => {
  fs.mkdirSync(O, { recursive: true }); const B = await open({ w: 1600, h: 900 }), { ev, sleep } = B;
  const S = n => B.shot(path.join(O, `ui-${N}-${n}.jpg`), { jpg: 1 }), log = (n, x) => console.log(n, typeof x === 'string' ? x : JSON.stringify(x));
  const size = async (w, h) => { await B.cdp('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: false }); await sleep(700); };
  const ALL = [[1600, 900], [1366, 768], [1440, 900], [1920, 1080], [2880, 1800]], TWO = ALL.slice(0, 2);
  const at = s => ev(`(()=>{const e=${s};if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()`);
  const hit = async (root, t) => { const p = await at(`[...document.querySelectorAll('${root}')].find(b=>(b.textContent.trim()||b.getAttribute('aria-label')||'').startsWith('${t}')&&!b.disabled)`); if (!p) return log('НЕТ КНОПКИ', root + ' ' + t); await B.click(p[0], p[1]); await sleep(900); return p; };
  const move = async (x, y, w) => { await B.mouse('mouseMoved', x, y); await sleep(w == null ? 500 : w); };
  const clean = () => ev(`closeModal();G.pend=[];G.reports=[];A.desel();slipOff();0`);
  const T = async (n, f) => { try { await f(); } catch (e) { log('ОШИБКА ' + n, String(e).slice(0, 300)); } };
  await B.load(); await size(1600, 900); await B.start('kar');

  const go_ = n => LIST.includes(n) && (N = n, log('=== UI-' + n, ''), true);

  const tale = () => ev(`(()=>{const R=parseFloat(getComputedStyle(document.documentElement).fontSize),q=s=>document.querySelector(s),b=e=>{if(!e)return null;const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom].map(v=>+(v/R).toFixed(1))},e=q('.k-event');
    return {rem:R,face:b(q('.k-tface')),text:b(e),scroll:e&&e.scrollHeight-e.clientHeight,opts:[...document.querySelectorAll('.k-event .opt')].map(o=>{const s=o.querySelector('small'),r=o.getBoundingClientRect();return {t:o.innerText.replace(/\\s+/g,' '),brings:!!(s&&s.innerText.trim()),inside:r.bottom<=innerHeight&&r.top>=0,off:o.disabled,px:s&&parseFloat(getComputedStyle(s).fontSize)}})}})()`);
  if (go_('44')) { await size(1600, 900); await B.start('kar');
    await T('war', async () => { const r = await at(`[...document.querySelectorAll('.k-rail button')].find(b=>/Diplomacy/.test(b.getAttribute('aria-label')||b.textContent))`); await B.click(r[0], r[1]); await sleep(900); await ev(`A.diplo('gan');0`); await sleep(500); await hit('.k-dacts button', 'Declare war'); for (const [w, h] of ALL) { await size(w, h); await S(`war-${w}`); log('war-' + w, await tale()); } });
    const prep = `(()=>{for(const c of Object.values(G.chars))c.__n=c.n;const c=mkChar('gan',{cun:6});c.mis={type:'jail',f:G.player,p:0,t:99};const d=mkChar(G.player,{});d.mis={type:'jail',f:'gan',p:0,t:99};d.n='Hacı Məhəmmədəli xan Sərkar';window.__c=c.id;window.__d=d.id;return 0})()`; await ev(prep);
    const W = { ultim: `A.dip('ultim','gan')`, ultimRich: `F('gan').gold=5000;A.dip('ultim','gan')`, protect: `A.dip('protect','gan')`, sell: `A.dip('sell','gan',(x=>x.id??x)(provsOf(G.player)[0]))`, break: `F(G.player).over='gan';A.dip('break','gan')`,
      spy: `F(G.player).over=null;showPend({k:'spy',c:__c})`, ransom: `showPend({k:'ransom',c:__d,f:'gan',g:100})`, ransomPoor: `F(G.player).gold=20;showPend({k:'ransom',c:__d,f:'gan',g:100})`, loan: `F(G.player).gold=800;showPend({k:'asklend',from:'nax'})`, call: `showPend({k:'call',ally:'nax',foe:'shk',guar:1})`,
      master: `showPend({k:'arrive',x:mkProtege('kar','xanende')})`, skill: `showPend({k:'skill',c:F('kar').ruler,opts:Object.keys(TRAITS).slice(0,3)})` };
    for (const [w, h] of TWO) { await size(w, h); for (const k in W) await T(k, async () => { await clean(); await ev(W[k] + ';0'); await sleep(800); await S(`${k}-${w}`); log(k + '-' + w, await tale()); }); }
    // чужая казна: слова ультиматума не меняются от её размера, пока мы её не сосчитали
    await T('kazna', async () => { const out = []; for (const g of [100, 900, 5000]) { await clean(); out.push(await ev(`(()=>{F('gan').gold=${g};A.dip('ultim','gan');return [knowsOf(G.player,'gan'),document.querySelector('.k-event').innerText.replace(/\\s+/g,' ')]})()`)); } log('kazna', out); });
    await T('esc', async () => { await clean(); await ev(`A.dip('war','gan');0`); await sleep(500); await hit('.k-event .opt', '“Not today'); log('Not today закрыл', await ev(`[$('modal').style.display,atWar(G.player,'gan')]`)); });
  }

  if (go_('47')) {
    const fill = () => ev(`(()=>{const R=parseFloat(getComputedStyle(document.documentElement).fontSize);return ['.l','.r'].map(s=>{const p=document.querySelector('.k-chron '+s),b=p.getBoundingClientRect();let m=b.top;const w=document.createTreeWalker(p,NodeFilter.SHOW_TEXT);while(w.nextNode()){if(!w.currentNode.data.trim())continue;const g=document.createRange();g.selectNodeContents(w.currentNode);const r=g.getBoundingClientRect();if(r.height)m=Math.max(m,Math.min(r.bottom,b.bottom))}const c=p.querySelector('.scroll');return {polno:+((m-b.top)/b.height).toFixed(2),mimo:c?c.scrollHeight-c.clientHeight:null,min:Math.min(...[...p.querySelectorAll('*')].filter(e=>[...e.childNodes].some(n=>n.nodeType===3&&n.data.trim())).map(e=>parseFloat(getComputedStyle(e).fontSize)))}})})()`);
    for (const f of ['kar', 'geo', 'qaj', 'ava', 'qub', 'urm']) await T(f, async () => { if (!await ev(`!!G.fac['${f}']`)) return log('нет державы', f); await B.start(f); for (const [w, h] of f === 'kar' ? ALL : TWO) { await size(w, h); for (const [k, t] of [['h', 'annals'], ['q', 'deeds']]) { await clean(); await ev(`A.chron('${k}');0`); await sleep(700); await S(`${f}-${t}-${w}`); log(`${f}-${t}-${w}`, await fill()); } } log(f + ' слова', await ev(`(A.chron('h'),document.querySelector('.k-chron').innerText.replace(/\\s+/g,' ').slice(0,1400))`)); });
    await T('potom', async () => { await size(1366, 768); await B.start('kar'); for (let i = 1; i <= 13; i++) { await ev(`closeModal();G.pend=[];G.reports=[];F('kar').res=F('kar').res||'levies';G.flags.resWarned=1;A.endTurn();0`); await sleep(2600); await ev(`closeModal();G.pend=[];G.reports=[];0`); if ([1, 5, 13].includes(i)) { await ev(`A.chron('h');0`); await sleep(700); await S(`kar-annals-sezon${i}`); log('sezon' + i, [await ev('dateStr()'), await fill()]); } } });
  }

  const tip = () => ev(`(()=>{const t=$('tip'),r=t.getBoundingClientRect(),s=document.querySelector('#endw .k-end').getBoundingClientRect(),v=t.style.display==='block';return {vidna:v,cela:r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight,naPechati:v&&r.left<s.right&&r.right>s.left&&r.top<s.bottom&&r.bottom>s.top,x:Math.round(r.left),y:Math.round(r.top),slova:v?t.innerText.replace(/\\s+/g,' ').slice(0,260):''}})()`);
  if (go_('54')) for (const [w, h] of TWO) await T('' + w, async () => {
    await size(w, h); await B.start('kar'); await ev(`A.selArmy(armiesOf('kar')[0].id);0`); await sleep(1200); // начальная камера, войско выбрано
    const q = await ev(`(()=>{const c=W.P.find(p=>p.name==='Dizaq'),s=proj(c.x,gAt(c.x,c.y),c.y);return [s[0],s[1],cityHit(s[0],s[1])===c.id]})()`); log('Dizaq', q); await move(q[0] + 6, q[1] - 6); await move(q[0], q[1], 700); await S(`dizaq-${w}`); log('dizaq', await tip());
    for (const [n, x, y] of [['verh', w / 2, 60], ['niz', w / 2, h - 8], ['levo', 8, h / 2], ['pravo', w - 90, h / 2], ['ugol-lv', 90, 110], ['ugol-pv', w - 90, 110], ['ugol-ln', 260, h - 8], ['u-pechati', w - 190, h - 60]]) { await move(x - 5, y - 3, 60); await move(x, y, 600); await S(`${n}-${w}`); log(n + '-' + w, await tip()); }
    const go = []; for (let x = w * .3; x < w * .75; x += 3) { await move(x, h - 30, 25); const t = await tip(); go.push([t.vidna, t.cela, t.naPechati, Math.round(t.x - x), t.y]); } log('вдоль края: не цела', go.filter(t => t[0] && !t[1]).length); log('на печати', go.filter(t => t[2]).length); log('перескоки стороны', go.slice(1).filter((t, i) => t[0] && go[i][0] && Math.abs(t[3] - go[i][3]) > 40).length); log('погасла и зажглась', go.slice(1).filter((t, i) => t[0] !== go[i][0]).length);
    const c = await at(`[...document.querySelectorAll('.k-gen small [data-tip]')].find(e=>/^command/.test(e.textContent))`); if (c) { await move(c[0], c[1], 700); await S(`command-${w}`); log('command', await tip()); } else log('НЕТ', 'command');
  });

  if (go_('53')) {
    for (const [w, h] of [[1280, 720], [1366, 768], [1600, 900]]) await T('pechat' + w, async () => { await size(w, h); await B.start('kar'); await ev(`(()=>{const a=armiesOf('kar')[0];declareWar('kar','gan',{noCall:1});closeModal();G.pend=[];A.selArmy(a.id);foreSlip(a,{city:F('gan').cap});return 0})()`); await sleep(900); await S(`attack-${w}`);
      log('attack-' + w, await ev(`(()=>{const b=document.querySelector('.k-fore .k-seal'),R=parseFloat(getComputedStyle(document.documentElement).fontSize),g=document.createRange();g.selectNodeContents(b);const r=b.getBoundingClientRect(),t=g.getBoundingClientRect(),f=parseFloat(getComputedStyle(b).fontSize);return {px:f,pechatRem:+(r.width/R).toFixed(2),dolya:+(f/r.width).toFixed(3),slovoVnutri:t.left>=r.left&&t.right<=r.right}})()`)); });
    await size(1600, 900); await B.start('kar');
    await T('menu', async () => { await clean(); await S('karta'); await ev('A.menu();0'); await sleep(900); await S('menu'); await clean(); await ev(`A.demolish(F('kar').cap,Object.keys(G.prov[F('kar').cap].b).find(b=>G.prov[F('kar').cap].b[b]));0`); await sleep(900); await S('snos'); log('snos', await ev(`document.querySelector('#modal').innerText.replace(/\\s+/g,' ')`)); });
    await T('podskazka', async () => { await clean(); await move(800, 400, 600); const l = await ev(`[...document.querySelectorAll('#top [data-tip]')].map(e=>e.getBoundingClientRect()).filter(r=>r.width).map(r=>[r.left+r.width/2,r.top+r.height/2])`), p = l[l.length - 3];
      await ev(`(()=>{const t=$('tip');window.__o=[];let v=t.style.display==='block';const f=()=>{const n=t.style.display==='block';if(n!==v){v=n;__o.push([n,Math.round(performance.now())])}requestAnimationFrame(f)};f();return 0})()`); const t0 = await ev('performance.now()'); await move(p[0], p[1], 700); log('подсказка через, мс', await ev(`__o.length?Math.round(__o[0][1]-${t0}):null`)); await ev('__o=[];0');
      for (let x = l[0][0]; x <= l[l.length - 1][0]; x += 6) await move(x, l[0][1], 30); log('вдоль полосы зажглась и погасла', await ev('__o.length')); await S('polosa'); });
    await T('spisok', async () => { await clean(); await ev(`F('kar').gold=5000;for(let i=0;i<4;i++)mkChar('kar',{cun:7});A.diplo('gan',null,'secret');0`); await sleep(800); await S('tajnye'); log('списков браузера', await ev(`document.querySelectorAll('select').length`)); const a = await at(`document.querySelector('.k-dbody .k-row .act')`); if (a) { await B.click(a[0], a[1]); await sleep(700); await S('tajnye-spisok'); } });
    await T('snimki listka', async () => { await clean(); await ev(`A.selProv(F('kar').cap);0`); await sleep(900); await S('listok'); });
  }
  log('журнал', B.errs.slice(0, 5)); await B.close();
})().catch(e => { console.log(String(e).slice(0, 400)); process.exit(1); });
