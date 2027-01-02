'use strict';
// ===================== WORLD (static, built once) =====================
const W = { P: [], byName: {}, grid: null, border: [] };
const SEA = 0xFFFF, WASTE = 0xFFFE, LAKE = 0xFFFD, BSEA = 0xFFFC;
let G = null;
const UI = { on: false, hook() { } }; // overwritten by ui/core.js

function fillPoly(g, pts, val) {
  const n = pts.length, Wd = MAP.W, Hd = MAP.H; let y0 = 1e9, y1 = -1e9;
  for (const p of pts) { y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); }
  y0 = Math.max(0, Math.floor(y0)); y1 = Math.min(Hd - 1, Math.ceil(y1));
  for (let y = y0; y <= y1; y++) {
    const xs = [], yc = y + .5;
    for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n]; if ((a[1] <= yc && b[1] > yc) || (b[1] <= yc && a[1] > yc)) xs.push(a[0] + (yc - a[1]) / (b[1] - a[1]) * (b[0] - a[0])); }
    xs.sort((a, b) => a - b);
    for (let k = 0; k + 1 < xs.length; k += 2) { const xa = Math.max(0, Math.ceil(xs[k] - .5)), xb = Math.min(Wd - 1, Math.floor(xs[k + 1] - .5)); for (let x = xa; x <= xb; x++) g[y * Wd + x] = val; }
  }
}
function buildWorld() {
  const P = W.P; P.length = 0;
  PROV_TXT.trim().split('\n').forEach((l, i) => {
    const a = l.split('|');
    P.push({ id: i, key: a[0], name: (typeof AZP !== 'undefined' && AZP[a[0]]) || a[0], lon: +a[1], lat: +a[2], x: LX(+a[1]), y: LY(+a[2]), o0: a[3], ter: a[4], pop0: +a[5], res: a[6], rel: a[7] || FACTIONS[a[3]][2], adj: [], coast: 0, cells: 0 });
    W.byName[a[0]] = i;
  });
  const Wd = MAP.W, Hd = MAP.H, N = P.length, grid = new Uint16Array(Wd * Hd);
  // --- nearest-city partition with warped coordinates ---
  let seed = 12345; const lr = () => (seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff;
  const mkLat = per => { const w = Math.ceil(Wd / per) + 2, h = Math.ceil(Hd / per) + 2, a = new Float32Array(w * h * 2); for (let i = 0; i < a.length; i++) a[i] = lr() * 2 - 1; return { per, w, a }; };
  const L1 = mkLat(30), L2 = mkLat(10);
  const samp = (L, x, y, c) => { const fx = x / L.per, fy = y / L.per, ix = fx | 0, iy = fy | 0, u = fx - ix, v = fy - iy, a = L.a, w = L.w, i = (iy * w + ix) * 2 + c; const p = a[i], q = a[i + 2], r = a[i + w * 2], s = a[i + w * 2 + 2]; return p + (q - p) * u + (r - p) * v + (p - q - r + s) * u * v; };
  const B = 32, cand = [];
  for (let by = 0; by < Hd; by += B) for (let bx = 0; bx < Wd; bx += B) {
    const cx = bx + B / 2, cy = by + B / 2; let dm = 1e9; const ds = new Float32Array(N);
    for (let i = 0; i < N; i++) { const d = Math.hypot(P[i].x - cx, P[i].y - cy); ds[i] = d; if (d < dm) dm = d; }
    cand.length = 0; for (let i = 0; i < N; i++) if (ds[i] <= dm + 72) cand.push(i);
    const ye = Math.min(Hd, by + B), xe = Math.min(Wd, bx + B), nc = cand.length;
    for (let y = by; y < ye; y++) for (let x = bx; x < xe; x++) {
      const wx = x + samp(L1, x, y, 0) * 9 + samp(L2, x, y, 0) * 2.5, wy = y + samp(L1, x, y, 1) * 9 + samp(L2, x, y, 1) * 2.5;
      let best = 0, bd = 1e18;
      for (let k = 0; k < nc; k++) { const p = P[cand[k]], dx = p.x - wx, dy = p.y - wy, d = dx * dx + dy * dy; if (d < bd) { bd = d; best = cand[k]; } }
      grid[y * Wd + x] = best;
    }
  }
  // --- wasteland, seas, lakes ---
  const xw = LX(51.0) | 0, yw = LY(37.45) | 0, xd = LX(52.0) | 0, yd = LY(34.9) | 0;
  for (let y = 0; y < Hd; y++) for (let x = 0; x < Wd; x++) if ((x > xw && y < yw) || (x > xd && y > yd)) grid[y * Wd + x] = WASTE;
  fillPoly(grid, SEA_CASPIAN.map(p => [LX(p[0]), LY(p[1])]), SEA);
  fillPoly(grid, SEA_BLACK.map(p => [LX(p[0]), LY(p[1])]), BSEA);
  for (const L of LAKES) { const pts = []; for (let a = 0; a < 24; a++) { const t = a / 24 * Math.PI * 2; pts.push([LX(L[0] + Math.cos(t) * L[2] * (1 + .12 * Math.sin(t * 3))), LY(L[1] + Math.sin(t) * L[3] * (1 + .1 * Math.cos(t * 2)))]); } fillPoly(grid, pts, LAKE); }
  // make sure every city sits on its own land cell
  for (const p of P) { const x = p.x | 0, y = p.y | 0; for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) { const i = (y + dy) * Wd + x + dx; if (grid[i] < 0xFFF0) grid[i] = p.id; } }
  // --- adjacency, coast, borders ---
  const cnt = new Map(), border = P.map(() => []);
  for (let y = 0; y < Hd; y++) for (let x = 0; x < Wd; x++) {
    const i = y * Wd + x, a = grid[i]; if (a >= 0xFFF0) continue; P[a].cells++;
    let isB = false;
    const chk = j => { const b = grid[j]; if (b === a) return; isB = true; if (b === SEA) P[a].coast |= 1; else if (b === BSEA) P[a].coast |= 2; else if (b < 0xFFF0) { const k = a < b ? a * 1000 + b : b * 1000 + a; cnt.set(k, (cnt.get(k) || 0) + 1); } };
    if (x + 1 < Wd) chk(i + 1); if (y + 1 < Hd) chk(i + Wd); if (x > 0) chk(i - 1); if (y > 0) chk(i - Wd);
    if (isB) border[a].push(i);
  }
  cnt.forEach((c, k) => { if (c >= 8) { const a = (k / 1000) | 0, b = k % 1000; P[a].adj.push(b); P[b].adj.push(a); } });
  W.grid = grid; W.border = border;
}
const pid = name => { if (typeof name === 'number') return name; const i = W.byName[name]; if (i === undefined) throw new Error('No province ' + name); return i; };

// ===================== HELPERS =====================
function rnd() { let t = G.seed += 0x6D2B79F5; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }
const ri = (a, b) => a + Math.floor(rnd() * (b - a + 1));
const pick = arr => arr[Math.floor(rnd() * arr.length)];
const clamp = (v, a, b) => v < a ? a : v > b ? b : v;
const K = (a, b) => a < b ? a + '|' + b : b + '|' + a;
const F = id => G.fac[id];
const fname = id => (G && G.fac[id] && G.fac[id].rname) || FACTIONS[id][0]; // a realm that took a new rank carries a new name
const LANDN = { ava: 'the Avars', che: 'the Chechens', nog: 'the Nogais', kal: 'the Kalmyks', qaj: 'the Qacars', znd: 'the Zənds', afs: 'the Əfşars', rus: 'the Caucasus Line', ott: 'the Eastern Marches', azd: 'the Afghans' };
const landName = id => LANDN[id] || fname(id).replace(/^(United Kingdom|Kingdom|Grand Principality|Principality|Shamkhalate|Emirate|Bekdom|Beylik|Confederation|Princely House) of | (Khanate|Shahdom|Sultanate|Realm|Utsmiate|Great Horde|Horde|Communities|Lands|Remnant|Empire|Ulus|Bekdom)$/g, ''); // the land without the word for its rank
const alive = id => !!(G.fac[id] && G.fac[id].alive);
const isAI = id => id !== G.player;
const yt = (y, s) => (y - 1748) * 4 + (s || 0);
const dateStr = () => SEASONS[G.season] + ' ' + G.year;
const owner = name => G.prov[pid(name)].o;
const owns = (f, name) => G.prov[pid(name)].o === f;
function provsOf(f) { const r = []; for (let i = 0; i < G.prov.length; i++) if (G.prov[i].o === f) r.push(i); return r; }
function nProv(f) { let n = 0; for (const s of G.prov) if (s.o === f) n++; return n; }
function armiesOf(f) { const r = []; for (const id in G.armies) if (G.armies[id].f === f) r.push(G.armies[id]); return r; }
function armiesAt(p) { const r = []; for (const id in G.armies) if (G.armies[id].city === p) r.push(G.armies[id]); return r; }
const hasTech = (f, t) => !!(G.fac[f] && G.fac[f].tech[t]);
const rel = (a, b) => G.rel[K(a, b)] || 0;
function addRel(a, b, v, why) { if (a === b || a === 'ind' || b === 'ind') return; const k = K(a, b), was = G.rel[k] || 0; G.rel[k] = clamp(was + v, -100, 100); relNote(a, b, G.rel[k] - was, why); }
// why the others think of the player as they do: G.relW[realm] = { reason: points }, kept as things happen. It is only a record, the game never decides by it
let relDeed = null; // the event now being told: its deeds bear its name
const REL_OLD = 'What lay between us before';
function relNote(a, b, d, why) { const me = G.player; if (!me || !d || (a !== me && b !== me)) return; const o = a === me ? b : a, w = G.relW || (G.relW = {}), m = w[o] || (w[o] = {}), n = why || relDeed || 'Other deeds between us'; m[n] = (m[n] || 0) + d; }
function relFade(a, b, d) { // a year passes: friendship cools and quarrels heal, every reason on that side by its share
  const me = G.player; if (!me || (a !== me && b !== me)) return; const o = a === me ? b : a, m = G.relW && G.relW[o]; if (!m) return; const side = Object.keys(m).filter(n => m[n] * d < 0); let s = 0; for (const n of side) s += Math.abs(m[n]);
  const take = Math.min(s, Math.abs(d)), k = s ? 1 - take / s : 1; for (const n of side) { m[n] *= k; if (n !== REL_OLD && Math.abs(m[n]) < .05) { const x = m[n]; delete m[n]; m[REL_OLD] = (m[REL_OLD] || 0) + x; } } const rest = d + (d < 0 ? take : -take); if (rest) m[REL_OLD] = (m[REL_OLD] || 0) + rest;
}
const atWar = (a, b) => a !== b && (a === 'ind' || b === 'ind' || G.war[K(a, b)] !== undefined);
const allied = (a, b) => !!G.ally[K(a, b)];
const trading = (a, b) => !!G.trade[K(a, b)];
const vassalOf = (v, o) => G.fac[v] && G.fac[v].over === o;
const friendly = (a, b) => a === b || allied(a, b) || vassalOf(a, b) || vassalOf(b, a);
function vassalsOf(o) { const r = []; for (const id in G.fac) if (G.fac[id].alive && G.fac[id].over === o) r.push(id); return r; }
function partners(f) { let n = 0; for (const k in G.trade) { const [a, b] = k.split('|'); if ((a === f && alive(b)) || (b === f && alive(a))) n++; } return Math.min(n, 10); }
function log(msg, f, cls) { G.log.push({ t: G.turn, m: azText(msg), c: cls || '' }); if (G.log.length > 400) G.log.splice(0, 100); } // written as a loaded game would write it (migrate)
function plog(msg, cls) { log(msg, G.player, cls); G.notes.push({ m: azText(msg), c: cls || '' }); }
function news(title, text, major, id) { log(title + ' — ' + text, null, 'hist'); if (major) G.pend.push({ k: 'news', t: title, x: text, id: id || null }); else G.notes.push({ m: azText('<b>' + title + '.</b> ' + text), c: 'hist' }); }

// --- characters ---
const minor = c => c.role === 'ruler' && c.f === G.player && age(c) < 16; // the divan rules in a child's name, and rules worse
function cst(c, k) { let v = c[k] || 0; if (minor(c)) v = Math.floor(v / 2); for (const t of c.tr) { const e = TRAITS[t].e; if (e[k]) v += e[k]; } if (k === 'cmd' && hasTech(c.f, 'staff')) v += 1; return clamp(v, 0, 10); }
function ctr(c, k) { let v = 0; for (const t of c.tr) { const e = TRAITS[t].e; if (e[k]) v += e[k]; } return v; }
// The Nogais are Muslims and the Afghans no Qajars: the lists are as long as those of their culture, so the same throw of the dice names the same man
const NAMES_OF = {
  nog: [['Arslan', 'Mansur', 'Kelmembet', 'Adil', 'Batyr', 'Temir', 'Musa', 'Kasbulat', 'Murat', 'Islam', 'Jan-Mambet'], ['Bey', 'Murza', 'Murza', 'Bey', 'Mirza']],
  azd: [null, ['Khan', 'Mirza', 'Qoli Khan', 'Beg', 'Khan Ghilzai', 'Khan Hotak', 'Khan Kakar', 'Khan']],
};
const namesOf = f => { const N = NAMES[FACTIONS[f][3]], o = NAMES_OF[f]; return o ? [o[0] || N[0], o[1]] : N; };
function rndName(f) { // no two men of a realm bear one name, or the dead would seem to serve on
  const N = namesOf(f), a = pick(N[0]), b = pick(N[1]), i0 = N[0].indexOf(a), had = new Set(); for (const i in G.chars) if (G.chars[i].f === f) had.add(G.chars[i].n);
  for (let i = 0; i < N[0].length; i++) { const n = azText(N[0][(i0 + i) % N[0].length] + ' ' + b); if (!had.has(n)) return n; } return azText(a + ' ' + b); // in the spelling a loaded game would give it (migrate)
}
function mkChar(f, o) {
  o = o || {}; const id = 'c' + (G.nid++);
  const c = { id, n: o.n ? azText(o.n) : rndName(f), f, born: o.born || G.year - ri(22, 45), cmd: o.cmd != null ? o.cmd : ri(2, 6), adm: o.adm != null ? o.adm : ri(2, 6), cun: o.cun != null ? o.cun : ri(2, 6), tr: (o.tr || []).slice(), role: o.role || 'court', loy: o.fam ? 85 : ri(45, 80), xp: 0, lvl: 1, alive: true, fam: !!o.fam, army: null, gov: null, mis: null };
  if (!o.tr && rnd() < .5) c.tr.push(pick(['just', 'pious', 'greedy', 'drunk', 'schemer', 'cavm', 'mtnfox', 'defend', 'raider', 'ambit', 'loyal', 'merchant', 'cruel', 'builder']));
  G.chars[id] = c; return c;
}
function charsOf(f) { const r = []; for (const id in G.chars) { const c = G.chars[id]; if (c.f === f && c.alive) r.push(c); } return r; }
const ruler = f => G.chars[G.fac[f].ruler];
const age = c => G.year - c.born;
function freeChar(c) { if (c.army && G.armies[c.army]) G.armies[c.army].gen = null; c.army = null; if (c.gov != null && G.prov[c.gov].gov === c.id) G.prov[c.gov].gov = null; c.gov = null; c.mis = null; if (c.bey) { const b = beyById(c.bey); if (b && b.gov === c.id) b.gov = null; c.bey = null; } }
function setGeneral(c, a) { if (a.gen && G.chars[a.gen]) G.chars[a.gen].army = null; freeChar(c); a.gen = c.id; c.army = a.id; }
function setGovernor(c, p) { const s = G.prov[p]; if (s.gov && G.chars[s.gov]) G.chars[s.gov].gov = null; freeChar(c); s.gov = c.id; c.gov = p; }
function killChar(c, why) {
  if (!c || !c.alive) return; c.alive = false; const f = c.f, fs = G.fac[f]; freeChar(c);
  if (f === G.player) plog(`${comma(c.n)} ${why || 'has died'}.`, 'bad');
  if (fs && fs.alive && fs.ruler === c.id) succession(f, c);
  if (fs && fs.heir === c.id) fs.heir = null;
}
const heirFit = (f, c) => !!c && c.alive && c.f === f && c.role !== 'ruler' && !c.left && !(c.mis && c.mis.type === 'jail'); // not the dead, nor he who gave up the throne, nor a captive
function nextHeir(f, not) { const h = charsOf(f).filter(c => c.fam && c.id !== not && heirFit(f, c)).sort((a, b) => a.born - b.born)[0]; return h ? h.id : null; }
function enthrone(f, h, old) { // from now on he is known by his own name, and stands in the list of our rulers
  if (/, son of /.test(h.n)) { const was = h.n, l = (NAMES[FACTIONS[f][3]] || [0, []])[1], k = l.find(x => /^(xan|Khan)$/.test(x)); h.n = azText(h.n.split(',')[0] + (k ? ' ' + k : '')); if (old && old.n === h.n || f === G.player && reigns().some(r => r.n === h.n)) h.n = was; }
  if (f === G.player) reigns().push({ c: h.id, n: h.n, y: G.year });
}
function succession(f, old) {
  if (f === G.player) reigns();
  const fs = G.fac[f]; let cs = charsOf(f).filter(c => age(c) >= 15 && heirFit(f, c)), h = fs.heir && heirFit(f, G.chars[fs.heir]) ? G.chars[fs.heir] : null;
  if (!h) { const fam = cs.filter(c => c.fam); h = (fam.length ? fam : cs).sort((a, b) => (b.cmd + b.adm + b.cun) - (a.cmd + a.adm + a.cun))[0]; }
  let crisis = false;
  if (!h) { h = mkChar(f, { fam: 1 }); crisis = true; }
  else if (!h.fam) { crisis = true; h.fam = true; }
  const own = { qaj: /Q[a-z]+$/, znd: /Z.nd$/ }[f]; if (crisis && own && !own.test(h.n)) { const s = NAMES.ir[1].find(n => own.test(n)), a = h.n.split(' ')[0]; h.n = (/^Qacar/.test(a) ? pick(NAMES.ir[0]) : a) + ' ' + s; h.n = azText(h.n); } // a stranger may take the throne, but it stays the throne of that house. The "Qacar Sərdar" of the scripted wars is a post, not a name: he gets one
  fs.ruler = h.id; fs.heir = null; h.role = 'ruler'; h.loy = 100; h.mis = null; h.guard = 0; if (h.bey) { const b = beyById(h.bey); if (b) b.gov = null; h.bey = null; } if (h.gov != null) { G.prov[h.gov].gov = null; h.gov = null; }
  fs.heir = nextHeir(f, h.id);
  if (crisis) for (const p of provsOf(f)) G.prov[p].order = Math.max(0, G.prov[p].order - 20);
  for (const c of charsOf(f)) if (!c.fam) c.loy = clamp(c.loy - (crisis ? 20 : 8) + cst(h, 'cun'), 0, 100);
  const msg = `${old ? comma(old.n) + ' is dead. ' : ''}${comma(h.n)} is the new ${titleOf(f)} of ${landName(f)}.`;
  enthrone(f, h, old);
  if (f === G.player) { const kid = age(h) < 16, reg = kid && charsOf(f).filter(c => c.id !== h.id && age(c) >= 16).sort((a, b) => (b.fam ? 5 : 0) + b.adm - (a.fam ? 5 : 0) - a.adm)[0]; G.pend.push({ k: crisis ? 'crisis' : 'news', t: 'A New Ruler', c: h.id, x: msg + (kid ? ` ${age(h) < 2 ? 'The child is still in the cradle' : 'The child is ' + age(h) + ' years old'}: ${reg ? reg.n + ' and the divan rule' : 'the divan rules'} in his name until he is sixteen, and until then only half of his gifts count.` : '') }); } else log(msg);
}

