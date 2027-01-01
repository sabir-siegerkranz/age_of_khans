// the map drawn nearer and farther for ten seconds: which functions Chrome refuses or gives up, and who takes the time
const { open } = require(process.env.KH_DIR + '/tools/cdp'), fs = require('fs');
(async () => { const B = await open({ w: 1600, h: 900 }); try { await B.load(); await B.start('kar'); await B.sleep(4000); await B.cdp('Profiler.enable'); await B.cdp('Profiler.start');
  await B.ev(`window.__f=[];(()=>{let a=performance.now();const s=a;const t=n=>{__f.push(n-a);a=n;if(n-s<11000)requestAnimationFrame(t)};requestAnimationFrame(t)})();0`);
  for (let i = 0; i < 100; i++) { await B.cdp('Input.dispatchMouseEvent', { type: 'mouseWheel', x: 800, y: 450, deltaX: 0, deltaY: (i / 25 | 0) % 2 ? 90 : -90 }); await B.sleep(90); }
  const p = (await B.cdp('Profiler.stop')).result.profile, N = new Map(p.nodes.map(n => [n.id, n])), T = {}; p.samples.forEach((s, i) => { const c = N.get(s).callFrame, k = c.functionName + ':' + (c.lineNumber + 1); T[k] = (T[k] || 0) + p.timeDeltas[i] / 1000; });
  const f = JSON.parse(await B.ev('JSON.stringify(__f)')); console.log('frames', f.length, 'over 33 ms', f.filter(x => x > 33).length, 'longest', Math.round(Math.max(...f))); const D = {}; for (const n of p.nodes) if (n.deoptReason) D[n.callFrame.functionName + ': ' + n.deoptReason] = 1;
  console.log('refused or given up:', Object.keys(D).join(' | ') || 'none'); console.log(Object.entries(T).sort((a, b) => b[1] - a[1]).slice(0, 18).map(x => Math.round(x[1]) + ' ms ' + x[0]).join('\n')); } finally { await B.close(); } })().catch(e => { console.log(String(e)); process.exit(1); });
