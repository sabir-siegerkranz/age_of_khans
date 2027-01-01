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
// the loss of a town, told by the rules themselves: an open town of ours is taken, then two, then our men plunder a village
const LOST = `(() => {
  const out = [], save = JSON.stringify(G), me = G.player, ok = (n, v, t) => { if (!v) out.push(n + ': ' + t); }, text = () => document.querySelector('#mbody .k-event').innerText.replace(/[ \\n]+/g, ' ');
  const f = neighborsOf(me).find(f => f !== 'ind' && alive(f)); if (!atWar(me, f)) declareWar(me, f, { noCall: 1 }); G.pend = []; G.reports = []; G.notes = [];
  const open = provsOf(me).filter(p => !(G.prov[p].b.fort > 0) && p !== F(me).cap).slice(0, 2), big = [{ t: 'line', men: 4000, xp: 0 }, { t: 'line', men: 4000, xp: 0 }]; if (open.length < 2) return ['no two open towns'];
  for (const p of open) { battle({ f, armies: [], units: big.map(u => ({ ...u })), gen: null, men0: 8000, st: 0 }, mkSide(me, [], garrison(p)), p, {}); capture(p, f, 'stormed'); }
  const two = G.reports.slice(); gatherNotes(); G.reports = [two[0]]; G.pend = []; pump(); ok('one town', /The town is lost/.test(text()) && text().includes(theRealm(f)), text());
  closeModal(); G.reports = two.slice(); pump(); ok('two towns', /ours \\d[\\d,]*, theirs \\d,\\d{3}/.test(text()) && [...document.querySelectorAll('#mbody .k-trows b span')].every(e => e.getClientRects().length === 1), text());
  { const was = G.notes; G.notes = [{ m: 'We have lost ' + W.P[open[1]].name + ' to them! An army of ours stood with 400 men at ' + W.P[open[0]].name, c: 'bad', gone: [open[1]] }]; closeModal(); G.reports = [two[0]]; pump(); ok('a town that the news only names is not called lost by it', !/The town is lost/.test(text()), text()); G.notes = was; }
  closeModal(); G.prov[open[0]].o = me; G.reports = [two[0]]; pump(); ok('a town that is ours again is not called lost', !/The town is lost/.test(text()), text());
  closeModal(); G.notes = []; sackVillage(G.vill.findIndex((v, i) => !v.d && G.prov[W.vill[i].p].o === f), me); const m = G.notes[0]; ok('plunder', m && goodNews(m) && newsRank(m) === 2, JSON.stringify(m));
  const say = (n, re, how, l, saved = l.some(x => !x.when)) => { const t = dangerWords({ p: open[0], f, how, str: 10, need: 5, saved, help: l }).aid; ok('help, ' + n, re.test(t), t); }, a = armiesOf(me).find(a => a.gen), h = (str, when = 0) => ({ id: a && a.id, str, when }), was = a && a.dest; if (!a) out.push('no general');
  else { a.dest = null; { const w = (str) => dangerWords({ p: open[0], f, how: 'gates', str: 10, need: 5, saved: true, help: [h(str)] }).what; ok('help that is enough: the fall is only what would be', /^Hunger would open the gates/.test(w(13)), w(13)); ok('help that is not enough: the town falls', /^<b>.*falls/.test(w(3)), w(3)); ok('a near thing', /^Without help .*falls/.test(w(11)), w(11)); } say('one, 1.3 times stronger', /^[^.]* can come in time if you send him, and that is enough/, 'gates', [h(13)]); say('one, 1.1 times stronger', /but it will be a near thing/, 'gates', [h(11)]); say('two, each weaker, enough together', /and one more army of ours can come in time if you send them, and that is enough/, 'storm', [h(8), h(7)]); say('two, hardly enough together', /send them, but it will be a near thing/, 'storm', [h(6), h(5)]); say('two, weak even together', /send them, but that is not enough/, 'gates', [h(5), h(4)]); say('a strong and a weak', /^(?!.*one more).*send him, and that is enough/, 'storm', [h(13), h(3)]);
    say('two in an open town', /send them, and that is enough/, 'open', [h(4), h(4)]); say('not enough', /but that is not enough/, 'gates', [h(3)]); say('late', /would likely come too late/, 'gates', [h(12, 1)]); say('none', /^No army of ours can come in time/, 'gates', []); a.dest = { city: open[0] }; say('on the way', /is already on the way and will come in time,/, 'gates', [h(12)]); { const c = a.city; a.dest = null; a.city = open[0]; a.relief = 1; say('already at the town', /^[^.]* is there and will fight when the season ends, and that is enough/, 'gates', [h(13)]); a.city = c; delete a.relief; } a.dest = { city: open[1] }; say('on another way', /if you send him/, 'gates', [h(12)]); a.dest = was; }
  G = JSON.parse(save); closeModal(); return out;
})()`;
(async () => {
  const B = await open({ w: W, h: H }); await B.cdp('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }); await B.load(); await B.start('kar'); await B.ev('closeModal();0'); await B.sleep(500);
  const r = await B.ev(LOOK); console.log(`${W}x${H}: ${r.n.all} events, set smaller ${r.n.tight}, smallest ${r.n.tightest}, answers pressed ${r.n.ans}, shut with a reason ${r.n.shut}, faults ${r.out.length}`); const lost = await B.ev(LOST); console.log('the loss of a town: ' + (lost.length ? lost.length + ' faults' : 'clean')); r.out.push(...lost); for (const x of r.out.slice(0, 30)) console.log('  FAULT ' + x);
  await B.close(); process.exit(r.out.length || B.errs.length ? 1 : 0);
})();
