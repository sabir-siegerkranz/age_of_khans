// Shared plumbing for the tools: starts its own Chrome (separate profile, never the user's), talks to it over the DevTools Protocol.
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const ROOT = path.resolve(__dirname, '..'); // Every run has a Chrome of its own: two runs on one port would steer the same page. The port is one the system says is free, the profile lives as long as the run
// (reloading the page keeps its saves); KH_PORT and KH_PROFILE set from outside are obeyed.
const freePort = () => new Promise((ok, no) => { const s = require('net').createServer(); s.once('error', no); s.listen(0, '127.0.0.1', () => { const p = s.address().port; s.close(() => ok(p)); }); });
const CHROME = process.env.KH_CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function open(opts) {
  opts = opts || {}; const W = opts.w || 1440, H = opts.h || 900;
  let proc = null, list = null, PORT, PROFILE; // a loaded machine may fail to start Chrome in time: try again on another port before giving up
  for (let tries = 0; tries < 3 && !list; tries++) {
    PORT = +process.env.KH_PORT || await freePort(); PROFILE = process.env.KH_PROFILE || path.join(require('os').tmpdir(), 'kh-chrome-' + process.pid + '-' + PORT);
    proc = spawn(CHROME, ['--headless=new', '--remote-debugging-port=' + PORT, '--user-data-dir=' + PROFILE, '--window-size=' + W + ',' + H, '--no-first-run', '--no-default-browser-check', '--use-angle=metal', '--ignore-gpu-blocklist', '--enable-gpu', '--hide-scrollbars', '--mute-audio', 'about:blank'], { stdio: 'ignore' });
    for (let i = 0; i < 100 && !list; i++) { await sleep(250); try { list = await (await fetch('http://127.0.0.1:' + PORT + '/json')).json(); if (!list.find(t => t.type === 'page')) list = null; } catch (e) { } }
    if (!list) { try { proc.kill(); } catch (e) { } if (!process.env.KH_PROFILE) try { fs.rmSync(PROFILE, { recursive: true, force: true, maxRetries: 3 }); } catch (e) { } } }
  if (!list) throw new Error('Chrome did not start');
  const tgt = list.find(t => t.type === 'page'), ws = new WebSocket(tgt.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const pend = {}, errs = []; ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend[d.id]) { pend[d.id](d); delete pend[d.id]; } else if (d.method === 'Runtime.exceptionThrown') { const x = d.params.exceptionDetails; errs.push((x.exception && x.exception.description || x.text) + ' @' + (x.url || '').split('/').pop() + ':' + x.lineNumber + ':' + x.columnNumber + (x.stackTrace ? ' ' + x.stackTrace.callFrames.slice(0, 3).map(f => f.functionName + ':' + f.lineNumber).join('<') : '')); } };
  const cdp = (method, params) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params: params || {} })); });
  const ev = async expr => { const r = await cdp('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }); if (r.result.exceptionDetails) throw new Error('page: ' + (r.result.exceptionDetails.exception && r.result.exceptionDetails.exception.description || r.result.exceptionDetails.text)); return r.result.result.value; };
  const shot = async (file, o) => { o = o || {}; const r = await cdp('Page.captureScreenshot', Object.assign({ format: o.jpg ? 'jpeg' : 'png', quality: o.jpg ? 82 : undefined }, o.clip ? { clip: Object.assign({ scale: 1 }, o.clip) } : {})); fs.mkdirSync(path.dirname(file), { recursive: true }); fs.writeFileSync(file, Buffer.from(r.result.data, 'base64')); };
  const mouse = (type, x, y, o) => cdp('Input.dispatchMouseEvent', Object.assign({ type, x, y, button: 'none', buttons: 0, pointerType: 'mouse' }, o || {}));
  const click = async (x, y, button) => { button = button || 'left'; const b = button === 'right' ? 2 : 1; await mouse('mouseMoved', x, y); await mouse('mousePressed', x, y, { button, buttons: b, clickCount: 1 }); await sleep(40); await mouse('mouseReleased', x, y, { button, buttons: 0, clickCount: 1 }); await sleep(120); };
  const bye = () => { try { proc.kill(); } catch (e) { } }; process.once('exit', bye); process.once('SIGINT', () => { bye(); process.exit(1); }); process.once('SIGTERM', () => { bye(); process.exit(1); }); process.once('uncaughtException', e => { console.error(e); bye(); process.exit(1); }); // no Chrome is left behind, however the run ends
  await cdp('Page.enable'); await cdp('Runtime.enable');
  const load = async file => { await cdp('Page.navigate', { url: 'file://' + (file || path.resolve(ROOT, process.env.KH_FILE || 'Khanates.dev.html')) }); for (let i = 0; i < 80; i++) { await sleep(250); try { if (await ev('document.readyState') === 'complete' && await ev('typeof A') === 'object') break; } catch (e) { } } await sleep(400); };
  const close = async () => { try { await cdp('Browser.close'); } catch (e) { } for (let i = 0; i < 40 && proc.exitCode === null && proc.signalCode === null; i++) { if (i === 12) try { proc.kill(); } catch (e) { } await sleep(100); } if (!process.env.KH_PROFILE) try { fs.rmSync(PROFILE, { recursive: true, force: true, maxRetries: 8, retryDelay: 100 }); } catch (e) { } }; // the profile can be cleared away only after Chrome has let go of it
  // start a game straight away (the menu itself is covered by ui-test.js)
  const start = async fac => { await ev(`if(typeof FOG!=='undefined')FOG.off=${!process.env.KH_FOG};localStorage.clear(); pickF=${JSON.stringify(fac || 'shr')}; A.start(); closeModal(); 0`); await sleep(1500); };
  return { cdp, ev, shot, mouse, click, load, close, start, errs, sleep, W, H };
}
module.exports = { open, sleep, ROOT };
