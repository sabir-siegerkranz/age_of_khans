// Can the text be read: node tools/ui-read-test.js [outdir] [size=1600] [only=court] [max=N]. Opens every screen and counts texts smaller than 14 points
// and texts whose contrast with what truly lies under them (measured on the picture of the page) is below 4.5 to 1, or 3 to 1 for letters of 24 points and more.
const fs = require('fs'), path = require('path'), { SCREENS, UNDO } = require(path.join(__dirname, '../../../khanates-vypusk/tools/ui-fit-test'));
// every text in sight: its size on the screen, its colour and its place. What is disabled need not be bright, but must not be small
const TEXTS = `(() => { const out = [], top = document.getElementById('modal').style.display === 'flex' ? document.getElementById('modal') : document.body, w = document.createTreeWalker(top, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const n = w.currentNode, t = n.textContent.trim(), e = n.parentElement; if (!t || !/[\\p{L}\\p{N}]/u.test(t) || /^(SCRIPT|STYLE|OPTION)$/.test(e.tagName) || !e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true }) || e.offsetWidth === 1 && e.offsetHeight === 1) continue;
    const g = document.createRange(); g.selectNodeContents(n); let r = g.getClientRects()[0]; if (!r || r.width < 2 || r.height < 2) continue; let b = [0, 0, innerWidth, innerHeight], op = 1, z = 1;
    for (let p = e; p && p !== document.documentElement; p = p.parentElement) { const s = getComputedStyle(p); op *= +s.opacity; if (s.overflowX !== 'visible' || s.overflowY !== 'visible') { const q = p.getBoundingClientRect(); b = [Math.max(b[0], q.left), Math.max(b[1], q.top), Math.min(b[2], q.right), Math.min(b[3], q.bottom)]; } }
    const x0 = Math.max(r.left, b[0]), y0 = Math.max(r.top, b[1]), x1 = Math.min(r.right, b[2]), y1 = Math.min(r.bottom, b[3]); if (x1 - x0 < 2 || y1 - y0 < r.height * .6) continue;
    const s = getComputedStyle(e), probe = e instanceof HTMLElement && e.offsetWidth ? e.getBoundingClientRect().width / e.offsetWidth : 1; z = Math.abs(probe - 1) < .02 ? 1 : probe;
    const cur = 'currentCSSZoom' in e ? e.currentCSSZoom : 1; out.push({ t: t.slice(0, 40), px: +(parseFloat(s.fontSize) * Math.max(z, cur === 1 ? z : cur)).toFixed(1), c: s.color, op, off: !!e.closest(':disabled'), r: [x0, y0, x1, y1], el: (e.parentElement ? e.parentElement.tagName.toLowerCase() + (typeof e.parentElement.className === 'string' && e.parentElement.className.trim() ? '.' + e.parentElement.className.trim().split(/\\s+/).join('.') : '') + ' > ' : '') + e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\\s+/).join('.') : '') }); }
  return out; })()`;
const PALE = (png, list) => `(async () => { const L = ${JSON.stringify(list)}, im = new Image(); im.src = 'data:image/png;base64,${png}'; await im.decode(); const k = im.width / innerWidth, cv = document.createElement('canvas'); cv.width = im.width; cv.height = im.height; const x = cv.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0);
  const lin = v => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4, lum = c => .2126 * lin(c[0]) + .7152 * lin(c[1]) + .0722 * lin(c[2]);
  return L.map(o => { const [a, b, c, d] = o.r.map(v => Math.round(v * k)), p = x.getImageData(a, b, Math.max(1, c - a), Math.max(1, d - b)).data; let R = 0, G_ = 0, B = 0, n = p.length / 4; for (let i = 0; i < p.length; i += 4) { R += p[i]; G_ += p[i + 1]; B += p[i + 2]; }
    const bg = [R / n, G_ / n, B / n], m = o.c.match(/[\\d.]+/g).map(Number), al = (m[3] == null ? 1 : m[3]) * o.op, fg = [0, 1, 2].map(i => m[i] * al + bg[i] * (1 - al)), l1 = lum(fg), l2 = lum(bg); return +((Math.max(l1, l2) + .05) / (Math.min(l1, l2) + .05)).toFixed(2); }); })()`;
