// Снимки страниц и svg в одном Chrome: node art/style/shoot.js вход,выход,ширина,высота[,масштаб] ... ; JS=... выполнится на странице до снимка
const { open, sleep } = require('../../tools/cdp.js'), path = require('path');
(async () => { const c = await open({ w: 1366, h: 768 });
  for (const j of process.argv.slice(2)) { const [i, o, w, h, k] = j.split(','); await c.cdp('Emulation.setDeviceMetricsOverride', { width: +w, height: +h, deviceScaleFactor: +(k || 1), mobile: false });
    await c.cdp('Page.navigate', { url: 'file://' + path.resolve(i.split('?')[0]) + (i.includes('?') ? '?' + i.split('?')[1] : '') }); await sleep(600); for (let n = 0; n < 60 && !await c.ev('document.readyState==="complete"'); n++) await sleep(250); try { await c.ev('document.fonts.ready.then(()=>1)'); } catch (e) { }
    if (process.env.JS) await c.ev(process.env.JS + ';0'); await sleep(300); await c.shot(path.resolve(o), { jpg: /jpg$/.test(o) }); }
  if (c.errs.length) console.log(c.errs); await c.close(); })();
