// держит браузер и исполняет нажатия судьи. node nov-brauzer.js DIR
const path=require('path'),fs=require('fs'),{open}=require(path.join(process.cwd(),'tools/cdp.js')),D=process.argv[2];
(async()=>{const B=await open({w:1366,h:768});await B.cdp('Emulation.setDeviceMetricsOverride',{width:1366,height:768,deviceScaleFactor:1,mobile:false});
await B.load();await B.ev(`localStorage.clear();pickF='kar';A.start();0`);await B.sleep(3000);
const st=()=>B.ev(`({turn:G.turn,date:dateStr(),res:F(G.player).res||null,okno:$('modal').style.display==='flex'?modal.kind||'окно':'',pismo:(document.querySelector('.k-letter')||{dataset:{}}).dataset.k||null})`);
const log=x=>fs.appendFileSync(path.join(D,'zhurnal.txt'),JSON.stringify(x)+'\n');let n=0;
await B.shot(path.join(D,'shag-0.jpg'),{jpg:1});log({n:0,...await st()});fs.writeFileSync(path.join(D,'gotov'),'');const t0=Date.now();let last=Date.now();
while(n<15&&Date.now()-t0<14*60e3&&Date.now()-last<(n?4:10)*60e3){const q=path.join(D,'zapros-'+(n+1)+'.json');if(!fs.existsSync(q)){await B.sleep(200);continue}
 await B.sleep(60);const a=JSON.parse(fs.readFileSync(q,'utf8'));n++;last=Date.now();
 if(a.d==='click')await B.click(a.x,a.y);
 else if(a.d==='right'){await B.cdp('Input.dispatchMouseEvent',{type:'mousePressed',x:a.x,y:a.y,button:'right',clickCount:1});await B.cdp('Input.dispatchMouseEvent',{type:'mouseReleased',x:a.x,y:a.y,button:'right',clickCount:1})}
 else if(a.d==='move')await B.mouse('mouseMoved',a.x,a.y);
 else if(a.d==='esc')for(const type of ['keyDown','keyUp'])await B.cdp('Input.dispatchKeyEvent',{type,key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
 await B.sleep(a.d==='move'?900:2200);for(let i=0;i<40&&await B.ev(`turning>performance.now()||$('busy').style.display==='flex'`);i++)await B.sleep(250);await B.sleep(600);
 await B.shot(path.join(D,'shag-'+n+'.jpg'),{jpg:1});const s=await st();log({n,...a,...s});fs.writeFileSync(path.join(D,'otvet-'+n),'');
 if(s.turn>0){await B.sleep(1000);break}}
log({konec:1,...await st(),errs:B.errs.slice(0,4)});fs.writeFileSync(path.join(D,'konec'),'');await B.close()})().catch(e=>{fs.writeFileSync(path.join(D,'konec'),String(e));console.log(String(e));process.exit(1)});
