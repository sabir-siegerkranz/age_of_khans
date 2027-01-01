// Руки игрока для путей put-*.js: одна игра в Chrome, настоящая мышь и клавиши, строка «да» или «НЕТ» на шаг.
const fs = require('fs'), path = require('path'), STEPS = [];
const step = (card, what, want, run) => STEPS.push({ card, what, want, run });
const num = s => +s.replace('−', '-').replace('+', ''), said = (t, w) => { const m = t.match(new RegExp('([+−]\\d+) ' + w)); return m ? num(m[1]) : null; };
function run() {
if (process.argv[2] === '--plan') { STEPS.forEach((s, i) => console.log(`${i + 1}. [${s.card}] ${s.what}\n   → ${s.want}`)); process.exit(); }

(async () => {
  const OUT = path.resolve(process.argv[2] || 'put-igroka'), rest = process.argv.slice(3), save = rest.find(x => /\.json$/.test(x)), only = (rest.find(x => /^\d\d(,\d\d)*$/.test(x)) || '').split(',').filter(Boolean);
  fs.mkdirSync(OUT, { recursive: true }); const B = await require(path.join(process.cwd(), 'tools/cdp.js')).open({ w: 1600, h: 900 }), { ev, cdp, sleep } = B;
  const P = { ev, sleep, cdp, save: save && fs.readFileSync(save, 'utf8'), bad: t => /undefined|NaN|\[object/.test(t),
    size: async (w, h) => { await cdp('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: false }); await sleep(600); },
    shot: n => B.shot(path.join(OUT, n + '.jpg'), { jpg: 1 }), click: (x, y, b) => B.click(x, y, b), move: async (x, y, t) => { await B.mouse('mouseMoved', x, y); await sleep(t || 60); },
    key: async (code, vk, key) => { for (const type of ['keyDown', 'keyUp']) await cdp('Input.dispatchKeyEvent', { type, code, key: key || code, windowsVirtualKeyCode: vk }); await sleep(600); },
    txt: s => ev(`(()=>{const e=[...document.querySelectorAll(${JSON.stringify(s)})].find(e=>e.offsetParent);return e?e.innerText.replace(/\\s+/g,' ').trim():''})()`), open: () => ev(`$('modal').style.display==='flex'`),
    mid: s => ev(`(()=>{const e=document.querySelector(${JSON.stringify(s)});if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()`),
    nth: async (s, n, t) => { const p = await ev(`(()=>{const e=[...document.querySelectorAll(${JSON.stringify(s)})].filter(e=>e.offsetParent&&!e.disabled&&(e.textContent+' '+(e.getAttribute('aria-label')||'')).includes(${JSON.stringify(t || '')}))[${n}];if(!e)return null;e.scrollIntoView({block:'nearest'});const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,h=document.elementFromPoint(x,y);return [x,y,!!h&&(e.contains(h)||h.contains(e))]})()`); if (!p) { console.log('   нет кнопки', s, t || ''); return false; } if (!p[2]) console.log('   ЗАКРЫТО ЧУЖИМ', s, t || ''); await B.click(p[0], p[1]); await sleep(700); return true; },
    press: (s, t) => P.nth(s, 0, t), clear: async () => { await ev(`closeModal();G.pend=[];G.reports=[];A.desel();slipOff();0`); await sleep(300); },
    start: async f => { await ev(`for(const k in anims)delete anims[k];if(AR.march)AR.march={};0`); await B.start(f); await sleep(600); await P.clear(); }, ask: async s => { await P.clear(); await ev(s + ';0'); await sleep(700); },
    newGame: async (f, letters) => { await ev(`localStorage.${letters ? "removeItem('kh_letters')" : "setItem('kh_letters','0')"};0`); await cdp('Page.reload'); await sleep(3500); for (let i = 0; i < 60 && !await P.txt('#menu button'); i++) await sleep(300); await sleep(1000); await P.press('#menu button', 'New game'); await sleep(1500); if (f) { await P.press('.pkt button', 'realms'); await P.press(`.rrow[onclick*="'${f}'"]`, ''); await sleep(1500); } await P.press('#menu button', 'Begin'); await sleep(3500); for (let i = 0; i < 4 && await P.open(); i++) if (!await P.press('#mbody button', 'Let us begin')) await P.key('Escape', 27); if (!letters) { await P.key('Escape', 27); if (await P.open()) await P.key('Escape', 27); } },
    old: async keep => { await ev(`started=false;localStorage.setItem('kh_save_auto',${JSON.stringify(P.save)});0`); await cdp('Page.reload'); await sleep(3500); for (let i = 0; i < 80 && !await ev(`[...document.querySelectorAll('#menu button')].some(e=>e.offsetParent&&e.innerText.includes('Continue'))`).catch(() => 0); i++) await sleep(300); await sleep(1000); await P.press('#menu button', 'Continue'); await sleep(4000); const y = JSON.parse(P.save); if (await ev('G.player') !== y.player || await ev('G.year') !== y.year) throw 'старое сохранение не открылось'; if (!keep) await P.clear(); }, // started=false: закрываясь, страница пишет свою партию поверх подставленной
    pair: f => ev(`({rel:Math.round(rel(G.player,'${f}')),war:!!atWar(G.player,'${f}'),pres:Math.round(F(G.player).pres),gold:Math.round(F(G.player).gold)})`),
    dip: async (f, word) => { await P.clear(); await P.key('F3', 114); await P.press('.k-realms button', await ev(`fname('${f}')`)); await P.press('.k-dacts button', word); },
    town: n => ev(`(()=>{const c=W.P.find(p=>p&&p.name===${JSON.stringify(n)}),s=c&&proj(c.x,gAt(c.x,c.y),c.y);return s&&s[0]>40&&s[0]<innerWidth-40&&s[1]>70&&s[1]<innerHeight-10&&document.elementFromPoint(s[0],s[1])===cv?[s[0],s[1]]:null})()`),
    tip: () => ev(`(()=>{const t=$('tip'),on=t.style.display==='block',r=t.getBoundingClientRect(),e=document.querySelector('#endw .k-end'),s=e?e.getBoundingClientRect():{left:0,right:0,top:0,bottom:0};return {on,whole:r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight,seal:on&&r.left<s.right&&r.right>s.left&&r.top<s.bottom&&r.bottom>s.top,text:on?t.innerText.replace(/\\s+/g,' '):''}})()`) };
  // игра ловит ошибку конца сезона сама и пишет её только в консоль: без этого сломанный год прошёл бы за «да»
  await cdp('Page.addScriptToEvaluateOnNewDocument', { source: `window.__ce=[];{const e=console.error;console.error=(...a)=>{__ce.push(a.map(x=>x&&x.message||String(x)).join(' ').slice(0,200));e.apply(console,a)}}` });
  await B.load(); await P.size(1600, 900); let no = 0, skip = 0, all = 0;
  for (const [i, s] of STEPS.entries()) { if (only.length && !only.includes(s.card.slice(3))) continue; let r; const e0 = B.errs.length; try { r = await s.run(P); } catch (e) { r = [0, 'СБОЙ ШАГА ' + String(e).slice(0, 300)]; await P.shot('sboj-' + (i + 1)).catch(() => 0); }
    const er = B.errs.slice(e0).concat(await ev('(window.__ce||[]).splice(0)').catch(() => [])); all += er.length; if (er.length) r = [0, r[1] + ' ОШИБКИ СТРАНИЦЫ ' + er.slice(0, 3).join(' ; ')]; if (r[0] == null) skip++; else if (!r[0]) no++; console.log(`${r[0] == null ? '--' : r[0] ? 'да' : 'НЕТ'} ${i + 1}. [${s.card}] ${s.what}\n   ждал: ${s.want}\n   вышло: ${r[1]}`); }
  console.log(`КОНЕЦ: НЕТ ${no}, пропущено ${skip}, ошибок страницы и консоли ${all}`); await B.close(); process.exit(no ? 1 : 0);
})().catch(e => { console.log('СБОЙ', String(e).slice(0, 400)); process.exit(1); });
}
module.exports = { STEPS, step, said, run };
