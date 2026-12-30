// Снимок карты без окон — фон под макеты: node art/style/now_map.js
const { open, sleep } = require('../../tools/cdp.js'); (async () => { const c = await open({ w: 1366, h: 768 }); await c.load(); await c.start('kar'); await sleep(6000); await c.ev('closeModal();0'); await sleep(800); await c.shot(__dirname + '/now/map.jpg', { jpg: 1 }); await c.close(); })();
