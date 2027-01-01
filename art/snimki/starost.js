// ART-54: книга двора в 1748 и та же партия через 30 лет (годы сдвинуты, смертей нет): node art/snimki/starost.js ПАПКА kar  -> starost-kar-1748.jpg, starost-kar-1778.jpg и кто сменил лицо
const { open } = require('../../tools/cdp'); const dir = process.argv[2], f = process.argv[3] || 'kar';
(async () => { const B = await open({ w: 1600, h: 900 }); await B.load(process.env.KH_FILE && require('path').resolve(process.env.KH_FILE)); await B.start(f);
  const who = async () => JSON.parse(await B.ev(`JSON.stringify(charsOf(G.player).map(x=>{const m=pickFace(x);return{n:x.n,y:age(x),id:m&&m.id,a:m&&m.age}}))`));
  const book = async name => { const at = JSON.parse(await B.ev(`(()=>{const b=[...document.querySelectorAll('.k-rail button')].find(b=>(b.textContent.trim()||b.getAttribute('aria-label')||'').startsWith('Court')).getBoundingClientRect();return JSON.stringify([b.left+b.width/2,b.top+b.height/2])})()`)); await B.click(...at); await B.sleep(1500); await B.mouse('mouseMoved', 1300, 860); await B.sleep(300); await B.shot(dir + '/' + name, { jpg: 1 }); };
  await B.ev(`while(charsOf(G.player).length<10)mkChar(G.player,{});refresh();0`); const a = await who(); await book(`starost-${f}-1748.jpg`); await B.ev(`closeModal();0`); await B.sleep(600);
  await B.ev(`for(let i=0;i<30;i++){G.year++;for(let s=0;s<4;s++){G.turn++;charsOf(G.player).forEach(c=>pickFace(c))}}refresh();0`); const b = await who(); await book(`starost-${f}-1778.jpg`); const c = await who();
  b.forEach(x => { const w = a.find(q => q.n === x.n); console.log(x.n, x.y, (w ? w.id : '-') + ' -> ' + x.id, 'лицо ' + x.a); }); console.log('пока книга открыта, сменилось:', b.filter((x, i) => c[i].id !== x.id).length);
  if (B.errs.length) console.log('ERRS', B.errs.slice(0, 3)); await B.close(); })();