// ===================== NEW GAME =====================
function newGame(player, diff, seed) {
  G = { v: 3, vill: W.vill.map(() => ({ l: 1, d: 0 })), turn: 0, year: 1748, season: 0, player, diff: diff == null ? 1 : diff, seed: seed || (Date.now() & 0x7fffffff), nid: 1, prov: [], fac: {}, chars: {}, armies: {}, rel: {}, war: {}, swar: {}, ally: {}, trade: {}, truce: {}, sq: {}, ws: {}, log: [], notes: [], pend: [], reports: [], ev: {}, flags: {}, over: null };
  for (const id in FACTIONS) {
    const Fd = FACTIONS[id];
    G.fac[id] = { id, alive: id !== 'azd', gold: 0, know: 0, pres: 0, tech: {}, tp: {}, res: null, tax: 50, ruler: null, heir: null, over: null, cap: Fd[4] ? pid(Fd[4]) : -1, spec: -1, q: {}, st: { wins: 0, losses: 0, vs: {}, taken: 0 }, lastWar: -99, marr: {} };
    for (const t of (START_TECH[Fd[3]] || [])) G.fac[id].tech[t] = 1;
  }
  G.fac.ind.cap = -1;
  W.P.forEach((P, i) => {
    const b = {}, f = P.o0, cap = G.fac[f].cap === i;
    if (FORT0[P.key]) b.fort = FORT0[P.key];
    if (cap) { b.fort = Math.max(b.fort || 0, 1); b.market = 1; b.faith = 1; b.barracks = 1; b.court = 1; }
    if (P.pop0 >= 9) b.market = Math.max(b.market || 0, 1);
    if (P.pop0 >= 12) { b.faith = 1; b.barracks = Math.max(b.barracks || 0, 1); b.works = 1; }
    if (P.pop0 >= 18) b.market = 2;
    if (P.pop0 >= 14) b.school = 1;
    if (GREAT[f] && (cap || b.fort >= 2)) { b.barracks = 2; b.stable = 1; }
    G.prov.push({ o: f, pop: P.pop0, order: 65, b, q: null, siege: null, gov: null, conq: 0, prevO: null, gdm: 0, rec: 0 });
  });
  for (const r of REL0) G.rel[K(r[0], r[1])] = r[2];
  if (player) { G.relW = {}; G.relFull = 1; for (const r of REL0) relNote(r[0], r[1], r[2], REL_OLD); }
  for (const id in FACTIONS) {
    if (id === 'ind' || id === 'azd') continue;
    const fs = G.fac[id], Fd = FACTIONS[id], ps = provsOf(id), tp = ps.reduce((s, p) => s + G.prov[p].pop, 0);
    fs.gold = Math.round(150 + tp * 3);
    const R = RULERS[id], rc = mkChar(id, { n: R[0], born: R[1], cmd: R[2], adm: R[3], cun: R[4], tr: R[5], role: 'ruler', fam: 1 }); fs.ruler = rc.id; rc.loy = 100;
    let n = clamp(Math.round(tp / 9) + 2, 3, 13); if (GREAT[id]) n = 9;
    const a = mkArmy(id, fs.cap, START_ARMY[Fd[3]].slice(0, n)); setGeneral(rc, a);
    if (id === 'rus') { mkArmy('rus', pid('Kizlyar'), ['line', 'cossack', 'cossack', 'line', 'fart']); mkArmy('rus', pid('Cherkassk'), ['cossack', 'cossack', 'cossack', 'line']); }
    if (id === 'ott') { mkArmy('ott', pid('Kars'), ['jan', 'levend', 'sipahi', 'levend', 'ocan']); mkArmy('ott', pid('Akhaltsikhe'), ['jan', 'levend', 'sipahi', 'levend']); mkArmy('ott', pid('Van'), ['levend', 'kurd', 'kurd', 'jan']); mkArmy('ott', pid('Mosul'), ['levend', 'kurd', 'sipahi', 'jan']); mkArmy('ott', pid('Trabzon'), ['levend', 'jan', 'levend']); }
    if (n >= 9 && !GREAT[id]) mkChar(id, {});
  }
  for (const id in NATION) if (natV(id, 'gold')) F(id).gold += natV(id, 'gold');
  if (player && G.diff === 0) F(player).gold += 300;
  scriptChars(); govInit(); for (const id in FACTIONS) if (id !== 'ind') cultOf(id); estSettle(); if (player) { reigns(); yearBook(); }
  return G;
}
// sons and grandsons of the house that rules in 1748: at the player's court they are seen from the cradle, not only from the year history first needs them
const BLOOD = { kal: [1744], ime: [1735], min: [1735], qaj: [1742], tal: [1747], gan: [1748], geo: [1746], gaz: [1744], ava: [1761], kar: [1763] };
function scriptChars() {
  for (const s of CHAR_SCRIPT) {
    const f = s[1], fs = G.fac[f]; if (!fs.alive || (G.kids && G.kids[s[2]])) continue;
    if (f === G.player && s[0] > G.year && s[8] === 'heir' && (BLOOD[f] || []).includes(s[3]) && G.year === Math.max(1748, s[3])) {
      (G.kids = G.kids || {})[s[2]] = 1; const c = mkChar(f, { n: s[2], born: s[3], cmd: s[4], adm: s[5], cun: s[6], tr: s[7], fam: true }); if (!fs.heir) fs.heir = c.id; if (G.turn > 0) plog(`A son is born to our house: ${c.n}.`, 'good'); continue;
    }
    if (s[0] !== G.year) continue;
    const c = mkChar(f, { n: s[2], born: s[3], cmd: s[4], adm: s[5], cun: s[6], tr: s[7], fam: s[8] === 'heir' });
    if (s[8] === 'heir') fs.heir = c.id; else c.loy = 90;
    if (f === G.player && G.turn > 0) plog(`${c.n} joins your court${s[8] === 'heir' ? ' as heir' : ''}.`, 'good');
  }
}

// ===================== ARMIES =====================
function mkArmy(f, p, types) {
  const id = 'a' + (G.nid++), a = { id, f, p, units: types.map(t => ({ t, men: 100, xp: 0 })), gen: null, mp: 0, st: 0, dest: null, tag: null, x: W.P[p].x, y: W.P[p].y, city: p };
  a.mp = armyMP(a); G.armies[id] = a; return a;
}
function armyMP(a) {
  if (!a.units.length) return 0; let allCav = true, art = false; for (const u of a.units) { const c = UNITS[u.t].c; if (c !== 'cav') allCav = false; if (c === 'art') art = true; }
  const g = a.gen && G.chars[a.gen]; let mp = (allCav ? 120 : 82) - (art ? 8 : 0) + (hasTech(a.f, 'staff') ? 10 : 0) + (g && ctr(g, 'logis') ? 12 : 0) + natV(a.f, 'mp') + estMarch(a.f);
  return Math.round(mp * (G.season === 3 && !natV(a.f, 'winter') ? .85 : 1));
}
let armyFell = false; // an army of ours was destroyed in the season now ending; endTurn clears it and reads it
function destroyArmy(a, why) {
  if (a.f === G.player) armyFell = true;
  const g = a.gen && G.chars[a.gen], dead = g && why === 'captured' && rnd() < .4; if (g) g.army = null;
  if (a.f === G.player) armyGone(a, why, g, dead); if (dead) killChar(g, 'was captured and put to death');
  delete G.armies[a.id];
}
function armyGone(a, why, g, dead) { // an army of ours is gone though men of it are still alive: how many, where, and what has become of the general
  const n = a.units.reduce((s, u) => s + Math.max(0, Math.round(u.men)), 0); if (!n) return; const at = W.P[a.p].name;
  plog((why === 'captured' ? `${n === 1 ? 'The last man of our army has laid down his' : n + ' of our men have laid down their'} arms at ${at}: there was no way of retreat.` : `The last ${n === 1 ? 'man' : n + ' men'} of our army near ${at} went home: too few to be an army any longer.`) + (g && !dead ? ` ${g.n} got away and is back at court.` : ''), 'bad');
}
function mergeArmies(p, f) {
  const as = armiesAt(p).filter(a => a.f === f && !a.tag && !a.join); if (as.length < 2) return;
  as.sort((x, y) => y.units.length - x.units.length); const main = as[0];
  for (let i = 1; i < as.length; i++) { const b = as[i]; if (main.units.length + b.units.length > armyMax(f)) { if (f === G.player && main.units.length < armyMax(f)) { main.units.push(...b.units.splice(0, armyMax(f) - main.units.length)); } continue; } main.units.push(...b.units); const g = b.gen && G.chars[b.gen]; if (g) { const mg = main.gen && G.chars[main.gen]; if (!mg || cst(g, 'cmd') > cst(mg, 'cmd')) setGeneral(g, main); else g.army = null; } main.mp = Math.min(main.mp, b.mp); rejoin(b.id, main.id); delete G.armies[b.id]; }
}
function uStr(u) { const T = UNITS[u.t]; return u.men / 100 * (T.m + T.f * .9 + T.ch * .3 + T.d * .8) * (1 + .05 * (u.xp || 0)); }
function aStr(a) { let s = 0; for (const u of a.units) s += uStr(u); const g = a.gen && G.chars[a.gen]; return s * (1 + (g ? cst(g, 'cmd') : 2) * LEAD.cmd); }
function fStr(f) { let s = 0; for (const a of armiesOf(f)) s += aStr(a); return s + nProv(f) * 2.5 + clamp(F(f).gold, 0, 600) / 60; }
function garrison(p) {
  const s = G.prov[p], P = W.P[p], fort = s.b.fort || 0, cul = FACTIONS[s.o === 'ind' ? P.o0 : s.o][3], us = [];
  const base = { dg: 'high', nc: 'high', ge: 'mount', st: 'kalm', ru: 'line', ot: 'levend' }[cul] || 'levy';
  const n = 1 + Math.floor(s.pop / 7) + fort + (s.o === 'ind' ? 1 : 0), men = Math.round(100 * (1 - s.gdm) * clamp(s.order / 60, .5, 1));
  for (let i = 0; i < n; i++) us.push({ t: i % 3 === 2 && fort ? (cul === 'ru' ? 'line' : cul === 'ot' ? 'jan' : 'tuf') : base, men, xp: 0, gar: 1 });
  if (fort >= 3) us.push({ t: cul === 'ru' ? 'fart' : cul === 'ot' ? 'ocan' : 'zam', men, xp: 0, gar: 1 });
  return us;
}
function wallMul(p, sgp) { const s = G.prov[p], fort = s.b.fort || 0; if (!fort) return 1; let w = (1.35 + .45 * fort) * (hasTech(s.o, 'bastion') ? 1.2 : 1); return Math.max(1.15, w - sgp * .05); }
function defStr(p, vs) { // estimated strength an attacker must beat
  const s = G.prov[p]; let g = 0; for (const u of garrison(p)) g += uStr(u);
  let st = g * wallMul(p, 0) * 1.1;
  for (const a of armiesAt(p)) if (a.f !== vs && (a.f === s.o || friendly(a.f, s.o)) && atWar(a.f, vs)) st += aStr(a) * (s.b.fort ? 1.3 : 1);
  return st;
}
function hasPass(a, b) { return !!G.pass && G.pass[K(a, b)] > G.turn; } // a paid right of passage through a neighbour's land
function canEnter(f, p) { const o = G.prov[p].o; return o === f || atWar(f, o) || friendly(f, o) || hasPass(f, o); }
function hostileTo(f, p) { return atWar(f, G.prov[p].o); }

// ---- battle ----
function mkSide(f, armies, extra) {
  const units = []; let gen = null;
  for (const a of armies) { for (const u of a.units) units.push(u); const g = a.gen && G.chars[a.gen]; if (g && (!gen || cst(g, 'cmd') > cst(gen, 'cmd'))) gen = g; }
  if (extra) units.push(...extra);
  return { f, armies, units, gen, men0: units.reduce((s, u) => s + u.men, 0), st: armies[0] ? armies[0].st : 0 };
}
// What each arm is for (RUL-70): foot stands against horse, horse rides down guns, guns tear into close ranks of foot. A side deals more by its share of the one arm times the enemy's share of the arm it answers. All the numbers are here; zeros give the old battle back
const ROLE = { pikes: .3, overrun: 2.5, shot: 2.5,
  open: { s: 1, p: 1, d: 1, h: .4, f: .25, m: .15 }, // where horse can get at guns; never at walls
  range: { s: 1, p: 1, d: 1, h: .8, f: .5, m: .5 } }; // where guns find the foot in the open
// Who leads (RUL-71): a point of Command counts for less than it did and a gift for more, each only in its own kind of battle, so that no one general is the best everywhere. All the numbers are here; cmd .05, storm .2 and no gifts give the old ones back
const LEAD = { cmd: .03, storm: .3, gift: {
  cavm: [{ cav: .35 }, '+35% cavalry strength'], gunner: [{ art: .4, fire: .1 }, '+40% artillery, +10% musket fire'], mtnfox: [{ mtn: .3 }, '+30% in hills and mountains'],
  siegem: [{ siege: 2 }, 'Sieges 2 seasons shorter, +30% in assaults'], defend: [{ def: .28 }, '+28% when defending'], raider: [{ atk: .25, loot: 1 }, '+25% when attacking, double loot'] } };
