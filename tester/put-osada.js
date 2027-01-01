// UI-55 и UI-57, ворота «Игра»: слова осады, письмо об опасности, окно потери. Положение подставлено, нажатия настоящие.
// node put-osada.js --plan     шаги словами.     bash <khanates-team>/heavy.sh node <khanates-team>/tester/put-osada.js <папка снимков>   из папки со сборкой
// После RUL-55 армии бьются вместе: шаг «две слабые» тогда ждёт других слов.
const { step, run } = require('./igrok');
// поле без чужих армий; Карабах в войне с Gəncə; город c, соседние свои q
const scene = js => `(()=>{for(const id in G.armies)delete G.armies[id];for(const c of charsOf('kar'))c.army=null;G.pend=[];G.reports=[];if(!atWar('gan','kar'))declareWar('gan','kar',{noCall:1});G.pend=[];const c=F('kar').cap,q=provsOf('kar').filter(x=>W.P[c].adj.includes(x)),e=F('gan').cap,mk=(f,p,n,men)=>{const a=mkArmy(f,p,Array(n).fill('levy'));if(men)for(const u of a.units)u.men=men;a.mp=armyMP(a);return a;},sg=(p,f,t)=>{G.prov[p].b.fort=Math.max(1,G.prov[p].b.fort||0);G.prov[p].siege={f,t:t==null?siegeNeed(p)-1:t};};const out=(()=>{${js}})();mapDirty=true;refresh();return out==null?0:out;})()`;
const slip = P => P.ev(`(()=>{const e=document.querySelector('#oslip');return e?e.innerText.replace(/\\s+/g,' ').trim():''})()`);
const fore = async (P, js) => { await P.start('kar'); await P.ev(scene(js)); await P.sleep(700); const t = await slip(P); return t; };

step('UI-55', 'войско Карабаха у Gəncə, её никто не осаждает', 'сверху «we lay siege», срок голода, «If we storm»; печать «Lay siege»; нажатие и впрямь начинает осаду или поход', async P => {
  const t = await fore(P, `const near=provsOf('kar').find(p=>W.P[e].adj.includes(p));const a=mk('kar',near==null?c:near,20);a.mp*=3;V.army=a.id;centerAt(W.P[e].x,W.P[e].y);foreSlip(a,{city:e});`); await P.shot('55-svoya'); const n = await P.ev(`siegeNeed(F('gan').cap)`);
  await P.press('#oslip .k-seal', ''); await P.sleep(3500); const s = await P.ev(`(()=>{const s=G.prov[F('gan').cap].siege,a=armiesOf('kar')[0];return {f:s&&s.f,dest:!!(a&&a.dest)}})()`);
  return [/we lay siege/.test(t) && t.includes(`in ${n} season`) && /If we storm/.test(t) && /Lay\s*siege/.test(t) && (s.f === 'kar' || s.dest), t + ' | после нажатия ' + JSON.stringify(s)]; });
step('UI-55', 'тот же город уже осаждает Şəki, в войне с Gəncə, нам не враг', 'сказано, что город достанется им; печать не «Lay siege»; срока голода нет', async P => {
  const t = await fore(P, `if(atWar('shk','kar'))makePeace('shk','kar',40);if(!atWar('shk','gan'))declareWar('shk','gan',{noCall:1});mk('shk',e,10);sg(e,'shk',0);const a=mk('kar',c,20);V.army=a.id;centerAt(W.P[e].x,W.P[e].y);foreSlip(a,{city:e});`); await P.shot('55-soyuznik');
  return [/already besieging it: the town will go to them/.test(t) && /March\s*here/.test(t) && !/Hunger opens/.test(t) && !/Lay\s*siege/.test(t), t]; });
step('UI-55', 'крепость, которой мы не видим', 'не обещано, что останутся за стенами; сказано, что места не видно', async P => {
  const t = await fore(P, `const see=seenBy('kar');let p=W.P.findIndex((x,i)=>!see[i]&&G.prov[i].b.fort&&G.prov[i].o!=='ind'&&!friendly(G.prov[i].o,'kar'));const f=G.prov[p].o;if(!atWar(f,'kar'))declareWar('kar',f,{noCall:1});G.pend=[];for(const id in G.armies)delete G.armies[id];const a=mk('kar',c,8);V.army=a.id;centerAt(W.P[p].x,W.P[p].y);foreSlip(a,{city:p});`); await P.shot('55-ne-vidno');
  return [/cannot see|do not see/.test(t) && !/They will stay behind/.test(t) && !/Lay\s*siege/.test(t), t]; });