// the brown, red and green of the approved sample on its paper, in the places where the customer has seen and accepted them; anything pale outside this list is still a fault
const ACCEPTED = new Set([
  'rgb(150, 36, 15) div.k-led.k-post > button.bad',
  'rgb(61, 90, 28) span > b.good',
  'rgb(150, 36, 15) div.k-led > b.bad',
  'rgb(122, 85, 48) button > small',
  'rgb(124, 28, 18) div.k-hire > button.act',
  'rgb(122, 85, 48) div > small',
  'rgb(122, 85, 48) div.k-word > span.dim',
  'rgb(255, 226, 184) div.k.fresh > button.k-seal.k-end',
  'rgb(150, 36, 15) small > em.bad',
  'rgb(124, 28, 18) div.k-word > button.on',
  'rgb(150, 36, 15) div.k-row > b.bad',
  'rgb(122, 85, 48) button.on > small',
  'rgb(122, 85, 48) div.k-hire > span.dim',
  'rgb(122, 85, 48) div.k-word.k-sort > span.dim',
  'rgb(124, 28, 18) div.k-word.k-sort > button.on',
  'rgb(122, 85, 48) div > div.dim',
  'rgb(124, 28, 18) div.k-acts > button.act',
  'rgb(61, 90, 28) div.k-row > b.good',
  'rgb(61, 90, 28) small > em.good',
  'rgb(239, 143, 104) span > b.bad',
  'rgb(122, 85, 48) small > em',
  'rgb(122, 85, 48) div.k-whys > span.dim',
  'rgb(122, 85, 48) h2 > small.dim',
  'rgb(61, 90, 28) div.k-led > b.good']);
if (require.main === module) (async () => {
  const { open } = require(path.join(__dirname, '../../../khanates-vypusk/tools/cdp')), args = process.argv.slice(2), arg = k => (args.find(a => a.startsWith(k + '=')) || '').slice(k.length + 1), OUT = args.find(a => !a.includes('=')), only = arg('only'), W = +(arg('size') || 1600), H = { 1440: 900, 1600: 900, 1920: 1080, 2880: 1800 }[W], max = arg('max') === '' ? 1e9 : +arg('max');
  const B = await open({ w: W, h: H }), { ev, cdp, sleep } = B; await B.load(); await B.start('kar'); let S = 0, P = 0; const kinds = {};
  for (const [n, js] of SCREENS) { if (only && !n.startsWith(only)) continue;
    try { await ev(`closeModal();${UNDO};A.desel();${js};0`); } catch (e) { console.log(n.padEnd(13) + ' NOT HERE ' + String(e.message).slice(0, 90)); continue; } await sleep(400); fs.mkdirSync(OUT, { recursive: true }); await B.shot(path.join(OUT, n + '.jpg'), { jpg: 1 }); const L = await ev(TEXTS);
    // the same page with its letters taken away: what is left is what lies under them
    await ev(`{const s=document.createElement('style');s.id='bare';s.textContent='*{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;transition:none!important}';document.head.append(s)};0`); await sleep(120); const png = (await cdp('Page.captureScreenshot', { format: 'png' })).result.data; await ev(`document.getElementById('bare').remove();0`);
    const C = (await cdp('Runtime.evaluate', { expression: PALE(png, L), awaitPromise: true, returnByValue: true })).result.result.value || [];
    const small = L.filter(o => o.px < 13.95), pale = L.filter((o, i) => !o.off && C[i] < (o.px >= 24 ? 3 : 4.5) && !ACCEPTED.has(o.c + ' ' + o.el)); S += small.length; P += pale.length;
    for (const o of small) { const k = 'small ' + o.px + ' ' + o.el; (kinds[k] = kinds[k] || { n: 0, w: new Set(), t: o.t }).n++; kinds[k].w.add(n); } for (const o of pale) { const c = C[L.indexOf(o)], k = 'pale  ' + o.c + ' ' + o.el; (kinds[k] = kinds[k] || { n: 0, w: new Set(), t: c + ' ' + o.t }).n++; kinds[k].w.add(n); }
    console.log(`${n.padEnd(13)} texts ${String(L.length).padStart(4)}   small ${String(small.length).padStart(3)}   pale ${String(pale.length).padStart(3)}`); }
  if (OUT) { fs.mkdirSync(OUT, { recursive: true }); fs.writeFileSync(path.join(OUT, `read-${W}.txt`), Object.entries(kinds).sort((a, b) => b[1].n - a[1].n).map(([k, v]) => `${v.n} ${k} "${v.t}" [${[...v.w].join(',')}]`).join('\n')); }
  console.log(`UI READ TEST ${W}x${H}: small ${S}, pale ${P}` + (S + P <= max ? '' : ', more than ' + max)); await B.close(); process.exit(S + P <= max ? 0 : 1);
})().catch(e => { console.log('DRIVER ERROR', e); process.exit(2); });
