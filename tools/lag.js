// Who makes the long frames while the map is drawn nearer: node tools/lag.js [build] [twice]
// From a height of 300 down to 26 and back over Şuşa at 2880 by 1800. Every frame longer than two beats of the screen (33.3 ms) is named with what was new in it: shaders put together, geometry and textures sent to the card, and the steps of a frame that took the longest.
// The same way is gone twice: what is slow only the first time is made for the first time, and can be made ready beforehand.
const path = require('path'), { open } = require('./cdp');
(async () => {
  const B = await open({ w: 1440, h: 900 }); try {
    await B.cdp('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 2, mobile: false }); await B.load(process.argv[2] ? path.resolve(process.argv[2]) : undefined); await B.start('kar');
    await B.ev(`(() => { const C = W.P.find(P => P.name === 'Şuşa'); V.tx = C.x; V.tz = C.y; V.dist = 300; reqDraw(); window.__T = {};
      const names = ['dayUpdate', 'fogUpdate', 'updateArmies', 'updateCities', 'lifeUpdate', 'caravanDraw', 'dustUpdate', 'clutterUpdate', 'treesUpdate', 'farLOD', 'houseLOD', 'housesCull', 'townsLOD', 'shadowLOD', 'postRender', 'drawOverlay']; window.__no = [];
      for (const n of names) try { const f = eval(n); eval(n + ' = function () { const t = performance.now(), r = f.apply(this, arguments); __T[n] = (__T[n] || 0) + performance.now() - t; return r; }'.replace('__T[n] = (__T[n]', '__T["' + n + '"] = (__T["' + n + '"]')); } catch (e) { __no.push(n); } return 0; })()`);
    await B.sleep(5000);
    for (const pass of [1, 2, 3, 4]) {
      // the third way has a quarter of the pixels: if the long frames go, the card is slow to paint; if they stay, it is the count of things or a busy machine. The fourth is the second again, so that a machine that grew busy is not taken for an answer
      await B.ev(`GFX.r.setPixelRatio(${pass === 3 ? 1 : 2}); { const p = GFX.r.getPixelRatio(); GFX.r.setSize(GFX.w, GFX.h, false); postResize(Math.round(GFX.w * p), Math.round(GFX.h * p)); } V.dist = 300; reqDraw(); 0`); await B.sleep(1500);
      const r = await B.ev(`new Promise(done => { const out = [], R = GFX.r, D0 = 300, D1 = 26, len = 5000; let a = performance.now(), s = a, p = R.info.programs.length, g = R.info.memory.geometries, x = R.info.memory.textures, d = V.dist; __T = {};
        const step = n => { const q = R.info.programs.length, G1 = R.info.memory.geometries, X = R.info.memory.textures; out.push({ ms: n - a, d, p: q - p, g: G1 - g, x: X - x, c: Object.values(__T).reduce((a, b) => a + b, 0), f: Object.entries(__T).sort((a, b) => b[1] - a[1]).slice(0, 3).map(e => e[0] + ' ' + e[1].toFixed(0)) }); a = n; p = q; g = G1; x = X; __T = {}; const t = (n - s) / len; if (t > 2) return done(out); const u = t < 1 ? t : 2 - t; d = V.dist = D0 * Math.pow(D1 / D0, u); reqDraw(); requestAnimationFrame(step); }; requestAnimationFrame(step); })`);
      const ms = r.map(q => q.ms).sort((a, b) => a - b), L = r.filter(q => q.ms > 34); console.log('pass ' + pass + (pass === 3 ? ', a quarter of the pixels' : '') + ', load of the machine ' + require('os').loadavg()[0].toFixed(1) + ': ' + r.length + ' frames, longer than two beats of the screen (33.3 ms) ' + L.length + ' (' + (L.length / r.length * 100).toFixed(0) + '%), one in twenty ' + ms[Math.floor(ms.length * .95)].toFixed(0) + ', longest ' + ms[ms.length - 1].toFixed(0) + '; with a new shader ' + L.filter(q => q.p > 0).length + ', with new geometry ' + L.filter(q => q.g > 0).length + ', with a new picture ' + L.filter(q => q.x > 0).length);
      for (const q of L.sort((a, b) => b.ms - a.ms).slice(0, 14)) console.log('  ' + q.ms.toFixed(0) + ' ms at ' + q.d.toFixed(0) + ', shaders ' + q.p + ', geometry ' + q.g + ', pictures ' + q.x + ', our own steps ' + q.c.toFixed(0) + ' ms: ' + q.f.join(', '));
    }
    console.log('not timed: ' + (await B.ev('__no.join(" ")') || 'none')); if (B.errs.length) console.log('ERRS', B.errs.slice(0, 3));
  } finally { await B.close(); }
})().catch(e => { console.error(String(e)); process.exit(1); });
