// Size: 1rem = 10px on 1600x900. userScale is the setting "Interface size": .9, 1, 1.15, 1.3
const userScale = 1;
const fit = () => document.documentElement.style.fontSize = Math.max(.9, Math.min(1.8, Math.min(innerWidth / 1600, innerHeight / 900))) * 10 * userScale + 'px';
addEventListener('resize', fit); fit();
// Signs. All 24x24 view, one line, colour of the text around them
const P = {
  coin: ['20', 1.6, '<circle cx="10" cy="10" r="7.2"/><circle cx="10" cy="10" r="4" stroke-width="1"/><path d="M10 7.2v5.6M8.4 8.6h3.200M8.400 11.400h3.200" stroke-width="1"/>'],
  swords: ['20', 1.6, '<path d="M3 3l9.500 9.500M17 3 7.500 12.500M11.200 14.400l3.200-3.200M5.600 11.200l3.200 3.200M13.600 13.600 17 17M6.400 13.600 3 17"/>'],
  people: ['20', 1.5, '<circle cx="7" cy="6.500" r="2.600"/><path d="M2.500 16.500c.4-3.400 2.200-5 4.500-5s4.100 1.600 4.500 5M13 4.200a2.400 2.400 0 0 1 0 4.600M14.400 11.800c1.800.5 2.800 2 3.100 4.700"/>'],
  crown: ['20', 1.5, '<path d="M3 15.500h14M3.600 13.200 2.600 6l4.200 3.400L10 4l3.200 5.400L17.400 6l-1 7.200z"/>'],
  banner: ['20', 1.6, '<path d="M5 2.500v15M5 3.500h10.500l-2.600 3.400 2.600 3.400H5"/>'],
  scroll: ['20', 1.5, '<path d="M5 3.500h9.500a2 2 0 0 1 0 4H14v7a2 2 0 0 1-2 2H4.500a2 2 0 0 1 0-4H5z"/><path d="M7.500 7h4M7.500 9.600h4" stroke-width="1.100"/>'],
  book: ['20', 1.5, '<path d="M10 5C8 3.500 5.500 3.200 2.500 3.500v11.500c3-.3 5.500 0 7.500 1.500 2-1.500 4.500-1.800 7.500-1.500V3.500C14.500 3.200 12 3.500 10 5zM10 5v11.500"/>'],
  musket: ['60', 3.6, '<path d="M6 50L50 9l5-5M6 50l-3 6 8-2 9-10M24 33l3 6M44 15l3 4M14 44l7 7"/>'],
  sabre: ['60', 3.6, '<path d="M12 52C34 46 50 30 53 6 46 26 32 38 9 46zM5 43l13 14M8 53l-4 5"/>'],
  horse: ['60', 3.6, '<path d="M16 54C2 34 8 6 30 6s28 28 14 48h-9c10-16 9-38-5-38S15 38 25 54z"/><path d="M15 26h.1M45 26h.1M19 15h.1M41 15h.1"/>'],
  shield: ['60', 3.6, '<circle cx="30" cy="30" r="24"/><circle cx="30" cy="30" r="6"/><path d="M30 6v12M30 42v12M6 30h12M42 30h12"/>'],
  cannon: ['60', 3.6, '<path d="M8 22l38-10 3 10-36 14z"/><circle cx="24" cy="42" r="13"/><path d="M24 29v26M11 42h26M37 44l18 8"/>'],
};
const ic = k => `<svg class="ic" viewBox="0 0 ${P[k][0]} ${P[k][0]}" stroke-width="${P[k][1]}" stroke-linecap="round" stroke-linejoin="round">${P[k][2]}</svg>`;
const tower = on => `<svg class="${on ? '' : 'no'}" viewBox="0 0 15 17"><path d="M1 17V6h1V1h3v3h2V1h2v3h1V1h3v5h1v11h-5v-5h-3v5z"/></svg>`;
document.querySelectorAll('[data-ic]').forEach(e => e.insertAdjacentHTML('afterbegin', ic(e.dataset.ic)));
document.querySelectorAll('[data-walls]').forEach(e => e.innerHTML = [1, 2, 3].map(i => tower(i <= +e.dataset.walls)).join(''));
// The beads of the tax: nine to sixteen on the left, the rest pushed to the right
document.querySelectorAll('.k-beads').forEach(e => { const n = 15, set = v => { const l = Math.round(v / 100 * n); e.innerHTML = Array.from({ length: n }, (_, i) => `<i style="left:${(i < l ? i * 2.35 : 47.4 - (n - i) * 2.35) + (i < l ? .2 : -.2)}rem"></i>`).join(''); }; set(+e.dataset.v); e.onclick = x => { const r = e.getBoundingClientRect(); set(Math.max(0, Math.min(100, (x.clientX - r.left) / r.width * 100))); }; });
// The road of an army, drawn on the overlay canvas in the game (drawOverlay)
function road(cx, pts, col, u = 1) { const line = () => { cx.beginPath(); pts.forEach((p, i) => i ? cx.lineTo(p[0], p[1]) : cx.moveTo(p[0], p[1])); cx.stroke(); }; cx.lineCap = cx.lineJoin = 'round'; cx.setLineDash([]); cx.strokeStyle = 'rgba(10,5,2,.5)'; cx.lineWidth = 7 * u; line(); cx.strokeStyle = col; cx.lineWidth = 4 * u; cx.setLineDash([1, 11 * u]); line(); cx.setLineDash([]); }
function roadEnd(cx, x, y, n, u = 1) { cx.beginPath(); cx.arc(x, y, 14 * u, 0, 7); cx.fillStyle = '#8f1d16'; cx.fill(); cx.lineWidth = 3 * u; cx.strokeStyle = '#d9a24a'; cx.stroke(); cx.fillStyle = '#ffe6b0'; cx.font = `600 ${19 * u}px Text`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(n, x, y + u); }
