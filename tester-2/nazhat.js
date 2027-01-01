// node nazhat.js click X Y | right X Y | move X Y | esc   — "почему"
const fs=require('fs'),path=require('path'),D=__dirname,[,,d,x,y]=process.argv;
if(!['click','right','move','esc'].includes(d)||d!=='esc'&&!(x>=0&&x<1366&&y>=0&&y<768)){console.log('Нужно: click X Y, right X Y, move X Y или esc');process.exit(1)}
let n=1;while(fs.existsSync(path.join(D,'otvet-'+n)))n++;
if(fs.existsSync(path.join(D,'konec'))){console.log('Игра закрыта.');process.exit()}
const q=path.join(D,'zapros-'+n+'.json');fs.writeFileSync(q+'.t',JSON.stringify({d,x:+x||0,y:+y||0}));fs.renameSync(q+'.t',q);
const t=Date.now(),i=setInterval(()=>{if(fs.existsSync(path.join(D,'otvet-'+n))){clearInterval(i);console.log('Сделано. Новый снимок: '+path.join(D,'shag-'+n+'.jpg'))}else if(Date.now()-t>60000||fs.existsSync(path.join(D,'konec'))){clearInterval(i);console.log('Игра не ответила.')}},200);
