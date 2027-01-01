'use strict';
// ===================== PROCEDURAL TEXTURES =====================
const TX = {};
function mkCanvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
// tileable grain: R fine grit, G blotches, B broad stains
function grainCanvas() {
  const S = 256, c = mkCanvas(S, S), x = c.getContext('2d'), im = x.createImageData(S, S), d = im.data;
  /* p is a power of two, so the wrap is a mask: Safari's engine is very slow at the remainder of a division, and this one small picture took it two seconds */ const per = (px, py, p, seed) => { const fx = px / S * p, fy = py / S * p, ix = fx | 0, iy = fy | 0, u0 = fx - ix, v0 = fy - iy, u = u0 * u0 * (3 - 2 * u0), v = v0 * v0 * (3 - 2 * v0), m = p - 1, sx = seed * 131, sy = seed * 71, i0 = (ix & m) + sx, i1 = (ix + 1 & m) + sx, j0 = (iy & m) + sy, j1 = (iy + 1 & m) + sy, a = nhash(i0, j0), b = nhash(i1, j0), cc = nhash(i0, j1), dd = nhash(i1, j1); return a + (b - a) * u + (cc - a) * v + (a - b - cc + dd) * u * v; };
  for (let y = 0, i = 0; y < S; y++) for (let xx = 0; xx < S; xx++, i += 4) {
    const r = per(xx, y, 64, 1) * .45 + per(xx, y, 128, 2) * .35 + nhash(xx + 9, y + 3) * .2, g = per(xx, y, 8, 3) * .55 + per(xx, y, 16, 4) * .3 + per(xx, y, 32, 5) * .15, b = per(xx, y, 4, 6) * .6 + per(xx, y, 8, 7) * .4;
    d[i] = r * 255; d[i + 1] = g * 255; d[i + 2] = b * 255; d[i + 3] = 255;
  }
  x.putImageData(im, 0, 0); return c;
}
// the painted ground: soil colours by terrain, fields, roads, rivers. Seas are painted as sea bed (the water is a separate surface).
const GT = 2; // texture pixels per world unit
function groundCanvas() {
  const Wd = MAP.W, Hd = MAP.H, g = W.grid, n = g.length, a = mkCanvas(Wd, Hd), ax = a.getContext('2d'), im = ax.createImageData(Wd, Hd), d = im.data;
  const C = { p: [104, 132, 66], s: [164, 156, 98], d: [198, 176, 124], h: [132, 136, 82], f: [62, 98, 54], m: [116, 116, 92], w: [186, 166, 122], sea: [150, 138, 104] };
  // broad colour variation from a cheap lattice
  let seed = 31337; const lr = () => (seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff, per = 46, lw = Math.ceil(Wd / per) + 2, lh = Math.ceil(Hd / per) + 2, L = new Float32Array(lw * lh); for (let i = 0; i < L.length; i++) L[i] = lr();
  // the districts are read as much askew as the relief is (heights.js), so that desert and meadow meet along a wandering line
  const ws = 6, wl = Math.ceil(Wd / ws) + 2, wh = Math.ceil(Hd / ws) + 2, WX = new Float32Array(wl * wh), WY = new Float32Array(wl * wh); for (let j = 0; j < wh; j++) for (let k = 0; k < wl; k++) { const x0 = k * ws, y0 = j * ws; WX[j * wl + k] = (fbm(x0 / 27, y0 / 27, 3) - .5) * 26 + (fbm(x0 / 80 + 4, y0 / 80, 2) - .5) * 30; WY[j * wl + k] = (fbm(x0 / 27 + 50, y0 / 27 + 9, 3) - .5) * 26 + (fbm(x0 / 80, y0 / 80 + 70, 2) - .5) * 30; }
  for (let y = 0, i = 0; y < Hd; y++) { const fy = y / per, iy = fy | 0, v = fy - iy; for (let x = 0; x < Wd; x++, i++) {
    const fx = x / per, ix = fx | 0, u = fx - ix, k = iy * lw + ix, nz = L[k] * (1 - u) * (1 - v) + L[k + 1] * u * (1 - v) + L[k + lw] * (1 - u) * v + L[k + lw + 1] * u * v - .5, wi = ((y / ws) | 0) * wl + ((x / ws) | 0), xf = x / ws - ((x / ws) | 0), yf = y / ws - ((y / ws) | 0), bl = A => (A[wi] * (1 - xf) + A[wi + 1] * xf) * (1 - yf) + (A[wi + wl] * (1 - xf) + A[wi + wl + 1] * xf) * yf, id0 = g[i], idw = g[clamp(Math.round(y + bl(WY)), 0, Hd - 1) * Wd + clamp(Math.round(x + bl(WX)), 0, Wd - 1)], id = id0 < 0xFFF0 && idw >= 0xFFF0 ? id0 : idw;
    const c = id === SEA || id === BSEA || id === LAKE ? C.sea : id === WASTE ? C.w : C[W.P[id].ter], j = i * 4, t = id < 0xFFF0 ? W.P[id].ter : '';
    const amp = t === 'p' || t === 'f' ? 44 : 30; d[j] = c[0] + nz * amp * (t === 'p' ? 1.3 : 1); d[j + 1] = c[1] + nz * amp * .8; d[j + 2] = c[2] + nz * amp * .6; d[j + 3] = 255;
  } }
  ax.putImageData(im, 0, 0);
  // soften the seams between districts
  const b = mkCanvas(Math.ceil(Wd / 11), Math.ceil(Hd / 11)), bx = b.getContext('2d'); bx.imageSmoothingQuality = 'high'; bx.drawImage(a, 0, 0, b.width, b.height);
  const c = mkCanvas(Wd * GT, Hd * GT), x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(b, 0, 0, c.width, c.height);
  x.globalAlpha = .22; x.drawImage(a, 0, 0, c.width, c.height); x.globalAlpha = 1;
  x.scale(GT, GT); x.lineCap = 'round'; x.lineJoin = 'round';
  let sd = 99; const rr = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const land = (px, py) => px > 4 && py > 4 && px < Wd - 4 && py < Hd - 4 && g[(py | 0) * Wd + (px | 0)] < 0xFFF0;
  // farmland: strips of ploughed and sown ground around every settlement
  const FC = ['#b9aa5a', '#7f9a48', '#a08a52', '#93a85a', '#c2b270', '#6f8c44', '#8a7448'];
  const fields = (cx, cy, r0, r1, cnt) => {
    for (let k = 0; k < cnt; k++) {
      const an = rr() * 6.283, r = r0 + rr() * (r1 - r0), fx = cx + Math.cos(an) * r, fy = cy + Math.sin(an) * r; if (!land(fx, fy) || hAt(fx, fy) > 20) continue;
      const w = 3 + rr() * 5, h = 2 + rr() * 3.5, ang = rr() * 3.14; x.save(); x.translate(fx, fy); x.rotate(ang);
      x.fillStyle = FC[(rr() * FC.length) | 0]; x.globalAlpha = .78; x.fillRect(-w / 2, -h / 2, w, h);
      x.globalAlpha = .28; x.strokeStyle = '#3c3018'; x.lineWidth = .18; for (let s = -h / 2 + .45; s < h / 2; s += .55) { x.beginPath(); x.moveTo(-w / 2, s); x.lineTo(w / 2, s); x.stroke(); }
      x.globalAlpha = .5; x.lineWidth = .25; x.strokeRect(-w / 2, -h / 2, w, h); x.restore();
    }
  };
  // the beds of the rivers: silt and shingle, never blue (the water is a surface of its own, and where the bank stands above it the paint would show)
  RIVERS.forEach((R, ri) => {
    const wd = ri < 2 || ri === 3 ? 2.6 : 1.7;
    for (const pass of [0, 1, 2]) {
      x.beginPath(); riverLine(R).forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1]));
      x.strokeStyle = ['rgba(112,98,62,.5)', 'rgba(104,92,64,.85)', '#4a4a3a'][pass]; x.lineWidth = [wd + 1.6, wd, wd * .45][pass]; x.stroke();
    }
  });
  // trodden ground under towns and villages
  // not a disc: a ragged patch, worn widest where the town works, with tongues running out along its roads
  // one soft spot a colour, printed over and over: a gradient made anew for each of the fifteen thousand spots held Safari up for over two seconds
  const spots = {}, spot = col => { const c = mkCanvas(128, 128), q = c.getContext('2d'), gr = q.createRadialGradient(64, 64, 9.6, 64, 64, 64); gr.addColorStop(0, 'rgba(' + col + ',1)'); gr.addColorStop(.5, 'rgba(' + col + ',.72)'); gr.addColorStop(1, 'rgba(' + col + ',0)'); q.fillStyle = gr; q.fillRect(0, 0, 128, 128); return c; };
  const soft = (px, py, r, col, al) => { x.globalAlpha = al; x.drawImage(spots[col] || (spots[col] = spot(col)), px - r, py - r, r * 2, r * 2); x.globalAlpha = 1; };
  const worn = (px, py, r, col, al, sd2) => { soft(px, py, r * .95, col, al); for (let k = 0; k < 13; k++) { const a = k * 2.4 + sd2, n1 = nhash(sd2 * 7 + k | 0, k * 3), n2 = nhash(k * 11, sd2 * 5 + k | 0), d = r * (.45 + .62 * n1), q = r * (.2 + .4 * n2); soft(px + Math.cos(a) * d, py + Math.sin(a) * d, q, col, al * (.45 + .4 * n1)); } };
  for (let ri = 0; ri < W.roads.length; ri++) { const L = roadLine(ri); for (let i = 0; i < L.length; i += 3) { const n = nhash(ri * 13, i); if (n < .75) soft(L[i][0], L[i][1], 1.6 + n * 2.6, '172,150,106', .34); } }
  for (const P of W.P) worn(P.x, P.y, townReach(P) * .98, '176,152,110', .9, P.id * 1.7);
  W.vill.forEach((v, i) => worn(v.x, v.y, 4.4, '170,148,104', .55, i * 2.3));
  return c;
}

