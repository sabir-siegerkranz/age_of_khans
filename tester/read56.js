// чтение F3 и писем: те же пустые поля и отметка care, что оставляет игра; 40 сезонов рядом с нетронутой партией
const fs=require('fs'),vm=require('vm');const R=process.argv[2];
const src=['data','sim','move','turn','gov','muster','story','estates','culture','intrigue','flavor','az'].map(f=>fs.readFileSync(R+'/src/'+f+'.js','utf8')).join('\n');
const ctx={console,Date,Math,module:undefined};vm.createContext(ctx);
const bot=fs.readFileSync(R+'/test.js','utf8').match(/;function bot\(\)\{.*?\}(?=globalThis\.T=)/s)[0];
vm.runInContext(src+'\n'+bot+`
;globalThis.go=(f,read)=>{const r=Math.random;const out=[];newGame(f,1,7);if(G.flags)delete G.flags.care;for(let i=0;i<40&&!G.over;i++){bot();
 if(read){gmap('guar');gmap('host');gmap('loans');gmap('emb');G.flags.care={t:G.turn,i:3,e:4};for(const o in G.fac)if(o!==f&&o!=='ind'&&alive(o))for(const t of['trade','ally','loan'])try{answer(t,f,o)}catch(e){}}
 endTurn();G.pend=[];G.reports=[];
 const q=JSON.parse(JSON.stringify(G));delete q.flags.care;for(const k of['guar','host','loans','emb'])if(q[k]&&!Object.keys(q[k]).length)delete q[k];delete q.at;out.push(JSON.stringify(q,Object.keys).length+JSON.stringify(Object.fromEntries(Object.keys(q).sort().map(k=>[k,q[k]]))));}
 return out;};
globalThis.struck=f=>{newGame(f,1,7);const c=F(f).cap,s=G.prov[c];s.b.faith=3;s.siege=null;delete s.q;s.qq=['faith'];s.qf=s.o;G.notes=[];queueNext(c);return G.notes.map(x=>x.m).join('|')+' // '+bName('faith',3,W.P[c].rel);};`,ctx);
vm.runInContext('buildWorld();typeof buildMoveGrid==="function"&&buildMoveGrid()',ctx);
for(const f of['kar','geo','bak']){const a=vm.runInContext(`go('${f}',0)`,ctx),b=vm.runInContext(`go('${f}',1)`,ctx),i=a.findIndex((x,j)=>x!==b[j]);console.log(f,a.length,'сезонов',i<0?'та же партия':'разошлись на '+i);}
for(const f of['kar','geo','kal'])console.log(f,vm.runInContext(`struck('${f}')`,ctx));
