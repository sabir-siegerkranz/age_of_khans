// Every event of the game opened one after another: all its answers must be in sight without scrolling. node tools/ui-events-test.js [width height]
process.env.KH_PORT = process.env.KH_PORT || '9452'; process.env.KH_PROFILE = process.env.KH_PROFILE || require('path').join(require('os').tmpdir(), 'kh-ui-9452');
const { open } = require('./cdp'), W = +process.argv[2] || 1366, H = +process.argv[3] || 654;
const LOOK = `(() => {
  const out = [], n = { all: 0, tight: 0, tightest: 0 }, say = (v, b) => typeof v === 'function' ? v(b) : v;
  const look = (id, p) => { try { closeModal(); showPend(p); } catch (e) { out.push(id + ': does not open, ' + e.message); return; }
    const e = document.querySelector('#mbody .k-event'); if (!e) { out.push(id + ': no window'); return; } n.all++; if (e.classList.contains('tightest')) n.tightest++; else if (e.classList.contains('tight')) n.tight++;
    const l = [...e.querySelectorAll('.opt')], b = l.length && l[l.length - 1].getBoundingClientRect().bottom, box = e.getBoundingClientRect().bottom;
    if (e.scrollHeight > e.clientHeight + 2 || b > Math.min(innerHeight, box + 1)) out.push(id + ': ' + l.length + ' answers, ' + Math.round(Math.max(e.scrollHeight - e.clientHeight, b - innerHeight)) + ' px do not fit'); };
  for (const e of FLAVOR) look('flavour ' + e.id, { k: 'fl', id: e.id, t: say(e.t), x: say(e.x) });
  for (const e of EVENTS) { let b = {}; try { b = e.pre ? e.pre() : {}; } catch (x) { } let t, x; try { t = say(e.t, b); x = say(e.x, b); } catch (q) { out.push('event ' + e.id + ': its words fail, ' + q.message); continue; } look('event ' + e.id, e.ch ? { k: 'ev', id: e.id, t, x } : { k: 'news', id: e.id, t, x }); }
  closeModal(); return { n, out };
})()`;
(async () => {
  const B = await open({ w: W, h: H }); await B.cdp('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }); await B.load(); await B.start('kar'); await B.ev('closeModal();0'); await B.sleep(500);
  const r = await B.ev(LOOK); console.log(`${W}x${H}: ${r.n.all} events, set smaller ${r.n.tight}, smallest ${r.n.tightest}, faults ${r.out.length}`); for (const x of r.out.slice(0, 30)) console.log('  FAULT ' + x);
  await B.close(); process.exit(r.out.length || B.errs.length ? 1 : 0);
})();
