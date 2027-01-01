// Does every text fit its place: node tools/ui-fit-test.js [outdir] [only=court] [size=1280] [save=late.json]. Opens every screen in several windows, with ordinary, empty and overfull data and very long names,
// and looks for text that is cut off, runs off the screen or lies over another text. AUDIT is also meant for ui-test.js.
const fs = require('fs'), path = require('path');
// runs in the page; returns a list of faults
const AUDIT = `(()=>{
  const out = [], seen = new Set(), rects = [], vis = e => e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true });
  const name = e => (e.id ? '#' + e.id : e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\\s+/).join('.') : ''));
  const add = (kind, e, t) => { const k = kind + ' ' + name(e.parentElement || e) + ' > ' + name(e); if (!seen.has(k)) { seen.add(k); out.push(k + ' "' + t.slice(0, 50) + '"'); } };
  const top = document.getElementById('modal').style.display === 'flex' ? document.getElementById('modal') : document.body;
  const w = document.createTreeWalker(top, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const n = w.currentNode, t = n.textContent.trim(), e = n.parentElement; if (!t || /^(SCRIPT|STYLE|OPTION|SELECT)$/.test(e.tagName) || !vis(e) || e.offsetWidth === 1 && e.offsetHeight === 1) /* the last: words for the ear alone */ continue;
    const g = document.createRange(); g.selectNodeContents(n); const r = g.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    if (e.closest('.k-book,.k-slip') && !e.closest('.k-min,.k-seal,.k-loy')) { // on paper: the inks of the approved palette, never thinned by transparency. The palest of them, --ink2, gives 3 to 1
      const lum = c => c.reduce((t, v, i) => t + [.2126, .7152, .0722][i] * ((v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4), 0), paper = [201, 172, 121], v = getComputedStyle(e).color.match(/[0-9.]+/g).map(Number); let o = v[3] == null ? 1 : v[3]; for (let p = e; p; p = p.parentElement) if (!p.classList.contains('fresh')) o *= +getComputedStyle(p).opacity; /* fresh: a window just opened is still coming up */
      const c = v.slice(0, 3).map((x, i) => x * o + paper[i] * (1 - o)), k = (lum(paper) + .05) / (lum(c) + .05); if (lum(c) < lum(paper) && (k < 3 || o < .95 && k < 4.5)) add('PALE ' + k.toFixed(1), e, t); }
    let b = [0, 0, innerWidth, innerHeight], scroll = false, cut = false;
    for (let p = e; p && p !== document.body; p = p.parentElement) {
      const s = getComputedStyle(p), q = p.getBoundingClientRect(), sx = /auto|scroll/.test(s.overflowX), sy = /auto|scroll/.test(s.overflowY);
      if (s.textOverflow === 'ellipsis' && p.scrollWidth > p.clientWidth + 1 || s.webkitLineClamp !== 'none' && p.scrollHeight > p.clientHeight * 1.15) { cut = true; if (!p.closest('[data-tip],[data-tipf],[title]')) add('SHORTENED, NO TIP', e, t); break; }
      if (sx || sy) { if (sx && r.right > q.right + 1 && !scroll) add('SIDE SCROLL', e, t); scroll = true; const rem = parseFloat(getComputedStyle(document.documentElement).fontSize), hid = k => (parseFloat(s.getPropertyValue(k)) || 0) * rem; /* a row at the edge of a long page is not drawn at all: pageMarks */ b = [Math.max(b[0], q.left), Math.max(b[1], q.top + hid('--top')), Math.min(b[2], q.right), Math.min(b[3], q.bottom - hid('--cut'))]; continue; }
      if (s.overflowX !== 'visible' && !scroll && (r.right > q.right + 2 || r.left < q.left - 2 || r.bottom > q.bottom + Math.max(3, r.height * .12) || r.top < q.top - Math.max(3, r.height * .12))) { cut = true; add('CUT OFF', e, t); break; }
    }
    if (cut) continue;
    if (!scroll && (r.left < -1 || r.top < -1 || r.right > innerWidth + 1 || r.bottom > innerHeight + 1)) { add('OFF THE SCREEN', e, t); continue; }
    for (const c of g.getClientRects()) if (c.width > 2 && c.height > 2 && c.bottom > b[1] && c.top < b[3] && c.right > b[0] && c.left < b[2]) { const top = Math.max(c.top, b[1]), bottom = Math.min(c.bottom, b[3]); rects.push([{ left: c.left, right: c.right, top, bottom, height: c.height }, e, t, n]); } // only the part that is seen, against the height of the whole line
  }
  for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) { const [a, e, t, n] = rects[i], [c, f, u, m] = rects[j]; if (n === m || e.closest('#tip,#toast') || f.closest('#tip,#toast')) continue;
    const x = Math.min(a.right, c.right) - Math.max(a.left, c.left), y = Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top); if (x > 3 && y > Math.min(a.height, c.height) * .45) add('OVERLAP with "' + u.slice(0, 24) + '"', e, t); }
  return out; })()`;
