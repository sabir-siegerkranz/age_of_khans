// Лица по возрасту и порядку показа: node tools/razdacha.js <папка игры> <коммит>. Сравнивать с origin/dev. 48 дворов по 6 порядков, несколько секунд
const fs=require('fs'),vm=require('vm'),D=process.argv[2]+'/',rev=process.argv[3],{execFileSync}=require('child_process');
const rd=p=>execFileSync('git',['-C',D,'show',rev+':'+p],{encoding:'utf8',maxBuffer:1e8});
const src=['data','sim','move','turn','gov','muster','story','estates','culture','intrigue','flavor','az'].map(f=>rd('src/'+f+'.js')).join('\n');
const M=JSON.parse(rd('src/img/por/manifest.json')),c=vm.createContext({console,Math,Date}),ev=s=>vm.runInContext(s,c);
ev(src+'\nbuildWorld();buildMoveGrid();var SIL={brown:"black",shag:"furhat"},PORM='+JSON.stringify(M)+",POR={},portrait=()=>'';\n"+rd('src/faces.js').replace("'use strict';",''));
let n=0,b10=0,b15=0,b20=0,ch=0,ppl=0,mx=[],h=0,hb=0;
for(const f of ['kar','gan','shk','shr'])for(let s=1;s<=12;s++){const byP={};for(let k=0;k<6;k++){
 const r=JSON.parse(ev(`newGame('${f}',1,${s});while(charsOf('${f}').length<10)mkChar('${f}',{});(()=>{const l=charsOf('${f}'),o=${k}?l.map((x,i)=>l[(i*3+${k})%l.length]):l;return JSON.stringify(o.map(x=>{const m=pickFace(x);return[x.n,age(x),m.id,m.age,G.fac['${f}'].heir===x.id,x.role]}))})()`));
 r.forEach((x,i)=>{const g=Math.abs(x[1]-x[3]);n++;if(x[1]<16)return;if(g>10)b10++;if(g>15)b15++;if(g>20){b20++;if(mx.length<5)mx.push(f+s+' '+x.join(' '))}if(x[4]){h++;if(x[3]-x[1]>10)hb++}(byP[x[0]+x[1]]=byP[x[0]+x[1]]||new Set).add(x[2])})}
 for(const p in byP){ppl++;if(byP[p].size>1)ch++}}
console.log(rev,'показов',n,'| разница >10:',b10,'>15:',b15,'>20:',b20,'| наследников',h,'старше на 10+:',hb,'| людей',ppl,'лицо зависит от порядка:',ch);console.log(mx.join('\n'));