for (const t in LEAD.gift) { TRAITS[t].e = LEAD.gift[t][0]; TRAITS[t].d = LEAD.gift[t][1]; }
const plusPct = x => '+' + Math.round(x * 100) + '%', plusMinus = x => (x < 0 ? '−' : '+') + Math.abs(x);
function giftsSaid(g, units, ter, o, att) { // what the gifts of a general add, in words. With no ter there is no battle yet: every gift is named, with where it works; with one, only those that work in this battle
  const r = [], v = k => ctr(g, k), n = c => units.filter(u => UNITS[u.t].c === c).length, arm = (k, c, name) => { if (!v(k)) return; const m = n(c); if (m) r.push(`${name} ${plusPct(v(k))}` + (ter ? '' : ` (${m} of ${units.length} units)`)); else if (!ter) r.push(`no ${name} for his gift`); };
  arm('cav', 'cav', 'horse'); arm('art', 'art', 'guns'); if (v('fire') && n('inf')) r.push('muskets ' + plusPct(v('fire')));
  if (v('mtn') && (!ter || ter === 'm' || ter === 'h')) r.push((ter ? 'on this high ground ' : 'in hills and mountains ') + plusPct(v('mtn')));
  if (v('atk') && (!ter || att)) r.push('attacking ' + plusPct(v('atk'))); if (v('def') && (!ter || !att)) r.push('defending ' + plusPct(v('def')));
  if (v('siege') && (!ter || (att && o.assault))) r.push('storming ' + plusPct(LEAD.storm));
  if (v('night')) r.push('first clash ' + plusPct(v('night'))); if (v('mor')) r.push(`morale ${plusMinus(v('mor'))}`); if (v('dread')) r.push(`enemy morale ${plusMinus(-v('dread'))}`);
  return r;
}
// The rules of one battle, apart from what comes of it: the battle itself, the forecast before it and the account after it all count by them. `no` names the causes laid aside, to see how much each one weighed. On paper a unit may stand for u.k units exactly like it
function fightRules(A, D, p, o, no) {
  no = no || {}; const s = G.prov[p], ter = W.P[p].ter, winter = G.season === 3, tal = (g, k) => no.talent ? 0 : ctr(g, k), led = S => S.gen ? cst(S.gen, 'cmd') : 2, cmdOf = S => no.command ? (led(A) + led(D)) / 2 : led(S), st = S => no.stance ? 0 : S.st;
  let sgp = 0; for (const u of A.units) sgp += (UNITS[u.t].sg || 0) * menIn(u) / 100;
  const wall = o.assault && !no.walls ? wallMul(p, sgp + (A.gen ? tal(A.gen, 'siege') * 2 : 0)) : 1;
  let even = null; if (no.arms) { even = { c: '', m: 0, f: 0, ch: 0, d: 0, mo: 0 }; let n = 0; for (const S of [A, D]) for (const u of S.units) { const T = UNITS[u.t]; n += menIn(u); for (const k of ['m', 'f', 'ch', 'd', 'mo']) even[k] += T[k] * menIn(u); } for (const k of ['m', 'f', 'ch', 'd', 'mo']) even[k] /= n || 1; }
  const of = u => even || UNITS[u.t];
  const sideMul = (S, att) => {
    const g = S.gen; let m = 1 + cmdOf(S) * LEAD.cmd;
    if (g) { if (att) m += tal(g, 'atk'); else m += tal(g, 'def'); if (ter === 'm' || ter === 'h') m += tal(g, 'mtn'); if (o.assault && att && tal(g, 'siege')) m += LEAD.storm; }
    if (att && winter && ter === 'm' && !no.winter) m -= .15;
    if (st(S) === 1) m += .12; if (st(S) === 2) m -= .08;
    if (!no.arts) m += advLvl(S.f, 'a_arms') * .03;
    return m;
  };
  const mA = sideMul(A, true), mD = sideMul(D, false);
  const terCav = { m: .6, h: .85, f: .7, s: 1.2, p: 1.05, d: 1 }[ter], terDef = no.ground ? 1 : { m: 1.25, h: 1.12, f: 1.1, s: 1, p: 1, d: 1 }[ter];
  const share = S => { const n = { inf: 0, cav: 0, art: 0 }; let all = 0; for (const u of S.units) { const m = Math.max(0, menIn(u)); n[UNITS[u.t].c] += m; all += m; } for (const c in n) n[c] /= all || 1; return n; };
  const roles = (S, att) => { const m = share(S), e = share(att ? D : A); return 1 + (no.pikes ? 0 : ROLE.pikes * m.inf * e.cav) + (no.overrun || o.assault ? 0 : ROLE.overrun * m.cav * e.art * ROLE.open[ter]) + (no.shot || (o.assault && att) ? 0 : ROLE.shot * m.art * e.inf * ROLE.range[ter]); };
  const dmgOf = (S, att, r, roll) => {
    const g = S.gen; let tot = 0; const ga = no.arts ? 0 : artBonus(S.f, 'hartil', 'art'), fd = no.arts ? 0 : artBonus(S.f, 'nizam', 'inf'), fl = hasTech(S.f, 'flint') && !no.arts ? 1.1 : 1, dr = hasTech(S.f, 'drill') && !no.arts ? 1.15 : 1;
    for (const u of S.units) {
      if (u.men <= 0) continue; const c0 = UNITS[u.t].c, T = of(u), n = menIn(u) / 100, xm = 1 + .05 * (no.seasoned ? 0 : u.xp || 0);
      let fire = T.f * n * xm, mel = (T.m + (r === 0 ? T.ch : 0)) * n * xm;
      if (c0 === 'cav') { let c = (no.horse ? 1 : terCav * (o.assault ? (att ? .35 : .6) : 1)) * (1 + (g ? tal(g, 'cav') : 0)); fire *= c; mel *= c; }
      else if (c0 === 'art') { fire *= (1 + ga) * (ter === 'm' && !no.arms ? .75 : 1) * (1 + (g ? tal(g, 'art') : 0)) * (o.assault && !att && !no.arms ? 1.2 : 1); mel *= no.arms ? 1 : .3; }
      else { fire *= fl * dr * (1 + fd) * (1 + (g ? tal(g, 'fire') : 0)); mel *= 1 + fd; }
      tot += fire * (r === 0 ? 1.1 : .75) + mel * (r === 0 ? .6 : 1);
    }
    return tot * roles(S, att) * (att ? mA : mD) * roll * (r === 0 && g ? 1 + tal(g, 'night') : 1);
  };
  const avgDef = S => { let d = 0, m = 0; for (const u of S.units) { d += of(u).d * menIn(u); m += menIn(u); } return m ? d / m : 1; };
  const mor = (S, E, def) => {
    let m = 0, n = 0; for (const u of S.units) { m += of(u).mo * menIn(u); n += menIn(u); } m = n ? m / n : 3;
    if (S.gen) m += tal(S.gen, 'mor'); if (E.gen) m -= tal(E.gen, 'dread'); if (hasTech(S.f, 'drill') && !no.arts) m += 1;
    return .1 + m * .04 + cmdOf(S) * .01 + (def && s.o === S.f && !no.home ? .03 : 0) + (def && o.assault && !no.walls ? .15 : 0) + (st(S) === 2 ? .04 : 0);
  };
  const lossD = da => da * 3.2 / (avgDef(D) * wall * terDef * (st(D) === 2 ? 1.12 : st(D) === 1 ? .92 : 1)), lossA = dd => dd * 3.2 / (avgDef(A) * (st(A) === 2 ? 1.1 : st(A) === 1 ? .92 : 1));
  return { wall, dmgOf, lossD, lossA, tA: mor(A, D, false), tD: mor(D, A, true) };
}
const menIn = u => u.k ? u.men * u.k : u.men, menOf = S => S.units.reduce((t, u) => t + Math.max(0, menIn(u)), 0);
function hitSide(S, cas) { const w = u => u.men * (UNITS[u.t].c === 'art' ? .4 : UNITS[u.t].c === 'inf' ? 1.2 : 1), tm = S.units.reduce((t, u) => t + w(u) * (u.k || 1), 0); if (tm <= 0) return; for (const u of S.units) { const left = Math.max(0, u.men - cas * w(u) / tm); u.men = u.soft ? left : Math.round(left); } }
function clash(R, A, D, roll) { // the fighting itself, until one side breaks; roll gives the luck of each blow
  const a0 = menOf(A), d0 = menOf(D); let win = null, rounds = 0;
  for (let r = 0; r < 8 && !win; r++) {
    rounds++; const da = R.dmgOf(A, true, r, .85 + roll() * .3), dd = R.dmgOf(D, false, r, .85 + roll() * .3);
    hitSide(D, R.lossD(da)); hitSide(A, R.lossA(dd));
    const la = 1 - menOf(A) / a0, ld = 1 - menOf(D) / d0, ba = la >= R.tA, bd = ld >= R.tD;
    if (ba && bd) win = la / R.tA > ld / R.tD ? 'D' : 'A'; else if (ba) win = 'D'; else if (bd) win = 'A';
  }
  if (!win) win = (1 - menOf(A) / a0) / R.tA > (1 - menOf(D) / d0) / R.tD ? 'D' : 'A';
  return { win, rounds };
}
function chase(Wn, Ls, ter, o) { // the horse rides down those who flee, half of their guns are lost
  let cav = 0; for (const u of Wn.units) if (UNITS[u.t].c === 'cav') cav += menIn(u);
  hitSide(Ls, Math.min(menOf(Ls) * .35, cav * .25 * (ter === 'm' || o.assault ? .4 : 1)));
  for (const u of Ls.units) if (UNITS[u.t].c === 'art') u.men = Math.round(u.men * .5);
}
function battle(A, D, p, o) {
  o = o || {}; const P = W.P[p], ter = P.ter, R = fightRules(A, D, p, o), wall = R.wall, why = A.f === G.player || D.f === G.player ? battleWhy(A, D, p, o) : null;
  const before = S => S.units.map(u => ({ t: u.t, men: u.men, gar: u.gar }));
  const bA = before(A), bD = before(D), a0 = menOf(A), d0 = menOf(D), cmA = A.gen ? cst(A.gen, 'cmd') : 0, cmD = D.gen ? cst(D.gen, 'cmd') : 0, { win, rounds } = clash(R, A, D, rnd); // command as it was in the battle: a general may learn from it
  const Wn = win === 'A' ? A : D, Ls = win === 'A' ? D : A; chase(Wn, Ls, ter, o);
  const lostA = a0 - menOf(A), lostD = d0 - menOf(D);
  // xp, cleanup
  const fin = (S, won) => {
    const dx = S.gen && ctr(S.gen, 'xp') ? 2 : 1;
    for (const u of S.units) if (u.men > 0 && (won || rnd() < .5)) u.xp = Math.min(6, (u.xp || 0) + dx);
    for (const a of S.armies) { a.units = a.units.filter(u => u.men >= 12); }
    const g = S.gen; if (g) {
      g.xp += won ? 3 + (S.men0 < (S === A ? d0 : a0) ? 2 : 0) : 1;
      if (rnd() < (won ? .03 : .11) * (ctr(g, 'risk') ? 1.8 : 1)) { S.genDied = g.n; killChar(g, 'fell in battle at ' + P.name); }
      else { if (won && rnd() < .12 && !g.tr.includes('vict') && G.fac[g.f].st.wins >= 3) g.tr.push('vict'); if (!won && rnd() < .08 && !g.tr.includes('scar')) g.tr.push('scar'); levelUp(g); }
    }
  };
  fin(A, win === 'A'); fin(D, win === 'D');
  const wf = Wn.f, lf = Ls.f;
  if (G.fac[wf] && wf !== 'ind') { const st = G.fac[wf].st; st.wins++; st.vs[lf] = (st.vs[lf] || 0) + 1; G.fac[wf].pres += 1 + Math.floor(Ls.men0 / 600); }
  if (G.fac[lf] && lf !== 'ind') G.fac[lf].st.losses++;
  if (wf !== 'ind' && lf !== 'ind') { const k = wf + '>' + lf; G.ws[k] = (G.ws[k] || 0) + (win === 'A' ? lostD : lostA) / 100 + 2; captureKnowhow(wf, lf); }
  const rep = { p, t: G.turn, date: dateStr(), assault: !!o.assault, win, rounds, A: { f: A.f, gid: A.gen ? A.gen.id : null, gen: A.gen ? A.gen.n : null, cmd: cmA, died: A.genDied, b: bA, a: A.units.map(u => u.men), m0: a0, lost: lostA }, D: { f: D.f, gid: D.gen ? D.gen.id : null, gen: D.gen ? D.gen.n : null, cmd: cmD, died: D.genDied, b: bD, a: D.units.map(u => u.men), m0: d0, lost: lostD }, wall }; if (why) rep.why = why;
  if (A.f === G.player || D.f === G.player) G.reports.push(rep);
  log(`Battle of ${P.name}: ${fname(wf)} defeated ${fname(lf)} (${a0} vs ${d0} men).`, null, 'war');
  return rep;
}
// ---------- the account after the battle and the forecast before it ----------
const WAR_CAUSES = ['numbers', 'arms', 'walls', 'ground', 'horse', 'pikes', 'overrun', 'shot', 'command', 'talent', 'arts', 'seasoned', 'stance', 'winter', 'home'];
function battleWhy(A, D, p, o, odds) { // what weighs in this battle: [['paper', who wins such a battle more often than not, the balance], [cause, weight] ...], the heaviest cause first, + for the attacker. A weight is how far the balance moves when the cause is laid aside
  const a0 = menOf(A), d0 = menOf(D); if (!a0 || !d0) return [];
  const bal = no => { const R = fightRules(A, D, p, o, no), blow = (S, att) => R.dmgOf(S, att, 0, 1) + R.dmgOf(S, att, 1, 1); return Math.log(Math.max(1e-9, R.lossD(blow(A, true))) / d0 / R.tD) - Math.log(Math.max(1e-9, R.lossA(blow(D, false))) / a0 / R.tA); };
  const paper = (odds === undefined ? battleOdds(A, D, p, o) : odds) >= .5, all = bal(), out = [['paper', paper ? 1 : -1, all]]; for (const c of WAR_CAUSES) out.push([c, c === 'numbers' ? 2 * Math.log(a0 / d0) : all - bal({ [c]: 1 })]);
  return [out[0]].concat(out.slice(1).filter(x => Math.abs(x[1]) > .02).sort((x, y) => Math.abs(y[1]) - Math.abs(x[1])));
}
const battleOdds = (A, D, p, o, n) => onPaper(A, D, p, o, n).odds;
function onPaper(A, D, p, o, n) { // the share of such battles the attacker wins and the men he loses in one of them on the average, fought n times on paper: nothing in the game changes, its dice included
  if (!D.units.length || !menOf(D)) return { odds: 1, lost: 0 }; if (!A.units.length || !menOf(A)) return { odds: 0, lost: 0 }; let x = 12345, w = 0, lost = 0; const roll = () => { x = Math.imul(x, 1103515245) + 12345 & 0x7fffffff; return (x >>> 8) / 0x800000; };
  // like units fight as one, so that a window opens at once: blows and losses go by the number of men, so the sums are the same. In a great army the odd ones of one arm are joined too, and then lose men by fractions
  const put = (l, key, u, soft) => { const q = l[key] || (l[key] = { t: u.t, men: 0, xp: 0, k: 0, soft }), n = q.men * q.k, m = u.men * (u.k || 1); q.k += u.k || 1; q.xp = (q.xp * n + (u.xp || 0) * m) / (n + m); q.men = (n + m) / q.k; };
  const copy = S => { let l = {}; for (const u of S.units) if (u.men > 0) put(l, u.t + ' ' + u.men, u); if (Object.keys(l).length > 14) { const g = {}; for (const k in l) if (l[k].k > 2) g[k] = l[k]; else put(g, l[k].t, l[k], true); l = g; } return Object.assign({}, S, { units: Object.values(l) }); },
    R0 = [copy(A), copy(D)], men = R0.map(S => S.units.map(u => u.men)), R = fightRules(R0[0], R0[1], p, o || {}), m0 = menOf(R0[0]);
  n = n || 200; // forty alike settle the matter
  for (let i = 0; i < n; i++) { if (i === 40 && (w === 0 || w === 40)) return { odds: w / 40, lost: lost / 40 }; R0.forEach((S, k) => S.units.forEach((u, m) => { u.men = men[k][m]; })); const won = clash(R, R0[0], R0[1], roll).win === 'A'; if (won) w++; chase(R0[won ? 0 : 1], R0[won ? 1 : 0], W.P[p].ter, o || {}); lost += m0 - menOf(R0[0]); } return { odds: w / n, lost: lost / n };
}
const thou = n => String(n).replace(/\d{4,}/g, d => d.replace(/\B(?=(\d{3})+$)/g, ',')); // 4,000, as everywhere in the windows; "about 4000" too
function battleTold(R, most) { // the account in words, for the player's side: { luck, for: [[cause, words]], against: [[cause, words]], text }, the heaviest cause first; `for` is what spoke for the winner
  const mine = R.D.f === G.player ? R.D : R.A, his = mine === R.A ? R.D : R.A, us = mine === R.A ? 1 : -1, ter = W.P[R.p].ter, gn = S => S.gen ? S.cmd : 'no general', side = (v, a, b) => v * us > 0 ? a : b;
  const horse = R.assault ? 'horsemen are of little use at a wall' : { m: 1, h: 1, f: 1 }[ter] ? 'horsemen are of little use on such ground' : 'the open ground suited horsemen', suited = /suited/.test(horse);
  const say = { numbers: v => side(v, `we were more, ${thou(mine.m0)} against ${thou(his.m0)}`, `they were more, ${thou(his.m0)} against ${thou(mine.m0)}`), arms: v => side(v, 'our troops were of a better kind', 'their troops were of a better kind'), walls: v => side(v, `our walls broke the force of the assault${R.wall > 1 ? ` (blows on us ${R.wall.toFixed(1)} times weaker)` : ''}`, `the walls broke the force of our assault${R.wall > 1 ? ` (blows on them ${R.wall.toFixed(1)} times weaker)` : ''}`),
    ground: v => side(v, 'we held the high or wooded ground', 'they held the high or wooded ground'), horse: v => `${horse}, and ${side(v, suited, !suited) ? 'we' : 'they'} relied on them more`, command: v => side(v, `our command was better${his.dark ? '' : ` (${gn(mine)} against ${gn(his)})`}`, `their command was better${his.dark ? '' : ` (${gn(his)} against ${gn(mine)})`}`),
    pikes: v => side(v, 'our foot stood firm against their horse', 'their foot stood firm against our horse'), overrun: v => side(v, 'our horse got in among their guns', 'their horse got in among our guns'), shot: v => side(v, 'our guns tore into their close ranks of foot', 'their guns tore into our close ranks of foot'),
    talent: v => side(v, 'the gifts of the generals favoured us', 'the gifts of the generals favoured them'), arts: v => side(v, 'our men had better muskets and drill', 'their men had better muskets and drill'), seasoned: v => side(v, 'our men had seen more battles', 'their men had seen more battles'), stance: v => side(v, 'our order of battle was the better one', 'their order of battle was the better one'),
    winter: v => side(v, 'they attacked through mountain snow', 'we attacked through mountain snow'), home: v => side(v, 'our men stood on their own land', 'their men stood on their own land') };
  const w = R.win === 'A' ? 1 : -1, L = (R.why || []).filter(c => say[c[0]]), pick = s => L.filter(c => c[1] * w * s > 0).map(c => [c[0], say[c[0]](c[1])]), f = pick(1).slice(0, 3), g = pick(-1).slice(0, most || 2), luck = !!R.why && !!R.why[0] && R.why[0][1] * w < 0, cap = x => x ? x[0].toUpperCase() + x.slice(1) + '.' : '';
  const text = (luck ? 'Courage and luck: on paper it should have gone the other way. ' : '') + (luck && g.length ? `Against the victor: ${g.map(c => c[1]).join('; ')}. ` + (f.length ? `For him: ${f.map(c => c[1]).join('; ')}.` : '') : cap(f.map(c => c[1]).join('; ')) + (g.length ? ` Against that, ${g.map(c => c[1]).join('; ')}.` : ''));
  return { luck, for: f, against: g, text: text.trim() || 'The sides were even: courage and luck decided.' };
}
const foesAt = (p, f) => armiesAt(p).filter(b => (b.f === G.prov[p].o || friendly(b.f, G.prov[p].o)) && atWar(b.f, f) && b.f !== 'ind');
const strOf = l => l.reduce((t, b) => t + aStr(b), 0);
function stormSides(p, f, a) { return { kind: 'storm', p, o: { assault: true }, As: armiesAt(p).filter(b => b.f === f && b !== a).concat(a || []), Ds: foesAt(p, f), gar: garrison(p), his: defStr(p, f) }; }
function marchSides(a, tgt, blind) { // who will meet whom if the army a goes against { army: id } or { city: p } and finds there what stands there now. kind: 'field' a battle, 'town' a battle for a town without walls, 'out' they come out to meet us, 'siege' they stay behind the walls and we may storm them. blind: count only the garrison
  const f = a.f; if (tgt.army != null) { const b = G.armies[tgt.army], As = [a], Ds = [b]; for (const id in G.armies) { const c = G.armies[id]; if (c === a || c === b || c.city != null || Math.hypot(c.x - b.x, c.y - b.y) > 26) continue; if (c.f === f || (friendly(c.f, f) && atWar(c.f, b.f))) As.push(c); else if (c.f === b.f || (friendly(c.f, b.f) && atWar(c.f, f))) Ds.push(c); } return { kind: 'field', p: b.p, o: {}, As, Ds, his: strOf(Ds) }; }
  const p = tgt.city, s = G.prov[p], As = armiesAt(p).filter(b => b !== a && (b.f === f || (friendly(b.f, f) && atWar(b.f, s.o)))).concat(a), Ds = blind ? [] : foesAt(p, f), dS = strOf(Ds), all = { p, As, Ds, gar: garrison(p), his: defStr(p, f) - (blind ? strOf(foesAt(p, f)) * (s.b.fort ? 1.3 : 1) : 0) };
  if (!s.b.fort) return Object.assign(all, { kind: 'town', o: {} }); if (dS === 0 || dS < strOf(As) * .8 || Ds[0].st === 2) return Object.assign(all, { kind: 'siege', o: { assault: true } }); return { kind: 'out', p, o: {}, As, Ds, his: dS };
}
const sidesOf = (Z, f) => [mkSide(f, Z.As), mkSide(Z.gar ? G.prov[Z.p].o : Z.Ds[0].f, Z.Ds, Z.gar)];
function marchOdds(a, tgt) { const Z = marchSides(a, tgt), [A, D] = sidesOf(Z, a.f); return { kind: Z.kind, my: strOf(Z.As), his: Z.his, ...onPaper(A, D, Z.p, Z.o) }; } // { kind, odds, lost, my, his }, my and his being the strength of the sides
const stormOdds = p => { const s = G.prov[p]; if (!s.siege) return 0; const [A, D] = sidesOf(stormSides(p, s.siege.f), s.siege.f); return battleOdds(A, D, p, { assault: true }); }; // if we storm the town we besiege, now
// What the sheet of a battle to come asks for. tgt: { army: id }, { city: p } or { city: p, storm: true }. Changes nothing in the game, its dice included.
// { kind, odds: the word, share: how often we win, my, his: strength for the band, men: [ours, theirs], lose: the men all our side loses on the average, to the nearest 20, or null if the count took more than 30 ms, for, against: up to three causes as words, the heaviest first, causes: the same causes by name, in the same order, about: their numbers are rounded because we have no sure news of them, blind: we do not see the place and only its garrison is counted }
const BEFORE = { were: 'are', was: 'is', broke: 'break', held: 'hold', relied: 'rely', suited: 'suits', favoured: 'favour', had: 'have', stood: 'stand', got: 'get', tore: 'tear', attacked: 'attack' }; // the words of the account, said before the battle
function forecast(a, tgt) {
  const now = () => typeof performance === 'undefined' ? Date.now() : performance.now(), t = now(), f = a.f, place = tgt.army != null ? G.armies[tgt.army].p : tgt.city, blind = tgt.army == null && !tgt.storm && !seenBy(f)[place];
  const Z = tgt.storm ? stormSides(tgt.city, f, a) : marchSides(a, tgt, blind), [A, D] = sidesOf(Z, f), { odds: clear, lost } = onPaper(A, D, Z.p, Z.o), odds = blind ? Math.min(clear, BLIND_ODDS) : clear, about = blind || Z.Ds.some(b => !knowsOf(f, b.f)) || !!Z.gar && !knowsOf(f, D.f), near = (n, k) => about && n > 0 ? Math.max(k, Math.round(n / k) * k) : Math.round(n);
  const men = [menOf(A), near(menOf(D), 50)], told = S => ({ f: S.f, gen: S.gen && S.gen.n, cmd: S.gen ? cst(S.gen, 'cmd') : 0 }), W_ = battleTold({ p: Z.p, assault: !!Z.o.assault, win: 'A', wall: fightRules(A, D, Z.p, Z.o).wall, why: battleWhy(A, D, Z.p, Z.o, odds), A: { ...told(A), m0: men[0] }, D: { ...told(D), dark: about, /* an army we know nothing of: its general is not told in numbers */ m0: (about ? 'about ' : '') + men[1] } }, 3);
  const say = l => l.map(c => c[1].replace(/walls broke/, 'walls break').replace(/\b(were|was|broke|held|relied|suited|favoured|had|stood|attacked)\b/g, w => BEFORE[w])), ms = now() - t;
  // what our general gives in this battle, and how it would go with no general at all (RUL-71)
  const g = A.gen, lead = g ? { name: g.n, cmd: cst(g, 'cmd'), gifts: giftsSaid(g, A.units, W.P[Z.p].ter, Z.o, true), without: blind ? null : battleOdds(Object.assign({}, A, { gen: null }), D, Z.p, Z.o) } : null;
  return { lead, kind: Z.kind, odds: oddsSay(odds), share: odds, my: Math.round(strOf(Z.As)), his: near(Z.his, 5), men, lose: ms > 30 ? null : Math.round(lost / 20) * 20, for: say(W_.for), against: say(W_.against), causes: { for: W_.for.map(c => c[0]), against: W_.against.map(c => c[0]) }, about, blind, ms };
}
const oddsSay = x => x >= FORE_WORD[0] ? 'overwhelming' : x >= FORE_WORD[1] ? 'favourable' : x > FORE_WORD[2] ? 'even' : x > FORE_WORD[3] ? 'poor' : 'hopeless';
function captureKnowhow(wf, lf) {
  const a = G.fac[wf], b = G.fac[lf]; if (!a || !b) return; const c = Object.keys(b.tech).filter(t => !a.tech[t] && TECH[t].br === 'mil' && reqOk(wf, t)); if (!c.length) return;
  const t = pick(c); a.tp[t] = (a.tp[t] || 0) + TECH[t].cost * .12; if (wf === G.player) plog(`Captured arms and prisoners teach us something of ${TK(wf, t).n}.`, 'good'); checkTech(wf, t);
}
function levelUp(g) {
  while (g.xp >= g.lvl * 4 && g.lvl < 8) {
    g.xp -= g.lvl * 4; g.lvl++;
    const opts = SKILL_POOL.filter(t => !g.tr.includes(t)).sort(() => rnd() - .5).slice(0, 3);
    if (g.f === G.player) G.pend.push({ k: 'skill', c: g.id, opts });
    else { if (rnd() < .5 && opts.length) g.tr.push(opts[0]); else g.cmd = Math.min(10, g.cmd + 1); }
  }
}
function retreat(a) { // fall back to the nearest friendly town
  if (!a.units.length) { destroyArmy(a); return false; }
  const here = a.city; let best = -1, bd = 1e9;
  for (let q = 0; q < G.prov.length; q++) {
    if (q === here) continue; const o = G.prov[q].o; if (o !== a.f && !friendly(o, a.f)) continue;
    const d = Math.hypot(W.P[q].x - a.x, W.P[q].y - a.y) * (o === a.f ? 1 : 1.5); if (d >= bd) continue;
    if (armiesAt(q).some(b => atWar(b.f, a.f))) continue; bd = d; best = q;
  }
  if (best < 0 || bd > 420) { if (here != null && G.prov[here].o === a.f && (G.prov[here].b.fort || 0) > 0) return true; destroyArmy(a, 'captured'); return false; }
  place(a, best); a.mp = 0; a.dest = null; return true;
}
// Armies that come to a town of ours or of a friend with an enemy before it do not fight one by one. Each waits by the town (a.relief), free to march away again, until all of its realm have moved; then they give one battle together with those inside. The player's armies fight so when he ends the season
function relieve(f) {
  const done = {}; for (const a of armiesOf(f)) if (a.relief && G.armies[a.id]) { const p = a.city; if (p == null || done[p]) continue; done[p] = 1; resolveProvince(a, true); }
  for (const a of armiesOf(f)) delete a.relief;
}
// army `a` has just arrived in province p (or wants to act there); now: the armies that came to relieve the town have gathered
function resolveProvince(a, now) {
  const p = a.city; if (p == null || !G.armies[a.id]) return; const s = G.prov[p], f = a.f;
  const mine = () => armiesAt(p).filter(b => b.f === f || (friendly(b.f, f) && atWar(b.f, s.o) && hostileTo(f, p)));
  if (!hostileTo(f, p)) {
    // friendly ground: fight any enemy besiegers present
    const foes = armiesAt(p).filter(b => atWar(b.f, f)); if (!foes.length) { delete a.relief; mergeArmies(p, f); return; }
    if (!now) { a.relief = 1; return; }
    const ff = foes[0].f, D = mkSide(ff, foes.filter(b => b.f === ff)), A = mkSide(f, armiesAt(p).filter(b => b.f === f || (b.f === s.o && atWar(b.f, ff))), s.o === f || friendly(f, s.o) ? null : null);
    const rep = battle(A, D, p, {});
    if (rep.win === 'A') { for (const b of D.armies) if (G.armies[b.id]) retreat(b); if (!armiesAt(p).some(b => s.siege && b.f === s.siege.f)) s.siege = null; mergeArmies(p, f); }
    else { for (const b of A.armies) if (G.armies[b.id] && b.f === f && b.relief) retreat(b); }
    return;
  }
  // hostile province. third-party enemies first
  const third = armiesAt(p).filter(b => b.f !== s.o && atWar(b.f, f) && !friendly(b.f, s.o));
  if (third.length) {
    const tf = third[0].f, rep = battle(mkSide(f, mine()), mkSide(tf, third.filter(b => b.f === tf)), p, {});
    if (rep.win === 'A') { for (const b of third) if (G.armies[b.id] && b.f === tf) retreat(b); if (s.siege && s.siege.f === tf) s.siege = null; }
    else { if (G.armies[a.id]) retreat(a); return; }
    if (!G.armies[a.id]) return;
  }
  const defs = armiesAt(p).filter(b => (b.f === s.o || friendly(b.f, s.o)) && atWar(b.f, f) && b.f !== 'ind');
  const fort = s.b.fort || 0, atk = mine(); if (!atk.length) return;
  const aS = atk.reduce((t, b) => t + aStr(b), 0), dS = defs.reduce((t, b) => t + aStr(b), 0);
  if (s.siege && s.siege.f === f) { mergeArmies(p, f); return; } // already besieging: joined
  const hold = fort > 0 && (dS === 0 || dS < aS * .8 || defs[0].st === 2);
  if (!hold) {
    const D = mkSide(s.o, defs, fort ? null : garrison(p)); if (!D.units.length) { capture(p, f, 'occupied'); return; }
    const m0 = D.units.filter(u => u.gar).reduce((t, u) => t + u.men, 0), was = fightStr(p, f);
    const rep = battle(mkSide(f, atk), D, p, {});
    if (!fort) { const m1 = D.units.filter(u => u.gar).reduce((t, u) => t + u.men, 0); s.gdm = clamp(1 - (1 - s.gdm) * (m0 ? m1 / m0 : 1), 0, .9); }
    if (rep.win !== 'A') { for (const b of atk) if (G.armies[b.id]) retreat(b); return; }
    for (const b of defs) if (G.armies[b.id]) retreat(b);
    if (!fort) { capture(p, f, 'stormed', was); return; }
  }
  if (!armiesAt(p).some(b => b.f === f)) return;
  if (s.siege && s.siege.f !== f && armiesAt(p).some(b => b.f === s.siege.f)) return; // someone else already besieges
  s.siege = { f, t: 0 }; mergeArmies(p, f);
  if (s.o === G.player) plog(`${fname(f)} ${have(f)} laid siege to ${W.P[p].name}!`, 'bad');
  if (f === G.player) plog(`We have laid siege to ${W.P[p].name}.`, 'war');
}
function siegeNeed(p) { // how many seasons hunger needs to open the gates; of a town nobody besieges, by its walls and bastions alone
  const s = G.prov[p], f = s.siege && s.siege.f; let n = 2 + (s.b.fort || 0) * 2, art = 0, g = null;
  if (f) for (const a of armiesAt(p)) if (a.f === f) { for (const u of a.units) if (UNITS[u.t].sg >= 4) art++; const c = a.gen && G.chars[a.gen]; if (c && ctr(c, 'siege')) g = c; }
  n -= Math.min(2, Math.floor(art / 2)); if (f && hasTech(f, 'mining')) n -= 2; if (g) n -= 2; if (hasTech(s.o, 'bastion')) n += 1; if (third(s, 'farm')) n += THIRD.farm.siege;
  return Math.max(2, n);
}
const fightStr = (p, f) => [armiesAt(p).filter(a => a.f === f || friendly(a.f, f) && G.prov[p].o !== a.f && atWar(a.f, G.prov[p].o)).reduce((t, a) => t + aStr(a), 0), defStr(p, f)];
function assault(p) {
  const s = G.prov[p]; if (!s.siege) return null; const f = s.siege.f, atk = armiesAt(p).filter(a => a.f === f); if (!atk.length) return null;
  const defs = armiesAt(p).filter(b => (b.f === s.o || friendly(b.f, s.o)) && atWar(b.f, f) && b.f !== 'ind');
  const gar = garrison(p), D = mkSide(s.o, defs, gar), m0 = gar.reduce((t, u) => t + u.men, 0), was = fightStr(p, f);
  const rep = battle(mkSide(f, atk), D, p, { assault: true });
  const m1 = gar.reduce((t, u) => t + u.men, 0); s.gdm = clamp(1 - (1 - s.gdm) * (m0 ? m1 / m0 : 1), 0, .9);
  if (rep.win === 'A') capture(p, f, 'stormed', was);
  else { let left = false; for (const b of atk) if (G.armies[b.id]) { if (b.units.reduce((t, u) => t + u.men, 0) < 60 * b.units.length) retreat(b); else left = true; b.mp = 0; } if (!left || !armiesAt(p).some(b => b.f === f)) s.siege = null; }
  return rep;
}
function sally(p) {
  const s = G.prov[p]; if (!s.siege) return null; const f = s.siege.f, bes = armiesAt(p).filter(a => a.f === f), own = armiesAt(p).filter(b => b.f === s.o), mine = armiesAt(p).filter(b => b.f === G.player && b.f !== s.o && b.f !== f && friendly(b.f, s.o) && atWar(b.f, f)), defs = own.concat(mine); // the player's men shut in an ally's town may break out too
  if (!bes.length || !defs.length) return null;
  const rep = battle(mkSide(own.length ? s.o : G.player, defs), mkSide(f, bes), p, {}); for (const b of defs) delete b.relief; // they have had their battle, and stand or shut themselves up with the rest
  if (rep.win === 'A') { for (const b of bes) if (G.armies[b.id]) retreat(b); s.siege = null; }
  return rep;
}
function homeOf(f) { // the town a realm calls its own; the Qajars make Tehran theirs in 1786
  const fs = F(f), t = FACTIONS[f][4]; if (fs.home != null) return fs.home; if (f === 'qaj' && G.year >= 1786 && fs.cap === pid('Tehran')) return fs.cap; return t ? pid(t) : -1;
}
function goHome(f) { // a court that had to flee returns as soon as its own town is ours again
  const fs = F(f), h = homeOf(f); if (!fs.alive || h < 0 || fs.cap === h || G.prov[h].o !== f || G.prov[h].siege) return;
  const b = inBey(h); if (b) beyRemove(b.id, h); fs.cap = h; if (f === G.player) plog(`Our court returns to ${W.P[h].name}.`, 'good');
}
function capture(p, by, how, was) { // was: [the strength of those who came, the strength that held the town] before the fight, for idleNear
  const s = G.prov[p], old = s.o, P = W.P[p]; if (!was && old === G.player) was = fightStr(p, by);
  if (G.year < EARLY.until && EARLY.kneel && how !== 'revolt' && old !== 'ind' && by !== 'ind' && old !== G.player && by !== G.player && nProv(old) === 1) { // see EARLY: the last town of a small realm bows instead of falling
    const o = F(by).over || by; if (o !== old && o !== G.player) { s.siege = null; setVassal(old, o); return; } }
  for (const a of armiesAt(p)) if (a.f === old && old !== 'ind') destroyArmy(a, 'captured');
  let g = null; for (const a of armiesAt(p)) if (a.f === by && a.gen) g = G.chars[a.gen];
  if (s.gov && G.chars[s.gov]) G.chars[s.gov].gov = null;
  s.prevO = old; s.o = by; if (p === pid('Tiflis')) rusNamed(); s.capT = G.turn; s.siege = null; s.conq = 12; s.order = Math.min(s.order, 35); s.pop = Math.max(1, s.pop * .94); s.gov = null; s.q = null; s.gdm = .6;
  if (how === 'stormed') for (const b in s.b) if (rnd() < .2 && b !== 'fort') { s.b[b]--; if (s.b[b] <= 0) delete s.b[b]; }
  const loot = Math.round(s.pop * 3 * (g && ctr(g, 'loot') ? 2 : 1));
  if (by !== 'ind') { const fb = F(by); if (fb.cap < 0 || G.prov[fb.cap].o !== by) fb.cap = p; goHome(by); fb.gold += loot; fb.pres += 2; fb.st.taken++; if (G.flags.zubov && by === 'rus') (G.flags.zubovCap = G.flags.zubovCap || []).push(p); }
  if (old !== 'ind') { G.ws[by + '>' + old] = (G.ws[by + '>' + old] || 0) + 6; addRel(by, old, -10, 'Towns taken by the sword'); }
  log(`${fname(by)} ${have(by)} taken ${P.name}${old !== 'ind' ? ' from ' + fname(old) : ''}.`, null, 'war');
  if (by === G.player) plog(`${P.name} is ours! (${loot} gold in plunder)`, 'good');
  if (old === G.player && by !== 'ind') { const near = how !== 'revolt' && idleNear(p, was[0], was[1], !(s.b.fort > 0)); plog(`We have lost ${P.name} to ${fname(by)}!${near ? idleSay(near, [P.name]) : ''}`, 'bad'); Object.assign(G.notes[G.notes.length - 1], { lost: [P.name, by, near], gone: [p] }); } // gone: the numbers of the towns this news says are lost, for the window of the battle; a rising has its own word, "Rebels have seized", and the same mark
  if (old !== 'ind' && G.fac[old].alive) {
    const fo = G.fac[old], ps = provsOf(old);
    if (!ps.length) destroyFaction(old, by);
    else if (fo.cap === p) { fo.cap = ps.sort((x, y) => G.prov[y].pop - G.prov[x].pop)[0]; if (old === G.player) { plog(`Our court flees to ${W.P[fo.cap].name}.`, 'bad'); G.pend.push({ k: 'capital', p, by, to: fo.cap, how }); } }
  }
  UI.hook('map');
}
function concerns(f) { // is this realm anything to us: a neighbour, a partner in trade, an enemy, a party to any treaty. The fall of the others is only written down in the chronicle
  const me = G.player; if (!me || GREAT[f]) return true; const k = K(me, f), on = G.turn, d = m => G[m] && ((G[m][kDir(me, f)] || 0) > on || (G[m][kDir(f, me)] || 0) > on);
  if (atWar(me, f) || allied(me, f) || trading(me, f) || (G.truce[k] || 0) > on || (G.pass && G.pass[k] > on) || F(me).over === f || F(f).over === me || embargoed(me, f) || d('guar') || d('host') || owes(me, f) || owes(f, me)) return true;
  return G.prov.some((s, p) => (s.o === f || s.prevO === f) && (s.o === me || W.P[p].adj.some(q => G.prov[q].o === me)));
}
function destroyFaction(f, by, how) {
  const fs = G.fac[f]; if (!fs.alive) return; const told = by === G.player || concerns(f); fs.alive = false;
  for (const a of armiesOf(f)) delete G.armies[a.id];
  for (const c of charsOf(f)) { c.alive = false; c.army = null; c.gov = null; }
  for (const k of Object.keys(G.war)) if (k.split('|').includes(f)) { delete G.war[k]; delete G.swar[k]; }
  for (const d of [G.ally, G.trade, G.truce]) for (const k of Object.keys(d)) if (k.split('|').includes(f)) delete d[k];
  for (const v of vassalsOf(f)) oathOver(v, 'dead', by && by !== 'ind' ? by : null); fs.over = null;
  for (const s of G.prov) if (s.siege && s.siege.f === f) s.siege = null;
  const m = `${fname(f)} ${many(f) ? 'are' : 'is'} no more${by && by !== 'ind' ? ` — ${how || 'destroyed'} by ` + fname(by) : ''}.`;
  log(m, null, 'hist'); if (f !== G.player && told) G.notes.push({ m, c: 'hist' });
  if (f === G.player) G.over = 'lost';
}
function annex(v, by, quiet) {
  if (!alive(v) || !alive(by)) return;
  for (const p of provsOf(v)) { const s = G.prov[p]; s.prevO = v; s.o = by; if (p === pid('Tiflis')) rusNamed(); s.siege = null; s.conq = 6; if (s.gov && G.chars[s.gov]) G.chars[s.gov].gov = null; s.gov = null; }
  destroyFaction(v, quiet ? null : by, 'annexed'); UI.hook('map');
}
function transfer(name, to) { const p = pid(name), s = G.prov[p], old = s.o; if (old === to) return; for (const a of armiesAt(p)) if (a.f === old) { const fo = G.fac[old]; if (old !== 'ind' && fo.cap >= 0 && fo.cap !== p) place(a, fo.cap); else delete G.armies[a.id]; } if (s.gov && G.chars[s.gov]) G.chars[s.gov].gov = null; s.gov = null; s.prevO = old; s.o = to; if (p === pid('Tiflis')) rusNamed(); s.siege = null; s.conq = 4; if (old !== 'ind' && alive(old)) { const ps = provsOf(old); if (!ps.length) destroyFaction(old, to); else if (G.fac[old].cap === p) G.fac[old].cap = ps.sort((x, y) => G.prov[y].pop - G.prov[x].pop)[0]; } UI.hook('map'); }
function spawnArmy(f, where, types, gen, tag) {
  let p = typeof where === 'number' ? where : pid(where);
  const a = mkArmy(f, p, types); a.tag = tag || null; for (const u of a.units) u.xp = 2;
  if (gen) { const c = mkChar(f, { n: gen[0], cmd: gen[1], adm: 4, cun: 5, tr: gen[2] || [], born: G.year - 40 }); c.loy = 100; setGeneral(c, a); }
  a.mp = 0; resolveProvince(a); return a;
}
function respawn(f, name, types) {
  const p = pid(name), fs = G.fac[f]; if (fs.alive) return; fs.alive = true; fs.over = null; fs.cap = p; fs.gold = 300;
  const s = G.prov[p]; for (const a of armiesAt(p)) if (a.f === s.o) retreat(a);
  s.prevO = s.o; s.o = f; s.siege = null; s.order = 70; s.conq = 0;
  const c = mkChar(f, { fam: 1, cmd: ri(5, 7) }); c.role = 'ruler'; fs.ruler = c.id; const a = mkArmy(f, p, types); setGeneral(c, a); UI.hook('map');
}

