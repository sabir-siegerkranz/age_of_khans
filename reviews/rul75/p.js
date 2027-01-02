// node p.js root fromIdx toIdx; env TUNE = code run in the game context, SMART=1 a better bot
const fs=require('fs');const root=process.argv[2];
let t=fs.readFileSync(root+'/test.js','utf8');t=t.slice(0,t.indexOf('const mode=process.argv[2]')).replace(/__dirname/g,JSON.stringify(root));
const probe=String.raw`
function lp(f,seed,smart){
  newGame(f,1,seed);G.pend=G.pend||[];const T={s:0,q:0,c:0,idle:0,ps:0,died:0,a10:0,why:''};
  for(let i=0;i<328&&!G.flags.ended;i++){
    const live=alive(f)&&!T.died;
    if(G.year>=1758&&!T.a10){T.a10=Object.keys(G.fac).filter(x=>x!=='ind'&&alive(x)).length;T.p10=live?1:0;}
    if(live){bot();if(smart&&typeof hireAbroad==='function')for(const a of armiesOf(f))if(enemiesOf(f).some(e=>e!=='ind'))while(F(f).gold>hireCost(f)*3&&hireNow(a));}
    endTurn();
    if(live){T.s++;let k=0,ch=0;while((G.reports.length||G.pend.length)&&k++<60){const rep=G.reports.length,p=rep?G.reports.shift():G.pend.shift();if(p.k==='end')continue;WIN=null;if(rep)showReport(p);else showPend(p);if(!WIN)continue;
        const fl=[...WIN.h.matchAll(/<button class="opt flopt" ([^>]*)>/g)].filter(m=>!/disabled|A\.mb\(/.test(m[1])).map(m=>/onclick="([^"]*)"/.exec(m[1])[1]),n=fl.length+WIN.b.length;if(!n)continue;if(n>1)ch++;
        let j=(i+k+seed)%n;if(smart&&p.k==='envoy')j=n-1;const b=WIN;WIN=null;try{if(j<fl.length)eval(fl[j]);else{const g=b.b[j-fl.length][1];if(g)g();}}catch(e){T.why='ERR '+e.message;}}
      T.c+=ch;if(!ch)T.q++;if(alive(f)){const inc=income(f).net;T.ps++;if(F(f).gold>Math.max(600,inc*12))T.idle++;}
      if(!alive(f)||G.over==='lost'){T.died=G.year;}
    }
    G.pend=[];G.reports=[];G.over=null;
  }
  const L=Object.keys(G.fac).filter(x=>x!=='ind'&&alive(x));T.al=L.length;const top=L.filter(x=>!GREAT[x]).sort((a,b)=>nProv(b)-nProv(a))[0];T.top=top;T.topn=top?nProv(top):0;T.year=G.year;T.f=f;T.seed=seed;return T;
}`;
eval(t+'vm.runInContext(String.raw`'+probe+'`,ctx);reignsLoad();\n'+`
if(process.env.TUNE)vm.runInContext(process.env.TUNE,ctx);
const FS=['tal','kar','shk','geo','gan','qub','bak','eri','nax','shr'];
for(let i=+process.argv[3];i<+process.argv[4];i++){const f=FS[i%10],seed=i*13+5;console.log(JSON.stringify(JSON.parse(vm.runInContext('JSON.stringify(lp('+JSON.stringify(f)+','+seed+','+(+process.env.SMART||0)+'))',ctx))));}
`);
