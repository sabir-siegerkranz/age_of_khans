const fs=require('fs'),vm=require('vm');
const src=['data','sim','move','turn','gov','muster','story','estates','culture','intrigue','flavor','az'].map(f=>fs.readFileSync(__dirname+'/src/'+f+'.js','utf8')).join('\n');
const ctx={console,Date,Math,module:undefined};vm.createContext(ctx);
vm.runInContext(src+`
;function bot(){const f=G.player;if(!alive(f))return;const en=enemiesOf(f),inc=income(f),fs=F(f);if(!fs.res){const av=availTech(f);if(av.length){fs.res=av[0];}}aiChars(f);aiBuild(f);aiBuild(f);aiRecruit(f,inc,true);aiArmies(f,en);}globalThis.T={buildMoveGrid,bot,buildWorld,newGame,endTurn,W,get G(){return G},FACTIONS,QUESTS,QUESTS_ALL,qCheck,nProv,alive,armiesOf,income,fStr,provsOf,EVENTS,evChoose,whyFaults,FLAVOR,flavorChoose,flavorOk,F,SEA,BSEA,LAKE,WASTE,MAP,score,vassalsOf,fname,UNITS,knowRate,pid,TECH,BUILD};`,ctx);
const T=ctx.T;let t0=Date.now();T.buildWorld();ctx.T.buildMoveGrid();console.log('world ms',Date.now()-t0,'provinces',T.W.P.length,'size',T.MAP.W,T.MAP.H);
const mode=process.argv[2]||'check';
let whyN=0,whyBad=0;const why=w=>{const b=T.whyFaults();whyN++;whyBad+=b.length;for(const x of b.slice(0,3))console.log('REASONS DO NOT ADD UP',w,x);}; // income, order and growth of every province against their lists of reasons
if(mode==='check'){
  const g=T.W.grid;let bad=0;
  for(const p of T.W.P){ if(!p.adj.length){console.log('ISOLATED',p.name);bad++;} if(p.cells<150)console.log('tiny',p.name,p.cells); }
  // connectivity
  const seen=new Set([0]),q=[0];while(q.length){const c=q.pop();for(const n of T.W.P[c].adj)if(!seen.has(n)){seen.add(n);q.push(n);}}
  console.log('connected',seen.size,'/',T.W.P.length); for(const p of T.W.P)if(!seen.has(p.id))console.log(' unreachable',p.name);
  const adjn=T.W.P.map(p=>p.adj.length);console.log('avg adj',(adjn.reduce((a,b)=>a+b)/adjn.length).toFixed(2),'max',Math.max(...adjn));
  T.newGame(null,1,42);
  for(const f in T.FACTIONS){const n=T.nProv(f);if(f!=='ind'&&f!=='azd'&&n<4)console.log('FEW',f,n);}
  for(const f in T.QUESTS){T.G.player=f;for(const q of T.QUESTS[f].concat(T.QUESTS_ALL)){try{T.qCheck(f,q[3]);}catch(e){console.log('QUEST ERR',f,q[0],e.message);}}}
  for(const f in T.FACTIONS){ if(f==='ind'||f==='azd')continue; const i=T.income(f); if(process.argv[3])console.log(f.padEnd(4),T.nProv(f),'net',i.net.toFixed(0),'gross',i.gross.toFixed(0),'up',i.up.toFixed(0),'know',T.knowRate(f).toFixed(1)); }
  // faction contiguity
  for(const f in T.FACTIONS){ if(f==='ind')continue; const ps=T.provsOf(f); if(!ps.length)continue; const s2=new Set([ps[0]]),qq=[ps[0]]; while(qq.length){const c=qq.pop();for(const n of T.W.P[c].adj)if(T.G.prov[n].o===f&&!s2.has(n)){s2.add(n);qq.push(n);}} if(s2.size!==ps.length)console.log('NONCONTIG',f,ps.filter(p=>!s2.has(p)).map(p=>T.W.P[p].name).join(',')); }
  for(const n of process.argv.slice(4)){const p=T.W.P[T.pid(n)];console.log(n,'adj:',p.adj.map(a=>T.W.P[a].name).join(', '));}
}else if(mode==='flav'){
  let n=0,bad=0;
  for(const f in T.FACTIONS){ if(f==='ind'||f==='azd'||f==='rus'||f==='ott')continue; T.newGame(f,1,11); if(!T.alive(f))continue; why(f+' at the start');for(let i=0;i<4;i++)T.endTurn();why(f+' after a year');
    for(const e of T.FLAVOR){ const F0=T.FACTIONS[f]; if(e.own){ if(T.W.byName[e.own]===undefined){console.log('NO PROVINCE',e.own);continue;} T.G.prov[T.W.byName[e.own]].o=f; } else if(e.f&&!e.f.includes(f))continue; if(e.cul&&!e.cul.includes(F0[3]))continue; if(e.rel&&!e.rel.includes(F0[2]))continue;
      let okY=null; const y0=T.G.year,s0=T.G.season; for(const yy of [y0,1758,1768,1780,1786,1797,1800,1811,1816,1824,1828,1829]){ for(const ss of [0,1]){ T.G.year=yy; T.G.season=ss; try{ if(!e.if||e.if()){okY=[yy,ss];break;} }catch(err){} } if(okY)break; } if(!okY){ T.G.year=y0; T.G.season=s0; globalThis.__skip=(globalThis.__skip||0)+1; continue; }
      for(let i=0;i<e.o.length;i++){ try{ if(e.if&&!e.if())continue; const x=typeof e.x==='function'?e.x():e.x; if(!x||/undefined|NaN/.test(x))throw new Error('bad text '+x); T.flavorChoose(e.id,i,e._n); n++; }catch(err){ bad++; console.log('FLAV ERR',f,e.id,i,err.message); } }  T.G.year=y0; T.G.season=s0; }
    T.G.year=1749; T.G.season=0; T.endTurn(); }
  console.log('reasons checked',whyN,'times, faults',whyBad);
  console.log('flavor options run',n,'errors',bad+whyBad,'events',T.FLAVOR.length,'never eligible (event×faction)',globalThis.__skip||0);
}else{
  const player=mode==='ai'?null:mode; const seed=+(process.argv[3]||7);
  T.newGame(player,1,seed); t0=Date.now();
  for(let i=0;i<328;i++){
    if(player&&process.argv[4]==='bot'){ctx.T.bot();} T.endTurn(); const G=T.G;
    for(const p of G.pend){ if(p.k==='fl'){ const e=T.FLAVOR.find(x=>x.id===p.id); globalThis.__fl=(globalThis.__fl||0)+1; T.flavorChoose(p.id,(seed+i)%e.o.length,p.n);} if(p.k==='ev'){ const e=T.EVENTS.find(x=>x.id===p.id); T.evChoose(p.id,(seed+i)%e.ch.opts.length);} }
    G.pend=[];G.reports=[]; if(G.over){console.log('OVER',G.over,G.year);break;}
    if(i%8===7)why(G.year);
    if(i%40===39||i===327){const al=Object.keys(G.fac).filter(f=>T.alive(f)&&f!=='ind');console.log(G.year,'alive',al.length,'armies',Object.keys(G.armies).length,'top:',al.map(f=>[f,T.nProv(f)]).sort((a,b)=>b[1]-a[1]).slice(0,9).map(x=>x.join(':')).join(' '));}
  }
  console.log('sim ms',Date.now()-t0); const G=T.G;
  if(player&&T.alive(player))console.log('player',T.nProv(player),'gold',T.F(player).gold|0,'score',T.score(player),'techs',Object.keys(T.F(player).tech).length,'quests',JSON.stringify(T.F(player).q));
  const al=Object.keys(G.fac).filter(f=>T.alive(f)&&f!=='ind');console.log(al.map(f=>f+':'+T.nProv(f)+(G.fac[f].over?'<'+G.fac[f].over:'')+' t'+Object.keys(G.fac[f].tech).length+' g'+(G.fac[f].gold|0)).join('  '));
  let nan=0;for(const s of G.prov){if(!isFinite(s.pop)||!isFinite(s.order))nan++;}for(const f in G.fac)if(!isFinite(G.fac[f].gold))nan++;console.log('reasons checked',whyN,'times, faults',whyBad);console.log('NaN count',nan+whyBad,'json size',JSON.stringify(G).length);
}
