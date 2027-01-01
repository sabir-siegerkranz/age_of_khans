// What of a frame costs the card most: node tools/paint.js [build]   (ALONE=1: a busy machine lies)
// A standing view at 2880 by 1800 from four heights. The card is made to finish each frame (one point is read back), so the whole time is seen and not our own steps alone.
// Then one thing at a time is left out: what the frame gains is what the thing costs.
const path = require('path'), { open } = require('./cdp');
(async () => {
  const B = await open({ w: 1440, h: 900 }); try {
    await B.cdp('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 2, mobile: false }); await B.load(process.argv[2] ? path.resolve(process.argv[2]) : undefined); await B.start('kar');
    await B.ev(`(() => { const C = W.P.find(P => P.name === 'Şuşa'); V.tx = C.x; V.tz = C.y; POST.fix = 1; const gl = GFX.r.getContext(), px = new Uint8Array(4);
      window.__one = () => { const t = performance.now(); draw(); gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); return performance.now() - t; };
      window.__mid = (n = 15) => { for (let i = 0; i < 3; i++) __one(); const a = []; for (let i = 0; i < n; i++) a.push(__one()); return a.sort((x, y) => x - y)[n >> 1]; }; return 0; })()`);
    for (const d of [300, 140, 60, 26]) {
      await B.ev(`V.dist = ${d}; reqDraw(); 0`); await B.sleep(4000);
      const r = await B.ev(`(() => { const out = [], full = __mid(25), S = GFX.sun, say = (n, ms, more) => out.push([n, ms, more || '']);
        const was = S.shadow.autoUpdate; S.shadow.autoUpdate = false; S.shadow.needsUpdate = false; say('drawing the shadows', full - __mid()); S.shadow.autoUpdate = was;
        S.castShadow = false; say('shadows, drawn and laid on', full - __mid()); S.castShadow = true; __mid(5);
        POST.on = false; say('all that is done to the finished picture', full - __mid()); POST.on = true;
        POST.fix = .75; __one(); say('three quarters of the points each way', full - __mid()); POST.fix = 1; __one();
        for (const o of GFX.scene.children.slice()) { if (!o.visible || o.isLight) continue; let tri = 0, n = 0; o.traverseVisible(m => { if (m.isMesh && m.geometry) { n++; const g = m.geometry; tri += (g.index ? g.index.count : g.attributes.position ? g.attributes.position.count : 0) / 3 * (m.isInstancedMesh ? m.count : 1); } }); if (!n) continue; const hid = []; o.traverse(m => { hid.push([m, m.layers.mask]); m.layers.mask = 0; }); const ms = full - __mid(7); for (const [m, k] of hid) m.layers.mask = k; const mt = o.material || (o.children[0] || {}).material || {}; say((o.name || mt.name || o.type) + ' #' + GFX.scene.children.indexOf(o), ms, n + ' things, ' + Math.round(tri / 1000) + ' k triangles'); }
        return { full, again: __mid(25), out }; })()`);
      console.log('height ' + d + ': a whole frame ' + r.full.toFixed(1) + ' ms, the same again at the end ' + r.again.toFixed(1) + ', load of the machine ' + require('os').loadavg()[0].toFixed(1));
      for (const [n, ms, more] of r.out.slice(0, 4).concat(r.out.slice(4).sort((a, b) => b[1] - a[1]).slice(0, 10))) console.log('  ' + ms.toFixed(1).padStart(6) + ' ms  ' + n + (more ? ' | ' + more : ''));
    }
    if (B.errs.length) console.log('ERRS', B.errs.slice(0, 3));
  } finally { await B.close(); }
})().catch(e => { console.error(String(e)); process.exit(1); });
