// RUL-50: пять слов прогноза против настоящих боёв. node slova-boya.js <папка> [партий]. Войска из живых партий; в половине случаев силы уравнены, чтобы встретились средние слова
const fs=require('fs'),vm=require('vm'),[,,D,NG]=process.argv;const ctx={console,Date,Math,module:undefined,NG:+NG||4};vm.createContext(ctx);
vm.runInContext(['data','sim','move','turn','gov','muster','story','estates','culture','intrigue','flavor','az'].map(f=>fs.readFileSync(D+'/src/'+f+'.js','utf8')).join('\n')+`
;{buildWorld();buildMoveGrid();const T={},W=Math.random;let bad=0;const put=(k,w,n)=>{const c=T[k]=T[k]||[0,0];c[0]+=w;c[1]+=n;};
for(let s=1;s<=NG;s++){newGame(null,1,s*13);for(let i=0;i<160;i++){endTurn();G.pend=[];G.reports=[];if(i%4)continue;const all=Object.values(G.armies).filter(a=>a.f!=='ind'&&a.units.length);
 for(let k=0;k<4;k++){const a0=all[Math.floor(W()*all.length)];if(!a0)continue;const nb=neighborsOf(a0.f).filter(f=>f!=='ind'&&alive(f)&&!friendly(f,a0.f));if(!nb.length)continue;const e=nb[Math.floor(W()*nb.length)];
  const foes=all.filter(b=>b.f===e),ps=provsOf(e);let tgt;if(k%2&&foes.length)tgt={army:foes[Math.floor(W()*foes.length)].id};else if(ps.length)tgt={city:ps[Math.floor(W()*ps.length)]};else continue;
  const base=JSON.stringify(G);try{G.war[K(a0.f,e)]=G.turn;const a=G.armies[a0.id];if(k>1){const want=.05+W()*.9,n0=a.units.map(u=>u.men);let lo=.02,hi=3;for(let y=0;y<9;y++){const r=(lo+hi)/2;a.units.forEach((u,j)=>{u.men=Math.max(1,Math.round(n0[j]*r));});if(forecast(a,tgt).share>want)hi=r;else lo=r;}}
   const z=forecast(a,tgt);if(z.kind==='siege'||!z.men[1]){G=JSON.parse(base);continue;}const word=(z.blind?'не видим: ':'')+z.odds,mid=JSON.stringify(G);let w=0;
   for(let q=0;q<8;q++){G=JSON.parse(mid);G.seed=(q*7919+i*31+s*7+k)|0;const Z=marchSides(G.armies[a0.id],tgt,false),[A,B]=sidesOf(Z,a0.f);if(battle(A,B,Z.p,Z.o).win==='A')w++;}put(word,w,8);}catch(x){bad++;if(bad<4)console.log(x.stack.slice(0,300));}G=JSON.parse(base);}}}
for(const k of Object.keys(T).sort())console.log(k.padEnd(28),(100*T[k][0]/T[k][1]).toFixed(1)+'% побед из',T[k][1]/8,'прогнозов');console.log('сбоев',bad);}`,ctx);
