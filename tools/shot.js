// Screenshots of the interface: node tools/shot.js OUT.jpg "<js run in the page>" [fac=kar] [w=1366] [h=768] [menu=1 to stay in the main menu] [wait=600]
// Uses its own Chrome port and profile, so it can run beside the map agent's tools.
process.env.KH_PORT = process.env.KH_PORT || '9444'; process.env.KH_PROFILE = process.env.KH_PROFILE || require('path').join(require('os').tmpdir(), 'kh-ui-profile');
const { open } = require('./cdp');
const a = Object.fromEntries(process.argv.slice(4).map(x => { const i = x.indexOf('='); return i < 0 ? [x, ''] : [x.slice(0, i), x.slice(i + 1)]; }));
(async () => {
  const B = await open({ w: +a.w || 1366, h: +a.h || 768 }); await B.load();
  await B.cdp('Emulation.setDeviceMetricsOverride', { width: +a.w || 1366, height: +a.h || 768, deviceScaleFactor: 1, mobile: false });
  if (!a.menu) await B.start(a.fac || 'kar'); else await B.ev('localStorage.clear();showMenu();0');
  try { const r = await B.ev(process.argv[3] || '0'); if (r !== 0 && r != null) console.log(JSON.stringify(r)); } catch (e) { console.log(String(e)); }
  await B.sleep(+a.wait || 600); await B.shot(process.argv[2], { jpg: /jpg$/.test(process.argv[2]) });
  if (B.errs.length) console.log('ERRS', B.errs.slice(0, 4)); await B.close();
})();
