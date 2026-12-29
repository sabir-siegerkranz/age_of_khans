// Rules of government checked without a browser: node tools/gov-test.js
const fs = require('fs'), vm = require('vm'), path = require('path'), dir = path.join(__dirname, '..');
const list = fs.readFileSync(path.join(dir, 'test.js'), 'utf8').match(/const src=\[([^\]]+)\]/)[1].match(/\w+/g), ctx = { console, Date, Math }; vm.createContext(ctx);
vm.runInContext(list.map(f => fs.readFileSync(path.join(dir, 'src', f + '.js'), 'utf8')).join('\n') + '\n;globalThis.run=s=>eval(s);', ctx);
const run = s => ctx.run(s); let bad = 0; const ok = (n, c, x) => { if (!c) bad++; console.log((c ? 'ok   ' : 'FAIL ') + n + (x != null ? ' — ' + x : '')); };
run('buildWorld();buildMoveGrid();0'); const fresh = f => run(`newGame('${f || 'kar'}',1,42);0`);
fresh();
// taxes: the four old rates sit exactly at their marks, and everything between runs one way
ok('old tax rates kept at the marks', run(`[25,50,75,100].map(t=>[taxAt(TAX_M,t),taxAt(TAX_O,t),taxAt(TAX_B,t)].join()).join(' ')`) === '0.7,8,6 1,0,0 1.3,-10,-8 1.6,-24,-18');
ok('more tax, less order at every step', run(`(()=>{for(let t=1;t<=100;t++)if(taxAt(TAX_M,t)<=taxAt(TAX_M,t-1)||taxAt(TAX_O,t)>=taxAt(TAX_O,t-1))return false;return true;})()`));
ok('a forecast leaves the game as it was', run(`(()=>{taxForecast('kar',50);const a=JSON.stringify(G);taxForecast('kar',90);return a===JSON.stringify(G);})()`));
// an old save
ok('old saves are carried over', run(`(()=>{const g=JSON.parse(JSON.stringify(G));delete g.taxv;delete g.bey;for(const f in g.fac){g.fac[f].tax=2;delete g.fac[f].rank;}migrate(g);migrate(g);return g.fac.kar.tax===75&&Array.isArray(g.bey)&&g.fac.kar.rank===1;})()`));
// the queue
ok('queue: paid one by one, built in order', run(`(()=>{const p=F('kar').cap,s=G.prov[p];F('kar').gold=5000;const q=provsOf('kar')[1],z=G.prov[q];z.b={};enqueue(q,'farm');const g1=F('kar').gold;enqueue(q,'faith');enqueue(q,'farm');if(F('kar').gold!==g1||z.qq.length!==2)return false;for(let i=0;i<40&&(z.q||z.qq&&z.qq.length);i++){if(z.q&&--z.q.t<=0){z.b[z.q.b]=(z.b[z.q.b]||0)+1;z.q=null;}queueNext(q);}return z.b.farm===2&&z.b.faith===1;})()`), run(`JSON.stringify(G.prov[provsOf('kar')[1]].b)`));
ok('queue never overfills the slots', run(`(()=>{const q=provsOf('kar')[2],z=G.prov[q];z.b={};z.q=null;z.qq=null;F('kar').gold=9000;for(const b in BUILD)enqueue(q,b);const n=new Set([...(z.qq||[]),z.q.b]).size;return n<=slots(q);})()`));
ok('a conquered town forgets the old queue', run(`(()=>{const q=provsOf('kar')[2],z=G.prov[q];z.o='gan';const n=queued(q).length;queueNext(q);z.o='kar';return n===0&&!z.qq;})()`));
// ranks
fresh(); ok('ranks at the start follow the size', run(`Object.keys(FACTIONS).filter(f=>f!=='ind'&&f!=='azd').every(f=>rankOf(f)===rankBySize(nProv(f)))`));
ok('no rank without earning it', run(`!canRaise('kar')&&!raiseRank('kar')&&rankOf('kar')===1`));
const grow = `for(let i=0,n=0;i<G.prov.length&&nProv('kar')<25;i++)for(const p of provsOf('kar'))for(const q of W.P[p].adj)if(nProv('kar')<25&&G.prov[q].o!=='rus')G.prov[q].o='kar';F('kar').gold=9000;F('kar').pres=300;G.prov[F('kar').cap].b.court=2;if(typeof estAll==='function'&&G.player)for(const k in estAll())estAll()[k].v=70;`;
run(grow + '0'); ok('a khan becomes a shah', run(`raiseRank('kar')&&rankOf('kar')===2&&titleOf('kar')==='Shah'&&/Shahdom/.test(fname('kar'))`), run(`fname('kar')`));
ok('a lost rank falls only after three years', run(`(()=>{const own=provsOf('kar').slice(8);for(const p of own)G.prov[p].o='ind';rankYear('kar');rankYear('kar');const a=rankOf('kar');rankYear('kar');const b=rankOf('kar');for(const p of own)G.prov[p].o='kar';return a===2&&b===1;})()`));
// beylerbeyliks
run(`F('kar').rank=2;0`); const B = run(`(()=>{const c=F('kar').cap,ps=provsOf('kar').filter(p=>p!==c);for(const a of ps){const s=[a];for(const x of s)for(const q of W.P[x].adj)if(s.length<4&&ps.includes(q)&&!s.includes(q))s.push(q);if(s.length===4){globalThis.BB=createBey('kar',s);return BB&&BB.id;}}})()`);
ok('a beylerbeylik is founded', !!B); ok('it lightens the divan', run(`adminLoad('kar')<nProv('kar')`), run(`adminLoad('kar').toFixed(1)+' of '+nProv('kar')`));
ok('the capital cannot be given away', run(`beyCheck('kar',[F('kar').cap,W.P[F('kar').cap].adj[0]])!==null`));
ok('money: collected = stolen + kept + sent', run(`(()=>{setBey(BB,mkChar('kar',{adm:6}),'app');const i=income('kar'),R=i.rows[BB.id];const m=(R.sent+R.kept)/(R.got-R.lost);return Math.abs(i.gross-i.base-(i.tax+i.res+i.trade-i.lost)*m)<1&&R.kept>0&&R.sent>R.kept;})()`));
ok('no theft where there is no middle level', run(`provsOf('kar').filter(p=>!inBey(p)).every(p=>provCor(p)===0)`));
ok('the son brings more theft each time', run(`(()=>{const o=G.chars[BB.gov];const c0=BB.cor;setBey(BB,beySon(BB,o),'son');const c1=BB.cor;setBey(BB,beySon(BB,o),'son');const c2=BB.cor;const t=beyCorTarget(BB);setBey(BB,mkChar('kar',{tr:[]}),'new');return c1>c0&&c2-c1>c1-c0&&BB.cor<.03&&beyCorTarget(BB)<t;})()`));
ok('long service feeds theft slowly, less than inheritance', run(`(()=>{const t=G.turn;const a=beyCorTarget(BB);BB.since=t-12;const b=beyCorTarget(BB);BB.since=t-60;const c=beyCorTarget(BB);BB.since=t-4000;const d=beyCorTarget(BB);BB.since=t;return a===b&&c>b&&d>=c&&d-b<=.121;})()`));
ok('his death asks the player who follows', run(`(()=>{const c=G.chars[BB.gov];G.pend=[];killChar(c,'died');beyTick();beyTick();return G.pend.filter(x=>x.k==='beysucc').length===1;})()`));
ok('he builds out of his own purse, not ours', run(`(()=>{setBey(BB,mkChar('kar',{}),'new');BB.fund=2000;const g=F('kar').gold;beyBuild(BB);return F('kar').gold===g&&BB.fund<2000&&BB.ps.some(p=>G.prov[p].q);})()`));
ok('dissolving returns the purse and the lands', run(`(()=>{const g=F('kar').gold,f=BB.fund,ps=BB.ps.slice();dissolveBey(BB.id);return Math.abs(F('kar').gold-g-f)<.01&&ps.every(p=>!inBey(p));})()`));
// governors
ok('the best governor is the best by the numbers', run(`(()=>{const p=provsOf('kar').find(x=>!G.prov[x].gov);for(let i=0;i<4;i++)mkChar('kar',{adm:2+i,tr:[]});const b=bestGovernor(p);return b&&charsOf('kar').filter(c=>c.role!=='ruler'&&!c.army&&c.gov==null&&!c.bey).every(c=>govGain(c,p).gold<=govGain(b,p).gold+4);})()`));
console.log(bad ? 'GOV TEST: ' + bad + ' FAILED' : 'GOV TEST CLEAN'); process.exit(bad ? 1 : 0);
