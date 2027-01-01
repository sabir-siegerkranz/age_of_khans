// Книга двора в игре, как etalon/6-dvor.jpg: node art/snimki/dvor.js ПАПКА kar gan …  -> dvor-kar.jpg (1600x900) и чьи портреты в ней
const { open } = require('../../tools/cdp'); const dir = process.argv[2], L = process.argv.slice(3);
(async () => { const B = await open({ w: 1600, h: 900 });
  for (const f of L) { await B.load(); await B.start(f); await B.ev(`while(charsOf(G.player).length<10)mkChar(G.player,{});refresh();0`); const at = JSON.parse(await B.ev(`(()=>{const b=[...document.querySelectorAll('.k-rail button')].find(b=>(b.textContent.trim()||b.getAttribute('aria-label')||'').startsWith('Court')).getBoundingClientRect();return JSON.stringify([b.left+b.width/2,b.top+b.height/2])})()`)); await B.click(...at); await B.sleep(1500); await B.mouse('mouseMoved', 1300, 860); await B.sleep(300); await B.shot(dir + '/dvor-' + f + '.jpg', { jpg: 1 });
    console.log(f, await B.ev(`charsOf(G.player).map(x=>{const m=pickFace(x);return m&&(m.id||m)}).join(' ')`)); }
  if (B.errs.length) console.log('ERRS', B.errs.slice(0, 3)); await B.close(); })();
