// how long each window takes to open on the 1790 save: KH_FILE=build node okna43.js out.json   (run with ALONE=1)
const {open}=require(process.env.KH_DIR + '/tools/cdp'),{SCREENS}=require(process.env.KH_DIR + '/tools/ui-fit-test.js'),fs=require('fs');
(async()=>{const B=await open({w:1366,h:768}),{ev,sleep}=B;await B.load();
await ev(`localStorage.setItem('kh_letters','0');G=JSON.parse(${JSON.stringify(fs.readFileSync(process.env.KH_SAVE,'utf8'))});enter();0`);await sleep(4000);const out=[];
for(const [n,js] of SCREENS){const t=[];let err='';for(let i=0;i<4;i++){try{await ev(`closeModal();A.desel();slipOff();0`);await sleep(350);
 // the deed itself with its layout, then until the second frame after it
 t.push(await ev(`new Promise(ok=>{const a=performance.now();${js};document.body.offsetHeight;const b=performance.now();requestAnimationFrame(()=>requestAnimationFrame(()=>ok([b-a,performance.now()-a])))})`));}catch(e){err=e.message.slice(0,90);}}
 if(t.length){const rest=t.slice(1).map(x=>x[0]).sort((a,b)=>a-b);out.push({n,first:t[0][0],again:rest[rest.length>>1]||0,frame:t[0][1]});}else console.log('ERROR',n,err);}
out.sort((a,b)=>b.first-a.first);for(const x of out)console.log(x.n.padEnd(18),'first',x.first.toFixed(0).padStart(5),' again',x.again.toFixed(0).padStart(5),' to frame',x.frame.toFixed(0).padStart(5));
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(out));await B.close();process.exit(0);})();