// [name, how to open it]
const open1 = k => `(()=>{const b=document.querySelector('#top [data-letter="${k}"]');if(b)b.click()})()`;
const SCREENS = [['letter-care', 'delete G.flags.first;refresh();' + open1('care')], ['letter-war', open1('war')], ['letter-loss', open1('loss')], ['naibs', 'A.naibs()'], ['governors', 'A.govAll()'], ['general', "A.selArmy(armiesOf(G.player)[0].id);A.aw('gen')"], ['map', 'closeModal();A.desel()'], ['town', 'A.selProv(F(G.player).cap)'], ['army', 'A.selArmy(armiesOf(G.player)[0].id)'], ['divan', "A.realm('divan')"], ['offices', "A.realm('off')"], ['realm-fin', "A.realm('fin')"], ['realm-prov', "RV.sel=F(G.player).cap;A.realm('prov')"],
  ['court-men', "A.court('men')"], ['court-est', "A.court('est')"], ['court-pat', "A.court('pat')"], ['char', 'A.char(charsOf(G.player)[0].id)'], ['diplo', "A.diplo(null,null,'open')"], ['diplo-secret', "A.diplo(null,null,'secret')"],
  ['tech', 'A.tech()'], ['tech-idle', 'F(G.player).res=null;A.tech()'], ['deeds', "A.chron('q')"], ['annals', "A.chron('h')"], ['powers', "A.chron('s')"], ['realm-marks', "RV.marks={};for(const p of provsOf(G.player).slice(0,4))RV.marks[p]=1;A.realm('prov')"], ['event', "showPend({k:'fl',id:'dervish',t:'A Dervish at the Gate',x:FLAVOR[0].x()})"], ['news', "showPend({k:'news',c:F(G.player).ruler,t:'A New Ruler',x:'The old one is dead.'})"], ['caravans', 'A.caravans()'], ['menu', 'A.menu()'], ['help', 'A.help()'], ['settings', 'A.settings()'], ['caravans', 'A.caravans()'], ['gathering', 'F(G.player).gold=900;CV.sel=guestList().slice(0,2);A.majlis()'], ['fore', "(()=>{const o='shk';declareWar(G.player,o,{noCall:1});G.pend=[];const a=armiesOf(G.player)[0];V.army=a.id;center(F(o).cap);refresh();foreSlip(a,{city:F(o).cap})})()"], ['call', "A.selArmy(armiesOf(G.player)[0].id);A.aw('call')"], ['letters', "document.querySelector('[data-letter]').click()"], ['armies', 'slipOff();A.showArmies()'], ['tech-br', "A.tbr('eco')"], ['peace', "showPend({k:'peace',from:'shk',gold:150})"], ['over', "G.over='lost';showOver();G.over=null"], ['rank', 'A.rank()'], ['offers', "(()=>{const l=neighborsOf(G.player).filter(f=>!atWar(f,G.player)&&!trading(f,G.player)).slice(0,5);G.pend=l.slice(1).map(f=>({k:'offer',from:f}));showPend({k:'offer',from:l[0]})})()"], ['master', "showPend({k:'arrive',x:mkProtege(G.player)})"], ['answers', "A.diplo('shk',null,'open')"], ['order', "(()=>{const a=armiesOf(G.player)[0],o=neighborsOf(G.player).filter(f=>f!=='ind')[0],c=F(o).cap;if(!atWar(o,G.player))declareWar(G.player,o,{noCall:1});G.pend=[];a.mp=99;V.army=a.id;centerAt(W.P[c].x,W.P[c].y);refresh();camUpdate();order(a,{city:c})})()"]];
