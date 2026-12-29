// Runs one expression in a fresh game and prints the result: node tools/eval.js "<js>" [fac] [shot.png]
const { open } = require('./cdp');
(async () => { const B = await open(); await B.load(); await B.start(process.argv[3] || 'shr'); try { console.log(JSON.stringify(await B.ev(process.argv[2]), null, 1)); } catch (e) { console.log(String(e)); } if (process.argv[4]) { await B.sleep(300); await B.shot(process.argv[4], { jpg: /jpg$/.test(process.argv[4]) }); } if (B.errs.length) console.log('ERRS', B.errs.slice(0, 4)); await B.close(); })();
