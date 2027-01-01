// MAP-50, ворота «Игра», без Chrome: из папки с кодом игры  node <khanates-team>/tester/goroda.js
// Пути всех войск между городами через одного и двух соседей: заходит ли нарисованный марш внутрь стен чужого города, в воду, сходятся ли начало и конец, намного ли длиннее путь.
const RUN = require(require('path').join(process.cwd(), 'tools/world'))(), r = JSON.parse(RUN(`(()=>{
  const ok=new Uint8Array(W.P.length).fill(1),o={n:0,near:0,far:0,wall:0,cells:0,sea:0,ends:0,L0:0,L1:0,max:0,bad:[],ex:[]},dist=(q,P)=>Math.hypot(q[0]-P.x,q[1]-P.y),len=l=>l.reduce((s,q,i)=>i?s+Math.hypot(q[0]-l[i-1][0],q[1]-l[i-1][1]):0,0);
  for(const A of W.P){ if(!A.adj.length)continue; const one=A.adj,two=[...new Set(one.flatMap(x=>W.P[x].adj))].filter(x=>x!==A.id&&!one.includes(x)).slice(0,2);
    for(const z of [...one,...two]){const Z=W.P[z],c=astar(cellAt(A.x,A.y),cellAt(Z.x,Z.y),ok,60000);if(!c||c.length<2)continue;const p=c.map(q=>[cellX(q),cellY(q)]),C=marchCurve(p,null,null,A,Z);o.n++;
      const third=W.P.filter(P=>P!==A&&P!==Z),inp=third.filter(P=>p.some(q=>dist(q,P)<wallMax(P.id))),inn=third.filter(P=>C.some(q=>dist(q,P)<wallMax(P.id)-.05));
      if(inp.length)o.cells++;if(inn.length){o.wall++;if(o.bad.length<12)o.bad.push(A.name+' → '+Z.name+' через '+inn.map(P=>P.name+' '+Math.min(...C.map(q=>dist(q,P))).toFixed(1)+'/'+wallMax(P.id).toFixed(1)).join())}
      const wet=(a)=>{let n=0;for(let i=1;i<a.length;i++)for(let u=0;u<1;u+=.25)if(hAt(a[i-1][0]+(a[i][0]-a[i-1][0])*u,a[i-1][1]+(a[i][1]-a[i-1][1])*u)<.3)n++;return n};if(wet(C)>wet(p)+2)o.sea++;
      if(Math.hypot(C[0][0]-p[0][0],C[0][1]-p[0][1])>.5||Math.hypot(C[C.length-1][0]-p[p.length-1][0],C[C.length-1][1]-p[p.length-1][1])>.5)o.ends++;
      const a=len(p),b=len(C);o.L0+=a;o.L1+=b;if(b/a>o.max){o.max=b/a;o.ex=[A.name,Z.name,a.toFixed(0),b.toFixed(0)]}}}
  return JSON.stringify(o)})()`));
console.log(`путей ${r.n}; по клеткам через чужой город ${r.cells}; нарисованных внутри стен ${r.wall}; мокрее клеток ${r.sea}; начало или конец сдвинуты ${r.ends}; длина ${(r.L1 / r.L0).toFixed(3)} от клеток, худшая ${r.max.toFixed(2)} (${r.ex.join(' ')})`); for (const b of r.bad) console.log('  ' + b);