module.exports = { AUDIT, SCREENS };
if (require.main === module) (async () => {
  const { open } = require('./cdp'), args = process.argv.slice(2), only = (args.find(a => a.startsWith('only=')) || '').slice(5), OUT = args.find(a => !a.includes('=')) || path.join(require('os').tmpdir(), 'kh-ui-fit'); fs.mkdirSync(OUT, { recursive: true });
  const wide = (args.find(a => a.startsWith('size=')) || '').slice(5), SIZES = [[1280, 720, 1], [1440, 900, 1], [1600, 900, 1], [1920, 1080, 1], [2880, 1800, 1]].concat(args.some(a => a.startsWith('save=')) ? [[1366, 768, 1]] : []).filter(x => !wide || x[0] === +wide), B = await open({ w: 1440, h: 900 }), { ev, sleep, cdp } = B; let bad = 0; await B.load();
  const SAVE = (args.find(a => a.startsWith('save=')) || '').slice(5), late = SAVE && fs.readFileSync(SAVE, 'utf8'); // a saved game instead of the first day of Karabakh
  const LONG = 'Məhəmmədhəsən ağa Sarıcalı-Cavanşir Qarabaği', DATA = { plain: '0',
    long: `(()=>{for(const c of charsOf(G.player))c.n='${LONG}';for(const P of W.P)if(P.name.length>6)P.name=P.name+' ül-Mömünin qalası';})()`,
    full: `(()=>{const f=G.player,a=armiesOf(f)[0];while(a.units.length<80)a.units.push({t:a.units[0].t,men:100,xp:0});F(f).gold=1234567;for(let i=0;i<60;i++)G.notes.push({m:'The caravan masters of the northern road report delays, and ask that the ruler himself should look into it, number '+i,c:'bad'});})()`,
    empty: `(()=>{const f=G.player,r=ruler(f);for(const c of charsOf(f))if(c!==r)c.alive=false;F(f).gold=0;G.notes=[];})()` };
  for (const [w, h, k] of SIZES) { await cdp('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: k, mobile: false });
    for (const d in DATA) { await B.load(); if (late) { await ev(`G=JSON.parse(${JSON.stringify(late)});enter();0`); await sleep(1200); } else await B.start('kar'); await ev(DATA[d] + ';refresh();0');
      for (const [n, js] of SCREENS) { if (only && !n.startsWith(only)) continue; const id = `${n}-${w}-${d}`; let r; try { await ev(`closeModal();slipOff();A.desel();${js};0`); await sleep(350); r = await ev(AUDIT); } catch (e) { r = ['ERROR ' + e.message.slice(0, 200)]; }
        if (r.length) { bad += r.length; console.log(id + '\n  ' + r.slice(0, 12).join('\n  ')); } await B.shot(path.join(OUT, id + '.jpg'), { jpg: 1 }); } } }
  { const r = await ev(`closeModal();['map','ovl','cloths'].map(i=>{const e=document.getElementById(i),b=e&&e.getBoundingClientRect();return e?[b.left,b.top,i==='cloths'?0:b.width,i==='cloths'?0:b.height].join():''})`); if (r[0] !== r[1] || r[2] && r[2].split(',').slice(0, 2).join() !== r[0].split(',').slice(0, 2).join()) { bad++; console.log('the names do not lie over the map: map ' + r[0] + ', names ' + r[1] + ', cloths ' + r[2]); } } // the layer of names must cover the land exactly
  if (B.errs.length) { bad++; console.log('PAGE ERRORS', B.errs.slice(0, 4)); }
  console.log(bad ? 'UI FIT TEST: ' + bad + ' faults' : 'UI FIT TEST CLEAN'); await B.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('DRIVER ERROR', e); process.exit(2); });
