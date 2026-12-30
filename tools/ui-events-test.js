// Every event of the game goes through the queue of windows, as in play: it must open, show all its answers without scrolling, and each answer, pressed, must reach its own deed.
// The deeds themselves are not done here (that is node test.js words), only counted. node tools/ui-events-test.js [width height]
process.env.KH_PORT = process.env.KH_PORT || '9452'; process.env.KH_PROFILE = process.env.KH_PROFILE || require('path').join(require('os').tmpdir(), 'kh-ui-9452');
const { open } = require('./cdp'), W = +process.argv[2] || 1366, H = +process.argv[3] || 654;
const LOOK = `(() => {
  const out = [], n = { all: 0, tight: 0, tightest: 0, ans: 0, shut: 0 }, say = (v, b) => typeof v === 'function' ? v(b) : v, save = JSON.stringify(G); let done = '';
  const ask = p => { closeModal(); for (const k in anims) delete anims[k]; G.reports = []; G.over = null; G.pend = [p]; pump(); return document.querySelector('#mbody .k-event'); };
  const look = (id, p, l) => { let e; try { e = ask(p); } catch (x) { out.push(id + ': does not open, ' + x.message); return; }
    if (!e) { out.push(id + ': no window'); return; } n.all++; if (e.classList.contains('tightest')) n.tightest++; else if (e.classList.contains('tight')) n.tight++;
    let o = [...e.querySelectorAll('.opt')]; const b = o.length && o[o.length - 1].getBoundingClientRect().bottom, box = e.getBoundingClientRect().bottom;
    if (e.scrollHeight > e.clientHeight + 2 || b > Math.min(innerHeight, box + 1)) out.push(id + ': ' + o.length + ' answers, ' + Math.round(Math.max(e.scrollHeight - e.clientHeight, b - innerHeight)) + ' px do not fit');
    if (o.length < (l ? l.length : 1)) { out.push(id + ': ' + o.length + ' answers of ' + (l ? l.length : 1)); return; }
    for (let i = 0; i < (l ? l.length : 1); i++) { const was = l && l[i][2]; done = ''; if (l) l[i][2] = () => { done += i; };
      try { e = ask(p); o = [...e.querySelectorAll('.opt')]; if (o[i].disabled) { n.shut++; if (!o[i].querySelector('small .bad')) out.push(id + ' answer ' + (i + 1) + ': shut, and no reason is given'); }
        else { o[i].click(); n.ans++; if (l && was && done !== String(i)) out.push(id + ' answer ' + (i + 1) + ': pressed, its deed is ' + (done === '' ? 'not reached' : 'reached as ' + done)); if (document.querySelector('#mbody .k-event') === e && $('modal').style.display === 'flex') out.push(id + ' answer ' + (i + 1) + ': the window stays open'); }
      } catch (x) { out.push(id + ' answer ' + (i + 1) + ': ' + x.message); } if (l) l[i][2] = was; } };
  const back = () => { G = JSON.parse(save); F(G.player).gold = 5000; };
  for (const e of FLAVOR) { back(); look('flavour ' + e.id, { k: 'fl', id: e.id, t: say(e.t), x: say(e.x) }, e.o); }
  for (const e of EVENTS) { back(); G.year = e.y; G.season = e.s || 0; let b = null, t, x; try { b = e.pre ? e.pre() : null; if (e.do) e.do(); } catch (q) { } if (!alive(G.player)) back(); // the words are told after the event itself has come to pass
    try { t = say(e.t, b); x = say(e.x, b); } catch (q) { out.push('event ' + e.id + ': its words fail, ' + q.message); continue; } if (t) look('event ' + e.id, { k: e.ch ? 'ev' : 'news', id: e.id, t, x }, e.ch && e.ch.opts); }
  back(); closeModal(); return { n, out };
})()`;
(async () => {
  const B = await open({ w: W, h: H }); await B.cdp('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }); await B.load(); await B.start('kar'); await B.ev('closeModal();0'); await B.sleep(500);
  const r = await B.ev(LOOK); console.log(`${W}x${H}: ${r.n.all} events, set smaller ${r.n.tight}, smallest ${r.n.tightest}, answers pressed ${r.n.ans}, shut with a reason ${r.n.shut}, faults ${r.out.length}`); for (const x of r.out.slice(0, 30)) console.log('  FAULT ' + x);
  await B.close(); process.exit(r.out.length || B.errs.length ? 1 : 0);
})();