// ===================== DIPLOMACY STATE =====================
let eventWar = null; // while an event of the age does its deeds, the list of the wars it brings the player: it tells of them itself, see warNews()
// why a war has come to the player: w = { a: who began it, b: against whom, k: the cause, of: the third realm in it, r and rel: the odds and the relations the rival weighed, till: the season before which no peace can be made }
const WAR_WHY = { // [he is with them, we were drawn in]; $ is the third realm
  lord: ['$ is our vassal: whoever strikes a vassal strikes the overlord.', 'An overlord answers for a vassal, and we attacked $.'], ourLord: ['They are at war with our overlord, $, and its wars are ours. When $ makes peace, so do we.', ''],
  bound: ['A vassal follows the overlord, $.', 'Our overlord, $, has gone to war, and its wars are ours. When $ makes peace, so do we.'], theirs: ['', 'A vassal stands with the overlord, $, whom we attacked.'],
  ally: ['Their ally, $, whom we attacked, has called on them.', ''], guard: ['They have sworn to protect $, whom we attacked.', ''], called: ['Their ally, $, has called them against us.', ''],
  sworn: ['They have sworn an oath to $, and the wars of $ are theirs.', 'We have sworn an oath to $, and its wars are ours. When $ makes peace, so do we.'], refused: ['We refused to bow to them.', ''], free: ['We threw off their rule.', ''],
};
function warWhy(w) {
  const mine = w.a === G.player; if (w.k !== 'ai') return ((WAR_WHY[w.k] || [])[mine ? 1 : 0] || '').replace(/\$/g, w.of ? fname(w.of) : '');
  const out = [], n = Math.floor(w.r * 10) / 10, R = Math.round(w.rel); if (n >= 1.2) out.push(`They are ${n} times as strong as we are${w.help ? ', even with the help we could hope for' : ''}.`);
  if (R <= -15) out.push(`There is enmity between us (relations −${-R}).`); else if (n >= 1.2 && R >= 10) out.push(`Good relations (+${R}) did not hold them back.`);
  return (out.length ? out : [w.faith ? 'We are not of their faith, and they think themselves a match for us.' : 'They think themselves a match for us and mean to try it.']).join(' ');
}
function cutText(g) { // a truce that was still running, and why it did not hold
  const l = g.filter(w => w.cut); return l.map(w => { const o = fname(w.a === G.player ? w.b : w.a); return ` Our truce with ${o} was to last until ${SEASONS[w.cut % 4].toLowerCase()} ${1748 + (w.cut >> 2)}${w.k === 'ai' || !w.k ? '; it is broken' : w.k === 'called' || w.k === 'ally' || w.k === 'guard' ? ', but the word given to an ally weighed more' : ', but an oath weighs more than a truce'}.`; }).join('');
}
function warText(l) { // the wars of one season; those with one cause are told together
  const by = {}; for (const w of l) { const mine = w.a === G.player, k = w.k === 'ai' ? w.a : [w.k, w.of, mine, w.till].join(); (by[k] = by[k] || []).push(w); }
  return Object.values(by).map(g => { const w = g[0], mine = w.a === G.player, N = g.map(x => fname(mine ? x.b : x.a)), y = warWhy(w), who = N.length < 2 ? N[0] : N.slice(0, -1).join(', ') + ' and ' + N[N.length - 1];
    return (mine ? `We are now at war with ${who}.` : `${who} ${N.length > 1 || many(mine ? g[0].b : g[0].a) ? 'have' : 'has'} declared war on us.`) + (y ? ' ' + y : '') + cutText(g) + (w.till ? ` No peace can be made before ${SEASONS[w.till % 4]} ${1748 + (w.till >> 2)}.` : ''); }).join(' ');
}
function tellWar(w) { // the window of the season's wars, a line of its news and of the chronicle
  plog(warText([w]), 'war'); const q = G.pend.find(x => x.k === 'news' && x.t === 'War!' && x.wars);
  if (q) { q.wars.push(w); q.x = warText(q.wars); } else G.pend.push({ k: 'news', t: 'War!', x: warText([w]), wars: [w] });
}
function declareWar(a, b, o) {
  o = o || {}; if (a === b || a === 'ind' || b === 'ind' || !alive(a) || !alive(b)) return; const k = K(a, b);
  if (G.war[k] === undefined) {
    const cut = G.truce[k] > G.turn ? G.truce[k] : 0; G.war[k] = G.turn; delete G.ally[k]; delete G.trade[k]; delete G.truce[k]; if (G.pass) delete G.pass[k];
    if (F(a).over === b) F(a).over = null; if (F(b).over === a) oathOver(b, 'sword'); // he who breaks his own oath by war was told of it beforehand
    addRel(a, b, -40, 'War between us'); F(a).lastWar = F(b).lastWar = G.turn;
    const y = o.why || {}, told = !eventWar && (b === G.player || (a === G.player && y.k)); // a war we began ourselves needs no news
    if (eventWar && (a === G.player || b === G.player)) eventWar.push(Object.assign({ a, b, till: o.script > G.turn ? o.script : 0, cut }, y));
    if (told) tellWar(Object.assign({ a, b, till: o.script > G.turn ? o.script : 0, cut }, y)); else log(`${fname(a)} ${many(a) ? 'declare' : 'declares'} war on ${fname(b)}.`, null, 'war');
    if (b !== G.player && a !== G.player && (friendly(a, G.player) || friendly(b, G.player))) G.notes.push({ m: `${fname(a)} ${many(a) ? 'declare' : 'declares'} war on ${fname(b)}.`, c: 'war' });
    if (!o.noCall) {
      const ob = F(b).over; if (ob && ob !== a && alive(ob)) declareWar(a, ob, { noCall: 1, script: o.script, sq: o.sq, why: { k: 'lord', of: b } });
      for (const v of vassalsOf(b)) if (v !== a) declareWar(a, v, { noCall: 1, script: o.script, sq: o.sq, why: { k: v === G.player ? 'ourLord' : 'theirs', of: b } });
      for (const v of vassalsOf(a)) if (v !== b) declareWar(v, b, { noCall: 1, script: o.script, sq: o.sq, why: { k: 'bound', of: a } });
      for (const id in G.fac) if (alive(id) && id !== a && id !== b && allied(id, b) && !friendly(id, a)) {
        if (id === G.player) G.pend.push({ k: 'call', ally: b, foe: a }); else if (rel(id, b) > 15 && !GREAT[id]) declareWar(id, a, { noCall: 1, why: { k: 'ally', of: b } });
      }
    }
    UI.hook('diplo');
  }
  if (o.script && (!G.swar[k] || G.swar[k] < o.script)) G.swar[k] = o.script;
  if (o.sq || a === 'ott' || b === 'ott') G.sq[k] = 1;
}
const andList = l => l.length < 2 ? l[0] || '' : l.slice(0, -1).join(', ') + ' and ' + l[l.length - 1];
const many = f => /(Lands|Communities|Afghans)$/.test(fname(f)); // a realm whose name is of many: "are", not "is"
const have = f => many(f) ? 'have' : 'has';
const fatherName = n => { const l = n.split(',')[0].replace(/^King /, '').split(' '), i = l.indexOf('of'); return l.slice(0, i > 0 ? Math.min(i, 2) : 2).join(' '); }; // "Akhmad of Tarki" is the father of "Ali, son of Akhmad"
const comma = n => /, son of /.test(n) ? n + ',' : n; // "Revaz, son of Giorgi, is the new king"
const third = (s, b) => s.v3 && s.v3[b] && s.b[b] >= 3 ? THIRD[b] : null; // which third level stands here, if the second kind
const lvOf = (s, b) => third(s, b) ? 2 : s.b[b] || 0; // the level for what the ordinary building gives
const thirds = (f, b) => { let n = 0; for (const s of G.prov) if (s.o === f && third(s, b)) n++; return n; };
function choose3(p, b, k) { const s = G.prov[p]; if (k) (s.v3 || (s.v3 = {}))[b] = 1; else if (s.v3) delete s.v3[b]; }
const builtName = (b, lvl, p) => lvl === 3 && G.prov[p].v3 && G.prov[p].v3[b] ? THIRD[b].n : ((b === 'faith' ? FAITH_NAMES : b === 'school' ? SCHOOL_NAMES : {})[W.P[p].rel === 'ar' ? 'ch' : W.P[p].rel] || BUILD[b].n)[lvl - 1];
let peaceSaid = null; // [realm, its truce] of every peace of ours signed at one stroke: they are told together
function peaceTold(does, why) { // does everything that ends wars and then tells of it in one line for one truce
  if (peaceSaid) return does(); const l = peaceSaid = []; try { does(); } finally { peaceSaid = null; }
  const by = {}; for (const [f, t] of l) if (alive(f) && !atWar(f, G.player)) { const k = friendly(f, G.player) ? 'x' : t; (by[k] = by[k] || new Set()).add(f); }
  for (const t in by) plog(`Peace with ${andList([...by[t]].map(fname))}${why ? ': ' + why : ''}. ${t === 'x' ? '' : `A truce holds until ${SEASONS[t % 4].toLowerCase()} ${1748 + (t >> 2)}.`}`.trim(), 'good');
}
function makePeace(a, b, truce) { peaceTold(() => peaceMade(a, b, truce)); }
function peaceMade(a, b, truce) {
  const k = K(a, b); if (G.war[k] === undefined) return; const w0 = G.war[k]; delete G.war[k]; delete G.swar[k]; G.truce[k] = G.turn + (truce || 12);
  if (G.sq[k]) { // status quo ante: conquests made during this war are handed back (the player keeps his own)
    delete G.sq[k];
    for (let p = 0; p < G.prov.length; p++) { const s = G.prov[p]; if (s.capT >= w0 && ((s.o === a && s.prevO === b) || (s.o === b && s.prevO === a)) && s.o !== G.player) { const back = s.prevO; for (const ar of armiesAt(p)) if (ar.f === s.o) { if (F(ar.f).cap >= 0 && F(ar.f).cap !== p) place(ar, F(ar.f).cap); } if (s.gov && G.chars[s.gov]) G.chars[s.gov].gov = null; s.gov = null; s.prevO = s.o; s.o = back; s.siege = null; s.conq = 0; s.capT = -1; } }
    for (const x of [a, b]) { const fx = F(x); if (fx.cap < 0 || G.prov[fx.cap].o !== x) { const ps = provsOf(x); if (ps.length) { const home = homeOf(x); fx.cap = home >= 0 && G.prov[home].o === x ? home : ps.sort((u, v) => G.prov[v].pop - G.prov[u].pop)[0]; } } else goHome(x); }
  }
  delete G.ws[a + '>' + b]; delete G.ws[b + '>' + a];
  for (let p = 0; p < G.prov.length; p++) { const s = G.prov[p]; if (s.siege && ((s.siege.f === a && s.o === b) || (s.siege.f === b && s.o === a))) s.siege = null; }
  for (const [x, y] of [[a, b], [b, a]]) for (const ar of armiesOf(x)) { const o = G.prov[ar.p].o; if (o !== x && !canEnter(x, ar.p)) { if (F(x).cap >= 0) { place(ar, F(x).cap); ar.dest = null; } else delete G.armies[ar.id]; } }
  log(`${fname(a)} and ${fname(b)} make peace.`, null, 'hist');
  if (a === G.player || b === G.player) peaceSaid.push([a === G.player ? b : a, G.truce[k]]);
  for (const [o, e] of [[a, b], [b, a]]) for (const v of vassalsOf(o)) makePeace(v, e, truce);
  UI.hook('diplo');
}
// ---------- an oath that has ended is told to him who was bound by it: why, and what changes ----------
const OATH_WHY = { // $ is the overlord, % the realm that had a hand in it
  dead: ['$ is no more, and our oath died with it.', '$ is no more, destroyed by %, and our oath died with it.'], bowed: ['', '$ has itself sworn an oath to %, and he who serves a master can be no one\'s overlord.'],
  sword: ['$, to whom we were sworn, has gone to war with us, and the oath is void.', ''], left: ['The men of $ have gone home, and our oath with them.', ''], split: ['The house of $ is at war with itself, and has let its vassals go.', ''], freed: ['$ has released us from our oath.', ''],
};
function oathText(w) {
  const me = G.player, foes = enemiesOf(me).filter(e => e !== 'ind').map(fname), l = foes.length < 2 ? foes.join('') : foes.slice(0, -1).join(', ') + ' and ' + foes[foes.length - 1];
  return OATH_WHY[w.k][w.by ? 1 : 0].replace(/\$/g, w.n).replace(/%/g, w.by ? fname(w.by) : '') + ' We are our own masters: the 15% of our revenue that went to them stays with us. But they no longer protect us or share their knowledge.' + (l ? ` We are still at war with ${l}, and no one will make that peace for us now.` : '');
}
function oathOver(v, k, by) {
  const o = F(v).over; if (!o) return; F(v).over = null; if (v !== G.player || !k || !alive(v)) return;
  const w = { k, n: fname(o), by: by || null }, x = oathText(w); log(x, v, 'hist'); G.pend.push({ k: 'news', t: 'Our Oath Is Ended', x, oath: w });
}
function oathLost(v, o) { const x = `${fname(v)}, our vassal, has sworn an oath to ${fname(o)} instead. It pays us nothing any longer, and our wars are no longer its wars.`; log(x, G.player, 'bad'); G.pend.push({ k: 'news', t: 'A Vassal Has Left Us', x, bad: 1 }); }
function setVassal(v, o) { peaceTold(() => vassalSet(v, o)); }
function vassalSet(v, o) {
  if (!alive(v) || !alive(o) || v === o) return; makePeace(v, o, 8); for (const x of vassalsOf(v)) oathOver(x, x === o ? '' : 'bowed', o);
  const was = F(v).over; if (was === G.player && o !== was && alive(was)) oathLost(v, o); if (v === G.player && was && was !== o && alive(was)) plog(`Our oath to ${fname(was)} is at an end: we have another overlord now.`);
  if (F(o).over === v) F(o).over = null;
  F(v).over = o; delete G.ally[K(v, o)]; addRel(v, o, 15, 'The oath of a vassal');
  log(`${fname(v)} becomes a vassal of ${fname(o)}.`, null, 'hist');
  if (o === G.player) plog(`${fname(v)} ${many(v) ? 'are' : 'is'} now our vassal.`, 'good');
  // inherit the overlord's wars
  for (const id in G.fac) if (alive(id) && atWar(o, id) && id !== 'ind' && id !== v) declareWar(v, id, { noCall: 1, script: G.swar[K(o, id)], why: { k: 'sworn', of: o } });
  for (const id in G.fac) if (alive(id) && id !== 'ind' && atWar(v, id) && !atWar(o, id) && id !== o) makePeace(v, id, 8);
  UI.hook('diplo');
}
function freeVassal(v) { if (F(v).over) { log(`${fname(v)} ${many(v) ? 'are' : 'is'} free of ${fname(F(v).over)}.`, null, 'hist'); oathOver(v, 'freed'); } }

