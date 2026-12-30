const fs=require('fs'),vm=require('vm');
const src=['data','sim','move','turn','gov','muster','story','estates','culture','intrigue','flavor','az'].map(f=>fs.readFileSync(__dirname+'/src/'+f+'.js','utf8')).join('\n');
const ctx={console,Date,Math,module:undefined};vm.createContext(ctx);
vm.runInContext(src+`
;function bot(){const f=G.player;if(!alive(f))return;const en=enemiesOf(f),inc=income(f),fs=F(f);if(!fs.res){const av=availTech(f);if(av.length){fs.res=av[0];}}aiChars(f);aiBuild(f);aiBuild(f);aiRecruit(f,inc,true);aiArmies(f,en);}globalThis.T={buildMoveGrid,bot,buildWorld,newGame,endTurn,W,get G(){return G},FACTIONS,QUESTS,QUESTS_ALL,qCheck,nProv,alive,armiesOf,income,fStr,provsOf,EVENTS,evChoose,whyFaults,FLAVOR,flavorChoose,flavorOk,F,SEA,BSEA,LAKE,WASTE,MAP,score,vassalsOf,fname,UNITS,knowRate,pid,TECH,BUILD};`,ctx);
// what an answer promises and what it does: node test.js words. Every answer of every scene is played from the middle of the scale; a caption that promises what does not happen, or is silent about what does, is a fault
function wordsProbe(){ // plays every answer of every scene and great event from a levelled state and writes down what has really changed
  const EK=['ulema','bazaar','crafts','nobles','others'],R2=v=>Math.round(v*100)/100;
  const level=()=>{const me=G.player,f=F(me);f.gold=5000;f.pres=200;f.res=null;f.know=100;f.tp={};if(!G.mods)G.mods=[];for(const p of provsOf(me))G.prov[p].order=50;for(const k of EK)estAll()[k].v=50;cultOf(me).v=50;for(const o in G.fac)if(o!==me&&o!=='ind')G.rel[K(me,o)]=0;if(!charsOf(me).some(c=>!c.fam&&c.role!=='ruler'))mkChar(me,{});for(const c of charsOf(me)){if(!c.fam&&c.role!=='ruler')c.loy=50;c.cmd=c.adm=c.cun=5;}};
  const snap=()=>{const me=G.player,f=F(me),s={num:{gold:f.gold,prestige:f.pres,knowledge:f.know,culture:cultOf(me).v},order:{},loy:{},rel:{},ch:{},war:{},over:f.over,king:f.ruler,mods:(G.mods||[]).length,units:armiesOf(me).reduce((n,a)=>n+a.units.length,0),cap:f.cap,pop:f.cap>=0?G.prov[f.cap].pop:0,over2:G.over||null};for(const k of EK)s.num[k]=estAll()[k].v;
    for(const p of provsOf(me))s.order[p]=G.prov[p].order;for(const c of charsOf(me)){s.ch[c.id]=[c.cmd,c.adm,c.cun,c.tr.slice(),c.role,c.loy];if(!c.fam&&c.role!=='ruler')s.loy[c.id]=c.loy;}for(const o in G.fac)if(o!==me&&o!=='ind'){s.rel[o]=rel(me,o);if(atWar(me,o))s.war[o]=1;}return s;};
  const diff=(a,b)=>{const d={num:{},mods:(G.mods||[]).slice(a.mods).map(m=>[m.k,m.v,m.until-G.turn]),rel:{},man:[],stat:[],war:{},id:0};for(const k in a.num){const v=R2(b.num[k]-a.num[k]);if(v)d.num[k]=v;}
    const o=[];for(const p in a.order)if(p in b.order&&+p!==a.cap)o.push(R2(b.order[p]-a.order[p]));const c=a.cap in b.order?R2(b.order[a.cap]-a.order[a.cap]):0;if(o.some(v=>v)){d.order=[...new Set(o)];if(c!==o[0])d.capital=c;}else if(c)d.capital=c;
    const l=[...new Set(Object.keys(a.loy).filter(i=>i in b.loy).map(i=>b.loy[i]-a.loy[i]))];if(l.some(v=>v))d.loyalty=l;for(const x in a.rel){const v=Math.round(b.rel[x]-a.rel[x]);if(v)(d.rel[v]=d.rel[v]||[]).push(x);}
    for(const i in b.ch)if(!a.ch[i]){const q=b.ch[i];d.man.push([q[0],q[1],q[2]]);}else for(const j of[0,1,2]){const v=b.ch[i][j]-a.ch[i][j];if(v)d.stat.push([['Command','Stewardship','Cunning'][j],v]);}for(const i in b.ch)if(a.ch[i]&&(a.ch[i][3].join()!==b.ch[i][3].join()||a.ch[i][4]!==b.ch[i][4]))d.life=1;for(const i in a.ch)if(!b.ch[i])d.life=1;
    for(const x in b.war)if(!a.war[x])d.war[x]=1748+((G.swar[K(G.player,x)]||0)>>2);for(const x in a.war)if(!b.war[x])d.peace=1;if(a.king!==b.king)d.crown=1;if(a.over!==b.over)d.over=[a.over,b.over];if(b.units!==a.units)d.units=b.units-a.units;if(a.cap>=0&&Math.abs(b.pop/a.pop-1)>.001)d.pop=Math.round((b.pop/a.pop-1)*100);const n=Object.keys(b.order).length-Object.keys(a.order).length;if(n)d.land=n;if(a.over2!==b.over2)d.end=b.over2;return d;};
  const prep={sufileave(){FV.trait(ruler(G.player),'mystic');},vidadi_vaqif(){mkChar(G.player,{n:'Molla Vaqif'});},lezgi_hire(){declareWar(G.player,Object.keys(G.fac).find(f=>f!==G.player&&f!=='ind'&&alive(f)&&!GREAT[f]),{noCall:1});},kalbali(){ruler('qaj').n='Agha Mohammad Khan';},fatali_union(){ruler('qub').n='Fətəli xan';let n=0;for(const p of provsOf('gan').concat(provsOf('shk')))if(p!==F('gan').cap&&p!==F('shk').cap&&n++<4)G.prov[p].o='qub';},tuti(){G.prov[pid('Derbent')].o='qub';}};
  const out=[],seen={},add=(id,i,f,l,t,a)=>out.push({id,i,f,l,t:String(typeof t==='function'?t():t),d:diff(a,snap())});
  for(const f in FACTIONS){if(f==='ind'||f==='azd')continue;newGame(f,1,11);if(!alive(f))continue;for(let i=0;i<4;i++)endTurn();if(!alive(f)||G.over||F(f).cap<0)continue;G.pend=[];const save=JSON.stringify(G),F0=FACTIONS[f],back=()=>{G=JSON.parse(save);G.pend=[];};
    if(f!=='rus'&&f!=='ott')for(const e of FLAVOR){if(seen[e.id])continue;back();if(e.own)G.prov[W.byName[e.own]].o=f;else if(e.f&&!e.f.includes(f))continue;if(e.cul&&!e.cul.includes(F0[3])||e.rel&&!e.rel.includes(F0[2]))continue;if(!FV.heir())F(f).heir=mkChar(f,{fam:1}).id;F(f).pres=200;if(prep[e.id])prep[e.id]();
      let ok=0;for(const y of[1749,1758,1768,1780,1786,1797,1800,1811,1816,1824,1828,1829]){for(const q of[0,1]){G.year=y;G.season=q;try{if(!e.if||e.if()){ok=1;break;}}catch(z){}}if(ok)break;}if(!ok)continue;seen[e.id]=1;const s2=JSON.stringify(G);
      for(let i=0;i<e.o.length;i++){G=JSON.parse(s2);level();if(typeof e.x==='function')e.x();const a=snap();flavorChoose(e.id,i,e._n);add(e.id,i,f,e.o[i][0],e.o[i][1],a);}}
    if(!GREAT[f])for(const e of CEV){if(seen['court '+e[0]])continue;const r=Object.keys(rolesOf(f)).find(r=>e[1]({role:r}));if(!r)continue;seen['court '+e[0]]=1;for(let i=0;i<e[4].length;i++){back();level();const x=mkProtege(f,r);cultOf(f).pro.push(x);const a=snap();e[4][i][2](x);add('court '+e[0],i,f,e[4][i][0],e[4][i][1],a);}}
    for(const e of EVENTS){if(!e.ch||seen[e.id])continue;back();G.turn=(e.y-1748)*4+(e.s||0);G.year=e.y;G.season=e.s||0;if(e.id==='abolish3'||e.id==='geoannex')F(f).over='rus';if((e.id==='ganja'||e.id==='kurekchay')&&f!=='geo')G.prov[pid('Tiflis')].o='rus';let ok=0;try{ok=(!e.if||e.if())&&e.ch.who();}catch(z){}if(!ok)continue;seen[e.id]=1;if(e.do)e.do();const s2=JSON.stringify(G);
      for(let i=0;i<e.ch.opts.length;i++){G=JSON.parse(s2);level();const a=snap();e.ch.opts[i][2]();const o=e.ch.opts[i];if(G.player){const b=G.over;G.over=null;try{add('age '+e.id,i,f,o[0],o[1],a);}finally{G.over=b;}if(b)out[out.length-1].d.end=b;}}}
  }
  for(const e of FLAVOR)if(!seen[e.id])out.push({id:e.id,miss:1});for(const e of CEV)if(!seen['court '+e[0]])out.push({id:e[0],miss:1});for(const e of EVENTS)if(e.ch&&!seen[e.id])out.push({id:e.id,miss:1});return out;
}
function wordsFaults(x){ // what the caption promises and the answer does not do, and the other way round
  let t=x.t.replace(/−/g,'-').replace(/(trait \w+) \([^)]*\)/g,'$1'),bad=[];const d=x.d,m=d.mods.slice(),has=(re,f)=>{t=t.replace(re,(...a)=>{const r=f(...a);return r===undefined?a[0]:' ';});};
  const yrs=(s,i)=>{const q=/for (\d+) years?/.exec(s.slice(i));return q?+q[1]*4:0;},mod=(k,v,n)=>{const i=m.findIndex(q=>q[0]===k&&Math.abs(q[1]-v)<1e-9&&(!n||q[2]===n));if(i<0)bad.push(`says ${k} ${v} for ${n/4} years`);else m.splice(i,1);};
  const T0=t,chance=/chance|decides it/.test(t),used={},num=(k,v)=>{used[k]=1;if(Math.round(d.num[k]||0)!==v)bad.push(`says ${k} ${v}, does ${d.num[k]||0}`);};
  for(const q of T0.matchAll(/([+-][\d.]+)% (tax|trade)/g))mod(q[2],+q[1]/100,yrs(T0,q.index));t=t.replace(/[+-][\d.]+% (tax|trade)/g,' ');
  for(const q of T0.matchAll(/([+-][\d.]+) knowledge a season/gi))mod('know',+q[1],yrs(T0,q.index));t=t.replace(/[+-][\d.]+ knowledge a season/gi,' ');
  for(const q of T0.matchAll(/(\d+)% (faster|slower)/g))mod('growth',+q[1]/100*(q[2]==='faster'?1:-1),yrs(T0,q.index));for(const q of T0.matchAll(/Growth halves/gi))mod('growth',-.5,yrs(T0,q.index));
  for(const q of T0.matchAll(/([+-]\d+) order(?! in the capital)[^;.]*? for \d+ years?/g))mod('order',+q[1],yrs(T0,q.index));t=t.replace(/[+-]\d+ order(?! in the capital)[^;.]*? for \d+ years?/g,' ');
  let cap=0,all=0;has(/([+-]\d+) order in the capital|order in the capital ([+-]\d+)/gi,(a,b,c)=>{cap=+(b||c);return 1;});has(/([+-]\d+) order( everywhere)?|order ([+-]\d+)( everywhere)?/gi,(a,b,c,e)=>{all=+(b||e);return 1;});
  if((d.order?d.order.join():'0')!==String(all))bad.push(`says order ${all} everywhere, does ${d.order||0}`);if((d.capital||0)!==cap)bad.push(`says order ${cap} in the capital, does ${d.capital||0}`);
  has(/([+-]?\d+) gold/g,(a,b)=>{num('gold',+b);return 1;});has(/([+-]\d+) prestige|prestige ([+-]\d+)/gi,(a,b,c)=>{num('prestige',+(b||c));return 1;});has(/([+-]\d+) knowledge/gi,(a,b)=>{num('knowledge',+b);return 1;});has(/culture ([+-]\d+)/gi,(a,b)=>{num('culture',+b);return 1;});
  for(const[k,re]of[['ulema',/(?:ulema|men of religion) ([+-]\d+)/gi],['bazaar',/(?:bazaar|merchants) ([+-]\d+)/gi],['crafts',/craftsmen ([+-]\d+)/gi],['nobles',/nobles ([+-]\d+)/gi],['others',/other faiths ([+-]\d+)/gi]])has(re,(a,b)=>{num(k,+b);return 1;});
  let ly=0;has(/(?:loyalty|courtiers) ([+-]\d+)/gi,(a,b)=>{ly=+b;return 1;});if((d.loyalty?d.loyalty.join():'0')!==String(ly)&&!d.crown&&!(d.man.length&&d.loyalty&&d.loyalty.includes(ly)))bad.push(`says loyalty ${ly}, does ${d.loyalty||0}`);
  has(/([+-]\d+) (Command|Stewardship|Cunning)/g,(a,b,c)=>{const i=d.stat.findIndex(s=>s[0]===c&&s[1]===+b);if(i<0)bad.push('says '+a);else d.stat.splice(i,1);return 1;});for(const s of d.stat)bad.push('silent: '+s.join(' '));
  has(/\(((?:Command|Stewardship|Cunning) \d[^)]*)\)/g,(a,b)=>{const q=d.man[0];if(!q){bad.push('says a man comes '+a);return 1;}for(const[i,k]of['Command','Stewardship','Cunning'].entries()){const n=new RegExp(k+' (\\d+)').exec(b);if(n&&+n[1]!==q[i])bad.push(`says ${k} ${n[1]}, he has ${q[i]}`);}return 1;});if(d.man.length&&!/service|joins|captain|courtier/.test(T0))bad.push('silent: a man comes');
  has(/(gains|loses) (\d+)%[^.;]*(?:population|people)/g,(a,b,c)=>{if(d.pop!==(b==='gains'?+c:-c))bad.push(`says ${a}, does ${d.pop||0}%`);used.pop=1;return 1;});if(d.pop&&!used.pop)bad.push(`silent: people of the capital ${d.pop}%`);
  const sworn=d.over||Object.keys(d.war).length;has(/([+-]\d+)(?= (?:relations )?with\b)/g,(a,b)=>{if(!d.rel[+b])bad.push(`says relations ${b}`);else used['r'+ +b]=1;return 1;});if(!sworn)for(const v in d.rel)if(!used['r'+v])bad.push(`silent: relations ${v} with ${d.rel[v].length>4?d.rel[v].length+' realms':d.rel[v]}`);
  for(const k in d.num)if(!used[k]&&!(chance&&k==='prestige'))bad.push(`silent: ${k} ${d.num[k]}`);for(const q of m)bad.push(`silent: ${q[0]} ${q[1]} for ${q[2]/4} years`);
  if(d.over&&!/vassal|protect|treaty/i.test(x.l+T0))bad.push('silent: vassalage '+d.over);if(!d.over&&/Become a|vassalage ends/i.test(T0))bad.push('says vassalage, nothing changes');
  const w=Object.keys(d.war);if(w.length&&!/\bwar\b|fight|vassal/i.test(T0))bad.push('silent: war with '+w);if(!w.length&&!/if he has one/.test(T0)&&/\bwar with\b|fight Russia/i.test(T0))bad.push('says war, there is none');const y=/until (?:the peace of )?(\d{4})/.exec(T0);if(y&&w.length&&!w.some(o=>d.war[o]===+y[1]))bad.push(`says until ${y[1]}, the war is bound until ${w.map(o=>d.war[o])}`);
  if(d.units&&!/warrior|battalion|murid|bands|garrison/i.test(T0))bad.push('silent: companies '+d.units);if(d.land&&!/over our border|cede|campaign|kingdom|leave|rule|ends/i.test(x.l+T0))bad.push('silent: provinces '+d.land);if(/Nothing (happens|is spent)/.test(T0)&&JSON.stringify(d)!==JSON.stringify({num:{},mods:[],rel:{},man:[],stat:[],war:{},id:0}))bad.push('says nothing happens');
  for(const q of t.matchAll(/[+-]\d+(?!\d*[-–])/g))bad.push('not understood: '+t.slice(Math.max(0,q.index-15),q.index+25).trim());if(/neighbour/.test(T0))for(const v in d.rel)if(d.rel[v].length>12)bad.push('says neighbours, touches '+d.rel[v].length+' realms');return [...new Set(bad)];
}
function words(){const out=JSON.parse(vm.runInContext('JSON.stringify(('+wordsProbe+')())',ctx));let bad=0,n=0;for(const x of out){if(x.miss){bad++;console.log('AN EVENT WAS NOT REACHED',x.id);continue;}n++;for(const b of wordsFaults(x)){bad++;console.log('THE CAPTION IS WRONG',x.id,'answer',x.i+1,'|',x.t,'|',b);}}console.log('captions checked',n,'faults',bad);return bad;}
function lookAll(){ // everything the interface may ask of a foreign land and its ruler; nothing here may change the game
  for(let p=0;p<G.prov.length;p++){incomeParts(p);orderWhy(p);growthWhy(p);orderTarget(p);popCap(p);govOf(p);if(G.prov[p].o!=='ind')growthInfo(p);}
  for(const f in G.fac)if(alive(f)&&f!=='ind'){income(f);fStr(f);for(const k in EST){estVal(f,k);estWhy(k,f);}for(const c of charsOf(f))loyWhy(c);presWhy(f);knowWhy(f);upkeepWhy(f);if(G.player&&f!==G.player)relWhy(f);estConsent(f);cultLvl(f);cultTarget(f);cultOrder(f);rankNeeds(f);overload(f);compactBonus(f);taxForecast(f,F(f).tax);if(G.player&&f!==G.player){attitude(f,G.player);attitude(G.player,f);}}
}
function looks(seed,player,n){ // the first season at which the two games part, or 0
  const same=v=>JSON.stringify(v,(k,x)=>x&&typeof x==='object'&&!Array.isArray(x)?Object.fromEntries(Object.keys(x).sort().map(y=>[y,x[y]])):x);
  const play=look=>vm.runInContext(`((look,lookAll)=>{const out=[];newGame(${player?`'${player}'`:'null'},1,${seed});for(let i=0;i<${n}&&!G.over;i++){if(look)lookAll();endTurn();G.pend=[];G.reports=[];if(look)lookAll();out.push(JSON.stringify(G));}return out;})`,ctx)(look,vm.runInContext('('+lookAll+')',ctx)).map(x=>require('crypto').createHash('md5').update(same(JSON.parse(x))).digest('hex'));
  const a=play(false),b=play(true);let at=0;for(let i=0;i<Math.max(a.length,b.length)&&!at;i++)if(a[i]!==b[i])at=i+1;
  console.log('looked at every land, seed',seed,'player',player||'-','seasons',a.length,at?'THE GAMES PART AT SEASON '+at:'same game');return at;
}
function oneGame(seed){
  newGame(null,1,seed); const S={},R={seed,alive:{},f:S,wars:0,dead:[]},of=f=>S[f]||(S[f]={n0:0,n:0,free:0,won:0,lost:0,given:0,peak:0,gold:0,tech:0,vas:0,over:null,inc:0,str0:0,years:0});
  for(const f in G.fac)if(f!=='ind'){const x=of(f);x.n0=nProv(f);x.str0=Math.round(fStr(f));}
  const c0=capture,t0=transfer,a0=annex,w0=declareWar,d0=destroyFaction;
  capture=function(p,by,how){const o=G.prov[p].o;const r=c0(p,by,how);if(G.prov[p].o===by&&o!==by){if(by!=='ind')of(by)[o==='ind'?'free':'won']++;if(o!=='ind')of(o).lost++;}return r;};
  transfer=function(n,to){const p=pid(n),o=G.prov[p].o;const r=t0(n,to);if(o!==to){if(to!=='ind')of(to).given++;if(o!=='ind')of(o).lost++;}return r;};
  annex=function(v,by,q){const n=nProv(v),ok=alive(v)&&alive(by);const r=a0(v,by,q);if(ok){of(by).given+=n;of(v).lost+=n;}return r;};
  declareWar=function(a,b,o){const k=K(a,b),h=G.war[k]!==undefined;const r=w0(a,b,o);if(!h&&G.war[k]!==undefined)R.wars++;return r;};
  destroyFaction=function(f,by){if(alive(f)&&f!=='ind')R.dead.push([f,G.year,by||null]);return d0(f,by);};
  try{for(let i=0;i<328;i++){endTurn();G.pend=[];G.reports=[];G.notes=[];if(G.season===0){const l=Object.keys(G.fac).filter(f=>alive(f)&&f!=='ind');if([1760,1780,1800,1815,1830].includes(G.year))R.alive[G.year]=l.length;for(const f of l){const x=of(f);x.years++;x.peak=Math.max(x.peak,nProv(f));}}}}
  finally{capture=c0;transfer=t0;annex=a0;declareWar=w0;destroyFaction=d0;}
  for(const f in S)if(alive(f)){const x=S[f];x.n=nProv(f);x.gold=Math.round(F(f).gold);x.tech=Object.keys(F(f).tech).length;x.vas=vassalsOf(f).length;x.over=F(f).over;x.inc=Math.round(income(f).net);}
  return R;
}
function sumTable(file){
  const g=fs.readFileSync(file,'utf8').split('\n').filter(l=>l.startsWith('GAME ')).map(l=>JSON.parse(l.slice(5))),N=g.length,av=l=>l.reduce((a,b)=>a+b,0)/Math.max(1,l.length),r=(v,d)=>v.toFixed(d==null?1:d); console.log('games',N,'seeds',g.map(x=>x.seed).join(' '));
  console.log('alive by year',[1760,1780,1800,1815,1830].map(y=>y+': '+r(av(g.map(x=>x.alive[y])))).join('  '),' wars a game',r(av(g.map(x=>x.wars)),0));
  const F=[...new Set(g.flatMap(x=>Object.keys(x.f)))].filter(f=>f!=='azd'),row=f=>{const x=g.map(q=>q.f[f]),k=n=>av(x.map(y=>y[n])),live=x.filter(y=>y.n>0),die=g.flatMap(q=>q.dead.filter(d=>d[0]===f)),by={};for(const d of die)by[d[2]||'?']=(by[d[2]||'?']||0)+1;const ov={};for(const y of live)if(y.over)ov[y.over]=(ov[y.over]||0)+1;return{f,s:live.length,n0:k('n0'),str:k('str0'),n:k('n'),min:Math.min(...x.map(y=>y.n)),max:Math.max(...x.map(y=>y.n)),free:k('free'),won:k('won'),given:k('given'),lost:k('lost'),gold:av(live.map(y=>y.gold)),inc:av(live.map(y=>y.inc)),tech:av(live.map(y=>y.tech)),first:g.filter(q=>Object.keys(q.f).filter(z=>z!=='rus'&&z!=='ott').sort((a,b)=>q.f[b].n-q.f[a].n)[0]===f).length,dy:av(die.map(d=>d[1])),by:Object.entries(by).sort((a,b)=>b[1]-a[1]).slice(0,2).map(e=>e.join(' ')).join(', '),ov:Object.entries(ov).map(e=>e.join(' ')).join(', ')};};
  console.log('| Realm | Alive | First | Start | 1830 | min–max | free land | taken | given by events | lost | gold | income | vassal of | falls about, to whom |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|');
  for(const x of F.map(row).sort((a,b)=>b.n-a.n))console.log('| '+[x.f,x.s+'/'+N,x.first||'',r(x.n0,0),r(x.n),x.min+'–'+x.max,r(x.free),r(x.won),r(x.given),r(x.lost),x.s?r(x.gold,0):'',x.s?r(x.inc,0):'',x.ov,x.s<N?r(x.dy,0)+': '+x.by:''].join(' | ')+' |');
}
// every story of the age and of the court is told in worlds where realms are gone or the men of the chronicles are dead: it may name only those who are there
function names(){const R=vm.runInContext('('+storyNames+')',ctx)();for(const l of R.out)console.log('FALSE NAME',l);console.log('stories told',R.told,'kept silent',R.silent,'names that are not there',R.bad);return R.bad;}
function storyNames(){
  // [who, how he is called in the texts, what his name is among the living]; the texts are read after the local spellings are put in
  const REALM=[['geo',/of Georgia|Georgia march|down into Georgia|Georgia abandoned|(King|Prince) Erekle|Kartli-Kakheti (places|under|its)|Tiflis and Petersburg/],['shk',/of (Sheki|Şəki)|Çələbi|Sheki (is|and)|Şəki (is|and|has)/],['urm',/of (Urmia|Urmiya)\b|Fath-Ali Khan Afshar|Fətəli xan Əfşar/],['jar',/Jar and Dag|Car and Dag/],['kab',/princes of Kabarda|claims Kabarda|Kabarda is declared/],['kai',/Utsmi|Kaitag|Qaytaq/],['gaz',/Gazikumukh|Qazıqumuq/],['ava',/khans? of Avaria|the Avars/],['ott',/Sultan|Porte|Ottomans|Pasha/],['rus',/Russians? (corps|regiment|crown|gifts|merchant|minister|forts|settlers)|Empress|Tsar\b|Tsitsianov|Yermolov|Paskevich/],['qaj',/Qajars?|Qacar|Agha Mohammad|Ağa Məhəmməd|Fath-Ali Shah|Abbas Mirz|Persia signs/],['znd',/Zands|Vakil|Karim Khan/],['ime',/King Solomon|of Imereti/],['eri',/Erivan (and|submit)|khan of (Erivan|İrəvan)|Flee to İrəvan/],['tal',/Abkhazia and Tal/],['abk',/Abkhazia and/],['kal',/Torghuts/]];
  const MEN=[['geo',/Teimuraz/,/Teimuraz/],['geo',/Erekle/,/Erekle/],['geo',/Giorgi XII/,/Giorgi XII/],['shk',/Hacı Çələbi|Haji Chalabi/,/Çələbi/],['shk',/Hüseyn xan|Huseyn Khan of/,/Hüseyn/],['shk',/Selim of|Səlim/,/Səlim/],['urm',/Fath-Ali Khan Afshar|Fətəli xan Əfşar/,/Fətəli xan Əf/],['qub',/Fatali Khan|Fətəli xan( of| Qub|'s| ha)/,/Fətəli xan Qub/],['qaj',/Muhammad Hasan Khan Qa|Məhəmmədhəsən/,/Muhammad Hasan/],['qaj',/Agha Mohammad|Ağa Məhəmməd/,/Agha Mohammad/],['znd',/Karim Khan|The Vakil is/,/Karim/],['ime',/King Solomon/,/Solomon/],['ava',/Umma/,/Umma/],['kar',/İbrahimxəlil|Ibrahim Khalil/,/İbrahimxəlil/],['kar',/Pənahəli|Panah Ali/,/Pənahəli/],['shr',/Mustafa of|Mustafa xan Ş/,/Mustafa xan Ş/],['gan',/Javad Khan|Cavad xan/,/Cavad xan/],['bak',/Huseyn Qoli Khan|Hüseynqulu/,/Hüseynqulu/],['kar',/Mehdi Qoli|Mehdiqulu/,/Mehdiqulu/],['kai',/Amir Hamza/,/Hamza/]];
  // what a story says of an alliance, a siege or an oath: [event, words, is it so]
  const SO=[['chalabi',/lead the khans|with the men of/,()=>vassalsOf('geo').some(f=>atWar(f,'shk'))],['chalabi',/Ganja, Karabakh|Gəncə, Qarabağ/,()=>['gan','kar','nax'].every(f=>atWar(f,'shk')&&friendly(f,'geo'))],['chalabi',/Jar and|Car and/,()=>!atWar('jar','shk')],['gavdushan',/Avaria|Avars/,()=>atWar('ava','qub')],['gavdushan',/Gazikumukh|Qazıqumuq/,()=>atWar('gaz','qub')],['gavdushan',/Kaitag|Qaytaq/,()=>atWar('kai','qub')],['fataliderbent',/Kaitag|Qaytaq/,()=>atWar('kai','der')],['partition',/Sheki|Şəki/,()=>atWar('shk','shr')],['mozdok',/has raised/,()=>owns('rus','Mozdok')],['vladikavkaz',/rises/,()=>owns('rus','Dzaudzhikau')],['tehran',/his capital/,()=>F('qaj').cap===pid('Tehran')],['agha',/Ganja submit|Gəncə submit|Erivan and Ganja|İrəvan and Gəncə/,()=>F('gan').over==='qaj'],['agha',/shuts the gates/,()=>owns('kar','Shusha')&&atWar('kar','qaj')],['zubov',/khans of Quba|Quba.* handed over/,()=>F('qub').over==='rus'],['rtw1',/join (King )?/,()=>alive('geo')&&atWar('geo','ott')],['karim',/remnant swept away|remnant is swept/,()=>!alive('afs')],['kurekchay',/Karabakh swears|oath of.*Qarabağ/,()=>F('kar').over==='rus'],['baku1806',/take Derbent, Quba|take Dərbənd, Quba/,()=>['der','qub','bak'].every(f=>atWar(f,'rus'))],['abolish1',/abolished|Abolished/,()=>!alive('shk')],['abolish3',/A Letter/,()=>alive(G.player)&&F(G.player).over==='rus'],['west1810',/Imereti is annexed|is driven/,()=>!alive('ime')],['turkmenchay',/Tabriz in Russian/,()=>owns('rus','Tabriz')],['turkmenchay',/pass(es)? to Russia/,()=>!alive('eri')||!alive('nax')],['rpw2',/(Ganja|Gəncə), (Shirvan|Şirvan), (Talysh|Talış) and/,()=>['gan','shr','tal','shk'].every(f=>alive(f)&&F(f).over==='qaj')],['fatali_union',/Dərbənd, Bakı, Salyan/,()=>['Derbent','Baku','Salyan'].every(n=>owner(n)==='qub'||F(owner(n)).over==='qub')]];
  // places and pasts, not realms: Persia gives up claims to Georgia whoever sits there; the Porte and the Tsar are spoken of from afar
  const PAST={eri_cath:['rus'],shusha97:['qaj'],karimdies:['znd'],zandfall:['znd'],karim:['qaj','znd'],tab_walls:[],comet:['rus']};
  const names=Object.keys(FACTIONS).filter(f=>f!=='ind'&&f!=='azd'&&f!=='rus'),out=[],seen={};let told=0,silent=0,bad=0,sd=7;const dice=n=>{sd=(sd*1103515245+12345)%2147483648;return Math.floor(sd/65536)%n;};
  const worlds=[];for(const f of names)worlds.push([[f],0]);for(let i=0;i<40;i++)worlds.push([names.filter(()=>dice(100)<35),i%2]);worlds.push([[],1],[[],0]);
  const players=[null,'kar','geo','qaj','qub','tal','shk','bak','ime','nax','kal','jar','sha','abk','znd','gan'];
  const living=f=>charsOf(f).map(c=>c.n).join('|');
  const judge=(id,x,was,men)=>{const say=(why)=>{bad++;const k=id+': '+why;if(!seen[k]){seen[k]=1;out.push(k+' — '+x.slice(0,150));}};
    if(!x||/undefined|NaN|null|\.\.|  | ,/.test(x))say('broken text');
    for(const [f,rx] of REALM)if(rx.test(x)&&!was[f]&&!(PAST[id]||[]).includes(f))say(f+' is gone');
    for(const [f,rx,n] of MEN)if(rx.test(x)&&f!==G.player&&!n.test(men[f]+'|'+living(f)))say('no such man in '+f);
    for(const [e,rx,so] of SO)if(e===id&&rx.test(x)&&!so())say('it is not so: '+rx);};
  let wi=0;for(const [dead,late] of worlds){
    let pl=players[wi++%players.length];if(pl&&dead.includes(pl))pl=null; newGame(pl,1,wi);
    for(const f of dead){if(!alive(f)||f===pl)continue;const to=pick(Object.keys(FACTIONS).filter(o=>o!==f&&o!=='ind'&&o!=='azd'&&!dead.includes(o)));annex(f,to,true);}
    if(late)for(const id in G.chars){const c=G.chars[id];if(c.f!==pl)c.n='Another Man';}
    if(wi%3===0&&alive('kar')&&alive('shk'))setVassal('kar','shk');if(wi%4===0&&alive('jar')&&alive('shk'))declareWar('jar','shk',{noCall:1});
    G.pend=[];const base=JSON.stringify(G);
    for(const e of EVENTS){G=JSON.parse(base);G.turn=yt(e.y,e.s||0);G.year=e.y;G.season=e.s||0;for(const o of EVENTS)G.ev[o.id]=1;delete G.ev[e.id];if(e.id==='paul'){G.flags.zubov=1;}
      if(!late&&(e.y>1748))for(const s of CHAR_SCRIPT)if(s[0]<=e.y&&s[8]==='heir'&&alive(s[1])&&s[1]!==G.player){const c=mkChar(s[1],{n:s[2],born:s[3],cmd:s[4],adm:s[5],cun:s[6],tr:s[7],fam:true});F(s[1]).ruler=c.id;c.role='ruler';}
      const was={},men={};for(const f in G.fac){was[f]=alive(f);men[f]=living(f);} G.pend=[];G.log=[];if(e.if&&!e.if())continue;runEvents();
      const q=G.pend.filter(p=>p.k==='ev'&&p.id===e.id).map(p=>p.t+' — '+p.x).concat(G.log.filter(l=>l.c==='hist'&&/ — /.test(l.m)).map(l=>l.m)); if(!q.length){if(e.t)silent++;continue;} for(const x of q){told++;judge(e.id,x,was,men);} }
    G=JSON.parse(base);if(!pl||!alive(pl))continue; const was={},men={};for(const f in G.fac){was[f]=alive(f);men[f]=living(f);}
    for(const e of FLAVOR)for(const y of [1750,1767,1785,1796,1801,1808,1816,1828]){G.year=y;if(!flavorOk(e))continue;const x=e.t+' — '+(typeof e.x==='function'?e.x():e.x)+' '+(/^(kalbali|besiki)$/.test(e.id)?e.o.map(o=>o[0]).join(' '):'');told++;judge(e.id,x,was,men);}
  }
  return {out,told,silent,bad};
}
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
}else if(mode==='table'){ // games without a player, one line of facts for each: node test.js table 1 20 — who lives to 1830, who grows and by what means; append the lines of several runs to one file and sum them up with: node test.js table sum FILE
  if(process.argv[3]==='sum')sumTable(process.argv[4]); else for(let sd=+process.argv[3]||1;sd<=(+process.argv[4]||sd);sd++)console.log('GAME '+JSON.stringify(vm.runInContext('('+oneGame+')',ctx)(sd)));
}else if(mode==='look')process.exitCode=looks(+process.argv[3]||5,process.argv[4]||null,+process.argv[5]||328)?1:0; // a game in which every land is looked at each season is the same game: node test.js look 5 [realm] [seasons]
else if(mode==='names')names();
else if(mode==='words')process.exitCode=words()?1:0;
else if(mode==='flav'){
  const nb=names()+words()+(looks(5,null,12)?1:0)+(looks(4,'geo',12)?1:0);
  let n=0,bad=0;
  for(const f in T.FACTIONS){ if(f==='ind'||f==='azd'||f==='rus'||f==='ott')continue; T.newGame(f,1,11); if(!T.alive(f))continue; why(f+' at the start');for(let i=0;i<4;i++)T.endTurn();why(f+' after a year');
    for(const e of T.FLAVOR){ const F0=T.FACTIONS[f]; if(e.own){ if(T.W.byName[e.own]===undefined){console.log('NO PROVINCE',e.own);continue;} T.G.prov[T.W.byName[e.own]].o=f; } else if(e.f&&!e.f.includes(f))continue; if(e.cul&&!e.cul.includes(F0[3]))continue; if(e.rel&&!e.rel.includes(F0[2]))continue;
      let okY=null; const y0=T.G.year,s0=T.G.season; for(const yy of [y0,1758,1768,1780,1786,1797,1800,1811,1816,1824,1828,1829]){ for(const ss of [0,1]){ T.G.year=yy; T.G.season=ss; try{ if(!e.if||e.if()){okY=[yy,ss];break;} }catch(err){} } if(okY)break; } if(!okY){ T.G.year=y0; T.G.season=s0; globalThis.__skip=(globalThis.__skip||0)+1; continue; }
      for(let i=0;i<e.o.length;i++){ try{ if(e.if&&!e.if())continue; const x=typeof e.x==='function'?e.x():e.x; if(!x||/undefined|NaN/.test(x))throw new Error('bad text '+x); T.flavorChoose(e.id,i,e._n); for(const o in T.G.relW||{})if(T.G.relW[o][e.t])throw new Error('a choice moves relations and does not say why: '+o); n++; }catch(err){ bad++; console.log('FLAV ERR',f,e.id,i,err.message); } }  T.G.year=y0; T.G.season=s0; }
    T.G.year=1749; T.G.season=0; T.endTurn(); }
  console.log('reasons checked',whyN,'times, faults',whyBad);
  console.log('flavor options run',n,'errors',bad+whyBad+nb,'events',T.FLAVOR.length,'never eligible (event×faction)',globalThis.__skip||0);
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