// ---------- flags ----------
const EMBLEM = { kar: 'sword', gan: 'crescent', shk: 'sun', shr: 'crescent', qub: 'star', bak: 'flame', der: 'tower', jav: 'crescent', tal: 'sword', nax: 'star', eri: 'sun', ili: 'hand', jar: 'swords', tab: 'sun', urm: 'sword', khy: 'crescent', mak: 'tower', qdg: 'star', ard: 'sword', sar: 'crescent', mar: 'star', zan: 'sword', gil: 'sun', geo: 'cross', ime: 'cross', min: 'cross', abk: 'hand', sha: 'crescent', ava: 'tamga', gaz: 'crescent', kai: 'star', kab: 'arrows', che: 'crescent', cir: 'arrows', nog: 'tamga', kal: 'flame', adl: 'sun', znd: 'sun', qaj: 'sunsword', afs: 'sun', rus: 'eagle', ott: 'crescent', azd: 'swords', ind: '' };
const FLAG_FIELD = { rus: '#e8c23a', ott: '#c22a2a', geo: '#f4f0e6', kal: '#e9c63c' };
function drawEmblem(x, kind, cx, cy, r, col) {
  x.fillStyle = col; x.strokeStyle = col; x.lineWidth = r * .14; x.lineCap = 'round'; x.lineJoin = 'round';
  const star = (sx, sy, sr, pts) => { x.beginPath(); for (let i = 0; i < pts * 2; i++) { const a = i * Math.PI / pts - Math.PI / 2, rr = i % 2 ? sr * .42 : sr; x.lineTo(sx + Math.cos(a) * rr, sy + Math.sin(a) * rr); } x.closePath(); x.fill(); };
  const sword = (ang, split) => { x.save(); x.translate(cx, cy); x.rotate(ang); x.beginPath(); x.moveTo(-r * .95, 0); x.lineTo(r * .35, 0); x.stroke(); if (split) { x.beginPath(); x.moveTo(r * .35, 0); x.quadraticCurveTo(r * .7, -r * .05, r, -r * .32); x.moveTo(r * .35, 0); x.quadraticCurveTo(r * .7, r * .05, r, r * .32); x.stroke(); } else { x.beginPath(); x.moveTo(r * .35, 0); x.quadraticCurveTo(r * .8, -r * .1, r, -r * .4); x.stroke(); } x.beginPath(); x.moveTo(-r * .62, -r * .28); x.lineTo(-r * .62, r * .28); x.stroke(); x.restore(); };
  if (kind === 'crescent') { x.beginPath(); x.arc(cx - r * .12, cy, r * .78, 0, 7); x.fill(); x.globalCompositeOperation = 'destination-out'; x.beginPath(); x.arc(cx + r * .14, cy, r * .64, 0, 7); x.fill(); x.globalCompositeOperation = 'source-over'; x.fillStyle = col; star(cx + r * .5, cy, r * .3, 5); }
  else if (kind === 'star') star(cx, cy, r * .9, 8);
  else if (kind === 'sun' || kind === 'sunsword') { x.beginPath(); x.arc(cx, cy, r * .46, 0, 7); x.fill(); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; x.beginPath(); x.moveTo(cx + Math.cos(a) * r * .58, cy + Math.sin(a) * r * .58); x.lineTo(cx + Math.cos(a) * r * (i % 2 ? .82 : .98), cy + Math.sin(a) * r * (i % 2 ? .82 : .98)); x.stroke(); } if (kind === 'sunsword') { x.save(); x.translate(0, r * .95); x.scale(1, .5); x.translate(0, -cy * 1); sword(0, false); x.restore(); } }
  else if (kind === 'sword') sword(-.5, true);
  else if (kind === 'swords') { sword(-.75, false); sword(Math.PI + .75, false); }
  else if (kind === 'cross') { x.fillRect(cx - r * .16, cy - r, r * .32, r * 2); x.fillRect(cx - r * 1.5, cy - r * .16, r * 3, r * .32); }
  else if (kind === 'flame') { x.beginPath(); x.moveTo(cx, cy - r); x.bezierCurveTo(cx + r * .9, cy - r * .1, cx + r * .7, cy + r * .9, cx, cy + r * .9); x.bezierCurveTo(cx - r * .7, cy + r * .9, cx - r * .8, cy + r * .1, cx - r * .25, cy - r * .2); x.bezierCurveTo(cx - r * .2, cy + r * .2, cx + r * .1, cy - r * .3, cx, cy - r); x.fill(); }
  else if (kind === 'tower') { x.fillRect(cx - r * .45, cy - r * .5, r * .9, r * 1.4); for (let i = -1; i <= 1; i++) x.fillRect(cx + i * r * .36 - r * .13, cy - r * .85, r * .26, r * .4); x.globalCompositeOperation = 'destination-out'; x.beginPath(); x.arc(cx, cy + r * .9, r * .24, Math.PI, 0); x.fill(); x.fillRect(cx - r * .24, cy + r * .5, r * .48, r * .45); x.globalCompositeOperation = 'source-over'; }
  else if (kind === 'hand') { x.beginPath(); x.roundRect(cx - r * .45, cy - r * .1, r * .9, r * 1, r * .2); x.fill(); for (let i = 0; i < 4; i++) { x.beginPath(); x.roundRect(cx - r * .45 + i * r * .235, cy - r * (i === 1 || i === 2 ? .95 : .75), r * .19, r * .9, r * .09); x.fill(); } x.beginPath(); x.roundRect(cx + r * .42, cy + r * .1, r * .22, r * .55, r * .1); x.fill(); }
  else if (kind === 'tamga') { x.beginPath(); x.arc(cx, cy - r * .2, r * .5, 0, 7); x.stroke(); x.beginPath(); x.moveTo(cx, cy + r * .3); x.lineTo(cx, cy + r * .95); x.moveTo(cx - r * .5, cy + r * .65); x.lineTo(cx + r * .5, cy + r * .65); x.stroke(); }
  else if (kind === 'arrows') { for (let i = -1; i <= 1; i++) { x.save(); x.translate(cx, cy + r * .5); x.rotate(i * .42); x.beginPath(); x.moveTo(0, r * .4); x.lineTo(0, -r * 1.2); x.stroke(); x.beginPath(); x.moveTo(0, -r * 1.45); x.lineTo(-r * .17, -r * 1.1); x.lineTo(r * .17, -r * 1.1); x.closePath(); x.fill(); x.restore(); } }
  else if (kind === 'eagle') { x.beginPath(); x.moveTo(cx, cy - r * .2); x.lineTo(cx - r * 1.1, cy - r * .75); x.lineTo(cx - r * .95, cy + r * .1); x.lineTo(cx - r * .35, cy + r * .35); x.lineTo(cx - r * .3, cy + r * .95); x.lineTo(cx, cy + r * .6); x.lineTo(cx + r * .3, cy + r * .95); x.lineTo(cx + r * .35, cy + r * .35); x.lineTo(cx + r * .95, cy + r * .1); x.lineTo(cx + r * 1.1, cy - r * .75); x.closePath(); x.fill(); x.beginPath(); x.arc(cx - r * .26, cy - r * .55, r * .2, 0, 7); x.arc(cx + r * .26, cy - r * .55, r * .2, 0, 7); x.fill(); x.fillRect(cx - r * .12, cy - r * 1.05, r * .24, r * .3); }
}
// Historical banners where one survives or is recorded (museum pieces and reconstructions from Wikimedia Commons); the rest keep an emblem on the colour of the house.
const FLAGIMG = {}, FLAG_SHAPED = { afs: 1, znd: 1, tal: 1, kal: 1, kab: 1, ili: 1, shk: 1 };
const FW = 384, FH = 252; // banners are painted large and sharp; the map and the panels scale them down
function flagPaint(f) {
  const c = TX['f_' + f], x = c.getContext('2d'), im = FLAGIMG[f]; x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, FW, FH); x.imageSmoothingQuality = 'high';
  const sheen = () => { const gr = x.createLinearGradient(0, 0, FW, 0); gr.addColorStop(0, 'rgba(0,0,0,.14)'); gr.addColorStop(.3, 'rgba(255,255,255,.06)'); gr.addColorStop(.65, 'rgba(0,0,0,.08)'); gr.addColorStop(1, 'rgba(255,255,255,.04)'); x.globalCompositeOperation = 'source-atop'; x.fillStyle = gr; x.fillRect(0, 0, FW, FH); x.globalCompositeOperation = 'source-over'; };
  if (im && im.complete && im.naturalWidth) {
    const ar = im.naturalWidth / im.naturalHeight;
    if (FLAG_SHAPED[f] || (ar > 1.15 && ar < 2.1)) x.drawImage(im, 0, 0, FW, FH); // pennants keep their outline; oblong banners are fitted whole rather than cropped
    else { const tw = Math.max(FW, FH * ar), th = tw / ar; x.drawImage(im, (FW - tw) / 2, (FH - th) / 2, tw, th); }
    if (f === 'ott') { x.save(); x.scale(3, 3); x.fillStyle = '#f6f2e8'; x.beginPath(); x.arc(58, 42, 19, 0, 7); x.fill(); x.fillStyle = '#e30a17'; x.beginPath(); x.arc(64, 42, 15.5, 0, 7); x.fill(); x.fillStyle = '#f6f2e8'; x.beginPath(); for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8 - Math.PI / 2, r = i % 2 ? 3.4 : 8; x.lineTo(84 + Math.cos(a) * r, 42 + Math.sin(a) * r); } x.fill(); x.restore(); }
    sheen(); return;
  }
  // no banner of this house is recorded: it flies one cut in the fashion of its neighbours — a pennant in the Iranian manner, a swallow-tail in the mountains and the steppe
  x.save(); x.scale(3, 3);
  const base = FLAG_FIELD[f] || FACTIONS[f][1], rgb = hex(base), lum = rgb[0] * .3 + rgb[1] * .59 + rgb[2] * .11, cul = FACTIONS[f][3], rel = FACTIONS[f][2];
  const shape = cul === 'ge' ? 0 : (cul === 'az' || cul === 'ir' || cul === 'ku') && rel === 'sh' ? 1 : 2, outline = () => { x.beginPath(); if (shape === 1) { x.moveTo(0, 0); x.lineTo(128, 30); x.lineTo(128, 38); x.lineTo(0, 84); } else if (shape === 2) { x.moveTo(0, 0); x.lineTo(128, 0); x.lineTo(92, 42); x.lineTo(128, 84); x.lineTo(0, 84); } else x.rect(0, 0, 128, 84); x.closePath(); };
  outline(); x.clip(); x.fillStyle = base; x.fillRect(0, 0, 128, 84);
  // a damask ground: small lozenges woven into the silk
  x.strokeStyle = lum > 150 ? 'rgba(90,60,20,.13)' : 'rgba(255,235,170,.11)'; x.lineWidth = .7; for (let i = -10; i < 30; i++) { x.beginPath(); x.moveTo(i * 9, 0); x.lineTo(i * 9 + 84, 84); x.moveTo(i * 9 + 84, 0); x.lineTo(i * 9, 84); x.stroke(); }
  const em = lum > 150 ? '#5a1f1a' : '#f0d27a';
  x.strokeStyle = lum > 150 ? 'rgba(90,60,20,.85)' : 'rgba(240,210,122,.95)'; x.lineWidth = 9; outline(); x.stroke(); x.strokeStyle = lum > 150 ? 'rgba(240,210,122,.6)' : 'rgba(90,60,20,.5)'; x.lineWidth = 1; outline(); x.stroke();
  const tmp = mkCanvas(FW, FH), tx = tmp.getContext('2d'); tx.scale(3, 3); drawEmblem(tx, EMBLEM[f], shape === 1 ? 40 : shape === 2 ? 46 : 64, 42, shape === 1 ? 19 : 23, em); x.restore(); x.drawImage(tmp, 0, 0); sheen();
}
function flagCanvas(f) {
  if (TX['f_' + f]) return TX['f_' + f];
  TX['f_' + f] = mkCanvas(FW, FH);
  if (typeof FLAGPNG !== 'undefined' && FLAGPNG[f] && !FLAGIMG[f]) { const im = FLAGIMG[f] = new Image(); im.onload = () => { flagPaint(f); if (TX['t_' + f]) TX['t_' + f].needsUpdate = true; if (typeof flagsLoaded === 'function') flagsLoaded(f); }; im.src = FLAGPNG[f]; }
  flagPaint(f); return TX['f_' + f];
}
function flagTexture(f) { if (TX['t_' + f]) return TX['t_' + f]; const t = new THREE.CanvasTexture(flagCanvas(f)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; TX['t_' + f] = t; return t; }
