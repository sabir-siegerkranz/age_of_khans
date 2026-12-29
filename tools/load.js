// T4: how long the game takes to open, and where the time goes. node tools/load.js [file]
const { open } = require('./cdp');
(async () => { const B = await open(); try {
  await B.cdp('Page.addScriptToEvaluateOnNewDocument', { source: `window.__t={};window.__w=()=>{for(const f of ['buildWorld','buildMoveGrid','buildHeights','groundCanvas','grainCanvas','buildTerrain','buildProps','initCities','refreshCities','lifeGeos','gfxInit','paintPolitics','initMap']){const g=window[f];if(typeof g!=='function'||g.__w)continue;const h=function(){const t=performance.now();try{return g.apply(this,arguments);}finally{window.__t[f]=(window.__t[f]||0)+performance.now()-t;}};h.__w=1;window[f]=h;}};document.addEventListener('readystatechange',()=>window.__w());` });
  await B.load(); const n = JSON.parse(await B.ev('JSON.stringify(performance.getEntriesByType("navigation")[0])')); await B.start('shr'); await B.sleep(1500);
  await B.cdp('HeapProfiler.collectGarbage'); await B.sleep(500);
  const r = await B.ev('(()=>{const o={};for(const k in window.__t)o[k]=Math.round(window.__t[k]);o.heapMB=Math.round((performance.memory||{}).usedJSHeapSize/1048576);return o})()');
  const total = Math.round(n.domComplete + (r.buildWorld || 0) + (r.initMap || 0)), bad = total > 6000 || r.heapMB > 900; // initMap holds the relief, terrain, props and towns inside it
  console.log('page ' + Math.round(n.domComplete) + ' ms; ' + JSON.stringify(r)); console.log((bad ? 'LOAD OVER' : 'LOAD OK') + ': page and world ' + total + ' ms (limit 6000), memory kept ' + r.heapMB + ' MB (limit 900)'); if (bad) process.exitCode = 1; } catch (e) { console.log(String(e)); process.exitCode = 1; } await B.close(); })();
