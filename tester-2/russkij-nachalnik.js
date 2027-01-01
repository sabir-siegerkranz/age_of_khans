// Имя, титул и портрет русского начальника после загрузки сохранения. Рядом нужны src/*.js проверяемого коммита и porm.json (src/img/por/manifest.json); сохранение — ../late3.json.
const fs=require('fs'),vm=require('vm'),D=__dirname;
const PM=fs.readFileSync(D+'/porm.json','utf8');const src='const PORM='+PM+';var portrait=()=>"";\n'+['data','sim','move','turn','gov','muster','story','estates','culture','intrigue','flavor','az','faces'].map(f=>fs.readFileSync(D+'/src/'+f+'.js','utf8')).join('\n');
const ctx={console,Date,Math,PICS:new Proxy({},{get:()=>'x',has:()=>true}),SAVE:fs.readFileSync(D+'/../late3.json','utf8')};vm.createContext(ctx);
vm.runInContext(src+`
;buildWorld();buildMoveGrid();const say=w=>{const r=ruler('rus');let f='?';try{f=pickFace(r).id}catch(e){f='oshibka '+e.message}console.log(w.padEnd(34),G.year,'|',r.n,'|',titleOf('rus'),'|',(f||'').slice(0,60))};
const TIF=JSON.parse(SAVE).prov.length;
for(const [y,own,nm] of [[1790,0,0],[1770,0,0],[1790,0,'Governor of Astrakhan'],[1799,0,0],[1805,0,0],[1805,'rus',0]]){G=null;const g=JSON.parse(SAVE);g.year=y;const r=g.chars[g.fac.rus.ruler];if(nm)r.n=nm;if(own)g.prov[pid('Tiflis')].o=own;const was=r.n;G=g;migrate(G);say('zagruzka, bylo '+was.slice(0,18)+(own?' +Tiflis':''));}
G=JSON.parse(SAVE);G.year=1805;migrate(G);say('1805 do perehoda');try{transfer('Tiflis','rus')}catch(e){console.log('transfer:',e.message)}say('1805 Tiflis vzyat');
G=JSON.parse(SAVE);migrate(G);say('1790 do sezona');G.pend=[];try{endTurn()}catch(e){console.log('endTurn:',e.message)}say('1790 posle sezona');
`,ctx);