const DANGER = [['две по 700, вместе меньше 1,2', 'mk("kar",q[0],7);mk("kar",q[1],7)', /Even joined, it will be a near thing/], ['одна, перевес 1,4', 'mk("kar",q[0],17)', /and that is enough/], ['одна, перевес 1,1', 'mk("kar",q[0],12,112)', /near thing/], ['две по 1000', 'mk("kar",q[0],10);mk("kar",q[1],10)', /none of them can win alone\. Join them first/], ['одна слабая', 'mk("kar",q[0],6)', /not enough/]];
for (const [n, js, re] of DANGER) step('UI-57', 'враг 1200 у Şuşa, последний сезон осады; наша помощь: ' + n, 'письмо об опасности говорит «' + re.source + '»', async P => {
  await P.start('kar'); const r = await P.ev(scene(`mk('gan',c,12);sg(c,'gan');${js};const t=threats('kar').find(t=>t.p===c);return t?t.help.map(h=>(h.str/t.str).toFixed(2)+(h.when?' поздно':'')).join(' + '):'нет угрозы';`)); await P.sleep(700);
  await P.press('[data-letter="danger"]', ''); const t = await P.txt('.k-letter'); await P.shot('57-pismo-' + (DANGER.findIndex(x => x[0] === n) + 1)); return [re.test(t) && !P.bad(t), `перевес ${r} | ${t}`]; });

const lost = async (P, towns, own, name) => { await P.start('kar'); const names = await P.ev(scene(`const l=q.slice(0,${towns});for(const p of l){mk('gan',p,60);sg(p,'gan',0);${own ? `mk('kar',p,3);` : ''}}return l.map(p=>W.P[p].name);`)); await P.ev(`F('kar').res=Object.keys(TECH).find(t=>techState(t)==='avail');0`); await P.sleep(500); await P.key('Enter', 13); await P.sleep(5000);
  const out = []; for (let i = 0; i < 12 && await P.open(); i++) { const t = await P.txt('#mbody'); out.push(t); await P.shot(name + '-' + (i + 1)); const many = await P.ev(`document.querySelectorAll('#mbody .k-event .opt').length`); await P.key(many > 1 ? 'Digit1' : 'Enter', many > 1 ? 49 : 13, many > 1 ? '1' : 'Enter'); await P.sleep(900); }
  const fell = await P.ev(`${JSON.stringify(names)}.filter(n=>G.prov[W.P.findIndex(p=>p.name===n)].o!=='kar')`); return { names, fell, out }; };
step('UI-57', 'один город с нашим отрядом взят приступом, сезон клавишей Enter', 'окно битвы: «The town is lost» и чей он теперь', async P => { const r = await lost(P, 1, 1, '57-odin'); if (r.fell.length < 1) return [null, 'город не пал, положение не вышло: ' + r.out.join(' || ').slice(0, 300)];
  return [r.out.some(t => /The town is lost/.test(t) && t.includes(r.fell[0])), r.out.join(' || ').slice(0, 700)]; });
step('UI-57', 'два города с нашими отрядами взяты в один сезон', 'окно каждой битвы говорит «The town is lost»', async P => { const r = await lost(P, 2, 1, '57-dva'); if (r.fell.length < 2) return [null, 'пало городов ' + r.fell.length + ': ' + r.out.join(' || ').slice(0, 300)];
  const b = r.out.filter(t => /Defeat/.test(t)); return [b.length > 1 && b.every(t => /The town is lost/.test(t)), b.join(' || ').slice(0, 900)]; });
step('UI-57', 'два города без войска взяты в один сезон', 'одно окно: «N of ours against M of theirs»', async P => { const r = await lost(P, 2, 0, '57-strazha'); if (r.fell.length < 2) return [null, 'пало городов ' + r.fell.length + ': ' + r.out.join(' || ').slice(0, 300)];
  const t = r.out.find(t => /towns fell/i.test(t)) || ''; return [/\d+ of ours against \d+ of theirs/.test(t), t || r.out.join(' || ').slice(0, 600)]; });
step('UI-57', 'наши жгут деревню под Gəncə', '«Our men sack…» в хороших вестях, не в «Bad news»', async P => { await P.start('kar'); await P.ev(scene(`sackVillage(W.P[e].vill[0],'kar');`)); await P.sleep(500); const L = await P.ev(`letterList().map(x=>x[0]+': '+(typeof x[4]==='string'?x[4]:'')).join(' | ')`); await P.press('[data-letter="good"]', ''); const t = await P.txt('.k-letter'); await P.shot('57-dobycha'); return [/Our men sack/.test(t), t || L.slice(0, 400)]; });
run();
