// Выпуск 5: тихие сезоны, послы, свои сцены, обещанный доход. node tishina5.js <папка> <партий> <сезонов> <державы через запятую>
const fs=require('fs'),vm=require('vm'),[,,D,NG,NT,FS]=process.argv;const ctx={console,Date,Math,module:undefined,NG:+NG,NT:+NT,FS:FS.split(',')};vm.createContext(ctx);
const bot=fs.readFileSync(D+'/test.js','utf8').match(/;function bot\(\)\{.*?\}(?=globalThis\.T=)/s)[0];
vm.runInContext(['data','sim','move','turn','gov','muster','story','estates','culture','intrigue','flavor','az'].map(f=>fs.readFileSync(D+'/src/'+f+'.js','utf8')).join('\n')+bot+`
;{buildWorld();buildMoveGrid();let Q=0,N=0,L=0;
for(const me of FS){let q=0,n=0,long=0,asks={},first=[],all=[],other=0,alive_=0,bad=0,loan=[],gold=0,provs=0;
 for(let s=1;s<=NG;s++){newGame(me,1,s*7);let run=0,k=0,k20=0,ln=0;for(let i=0;i<NT&&!G.over&&alive(me);i++){bot();
   G.pend=[];G.reports=[];endTurn();n++;const quiet=!G.pend.length&&!G.reports.length&&!enemiesOf(me).some(e=>e!=='ind');if(quiet){q++;run++;long=Math.max(long,run);}else run=0;
   for(const p of G.pend){if(p.k==='envoy'||p.k==='asklend'){const w=p.what||'asklend';asks[w]=(asks[w]||0)+1;if(w==='loan'||w==='asklend')ln++;try{const a=typeof envoyAsk==='function'&&p.k==='envoy'&&envoyAsk(p);if(a){const o=a.opts[i%2&&!a.opts[0][3]?0:1];o[2]();}}catch(x){bad++;console.log(x.stack.slice(0,200));}}
    if(p.k==='fl'){const e=FLAVOR.find(x=>x.id===p.id);if(e.f&&e.f.length===1){if(e.f[0]!==me)other++;k++;if(i<20)k20++;}try{flavorChoose(p.id,i%e.o.length,p.n)}catch(x){bad++;console.log(e.id,x.message);}}}
   }first.push(k20);all.push(k);loan.push(ln);if(alive(me)){alive_++;gold+=F(me).gold;provs+=provsOf(me).length;}}
 Q+=q;N+=n;L=Math.max(L,long);console.log(me+' тихих '+q+'/'+n+' = '+(100*q/n).toFixed(0)+'% | полоса '+long+' | послы '+JSON.stringify(asks)+' | займов за партию '+loan.join(' ')+' | своих за 20 сезонов '+first.join(' ')+' | за партию '+all.join(' ')+' | чужих '+other+' | живы '+alive_+' | золото '+Math.round(gold/(alive_||1))+' земли '+(provs/(alive_||1)).toFixed(1)+' | сбоев '+bad);}
console.log('ИТОГО тихих '+(100*Q/N).toFixed(1)+'% из '+N+', полоса '+L);}`,ctx);