// ===================== ECONOMY =====================
function adminCap(f) { if (GREAT[f]) return 999; const fs = F(f), r = ruler(f), cs = G.prov[fs.cap] ? (G.prov[fs.cap].b.court || 0) : 0; return 7 + (fs.tech.divan ? 2 : 0) + (fs.tech.naibs ? 5 : 0) + (fs.tech.reform ? 6 : 0) + cs * 2 + advLvl(f, 'a_adm') * 2 + (r ? Math.floor(cst(r, 'adm') / 2) : 0) + [0, 1, 5][rankOf(f)] + natV(f, 'cap') + (f !== G.player ? 6 : 0); }
function provCor(p) { const b = inBey(p); return b ? b.cor * (hasTech(b.f, 'reform') ? .85 : 1) : 0; } // theft lives where there is a level between the ruler and the land
function slots(p) { const s = G.prov[p]; return Math.min(10, 3 + Math.floor(s.pop / 7) + (F(s.o) && F(s.o).cap === p ? 2 : 0)); }
function razedShare(p) { const vs = W.P[p].vill; if (!vs.length) return 0; let n = 0; for (const i of vs) if (G.vill[i].d) n++; return n / vs.length; }
function provIncome(p, np, why) { // why: if given, { tax: [], trade: [] } collects every share added to the two, as [label, share]
  const s = G.prov[p], P = W.P[p], f = s.o; if (f === 'ind') return { tax: 0, res: 0, trade: 0 };
  const fs = F(f), T = fs.tech, ord = (s.order < 30 ? .5 : s.order < 50 ? .8 : 1) * (s.siege ? .3 : 1) * (1 - .2 * razedShare(p)), g = govOf(p), r = ruler(f), capCourt = fs.cap >= 0 ? (G.prov[fs.cap].b.court || 0) : 0;
  let tax = s.pop * 1.1 * taxAt(TAX_M, fs.tax) * (1 + .08 * lvOf(s, 'farm')) * ord;
  let m = 1; const add = (list, v, n) => { m += v; if (list && v) list.push([n(), v]); }, addMods = (list, k) => { m += modSum(f, k); if (list) for (const x of modList(f, k)) list.push([x.n, x.v]); }, addNat = (list, k) => { m += natV(f, k); if (list) list.push(...natParts(f, k)); };
  const wt = why && why.tax, wm = why && why.trade;
  add(wt, T.survey ? .12 : 0, () => TECH.survey.n); add(wt, T.taxcode ? .08 : 0, () => TECH.taxcode.n); add(wt, advLvl(f, 'a_land') * .03, () => 'Husbandry (level ' + advLvl(f, 'a_land') + ')'); addMods(wt, 'tax'); add(wt, compactBonus(f) * .02, () => 'A realm the divan can truly govern');
  add(wt, P.rel !== FACTIONS[f][2] ? estOtherTax(f) : 0, () => estOtherTax(f) > 0 ? 'People of another faith pay willingly' : 'People of another faith hide what they can'); addNat(wt, 'tax'); add(wt, capCourt * .04, () => BUILD.court.n[capCourt - 1] + ' in the capital');
  add(wt, g ? cst(g, 'adm') * .04 + ctr(g, 'taxg') : 0, () => (inBey(p) ? 'Beylerbey ' : 'Governor ') + g.n); add(wt, r ? cst(r, 'adm') * .015 : 0, () => r.n + "'s Stewardship"); tax *= m;
  const rk = P.res; let rm = 1; if (T.seri && (rk === 'silk' || rk === 'cotton' || rk === 'madder')) rm += .3; if (T.naphtha && (rk === 'oil' || rk === 'salt' || rk === 'copper' || rk === 'iron')) rm += .4;
  let res = 0; for (const vi of P.vill) res += villOut(vi) * (1 + estCraft(f, W.vill[vi].res)); res *= ord * (1 + natV(f, 'res'));
  if (np == null) np = partners(f);
  m = 1; add(wm, T.caravan ? .2 : 0, () => TECH.caravan.n); add(wm, T.bank ? .15 : 0, () => TECH.bank.n); add(wm, advLvl(f, 'a_trade') * .04, () => 'Commerce (level ' + advLvl(f, 'a_trade') + ')'); addMods(wm, 'trade'); addNat(wm, 'trade'); add(wm, workSum(f, 'trade'), () => 'Books that remain');
  add(wm, estTrade(f), () => estTrade(f) > 0 ? 'The merchants trust the court' : 'The merchants hold back their goods'); add(wm, g ? ctr(g, 'trade') : 0, () => (inBey(p) ? 'Beylerbey ' : 'Governor ') + g.n);
  let trade = (s.b.market || 0) * (2.2 + np * .55 * (T.charter ? 1.4 : 1)) * m;
  if (s.b.port) trade += s.b.port * (3 + (trading(f, 'rus') || f === 'rus' ? 3 : 0)) * (T.ship ? 1.5 : 1) * (1 + natV(f, 'port'));
  return { tax, res, trade: trade * ord };
}
// ---------- reasons: what a figure on the screen is made of. The amounts are not rounded and always add up to the figure ----------
function natParts(f, k) { const out = []; for (const x of NATION[f] || []) if (x[2][k]) out.push([x[0], x[2][k]]); return out; }
function incomeParts(p) { // the income of a province in gold a season: { total, tax, res, trade, parts: [[label, gold, group]] }, group being 'tax', 'res', 'trade' or 'all'
  const s = G.prov[p], P = W.P[p], f = s.o, parts = []; if (f === 'ind') return { total: 0, tax: 0, res: 0, trade: 0, parts };
  const fs = F(f), T = fs.tech, np = partners(f), why = { tax: [], trade: [] }, inc = provIncome(p, np, why), put = (n, v, k) => { if (Math.abs(v) > 1e-9) parts.push([n, v, k]); };
  // taxes: the people at the customary rate, then what each thing adds to it
  const people = s.pop * 1.1, rate = taxAt(TAX_M, fs.tax), farm = .08 * lvOf(s, 'farm'), base = people * rate * (1 + farm);
  put(s.pop.toFixed(1) + 'k people at the customary tax', people, 'tax'); put(taxName(fs.tax) + ' taxes (' + Math.round(fs.tax) + '%)', people * (rate - 1), 'tax'); if (farm) put(BUILD.farm.n[s.b.farm - 1], people * rate * farm, 'tax'); let tax = base; for (const x of why.tax) { put(x[0], base * x[1], 'tax'); tax += base * x[1]; }
  // produce of the villages
  let bare = 0, art = 0, shop = 0, craft = 0, n = 0; for (const vi of P.vill) { const out = villOut(vi), noShop = out / (1 + .3 * (s.b.works || 0)), plain = RES[W.vill[vi].res][1] * .36 * VILL_OUT[G.vill[vi].l]; if (!out) continue; n++; bare += plain; art += noShop - plain; shop += out - noShop; craft += out * estCraft(f, W.vill[vi].res); }
  put(n + (n === 1 ? ' working village' : ' working villages'), bare, 'res'); put([T.seri && TECH.seri.n, T.naphtha && TECH.naphtha.n].filter(Boolean).join(', '), art, 'res'); if (shop) put(BUILD.works.n[s.b.works - 1], shop, 'res'); put(craft > 0 ? 'Content craftsmen' : 'Discontented craftsmen', craft, 'res');
  let res = bare + art + shop + craft; { const r0 = res; for (const x of natParts(f, 'res')) { put(x[0], r0 * x[1], 'res'); res += r0 * x[1]; } }
  // trade: the bazaar, then the harbour
  const mk = s.b.market || 0; let trade = 0; if (mk) { const own = mk * 2.2, far = mk * np * .55 * (T.charter ? 1.4 : 1), b = own + far; put(BUILD.market.n[mk - 1], own, 'trade'); put('Trade with ' + np + ' realm' + (np === 1 ? '' : 's') + (T.charter ? ' (' + TECH.charter.n + ')' : ''), far, 'trade'); trade = b; for (const x of why.trade) { put(x[0], b * x[1], 'trade'); trade += b * x[1]; } }
  if (s.b.port) { const b = s.b.port * 3, ru = trading(f, 'rus') || f === 'rus' ? s.b.port * 3 : 0, sh = T.ship ? (b + ru) * .5 : 0; let t = b + ru + sh; put(BUILD.port.n[s.b.port - 1], b, 'trade'); put('Russian ships in the harbour', ru, 'trade'); if (sh) put(TECH.ship.n, sh, 'trade'); { const t0 = t; for (const x of natParts(f, 'port')) { put(x[0], t0 * x[1], 'trade'); t += t0 * x[1]; } } trade += t; }
  // what is lost over all three
  let left = tax + res + trade; const cut = (n, k) => { put(n, left * (k - 1), 'all'); left *= k; }; if (s.order < 50) cut('Low order (' + Math.floor(s.order) + ')', s.order < 30 ? .5 : .8); if (s.siege) cut('Under siege', .3); const rz = razedShare(p); if (rz) cut('Burnt villages', 1 - .2 * rz);
  return { total: inc.tax + inc.res + inc.trade, tax: inc.tax, res: inc.res, trade: inc.trade, parts };
}
function orderWhy(p) { // public order as it stands: { total, target, parts: [[label, amount]] }; without the row marked 'way' the rows add up to the target
  const s = G.prov[p], parts = orderParts(p).filter(x => x[1]).map(x => [x[0], x[1]]), target = orderTarget(p); let sum = 0; for (const x of parts) sum += x[1];
  if (Math.abs(target - sum) > 1e-9) parts.push([target < sum ? 'Order cannot rise above 100' : 'Order cannot fall below 0', target - sum]);
  return { total: s.order, target: wayRow(parts, s.order, target, 'a third of the way each season'), parts };
}
function growthWhy(p) { // growth in percent of the people a season: { total, parts: [[label, percent]], stop }; stop says why nothing grows, or is empty; under siege the total is below zero
  const s = G.prov[p], ind = s.o === 'ind', gi = ind ? null : growthInfo(p), parts = []; let sum = 0; const put = (n, v) => { if (v) { parts.push([n, v]); sum += v; } };
  if (ind) put('Natural increase', .4); else { const g = growthParts(p); for (const x of g.add) put(x[0], x[1]); const base = sum; for (const x of g.mul) put(x[0], base * x[1]); if (sum < 0) put('A people does not shrink from taxes alone', -sum); }
  const stop = ind ? (s.siege ? 'hunger and flight under siege' : s.order <= 35 ? 'no growth while order is 35 or lower' : s.pop >= popCap(p) ? 'at its ceiling' : '') : gi.why, total = s.siege ? (siegeLoss(s.pop) / s.pop - 1) * 100 : stop ? 0 : ind ? .4 : gi.rate * 100;
  if (s.siege) { put('No one settles in a besieged town', -sum); put('Hunger and flight', total); } else if (stop) put(stop[0].toUpperCase() + stop.slice(1), -sum); return { total, parts, stop };
}
// a reason that is told besides the target: a figure still on its way there. The row is marked 'way'
function wayRow(parts, now, target, pace) { // adds the row; a way so short that the screen would show 0.0 is no way at all: the figure has arrived, and the crumb goes to the greatest row
  const way = now - target; if (Math.abs(way) >= .05) { parts.push([(way < 0 ? 'Still rising: ' : 'Still falling: ') + pace, way, 'way']); return target; }
  let top = parts[0]; for (const x of parts) if (Math.abs(x[1]) > Math.abs(top[1])) top = x; if (top) top[1] += way; return now;
}
function wayParts(parts, now, aim, pace) { const target = clamp(aim, 0, 100); if (Math.abs(target - aim) > 1e-9) parts.push([target < aim ? 'It cannot rise above 100' : 'It cannot fall below 0', target - aim]); return { total: now, target: wayRow(parts, now, target, pace), parts }; }
function loyAim(c, why, r) { // where the loyalty of a servant is heading; the new year moves it a quarter of the way. r is the ruler he judges by
  const f = c.f; r = r || ruler(f); const put = (n, v) => { if (why && v) why.push([n, v]); return v; }, cl = cultLoy(f), post = c.army || c.gov != null || c.bey;
  if (why) { why.push(['Service', 50]); why.push(...natParts(f, 'loy')); }
  return 50 + natV(f, 'loy') + put(cl > 0 ? 'A brilliant court' : 'A dull court', cl) + put(r ? r.n + "'s Cunning" : '', r ? cst(r, 'cun') * 2 : 0) + put('His own nature', ctr(c, 'loy')) + put(post ? 'He has a post' : 'No post', post ? 8 : -5) + put(F(f).pres < 0 ? 'The ruler is despised' : "The ruler's prestige", Math.min(15, F(f).pres / 40));
}
function loyWhy(c) { // loyalty as it stands: { total, target, parts: [[label, points]] }; without the row marked 'way' the rows add up to the target
  if (c.role === 'ruler') return { total: c.loy, target: c.loy, parts: [['He rules', c.loy]] }; if (c.fam) return { total: c.loy, target: c.loy, parts: [["Of the ruler's own house", c.loy]] };
  const parts = []; return wayParts(parts, c.loy, loyAim(c, parts), 'a quarter of the way each new year');
}
function relWhy(o) { // what the realm o thinks of the player: { total, parts: [[label, points]] }, the greatest reason first
  const total = rel(G.player, o), m = G.relW && G.relW[o] || {}, parts = Object.keys(m).filter(n => n !== REL_OLD).map(n => [n, m[n]]).sort((a, b) => Math.abs(b[1]) - Math.abs(a[1])); let sum = 0; for (const x of parts) sum += x[1];
  const old = total - sum; if (Math.abs(old) > 1e-9) parts.push([REL_OLD, old]); return { total, parts }; // in an old save everything that came before is one row
}
function presYear(f, why) { // the prestige a new year brings for the size of the realm and the splendour of the court; the renown of its people comes besides
  const fs = F(f), court = fs.cap >= 0 ? G.prov[fs.cap].b.court || 0 : 0, put = (n, v) => { if (why && v) why.push([n, v]); return v; }, c = cultPres(f);
  if (why && c) { const m = proSum(f, 'pres') * .6; put('A brilliant court', c - m); put('Masters we keep', m); }
  return put(nProv(f) + ' provinces', nProv(f) / 6) + put(TECH.poets.n, fs.tech.poets ? 2 : 0) + put(court ? BUILD.court.n[court - 1] + ' in the capital' : '', court) + c + put(THIRD.school.n, thirds(f, 'school') * THIRD.school.pres) + put('Works that remain', workSum(f, 'pres')) + (why ? natParts(f, 'pres').reduce((t, x) => t + put(x[0], x[1]), 0) : natV(f, 'pres'));
}
const presMan = c => ctr(c, 'pres') / 2; // and for each man of renown
function presWhy(f) { // the prestige the next new year will bring: { total, parts: [[label, prestige]] }. Victories, conquests, buildings and deeds add to it as they happen
  const parts = []; let total = presYear(f, parts); for (const c of charsOf(f)) { const v = presMan(c); if (v) { parts.push([(v > 0 ? 'The renown of ' : 'The ill name of ') + c.n, v]); total += v; } } return { total, parts };
}
function knowWhy(f) { // Knowledge a season: { total, parts: [[label, amount]] }
  const parts = knowParts(f).filter(x => x[1]).map(x => [x[0], x[1]]), total = knowRate(f); let s = 0; for (const x of parts) s += x[1]; if (f !== G.player && s) parts.push(['Learning travels slowly in other lands', -.4 * s]); return { total, parts };
}
const quarterCut = f => Math.min(thirds(f, 'barracks'), THIRD.barracks.max) * THIRD.barracks.upkeep;
function upkeepWhy(f) { // the upkeep of the army in gold a season: { total, parts: [[label, gold]] }; what makes it cheaper is below zero
  const parts = [], n = {}, put = (l, v) => { if (Math.abs(v) > 1e-9) parts.push([l, v]); }; let full = 0, men = 0, log = 0;
  for (const a of armiesOf(f)) { const g = a.gen && G.chars[a.gen], m = g && ctr(g, 'logis') ? .15 : 0; for (const u of a.units) { const w = UNITS[u.t].up, h = w * (.5 + .5 * u.men / 100); n[u.t] = (n[u.t] || 0) + 1; full += w; men += h; log += h * m; } }
  for (const t of Object.keys(n).sort((a, b) => n[b] * UNITS[b].up - n[a] * UNITS[a].up)) put(UNITS[t].n + ' × ' + n[t], n[t] * UNITS[t].up);
  put('Thinned ranks', men - full); put('Generals who know supply', -log); let up = men - log; if (hasTech(f, 'guard')) { put(TECH.guard.n, -.1 * up); up *= .9; }
  const pk = artBonus(f, 'zamb', 'upkeep'); if (pk) { put(TK(f, 'zamb').n, -pk * up); up *= 1 - pk; }
  for (const x of natParts(f, 'upkeep')) put(x[0], up * x[1]); const e = estUpkeep(f); put(e < 0 ? 'The nobles serve gladly' : 'The nobles serve unwillingly', up * e); const q = quarterCut(f); if (q) put(THIRD.barracks.n, -q * (up * (1 + natV(f, 'upkeep') + e))); return { total: unitUpkeep(f), parts };
}
function roundParts(parts, total, d) { // the same rows rounded to d digits so that what is printed adds up to the printed figure
  const k = Math.pow(10, d || 0), want = Math.round(total * k), out = parts.map(x => { const y = x.slice(); y[1] = Math.floor(x[1] * k + 1e-9); return y; }); let miss = want; for (const y of out) miss -= y[1];
  const idx = parts.map((x, i) => i).sort((a, b) => (parts[b][1] * k - out[b][1]) - (parts[a][1] * k - out[a][1])); for (let i = 0; miss > 0 && idx.length; i = (i + 1) % idx.length, miss--) out[idx[i]][1]++; for (let i = idx.length - 1; miss < 0 && idx.length; i = (i + idx.length - 1) % idx.length, miss++) out[idx[i]][1]--;
  for (const y of out) y[1] /= k; return out.filter(y => y[1]);
}
function whyFaults() { // for the tests: every province, realm, servant, estate and neighbour whose reasons do not add up to the figure
  const out = [], near = (a, b) => Math.abs(a - b) < 1e-6, sum = (l, k) => l.reduce((t, x) => t + (!k || x[2] === k ? x[1] : 0), 0);
  for (let p = 0; p < G.prov.length; p++) { const i = incomeParts(p), v = provIncome(p), o = orderWhy(p), g = growthWhy(p), gi = G.prov[p].o === 'ind' ? null : growthInfo(p), bad = (k, a, b) => { if (!near(a, b)) out.push(W.P[p].name + ' ' + k + ': ' + a + ' against ' + b); };
    bad('income', sum(i.parts), v.tax + v.res + v.trade); bad('order', sum(o.parts), G.prov[p].order); bad('order ahead', sum(o.parts.filter(x => x[2] !== 'way')), o.target); if (Math.abs(o.target - orderTarget(p)) > .05) out.push(W.P[p].name + ' order ahead'); bad('growth', sum(g.parts), gi ? gi.rate * 100 : g.total);
    const cut = i.total ? sum(i.parts.filter(x => x[2] !== 'all')) : 0; if (cut) for (const k of ['tax', 'res', 'trade']) bad(k, sum(i.parts, k) * i.total / cut, v[k]);
    for (const [w, d] of [[i, 0], [i, 1], [o, 0], [g, 2]]) bad('rounded', sum(roundParts(w.parts, w.total, d)), Math.round(w.total * Math.pow(10, d)) / Math.pow(10, d)); for (const x of i.parts.concat(o.parts, g.parts)) if (!x[0] || /undefined|NaN/.test(x[0]) || !isFinite(x[1])) out.push(W.P[p].name + ' bad row ' + x); }
  const fit = (n, w, t) => { const bad = (k, a, b) => { if (!near(a, b)) out.push(n + ' ' + k + ': ' + a + ' against ' + b); }; bad('sum', sum(w.parts), t); if (w.target != null) bad('ahead', sum(w.parts.filter(x => x[2] !== 'way')), w.target); bad('rounded', sum(roundParts(w.parts, w.total, 0)), Math.round(w.total)); for (const x of w.parts) if (!x[0] || /undefined|NaN/.test(x[0]) || !isFinite(x[1]) || x[2] === 'way' && Math.abs(x[1]) < .05) out.push(n + ' bad row ' + x); };
  for (const id in G.chars) { const c = G.chars[id]; if (c.alive && F(c.f)) fit('loyalty of ' + c.n, loyWhy(c), c.loy); }
  for (const f in G.fac) if (alive(f) && f !== 'ind') for (const k in EST) { const w = estWhy(k, f); fit('mood of ' + k + ' in ' + f, w, estVal(f, k)); if (f === G.player && estOn(f)) if (Math.abs(w.target - estTarget(k)) > .05) out.push('mood ahead ' + k); }
  for (const f in G.fac) if (alive(f) && f !== 'ind') { const w = presWhy(f), u = upkeepWhy(f), k = knowWhy(f); fit('prestige of ' + f, w, presYear(f) + charsOf(f).reduce((t, c) => t + presMan(c), 0)); fit('knowledge of ' + f, k, knowRate(f)); fit('upkeep of ' + f, u, unitUpkeep(f)); }
  if (G.player) for (const f in G.fac) if (f !== 'ind' && f !== G.player) { fit('relations with ' + f, relWhy(f), rel(G.player, f)); const m = G.relW && G.relW[f]; if (G.relFull && !near(m ? Object.values(m).reduce((a, b) => a + b, 0) : 0, rel(G.player, f))) out.push('the record of relations with ' + f + ' has lost something'); }
  return out;
}
function unitUpkeep(f) {
  let up = 0; const g10 = hasTech(f, 'guard') ? .9 : 1;
  for (const a of armiesOf(f)) { const g = a.gen && G.chars[a.gen], m = g && ctr(g, 'logis') ? .85 : 1; for (const u of a.units) up += UNITS[u.t].up * m * (.5 + .5 * u.men / 100); }
  return up * g10 * (1 - artBonus(f, 'zamb', 'upkeep')) * (1 + natV(f, 'upkeep') + estUpkeep(f)) * (1 - quarterCut(f));
}
function income(f) { return countOnce(() => incomeNow(f)); }
function incomeNow(f) {
  const fs = F(f), np = partners(f), rows = {}; let tax = 0, res = 0, trade = 0, lost = 0;
  for (const p of provsOf(f)) { const i = provIncome(p, np), t = i.tax + i.res + i.trade, b = inBey(p); tax += i.tax; res += i.res; trade += i.trade; const l = b ? t * provCor(p) : 0; lost += l; const k = b ? b.id : '_', R = rows[k] || (rows[k] = { got: 0, lost: 0, kept: 0, sent: 0, n: 0 }); R.got += t; R.lost += l; R.n++; }
  const mint = fs.cap >= 0 && G.prov[fs.cap].b.mint && G.prov[fs.cap].o === f ? .12 : 0;
  let base = 12; if (f === 'rus') base = 260 + (G.year - 1748) * 2; if (f === 'ott') base = 230;
  const dm = f === G.player ? [1.25, 1, .9][G.diff] : [1, 1.1, 1.25][G.diff]; let kept = 0; const gross = ((tax + res + trade - lost) * (1 + mint) + base) * dm;
  for (const k in rows) { const R = rows[k], b = k !== '_' && beyById(k), m = (1 + mint) * dm; R.kept = b ? (R.got - R.lost) * m * b.keep : 0; R.sent = (R.got - R.lost) * m - R.kept; kept += R.kept; }
  let tribIn = 0; for (const v of vassalsOf(f)) tribIn += vassalDue(v);
  const tribOut = fs.over && alive(fs.over) ? vassalDue(f, gross) : 0;
  const up = unitUpkeep(f), sal = charsOf(f).filter(c => c.role !== 'ruler' && !c.fam).length * 4;
  const est = estCost(f), art = cultCost(f);
  let debtIn = 0, debtOut = 0; for (const x of (G.loans && G.loans.l) || []) { if (x.c === f) debtIn += debtDue(x); else if (x.d === f) debtOut += debtDue(x); } // what is paid back to us this season, and what we pay back; the gold itself goes over in intrigueTick
  return { tax, res, trade, lost, kept, rows, base, gross, tribIn, tribOut, up, sal, est, art, debtIn, debtOut, net: gross - kept + tribIn - tribOut - up - sal - est - art + debtIn - debtOut };
}
function vassalDue(v, gross) { if (gross == null) { const fs = F(v), np = partners(v); let t = 0; for (const p of provsOf(v)) { const i = provIncome(p, np); t += i.tax + i.res + i.trade; } gross = t; } return gross * .15; }
function knowParts(f) { // where Knowledge comes from, as [label, amount]
  const fs = F(f), r = ruler(f), out = [['Scribes and ulema', 2]]; if (r) out.push([r.n + "'s Cunning", cst(r, 'cun') / 4]);
  let sch = 0, court = 0, mis = 0; for (const p of provsOf(f)) { const b = G.prov[p].b; if (b.school) sch += [0, 1.2, 2.6, 4.5][lvOf(G.prov[p], 'school')]; if (fs.cap === p) { court = (b.court || 0) * .8; mis = b.mission ? 3 : 0; } }
  if (sch) out.push(['Schools', sch]); { const es = estSchool(f); if (sch && es) out.push([es > 0 ? 'Ulema teaching in the schools' : 'The ulema neglect the schools', sch * es]); const ek = cultKnow(f); if (ek) out.push(['Learned men we keep', ek]); const wk = workSum(f, 'know'); if (wk) out.push(['Books that remain', wk]); } if (court) out.push(['The court', court]); if (mis) out.push(['Foreign Quarter', mis]);
  let n = 0; const mine = Object.keys(fs.tech).length; for (const kx in G.trade) { const [a, b] = kx.split('|'); const o = a === f ? b : b === f ? a : null; if (o && alive(o) && Object.keys(F(o).tech).length > mine) n++; }
  if (n) out.push([`Trade with ${n} more learned realm${n > 1 ? 's' : ''}`, n * .5]);
  if (fs.over && GREAT[fs.over]) out.push(['Protection of ' + fname(fs.over), 2]); if (fs.tech.press) out.push(['Printing Press', 3]); if (fs.spec > G.turn) out.push(['Foreign military mission', 3]);
  if (natV(f, 'know')) out.push(['The learning of the land', natV(f, 'know')]);
  for (const m of modList(f, 'know')) out.push([m.n, m.v]);
  let c = 0; for (const ch of charsOf(f)) if (ch.tr.includes('poet') || ch.tr.includes('wise')) c++; if (c) out.push(['Poets and wise men at court', c * .5]);
  return out;
}
function knowRate(f) { let k = 0; for (const p of knowParts(f)) k += p[1]; return k * (f === G.player ? 1 : .6); }
function hasSource(f, t) {
  const fs = F(f); if (fs.spec > G.turn) return true; if (fs.cap >= 0 && G.prov[fs.cap].b.mission) return true;
  if (fs.over && hasTech(fs.over, t)) return true;
  for (const d of [G.trade, G.ally]) for (const k in d) { const [a, b] = k.split('|'); const o = a === f ? b : b === f ? a : null; if (o && alive(o) && hasTech(o, t)) return true; }
  for (const v of vassalsOf(f)) if (hasTech(v, t)) return true;
  return false;
}
// endless studies: when the borrowed arts are exhausted there is still something to refine
const ADV = { a_arms: { n: 'Art of War', br: 'mil', d: 'Drill, discipline and the lessons of our own campaigns. +3% to our soldiers in every battle, each time it is completed.' }, a_trade: { n: 'Commerce', br: 'eco', d: 'Better weights, safer roads, wider credit. +4% income from bazaars each time.' }, a_land: { n: 'Husbandry', br: 'eco', d: 'Canals cleared, registers kept, fallow land sown. +3% tax and room for up to 5% more people in every town, each time.' }, a_adm: { n: 'Administration', br: 'sta', d: 'More scribes, better registers, trusted naibs. +2 administrative reach each time.' } };
function advLvl(f, k) { const fs = G.fac[f]; return fs && fs.adv ? fs.adv[k] || 0 : 0; }
function advCost(f, k) { return Math.round(300 * Math.pow(1.3, advLvl(f, k))); }
function techSpeed(f, t) { if (ADV[t]) return 1; const tier = TECH[t].tier; if (tier === 1 || GREAT[f]) return 1; return hasSource(f, t) ? 1 : tier === 2 ? .6 : .25; }
function reqOk(f, t) { const r = TECH[t].req; if (!r) return true; for (const x of r) if (!hasTech(f, x)) return false; return true; }
// Four arts give troops of a kind that many peoples never field. For those the same art is another thing with its own name and use
const ART_ELSE = {
  zamb: { upkeep: .08, n: 'Pack Trains', d: 'Beasts of burden and a master of the baggage for every army. The upkeep of our troops is 8% less.' },
  hartil: { art: .15, n: 'Gun Drill', d: 'The pieces we have, better laid and faster served. Our guns fire 15% stronger in battle.' },
  nizam: { inf: .08, n: 'Drilled Companies', d: 'Our own foot drilled the year round, in their own fashion. They fight 8% harder in battle.' },
  merc: { rec: 1, n: 'War Contractors', d: 'Standing agreements with men who feed and clothe recruits for a fee. One more unit a season can be raised in our capital.' },
};
const artUnit = (f, t) => ROSTER[FACTIONS[f][3]].find(u => t === 'merc' ? UNITS[u].merc : UNITS[u].t === t); // the troops the art gives this people, if any
const artElse = (f, t) => ART_ELSE[t] && f !== 'ind' && !artUnit(f, t) ? ART_ELSE[t] : null;
const artBonus = (f, t, k) => { const a = hasTech(f, t) && artElse(f, t); return a ? a[k] : 0; };
const TK = (f, t) => { const a = artElse(f, t); return a ? { ...TECH[t], n: a.n, d: a.d } : TECH[t]; }; // an art as this realm knows it
function availTech(f) { const r = []; for (const t in TECH) if (!hasTech(f, t) && reqOk(f, t)) r.push(t); return r; }
function checkTech(f, t) {
  const fs = F(f);
  if (ADV[t]) { let got = false; while ((fs.tp[t] || 0) >= advCost(f, t)) { fs.tp[t] -= advCost(f, t); if (!fs.adv) fs.adv = {}; fs.adv[t] = (fs.adv[t] || 0) + 1; got = true; if (f === G.player) plog(`Our ${ADV[t].n} is refined (level ${fs.adv[t]}).`, 'good'); } return got; }
  if (fs.tech[t] || (fs.tp[t] || 0) < TECH[t].cost) return false;
  fs.tech[t] = 1; delete fs.tp[t]; if (fs.res === t) fs.res = null; fs.pres += 2;
  if (f === G.player) { plog(`We have mastered <b>${TK(f, t).n}</b>.`, 'good'); G.pend.push({ k: 'news', t: 'New Knowledge: ' + TK(f, t).n, x: TK(f, t).d }); }
  return true;
}
function orderParts(p) { // everything that pushes public order up or down, as [label, amount]
  const s = G.prov[p], P = W.P[p], f = s.o, out = [['Custom and habit', 60]]; if (f === 'ind') return out; const fs = F(f), T = fs.tech, bb = inBey(p), g = govOf(p), r = ruler(f);
  if (s.b.faith) out.push([builtName('faith', s.b.faith, p), lvOf(s, 'faith') * 7]);
  { const to = Math.round(taxAt(TAX_O, fs.tax)); if (to) out.push([taxName(fs.tax) + ' taxes (' + Math.round(fs.tax) + '%)', to]); }
  if (T.tribal) out.push(['Tribal Diplomacy', 5]); if (T.courts) out.push(['Courts of Law', 5]); if (T.taxcode) out.push(['Codified Taxation', 5]);
  if (fs.cap === p) out.push(['Seat of the court', 8 + (s.b.court || 0) * 3]);
  for (const x of NATION[f] || []) if (x[2].order) out.push([x[0], x[2].order]);
  for (const m of modList(f, 'order')) out.push([m.n, m.v]);
  { const eo = estOrder(f); if (eo) out.push([eo > 0 ? 'The ulema preach obedience' : 'The ulema preach against the court', eo]); const co = cultOrder(f); if (co) out.push(['Men of wisdom at court', co]); const cb = compactBonus(f); if (cb) out.push(['A realm the divan can truly govern', cb]); }
  if (g) out.push([(bb ? 'Beylerbey ' : 'Governor ') + g.n, ctr(g, 'order') + cst(g, 'adm')]); if (r && ctr(r, 'order')) out.push(['The ruler\'s character', Math.floor(ctr(r, 'order') / 2)]);
  const fr = FACTIONS[f][2]; if (P.rel !== fr && !T.toler) out.push([REL_NAME[P.rel] + ' people under a ' + REL_NAME[fr] + ' ruler', -Math.round((((P.rel === 'sh' && fr === 'su') || (P.rel === 'su' && fr === 'sh')) ? 6 : 12) * (1 - natV(f, 'faith')) * (1 - estBear(f)))]);
  if (s.conq) out.push(['Newly conquered (' + s.conq + ' seasons left)', -s.conq * 2.5]); if (s.siege) out.push(['Under siege', -10]);
  const rz = razedShare(p); if (rz) out.push(['Burnt villages', -rz * 14]);
  if (bb) { if (bb.calm > G.turn) out.push(['The son sits in his father\'s place', 6]); if (bb.grudge > G.turn) out.push(['The old beylerbey\'s kin nurse a grudge', -4]); if (bb.chief > G.turn) out.push(['One of their own governs', 6]); }
  const over = overload(f); if (over > 0) out.push(['Overextension: more land than the divan can handle (' + adminLoad(f).toFixed(1).replace('.0', '') + ' of ' + adminCap(f) + ')', -Math.min(24, Math.ceil(over * 1.4))]);
  if (armiesAt(p).some(a => a.f === f)) out.push(['Army in the town', 6]);
  if (f === G.player) { const dv = [8, 0, -5][G.diff]; if (dv) out.push(['Difficulty', dv]); } else out.push(['(computer realm)', 12]);
  if (fs.ob) out.push(['Deeds and events', fs.ob]);
  return out;
}
function orderTarget(p) { let o = 0; for (const x of orderParts(p)) o += x[1]; return clamp(o, 0, 100); }
// lasting effects of decisions and events: G.mods = [{ f, k, v, until, n }]
function addMod(f, k, v, seasons, n) { if (!G.mods) G.mods = []; G.mods.push({ f, k, v, until: G.turn + seasons, n }); }
function modList(f, k) { const out = []; if (G.mods) for (const m of G.mods) if (m.f === f && m.k === k && m.until > G.turn) out.push(m); return out; }
function modSum(f, k) { let v = 0; for (const m of modList(f, k)) v += m.v; return v; }
function growthParts(p) { // seasonal growth in percent of the population, as [label, percent]; the last entries are multipliers
  const s = G.prov[p], fs = F(s.o), out = [['Natural increase', .4]]; if (s.b.farm) out.push(['Irrigation', .15 * lvOf(s, 'farm')]); if (third(s, 'faith')) out.push([THIRD.faith.n, THIRD.faith.growth]); { const tg = taxAt(TAX_G, fs.tax) * .2; if (Math.abs(tg) > .004) out.push([taxName(fs.tax) + ' taxes', tg]); }
  let base = 0; for (const x of out) base += x[1]; const mul = [];
  if (fs.tech.kahriz) mul.push(['Kahriz engineering', .15]); if (fs.tech.medic) mul.push(['Quarantine & Medicine', .1]); for (const m of modList(s.o, 'growth')) mul.push([m.n, m.v]); for (const x of NATION[s.o] || []) if (x[2].growth) mul.push([x[0], x[2].growth]);
  let k = 1; for (const x of mul) k += x[1]; return { add: out, mul, rate: Math.max(0, base * k / 100) };
}
function popCapParts(p) { // what the land around a town can carry, as multiples of its starting population
  const s = G.prov[p], P = W.P[p], f = s.o, fs = f !== 'ind' ? F(f) : null, out = [['The land itself', 1.6]];
  if (s.b.farm) out.push(['Irrigation', .4 * lvOf(s, 'farm')]); if (third(s, 'faith')) out.push([THIRD.faith.n, THIRD.faith.room]); if (s.b.market) out.push(['Bazaar: settlers and craftsmen', .15 * s.b.market]); if (s.b.port) out.push(['Harbour', .15 * s.b.port]); if (s.b.works) out.push(['Workshops', .1 * s.b.works]);
  let vl = 0; for (const i of P.vill) if (!G.vill[i].d) vl += G.vill[i].l - 1; if (vl) out.push(['Improved villages', .08 * vl]);
  if (fs) { if (fs.cap === p) out.push(['Seat of the court', .5]); if (fs.tech.medic) out.push(['Quarantine & Medicine', .2]); if (fs.tech.kahriz) out.push(['Kahriz engineering', .1]); const h = advLvl(f, 'a_land'); if (h) out.push(['Husbandry (level ' + h + ')', .08 * h]); }
  return out;
}
function popCap(p) { let m = 0; for (const x of popCapParts(p)) m += x[1]; return W.P[p].pop0 * m; }
const siegeLoss = pop => Math.max(1, pop * .99); // how many are left after a season of siege
function growthInfo(p) { // population: seasonal growth, ceiling, and what holds it back
  const s = G.prov[p], P = W.P[p], fs = F(s.o), cap = popCap(p); let rate = 0, why = '';
  if (s.siege) { why = 'hunger and flight under siege'; rate = siegeLoss(s.pop) / s.pop - 1; } else if (s.order <= 35) why = 'no growth while order is 35 or lower'; else if (s.pop >= cap) why = 'at its ceiling'; else rate = growthParts(p).rate;
  return { cap, rate, why, next: (Math.floor(s.pop / 7) + 1) * 7 };
}
function buildCost(f, b, lvl, p) { let c = lvl === 3 && p != null && G.prov[p].v3 && G.prov[p].v3[b] ? THIRD[b].cost : BUILD[b].cost[lvl - 1]; if (hasTech(f, 'bank')) c *= .9; const g = p != null && govOf(p); if (g && ctr(g, 'build')) c *= .8; const r = ruler(f); if (r && ctr(r, 'build')) c *= .9; c *= 1 + natV(f, 'build') + (b === 'fort' ? natV(f, 'fort') : 0); return Math.round(c); }
function canBuild(p, b) { // returns null if ok else reason
  const s = G.prov[p], f = s.o, B = BUILD[b], lvl = (s.b[b] || 0) + 1;
  if (lvl > B.n.length) return 'Fully developed'; if (s.q) return 'Already building';
  if (B.cap && F(f).cap !== p) return 'Capital only'; if (B.coast && !W.P[p].coast) return 'Coastal only';
  const t = B.t[lvl - 1]; if (t && !hasTech(f, t)) return 'Requires ' + TECH[t].n;
  if (!s.b[b] && Object.keys(s.b).length >= slots(p)) return 'No free building slot';
  if (F(f).gold < buildCost(f, b, lvl, p)) return 'Not enough gold';
  if (s.siege) return 'Under siege';
  return null;
}
function startBuild(p, b) { if (canBuild(p, b)) return false; const s = G.prov[p], lvl = (s.b[b] || 0) + 1; F(s.o).gold -= buildCost(s.o, b, lvl, p); s.q = { b, t: BUILD[b].time[lvl - 1] }; return true; }
function supplyOf(p, f) { const s = G.prov[p], P = W.P[p]; return Math.floor((6 + s.pop / 2 + lvOf(s, 'farm') * 2) * (s.o === f ? 1.6 : .8) * (G.season === 3 && P.ter === 'm' && s.o !== f ? .5 : 1)); }
function unitsIn(p, f) { let n = 0; for (const id in G.armies) { const b = G.armies[id]; if (b.f === f && b.p === p) n += b.units.length; } return n; }
function demolishRefund(p, b) { const lvl = G.prov[p].b[b] || 0; let c = 0; for (let l = 1; l <= lvl; l++) c += l === 3 && third(G.prov[p], b) ? THIRD[b].cost : BUILD[b].cost[l - 1]; return Math.round(c * .2); }
function demolish(p, b) { const s = G.prov[p]; if (!s.b[b] || (s.q && s.q.b === b) || s.siege) return false; F(s.o).gold += demolishRefund(p, b); delete s.b[b]; UI.hook('map'); return true; }
function unitCost(f, t, p) { const T = UNITS[t]; let c = T.cost; if (hasTech(f, 'levies')) c *= .9; if (T.merc && hasTech(f, 'merc')) c *= .7; if (T.c === 'cav' && p != null && (G.prov[p].b.stable || W.P[p].res === 'horses')) c *= .85; c *= 1 + natV(f, T.c) + (T.c === 'cav' ? estHorse(f) : 0) + (T.merc ? natV(f, 'merc') : 0); return Math.round(c); }
function canRecruit(p, t) {
  const s = G.prov[p], f = s.o, T = UNITS[t], cul = FACTIONS[f][3];
  if (!ROSTER[cul].includes(t) || T.special) return 'Not available';
  if (!ownPeople(f, p)) return 'The people here will not serve us';
  if (T.b && (s.b[T.b[0]] || 0) < T.b[1]) return 'Requires ' + BUILD[T.b[0]].n[T.b[1] - 1];
  if (T.t && !hasTech(f, T.t)) return 'Requires ' + TECH[T.t].n;
  if (T.merc && !hasTech(f, 'merc') && !nearDagestan(p)) return 'Requires Highland Contracts (or a border with Dagestan)';
  if (s.rec >= recMax(p)) return 'No more recruits this season';
  if (s.pop < 1.5) return 'Too few people'; if (s.siege) return 'Under siege';
  if (F(f).gold < unitCost(f, t, p)) return 'Not enough gold';
  return null;
}
function nearDagestan(p) { const dg = q => FACTIONS[W.P[q].o0][3] === 'dg'; if (dg(p)) return true; for (const q of W.P[p].adj) { if (dg(q)) return true; } return false; }
function recMax(p) { const s = G.prov[p], f = s.o; return 1 + lvOf(s, 'barracks') + (f !== 'ind' && F(f).cap === p ? natV(f, 'rec') + artBonus(f, 'merc', 'rec') : 0); } // how many units a town can raise in a season
function recruit(p, t) {
  if (canRecruit(p, t)) return false; const s = G.prov[p], f = s.o; F(f).gold -= unitCost(f, t, p); s.rec++; s.pop -= .1;
  let a = armiesAt(p).find(x => x.f === f && x.units.length < armyMax(f) && !x.tag && !x.join); if (!a) { a = mkArmy(f, p, []); a.mp = 0; }
  a.units.push({ t, men: 100, xp: lvOf(s, 'barracks') >= 3 ? 1 : 0 }); return true;
}
if (typeof module !== 'undefined') module.exports = {};
