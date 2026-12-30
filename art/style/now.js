// Снимки нынешних экранов игры и данные из них для макетов: node art/style/now.js (сначала sh build.sh)
const { open, sleep } = require('../../tools/cdp.js'), fs = require('fs'), path = require('path');
(async () => {
  const c = await open({ w: 1366, h: 768 }), D = path.join(__dirname, 'now'); await c.load(); await c.start('kar'); await sleep(4000);
  const cut = async (n, js) => { await c.ev(js + ';0'); await sleep(900); await c.shot(path.join(D, n + '.jpg'), { jpg: 1 }); };
  await cut('court', "A.court('men')");
  const d = await c.ev(`JSON.stringify(charsOf(G.player).map(c=>({id:c.id,n:c.n,role:c.role,heir:c.id===F(G.player).heir,fam:!!c.fam,age:age(c),cmd:cst(c,'cmd'),adm:cst(c,'adm'),cun:cst(c,'cun'),loy:Math.round(c.loy),post:duty(c)[0],face:Object.keys(POR).find(k=>POR[k]===portrait(c)),tr:c.tr.map(t=>TRAITS[t].n)})))`);
  fs.writeFileSync(path.join(D, 'people.json'), JSON.stringify(JSON.parse(d), null, 1));
  fs.writeFileSync(path.join(D, 'icons.json'), await c.ev('JSON.stringify(IC)'));
  fs.writeFileSync(path.join(D, 'flag.txt'), await c.ev('flagURL("kar").slice(0,60)'));
  const h = await c.ev('Object.keys(A).filter(k=>/realm|fin|prov/i.test(k)).join()'); console.log(h);
  await cut('realm-fin', "A.realm('fin')"); await cut('realm-prov', "A.realm('prov')");
  console.log(c.errs); await c.close();
})();
