'use strict';
// ===================== RIG: smooth bodies with joints, animated in the vertex shader =====================
// Every vertex of a figure carries: aP1/aP2 (the joints it hangs from), aB = (bone type, figure phase, facing, scale), aM = (material, limb phase).
// One geometry can hold a whole formation; each figure walks by its own phase. The mesh sets uGait = (phase, moving 0..1, time, pace).
const RG = { q: 1, T: { thigh: 1, shin: 2, uarm: 3, farm: 4, torso: 5, skirt: 6, cloak: 7, hleg: 8, hshin: 9, neck: 10, tail: 11, body: 12, fix: 13, head: 14, foot: 15, rtorso: 16, rhead: 17, hammer: 18, beat: 19 }, M: { plain: 0, cloth: 1, fur: 2, leather: 3, metal: 4, skin: 5, coat: 6, buta: 7, stripe: 8, rug: 9, face: 10, coatf: 11, hface: 12 } };
{
  const P = MB.prototype, tri0 = P.tri, geo0 = P.geo, at0 = P.at;
  P.at = function (x, y, z, ang, k) { this.ang = ang || 0; return at0.call(this, x, y, z, ang, k); };
  // anchors: the points by which things hold on to one another (a hip, a saddle, a bench); the audit compares them
  P.anchor = function (k, p, o) { (this.an || (this.an = [])).push(Object.assign({ k, p: this.X(p), sc: this.k }, o || {})); };
  P.X = function (p) { const k = this.k; return [this.ox + (p[0] * this.cs + p[2] * this.sn) * k, this.oy + p[1] * k, this.oz + (-p[0] * this.sn + p[2] * this.cs) * k]; };
  // choose the bone for what is built next; p1/p2 in the figure's own coordinates
  P.bone = function (type, p1, p2, limbPh, raw2) {
    if (!this.rb) { this.rb = []; this.r1 = []; this.r2 = []; this.rm = []; const n = this.p.length / 3; for (let i = 0; i < n; i++) { this.rb.push(0, 0, 0, 1); this.r1.push(0, 0, 0); this.r2.push(0, 0, 0); this.rm.push(this.mat || 0, 0); } }
    this.bt = type; this.b1 = p1 ? this.X(p1) : [0, 0, 0]; this.b2 = raw2 ? [raw2[0] * this.k, raw2[1] * this.k, 0] : p2 ? this.X(p2) : [0, 0, 0]; this.bl = limbPh || 0; return this;
  };
  P.m = function (id) { if (!this.rb) this.bone(0); this.mat = id; return this; };
  P.rigPush = function (n) { if (!this.rb) return; const b1 = this.b1 || [0, 0, 0], b2 = this.b2 || [0, 0, 0], t = this.bt || 0, fp = this.fph || 0, ya = this.ang || 0, k = this.k, m = this.mat || 0, bl = this.bl || 0; for (let i = 0; i < n; i++) { this.rb.push(t, fp, ya, k); this.r1.push(b1[0], b1[1], b1[2]); this.r2.push(b2[0], b2[1], b2[2]); this.rm.push(m, bl); } };
  P.tri = function (a, b, c, col) { tri0.call(this, a, b, c, col); this.rigPush(3); };
  // a triangle with its own smooth normals (figure coordinates)
  P.tri3 = function (a, b, c, na, nb, nc, col) {
    const A = this.X(a), B = this.X(b), C = this.X(c), cs = this.cs, sn = this.sn, N = n => [n[0] * cs + n[2] * sn, n[1], -n[0] * sn + n[2] * cs], Na = N(na), Nb = N(nb), Nc = N(nc);
    this.p.push(A[0], A[1], A[2], B[0], B[1], B[2], C[0], C[1], C[2]); this.n.push(Na[0], Na[1], Na[2], Nb[0], Nb[1], Nb[2], Nc[0], Nc[1], Nc[2]);
    const L = col.l || (col.l = lin(col)); this.c.push(L[0], L[1], L[2], L[0], L[1], L[2], L[0], L[1], L[2]); this.rigPush(3);
  };
  // a smooth skin over rings: each ring = { c: [x,y,z], ru, rv, (col) }; u,v are the ring's axes (found from the path, or given as ring.u / ring.v)
  P.loft = function (rings, col, o) {
    o = o || {}; let n = o.n || 10; if (RG.q < 1 && n > 5) n = Math.max(5, Math.round(n * RG.q)); else if (RG.q > 1 && n >= 8 && n < 20) n = Math.round(n * RG.q); const ref = o.ref || [0, 0, 1], R = rings.length, grid = [], cen = [];
    for (let i = 0; i < R; i++) {
      const r = rings[i], a = rings[Math.max(0, i - 1)].c, b = rings[Math.min(R - 1, i + 1)].c; let t = [b[0] - a[0], b[1] - a[1], b[2] - a[2]]; const tl = Math.hypot(t[0], t[1], t[2]) || 1; t = [t[0] / tl, t[1] / tl, t[2] / tl];
      let u = r.u, v = r.v;
      if (!u) { u = [ref[1] * t[2] - ref[2] * t[1], ref[2] * t[0] - ref[0] * t[2], ref[0] * t[1] - ref[1] * t[0]]; const ul = Math.hypot(u[0], u[1], u[2]) || 1; u = [u[0] / ul, u[1] / ul, u[2] / ul]; v = [t[1] * u[2] - t[2] * u[1], t[2] * u[0] - t[0] * u[2], t[0] * u[1] - t[1] * u[0]]; }
      const row = []; for (let j = 0; j < n; j++) { const th = j / n * 6.2832, f = r.f ? r.f(th) : 1, cu = Math.cos(th) * r.ru * f, cv = Math.sin(th) * (r.rv == null ? r.ru : r.rv) * f; row.push([r.c[0] + u[0] * cu + v[0] * cv, r.c[1] + u[1] * cu + v[1] * cv, r.c[2] + u[2] * cu + v[2] * cv]); }
      grid.push(row); cen.push(r.c);
    }
    const nrm = []; for (let i = 0; i < R; i++) { const row = []; for (let j = 0; j < n; j++) { const p = grid[i][j], a = grid[i][(j + 1) % n], b = grid[i][(j + n - 1) % n], c = grid[Math.min(R - 1, i + 1)][j], d = grid[Math.max(0, i - 1)][j], e1 = [a[0] - b[0], a[1] - b[1], a[2] - b[2]], e2 = [c[0] - d[0], c[1] - d[1], c[2] - d[2]]; let nx = e1[1] * e2[2] - e1[2] * e2[1], ny = e1[2] * e2[0] - e1[0] * e2[2], nz = e1[0] * e2[1] - e1[1] * e2[0]; let l = Math.hypot(nx, ny, nz); if (l < 1e-6) { nx = p[0] - cen[i][0]; ny = p[1] - cen[i][1]; nz = p[2] - cen[i][2]; l = Math.hypot(nx, ny, nz) || 1; } nx /= l; ny /= l; nz /= l; if (nx * (p[0] - cen[i][0]) + ny * (p[1] - cen[i][1]) + nz * (p[2] - cen[i][2]) < 0) { nx = -nx; ny = -ny; nz = -nz; } row.push([nx, ny, nz]); } nrm.push(row); }
    // wind every face counter-clockwise as seen from outside, so that two-sided lighting never mistakes the skin for its lining
    let flip = false; { let best = 0; for (let i = 0; i + 1 < R && !best; i++) for (let j = 0; j < n; j += Math.max(1, n >> 2)) { const A = grid[i][j], B = grid[i][(j + 1) % n], C = grid[i + 1][(j + 1) % n], gx = (B[1] - A[1]) * (C[2] - A[2]) - (B[2] - A[2]) * (C[1] - A[1]), gy = (B[2] - A[2]) * (C[0] - A[0]) - (B[0] - A[0]) * (C[2] - A[2]), gz = (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]), N = nrm[i][j], d = gx * N[0] + gy * N[1] + gz * N[2]; if (Math.abs(d) > 1e-7) { best = d; break; } } flip = best < 0; }
    for (let i = 0; i + 1 < R; i++) { const cl = rings[i].col || col; for (let j = 0; j < n; j++) { const j1 = (j + 1) % n, A = grid[i][j], B = grid[i][j1], C = grid[i + 1][j1], D = grid[i + 1][j], nA = nrm[i][j], nB = nrm[i][j1], nC = nrm[i + 1][j1], nD = nrm[i + 1][j]; if (flip) { this.tri3(A, C, B, nA, nC, nB, cl); this.tri3(A, D, C, nA, nD, nC, cl); } else { this.tri3(A, B, C, nA, nB, nC, cl); this.tri3(A, C, D, nA, nC, nD, cl); } } }
    const cap = (i, s) => { const r = rings[i], a = rings[i === 0 ? 1 : R - 2].c, nn = [r.c[0] - a[0], r.c[1] - a[1], r.c[2] - a[2]], l = Math.hypot(nn[0], nn[1], nn[2]) || 1, N = [nn[0] / l, nn[1] / l, nn[2] / l]; for (let j = 0; j < n; j++) { const j1 = (j + 1) % n; if (!!s !== flip) this.tri3(r.c, grid[i][j1], grid[i][j], N, nrm[i][j1], nrm[i][j], r.col || col); else this.tri3(r.c, grid[i][j], grid[i][j1], N, nrm[i][j], nrm[i][j1], r.col || col); } };
    if (!o.open) { cap(0, 1); cap(R - 1, 0); }
  };
  // a rounded limb between two points
  P.limb = function (a, b, ra, rb, col, n, ref) { const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], l = Math.hypot(d[0], d[1], d[2]) || 1, t = [d[0] / l, d[1] / l, d[2] / l], q = (p, s) => [p[0] + t[0] * s, p[1] + t[1] * s, p[2] + t[2] * s]; this.loft([{ c: q(a, -ra * .55), ru: ra * .5 }, { c: q(a, -ra * .25), ru: ra * .88 }, { c: a, ru: ra }, { c: b, ru: rb }, { c: q(b, rb * .25), ru: rb * .88 }, { c: q(b, rb * .55), ru: rb * .5 }], col, { n: n || 8, ref: ref || (Math.abs(t[2]) > .9 ? [0, 1, 0] : [0, 0, 1]) }); };
  // a smooth ellipsoid
  P.ell = function (x, y, z, rx, ry, rz, col, n, rg) { rg = rg || 5; if (RG.q < 1) { rg = Math.min(rg, 3); if (rx + ry + rz < .4) { if (rx + ry + rz < .22) return; rg = 2; n = 4; } } const rings = []; for (let i = 0; i <= rg; i++) { const a = -1.5708 + i / rg * 3.1416, s = Math.max(.04, Math.cos(a)); rings.push({ c: [x, y + Math.sin(a) * ry, z], ru: rx * s, rv: rz * s, u: [1, 0, 0], v: [0, 0, 1] }); } this.loft(rings, col, { n: n || 8 }); };
  P.geo = function () { const g = geo0.call(this); g.userData.an = this.an || []; if (this.rb) { g.setAttribute('aB', packH(this.rb, 4)); g.setAttribute('aP1', packH(this.r1, 3)); g.setAttribute('aP2', packH(this.r2, 3)); g.setAttribute('aM', packH(this.rm, 2)); g.computeBoundingSphere(); g.boundingSphere.radius *= 1.15; geoIndex(g); } return g; };
}
// ---------- the material ----------
const SKIRT_PUSH = 0.85; // how far the skirt goes with the knee under it (1 = as far)
const RIG_VS = `
attribute vec3 aP1; attribute vec3 aP2; attribute vec4 aB; attribute vec2 aM;
uniform vec4 uGait; varying vec2 vM; varying vec3 vOP; varying vec3 vON;
vec3 rgRot(vec3 d, vec3 ax, float a) { float c = cos(a), s = sin(a); return d * c + cross(ax, d) * s + ax * dot(ax, d) * (1.0 - c); }
void rigAll(inout vec3 p, inout vec3 n) {
  float t = aB.x; if (t < 0.5) return;
  float ph = uGait.x + aB.y, mv = uGait.y, tm = uGait.z, k = aB.w, lp = ph + aM.y, pace = uGait.w;
  #ifdef USE_INSTANCING
  { float ip = fract(instanceMatrix[3].x * 0.173 + instanceMatrix[3].z * 0.291) * 6.2832; ph += ip; lp += ip; }
  #endif
  float cy = cos(aB.z), sy = sin(aB.z); vec3 X = vec3(cy, 0.0, -sy), Zf = vec3(sy, 0.0, cy), ax1 = X;
  float work = step(1.5, pace); pace = min(pace, 1.0);
  float a1 = 0.0, a2 = 0.0, dy = 0.0, sw = 0.5 + 0.25 * pace; vec3 ax2 = X;
  float idle = 1.0 - mv, hind = step(0.05, fract(aM.y / 3.14159 + 0.001) ) * step(fract(aM.y / 3.14159 + 0.001), 0.95);
  if (t > 7.5 && t < 9.5) { float gl = ph + (hind > 0.5 ? 3.14159 : 0.0) + (aM.y > 1.5 ? 0.55 : 0.0); lp = mix(lp, gl, pace); }
  float bow = work * (0.32 + 0.24 * sin(tm * 3.1 + aB.y * 2.0)) + (0.045 + 0.13 * pace) * mv; // at work a man bends to the hoe; walking he leans into his stride
  float shift = idle * smoothstep(0.3, 0.95, sin(tm * 0.19 + aB.y * 3.0)) * (aM.y < 1.0 ? 1.0 : 0.0); float a3 = 0.0;
  #ifdef USE_INSTANCING
  float talk = 0.0; // men in the ranks stand to attention
  #else
  float talk = idle * smoothstep(0.5, 0.82, sin(tm * 0.33 + aB.y * 4.0 + aM.y * 1.35 + modelMatrix[3].x * 0.73 + modelMatrix[3].z * 0.41)) * (1.0 - step(1.5, uGait.w)); // now and then a standing man lifts a hand as he speaks
  #endif
  bool quad = (t > 7.5 && t < 12.5) || t > 15.5;
  if (!quad) dy = (abs(sin(ph)) - 0.5) * 0.16 * mv * k; else dy = sin(2.0 * ph + 0.6) * (0.12 + 0.2 * pace) * mv * k;
  if (t > 18.5) { a1 = -0.16 * max(0.0, sin(tm * 9.0 + aM.y)) ; } // the drummer's arms, by turns
  else if (t > 17.5) { float c = fract(tm * 0.62), up = smoothstep(0.0, 0.55, c), dn = smoothstep(0.62, 0.74, c); a1 = 1.8 * (1.0 - up + dn) - 0.12 * smoothstep(0.76, 0.82, c) * (1.0 - smoothstep(0.82, 0.95, c)); dy = 0.0; } // the smith's arm: slowly up, quickly down, a small rebound
  else if (t < 1.5) { a1 = -sin(lp) * sw * mv - shift * 0.15; }
  else if (t < 2.5 || (t > 14.5 && t < 15.5)) { a1 = -sin(lp) * sw * mv - shift * 0.15; a2 = (max(0.0, cos(lp)) * (0.8 + 0.5 * pace) + max(0.0, sin(lp + 0.5)) * 0.12) * mv + shift * 0.32;
    if (t > 14.5) a3 = (max(0.0, -sin(lp)) * 0.6 - max(0.0, sin(lp)) * 0.3) * mv - shift * 0.17; }
  else if (t < 3.5) { a1 = -sin(lp) * (0.42 + 0.3 * pace) * mv + 0.02 - talk * 0.3; }
  else if (t < 4.5) { a1 = -sin(lp) * (0.42 + 0.3 * pace) * mv + 0.02; a2 = -(0.22 + 0.5 * pace + 0.22 * sin(lp)) * mv - 0.06 - talk * (1.25 + 0.22 * sin(tm * 3.3 + aM.y) + 0.12 * sin(tm * 7.1)); a1 -= talk * 0.3; }
  else if (t < 5.5) { ax1 = vec3(0.0, 1.0, 0.0); a1 = sin(ph) * 0.07 * mv + sin(tm * 0.9 + aB.y * 3.0) * 0.02 * idle; p.y += sin(tm * 1.6 + aB.y * 4.0) * 0.012 * k * clamp((p.y - aP1.y) / (2.0 * k), 0.0, 1.0); }
  else if (t < 6.5) { float w = clamp((aP1.y - p.y) / max(aP2.x, 0.01), 0.0, 1.0); vec3 r = p - aP1; float lx = clamp(dot(r, X) / (0.42 * k), -1.0, 1.0), rz = clamp(dot(r, Zf) / (0.5 * k), -1.0, 1.0); // each half of the skirt is pushed out by its own knee, before and behind
    float D = (-sin(ph) * lx * sw * mv + shift * 0.3 * max(0.0, -lx)) * clamp(aP1.y - p.y - 0.5 * k, 0.0, 2.4 * k); p += Zf * (D * mix(0.3, ${SKIRT_PUSH.toFixed(2)}, smoothstep(-0.1, 0.7, sign(D) * rz)) + sin(tm * 1.3 + aB.y) * 0.03 * w * k); }
  else if (t < 7.5) { float w = clamp((aP1.y - p.y) / max(aP2.x, 0.01), 0.0, 1.0); w *= w; p -= Zf * ((0.5 * mv + 0.08 + sin(tm * 2.1 + p.y * 0.8 + aB.y) * (0.07 + 0.1 * mv)) * w * k * 2.0); p += X * (sin(tm * 1.4 + p.y * 0.6) * 0.06 * w * k); }
  else if (t < 9.5) { float paw = (aM.y < 0.1 ? 1.0 : 0.0) * idle * smoothstep(0.9, 1.0, sin(tm * 0.33 + aB.y * 3.0)) * (0.6 + 0.4 * sin(tm * 7.0));
    a1 = -sin(lp) * (0.42 + 0.3 * pace) * mv - paw * 0.45; if (t > 8.5) a2 = max(0.0, cos(lp)) * (0.95 + 0.45 * pace) * mv + paw * 1.1; }
  else if (t < 10.5) { float toss = smoothstep(0.93, 1.0, sin(tm * 0.21 + aB.y * 9.0)); a1 = sin(2.0 * ph) * (0.05 + 0.05 * pace) * mv + sin(tm * 0.55 + aB.y * 5.0) * 0.035 - 0.06 * mv * pace + idle * (toss * sin(tm * 9.0) * 0.07 + smoothstep(0.6, 1.0, sin(tm * 0.13 + aB.y * 4.0)) * 0.22); }
  else if (t < 11.5) { ax1 = Zf; a1 = sin(tm * 1.7 + aB.y * 7.0) * 0.2 * (0.5 + 0.5 * smoothstep(-0.2, 0.6, sin(tm * 0.4 + aB.y))); p = aP1 + rgRot(p - aP1, X, -0.75 * mv * pace - 0.06 * mv); n = rgRot(n, X, -0.75 * mv * pace); }
  else if (t > 15.5 && t < 16.5) { a1 = 0.2 * pace * mv + sin(2.0 * ph + 2.2) * (0.025 + 0.03 * pace) * mv + sin(tm * 0.8 + aB.y * 3.0) * 0.012 * idle; }
  else if (t > 16.5) { ax2 = vec3(0.0, 1.0, 0.0); float look = sin(tm * 0.37 + aB.y * 5.0); a2 = (smoothstep(0.35, 0.9, look) - smoothstep(0.35, 0.9, -look)) * 0.5 * (0.3 + 0.7 * idle); a1 = 0.2 * pace * mv + sin(2.0 * ph + 2.2) * (0.025 + 0.03 * pace) * mv; }
  else if (t > 13.5 && t < 14.5) { ax1 = vec3(0.0, 1.0, 0.0); ax2 = vec3(0.0, 1.0, 0.0); a1 = sin(ph) * 0.07 * mv; float look = sin(tm * 0.37 + aB.y * 5.0), lk2 = sin(tm * 0.23 + aB.y * 2.0); a2 = (smoothstep(0.35, 0.9, look) - smoothstep(0.35, 0.9, -look)) * 0.5 * (0.35 + 0.65 * idle) * step(-0.3, lk2) - sin(ph) * 0.05 * mv; p.y += sin(tm * 1.6 + aB.y * 4.0) * 0.012 * k; }
  if (a3 != 0.0) { vec3 ank = aP2 + vec3(0.0, -2.25 * k, 0.0) - Zf * (0.1 * k); p = ank + rgRot(p - ank, X, a3); n = rgRot(n, X, a3); }
  if (a2 != 0.0) { p = aP2 + rgRot(p - aP2, ax2, a2); n = rgRot(n, ax2, a2); }
  if (a1 != 0.0) { p = aP1 + rgRot(p - aP1, ax1, a1); n = rgRot(n, ax1, a1); }
  if (bow > 0.0 && ((t > 2.5 && t < 5.5) || (t > 13.5 && t < 14.5))) { vec3 wp = (t < 4.5) ? vec3(aP1.x, aP1.y - 2.02 * k, aP1.z) : aP1; p = wp + rgRot(p - wp, X, bow); n = rgRot(n, X, bow); }
  p.y += dy * (1.0 + pace * 0.8);
}`;
const RIG_FS = `
varying vec3 vHd; varying vec2 vM; varying vec3 vOP; varying vec3 vON; uniform sampler2D tFab; uniform float uTex;
float rgH(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
float rgNoise(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(mix(rgH(i), rgH(i + vec3(1,0,0)), f.x), mix(rgH(i + vec3(0,1,0)), rgH(i + vec3(1,1,0)), f.x), f.y), mix(mix(rgH(i + vec3(0,0,1)), rgH(i + vec3(1,0,1)), f.x), mix(rgH(i + vec3(0,1,1)), rgH(i + vec3(1,1,1)), f.x), f.y), f.z); }`;
// The face, painted. h: x to the side, y up from the chin, z forward, in head units (the crown is at 1.33); code: see rigHead
const FACE_FS = `
void faceFS(inout vec3 c, vec3 h, float code) {
  code = floor(code + 0.5); float kind = mod(code, 8.0), old = mod(floor(code / 8.0), 2.0), brw = mod(floor(code / 16.0), 4.0) / 3.0, grey = floor(code / 64.0) / 3.0;
  float x = abs(h.x), y = h.y, w = max(fwidth(h.y), 0.003), fem = step(4.5, kind) * step(kind, 5.5), boy = step(3.5, kind) * step(kind, 4.5), fr = smoothstep(0.02, 0.2, h.z);
  vec3 skin = c, hair = mix(vec3(0.022, 0.015, 0.011), vec3(0.56, 0.54, 0.5), grey); float hn = rgNoise(vec3(h.x * 34.0, h.y * 11.0, h.z * 34.0));
  // blood under the skin: cheeks, nose and ears warmer, the jaw cooler; shade in the sockets and under the lip and the brow
  c = mix(c, c * vec3(1.12, 0.74, 0.66), 0.5 * smoothstep(0.17, 0.0, length(vec2(x - 0.31, (y - 0.5) * 1.1))) + 0.35 * smoothstep(0.12, 0.0, length(vec2(x, (y - 0.52) * 0.8))));
  c *= 1.0 - 0.34 * fr * smoothstep(0.17, 0.03, length(vec2(x - 0.18, (y - 0.77) * 1.5))); c *= 1.0 - 0.22 * fr * smoothstep(0.1, 0.0, length(vec2(x * 0.7, (y - 0.185) * 2.0)));
  c *= 0.96 + 0.08 * rgNoise(h * 26.0);
  // age: the brow lined, folds from nose to mouth, crow's feet
  if (old > 0.5) { float ln = smoothstep(0.012 + w, 0.0, abs(fract((y - 0.93 + 0.02 * cos(h.x * 9.0)) / 0.055) - 0.5) * 0.055) * smoothstep(0.92, 0.95, y) * smoothstep(0.32, 0.2, x); float nl = smoothstep(0.018 + w, 0.0, abs(x - mix(0.24, 0.11, smoothstep(0.28, 0.52, y)))) * smoothstep(0.24, 0.32, y) * smoothstep(0.54, 0.48, y); float cf = smoothstep(0.012 + w, 0.0, abs(fract((y - 0.75 - (x - 0.3) * 0.5) / 0.04) - 0.5) * 0.04) * smoothstep(0.31, 0.34, x) * smoothstep(0.42, 0.37, x) * smoothstep(0.09, 0.05, abs(y - 0.75)); c *= 1.0 - fr * (0.2 * ln + 0.3 * nl + 0.2 * cf); }
  // the beard on the cheeks and round the mouth
  float bd = 0.0; if (kind < 3.5) { float edge = mix(0.2, 0.44, smoothstep(0.1, 0.34, x)) + 0.4 * smoothstep(0.38, 0.47, x) + (hn - 0.5) * 0.07; if (kind > 2.5) edge = mix(0.2, -0.2, smoothstep(0.12, 0.3, x)) + (hn - 0.5) * 0.05; bd = smoothstep(edge + 0.02, edge - 0.03, y);
    bd = max(bd, smoothstep(0.035, 0.0, abs(x - 0.165) - 0.012) * smoothstep(0.4, 0.34, y) * step(y, 0.4)); c = mix(c, kind < 0.5 ? skin * vec3(0.5, 0.5, 0.52) : hair * (0.7 + 0.9 * hn), bd * (kind < 0.5 ? 0.62 : 0.97)); }
  else if (kind > 5.5) c = mix(c, c * vec3(0.8, 0.84, 0.88), 0.6 * smoothstep(0.42, 0.3, y)); // a shaven jaw
  // the mouth
  { float t = x / 0.13, up = 0.275 + 0.034 * (1.0 - t * t) - 0.012 * smoothstep(0.035, 0.0, x), lo = 0.275 - 0.04 * (1.0 - t * t); float m = smoothstep(up + w, up - w, y) * smoothstep(lo - w, lo + w, y) * step(t, 1.0) * fr; vec3 lc = fem > 0.5 ? vec3(0.5, 0.09, 0.08) : skin * vec3(0.78, 0.42, 0.38); if (y > 0.275) lc *= 0.8; c = mix(c, lc, m); c *= 1.0 - 0.6 * fr * smoothstep(0.007 + w, 0.0, abs(y - 0.275 + 0.008 * cos(x * 22.0))) * smoothstep(0.15, 0.12, x); }
  // the eye: white, iris, pupil, a glint; the upper lid with its lashes, the crease above it
  { float ex = x - 0.19, ey = y - 0.745 - ex * 0.08, t = ex / 0.098, a = 1.0 - t * t, up = 0.047 * a, lo = -0.03 * a; float inside = smoothstep(up + w, up - w, ey) * smoothstep(lo - w, lo + w, ey) * step(0.0, a) * fr;
    vec3 e = vec3(0.74, 0.7, 0.64) * (0.72 + 0.28 * smoothstep(0.045, 0.0, ey)); float r = length(vec2(ex, ey - 0.007)); e = mix(e, vec3(0.13, 0.065, 0.03), smoothstep(0.037 + w, 0.037 - w, r)); e = mix(e, vec3(0.01), smoothstep(0.019 + w, 0.019 - w, r)); e += 0.7 * smoothstep(0.011 + w, 0.004, length(vec2(h.x - sign(h.x) * 0.19 + 0.013, ey - 0.021)));
    c = mix(c, e, inside); float lid = smoothstep(0.011 + 0.006 * fem + w, 0.003, abs(ey - up)) * step(-0.05, a) * fr; c = mix(c, vec3(0.02, 0.014, 0.012), 0.92 * lid); c *= 1.0 - 0.35 * fr * smoothstep(0.006 + w, 0.0, abs(ey - up - 0.026)) * step(0.0, a); c *= 1.0 - 0.25 * fr * smoothstep(0.006 + w, 0.0, abs(ey - lo)) * step(0.0, a); }
  // the brow, hair by hair
  { float t = (x - 0.2) / 0.155, mid = 0.866 + 0.028 * (1.0 - t * t) + 0.007 * t, th = (0.016 + 0.016 * brw) * (1.0 - 0.5 * fem) * (1.0 - 0.65 * smoothstep(0.0, 1.0, t)); float b = smoothstep(th + 0.008 + w, th - 0.004, abs(y - mid) + (hn - 0.5) * 0.014) * smoothstep(1.02, 0.85, abs(t)) * fr; c = mix(c, hair, 0.92 * b); }
  // hair at the temples and the back of the head; a woman's parting
  { float hl = fem > 0.5 ? 1.05 - 0.09 * smoothstep(0.02, 0.3, x) - 0.5 * smoothstep(0.38, 0.5, x) : 1.12 - 0.5 * smoothstep(0.4, 0.5, x) - boy * 0.02; float k = max(smoothstep(hl - 0.01, hl + 0.03, y + (hn - 0.5) * 0.02), smoothstep(0.0, -0.08, h.z) * smoothstep(0.3, 0.42, y)); c = mix(c, hair * (0.75 + 0.6 * hn), k); }
}`;
// The cut of a coat, drawn on its breast. h: from the middle of the waist, the shoulders at 2.2; code: pattern + 4 * cut (0 a robe crossed over, 1 a çuxa open at the breast with cartridge pockets, 2 a uniform, 3 a woman's short jacket over her shirt) + 16 * the shirt beneath + 64 * gold + 128 * no pockets
const COAT_FS = `
void coatFS(inout vec3 c, vec3 h, float code) {
  float cut = mod(floor(code / 4.0), 4.0), un = mod(floor(code / 16.0), 4.0), gold = mod(floor(code / 64.0), 2.0), nopk = floor(code / 128.0), fr = smoothstep(0.05, 0.25, h.z), x = h.x, ax = abs(x), y = h.y, w = max(fwidth(h.y), 0.004), lum = dot(c, vec3(0.3, 0.59, 0.11));
  vec3 trim = gold > 0.5 ? vec3(0.62, 0.42, 0.12) : lum > 0.16 ? c * 0.38 : c * 1.9 + 0.05, under = un < 0.5 ? vec3(0.62, 0.57, 0.47) : un < 1.5 ? vec3(0.3, 0.05, 0.05) : un < 2.5 ? vec3(0.06, 0.09, 0.2) : vec3(0.05, 0.045, 0.045);
  c *= 1.0 - 0.3 * smoothstep(0.022 + w, 0.0, abs(ax - 0.9 - 0.03 * sin(y * 3.0))) * smoothstep(1.0, 1.5, y); // the seam of the sleeve
  if (cut < 0.5) { float e = x - mix(-0.12, 0.27, smoothstep(0.0, 2.3, y)); c *= 1.0 - 0.28 * fr * smoothstep(0.11, 0.0, e) * step(0.0, e); c = mix(c, trim, fr * 0.85 * smoothstep(0.035 + w, 0.03 - w, abs(e + 0.035))); float v = smoothstep(0.2 + w, 0.2 - w, ax + (2.42 - y) * 0.62); c = mix(c, under, v * fr); }
  else if (cut < 1.5) { float vw = 0.02 + 0.33 * smoothstep(0.35, 2.4, y), inside = smoothstep(vw + w, vw - w, ax) * fr * step(0.18, y); vec3 u = under * (0.9 + 0.12 * sin(y * 60.0)); float by2 = fract(y / 0.17) - 0.5; u = mix(u, gold > 0.5 ? trim : vec3(0.5, 0.47, 0.4), smoothstep(0.034 + w, 0.02, length(vec2(x, by2 * 0.17)))); u *= 1.0 - 0.3 * smoothstep(0.1, 0.0, vw - ax);
    c = mix(c, u, inside); c = mix(c, trim, fr * smoothstep(0.03 + w, 0.022 - w * 0.5, abs(ax - vw - 0.02)) * step(0.1, y));
    vec2 p = vec2(ax - 0.52, y - 1.43 + (ax - 0.52) * 0.1), b = abs(p) - vec2(0.375, 0.22); float d = max(b.x, b.y); float pk = smoothstep(w, -w, d) * fr * (1.0 - nopk); c *= 1.0 - 0.2 * pk; float ribs = abs(fract((ax - 0.145) / 0.15) - 0.5) * 0.15; c *= 1.0 - 0.35 * pk * smoothstep(0.066, 0.075, ribs); c = mix(c, trim, 0.8 * fr * (1.0 - nopk) * smoothstep(0.016 + w, 0.008, abs(d))); }
  else if (cut > 2.5) { float vw = 0.05 + 0.42 * smoothstep(0.3, 1.5, y) * (1.0 - 0.25 * smoothstep(1.7, 2.4, y)), inside = smoothstep(vw + w, vw - w, ax) * fr * step(0.12, y); vec3 u = under * (0.92 + 0.1 * sin(ax * 70.0)); u = mix(u, vec3(0.62, 0.42, 0.12), smoothstep(0.016 + w, 0.008, abs(x)) * step(y, 1.9)); vec2 cp = vec2(fract(x / 0.13) - 0.5, fract(y / 0.15) - 0.5); u = mix(u, vec3(0.7, 0.5, 0.17), smoothstep(0.34 + w * 5.0, 0.3, length(cp)) * step(1.55, y) * step(y, 2.0)); // rows of coins sewn on the shirt
    c = mix(c, u, inside); c = mix(c, vec3(0.62, 0.42, 0.12), fr * smoothstep(0.034 + w, 0.024, abs(ax - vw - 0.025)) * step(0.1, y)); c = mix(c, vec3(0.62, 0.42, 0.12), 0.8 * fr * smoothstep(0.012 + w, 0.006, abs(ax - vw - 0.095)) * step(0.1, y)); }
  else { c = mix(c, vec3(0.5, 0.03, 0.03), fr * smoothstep(0.02 + w, 0.012, abs(x - 0.05))); c *= 1.0 - 0.25 * fr * smoothstep(0.05, 0.0, x - 0.06) * step(0.06, x); }
}`;
// The head of a horse, an ass or an ox. h: x to the side, y down the nose from the poll (the lips at 2.3), z out through the forehead; code: kind (0 horse, 1 ass, 2 ox, 3 camel) + 4 * blaze + 8 * bridle + 16 * gilt
const HORSE_FS = `
void horseFS(inout vec3 c, vec3 h, float code) {
  code = floor(code + 0.5); float kind = mod(code, 4.0), blz = mod(floor(code / 4.0), 2.0), tack = mod(floor(code / 8.0), 2.0), gilt = floor(code / 16.0), ax = abs(h.x), s = h.y, v = h.z, w = max(fwidth(h.y), 0.004), side = smoothstep(0.1, 0.2, ax), n = rgNoise(h * 9.0);
  vec3 base = c; float lum = dot(c, vec3(0.3, 0.59, 0.11));
  c *= 1.0 - 0.25 * smoothstep(0.3, 0.0, length(vec2((s - 0.95) * 0.7, v + 0.02))) * side; // the hollow behind the bone of the nose
  if (blz > 0.5) c = mix(c, vec3(0.78, 0.75, 0.7), smoothstep(0.1 + w, 0.1 - w, h.x * sign(h.x) - 0.03 * sin(s * 5.0) - 0.04 * (n - 0.5)) * smoothstep(0.02, 0.14, v) * smoothstep(0.2, 0.3, s) * smoothstep(2.15, 2.0, s));
  vec3 mzc = kind > 2.5 ? c * 0.8 : kind > 0.5 && kind < 1.5 ? vec3(0.62, 0.58, 0.52) : mix(c * 0.45, vec3(0.1, 0.075, 0.07), 0.5); c = mix(c, mzc, smoothstep(1.7, 2.1, s + (n - 0.5) * 0.2) * (lum > 0.4 ? 0.75 : 0.85)); // the soft dark muzzle; an ass's is pale
  c = mix(c, vec3(0.012), side * smoothstep(0.1, 0.07, length(vec2((s - 2.08) * 0.85 - (v - 0.1) * 0.5, (v - 0.1) * 1.5)))); // the nostril
  c *= 1.0 - 0.6 * smoothstep(0.02 + w, 0.0, abs(v + 0.13 + 0.05 * (2.3 - s))) * smoothstep(1.78, 1.9, s); // the line of the lips
  { vec2 e = vec2(s - 0.56, v - 0.17); e = vec2(e.x * 0.92 + e.y * 0.4, e.y * 0.92 - e.x * 0.4); float d = length(e * vec2(1.0, 1.55)); // the eye: large, dark, wet
    if (kind > 0.5 && kind < 1.5) c = mix(c, vec3(0.6, 0.56, 0.5), side * smoothstep(0.24, 0.16, d)); c *= 1.0 - 0.45 * side * smoothstep(0.2, 0.12, d); vec3 ey = mix(vec3(0.05, 0.024, 0.012), vec3(0.006), smoothstep(0.075, 0.045, length(e * vec2(0.9, 1.5)))); ey += 0.75 * smoothstep(0.022 + w, 0.008, length(e - vec2(-0.03, 0.026))) + 0.1 * smoothstep(0.03, -0.04, e.y); c = mix(c, ey, side * smoothstep(0.118 + w, 0.112 - w, d));
    c = mix(c, vec3(0.015), 0.85 * side * smoothstep(0.018 + w, 0.004, abs(d - 0.122)) * smoothstep(-0.03, 0.03, e.y)); c *= 1.0 - 0.3 * side * smoothstep(0.014 + w, 0.0, abs(d - 0.175)) * step(0.0, e.y); }
  if (tack > 0.5) { vec3 lt = kind > 2.5 ? vec3(0.42, 0.04, 0.03) : vec3(0.13, 0.06, 0.03), md = gilt > 0.5 ? vec3(0.66, 0.45, 0.12) : vec3(0.5, 0.5, 0.52); float nb = abs(s - 1.42) - 0.055, bb = max(abs(s - 0.2 - 0.12 * ax) - 0.05, 0.02 - v), ck = max(max(abs(v + 0.06 + 0.02 * s) - 0.045, 0.2 - s), s - 1.86); ck = max(ck, 0.12 - ax); float d = min(min(nb, bb), ck);
    c *= 1.0 - 0.35 * smoothstep(0.05, 0.0, d) * step(0.0, d); c = mix(c, lt * (0.8 + 0.4 * n), smoothstep(w, -w, d)); c = mix(c, lt * 2.4, 0.5 * smoothstep(0.01 + w, 0.0, abs(d + 0.013))); // straps with their stitching
    float st = min(length(vec2(s - 1.42, v + 0.09)), length(vec2(s - 0.25, v - 0.03))) + step(ax, 0.12); c = mix(c, md, smoothstep(0.05 + w, 0.045 - w, st)); c = mix(c, md, side * smoothstep(0.022 + w, 0.014, abs(length(vec2(s - 1.9, v + 0.1)) - 0.075))); // bosses, and the ring of the bit
    c = mix(c, gilt > 0.5 ? md : vec3(0.4, 0.05, 0.04), smoothstep(0.075 + w, 0.07 - w, length(vec2(h.x, s - 0.33))) * step(0.1, v)); }
}`;
// the cloth, lambskin and leather of the figures: four photographed surfaces in one sheet, reduced to light and shade
function rigTextures() {
  if (typeof TEXS === 'undefined') return; const names = ['caban', 'curly_teddy_natural', 'brown_leather', 'rough_linen'], cv = document.createElement('canvas'); cv.width = cv.height = 512; const g = cv.getContext('2d'); let left = names.length;
  names.forEach((n, i) => { if (!TEXS[n]) { left--; return; } const im = new Image(); im.onload = () => { const x = (i % 2) * 256, y = ((i / 2) | 0) * 256; g.drawImage(im, x, y, 256, 256); const d = g.getImageData(x, y, 256, 256), a = d.data; let s = 0; for (let k = 0; k < a.length; k += 4) { const l = a[k] * .3 + a[k + 1] * .59 + a[k + 2] * .11; a[k] = l; s += l; } const cnt = a.length / 4, mean = s / cnt; let vr = 0; for (let k = 0; k < a.length; k += 4) vr += (a[k] - mean) * (a[k] - mean); const sd = Math.sqrt(vr / cnt) || 1; for (let k = 0; k < a.length; k += 4) { const v = clamp(128 + (a[k] - mean) / sd * 46, 0, 255); a[k] = a[k + 1] = a[k + 2] = v; } g.putImageData(d, x, y);
    if (--left <= 0) { const t = new THREE.CanvasTexture(cv); t.flipY = false; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = 4; RG.fab = t; const sh = GFX.fmat && GFX.fmat.userData.sh; if (sh) { sh.uniforms.tFab.value = t; sh.uniforms.uTex.value = 1; } if (typeof reqDraw === 'function') reqDraw(); } }; im.src = TEXS[n]; });
}
function rigMaterial() {
  const m = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }); m.userData.gait = new THREE.Vector4(0, 0, 0, 0);
  m.onBeforeCompile = sh => {
    sh.uniforms.uGait = { value: new THREE.Vector4(0, 0, 0, 0) }; sh.uniforms.tFab = { value: RG.fab || null }; sh.uniforms.uTex = { value: RG.fab ? 1 : 0 }; m.userData.sh = sh;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vHd;\n' + RIG_VS)
      .replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\nvec3 rgP = vec3(position); rigAll(rgP, objectNormal); vM = aM; vOP = position; vON = normal; vHd = vec3(0.0); if (aM.x > 9.5) { vec3 hd = (position - aP2) / aB.w; float hc = cos(aB.z), hs = sin(aB.z); vHd = vec3(hd.x * hc - hd.z * hs, hd.y - (aM.x < 10.5 ? 0.17 : 0.0), hd.x * hs + hd.z * hc); if (aM.x > 11.5) { vec2 hx = mod(aM.y + 0.1, 4.0) > 2.9 ? vec2(-0.27, 0.963) : vec2(-0.696, 0.718); vHd = vec3(vHd.x, dot(vHd.yz, hx), dot(vHd.yz, vec2(hx.y, -hx.x))); } }')
      .replace('#include <begin_vertex>', 'vec3 transformed = rgP;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + RIG_FS + FACE_FS + COAT_FS + HORSE_FS)
      .replace('#include <color_fragment>', `#include <color_fragment>
      { float mt = vM.x; vec3 q = vOP;
        float cst = -1.0; if (mt > 11.5) mt = 6.0; else if (mt > 10.5) { cst = floor(vM.y + 0.5); float pt = mod(cst, 4.0); mt = pt < 0.5 ? 1.0 : pt + 6.0; } else if (mt > 9.5) { faceFS(diffuseColor.rgb, vHd, vM.y); mt = 5.0; }
        if (mt > 6.5) { // woven patterns: a field of buta in gold thread; stripes of silk; the lozenges of a carpet. They lie in the cloth's own space and fade out before they can shimmer
          vec3 aa = abs(normalize(vON)); vec2 pc = aa.x > aa.z ? q.zy : q.xy; if (aa.y > 0.8) pc = q.xz; vec3 c0 = diffuseColor.rgb; float fw = max(fwidth(pc.x), fwidth(pc.y));
          vec3 gold = vec3(0.72, 0.5, 0.16), lite = c0 * 1.9 + 0.05, deep = c0 * 0.42;
          if (mt < 7.5) { vec2 g2 = pc * vec2(1.75, 1.35); g2.x += 0.5 * mod(floor(g2.y), 2.0); vec2 f = fract(g2) - 0.5; float side = mod(floor(g2.x), 2.0) * 2.0 - 1.0; f.x *= side; f.x += 0.16 * smoothstep(-0.05, 0.36, f.y) * smoothstep(0.0, 0.4, f.y);
            float r0 = 0.2 * (1.0 - smoothstep(-0.12, 0.4, f.y)), d2 = length(vec2(f.x, min(f.y + 0.12, 0.0) * 1.1)) - r0; float a = clamp(1.6 - fw * 5.0, 0.0, 1.0); vec3 c1 = c0;
            c1 = mix(c1, gold, smoothstep(0.035, 0.0, d2)); c1 = mix(c1, deep, smoothstep(-0.035, -0.06, d2)); c1 = mix(c1, lite, smoothstep(0.045, 0.02, length(f + vec2(0.0, 0.13)))); c1 = mix(c1, gold, 0.7 * smoothstep(0.05, 0.02, abs(length(fract(g2 + 0.5) - 0.5) - 0.02))); diffuseColor.rgb = mix(mix(c0, gold, 0.12), c1, a); }
          else if (mt < 8.5) { float u = pc.x * 2.6, k = fract(u), a = clamp(1.5 - fw * 5.0, 0.0, 1.0); vec3 c1 = k < 0.42 ? c0 : k < 0.5 ? gold : k < 0.8 ? deep : k < 0.88 ? gold : lite; diffuseColor.rgb = mix(c0 * 0.85, c1, a); }
          else { vec2 f = abs(fract(pc * vec2(0.8, 0.9)) - 0.5); float d = f.x + f.y, a = clamp(1.6 - fw * 4.0, 0.0, 1.0); vec3 c1 = d < 0.1 ? gold : d < 0.2 ? deep : d < 0.26 ? vec3(0.75, 0.7, 0.55) : d < 0.42 ? c0 : d < 0.47 ? gold : deep; diffuseColor.rgb = mix(c0, c1, a); }
          mt = 1.0; } vec3 an = abs(normalize(vON)) + 0.001; an /= (an.x + an.y + an.z);
        float fine = rgNoise(q * 9.0), mid = rgNoise(q * 2.6), g = 1.0;
        if (uTex > 0.5 && mt > 0.5 && mt < 3.5) { float sc = mt < 1.5 ? 0.34 : mt < 2.5 ? 0.3 : 0.3; vec2 o = vec2(mt < 1.5 ? 0.0 : mt < 2.5 ? 0.5 : 0.0, mt < 2.5 ? 0.0 : 0.5); float tx = texture2D(tFab, o + (fract(q.zy * sc) * 0.94 + 0.03) * 0.5).g * an.x + texture2D(tFab, o + (fract(q.xz * sc) * 0.94 + 0.03) * 0.5).g * an.y + texture2D(tFab, o + (fract(q.xy * sc) * 0.94 + 0.03) * 0.5).g * an.z; g = (mt > 1.5 && mt < 2.5 ? 0.3 : 0.55) + tx * (mt > 1.5 && mt < 2.5 ? 1.4 : 0.9) + mid * 0.16 - 0.08 + (mt > 1.5 && mt < 2.5 ? (rgNoise(q * vec3(11.0, 4.0, 11.0)) - 0.5) * 0.5 : (fine - 0.5) * 0.08); }
        else if (mt < 0.5) g = 0.94 + fine * 0.12;
        else if (mt < 1.5) g = 0.86 + fine * 0.16 + mid * 0.1 + 0.05 * sin(q.y * 26.0) * sin(q.x * 26.0 + q.z * 26.0);
        else if (mt < 2.5) g = 0.62 + rgNoise(q * vec3(14.0, 5.0, 14.0)) * 0.6 + fine * 0.2;
        else if (mt < 3.5) g = 0.84 + mid * 0.22 + fine * 0.08;
        else if (mt < 4.5) g = 0.95 + fine * 0.1;
        else if (mt < 5.5) g = 0.96 + mid * 0.08;
        else { float lm = dot(diffuseColor.rgb, vec3(0.3, 0.59, 0.11)), leg = 1.0 - smoothstep(4.3, 5.3, q.y), side = smoothstep(0.35, 0.8, abs(vON.x)) * (1.0 - leg); // a horse's coat: hair lying along the body and down the legs, a gloss on the back, the belly paler, black below the knee on a bay, soft dapples on a grey
          float hair = rgNoise(mix(q * vec3(15.0, 13.0, 3.6), q * vec3(17.0, 3.6, 17.0), leg)), clump = rgNoise(q * vec3(2.3, 2.9, 1.7) + 3.0); g = 0.86 + hair * 0.17 + clump * 0.12;
          vec3 hd2 = diffuseColor.rgb; hd2 = mix(vec3(lm), hd2, 0.86); float red = smoothstep(1.35, 1.7, hd2.r / max(hd2.b, 0.004)) * (1.0 - smoothstep(0.16, 0.26, lm));
          hd2 = mix(hd2, vec3(0.02, 0.016, 0.014), red * 0.82 * (1.0 - smoothstep(2.5, 3.9, q.y + (clump - 0.5) * 0.9)));
          if (lm > 0.3) { float dp = 0.5 * (rgNoise(q * 2.7 + 5.0) + rgNoise(vec3(q.y + q.z, q.z - q.y, q.x) * 1.9 + 11.0)); g *= 1.0 - 0.2 * smoothstep(0.46, 0.62, dp) * smoothstep(3.0, 5.2, q.y); hd2 *= mix(0.62, 1.0, smoothstep(0.8, 3.6, q.y)); }
          float e1 = (q.z - 0.95 - 0.22 * (q.y - 6.0)) / 0.2, e2 = (q.z + 1.35 + 0.35 * (q.y - 6.0)) / 0.24; g *= 1.0 - side * (0.2 * exp(-e1 * e1) + 0.16 * exp(-e2 * e2)); // the hollow behind the shoulder and before the haunch
          g *= (1.0 + 0.24 * smoothstep(0.5, 1.0, vON.y)) * (1.0 + 0.14 * smoothstep(0.4, 1.0, -vON.y)); diffuseColor.rgb = hd2; }
        if (mt > 0.5 && mt < 1.5) { // cloth falls in folds: long ones down a skirt, deeper toward the hem; short creases across a bent sleeve
          float an2 = atan(q.x, q.z), wob = rgNoise(vec3(an2 * 1.5, q.y * 0.35, 3.0)) * 3.0, fold = sin(an2 * 11.0 + wob) * 0.6 + sin(an2 * 19.0 - wob * 1.7) * 0.4;
          g *= 1.0 + fold * 0.13 * smoothstep(5.9, 2.4, q.y) * smoothstep(0.35, 0.8, length(q.xz)) - 0.05 * smoothstep(5.9, 2.4, q.y);
          g *= 1.0 + 0.1 * sin(q.y * 8.5 + rgNoise(q * 1.7) * 5.0) * smoothstep(1.0, 1.3, abs(q.x)) * smoothstep(5.0, 5.6, q.y); }
        if (vM.x > 11.5) horseFS(diffuseColor.rgb, vHd, vM.y);
        if (cst > -0.5) coatFS(diffuseColor.rgb, vHd, cst);
        diffuseColor.rgb *= g; }`)
      .replace('#include <opaque_fragment>', `{ vec3 vd = normalize(vViewPosition); float nv = clamp(abs(dot(normalize(normal), vd)), 0.0, 1.0); float rim = pow(1.0 - nv, 2.4);
        outgoingLight += rim * vec3(0.34, 0.36, 0.42) * (0.25 + diffuseColor.rgb);
        if (vM.x > 3.5 && vM.x < 4.5) outgoingLight += pow(nv, 9.0) * 0.5 * vec3(1.0, 0.97, 0.9) + rim * 0.25;
        outgoingLight *= 0.9 + 0.1 * smoothstep(0.0, 1.0, nv); }
      #include <opaque_fragment>`);
  };
  return m;
}
// the same joints for the shadow pass, so that shadows stride with their owners
function rigDepthMaterial() {
  const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking });
  m.onBeforeCompile = sh => { sh.uniforms.uGait = { value: new THREE.Vector4(0, 0, 0, 0) }; m.userData.sh = sh; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + RIG_VS).replace('#include <begin_vertex>', 'vec3 rgP = vec3(position); vec3 rgN = vec3(0.0, 1.0, 0.0); rigAll(rgP, rgN); vM = aM; vOP = position; vON = rgN;\nvec3 transformed = rgP;'); };
  return m;
}
function rigHooks(m) {
  m.castShadow = true; m.userData.gait = new THREE.Vector4(0, 0, 0, 0); m.customDepthMaterial = GFX.fdepth;
  m.onBeforeRender = function () { const sh = GFX.fmat.userData.sh; if (sh) { sh.uniforms.uGait.value.copy(this.userData.gait); GFX.fmat.uniformsNeedUpdate = true; } };
  m.onBeforeShadow = function () { const sh = GFX.fdepth.userData.sh; if (sh) { sh.uniforms.uGait.value.copy(this.userData.gait); GFX.fdepth.uniformsNeedUpdate = true; } };
  return m;
}
// a mesh that walks: set .userData.gait (Vector4) each frame
// how far a figure travels in one full cycle of its legs without its feet sliding (model units): a leg swings ±a about the hip, so two steps cover 4·L·sin(a)
const RIG_SW = pace => .5 + .25 * pace, RIG_SWQ = pace => .42 + .3 * pace;
function rigStride(g, pace) { const u = g.userData; if (!u.st) { const p = g.attributes.position, b = g.attributes.aB, T = RG.T; let hip = 0, leg = 0; for (let i = 0; i < p.count; i++) { const k = Math.round(b.getX(i)), y = p.getY(i); if (k === T.thigh && y > hip) hip = y; else if (k === T.hleg && y > leg) leg = y; } u.st = { hip, leg }; } pace = pace || 0; return u.st.leg ? 4 * u.st.leg * .93 * Math.sin(RIG_SWQ(pace)) : 4 * (u.st.hip || 5.15) * .96 * Math.sin(RIG_SW(pace)); }
function rigMesh(geo) { return rigHooks(new THREE.Mesh(geo, GFX.fmat)); }
// a soft dark patch under a figure, for when real shadows are switched off
function blobShadow(rx, rz) { if (!RG.blobGeo) { RG.blobGeo = new THREE.CircleGeometry(1, 14); RG.blobGeo.rotateX(-Math.PI / 2); const c = mkCanvas(64, 64), x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 2, 32, 32, 31); g.addColorStop(0, 'rgba(0,0,0,.55)'); g.addColorStop(.6, 'rgba(0,0,0,.3)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); RG.blobMat = new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }); RG.blobMat.visible = !GFX.sun.castShadow || GFX.sl > 0; } const m = new THREE.Mesh(RG.blobGeo, RG.blobMat); m.scale.set(rx, 1, rz || rx); m.position.y = .12; m.renderOrder = 2; return m; }
// ---------- dust kicked up by hooves and boots ----------
const DUST = { sp: [], i: 0, last: 0 };
function dustInit() { const c = mkCanvas(64, 64), x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 2, 32, 32, 30); g.addColorStop(0, 'rgba(214,196,160,.75)'); g.addColorStop(.6, 'rgba(214,196,160,.3)'); g.addColorStop(1, 'rgba(214,196,160,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; for (let i = 0; i < 28; i++) { const sp = new THREE.Sprite(paleMat(new THREE.SpriteMaterial({ map: t, transparent: true, depthWrite: false, fog: true }))); sp.visible = false; sp.userData = { t: -1e9, life: 1 }; GFX.scene.add(sp); DUST.sp.push(sp); } }
function dustPuff(x, y, z, size, now) { if (!DUST.sp.length || !GFX.anim || GFX.q === 0) return; const sp = DUST.sp[DUST.i = (DUST.i + 1) % DUST.sp.length], U = sp.userData; U.t = now; U.life = 1500 + Math.random() * 900; U.x = x + (Math.random() - .5) * size; U.y = y; U.z = z + (Math.random() - .5) * size; U.s = size * (.7 + Math.random() * .6); U.dx = (Math.random() - .5) * .4; }
function dustUpdate(now) { for (const sp of DUST.sp) { const U = sp.userData, a = (now - U.t) / U.life; if (a < 0 || a >= 1) { sp.visible = false; continue; } sp.visible = true; sp.position.set(U.x + U.dx * a * U.s, U.y + U.s * (.2 + a * .9), U.z); const sc = U.s * (.6 + a * 1.9); sp.scale.set(sc, sc, 1); sp.material.opacity = (1 - a) * .38 * Math.min(1, a * 8); } }

// ===================== THE HUMAN BODY =====================
// 10 units tall to the crown. Poses: 'walk', 'musket', 'pike', 'staff', 'ride', 'carry', 'stand'
const RCOL = { boot: [.13, .1, .08], wood: [.36, .25, .16], steel: [.62, .64, .68], brass: [.8, .62, .22] };
function rigHead(mb, y, o) { // y = chin height; head on the torso bone
  const F = FIG, S = F.skin, S2 = shade(S, .86), HR = F.hair, cul = o.cul, M = RG.M, J = o.fem ? .82 : F.jaw, N = o.fem ? .78 : F.nose, hi = RG.q >= 1;
  mb.m(M.skin); mb.limb([0, y - .5, -.02], [0, y + .1, 0], .27, .25, S, 8);
  // The head is one modelled skin: sockets, cheekbones, lips and chin are pressed into it, and the features are painted on it by the shader (FACE_FS), which knows the face by its place over the neck.
  // What to paint travels in the joint's spare number: the kind of beard, age, the brow, how grey the hair is.
  const none = o.fem || F.boy, kind = o.fem ? 5 : F.boy ? 4 : cul === 'ru' ? 6 : o.shaven ? 7 : F.beard, grey = Math.round(clamp((HR[0] * .3 + HR[1] * .59 + HR[2] * .11 - .1) * 4.5, 0, 3)), code = kind + (F.old && (!o.fem || o.old) ? 8 : 0) + 16 * Math.round(clamp((F.brow - .8) / .5, 0, 1) * 3) + 64 * grey;
  const Y = [-.07, .02, .12, .22, .31, .41, .52, .62, .7, .78, .87, .96, 1.07, 1.2, 1.33], step = RG.q >= .75 ? 1 : 2, prof = [[-.07, .13, .16 * J, .19], [.12, .11, .34 * J, .39], [.36, .07, .44 * (.55 + .45 * J), .48], [.6, .04, .485, .52], [.82, .01, .5, .55], [1.03, 0, .485, .55], [1.2, -.02, .42, .5], [1.33, -.03, .25, .31]], G = (d, r) => Math.exp(-d * d / (r * r));
  const rings = []; for (let i = 0; i < Y.length; i += step) { const v = Y[i]; let k = 0; while (k < prof.length - 2 && prof[k + 1][0] < v) k++; const A = prof[k], B = prof[k + 1], t = clamp((v - A[0]) / (B[0] - A[0]), 0, 1), z = A[1] + (B[1] - A[1]) * t, ru = A[2] + (B[2] - A[2]) * t, rv = A[3] + (B[3] - A[3]) * t;
    rings.push({ c: [0, y + v, z], ru, rv, u: [1, 0, 0], v: [0, 0, 1], f: th => { if (Math.sin(th) < .1) return 1; const x = Math.abs(Math.cos(th) * ru), fr = Math.min(1, (Math.sin(th) - .1) * 3), d = -.055 * G(x - .19, .1) * G(v - .75, .075) + .022 * G(x - .16, .16) * G(v - .89, .06) + .03 * G(x - .33, .1) * G(v - .56, .1) - .02 * G(x - .3, .1) * G(v - .32, .1) + .035 * G(x, .15) * G(v - .27, .08) + .04 * G(x, .13) * G(v - .03, .07); return 1 + d * fr / Math.max(.3, rv); } }); }
  const limb0 = mb.bl; mb.bl = code; mb.m(M.face); mb.loft(rings, S, { n: hi ? 26 : 14 }); mb.bl = limb0; mb.m(M.skin);
  // the nose grows out of the brow, widens to the tip and the wings; the ears
  mb.loft([{ c: [0, y + .84, .5], ru: .05, rv: .05 }, { c: [0, y + .72, .525], ru: .05, rv: .05 }, { c: [0, y + .6, .53 + .055 * N], ru: .058 * N, rv: .06 }, { c: [0, y + .52, .53 + .085 * N], ru: .075 * N, rv: .07 }, { c: [0, y + .465, .53 + .05 * N], ru: .055 * N, rv: .055 }].map(r => Object.assign(r, { u: [1, 0, 0], v: [0, 0, 1] })), S, { n: 8 });
  if (hi) for (const q of [-1, 1]) { mb.ell(q * .07 * N, y + .5, .53 + .03 * N, .045 * N, .042, .065, S, 6, 3); mb.ell(q * .5, y + .68, .02, .045, .14, .09, S2, 6, 4); }
  mb.m(M.fur); mb.ell(0, y + .75, -.2, .485, .56, .4, HR, 8, 4);
  if (none) return;
  if (cul === 'ru') { for (const q of [-1, 1]) mb.limb([0, y + .39, .58], [q * .2, y + .35, .52], .035, .018, [.32, .22, .14], 5); return; }
  for (const q of [-1, 1]) { mb.limb([q * .02, y + .385, .575], [q * .21, y + .33, .51], .045, .032, HR, 6); mb.limb([q * .21, y + .33, .51], [q * .35, y + .3, .4], .03, .01, HR, 5); } // moustache: full under the nose, drawn out to points
  if (o.shaven || F.beard === 0) return;
  // the beard that hangs below the chin; on the cheeks it is painted
  { const b = F.beard, len = b === 2 ? .95 : b === 3 ? .55 : .26, w = b === 3 ? .72 : 1; mb.loft([{ c: [0, y - len, .3], ru: .05 * w, rv: .06 }, { c: [0, y - len * .7, .29], ru: .19 * w, rv: .14 }, { c: [0, y - len * .3, .24], ru: .3 * w, rv: .25 }, { c: [0, y + .02, .15], ru: .33 * w, rv: .375 }, { c: [0, y + .13, .12], ru: .33 * J * w, rv: .4 }, { c: [0, y + .19, .1], ru: .28 * J * w, rv: .36 }].map(r => Object.assign(r, { u: [1, 0, 0], v: [0, 0, 1], f: th => 1 + .05 * Math.cos(th * 9) })), HR, { n: 14 }); }
}
function rigHat(mb, y, o) { // y = crown height (top of the skull)
  const cul = o.hat || o.cul, gen = o.gen, M = RG.M, D = [.1, .09, .09], lathe = (pts, col, n) => mb.loft(pts.map(p => ({ c: [0, y + p[0], p[2] || 0], ru: p[1], rv: Math.max(p[1] * 1.04, p[0] < .02 && p[1] > .45 ? .6 : 0), u: [1, 0, 0], v: [0, 0, 1] })), col, { n: n || 12 });
  if (cul === 'ru') { const era = o.era || 0; mb.m(M.cloth);
    if (era === 1) { // 1786–96: the felt helmet with a crest from brow to nape and a brass plate over the forehead
      lathe([[-.36, .56], [-.2, .58], [.12, .54], [.3, .38], [.36, .1]], D); const cr = []; for (let i = 0; i <= 8; i++) { const t = -1.35 + i / 8 * 2.9; cr.push({ c: [0, y - .22 + Math.cos(t) * .72, -Math.sin(t) * .68], ru: .1 + .05 * Math.cos(t) }); } mb.m(M.fur); mb.loft(cr, gen ? K_.white : [.82, .72, .3], { n: 7, ref: [1, 0, 0] }); mb.m(M.metal); mb.loft([{ c: [0, y - .3, .1], ru: .53, rv: .53, u: [1, 0, 0], v: [0, 0, 1], f: th => Math.sin(th) > .2 ? 1.02 : .8 }, { c: [0, y + .06, .1], ru: .5, rv: .53, u: [1, 0, 0], v: [0, 0, 1], f: th => Math.sin(th) > .2 ? 1.02 : .8 }], RCOL.brass, { n: 16, open: 1 }); }
    else if (era === 3) { // from 1805: the shako, a cylinder with a peak
      lathe([[-.36, .55], [-.3, .57], [.72, .62], [.8, .61], [.82, .1]], D, 16); mb.m(M.leather); lathe([[.7, .632], [.8, .63]], [.05, .045, .045], 16); mb.loft([{ c: [0, y - .3, .3], ru: .5, rv: .36, u: [1, 0, 0], v: [0, 0, 1] }, { c: [0, y - .36, .42], ru: .5, rv: .42, u: [1, 0, 0], v: [0, 0, 1] }], [.05, .045, .045], { n: 12 }); mb.m(M.metal); mb.ell(0, y + .22, .6, .13, .17, .05, RCOL.brass, 8, 4); mb.m(M.fur); if (gen) mb.limb([0, y + .8, .5], [0, y + 1.7, .45], .12, .07, K_.white, 7); else mb.ell(0, y + .88, .52, .1, .13, .1, [.7, .16, .14], 6, 4); }
    else { // the three-cornered hat: a low crown, the brim turned up on three sides and edged with tape
      lathe([[-.34, .56], [-.25, .58], [.16, .53], [.28, .4], [.32, .1]], D); const C = [0, 1, 2].map(i => { const t = 1.5708 + i * 2.0944; return [Math.cos(t) * 1.02, y - .2, Math.sin(t) * 1.06]; });
      for (let i = 0; i < 3; i++) { const A = C[i], B = C[(i + 1) % 3], n = 6, pt = (t, up) => { const mx = A[0] + (B[0] - A[0]) * t, mz = A[2] + (B[2] - A[2]) * t, b = Math.sin(t * Math.PI), r = Math.hypot(mx, mz) || 1, want = up ? .7 + .34 * (1 - b) : .57 + .42 * (1 - b), k = want / r; return [mx * k, y - .28 + (up ? .16 + .4 * b : 0), mz * k]; }; for (let j = 0; j < n; j++) { const p = pt(j / n, 0), q = pt((j + 1) / n, 0), r = pt((j + 1) / n, 1), s2 = pt(j / n, 1); mb.quad(p, q, r, s2, D); mb.limb(s2, r, .035, .035, gen ? RCOL.brass : K_.white, 4); } }
      mb.ell(-.34, y + .16, .5, .09, .09, .05, gen ? RCOL.brass : K_.white, 6, 3); } }
  else if (cul === 'ot') { mb.m(M.cloth); for (let i = 0; i < 4; i++) mb.loft([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].map(j => { const a = j / 12 * 6.2832; return { c: [Math.cos(a) * (.5 - i * .03), y - .36 + i * .2 + Math.sin(a * 2 + i) * .05, Math.sin(a) * (.55 - i * .03)], ru: .17 }; }), i % 2 ? K_.white : [.86, .83, .76], { n: 6, ref: [0, 1, 0] }); lathe([[.3, .34], [.7, .3], [.95, .1]], K_.red); if (gen) { mb.m(M.metal); mb.limb([0, y + .3, .5], [0, y + 1.3, .55], .06, .02, RCOL.brass, 5); } }
  else if (cul === 'ir' || cul === 'kulah') { mb.m(M.fur); { const h = o.tall ? .55 + o.tall * .45 : 1; lathe([[-.4, .55], [-.1, .57], [.9 * h, .5], [1.55 * h, .42], [1.7 * h, .2]], o.fur || [.09, .08, .08]); } if (gen) { mb.m(M.metal); mb.box(0, y + .2, .56, .18, .8, .05, RCOL.brass); mb.m(M.fur); mb.limb([0, y + 1.6, 0], [0, y + 2.4, -.1], .12, .03, K_.white, 5); } }
  else if (cul === 'st' || cul === 'fur') { mb.m(M.fur); lathe([[-.45, .7], [-.2, .74], [.0, .62], [.05, .5]], o.fur ? mixc(o.fur, [.36, .25, .16], .5) : [.36, .25, .16]); mb.m(M.cloth); lathe([[.0, .5], [.5, .36], [.95, .08]], gen ? RCOL.brass : K_.red, 10); mb.limb([0, y + .95, 0], [0, y + 1.3, -.15], .05, .03, K_.red, 4); }
  else if (cul === 'ge') { mb.m(M.cloth); lathe([[-.4, .56], [-.1, .58], [.3, .56], [.4, .5], [.46, .1]], [.3, .28, .27]); lathe([[.4, .5], [.47, .12]], gen ? K_.red : [.4, .1, .12]); }
  else if (cul === 'turban') { mb.m(M.cloth); for (let i = 0; i < 3; i++) mb.loft([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].map(j => { const a = j / 12 * 6.2832; return { c: [Math.cos(a) * (.52 - i * .05), y - .3 + i * .2 + Math.sin(a * 2 + i * 1.3) * .06, Math.sin(a) * (.56 - i * .05)], ru: .18 }; }), o.hatCol || K_.white, { n: 6, ref: [0, 1, 0] }); lathe([[.2, .3], [.42, .1]], shade(o.hatCol || K_.white, .9), 8); }
  else if (cul === 'araq') { mb.m(M.cloth); lathe([[-.3, .5], [0, .5], [.2, .42], [.28, .1]], o.hatCol || [.7, .2, .2], 10); }
  else if (cul === 'taj') { mb.m(M.cloth); lathe([[-.4, .56], [-.2, .58], [.4, .46], [1.0, .28], [1.5, .06]], o.hatCol || [.8, .76, .66]); lathe([[-.42, .6], [-.25, .6]], [.3, .5, .3]); }
  else if (cul === 'none') { }
  else { // papaq: the tall lambskin of the khanates; the mountaineers' is broader
    const wide = cul === 'dg' || cul === 'nc' ? 1.1 : .92, tall = (cul === 'dg' || cul === 'nc' ? .85 : 1.0) * (o.tall || 1); mb.m(M.fur);
    lathe([[-.34, .54], [-.3, .6], [-.12, .63 * Math.max(wide, .96)], [tall * .55, .66 * wide], [tall, .7 * wide], [tall + .08, .55 * wide]], o.fur || (cul === 'dg' || cul === 'nc' ? [.2, .18, .16] : [.11, .09, .08]), RG.q < 1 ? 20 : 12);
    mb.m(M.cloth); lathe([[tall + .05, .54 * wide], [tall + .11, .44 * wide], [tall + .13, .08]], gen ? RCOL.brass : o.hatTop ? shade(o.hatTop, .7) : [.42, .08, .07], 20);
  }
}
function rigArm(mb, s, S, E, Hn, col, o) { // shoulder, elbow, hand; o.swing → walks; else fixed to the torso
  const T = RG.T, M = RG.M, c2 = shade(col, .86), sk = FIG.skin;
  if (o.swing) mb.bone(o.hm ? T.hammer : o.bt ? T.beat : T.uarm, S, null, o.ph); mb.m(RG.cl || M.cloth); { // the sleeve grows out of the shoulder in one piece: from within the breast, over the muscle, down to the elbow
    const D = [E[0] - S[0], E[1] - S[1], E[2] - S[2]], dl = Math.hypot(D[0], D[1], D[2]) || 1, low = clamp(-D[1] / dl, 0, 1), oy = -.12 - .15 * low, R = (t, dx, k, ru, rv) => ({ c: [S[0] + D[0] * t + s * dx, S[1] + D[1] * t + oy * k, S[2] + D[2] * t], ru, rv });
    mb.loft([R(0, -.5, 1.1, .3, .36), R(0, -.27, .98, .365, .415), R(.02, -.09, 1, .385, .42), R(.13, -.03, .8, .37, .39), R(.3, -.01, .5, .35, .36), R(.65, 0, .2, .3, .31), R(.96, 0, 0, .275, .28), R(1.04, 0, 0, .2, .2)], col, { n: 10, ref: Math.abs(D[2] / dl) > .9 ? [0, 1, 0] : [0, 0, 1] }); }
  if (o.swing && !o.hm && !o.bt) mb.bone(T.farm, S, E, o.ph); mb.limb(E, Hn, .28, .22, shade(col, .95), 8);
  const d = [Hn[0] - E[0], Hn[1] - E[1], Hn[2] - E[2]], l = Math.hypot(d[0], d[1], d[2]) || 1, t = [d[0] / l, d[1] / l, d[2] / l], q = k => [Hn[0] + t[0] * k, Hn[1] + t[1] * k, Hn[2] + t[2] * k];
  mb.limb(q(-.3), q(-.05), .26, .26, o.cuff || shade(col, 1.15), 8); mb.m(M.skin); if (RG.q < .75) { mb.limb(q(.05), q(.36), .17, .15, sk, 6); mb.ell(q(.2)[0] - s * .1, q(.2)[1], q(.2)[2] + .12, .06, .12, .06, sk, 4, 3); }
  else { // a hand: the palm, four fingers a little bent, the thumb lying across
    mb.limb(q(-.02), q(.24), .15, .16, sk, 7); let sx = [0, 0, 1]; const dk2 = t[2]; if (Math.abs(dk2) > .8) sx = [1, 0, 0]; let w = [sx[0] - t[0] * (sx[0] * t[0] + sx[2] * t[2]), -t[1] * (sx[0] * t[0] + sx[2] * t[2]), sx[2] - t[2] * (sx[0] * t[0] + sx[2] * t[2])]; const wl = Math.hypot(w[0], w[1], w[2]) || 1; w = w.map(v => v / wl); const n = [w[1] * t[2] - w[2] * t[1], w[2] * t[0] - w[0] * t[2], w[0] * t[1] - w[1] * t[0]], sg = n[0] * -s >= 0 ? 1 : -1;
    for (let f = 0; f < 4; f++) { const u = (f - 1.5) * .085, l1 = .16 - Math.abs(f - 1.3) * .02, a = q(.22), b = q(.22 + l1), e = q(.22 + l1 * 1.45), k = [u, .02, .09]; const P0 = a.map((v, i) => v + w[i] * u), P1 = b.map((v, i) => v + w[i] * u * 1.05 + n[i] * sg * .03), P2 = e.map((v, i) => v + w[i] * u + n[i] * sg * .12); mb.limb(P0, P1, .048, .044, sk, 5); mb.limb(P1, P2, .044, .032, shade(sk, .94), 5); }
    const th0 = q(.08).map((v, i) => v + w[i] * .13), th1 = q(.27).map((v, i) => v + w[i] * .17 + n[i] * sg * .1); mb.limb(th0, th1, .055, .038, sk, 5); }
}
// o: { col, cul, gen, pose, coat (0 none, 1 knee, 2 long), breech, belt, hat, hatCol, seed, kit: [...], sash }
function rigMan(mb, o) {
  const T = RG.T, M = RG.M, col = o.col, c2 = shade(col, .82), c3 = shade(col, 1.14), sit = o.pose === 'sit', ride = o.pose === 'ride' || sit, gi = FIG.girth, ru = o.cul === 'ru', br = o.breech || [BREECH, [.17, .2, .29], [.34, .27, .2], [.62, .57, .47], [.24, .14, .13]][(FIG.jaw * 1531 + FIG.nose * 733 | 0) % 5], rag = o.shoe ? o.shoe === 'rag' : !ru && o.cul !== 'ot' && !o.gen && !o.pat && (FIG.jaw * 613 + FIG.nose * 211) % 1 < .6, CL = RG.cl = o.pat ? M[o.pat] : M.cloth;
  const hipY = ride ? 0 : 5.2, by = sit ? -4.55 : ride ? (o.seat || 8.35) - 5.2 : 0; // by lifts the upper body when mounted
  if (ride) mb.anchor('hip', [0, 5.2 + by, -.1], { pose: sit ? 'sit' : 'ride' });
  const fix = sit ? T.torso : ride ? T.rtorso : T.torso, W = ride && !sit ? [0, 5.35 + by, -.1] : [0, 6.0 + by, 0];
  // ---- legs
  for (const s of [-1, 1]) {
    const ph = s < 0 ? 0 : Math.PI;
    if (!ride) {
      const sd = o.pose === 'musket' || o.pose === 'slung' || o.pose === 'trail' ? 0 : ((FIG.jaw * 97 + FIG.nose * 53) % 1 > .5 ? 1 : -1), off = s === sd ? 1 : 0, sl = o.coat ? Math.min(1, gi) : 1, H = [s * (o.coat ? .43 : .48) * sl, 5.15, 0], K = [s * (.5 + off * .1) * sl, 2.85, .1 + off * .16], A = [s * (.52 + off * .2), .6, off * .2]; // one foot a little apart and forward: nobody stands like a post
      const up = { u: [1, 0, 0], v: [0, 0, 1] }, R = (y, ru, rv, q) => { const t = clamp((H[1] - y) / (H[1] - K[1]), 0, 1), t2 = clamp((K[1] - y) / (K[1] - A[1]), 0, 1); return Object.assign({ c: [H[0] + (K[0] - H[0]) * t + (A[0] - K[0]) * t2, y, H[2] + (K[2] - H[2]) * t + (A[2] - K[2]) * t2], ru, rv }, up, q); }, fold = k => th => 1 + k * Math.cos(th * 5 + s * 1.3) + k * .6 * Math.cos(th * 3 + 1), gg = Math.min(gi, 1.1);
      // trousers cut wide (şalvar), falling in folds and gathered under the knee; a soldier in uniform wears them narrower
      const hemY = o.coat === 2 ? 1.2 : o.coat ? 2.7 : 9, wide = ru ? .8 : 1, tw = y => y > hemY - .1 ? (.35 + (y - 2.62) * .02) * sl : (y > 4 ? .55 : y > 3 ? .52 : .47) * wide; mb.bone(T.thigh, H, null, ph).m(M.cloth); mb.loft([R(5.45, .3 * gg, .32 * gg), R(5.15, (o.coat ? .4 : .5) * gg, (o.coat ? .42 : .5) * gg), R(4.3, tw(4.3) * gg, tw(4.3) * gg, { f: fold(.03) }), R(3.4, tw(3.4), tw(3.4), { f: fold(tw(3.4) > .45 ? .06 : .02) }), R(2.95, tw(2.95), tw(2.95), { f: fold(tw(2.95) > .45 ? .05 : .02) }), R(2.62, .28, .3)], br, { n: 12 });
      mb.bone(T.shin, H, K, ph);
      if (rag) { // çarıq: a shoe of one piece of hide with a turned-up toe, bound over long woollen stockings
        mb.loft([R(3.05, .3, .32), R(2.8, .46, .48, { f: fold(.05) }), R(2.35, .45, .47, { f: fold(.07) }), R(2.08, .28, .3)], br, { n: 12 }); const w1 = [[.78, .72, .6], [.5, .42, .34], [.66, .6, .5]][(FIG.jaw * 377 | 0) % 3], w2 = [[.5, .16, .13], [.24, .26, .36], [.4, .3, .22]][(FIG.nose * 377 | 0) % 3], rs = []; for (let i = 0; i <= 8; i++) { const y = 2.2 - i * .2; rs.push(R(y, .3 - i * .009 + (i > 2 && i < 6 ? .015 : 0), .33 - i * .012 + (i > 1 && i < 5 ? .03 : 0), { col: i === 2 || i === 4 ? w2 : w1 })); } mb.loft(rs, w1, { n: 10 });
        mb.m(M.leather); for (const y of [.95, 1.3, 1.65]) mb.loft([R(y, .3, .335), R(y + .05, .3, .335)], [.24, .15, .09], { n: 10, open: 1 });
        mb.bone(T.foot, H, K, ph); const hd = [.44, .3, .18]; mb.loft([{ c: [A[0], .34, A[2] - .32], ru: .15, rv: .2 }, { c: [A[0], .36, A[2] - .16], ru: .27, rv: .33 }, { c: [A[0], .3, A[2] + .25], ru: .28, rv: .28 }, { c: [A[0], .23, A[2] + .6], ru: .22, rv: .2 }, { c: [A[0], .26, A[2] + .82], ru: .11, rv: .11 }, { c: [A[0], .42, A[2] + .9], ru: .035, rv: .04 }], hd, { n: 10, ref: [0, 1, 0] }); mb.box(A[0], 0, A[2] + .1, .44, .09, .9, shade(hd, .5));
      } else { // boots of soft leather: a turned top, creases at the ankle, a heel
        mb.m(M.leather); const bt = o.gen ? [.42, .12, .09] : o.shoe === 'yellow' ? [.66, .5, .2] : RCOL.boot, hi = ru ? 2.5 : 2.72; mb.loft([R(hi + .02, .34, .36), R(hi, .4, .43), R(hi - .22, .395, .425), R(hi - .24, .355, .385), R(1.9, .32, .37), R(1.35, .275, .31), R(1.05, .27, .295), R(.95, .245, .27), R(.84, .27, .295), R(.74, .25, .275), R(.62, .265, .29), R(.4, .25, .28)], bt, { n: 12 }); mb.loft([R(hi + .015, .405, .435), R(hi - .06, .41, .44)], shade(bt, 1.7), { n: 12, open: 1 });
        mb.bone(T.foot, H, K, ph); mb.loft([{ c: [A[0], .32, A[2] - .34], ru: .14, rv: .18 }, { c: [A[0], .38, A[2] - .2], ru: .25, rv: .32 }, { c: [A[0], .36, A[2] + .05], ru: .27, rv: .33 }, { c: [A[0], .28, A[2] + .35], ru: .275, rv: .24 }, { c: [A[0], .22, A[2] + .62], ru: .24, rv: .17 }, { c: [A[0], .2, A[2] + .84], ru: .13, rv: .11 }, { c: [A[0], .2 + (ru ? 0 : .08), A[2] + .92], ru: .03, rv: .03 }], bt, { n: 10, ref: [0, 1, 0] }); mb.box(A[0], 0, A[2] + .3, .46, .07, .95, [.07, .06, .05]); mb.box(A[0], 0, A[2] - .24, .4, .2, .3, [.07, .06, .05]); }
    } else {
      if (sit) { const H = [s * .5, 5.2 + by, -.1], K = [s * 1.55, 5.25 + by, 1.0], A = [s * .25, 5.0 + by, 1.7]; mb.bone(T.fix, null).m(M.cloth); mb.limb(H, K, .5, .38, br, 8); mb.limb(K, A, .36, .28, br, 8); mb.m(M.leather); mb.ell(A[0] - s * .3, A[1], A[2] + .1, .4, .24, .26, RCOL.boot, 6, 3); continue; }
      // astride: wide trousers gathered into the boot, the boot's turned top, the foot level in an iron hung from its strap
      const H = [s * .5, 5.2 + by, -.1], K = [s * 1.12, 3.75 + by, .75], A = [s * 1.2, 1.75 + by, .45], L3 = (P, Q, t, ru, rv, q) => Object.assign({ c: [P[0] + (Q[0] - P[0]) * t, P[1] + (Q[1] - P[1]) * t, P[2] + (Q[2] - P[2]) * t], ru, rv }, q), bt = o.gen ? [.42, .12, .09] : o.shoe === 'yellow' ? [.66, .5, .2] : RCOL.boot, fo = k => th => 1 + k * Math.cos(th * 5 + s) + k * .6 * Math.cos(th * 3 + 1);
      mb.bone(T.body, null).m(M.cloth); mb.loft([L3(H, K, -.1, .3, .32), L3(H, K, 0, .5, .52), L3(H, K, .45, .5, .5, { f: fo(.04) }), L3(H, K, .85, .43, .44, { f: fo(.05) }), L3(H, K, 1.04, .4, .42, { f: fo(.04) }), L3(K, A, .12, .39, .41, { f: fo(.05) }), L3(K, A, .24, .3, .33)], br, { n: 12 });
      mb.m(M.leather); mb.loft([L3(K, A, .13, .33, .35), L3(K, A, .14, .39, .42), L3(K, A, .24, .385, .415), L3(K, A, .25, .345, .375), L3(K, A, .45, .33, .375), L3(K, A, .72, .28, .31), L3(K, A, .88, .25, .28), L3(K, A, 1.02, .265, .29), L3(K, A, 1.12, .24, .27)], bt, { n: 12 }); mb.loft([L3(K, A, .125, .395, .425), L3(K, A, .155, .4, .43)], shade(bt, 1.7), { n: 12, open: 1 });
      const ay = A[1] - .55, ft = (z, y, ru, rv) => ({ c: [A[0] + s * z * .12, ay + y, A[2] + z], ru, rv }); mb.loft([ft(-.36, .3, .13, .17), ft(-.22, .35, .24, .31), ft(.05, .35, .26, .33), ft(.35, .27, .265, .24), ft(.62, .22, .23, .17), ft(.84, .22, .13, .11), ft(.92, .28, .03, .03)], bt, { n: 10, ref: [0, 1, 0] }); mb.box(A[0] - s * .02, ay - .02, A[2] - .24, .36, .18, .26, [.07, .06, .05]);
      const sx = A[0] + s * .05, sz = A[2] + .42, iron = shade(RCOL.steel, .5); mb.m(M.metal); mb.box(sx, ay - .06, sz, .72, .07, .34, iron); for (const e of [-1, 1]) mb.limb([sx + e * .35, ay - .02, sz], [sx + e * .27, ay + .55, sz - .04], .045, .045, iron, 5); mb.limb([sx - .27, ay + .55, sz - .04], [sx, ay + .82, sz - .06], .045, .045, iron, 5); mb.limb([sx + .27, ay + .55, sz - .04], [sx, ay + .82, sz - .06], .045, .045, iron, 5);
      mb.m(M.leather); mb.limb([sx + s * .08, ay + .8, sz - .06], [s * 1.52, 3.2 + by, .5], .06, .03, LEATHER, 5); mb.limb([s * 1.52, 3.2 + by, .5], [s * 1.0, 4.5 + by, .15], .06, .03, LEATHER, 5);
    }
  }
  // ---- the skirt of the coat: it swings with the stride
  if (o.coat && !ride) { const hem = o.coat === 2 ? 1.2 : 2.7, len = 6.0 - hem; mb.bone(T.skirt, [0, 6.0, 0], null, 0, [len, 1.2]).m(CL); const rs = []; for (let i = 0; i <= 5; i++) { const t = i / 5; rs.push({ c: [0, 6.0 - len * t, 0], ru: (.86 + .42 * t) * gi, rv: .62 + .46 * t, u: [1, 0, 0], v: [0, 0, 1], f: th => 1 + .05 * t * Math.cos(th * 7) }); } mb.loft(rs, col, { n: 14, open: 1 }); const r = rs[5]; mb.loft([{ c: [0, hem + .16, 0], ru: r.ru * 1.012, rv: r.rv * 1.012, u: r.u, v: r.v, f: r.f }, { c: [0, hem, 0], ru: r.ru * 1.02, rv: r.rv * 1.02, u: r.u, v: r.v, f: r.f }], o.trim || shade(col, .6), { n: 14, open: 1 }); mb.box(0, hem, .64 + .46, .06, len * .9, .04, shade(col, .55)); }
  if (o.coat && ride && !sit) { mb.bone(T.body, null).m(CL); for (const s of [-1, 1]) { const R = (x, y, z, ru, rv, k) => ({ c: [s * x, y + by, z], ru, rv, f: th => 1 + k * Math.cos(th * 6 + s) }); mb.loft([R(.5, 5.95, -.1, .5, .62, 0), R(.78, 5.1, .08, .42, .82, 0), R(1.04, 4.4, .22, .44, 1.02, .02), R(1.2, 3.75, .22, .46, 1.18, .03), R(1.32, 3.2, .12, .2, 1.18, .05)], col, { n: 14, ref: [0, 0, 1] }); mb.loft([R(1.3, 3.32, .13, .24, 1.19, .05), R(1.33, 3.16, .115, .215, 1.2, .05)], o.trim || shade(col, .6), { n: 14, ref: [0, 0, 1] }); } /* the skirt of the coat lies over the thigh to the knee */ }
  // ---- trunk: its cut is painted on (COAT_FS); the pattern of the cloth goes along
  const kt = o.kit || {}, cux = !kt.none && ['az', 'dg', 'nc', 'ge', 'ku'].includes(o.cul), pc = CL === M.buta ? 1 : CL === M.stripe ? 2 : CL === M.rug ? 3 : 0;
  mb.bone(fix, W, [0, 6.0 + by, 0], pc + 4 * (ru ? 2 : cux ? 1 : 0) + 16 * (o.gen ? 0 : Math.floor(FIG.jaw * 971) % 4) + (o.gen || o.trim === RCOL.brass ? 64 : 0) + (kt.gazyr === 0 ? 128 : 0)).m(M.coatf);
  mb.loft([{ c: [0, 4.95 + by, 0], ru: .5, rv: .42 }, { c: [0, 5.25 + by, 0], ru: .84 * gi, rv: .6 * gi }, { c: [0, 6.0 + by, .02], ru: .78 * gi, rv: .56 * gi }, { c: [0, 6.9 + by, .06], ru: .92 * Math.max(1, gi * .96), rv: .64 * gi }, { c: [0, 7.6 + by, .03], ru: 1.04, rv: .64 }, { c: [0, 8.0 + by, 0], ru: 1.03, rv: .57 }, { c: [0, 8.2 + by, 0], ru: .9, rv: .5 }, { c: [0, 8.36 + by, 0], ru: .64, rv: .43 }, { c: [0, 8.5 + by, 0], ru: .38, rv: .34 }], col, { n: 14 });
  if (gi > 1.1) mb.ell(0, 6.74 + by, .16, .8 * gi, .62, .6 * gi, col, 12, 5); /* the belly sits upon the belt, not through it */
  mb.m(M.cloth); mb.loft([{ c: [0, 8.2 + by, 0], ru: .46, rv: .42 }, { c: [0, 8.62 + by, 0], ru: .36, rv: .34 }], o.trim || c3, { n: 10, open: 1 });
  mb.bone(fix, W); // belt or sash
  mb.m(o.sashCloth ? M.stripe : M.leather); const sk1 = o.coat && !ride ? 1 : 0; mb.loft([{ c: [0, 5.8 + by, .01], ru: (.8 + sk1 * .135) * gi, rv: Math.max(.6 * gi, sk1 * .7) }, { c: [0, 6.0 + by, .015], ru: (.81 + sk1 * .095) * gi, rv: Math.max(.6 * gi, sk1 * .675) }, { c: [0, 6.2 + by, .02], ru: .82 * gi, rv: .6 * gi }], o.sash || LEATHER, { n: 14, open: 1 }); /* the belt goes outside the coat it holds */ if (!o.sashCloth) { mb.m(M.metal); mb.box(0, 5.88 + by, Math.max(.6 * gi, sk1 * .68), .26, .24, .05, RCOL.brass); } else { // the sash is wound round and knotted at the side; its two ends hang over the skirt, fringed
    const nx = -.42 * gi, nz = .5 * gi; mb.m(M.cloth); mb.ell(nx, 6.0 + by, nz + .04, .15, .15, .1, shade(o.sash, .9), 8, 5); if (!ride) { const len = 6.0 - (o.coat === 2 ? 1.2 : 2.7), at = y => (.62 + .46 * (6 - y) / len); for (const [dx, y1, k] of [[-.1, 4.55, 0], [.12, 4.85, 1]]) { const P = (y, w) => { const x = nx + dx * (1 + (6 - y) * .5), rx = (.86 + .42 * (6 - y) / len) * gi, z = (o.coat ? at(y) : .56 * gi) * Math.sqrt(Math.max(.2, 1 - x * x / (rx * rx))) + .07 + k * .03; return { c: [x, y + by, z], ru: w, rv: .035, u: [1, 0, 0], v: [0, 0, 1] }; }; mb.loft([P(5.95, .07), P(5.5, .12), P(5.1, .14), P(y1, .16)], o.sash, { n: 8 }); mb.loft([P(y1 + .02, .165), P(y1 - .1, .165)], shade(o.sash, .55), { n: 8 }); } } }
  rigKit(mb, o, by, gi);
  // ---- head: it turns on the neck to look about
  mb.bone(ride && !sit ? T.rhead : T.head, W, [0, 8.5 + by, 0]); rigHead(mb, 8.67 + by, o); rigHat(mb, 10.0 + by, o); mb.bone(fix, W);
  // ---- arms
  const SL = [-1.12, 8.02 + by, 0], SR = [1.12, 8.02 + by, 0], p = o.pose || 'walk', sw = (s, ph) => ({ swing: 1, ph });
  const hang = s => [[s * 1.3, 6.55 + by, -.12], [s * 1.34, 5.25 + by, .2]];
  if (p === 'walk' || p === 'stand') { for (const s of [-1, 1]) { const h = hang(s); rigArm(mb, s, s < 0 ? SL : SR, h[0], h[1], col, { swing: p === 'walk', ph: s < 0 ? Math.PI : 0, cuff: o.cuff }); } }
  else if (p === 'musket') { // shouldered arms: the butt in the right palm, the barrel on the shoulder
    const h = hang(-1); rigArm(mb, -1, SL, h[0], h[1], col, { swing: 1, ph: Math.PI, cuff: o.cuff }); mb.bone(fix, W); rigArm(mb, 1, SR, [1.36, 6.6 + by, -.05], [1.2, 5.6 + by, .55], col, { cuff: o.cuff }); rigMusket(mb, [1.18, 5.15 + by, .62], [.92, 11.6 + by, -.75], o);
  } else if (p === 'trail') { // the musket carried at the trail, muzzle forward, in the right hand
    const h = hang(-1); rigArm(mb, -1, SL, h[0], h[1], col, { swing: 1, ph: Math.PI, cuff: o.cuff }); mb.bone(fix, W); rigArm(mb, 1, SR, [1.42, 6.5 + by, -.1], [1.46, 5.0 + by, .3], col, { cuff: o.cuff }); rigMusket(mb, [1.5, 2.9 + by, -1.5], [1.46, 7.6 + by, 2.9], o);
  } else if (p === 'slung') { // or slung across the back, both hands free
    for (const s of [-1, 1]) { const h = hang(s); rigArm(mb, s, s < 0 ? SL : SR, h[0], h[1], col, { swing: 1, ph: s < 0 ? Math.PI : 0, cuff: o.cuff }); } mb.bone(fix, W); rigMusket(mb, [.95, 4.6 + by, -.85], [-.85, 10.4 + by, -.95], o); mb.m(M.leather); mb.limb([-.72, 8.3 + by, .1], [.62, 6.2 + by, .62], .05, .05, LEATHER, 4);
  } else if (p === 'pike' || p === 'staff' || p === 'flag') { const h = hang(-1); rigArm(mb, -1, SL, h[0], h[1], col, { swing: 1, ph: Math.PI, cuff: o.cuff }); mb.bone(fix, W); rigArm(mb, 1, SR, [1.42, 6.9 + by, .2], [1.5, 6.6 + by, 1.0], col, { cuff: o.cuff }); const top = p === 'staff' ? 10.6 : p === 'flag' ? 0 : 15; if (top) { mb.m(M.plain); mb.limb([1.5, ride ? 3.2 + by : .1, 1.05], [1.5, top + by, 1.05], .07, .06, RCOL.wood, 5); if (p === 'pike') { mb.m(M.metal); mb.limb([1.5, 15 + by, 1.05], [1.5, 16 + by, 1.05], .09, .01, RCOL.steel, 5); mb.m(M.cloth); mb.tri([1.5, 14.8 + by, 1.05], [1.5, 14.0 + by, 1.05], [1.5, 14.4 + by, 2.0], o.trim || K_.red); mb.tri([1.5, 14.0 + by, 1.05], [1.5, 14.8 + by, 1.05], [1.5, 14.4 + by, 2.0], o.trim || K_.red); } } }
  else if (p === 'sit') { for (const s of [-1, 1]) { if (s > 0 && o.cup) { rigArm(mb, 1, SR, [1.4, 6.9 + by, .5], [.9, 7.5 + by, 1.1], col, {}); mb.m(M.plain); mb.limb([.9, 7.75 + by, 1.2], [.9, 8.05 + by, 1.2], .12, .16, K_.white, 6); } else rigArm(mb, s, s < 0 ? SL : SR, [s * 1.4, 6.8 + by, .35], [s * 1.25, 5.75 + by, 1.0], col, {}); } }
  else if (p === 'ride' || p === 'sabre' || p === 'rein') { // reins in the left hand; the right holds a sabre, a lance or rests
    rigArm(mb, -1, SL, [-1.3, 6.8 + by, .35], [-.7, 6.25 + by, 1.2], col, { cuff: o.cuff });
    if (o.arm === 'sabre') { rigArm(mb, 1, SR, [1.5, 7.3 + by, .5], [1.75, 8.1 + by, 1.25], col, { cuff: o.cuff }); rigSabre(mb, [1.75, 8.1 + by, 1.3], [1.9, 9.9 + by, 2.5], [1.6, 11.6 + by, 2.6]); }
    else if (o.arm === 'lance') { rigArm(mb, 1, SR, [1.45, 6.9 + by, .2], [1.5, 6.6 + by, 1.0], col, { cuff: o.cuff }); mb.m(M.plain); mb.limb([1.5, 2.4 + by, .7], [1.5, 15.5 + by, 1.3], .07, .055, RCOL.wood, 5); mb.m(M.metal); mb.limb([1.5, 15.5 + by, 1.3], [1.5, 16.6 + by, 1.34], .09, .01, RCOL.steel, 5); mb.m(M.cloth); mb.tri([1.5, 15.3 + by, 1.3], [1.5, 14.4 + by, 1.26], [1.5, 14.8 + by, 2.3], o.trim || K_.red); mb.tri([1.5, 14.4 + by, 1.26], [1.5, 15.3 + by, 1.3], [1.5, 14.8 + by, 2.3], o.trim || K_.red); }
    else if (o.arm === 'hold') { rigArm(mb, 1, SR, [1.45, 6.9 + by, .2], [1.5, 6.6 + by, 1.0], col, { cuff: o.cuff }); }
    else if (o.arm === 'gun') { rigArm(mb, 1, SR, [1.4, 6.8 + by, .1], [1.2, 6.2 + by, .9], col, { cuff: o.cuff }); rigMusket(mb, [1.0, 5.6 + by, -.6], [1.5, 10.4 + by, 1.2], o); }
    else rigArm(mb, 1, SR, [1.34, 6.7 + by, .1], [1.15, 6.0 + by, .8], col, { cuff: o.cuff });
  } else if (p === 'carry') { for (const s of [-1, 1]) rigArm(mb, s, s < 0 ? SL : SR, [s * 1.35, 6.8 + by, .3], [s * .9, 6.5 + by, 1.05], col, { cuff: o.cuff }); }
  else if (p === 'drum') { for (const s of [-1, 1]) { rigArm(mb, s, s < 0 ? SL : SR, [s * 1.5, 6.7 + by, .2], [s * .95, 6.75 + by, 1.15], col, { swing: 1, bt: 1, ph: s < 0 ? 0 : Math.PI, cuff: o.cuff }); mb.m(M.plain); mb.limb([s * .95, 6.8 + by, 1.2], [s * .45, 6.75 + by, 1.75], .05, .05, RCOL.wood, 4); mb.bone(fix, W); } }
  else if (p === 'pipe') { for (const s of [-1, 1]) rigArm(mb, s, s < 0 ? SL : SR, [s * 1.45, 7.0 + by, .7], [s * .16, 8.2 + s * .22 + by, 1.6 - s * .25], col, { cuff: o.cuff }); }
  else if (p === 'up') { const h = hang(-1); rigArm(mb, -1, SL, h[0], h[1], col, { swing: 1, ph: Math.PI }); mb.bone(fix, W); rigArm(mb, 1, SR, [1.6, 8.6 + by, .3], [1.5, 9.9 + by, .7], col, o.hammer ? { swing: 1, hm: 1 } : {}); }
  // ---- the cloak or burka
  if (o.cloak) { mb.bone(T.cloak, [0, 8.2 + by, -.3], null, 0, [ride ? 4.6 : 6.6, 1.2]).m(o.burka ? M.fur : M.cloth); const L = ride ? 4.6 : 6.6, rs = []; for (let i = 0; i <= 5; i++) { const t = i / 5; rs.push({ c: [0, 8.25 + by - L * t, -.25 - .5 * t], ru: 1.1 + (o.burka ? .75 : .45) * t, rv: .5 + .35 * t, u: [1, 0, 0], v: [0, 0, 1], f: th => (Math.sin(th) > .35 ? .1 : 1) * (1 + .04 * t * Math.cos(th * 6)) }); } mb.loft(rs, o.cloak, { n: 14, open: 1 }); if (o.burka) { mb.bone(fix, W); mb.loft([{ c: [0, 8.3 + by, 0], ru: 1.5, rv: .7 }, { c: [0, 8.0 + by, -.05], ru: 1.55, rv: .78 }], o.cloak, { n: 12 }); } }
  mb.bone(0); mb.m(0); RG.cl = 0;
}
function rigMusket(mb, butt, muz, o) { const M = RG.M, d = [muz[0] - butt[0], muz[1] - butt[1], muz[2] - butt[2]], q = t => [butt[0] + d[0] * t, butt[1] + d[1] * t, butt[2] + d[2] * t]; mb.m(M.plain); mb.limb(q(0), q(.16), .2, .13, RCOL.wood, 6); mb.limb(q(.16), q(.62), .12, .09, RCOL.wood, 6); mb.m(M.metal); mb.limb(q(.3), q(1), .06, .05, [.3, .3, .33], 6); mb.box(q(.24)[0], q(.24)[1], q(.24)[2], .1, .22, .22, RCOL.steel); for (const t of [.45, .62]) mb.limb(q(t), q(t + .015), .11, .11, RCOL.brass, 6); if (o.cul === 'ru') mb.limb(q(1), q(1.16), .035, .008, RCOL.steel, 4); mb.m(M.leather); mb.limb(q(.2), q(.6), .025, .025, [.5, .4, .28], 3); }
// a blade in its scabbard between two points (flat section, metal mounts), with the hilt above the mouth
function rigSheath(mb, top, tip, o) { // o: {w, curve [dx,dy,dz], col, mount, hilt: 'qama' | 'shamshir', grip}
  const M = RG.M, w = o.w || .1, d = [tip[0] - top[0], tip[1] - top[1], tip[2] - top[2]], L = Math.hypot(d[0], d[1], d[2]), t = [d[0] / L, d[1] / L, d[2] / L], cv = o.curve || [0, 0, 0], mt = o.mount || [.78, .78, .8];
  let u = o.flat || [t[1], -t[0], 0]; const ul = Math.hypot(u[0], u[1], u[2]) || 1; u = [u[0] / ul, u[1] / ul, u[2] / ul]; const v = [t[1] * u[2] - t[2] * u[1], t[2] * u[0] - t[0] * u[2], t[0] * u[1] - t[1] * u[0]];
  const at = q => { const b = 4 * q * (1 - q); return [top[0] + d[0] * q + cv[0] * b, top[1] + d[1] * q + cv[1] * b, top[2] + d[2] * q + cv[2] * b]; }, ring = (q, k, th) => ({ c: at(q), ru: w * k, rv: w * (th || .36) * Math.max(.5, k), u, v });
  mb.m(M.leather); mb.loft(o.hilt === 'qama' ? [ring(0, 1), ring(.5, .92), ring(.82, .6), ring(.97, .2)] : [ring(0, 1), ring(.3, .97), ring(.6, .9), ring(.85, .74), ring(1, .34)], o.col || K_.dark, { n: 6 });
  mb.m(M.metal); mb.loft([ring(-.01, 1.12, .42), ring(.07, 1.1, .42)], mt, { n: 6 }); mb.loft(o.hilt === 'qama' ? [ring(.8, .7, .42), ring(.97, .3, .42), ring(1.03, .34, .5), ring(1.07, .1, .3)] : [ring(.84, .82, .42), ring(1, .42, .42), ring(1.04, .12, .3)], mt, { n: 6 }); if (o.hilt !== 'qama') mb.loft([ring(.36, 1.04, .42), ring(.41, 1.04, .42)], mt, { n: 6 });
  // the hilt
  const up = q => [top[0] - t[0] * q - cv[0] * q * .6, top[1] - t[1] * q - cv[1] * q * .6, top[2] - t[2] * q - cv[2] * q * .6], hr = (q, k, th) => ({ c: up(q), ru: w * k, rv: w * (th || .4), u, v }), gr = o.grip || [.16, .12, .1];
  if (o.hilt === 'qama') { mb.loft([hr(.01, 1.05, .45), hr(.1, .95, .5)], mt, { n: 6 }); mb.m(M.plain); mb.loft([hr(.1, .7, .5), hr(.3, .42, .5), hr(.5, .46, .5), hr(.62, .95, .5), hr(.74, 1.0, .5), hr(.8, .55, .4)], gr, { n: 6 }); mb.m(M.metal); for (const q of [.2, .68]) mb.ell(up(q)[0] + v[0] * w * .24, up(q)[1] + v[1] * w * .24, up(q)[2] + v[2] * w * .24, .035, .035, .03, mt, 5, 3); }
  else if (o.hilt) { mb.loft([{ c: up(.04), ru: w * 3.1, rv: w * .34, u, v }, { c: up(.1), ru: w * 3.1, rv: w * .34, u, v }], mt, { n: 5 }); mb.m(M.plain); mb.loft([hr(.1, .62, .5), hr(.45, .5, .52), hr(.7, .56, .52)], gr, { n: 6 }); const p0 = up(.7), p1 = [p0[0] + u[0] * w * 1.5 - t[0] * .12, p0[1] + u[1] * w * 1.5 - t[1] * .12, p0[2] + u[2] * w * 1.5 - t[2] * .12]; mb.m(M.metal); mb.limb(p0, p1, w * .62, w * .5, mt, 5); } // crossguard, grip, the pommel turned over like a pistol's
}
function rigSabre(mb, h, m, tip) { const M = RG.M; mb.m(M.metal); mb.limb([h[0], h[1] - .3, h[2] - .12], [h[0], h[1] + .08, h[2] + .04], .06, .06, RCOL.brass, 5); mb.box(h[0], h[1] + .05, h[2] + .04, .1, .08, .5, RCOL.brass); const pts = [], N = 6; for (let i = 0; i <= N; i++) { const t = i / N, a = (1 - t) * (1 - t), b = 2 * t * (1 - t), c = t * t; pts.push([h[0] * a + m[0] * b + tip[0] * c, h[1] * a + m[1] * b + tip[1] * c, h[2] * a + m[2] * b + tip[2] * c]); } for (let i = 0; i < N; i++) { const w = .13 * (1 - i / N * .75); mb.quad([pts[i][0], pts[i][1], pts[i][2] - w], [pts[i][0], pts[i][1], pts[i][2] + w], [pts[i + 1][0], pts[i + 1][1], pts[i + 1][2] + w * .8], [pts[i + 1][0], pts[i + 1][1], pts[i + 1][2] - w * .8], RCOL.steel); } }
// what a man carries on his body, by culture
// a broad belt from the left shoulder with the cartridge pouch at the right hip
function rigPouch(mb, by, z) { const M = RG.M, ax = { u: [.8, .6, 0], v: [0, 0, 1] }; mb.m(M.leather); mb.loft([{ c: [.72, 8.12 + by, .42], ru: .1, rv: .035 }, { c: [.35, 7.5 + by, z + .1], ru: .1, rv: .035 }, { c: [-.3, 6.7 + by, z + .11], ru: .1, rv: .035 }, { c: [-.86, 6.0 + by, z - .12], ru: .1, rv: .035 }].map(r => Object.assign(r, ax)), [.3, .18, .1], { n: 6 }); mb.box(-.98, 5.35 + by, .22, .2, .62, .66, [.24, .14, .08]); mb.m(M.metal); mb.ell(-1.09, 5.6 + by, .22, .025, .07, .07, RCOL.brass, 6, 3); }
function rigKit(mb, o, by, gi) {
  const M = RG.M, cul = o.cul, z = .58 * gi, trim = o.trim || K_.felt, kit = o.kit || {};
  if (kit.none) return;
  if (RG.q < .7 && cul !== 'ru') { // in the ranks: the cartridge row as one strip, the hood, the sabre — no more
    if (kit.pouch) rigPouch(mb, by, z); if (kit.gazyr !== 0 && (cul === 'az' || cul === 'dg' || cul === 'nc' || cul === 'ge' || cul === 'ku')) { mb.m(M.cloth); for (const s of [-1, 1]) { mb.m(M.metal); for (let i = 0; i < 4; i++) mb.box(s * (.26 + i * .16), 7.28 + by, z + .08, .07, .4, .05, [.8, .77, .68]); mb.m(M.cloth); } }
    if (cul === 'dg' || cul === 'nc') { mb.m(M.cloth); mb.loft([{ c: [0, 8.35 + by, -.3], ru: .7, rv: .3 }, { c: [0, 7.6 + by, -.62], ru: .62, rv: .2 }, { c: [0, 5.8 + by, -.7], ru: .05, rv: .05 }], [.8, .76, .68], { n: 6 }); }
    if (cul === 'ir') { mb.m(M.metal); for (let i = 0; i < 5; i++) mb.box(0, 6.4 + i * .36 + by, z + .06, .09, .09, .04, RCOL.brass); }
    if (cul !== 'ot' && cul !== 'st' && cul !== 'ir') { mb.m(M.leather); mb.loft([{ c: [-.3, 6.0 + by, z + .12], ru: .13, rv: .05, u: [1, .3, 0], v: [0, 0, 1] }, { c: [.05, 4.9 + by, z + .2], ru: .11, rv: .045, u: [1, .3, 0], v: [0, 0, 1] }, { c: [.3, 4.15 + by, z + .26], ru: .03, rv: .02, u: [1, .3, 0], v: [0, 0, 1] }], [.13, .1, .09], { n: 4 }); mb.m(M.metal); mb.limb([-.32, 6.05 + by, z + .12], [-.5, 6.6 + by, z + .08], .07, .09, [.75, .75, .78], 4); }
    mb.m(M.leather); mb.loft([{ c: [-1.0, 5.75 + by, .3], ru: .1, rv: .045, u: [0, .55, -.83], v: [1, 0, 0] }, { c: [-1.25, 4.3 + by, -.75], ru: .095, rv: .045, u: [0, .55, -.83], v: [1, 0, 0] }, { c: [-1.42, 3.3 + by, -1.5], ru: .04, rv: .03, u: [0, .55, -.83], v: [1, 0, 0] }], K_.dark, { n: 4 }); mb.m(M.metal); mb.limb([-1.0, 5.8 + by, .32], [-.9, 6.35 + by, .62], .06, .07, RCOL.brass, 4); return; }
  if (cul === 'ru') {
    mb.m(M.leather); for (const s of [-1, 1]) mb.loft([{ c: [s * .85, 8.05 + by, .5], ru: .09, rv: .03, u: [1, 0, 0], v: [0, 0, 1] }, { c: [0, 7.0 + by, z + .1], ru: .09, rv: .03, u: [1, 0, 0], v: [0, 0, 1] }, { c: [-s * .8, 6.1 + by, z], ru: .09, rv: .03, u: [1, 0, 0], v: [0, 0, 1] }], K_.white, { n: 4 });
    mb.box(0, 6.6 + by, -1.0, 1.25, 1.2, .5, [.3, .2, .13]); mb.m(M.cloth); mb.limb([-.75, 7.95 + by, -.95], [.75, 7.95 + by, -.95], .26, .26, [.45, .45, .47], 7); mb.m(M.leather); mb.box(.8, 5.5 + by, -.7, .5, .45, .28, K_.dark);
    mb.m(M.metal); for (let i = 0; i < 5; i++) mb.ell(0, 6.5 + i * .36 + by, z + .08 + (i > 2 ? .03 : 0), .055, .055, .03, RCOL.brass, 5, 3); mb.m(M.cloth); for (const s of [-1, 1]) mb.loft([{ c: [s * .5, 8.3 + by, 0], ru: .15, rv: .05, u: [0, 0, 1], v: [0, 1, 0] }, { c: [s * .85, 8.2 + by, 0], ru: .17, rv: .05, u: [0, 0, 1], v: [0, 1, 0] }, { c: [s * 1.2, 7.98 + by, 0], ru: .17, rv: .05, u: [0, 0, 1], v: [0, 1, 0] }], o.gen ? RCOL.brass : shade(o.col, .7), { n: 6 }); /* a strap of cloth lying along the shoulder, not a plate over it */
    return;
  }
  if (kit.pouch) rigPouch(mb, by, z);
  if (kit.gazyr !== 0 && (cul === 'az' || cul === 'dg' || cul === 'nc' || cul === 'ge' || cul === 'ku')) { mb.m(M.metal); for (const s of [-1, 1]) for (let i = 0; i < 5; i++) mb.limb([s * (.22 + i * .15), 7.72 + by, z + .1 - i * .025], [s * (.22 + i * .15), 7.28 + by, z + .12 - i * .025], .05, .05, o.gen ? RCOL.brass : [.86, .84, .78], 5); }
  if (kit.dagger !== 0 && cul !== 'ot' && cul !== 'st' && cul !== 'ir') rigSheath(mb, [-.3, 6.0 + by, z + .13], [.3, 4.15 + by, z + .3], { w: .135, hilt: 'qama', col: o.gen ? [.34, .08, .09] : [.13, .1, .09], mount: o.gen ? RCOL.brass : [.8, .8, .82], grip: o.gen ? [.9, .87, .78] : [.17, .13, .1], flat: [1, .32, 0] }); // the qama: worn slantwise before the belt
  if (cul === 'ot') { mb.m(M.metal); mb.limb([.25, 6.3 + by, z + .08], [-.4, 5.75 + by, z + .12], .07, .04, K_.dark, 5); mb.ell(.3, 6.35 + by, z + .08, .1, .1, .07, [.9, .88, .8], 5, 3); }
  if (cul === 'ir') { mb.m(M.metal); for (let i = 0; i < 6; i++) mb.ell(0, 6.4 + i * .32 + by, z + .07, .05, .05, .03, RCOL.brass, 5, 3); }
  // powder horn and strap, sabre at the hip
  if (kit.horn !== 0) { mb.m(M.leather); mb.loft([{ c: [-.8, 8.05 + by, .45], ru: .06, rv: .025, u: [1, 0, 0], v: [0, 0, 1] }, { c: [0, 7.0 + by, z + .08], ru: .06, rv: .025, u: [1, 0, 0], v: [0, 0, 1] }, { c: [.82, 6.1 + by, z - .05], ru: .06, rv: .025, u: [1, 0, 0], v: [0, 0, 1] }], LEATHER, { n: 4 }); mb.m(M.plain); mb.limb([.85, 6.05 + by, z - .05], [1.15, 5.55 + by, .15], .13, .03, [.86, .8, .66], 6); }
  if (kit.sabre !== 0 && o.pose !== 'ride') rigSheath(mb, [-1.0, 5.75 + by, .32], [-1.42, 3.3 + by, -1.5], { w: .1, hilt: 'shamshir', curve: [0, -.26, -.2], col: o.gen ? [.3, .07, .08] : [.12, .1, .09], mount: RCOL.brass, flat: [0, .55, -.83] }); // the şəmşir at the left hip, edge down
  if (o.pose === 'ride' && !kit.none) rigSheath(mb, [-1.02, 5.7 + by, .1], [-1.5, 3.35 + by, -1.75], { w: .1, hilt: o.arm === 'sabre' ? null : 'shamshir', curve: [0, -.24, -.2], col: o.gen ? [.3, .07, .08] : [.12, .1, .09], mount: RCOL.brass, flat: [0, .55, -.83] });
  if (cul === 'dg' || cul === 'nc') { mb.m(M.cloth); const bc = [.8, .76, .68]; mb.loft([{ c: [0, 8.35 + by, -.3], ru: .7, rv: .3 }, { c: [0, 7.6 + by, -.62], ru: .62, rv: .2 }, { c: [0, 6.3 + by, -.72], ru: .2, rv: .08 }, { c: [0, 5.6 + by, -.7], ru: .03, rv: .03 }], bc, { n: 8 }); for (const s of [-1, 1]) mb.limb([s * .5, 8.3 + by, .35], [s * .42, 7.2 + by, z + .05], .12, .05, bc, 5); }
  if (cul === 'st') { mb.m(M.leather); mb.limb([.55, 8.4 + by, -.6], [-.5, 6.1 + by, -.68], .2, .16, LEATHER, 6); mb.m(M.plain); for (let i = 0; i < 4; i++) { mb.limb([.5 + i * .08, 8.4 + by, -.6], [.62 + i * .1, 9.1 + by, -.58], .02, .02, RCOL.wood, 3); mb.tri([.62 + i * .1, 9.1 + by, -.58], [.7 + i * .1, 9.35 + by, -.58], [.54 + i * .1, 9.35 + by, -.58], K_.white); } let pa = [-.95, 9.0 + by, -.6]; for (let i = 1; i <= 6; i++) { const t = i / 6, pb = [-.95 - Math.sin(t * 3.1416) * .5, 9.0 + by - t * 3.2, -.6]; mb.limb(pa, pb, .05, .05, RCOL.wood, 4); pa = pb; } }
}

// ===================== THE HORSE (and its kin) =====================
// where a leg or a neck grows out of the body its skin takes the light the way the body does, so that no seam shows: the normals from index i0 on lean to the body's own, by how far f(x, y, z) says
// colour that changes along a limb without a seam: f gives [k, white] for the height, k darkens, white blends to a sock
function rigTint(mb, i0, f) { const P = mb.p, C = mb.c; for (let i = i0; i < P.length; i += 3) { const q = f(P[i], P[i + 1], P[i + 2]), w = q[1]; C[i] = C[i] * q[0] * (1 - w) + .78 * w; C[i + 1] = C[i + 1] * q[0] * (1 - w) + .74 * w; C[i + 2] = C[i + 2] * q[0] * (1 - w) + .66 * w; } }
function rigBlend(mb, i0, f, nrm) { const P = mb.p, N = mb.n; for (let i = i0; i < P.length; i += 3) { const w = f(P[i], P[i + 1], P[i + 2]); if (w <= 0) continue; const b = nrm(P[i], P[i + 1], P[i + 2]), l = Math.hypot(b[0], b[1], b[2]) || 1; let a = N[i] + (b[0] / l - N[i]) * w, c = N[i + 1] + (b[1] / l - N[i + 1]) * w, d = N[i + 2] + (b[2] / l - N[i + 2]) * w; const m = Math.hypot(a, c, d) || 1; N[i] = a / m; N[i + 1] = c / m; N[i + 2] = d / m; } }
const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
// o: { hc, mane, k (size), tack: 0 none / 1 plain / 2 rich, cloth, trim, pack, gen, kind: 'horse' | 'donkey' | 'ox' | 'camel' }
function rigHorse(mb, o) {
  const T = RG.T, M = RG.M, hc = o.hc || [.36, .24, .15], hd = shade(hc, .7), mane = o.mane || shade(hc, .35), hoof = [.12, .1, .09], trim = o.trim || K_.felt, dk = o.kind || 'horse';
  const don = dk === 'donkey', ox = dk === 'ox', L = don ? .8 : ox ? .9 : 1, by = 6.25 * L, rb = don ? 1.0 : ox ? 1.42 : 1.2, lg = don ? 1.05 : ox ? 1.5 : 1.3; // body height, girth, leg thickness
  // ---- barrel: croup → chest
  mb.bone(T.body, null).m(M.coat);
  mb.loft([{ c: [0, by + .35, -3.0], ru: .3, rv: .34 }, { c: [0, by + .32, -2.6], ru: .86 * rb, rv: .98 * rb }, { c: [0, by + .28, -1.7], ru: 1.06 * rb, rv: 1.16 * rb }, { c: [0, by + .05, -.6], ru: 1.02 * rb, rv: 1.1 * rb }, { c: [0, by - .02, .5], ru: 1.04 * rb, rv: 1.14 * rb }, { c: [0, by + .14, 1.5], ru: 1.02 * rb, rv: 1.2 * rb }, { c: [0, by + .3, 2.25], ru: .9 * rb, rv: 1.1 * rb }, { c: [0, by + .42, 2.75], ru: .68 * rb, rv: .86 * rb }, { c: [0, by + .5, 3.05], ru: .42 * rb, rv: .56 * rb }, { c: [0, by + .54, 3.2], ru: .16, rv: .22 }], hc, { n: 18, ref: [0, 1, 0] });
  // ---- legs
  const legs = [[-1, 1, 0], [1, -1, .35], [1, 1, Math.PI], [-1, -1, Math.PI + .35]]; // side, front(1)/hind(-1), phase: diagonal pairs move together
  for (const [s, f, ph] of legs) {
    const front = f > 0, J = front ? [s * .52 * rb, by - .55, 2.0] : [s * .56 * rb, by - .2, -2.1], K = front ? [s * .48 * rb, 3.05 * L, 2.1] : [s * .52 * rb, 3.3 * L, -2.7], Fk = front ? [s * .48 * rb, .95 * L, 2.05] : [s * .52 * rb, 1.0 * L, -2.4];
    mb.bone(T.hleg, J, null, ph).m(M.coat); const i0 = mb.p.length;
    if (front) { mb.loft([{ c: [J[0] * .62, J[1] + (don ? 1.15 : 1.75), J[2] - .25], ru: .07 * lg, rv: .16 * lg }, { c: [J[0] * .82, J[1] + (don ? .9 : 1.2), J[2] - .16], ru: .27 * lg, rv: .42 * lg }, { c: [J[0] * .96, J[1] + .6, J[2] - .06], ru: .4 * lg, rv: .56 * lg }, { c: J, ru: .44 * lg, rv: .58 * lg }, { c: [K[0], K[1] + 1.2, K[2]], ru: .32 * lg, rv: .4 * lg }, { c: [K[0], K[1] + .25, K[2]], ru: .23 * lg, rv: .27 * lg }], hc, { n: 12, ref: [0, 0, 1] }); }
    else { mb.loft([{ c: [J[0] * .55, J[1] + (don ? 1.15 : 1.75), J[2] + .3], ru: .08 * lg, rv: .24 * lg }, { c: [J[0] * .85, J[1] + (don ? .85 : 1.15), J[2] + .28], ru: .34 * lg, rv: .64 * lg }, { c: [J[0], J[1] + .6, J[2] + .16], ru: .47 * lg, rv: .82 * lg }, { c: [J[0], J[1], J[2]], ru: .52 * lg, rv: .88 * lg }, { c: [K[0], K[1] + 1.3, K[2] + .22], ru: .36 * lg, rv: .52 * lg }, { c: [K[0], K[1] + .3, K[2]], ru: .22 * lg, rv: .3 * lg }], hc, { n: 12, ref: [0, 0, 1] }); }
    rigBlend(mb, i0, (x, y) => x * s > 0 ? sstep(J[1] - .5, J[1] + .75, y) : 0, (x, y, z) => [x / (rb * rb), (y - by - .1) / (rb * rb * 1.2), z > 2 ? (z - 2) * .5 : z < -2 ? (z + 2) * .4 : 0]);
    // below the knee: the joint, a lean cannon with its sinew behind, the fetlock, a sloping pastern
    mb.bone(T.hshin, J, K, ph); mb.ell(K[0], K[1] + .02, K[2] + (front ? .03 : -.02), .24 * lg, .42 * lg, .28 * lg, hc, 10, 5); if (!front) mb.ell(K[0], K[1] + .24, K[2] - .2 * lg, .13 * lg, .3 * lg, .15 * lg, hc, 7, 4);
    const sh = (t, dy, dz, ru, rv) => ({ c: [K[0] + (Fk[0] - K[0]) * t, K[1] + (Fk[1] - K[1]) * t + dy, K[2] + (Fk[2] - K[2]) * t + dz], ru: ru * lg, rv: rv * lg });
    const SR = [sh(0, -.12, 0, .215, .265), sh(.22, 0, 0, .17, .22), sh(.45, 0, -.01, .14, .205), sh(.72, 0, -.01, .138, .2), sh(.9, 0, -.02, .175, .235), sh(1, 0, -.03, .195, .25), { c: [Fk[0], .68 * L, Fk[2] + .07], ru: .158 * lg, rv: .18 * lg }, { c: [Fk[0], .4 * L, Fk[2] + .2], ru: .225 * lg, rv: .255 * lg }];
    mb.loft(RG.q < .5 ? SR.filter((q, i) => i % 2 === 0 || i === 7) : SR, hc, { n: 10, ref: [0, 0, 1] });
    { const pale = hc[0] + hc[1] + hc[2] > 1.9, sock = o.sock && s * f > 0; rigTint(mb, i0, (x, y, z) => [1 - (pale ? .3 : .55) * (1 - sstep(K[1] - .9 * L, K[1] + 1.2 * L, y)), sock ? 1 - sstep(Fk[1] + .45, Fk[1] + .8, y + .12 * Math.sin(x * 23 + z * 17)) : 0]); }
    mb.m(M.plain); mb.loft([{ c: [Fk[0], .42 * L, Fk[2] + .2], ru: .22 * lg, rv: .25 * lg, u: [1, 0, 0], v: [0, 0, 1] }, { c: [Fk[0], 0, Fk[2] + .28], ru: .28 * lg, rv: .32 * lg, u: [1, 0, 0], v: [0, 0, 1] }], hoof, { n: 8 });
  }
  // ---- neck and head
  const NB = [0, by + .8, 2.5], hy = don ? -.6 : ox ? -2.0 : 0, hz = ox ? .9 : don ? .2 : 0, hs = don ? 1.05 : 1.2;
  mb.bone(T.neck, NB).m(M.coat); const n0 = mb.p.length;
  const poll = [0, by + 3.85 + hy, 3.55 + hz];
  const NS = [{ c: [0, by + .1, 1.75], ru: .62 * rb, rv: .9 * rb }, { c: [0, by + .55, 2.32], ru: .64 * rb, rv: .98 * rb }, { c: [0, by + 1.45 + hy * .3, 2.85 + hz * .3], ru: .5 * rb, rv: .84 * rb }, { c: [0, by + 2.5 + hy * .7, 3.25 + hz * .7], ru: .4 * rb, rv: .68 * rb }, { c: [0, by + 3.4 + hy, 3.45 + hz], ru: .34 * rb, rv: .56 * rb }, { c: poll, ru: .3 * hs, rv: .4 * hs }, { c: [0, poll[1] + .14, poll[2] + .1], ru: .24 * hs, rv: .26 * hs }, { c: [0, poll[1] + .2, poll[2] + .16], ru: .1, rv: .1 }]; mb.loft(NS, hc, { n: 14, ref: [0, 0, 1] }); // ru across, rv deep: a horse's neck is deep and narrow
  rigBlend(mb, n0, (x, y) => 1 - sstep(by + .5, by + 1.7, y), (x, y, z) => [x / (rb * rb), (y - by - .3) / (rb * rb * 1.2), Math.max(0, z - 2) * .6]);
  const mz = [0, by + 2.25 + hy, 5.2 + hz];
  // the head is one modelled piece: brow, cheek, the lean bone of the nose, flaring nostrils; eye, bridle and markings are painted by HORSE_FS
  { const G = (d, r) => Math.exp(-d * d / (r * r)), wd = ox ? 1.28 : 1, P = [[-.16, .16, .2, 0], [-.04, .28, .38, 0], [.14, .35, .48, -.03], [.36, .39, .56, -.06], [.56, .4, .59, -.08], [.78, .385, .57, -.09], [1.0, .33, .49, -.06], [1.22, .28, .41, -.03], [1.46, .25, .35, -.01], [1.7, .24, .315, -.01], [1.92, .265, .325, -.02], [2.1, .275, .31, -.03], [2.25, .23, .25, -.045], [2.35, .12, .14, -.055]];
    const lv = RG.q >= .75 ? P : P.filter((q, i) => i % 2 === 0 || i === P.length - 1), code = (don ? 1 : ox ? 2 : 0) + (o.blaze ? 4 : 0) + (o.tack ? 8 : 0) + (o.gen ? 16 : 0), k = hs / 1.2;
    mb.bone(T.neck, NB, poll, code).m(M.hface); mb.loft(lv.map(q => { const [t, ru, rv, off] = q; return { c: [0, poll[1] - .696 * t + .718 * off, poll[2] + .718 * t + .696 * off], ru: ru * wd * 1.08, rv: rv * 1.04, u: [1, 0, 0], v: [0, .718, .696], f: th => { const c = Math.abs(Math.cos(th)), n = Math.sin(th); return 1 + .1 * G(t - .5, .16) * G(n - .42, .28) + .07 * G(t - .66, .26) * G(n + .35, .4) - .1 * G(t - 1.2, .4) * G(n - .15, .35) + .1 * G(t - 2.08, .13) * G(n - .4, .3) - .05 * G(t - 1.95, .1) * G(n + .75, .25) * c; } }; }), hc, { n: RG.q >= .75 ? 22 : 14 }); mb.bone(T.neck, NB).m(M.coat); }
  for (const s of [-1, 1]) {
    if (ox) { mb.m(M.plain); mb.limb([s * .4, poll[1] + .15, poll[2] + .1], [s * 1.2, poll[1] + .55, poll[2] + .3], .13, .09, [.8, .76, .66], 6); mb.limb([s * 1.2, poll[1] + .55, poll[2] + .3], [s * 1.45, poll[1] + 1.15, poll[2] + .5], .09, .02, [.8, .76, .66], 6); mb.m(M.coat); mb.ell(s * .62, poll[1] - .05, poll[2] + .05, .3, .1, .14, hc, 6, 3); }
    else mb.loft([{ c: [s * .2, poll[1] + .1, poll[2]], ru: .11, rv: .07 }, { c: [s * .25, poll[1] + (don ? .75 : .42), poll[2] - .04], ru: .09, rv: .05 }, { c: [s * .27, poll[1] + (don ? 1.25 : .7), poll[2] - .06], ru: .015, rv: .015 }], hc, { n: 6, ref: [0, 0, 1] }); }
  if (!ox) { mb.m(M.fur); const cr = t => [0, by + 1.15 + (2.75 + hy) * t, 2.2 + (1.2 + hz) * t - .12 * Math.sin(t * 3.14)]; mb.loft([0, .2, .4, .6, .8, 1].map(t => ({ c: cr(t), ru: .1, rv: .2 + .12 * Math.sin(t * 3.14) })), mane, { n: 6, ref: [0, 0, 1] }); if (!don) { // the mane lies upon the neck, lock over lock: every lock follows the neck's own surface from the crest down
    const at = (t, th, sd, out) => { t = clamp(t, 0, .999) * 4 + 1; const i = Math.floor(t), k = t - i, A = NS[i], B = NS[i + 1], tl = Math.hypot(B.c[1] - A.c[1], B.c[2] - A.c[2]), ty = (B.c[1] - A.c[1]) / tl, tz = (B.c[2] - A.c[2]) / tl, ru = A.ru + (B.ru - A.ru) * k + out, rv = A.rv + (B.rv - A.rv) * k + out, sn = Math.sin(th), cn = Math.cos(th), nl2 = Math.hypot(sn / ru, cn / rv), V = [tz, -ty]; return { c: [sd * ru * sn, A.c[1] + (B.c[1] - A.c[1]) * k + V[0] * rv * cn, A.c[2] + (B.c[2] - A.c[2]) * k + V[1] * rv * cn], u: [sd * sn / ru / nl2, V[0] * cn / rv / nl2, V[1] * cn / rv / nl2], v: [0, ty, tz] }; };
    const nl = RG.q >= .8 ? 17 : RG.q >= .5 ? 9 : 5, wd = 2.7 / nl, up = RG.q >= .8 ? 0 : .05; for (let i = 0; i < nl; i++) { const t = .16 + i / nl * .84, v = ((i * 7) % 5) / 5, sd = i % 4 === 3 ? -1 : 1, ln = (.78 + v * .42) * (sd < 0 ? .8 : 1); mb.loft([[0, .06, .09, .9], [.5, .12, .1, 1.1], [1.0, .13, .09, 1.0], [1.45, .12, .07, .7], [1.8, .07, .02, .15]].map(([a, out, ru, w], j) => Object.assign(at(t - j * .03, a * ln, sd, out + up), { ru, rv: wd * w })), shade(mane, .85 + v * .5), { n: 6 }); } } if (!don) mb.loft([{ c: [0, poll[1] + .25, poll[2] + .05], ru: .14, rv: .1 }, { c: [0, poll[1] - .05, poll[2] + .42], ru: .12, rv: .08 }, { c: [0, poll[1] - .5, poll[2] + .62], ru: .03, rv: .04 }], mane, { n: 5, ref: [1, 0, 0] }); }
  // bridle
  if (o.tack) {
    if (o.tack > 1) { mb.m(M.cloth); mb.ell(0, by + .55, 3.2, .16, .16, .1, o.gen ? RCOL.brass : K_.red, 6, 3); mb.limb([0, by + .42, 3.22], [0, by - .25, 3.2], .1, .02, o.gen ? RCOL.brass : K_.red, 5); if (o.gen) { mb.m(M.fur); mb.limb([0, poll[1] + .2, poll[2] + .1], [0, poll[1] + 1.0, poll[2] + .05], .1, .02, K_.red, 5); } } }
  // ---- tail
  mb.bone(T.tail, [0, by + .5, -2.95]).m(M.fur);
  if (ox || don) { mb.limb([0, by + .5, -2.95], [0, by - 2.2, -3.25], .09, .05, hc, 5); mb.ell(0, by - 2.5, -3.28, .14, .4, .14, mane, 6, 3); }
  else mb.loft([{ c: [0, by + .55, -2.9], ru: .16, rv: .16 }, { c: [0, by + .5, -3.3], ru: .22, rv: .22 }, { c: [0, by - .5, -3.75], ru: .3, rv: .26 }, { c: [0, by - 2.2, -3.85], ru: .26, rv: .22 }, { c: [0, by - 3.6, -3.7], ru: .12, rv: .1 }, { c: [0, by - 4.1, -3.62], ru: .03, rv: .03 }], mane, { n: 8, ref: [1, 0, 0] });
  if (!ox && !don && RG.q >= .8) for (let i = 0; i < 5; i++) { const a = i * 1.257, dx = Math.cos(a) * .2, dz = Math.sin(a) * .16; mb.limb([dx * .7, by - .3, -3.7 + dz], [dx * 1.4, by - 3.3 - (i % 3) * .4, -3.75 + dz * 1.5], .1, .02, shade(mane, .9 + (i % 3) * .2), 4); }
  // ---- saddle and cloth
  mb.bone(T.body, null);
  if (o.tack) {
    const cc = o.cloth || K_.cloth1, R = 1.08 * rb, cy = by + .1, A0 = 1.85, N = 12, zs = [-1.75, -1.55, 1.05, 1.25], pt = (a, z, r) => [Math.sin(a) * (r || R), cy + Math.cos(a) * (r || R) * 1.06, z], nr = a => [Math.sin(a), Math.cos(a), 0];
    mb.m(M.rug); for (let i = 0; i < N; i++) { const a0 = -A0 + i / N * 2 * A0, a1 = -A0 + (i + 1) / N * 2 * A0, edge = i === 0 || i === N - 1; for (let k = 0; k < 3; k++) { const c = edge || k !== 1 ? trim : cc, z0 = zs[k], z1 = zs[k + 1]; mb.tri3(pt(a0, z0), pt(a0, z1), pt(a1, z1), nr(a0), nr(a0), nr(a1), c); mb.tri3(pt(a0, z0), pt(a1, z1), pt(a1, z0), nr(a0), nr(a1), nr(a1), c); } }
    for (const s of [-1, 1]) for (const fz of [-1.7, 1.2]) mb.limb(pt(s * A0, fz), [pt(s * A0, fz)[0] + s * .04, pt(s * A0, fz)[1] - .6, fz], .09, .02, trim, 4);
    mb.m(M.leather); mb.loft([{ c: [0, by + 1.12 * rb + .2, -1.2], ru: .5, rv: .34 }, { c: [0, by + 1.12 * rb + .06, -.9], ru: .62, rv: .2 }, { c: [0, by + 1.1 * rb - .02, -.2], ru: .56, rv: .16 }, { c: [0, by + 1.12 * rb, .5], ru: .5, rv: .18 }, { c: [0, by + 1.12 * rb + .26, .75], ru: .22, rv: .3 }], LEATHER, { n: 8, ref: [0, 1, 0] });
    mb.loft([{ c: [0, by + .1, .28], ru: 1.07 * rb, rv: 1.17 * rb }, { c: [0, by + .1, .5], ru: 1.07 * rb, rv: 1.17 * rb }], shade(LEATHER, .8), { n: 14, ref: [0, 1, 0], open: 1 });
    for (const s of [-1, 1]) { const R = [[1.06, .3, 1.2], [1.0, .3, 2.2], [.74, .3, 2.78], [.4, .3, 3.1], [0, .3, 3.24]].map(r => [s * r[0] * rb, by + r[1], r[2]]); for (let i = 0; i < 4; i++) mb.limb(R[i], R[i + 1], .065, .065, LEATHER, 5); } mb.limb([0, by + 1.1 * rb, -1.7], [0, by + .9, -2.9], .04, .04, LEATHER, 3);
    if (o.roll !== 0) { mb.m(M.fur); mb.limb([-.95, by + 1.12 * rb + .28, -1.55], [.95, by + 1.12 * rb + .28, -1.55], .3, .3, [.24, .21, .19], 8, [0, 1, 0]); mb.m(M.leather); for (const s of [-.55, .55]) mb.limb([s, by + 1.12 * rb + .28, -1.57], [s + .06, by + 1.12 * rb + .28, -1.57], .33, .33, LEATHER, 7, [0, 1, 0]); for (const s of [-1, 1]) { mb.loft([{ c: [s * 1.22 * rb, by + .6, -1.35], ru: .12, rv: .42, u: [1, 0, 0], v: [0, 0, 1] }, { c: [s * 1.26 * rb, by - .1, -1.35], ru: .16, rv: .46, u: [1, 0, 0], v: [0, 0, 1] }, { c: [s * 1.2 * rb, by - .6, -1.35], ru: .1, rv: .36, u: [1, 0, 0], v: [0, 0, 1] }], LEATHER, { n: 8 }); } }
    for (const q of [-1, 1]) { const R = [[q * .33, poll[1] - 1.4, poll[2] + 1.27], [q * .72 * rb, by + 2.32, 4.0], [q * .82 * rb, by + 2.2, 3.2], [q * .74 * rb, by + 2.2, 2.4], [q < 0 ? -.7 : .1, by + 1.1 * rb + 1.1, 1.75], [q < 0 ? -.72 : -.6, by + 1.1 * rb + .92, 1.25]]; for (let i = 0; i < 5; i++) mb.limb(R[i], R[i + 1], .035, .035, LEATHER, 4); } // the reins go round the neck to the left hand
  }
  if (o.pack) rigPack(mb, o.pack, by + 1.12 * rb, rb);
  if (o.tack) mb.anchor('seat', [0, by + 1.1 * rb + .12, -.25], { hz: 1.5, what: o.kind || 'horse' });
  mb.bone(0); mb.m(0); return { seat: by + 1.1 * rb + .12 };
}
// loads: 1 bales, 2 chests, 3 rolled carpets, 4 jars, 5 sacks
function rigPack(mb, kind, y, rb) {
  const M = RG.M, cols = [[.76, .66, .46], [.6, .3, .22], [.3, .4, .56], [.66, .6, .5]];
  mb.m(M.cloth); mb.loft([{ c: [0, y - .1, -1.3], ru: 1.15 * rb, rv: .3 }, { c: [0, y, -.2], ru: 1.2 * rb, rv: .36 }, { c: [0, y - .1, .9], ru: 1.15 * rb, rv: .3 }], [.5, .2, .18], { n: 8, ref: [0, 1, 0] });
  for (const s of [-1, 1]) {
    const x = s * 1.3 * rb;
    if (kind === 1) { mb.m(M.cloth); mb.loft([{ c: [x, y + .6, -1.25], ru: .3, rv: .5 }, { c: [x + s * .15, y - .2, -1.0], ru: .62, rv: .95 }, { c: [x + s * .15, y - .3, .6], ru: .62, rv: .95 }, { c: [x, y + .5, .85], ru: .3, rv: .5 }], cols[0], { n: 8, ref: [0, 1, 0] }); mb.m(M.leather); for (const z of [-.7, .3]) mb.loft([{ c: [x + s * .15, y - .25, z], ru: .65, rv: .99 }, { c: [x + s * .15, y - .25, z + .1], ru: .65, rv: .99 }], LEATHER, { n: 8, ref: [0, 1, 0], open: 1 }); }
    else if (kind === 2) { mb.m(M.plain); mb.box(x + s * .1, y - 1.2, -.2, .9, 1.3, 1.9, [.45, .32, .2], [.52, .38, .24]); mb.m(M.metal); for (const z of [-.9, .5]) mb.box(x + s * .1, y - 1.22, z, .94, 1.34, .12, RCOL.brass); }
    else if (kind === 3) { mb.m(M.cloth); for (let i = 0; i < 3; i++) mb.limb([x + s * (i === 2 ? .05 : .1), y - .9 + (i === 2 ? .75 : 0), -1.4], [x + s * (i === 2 ? .05 : .1), y - .9 + (i === 2 ? .75 : 0), 1.2], .42, .42, cols[1 + i % 3], 8, [0, 1, 0]); if (s > 0) { } }
    else if (kind === 4) { mb.m(M.plain); for (const z of [-.75, .35]) { mb.loft([{ c: [x + s * .1, y - 1.5, z], ru: .2, u: [1, 0, 0], v: [0, 0, 1] }, { c: [x + s * .1, y - 1.0, z], ru: .5, u: [1, 0, 0], v: [0, 0, 1] }, { c: [x + s * .1, y - .3, z], ru: .46, u: [1, 0, 0], v: [0, 0, 1] }, { c: [x + s * .1, y + .1, z], ru: .2, u: [1, 0, 0], v: [0, 0, 1] }, { c: [x + s * .1, y + .3, z], ru: .24, u: [1, 0, 0], v: [0, 0, 1] }], [.72, .45, .28], { n: 9 }); } }
    else { mb.m(M.cloth); for (const z of [-.8, .3]) mb.ell(x + s * .12, y - .55, z, .55, .85, .6, cols[3], 8, 5); }
  }
  if (kind !== 2) { mb.m(M.cloth); mb.ell(0, y + .55, -.2, .7, .4, 1.0, cols[kind === 3 ? 2 : 0], 8, 4); }
  mb.m(M.leather); for (const z of [-.9, .5]) mb.loft([{ c: [0, y - .9, z], ru: 1.22 * rb, rv: 1.3 }, { c: [0, y - .9, z + .08], ru: 1.22 * rb, rv: 1.3 }], LEATHER, { n: 12, ref: [0, 1, 0], open: 1 });
}

// ===================== DRESS: what each people wears =====================
// the realm's colour as wool takes it: the map's bright ink is too light for cloth, and under the sun its reds went pink. Madder and cochineal carry no blue
const dye = c => { const l = c[0] * .3 + c[1] * .59 + c[2] * .11, o = c.map(x => clamp((l + (x - l) * 1.06) * .78, 0, 1)); if (c[0] > c[1] * 1.5 && c[0] > c[2] * 2) { o[0] *= .9; o[1] *= .72; o[2] = Math.min(o[2], o[1]) * .95; } else if (c[0] > c[1] * 1.4 && c[2] > c[1] * 1.3) return mixc(o, [.34, .16, .2], .5); /* a purple goes to wine */ return o; };
function dressOf(cul, col, gen, v) {
  const dark = mixc(col, [.12, .1, .1], .45), o = { col, cul, gen, coat: 1, trim: gen ? RCOL.brass : shade(col, .6), cuff: gen ? RCOL.brass : shade(col, 1.2) };
  if (cul === 'ir' || cul === 'ku') { o.coat = 2; o.sash = [[.8, .68, .3], [.7, .25, .2], [.3, .45, .4]][v % 3]; o.sashCloth = 1; if (cul === 'ku') { o.hat = 'turban'; o.hatCol = [.86, .82, .74]; } }
  else if (cul === 'dg' || cul === 'nc') { o.col = v % 2 ? dark : mixc(col, [.2, .18, .17], .25); o.trim = gen ? RCOL.brass : [.7, .68, .62]; }
  else if (cul === 'ge') { o.col = v % 2 ? mixc(col, [.25, .1, .1], .4) : col; }
  else if (cul === 'st') { o.coat = 2; o.sash = [.6, .3, .2]; o.sashCloth = 1; o.breech = [.35, .28, .2]; }
  else if (cul === 'ru') { o.coat = 0; o.breech = [.9, .88, .84]; o.trim = [.7, .16, .14]; o.cuff = [.7, .16, .14]; o.sash = K_.white; }
  else if (cul === 'ot') { o.coat = 0; o.breech = v % 2 ? [.55, .18, .16] : [.25, .3, .5]; o.sash = [.8, .7, .3]; o.sashCloth = 1; }
  return o;
}
// a khan's levy wore what it had at home: undyed wool, indigo, madder, sheepskin of any colour. The realm's own colour stays in the sash of every man, and in the coat of two in five; the drilled foot of Russia alone is all of one cloth
const WOOL = [null, [.42, .33, .24], [.23, .28, .38], null, [.58, .5, .36]], FLEECE = [[.11, .09, .08], [.3, .2, .13], [.13, .11, .1], [.4, .37, .34], [.2, .15, .12]];
function levyDress(D, cul, col, v) {
  if (cul === 'ru') return D; const k = v % 5, w = WOOL[k], own = w || (k === 3 ? mixc(col, [.2, .17, .15], .5) : col); D.fur = FLEECE[k]; D.tall = [1, .72, 1.12, .84, .62][k]; D.hatTop = k % 2 ? shade(col, .8) : null;
  if (cul === 'dg' || cul === 'nc') { D.col = [mixc(col, [.2, .18, .17], .35), [.33, .28, .23], [.17, .16, .17], [.5, .47, .42], [.27, .29, .33]][k]; }
  else if (cul === 'ot') { D.breech = [[.55, .18, .16], [.25, .3, .5], [.42, .34, .24], [.24, .36, .3], [.5, .42, .3]][k]; if (w) D.col = w; }
  else D.col = own;
  D.trim = shade(col, .8); D.cuff = shade(D.col, 1.2); if (w || cul === 'dg' || cul === 'nc') { D.sash = col; D.sashCloth = 1; }
  if (cul === 'ku') D.hatCol = [[.86, .82, .74], [.36, .3, .28], [.62, .2, .18], [.8, .72, .56], [.26, .3, .4]][k];
  if (cul === 'az' && k === 4) { D.hat = 'turban'; D.hatCol = [.74, .68, .56]; }
  return D;
}
const HORSE_COATS = [[.36, .24, .15], [.2, .15, .12], [.5, .33, .18], [.3, .2, .14], [.62, .58, .52], [.44, .26, .14]];
// dress by period: 0 to 1785, 1 to 1796, 2 to 1804, 3 after; and the regular foot drilled by whoever holds Tabriz from 1807 (tools/authenticity.md)
const figYear = () => typeof G !== 'undefined' && G && G.year || 1748, figEra = () => { const y = figYear(); return y < 1786 ? 0 : y < 1797 ? 1 : y < 1805 ? 2 : 3; };
function figSarbaz(f) { if (figYear() < 1807 || FACTIONS[f][3] !== 'ir' && FACTIONS[f][3] !== 'az') return false; const P = W.P.find(P => P.key === 'Tabriz'); return !!P && G.prov[P.id].o === f; }
const figWhen = f => figEra() + (figSarbaz(f) ? 's' : '');
// one figure of an army, cached: role = lead_gen | lead_cav | lead_inf | bear | bear_cav | inf | cav | gun
const figKey = (f, role, v, lo) => 'fig|' + f + '|' + role + '|' + v + (lo ? '|lo' : '') + '|' + figWhen(f), figReady = (f, role, v, lo) => !!AR.geo[figKey(f, role, v, lo)];
function armyFig(f, role, v, lo) { // lo: the plainer figure used where a whole formation is drawn
  const key = figKey(f, role, v, lo); if (AR.geo[key]) return AR.geo[key];
  const mb = new MB(), col = dye(hex(FACTIONS[f][1]).map(x => x / 255)), cul = FACTIONS[f][3], seed = (f.charCodeAt(0) * 31 + f.charCodeAt(1) * 7 + v * 13 + role.length * 5) | 0;
  const lead = role.startsWith('lead') || role.startsWith('bear'); RG.q = lead ? 1 : lo ? .45 : .62; figSet(seed, role === 'lead_gen' ? { girth: 1.06, beard: 2, old: 0 } : null);
  const D = dressOf(cul, col, role === 'lead_gen' ? 1 : 0, v), era = figEra(); D.era = era; if (cul !== 'ru' && cul !== 'ir' && cul !== 'ot' && cul !== 'st' && era === 0) D.kit = { gazyr: 0, horn: 0, pouch: 1 };
  if (role === 'inf' || role === 'cav') levyDress(D, cul, col, role === 'cav' ? [0, 1, 3][v % 3] : v);
  if (role === 'inf' && figSarbaz(f)) { D.col = col; D.cuff = shade(col, 1.2); D.trim = shade(col, .6); D.cul = 'ir'; D.hat = 'kulah'; D.coat = 1; D.breech = [.82, .79, .72]; D.sashCloth = 0; D.sash = K_.white; D.kit = { horn: 0, sabre: 0, dagger: 0, pouch: 1 }; } // the sarbaz: one coat for all, buttoned down the breast, wide pale trousers
  const horse = (rich) => rigHorse(mb, { hc: rich ? [.9, .88, .84] : HORSE_COATS[(seed + v) % HORSE_COATS.length], mane: rich ? [.8, .78, .74] : null, tack: rich ? 2 : 1, gen: rich, cloth: rich ? [.7, .16, .14] : col, trim: rich ? RCOL.brass : shade(col, .6), sock: (seed + v) % 3 === 0, blaze: (seed + v) % 2 === 0 });
  if (role === 'lead_gen') { const h = horse(1); rigMan(mb, Object.assign(D, { pat: cul === 'ru' ? null : 'buta', pose: 'ride', arm: 'sabre', seat: h.seat, cloak: cul === 'ru' ? null : shade(col, .55), burka: cul === 'dg' || cul === 'nc' })); }
  else if (role === 'lead_cav') { const h = horse(0); rigMan(mb, Object.assign(D, { pose: 'ride', arm: 'sabre', seat: h.seat })); }
  else if (role === 'lead_inf') { rigMan(mb, Object.assign(D, { pose: 'up' })); mb.bone(RG.T.torso, [0, 6, 0]); rigSabre(mb, [1.5, 10.2, .75], [1.7, 12.0, 1.6], [1.4, 13.6, 1.5]); mb.bone(0); }
  else if (role === 'bear') rigMan(mb, Object.assign(D, { pose: 'flag' }));
  else if (role === 'bear_cav') { const h = horse(0); rigMan(mb, Object.assign(D, { pose: 'ride', arm: 'hold', seat: h.seat })); }
  else if (role === 'inf') rigMan(mb, Object.assign(D, { pose: v % 3 === 2 ? 'trail' : v % 3 === 1 ? 'slung' : 'musket' }));
  else if (role === 'cav') { const h = horse(0); rigMan(mb, Object.assign(D, { pose: 'ride', arm: cul === 'ru' || cul === 'ot' ? 'sabre' : v === 2 ? null : v % 2 ? 'lance' : 'gun', seat: h.seat, cloak: (cul === 'dg' || cul === 'nc') && v % 2 ? [.14, .13, .12] : null, burka: 1 })); }
  else if (role === 'drum' || role === 'zurna') { // the band beside the standard: the nağara slung at the waist, both sticks going; the zurna lifted to the lips
    const dr = role === 'drum'; rigMan(mb, Object.assign(D, { pose: dr ? 'drum' : 'pipe', kit: { none: 1 }, pat: cul === 'ru' ? null : 'stripe' })); mb.bone(RG.T.torso, [0, 6, 0]);
    if (dr) { mb.m(RG.M.plain); mb.loft([{ c: [-.75, 5.75, 1.3], ru: .72 }, { c: [.75, 5.75, 1.3], ru: .72 }], [.62, .2, .16], { n: 10, ref: [0, 1, 0] }); for (const x of [-.7, .7]) mb.loft([{ c: [x - .06, 5.75, 1.3], ru: .77 }, { c: [x + .06, 5.75, 1.3], ru: .77 }], [.86, .8, .66], { n: 10, ref: [0, 1, 0] }); mb.m(RG.M.leather); mb.limb([-.6, 6.3, 1.0], [.35, 8.25, .3], .05, .05, LEATHER, 4); }
    else { mb.m(RG.M.plain); mb.limb([0, 8.98, .66], [0, 8.2, 2.3], .06, .1, [.4, .24, .12], 6); mb.limb([0, 8.2, 2.3], [0, 7.95, 2.85], .1, .34, [.45, .28, .14], 8); }
    mb.bone(0); mb.m(0); }
  else if (role === 'gun') { // a field gun, its crew walking beside it
    mb.m(RG.M.plain); for (const s of [-1, 1]) rigWheel(mb, s * 1.6, 1.5, 0, 1.5, .2, 10, [.42, .3, .2]);
    mb.limb([-1.5, 1.5, 0], [1.5, 1.5, 0], .16, .16, RCOL.wood, 6, [0, 1, 0]); mb.limb([0, 1.5, -.3], [0, .3, -4.6], .3, .2, RCOL.wood, 6); mb.m(RG.M.metal); { // the barrel: a knob, the breech, reinforcing rings, a swelling at the mouth and the dark bore; trunnions rest on the cheeks of the carriage
      const B = t => [0, 2.02 + .125 * (t + 1.3), t], bz = [.5, .36, .15]; mb.loft([[-1.85, .06], [-1.78, .14], [-1.66, .14], [-1.58, .07], [-1.5, .3], [-1.42, .47], [-1.2, .47], [-1.18, .43], [-.2, .41], [-.18, .46], [-.04, .46], [-.02, .39], [1.1, .36], [1.12, .4], [1.24, .4], [1.26, .34], [2.7, .28], [2.95, .31], [3.12, .38], [3.2, .36]].map(q => ({ c: B(q[0]), ru: q[1] })), bz, { n: 16 }); mb.loft([{ c: B(3.19), ru: .2 }, { c: B(3.225), ru: .19 }], [.03, .025, .02], { n: 12 }); mb.limb([-.62, 2.12, -.1], [.62, 2.12, -.1], .12, .12, bz, 8, [0, 1, 0]); mb.m(RG.M.plain); for (const s of [-1, 1]) mb.loft([{ c: [s * .5, 1.75, .7], ru: .09, rv: .3, u: [1, 0, 0], v: [0, 1, 0] }, { c: [s * .5, 1.75, -.4], ru: .09, rv: .36, u: [1, 0, 0], v: [0, 1, 0] }, { c: [s * .42, 1.3, -2], ru: .09, rv: .26, u: [1, 0, 0], v: [0, 1, 0] }, { c: [s * .2, .45, -4.4], ru: .09, rv: .2, u: [1, 0, 0], v: [0, 1, 0] }], [.42, .3, .2], { n: 8 }); }
    for (const s of [-1, 1]) { mb.at(s * 3.2, 0, -1.2 + s * .8, 0, .92); mb.fph = s * 1.1; figSet(seed + s * 3 + 9); rigMan(mb, Object.assign(dressOf(cul, col, 0, v + (s > 0 ? 1 : 0)), { pose: 'walk', kit: { horn: 0 } })); } mb.at(0, 0, 0); mb.fph = 0;
  }
  RG.q = 1; const g = mb.geo(); g.userData.tris = mb.p.length / 9; return AR.geo[key] = g;
}
// where everybody stands: leader in front, the standard at his side, ranks behind
// how many figures stand for an army: a handful seen from afar, a whole formation seen from near (lv 0..3)
function armyLayout(a, lv) { lv = lv || 0;
  let inf = 0, cav = 0, art = 0; for (const u of a.units) { const c = UNITS[u.t].c; if (c === 'cav') cav++; else if (c === 'art') art++; else inf++; }
  const n = a.units.length, mounted = cav * 2 > n, light = GFX.q === 0, cap = light ? .5 : 1;
  const ni = Math.min((light ? [6, 12, 24, 40] : [12, 30, 72, 140])[lv], Math.round(Math.max(inf ? 2 : 0, inf * [.8, 2.2, 5, 9][lv]) * cap)), nc = Math.min((light ? [3, 6, 10, 16] : [6, 14, 30, 48])[lv], Math.round(Math.max(cav ? 1 : 0, cav * [.6, 1.5, 3, 5][lv]) * cap)), ng = art ? Math.min(art, [1, 1, 2, 4][lv]) : 0;
  const cols = lv === 0 ? 4 : clamp(Math.ceil(Math.sqrt(ni * 2.2)), 4, 18), wing = lv === 0 ? 1 : lv === 1 ? 2 : 3, half = ni ? (Math.min(cols, ni) - 1) / 2 * 3.3 + 2 : 0, hw = half + (nc ? 4.5 + (wing - 1) * 3.8 + 2 : 2), rows = Math.ceil(ni / cols);
  return { lead: a.gen ? 'lead_gen' : mounted ? 'lead_cav' : 'lead_inf', bear: mounted ? 'bear_cav' : 'bear', ni, nc, ng, cols, wing, half, hw, rows, lv, key: (a.gen ? 'g' : mounted ? 'c' : 'i') + ni + '.' + nc + '.' + ng + '.' + lv };
}

// ===================== WOMEN, CAMELS, SMALL BEASTS, AND THE PEOPLE OF THE ROADS =====================
// o: { col, scarf, carry: jug | tray | child | none, chador, girl }
function rigWoman(mb, o) {
  const T = RG.T, M = RG.M, col = o.col, c2 = shade(col, .84), sc = o.scarf || K_.white, S = FIG.skin, gi = FIG.girth, W = [0, 6.0, 0];
  if (o.chador) { // one great cloth from the crown to the ground, held together under the chin
    const ax = { u: [1, 0, 0], v: [0, 0, 1] }, face = th => Math.sin(th) > .5 ? .7 : 1; mb.bone(T.torso, W, [0, 8.5, 0]); rigHead(mb, 8.67, { cul: 'az', fem: 1 });
    mb.bone(T.skirt, [0, 9.6, 0], null, 0, [9.4, 1.4]).m(M.cloth); mb.loft([[10.15, -.05, .08, .1], [10.09, -.04, .35, .42], [9.94, -.02, .52, .6], [9.74, -.01, .57, .635], [9.69, -.02, .58, .63], [9.63, -.02, .59, .61, 1], [9.3, -.06, .63, .6, 1], [8.95, -.08, .68, .62, 1], [8.68, -.02, .74, .62], [8.35, 0, .98, .66], [7.9, 0, 1.16, .76], [6.2, -.02, 1.2, .84], [4.2, -.06, 1.26, .94], [2.2, -.12, 1.34, 1.06], [.2, -.16, 1.44, 1.18]].map(r => { const t = clamp((8.2 - r[0]) / 8, 0, 1); return Object.assign({ c: [0, r[0], r[1]], ru: r[2], rv: r[3], f: r[4] ? face : th => 1 + .07 * t * Math.cos(th * 7) }, ax); }), sc, { n: 20 });
    mb.bone(0); return; }
  // the dress: its hem sweeps the ground and swings
  mb.bone(T.skirt, [0, 6.0, 0], null, 0, [5.8, 1.3]).m(o.pat ? M[o.pat] : M.cloth); const rs = []; for (let i = 0; i <= 6; i++) { const t = i / 6; rs.push({ c: [0, 6.0 - 5.85 * t, 0], ru: (.8 + .62 * t) * gi, rv: .6 + .68 * t, u: [1, 0, 0], v: [0, 0, 1], f: th => 1 + .06 * t * Math.cos(th * 8) }); } mb.loft(rs, col, { n: 16, open: 1 }); const r = rs[6]; mb.loft([{ c: [0, .5, 0], ru: r.ru * 1.01, rv: r.rv * 1.01, u: r.u, v: r.v, f: r.f }, { c: [0, .15, 0], ru: r.ru * 1.02, rv: r.rv * 1.02, u: r.u, v: r.v, f: r.f }], o.hem || RCOL.brass, { n: 16, open: 1 });
  mb.bone(T.torso, W, [0, 6.0, 0], 12 + 16 * (o.girl ? 1 : Math.floor(FIG.jaw * 971) % 3)).m(M.coatf);
  mb.loft([{ c: [0, 5.5, 0], ru: .62 * gi, rv: .46 * gi }, { c: [0, 6.0, 0], ru: .68 * gi, rv: .52 * gi }, { c: [0, 7.0, .1], ru: .86, rv: .66 }, { c: [0, 7.7, .03], ru: .92, rv: .56 }, { c: [0, 8.0, 0], ru: .93, rv: .5 }, { c: [0, 8.2, 0], ru: .78, rv: .44 }, { c: [0, 8.36, 0], ru: .52, rv: .37 }, { c: [0, 8.48, 0], ru: .3, rv: .3 }], c2, { n: 16 }); mb.bone(T.torso, W).m(M.cloth);
  mb.loft([{ c: [0, 5.78, 0], ru: .85 * gi, rv: Math.max(.66, .6 * gi) }, { c: [0, 6.02, 0], ru: .83 * gi, rv: Math.max(.64, .58 * gi) }, { c: [0, 6.2, 0], ru: .7 * gi, rv: .55 * gi }], o.sash || RCOL.brass, { n: 12, open: 1 });
  const jug = o.carry === 'jug', tray = o.carry === 'tray', child = o.carry === 'child', SL = [-1.0, 8.0, 0], SR = [1.0, 8.0, 0];
  if (jug) { rigArm(mb, 1, SR, [1.5, 8.7, .2], [1.15, 9.6, .35], c2, {}); rigArm(mb, -1, SL, [-1.2, 6.6, -.1], [-1.25, 5.3, .2], c2, { swing: 1, ph: Math.PI }); }
  else if (tray) { rigArm(mb, 1, SR, [1.5, 9.0, .1], [.95, 10.3, .15], c2, {}); rigArm(mb, -1, SL, [-1.5, 9.0, .1], [-.95, 10.3, .15], c2, {}); }
  else if (child) { rigArm(mb, -1, SL, [-1.3, 6.9, .4], [-.5, 6.6, .95], c2, {}); rigArm(mb, 1, SR, [1.2, 6.6, -.1], [1.25, 5.3, .2], c2, { swing: 1, ph: 0 }); }
  else for (const s of [-1, 1]) rigArm(mb, s, s < 0 ? SL : SR, [s * 1.2, 6.6, -.1], [s * 1.25, 5.3, .2], c2, { swing: 1, ph: s < 0 ? Math.PI : 0 });
  mb.bone(T.torso, W, [0, 8.5, 0]); rigHead(mb, 8.67, { cul: 'az', fem: 1 }); if (RG.q >= .7) for (const q of [-1, 1]) { mb.m(M.metal); mb.ell(q * .47, 9.12, .1, .045, .1, .045, RCOL.brass, 4, 3); }
  mb.m(M.metal); for (let i = -2; i <= 2; i++) mb.box(i * .15, 8.3 - (2 - Math.abs(i)) * .09, .42 + (2 - Math.abs(i)) * .06, .08, .08, .04, RCOL.brass); // a string of coins at the throat
  mb.m(M.fur); mb.ell(0, 9.84, .3, .4, .15, .24, FIG.old ? [.8, .78, .74] : K_.dark, 7, 3);
  // kəlağayı: over the head and down the back
  mb.m(M.cloth); { const ax = { u: [1, 0, 0], v: [0, 0, 1] }, face = th => Math.sin(th) > .42 ? .72 : 1; // the kerchief lies over the crown, its edge above the brow, and falls behind the cheeks
    mb.loft([{ c: [0, 10.13, -.05], ru: .08, rv: .1 }, { c: [0, 10.08, -.04], ru: .33, rv: .4 }, { c: [0, 9.93, -.02], ru: .49, rv: .585 }, { c: [0, 9.76, -.01], ru: .545, rv: .625 }, { c: [0, 9.71, -.01], ru: .55, rv: .622 }, { c: [0, 9.66, -.02], ru: .55, rv: .6, f: face }, { c: [0, 9.35, -.08], ru: .555, rv: .57, f: face }, { c: [0, 9.0, -.16], ru: .53, rv: .48, f: face }].map(r => Object.assign(r, ax)), sc, { n: 20 }); }
  mb.bone(T.cloak, [0, 9.0, -.2], null, 0, [4.2, 1.0]); { const V = [[9.1, -.22, .5, .4], [8.75, -.3, .68, .38], [8.3, -.4, .9, .34], [7.7, -.5, .98, .3], [7.0, -.56, 1.0, .27], [6.3, -.6, .98, .25], [5.6, -.64, .95, .24], [5.0, -.66, .93, .24], [4.92, -.66, .9, .2]]; mb.loft(V.map(([y, z, ru, rv]) => { const t = clamp((9 - y) / 4, 0, 1); return { c: [0, y, z], ru, rv, u: [1, 0, 0], v: [0, 0, 1], f: th => (1 - .75 * sstep(-.1, .5, Math.sin(th))) * (1 + .17 * t * Math.cos(th * 8 + .7) + .05 * t * Math.cos(th * 3)) }; }), sc, { n: 26 }); } // the end of the kerchief falls in folds
  mb.bone(T.torso, W);
  if (jug) { mb.m(M.plain); const jc = [.72, .45, .28]; mb.loft([[9.33, .24], [9.38, .3], [9.55, .47], [9.8, .61], [10.08, .66], [10.35, .6], [10.58, .43], [10.76, .25], [10.95, .2], [11.15, .23], [11.26, .3], [11.3, .28]].map(q => ({ c: [1.3, q[0], -.05], ru: q[1], u: [1, 0, 0], v: [0, 0, 1] })), jc, { n: 16 }); mb.limb([1.55, 10.9, -.05], [1.85, 10.3, -.05], .05, .05, jc, 4); }
  if (tray) { mb.m(M.metal); mb.loft([{ c: [0, 10.42, .1], ru: 1.4, u: [1, 0, 0], v: [0, 0, 1] }, { c: [0, 10.52, .1], ru: 1.5, u: [1, 0, 0], v: [0, 0, 1] }], [.75, .6, .25], { n: 14 }); mb.m(M.plain); for (let i = 0; i < 7; i++) { const c = i < 6 ? [Math.cos(i * 1.05) * .78, 10.76, .1 + Math.sin(i * 1.05) * .78] : [0, 10.98, .1], r = i % 3 === 1 ? .34 : .29, fc = [[.85, .52, .16], [.62, .13, .12], [.74, .7, .3]][i % 3]; mb.loft([-1, -.7, -.2, .35, .75, 1].map(v => ({ c: [c[0], c[1] + v * r * .9, c[2]], ru: r * Math.max(.12, Math.sqrt(1 - v * v)), u: [1, 0, 0], v: [0, 0, 1] })), fc, { n: 11 }); mb.box(c[0], c[1] + r * .85, c[2], .05, .1, .05, [.25, .17, .08]); } } // pomegranates, quinces and pears
  if (child) { // a swaddled child: a small head of the same make as the grown ones, in a hood
    mb.m(M.cloth); const sw = [.86, .82, .72]; mb.ell(-.72, 6.85, .95, .4, .72, .38, sw, 10, 6); for (let i = 0; i < 3; i++) mb.loft([{ c: [-.72, 6.5 + i * .3, .95], ru: .4 - .03 * Math.abs(i - 1), rv: .385 - .03 * Math.abs(i - 1), u: [1, 0, 0], v: [0, 0, 1] }, { c: [-.72, 6.58 + i * .3, .95], ru: .41 - .03 * Math.abs(i - 1), rv: .395 - .03 * Math.abs(i - 1), u: [1, 0, 0], v: [0, 0, 1] }], K_.cloth1, { n: 10, open: 1 });
    const F0 = FIG, sv = [mb.ox, mb.oy, mb.oz, mb.ang || 0, mb.k], q = mb.X([-.72, 7.42, .95]), k2 = mb.k * .46; mb.at(q[0], q[1] - 8.67 * k2, q[2], sv[3], k2); FIG = Object.assign({}, F0, { boy: 1, old: 0, hair: K_.dark, jaw: .95, nose: .7, brow: .8 }); mb.bone(T.torso, W, [0, 8.5, 0]); rigHead(mb, 8.67, { cul: 'az' }); FIG = F0;
    mb.m(M.cloth); const face = th => Math.sin(th) > .42 ? .7 : 1, ax = { u: [1, 0, 0], v: [0, 0, 1] }; mb.loft([[10.14, -.05, .08, .1], [10.06, -.04, .36, .43], [9.88, -.02, .53, .61], [9.72, -.01, .56, .63], [9.66, -.02, .57, .6, 1], [9.2, -.08, .6, .56, 1], [8.75, -.12, .55, .45, 1]].map(r => Object.assign({ c: [0, r[0], r[1]], ru: r[2], rv: r[3], f: r[4] ? face : null }, ax)), sw, { n: 14 }); mb.at(sv[0], sv[1], sv[2], sv[3], sv[4]); mb.bone(T.torso, W); }
  mb.bone(0); mb.m(0);
}
// a wheel standing across the x axis: a rim with an iron tyre, felloes, tapering spokes, a turned hub
function rigWheel(mb, x, y, z, r, th, sp, wd) {
  const N = RG.q < .75 ? 14 : 22, r1 = r * .86, rt = r, P = (o, rr, a) => [x + o, y + Math.cos(a) * rr, z + Math.sin(a) * rr], q4 = (A, B, C, D, nA, nB, c) => { const ux = B[0] - A[0], uy = B[1] - A[1], uz = B[2] - A[2], vx = C[0] - A[0], vy = C[1] - A[1], vz = C[2] - A[2], d = (uy * vz - uz * vy) * nA[0] + (uz * vx - ux * vz) * nA[1] + (ux * vy - uy * vx) * nA[2]; if (d > 0) { mb.tri3(A, B, C, nA, nB, nB, c); mb.tri3(A, C, D, nA, nB, nA, c); } else { mb.tri3(A, C, B, nA, nB, nB, c); mb.tri3(A, D, C, nA, nA, nB, c); } }, M = RG.M;
  for (let i = 0; i < N; i++) { const a = i / N * 6.2832, b = (i + 1) / N * 6.2832, na = [0, Math.cos(a), Math.sin(a)], nb = [0, Math.cos(b), Math.sin(b)], ia = na.map(v => -v), ib = nb.map(v => -v), c = i % Math.round(N / sp) === 0 ? shade(wd, .82) : wd, h = th / 2;
    mb.m(M.metal); q4(P(-h, rt, a), P(-h, rt, b), P(h, rt, b), P(h, rt, a), na, nb, [.3, .28, .27]); mb.m(M.plain); q4(P(-h, r1, a), P(-h, r1, b), P(h, r1, b), P(h, r1, a), ia, ib, shade(wd, .75)); for (const s of [-1, 1]) { const n = [s, 0, 0]; q4(P(s * h, r1, a), P(s * h, r1, b), P(s * h, rt, b), P(s * h, rt, a), n, n, c); } }
  mb.m(M.plain); for (let i = 0; i < sp; i++) { const a = (i + .5) / sp * 6.2832; mb.limb(P(0, r * .12, a), P(0, r * .88, a), r * .055, r * .04, shade(wd, 1.08), 6); }
  mb.loft([{ c: [x - th * 1.1, y, z], ru: r * .07 }, { c: [x - th, y, z], ru: r * .11 }, { c: [x - th * .4, y, z], ru: r * .16 }, { c: [x + th * .4, y, z], ru: r * .16 }, { c: [x + th, y, z], ru: r * .11 }, { c: [x + th * 1.1, y, z], ru: r * .07 }], shade(wd, .9), { n: 10, ref: [0, 1, 0] });
}
// a civilian man: rigMan plus what he carries
function rigCiv(mb, o) {
  const T = RG.T, M = RG.M, c = o.carry, W = [0, 6, 0], pose = c === 'staff' || c === 'kashkul' ? 'staff' : c === 'yoke' || c === 'bundle' ? 'carry' : c === 'mattock' || c === 'sack' ? 'staff' : o.pose || 'walk';
  rigMan(mb, Object.assign({ cul: 'az', kit: { none: 1 }, coat: o.coat ? 2 : 1, sash: o.sash || [.5, .3, .2], sashCloth: 1, shoe: o.pat || o.hat === 'turban' ? 'yellow' : 'rag' }, o, { pose: c === 'mattock' || c === 'sack' ? 'flag' : pose }));
  mb.bone(T.torso, W);
  if (c === 'yoke') { mb.m(M.plain); mb.limb([-2.6, 8.35, .1], [2.6, 8.35, .1], .09, .09, RCOL.wood, 5, [0, 1, 0]); for (const s of [-1, 1]) { mb.limb([s * 2.5, 8.3, .1], [s * 2.5, 5.2, .1], .025, .025, K_.dark, 3); mb.loft([{ c: [s * 2.5, 4.0, .1], ru: .4, u: [1, 0, 0], v: [0, 0, 1] }, { c: [s * 2.5, 5.2, .1], ru: .52, u: [1, 0, 0], v: [0, 0, 1] }], [.45, .32, .2], { n: 8 }); } }
  else if (c === 'bundle') { mb.m(M.cloth); mb.ell(0, 7.4, -1.15, 1.3, 1.2, .9, [.66, .58, .42], 9, 5); mb.m(M.leather); for (const s of [-1, 1]) mb.limb([s * .8, 8.2, .5], [s * .7, 6.6, -.6], .05, .05, RCOL.wood, 4); }
  else if (c === 'kashkul') { mb.m(M.plain); mb.ell(-1.35, 4.9, .3, .4, .28, .55, [.3, .2, .14], 7, 4); mb.m(M.metal); mb.tri([1.5, 10.6, 1.05], [1.5, 9.9, .4], [1.5, 11.1, .4], RCOL.steel); mb.tri([1.5, 11.1, .4], [1.5, 9.9, .4], [1.5, 10.6, 1.05], RCOL.steel); }
  else if (c === 'mattock') { mb.m(M.plain); mb.limb([1.5, 6.0, 1.3], [1.3, 10.6, -1.0], .08, .07, RCOL.wood, 5); mb.m(M.metal); mb.box(1.3, 10.3, -1.3, .1, .8, .5, [.3, .3, .32]); }
  else if (c === 'sack') { mb.m(M.cloth); { // a full sack lying over the shoulder: it sags before and behind, its neck is tied with cord
    const sc = [.7, .62, .46], q = (z, y, ru, rv, k) => ({ c: [1.02, y, z], ru, rv, f: th => 1 + (k || 0) * Math.cos(th * 5 + z * 3) }); mb.loft([q(-1.75, 8.35, .18, .16), q(-1.62, 8.4, .55, .48, .03), q(-1.25, 8.6, .74, .64, .03), q(-.6, 8.86, .76, .6, .02), q(.05, 8.92, .72, .54, .02), q(.6, 8.78, .62, .5, .04), q(.95, 8.58, .4, .36, .08), q(1.12, 8.48, .16, .15), q(1.2, 8.44, .16, .15), q(1.42, 8.36, .32, .24, .16)], sc, { n: 14, ref: [0, 1, 0] }); mb.loft([q(1.11, 8.49, .185, .175), q(1.21, 8.44, .185, .175)], [.4, .3, .18], { n: 8, ref: [0, 1, 0] }); } }
  else if (c === 'book') { mb.m(M.leather); mb.box(-1.25, 5.0, .45, .16, .8, .6, [.45, .14, .14]); }
  else if (c === 'whip') { mb.m(M.leather); mb.limb([1.34, 5.2, .25], [1.5, 7.2, 1.0], .04, .035, RCOL.wood, 4); mb.limb([1.5, 7.2, 1.0], [1.9, 5.6, 2.0], .02, .015, K_.dark, 3); }
  if (o.shield) { mb.m(M.metal); mb.loft([{ c: [-1.5, 6.4, .5], ru: 1.2, u: [0, 1, 0], v: [0, 0, 1] }, { c: [-1.72, 6.4, .5], ru: .9, u: [0, 1, 0], v: [0, 0, 1] }, { c: [-1.8, 6.4, .5], ru: .2, u: [0, 1, 0], v: [0, 0, 1] }], [.3, .3, .34], { n: 12 }); }
  mb.bone(0); mb.m(0);
}
// the camel: tall, slow, pacing — both legs of a side together
function rigCamel(mb, o) {
  const T = RG.T, M = RG.M, tan = o.hc || [.74, .6, .4], dk = shade(tan, .8), by = 8.6;
  mb.bone(T.body, null).m(M.coat);
  mb.loft([{ c: [0, by + .3, -3.3], ru: .35, rv: .5 }, { c: [0, by + .2, -2.8], ru: 1.15, rv: 1.4 }, { c: [0, by + .05, -1.6], ru: 1.4, rv: 1.7 }, { c: [0, by, -.2], ru: 1.45, rv: 1.75 }, { c: [0, by + .1, 1.2], ru: 1.4, rv: 1.7 }, { c: [0, by + .3, 2.4], ru: 1.1, rv: 1.45 }, { c: [0, by + .5, 3.1], ru: .5, rv: .8 }], tan, { n: 14, ref: [0, 1, 0] });
  mb.m(M.fur); mb.loft([[.9, 1.2, 2.1, -.25], [1.5, 1.12, 1.75, -.25], [2.05, .92, 1.3, -.22], [2.5, .68, .92, -.18], [2.85, .4, .54, -.14], [3.02, .12, .16, -.12]].map(r => ({ c: [0, by + r[0], r[3]], ru: r[1], rv: r[2], u: [1, 0, 0], v: [0, 0, 1], f: th => 1 + .03 * Math.cos(th * 5 + r[0] * 3) })), shade(tan, .9), { n: 16 });
  for (const [s, f, ph] of [[-1, 1, 0], [-1, -1, .5], [1, 1, Math.PI], [1, -1, Math.PI + .5]]) {
    const front = f > 0, J = front ? [s * .7, by - .7, 2.3] : [s * .75, by - .4, -2.4], K = front ? [s * .66, 4.3, 2.4] : [s * .7, 4.6, -2.9], A = front ? [s * .66, .9, 2.35] : [s * .7, .95, -2.6];
    mb.bone(T.hleg, J, null, ph).m(M.coat); const i0 = mb.p.length; mb.loft([{ c: [J[0] * .5, J[1] + 2.1, J[2] + (front ? -.3 : .4)], ru: .12, rv: .25 }, { c: [J[0] * .85, J[1] + 1.35, J[2] + (front ? -.15 : .3)], ru: .5, rv: front ? .72 : 1.0 }, { c: [J[0] * .98, J[1] + .6, J[2] + (front ? -.05 : .12)], ru: .7, rv: front ? .95 : 1.28 }, { c: [J[0], J[1] - .1, J[2]], ru: .72, rv: front ? .98 : 1.25 }, { c: [K[0], K[1] + 1.4, K[2] + (front ? 0 : .2)], ru: .58, rv: .76 }, { c: [K[0], K[1] + .3, K[2]], ru: .42, rv: .48 }], tan, { n: 12, ref: [0, 0, 1] }); rigBlend(mb, i0, (x, y) => x * s > 0 ? sstep(J[1] - .5, J[1] + 1.0, y) : 0, (x, y, z) => [x / 2, (y - by) / 3, z > 2 ? (z - 2) * .4 : z < -2 ? (z + 2) * .35 : 0]);
    mb.bone(T.hshin, J, K, ph); mb.ell(K[0], K[1], K[2], .44, .56, .5, shade(tan, .88), 10, 6); mb.loft([{ c: [K[0], K[1] - .25, K[2]], ru: .34, rv: .4 }, { c: [K[0] * .8 + A[0] * .2, K[1] * .78 + A[1] * .22, K[2] * .78 + A[2] * .22], ru: .25, rv: .32 }, { c: [K[0] * .5 + A[0] * .5, (K[1] + A[1]) / 2, (K[2] + A[2]) / 2], ru: .21, rv: .285 }, { c: [A[0], A[1] + .55, A[2]], ru: .215, rv: .29 }, { c: A, ru: .3, rv: .36 }, { c: [A[0], .45, A[2] + .08], ru: .33, rv: .4 }], shade(tan, .88), { n: 10, ref: [0, 0, 1] });
    mb.m(M.plain); mb.loft([{ c: [A[0], .56, A[2] + .07], ru: .34, rv: .4, u: [1, 0, 0], v: [0, 0, 1] }, { c: [A[0], 0, A[2] + .22], ru: .44, rv: .54, u: [1, 0, 0], v: [0, 0, 1] }], [.34, .27, .2], { n: 8 });
  }
  mb.bone(T.neck, [0, by + .2, 2.9]).m(M.coat);
  const pts = [[by + .1, 1.9, .95, 1.3], [by - .15, 2.9, .92, 1.2], [by - .5, 3.9, .7, .9], [by + .6, 4.7, .56, .7], [by + 2.4, 5.0, .46, .56], [by + 4.0, 5.1, .4, .48], [by + 4.9, 5.4, .36, .42]];
  mb.loft(pts.map(p => ({ c: [0, p[0], p[1]], ru: p[3], rv: p[2] * .92 })), tan, { n: 14, ref: [1, 0, 0] }); // ref x: ru is the depth, rv the width
  const hy = by + 5.0;
  { const pl = [0, hy + .2, 5.1], G = (d, r) => Math.exp(-d * d / (r * r)); mb.bone(T.neck, [0, by + .2, 2.9], pl, 3 + (o.pack != null ? 8 + 16 : 8)).m(M.hface); mb.loft([[-.2, .2, .2, 0], [-.04, .32, .38, 0], [.25, .4, .47, .01], [.5, .42, .48, 0], [.75, .39, .46, -.01], [1.0, .33, .4, -.03], [1.3, .28, .34, -.05], [1.6, .26, .31, -.06], [1.9, .285, .315, -.07], [2.12, .28, .285, -.09], [2.26, .2, .2, -.11], [2.33, .09, .1, -.12]].map(q => { const [t, ru, rv, off] = q; return { c: [0, pl[1] - .27 * t + .963 * off, pl[2] + .963 * t + .27 * off], ru, rv, u: [1, 0, 0], v: [0, .963, .27], f: th => { const n = Math.sin(th); return 1 + .12 * G(t - .5, .16) * G(n - .42, .28) - .08 * G(t - 1.15, .35) * G(n - .2, .35) + .1 * G(t - 2.05, .14) * G(n - .35, .3); } }; }), tan, { n: 20 }); mb.bone(T.neck, [0, by + .2, 2.9]).m(M.coat); }
  for (const s of [-1, 1]) mb.loft([{ c: [s * .3, hy + .42, 5.25], ru: .11, rv: .08 }, { c: [s * .42, hy + .66, 5.18], ru: .1, rv: .06 }, { c: [s * .46, hy + .84, 5.14], ru: .02, rv: .02 }], dk, { n: 6, ref: [0, 0, 1] });
  mb.m(M.fur); mb.loft([{ c: [0, by - .6, 3.6], ru: .3, rv: .5 }, { c: [0, by - 1.0, 4.2], ru: .26, rv: .7 }, { c: [0, by + .2, 4.9], ru: .2, rv: .4 }], shade(tan, .86), { n: 6, ref: [1, 0, 0] }); mb.ell(0, hy + .6, 5.55, .3, .22, .34, shade(tan, .86), 6, 3);
  mb.m(M.metal); mb.ell(0, by + 2.0, 5.45, .2, .26, .2, RCOL.brass, 6, 3);
  mb.bone(T.tail, [0, by + .4, -3.25]).m(M.fur); mb.limb([0, by + .4, -3.25], [0, by - 2.0, -3.7], .12, .06, dk, 5); mb.ell(0, by - 2.3, -3.72, .14, .4, .14, dk, 5, 3);
  mb.bone(T.body, null);
  if (o.pack != null) { // a pack saddle over the hump, the load slung on both sides
    const cc = o.cloth || K_.cloth1; mb.m(M.rug); mb.loft([{ c: [0, by + 1.0, -2.0], ru: 1.5, rv: .9 }, { c: [0, by + 1.6, -.2], ru: 1.6, rv: 1.6 }, { c: [0, by + 1.0, 1.7], ru: 1.5, rv: .9 }], cc, { n: 12, ref: [0, 1, 0] });
    mb.loft([{ c: [0, by + 1.55, -.9], ru: 1.63, rv: 1.62 }, { c: [0, by + 1.6, -.7], ru: 1.63, rv: 1.62 }], RCOL.brass, { n: 12, ref: [0, 1, 0], open: 1 }); mb.loft([{ c: [0, by + 1.6, .3], ru: 1.63, rv: 1.62 }, { c: [0, by + 1.55, .5], ru: 1.63, rv: 1.62 }], RCOL.brass, { n: 12, ref: [0, 1, 0], open: 1 });
    for (const s of [-1, 1]) { const x = s * 1.9;
      if (o.pack === 1) { mb.m(M.plain); mb.box(x, by - .9, -.2, 1.0, 1.7, 2.6, [.5, .36, .24], [.56, .42, .28]); mb.m(M.metal); for (const z of [-1.1, .7]) mb.box(x, by - .92, z, 1.04, 1.74, .14, RCOL.brass); }
      else if (o.pack === 2) { mb.m(M.cloth); for (let i = 0; i < 3; i++) mb.limb([x + s * (i === 2 ? -.1 : .05), by - .4 + (i === 2 ? .95 : 0) - (i === 1 ? .95 : 0), -1.9], [x + s * (i === 2 ? -.1 : .05), by - .4 + (i === 2 ? .95 : 0) - (i === 1 ? .95 : 0), 1.6], .5, .5, [K_.cloth1, [.2, .3, .5], K_.cloth3][i], 8, [0, 1, 0]); }
      else if (o.pack === 3) { mb.m(M.plain); for (const z of [-1.1, .7]) { mb.m(M.plain); mb.loft([[-1.75, .2], [-1.68, .32], [-1.35, .56], [-.95, .7], [-.5, .72], [-.1, .62], [.2, .42], [.4, .27], [.62, .24], [.8, .32], [.84, .29]].map(q => ({ c: [x, by + q[0], z], ru: q[1], u: [1, 0, 0], v: [0, 0, 1] })), [.72, .45, .28], { n: 14 }); mb.m(M.leather); for (const [y, r] of [[-1.2, .65], [-.45, .735]]) mb.loft([-.04, .04].map(d => ({ c: [x, by + y + d, z], ru: r, u: [1, 0, 0], v: [0, 0, 1] })), [.5, .4, .26], { n: 14, open: 1 }); for (let k = 0; k < 4; k++) { const a = k * 1.5708 + .78; let p = null; for (const [y, r] of [[-1.7, .3], [-1.2, .64], [-.45, .74], [.2, .44], [.6, .26]]) { const w = [x + Math.cos(a) * r, by + y, z + Math.sin(a) * r]; if (p) mb.limb(p, w, .035, .035, [.5, .4, .26], 4); p = w; } } } }
      else { mb.m(M.cloth); mb.loft([{ c: [x - s * .3, by + 1.0, -1.7], ru: .4, rv: .6 }, { c: [x, by - .2, -1.3], ru: .8, rv: 1.25 }, { c: [x, by - .3, 1.0], ru: .8, rv: 1.25 }, { c: [x - s * .3, by + 1.0, 1.4], ru: .4, rv: .6 }], [[.76, .66, .46], [.62, .5, .34]][o.pack ? 1 : 0], { n: 9, ref: [0, 1, 0] }); mb.m(M.leather); for (const z of [-.8, .5]) mb.loft([{ c: [x, by - .25, z], ru: .84, rv: 1.3 }, { c: [x, by - .25, z + .1], ru: .84, rv: 1.3 }], LEATHER, { n: 8, ref: [0, 1, 0], open: 1 }); } }
    mb.m(M.cloth); mb.limb([-.9, by + 3.15, -.2], [.9, by + 3.15, -.2], .42, .42, [.5, .42, .3], 8, [0, 1, 0]);
  }
  mb.bone(0); mb.m(0);
}
// sheep and dogs
function rigBeast(mb, kind, col) {
  const T = RG.T, M = RG.M, sheep = kind === 'sheep', V = { u: [1, 0, 0], v: [0, 1, 0] }, near = RG.q >= .7;
  if (sheep) { // the fat-tailed sheep of the Karabakh pastures: a deep curled fleece, a bare narrow face, hanging ears, thin legs
    const c = col || [.92, .9, .86], pale = c[0] > .6, face = pale ? [.3, .25, .21] : shade(c, .5), leg = pale ? [.42, .36, .3] : shade(c, .55), by = 2.45, curl = k => th => 1 + .035 * Math.cos(th * 6 + k * 2.1) + .03 * Math.cos(th * 9 - k * 1.3);
    mb.bone(T.body, null).m(M.fur); mb.loft([[-1.95, 2.55, .3, .34], [-1.8, 2.5, .72, .74], [-1.35, 2.45, .98, .98], [-.7, 2.4, 1.06, 1.04], [0, 2.38, 1.08, 1.06], [.7, 2.42, 1.04, 1.04], [1.25, 2.5, .92, .98], [1.65, 2.62, .7, .8], [1.9, 2.72, .36, .42]].map((q, i) => Object.assign({ c: [0, q[1], q[0]], ru: q[2], rv: q[3], f: curl(i) }, V)), c, { n: 16 });
    for (const [s, f, ph] of [[-1, 1, 0], [1, -1, .3], [1, 1, Math.PI], [-1, -1, Math.PI + .3]]) { const J = [s * .56, 1.95, f * 1.12], K = [s * .54, 1.05, f > 0 ? 1.16 : -1.42], A = [s * .54, .2, f > 0 ? 1.14 : -1.24];
      mb.bone(T.hleg, J, null, ph).m(M.fur); mb.loft([{ c: [J[0] * .8, 2.35, J[2]], ru: .3, rv: .42 }, { c: J, ru: .36, rv: f > 0 ? .42 : .56 }, { c: [J[0], 1.5, (J[2] + K[2]) / 2], ru: .24, rv: f > 0 ? .27 : .36 }, { c: [K[0], K[1] + .12, K[2]], ru: .15, rv: .18 }], shade(c, .94), { n: 9 }); mb.m(M.coat);
      mb.bone(T.hshin, J, K, ph); mb.loft([{ c: [K[0], K[1] + .16, K[2]], ru: .1, rv: .12 }, { c: K, ru: .14, rv: .165 }, { c: [K[0], K[1] - .2, (K[2] * .75 + A[2] * .25)], ru: .095, rv: .115 }, { c: [A[0], A[1] + .2, A[2]], ru: .085, rv: .1 }, { c: A, ru: .12, rv: .135 }], leg, { n: 8 }); mb.m(M.plain); mb.loft([{ c: [A[0], .2, A[2] + .02], ru: .115, rv: .135, u: [1, 0, 0], v: [0, 0, 1] }, { c: [A[0], 0, A[2] + .07], ru: .15, rv: .19, u: [1, 0, 0], v: [0, 0, 1] }], [.12, .1, .09], { n: 7 }); }
    mb.bone(T.neck, [0, by + .3, 1.5]).m(M.fur); mb.loft([{ c: [0, 2.6, 1.35], ru: .56, rv: .66 }, { c: [0, 2.95, 1.85], ru: .47, rv: .56, f: curl(2) }, { c: [0, 3.35, 2.2], ru: .39, rv: .45, f: curl(5) }, { c: [0, 3.62, 2.4], ru: .35, rv: .36, f: curl(1) }, { c: [0, 3.76, 2.5], ru: .16, rv: .15 }], c, { n: 12, ref: [0, 0, 1] });
    { const hd = [0, -.42, .91], hv = [0, .91, .42], P = (t, o) => [0, 3.52 + hd[1] * t + hv[1] * o, 2.42 + hd[2] * t + hv[2] * o]; mb.m(M.coat); mb.loft([[-.1, .2, .22, 0], [.05, .27, .31, 0], [.25, .3, .33, 0], [.45, .265, .3, 0], [.68, .2, .24, .01], [.9, .165, .2, .01], [1.05, .175, .19, 0], [1.16, .14, .14, -.01], [1.2, .05, .06, -.01]].map((q, i) => ({ c: P(q[0], q[3]), ru: q[1], rv: q[2], u: [1, 0, 0], v: hv, col: i > 5 ? shade(face, .6) : face })), face, { n: 12 });
      for (const s of [-1, 1]) { const e = P(.4, .1); mb.m(M.plain); mb.loft([-1, -.5, .5, 1].map(v => ({ c: [s * .262 + v * .025 * s, e[1], e[2]], ru: .075 * Math.max(.2, Math.sqrt(1 - v * v)), u: [0, 1, 0], v: [0, 0, 1] })), [.05, .04, .03], { n: 7 }); mb.m(M.coat); const b = P(.08, .12); mb.loft([[0, 0, .05, .05], [.12, .02, .13, .05], [.32, -.08, .15, .045], [.52, -.24, .1, .04], [.64, -.36, .02, .02]].map(q => ({ c: [s * (.24 + q[0]), b[1] + q[1], b[2] - q[0] * .15], ru: q[2], rv: q[3], u: [0, .35, .94], v: [0, .94, -.35] })), face, { n: 8 }); }
      if (near) { mb.m(M.plain); for (const s of [-1, 1]) { const q = P(1.1, .06); mb.ell(s * .09, q[1], q[2] + .04, .035, .03, .03, [.04, .03, .03], 5, 3); } } }
    mb.bone(T.tail, [0, 2.75, -1.8]).m(M.fur); mb.loft([{ c: [0, 2.95, -1.78], ru: .3, rv: .15 }, { c: [0, 2.72, -1.98], ru: .52, rv: .25 }, { c: [0, 2.3, -2.1], ru: .62, rv: .32, f: curl(3) }, { c: [0, 1.95, -2.08], ru: .52, rv: .29, f: curl(4) }, { c: [0, 1.7, -2.02], ru: .26, rv: .18 }, { c: [0, 1.5, -2.0], ru: .06, rv: .06 }], shade(c, 1.03), { n: 12, ref: [0, 0, 1] }); mb.bone(0); mb.m(0); return; }
  // the shepherd's dog: heavy, deep in the chest, ears cropped against the wolf, the tail carried over the back
  const c = col || [.72, .6, .44], lt = shade(c, 1.22), dk = shade(c, .4), by = 2.6;
  mb.bone(T.body, null).m(M.coat); mb.loft([[-2.0, 2.68, .2, .24], [-1.85, 2.66, .46, .52], [-1.35, 2.62, .56, .64], [-.7, 2.66, .52, .56], [0, 2.56, .58, .68], [.7, 2.44, .66, .86], [1.2, 2.46, .64, .86], [1.6, 2.62, .5, .66], [1.85, 2.72, .2, .28]].map(q => Object.assign({ c: [0, q[1], q[0]], ru: q[2], rv: q[3] }, V)), c, { n: 14 });
  for (const [s, f, ph] of [[-1, 1, 0], [1, -1, .3], [1, 1, Math.PI], [-1, -1, Math.PI + .3]]) { const fr = f > 0, J = [s * .42, fr ? 2.1 : 2.3, fr ? 1.1 : -1.4], K = [s * .42, fr ? 1.15 : 1.1, fr ? 1.05 : -1.78], A = [s * .42, .2, fr ? 1.08 : -1.62];
    mb.bone(T.hleg, J, null, ph).m(M.coat); mb.loft([{ c: [J[0] * .7, J[1] + .5, J[2]], ru: .18, rv: .3 }, { c: [J[0], J[1] + .1, J[2]], ru: .3, rv: fr ? .4 : .55 }, { c: [J[0], (J[1] + K[1]) / 2, (J[2] + K[2]) / 2 + (fr ? 0 : .1)], ru: .22, rv: fr ? .26 : .36 }, { c: [K[0], K[1] + .08, K[2]], ru: .14, rv: .17 }], c, { n: 10 });
    mb.bone(T.hshin, J, K, ph); mb.loft([{ c: [K[0], K[1] + .16, K[2]], ru: .1, rv: .12 }, { c: K, ru: .15, rv: fr ? .165 : .19 }, { c: [K[0], (K[1] + A[1]) / 2, (K[2] + A[2]) / 2], ru: .12, rv: .135 }, { c: [A[0], A[1] + .1, A[2]], ru: .125, rv: .14 }, { c: [A[0], .06, A[2] + .02], ru: .12, rv: .12 }], lt, { n: 8 }); mb.loft([[-.16, .1, .07, .06], [-.08, .12, .16, .11], [.14, .12, .19, .115], [.32, .1, .16, .09], [.4, .08, .05, .04]].map(q => Object.assign({ c: [A[0], q[1], A[2] + q[0]], ru: q[2], rv: q[3] }, V)), lt, { n: 8 }); }
  mb.bone(T.neck, [0, by + .3, 1.5]).m(M.fur); mb.loft([{ c: [0, 2.6, 1.3], ru: .56, rv: .72 }, { c: [0, 3.0, 1.7], ru: .52, rv: .64 }, { c: [0, 3.45, 2.0], ru: .44, rv: .5 }, { c: [0, 3.75, 2.2], ru: .36, rv: .38 }, { c: [0, 3.9, 2.32], ru: .16, rv: .16 }], c, { n: 12, ref: [0, 0, 1] });
  mb.m(M.coat); mb.loft([[1.98, 3.82, .2, .2], [2.08, 3.86, .36, .35], [2.32, 3.88, .42, .4], [2.55, 3.83, .38, .36], [2.72, 3.72, .28, .29], [2.88, 3.64, .225, .235], [3.15, 3.6, .2, .205], [3.38, 3.58, .185, .18], [3.48, 3.57, .1, .1]].map((q, i) => Object.assign({ c: [0, q[1], q[0]], ru: q[2], rv: q[3], col: i > 3 ? dk : c }, V)), c, { n: 12 });
  mb.m(M.plain); mb.ell(0, 3.66, 3.46, .09, .075, .07, [.04, .035, .035], 7, 4); for (const s of [-1, 1]) { mb.loft([-1, -.5, .5, 1].map(v => ({ c: [s * (.27 + v * .03), 3.93, 2.68 - v * .02], ru: .062 * Math.max(.2, Math.sqrt(1 - v * v)), u: [0, 1, 0], v: [0, 0, 1] })), [.06, .035, .02], { n: 7 }); mb.m(M.coat); mb.loft([{ c: [s * .26, 4.12, 2.2], ru: .13, rv: .08 }, { c: [s * .32, 4.3, 2.17], ru: .1, rv: .06 }, { c: [s * .34, 4.38, 2.16], ru: .03, rv: .03 }], dk, { n: 7, ref: [0, 0, 1] }); mb.m(M.plain); }
  mb.m(M.leather); mb.loft([{ c: [0, 3.3, 1.89], ru: .53, rv: .63 }, { c: [0, 3.42, 1.98], ru: .5, rv: .59 }], LEATHER, { n: 12, ref: [0, 0, 1], open: 1 });
  mb.bone(T.tail, [0, 2.8, -1.9]).m(M.fur); mb.loft([{ c: [0, 2.8, -1.8], ru: .13, rv: .14 }, { c: [0, 3.05, -2.2], ru: .2, rv: .21 }, { c: [0, 3.5, -2.4], ru: .25, rv: .26 }, { c: [0, 3.9, -2.2], ru: .22, rv: .23 }, { c: [0, 4.02, -1.88], ru: .12, rv: .13 }, { c: [0, 3.96, -1.68], ru: .03, rv: .03 }], lt, { n: 9, ref: [1, 0, 0] });
  mb.bone(0); mb.m(0);
}
// every walking, riding and plodding kind of the living land
function rigLife(g) {
  const R = CIVC.robe, D = CIVC.dress, H = CIVC.horse, def = (k, fn, o) => { const mb = new MB(); RG.q = (o && o.q) || .8; fn(mb); RG.q = 1; g[k] = Object.assign({ geo: mb.geo(), parts: [], rig: 1, sc: .43, gait: 2.4 }, o || {}); };
  let n = 0; const man = (k, o, extra) => def(k, mb => { figSet(31 + (n++) * 17, o.beard === 2 ? { old: 1, hair: [.86, .85, .8], beard: 2 } : o.boy ? { boy: 1, old: 0, girth: .92, hair: K_.dark } : o.beard === 0 ? { beard: 0 } : null); rigCiv(mb, o); }, extra);
  const woman = (k, o, extra) => def(k, mb => { figSet(71 + (n++) * 13, { hair: K_.dark }); rigWoman(mb, o); }, Object.assign({ sc: .41, gait: 2.6 }, extra));
  const rider = (k, o, hc, ho, extra) => def(k, mb => { figSet(53 + (n++) * 11); const h = rigHorse(mb, Object.assign({ hc, tack: 1, cloth: o.col2 || K_.cloth2, sock: n % 2, blaze: n % 3 === 0 }, ho || {})); if (o.woman) { mb.at(0, h.seat - 5.0, -.15, 0, .96); mb.anchor('hip', [0, 5.2, 0], { pose: 'ride' }); rigWoman(mb, { col: o.col, scarf: o.scarf, carry: o.carry }); mb.at(0, 0, 0); } else rigMan(mb, Object.assign({ cul: 'az', pose: 'ride', seat: h.seat, coat: 1, kit: { gazyr: o.gun ? 1 : 0, horn: 0 } }, o)); if (o.hawk) { mb.bone(RG.T.body, null).m(RG.M.fur); mb.ell(-.7, h.seat + 1.5, 1.35, .2, .36, .24, [.4, .3, .22], 6, 4); mb.ell(-.7, h.seat + 1.9, 1.45, .13, .13, .15, [.9, .88, .8], 5, 3); mb.bone(0); } }, Object.assign({ gait: 2.1, q: .8 }, extra));
  man('driver', { pat: 'stripe', col: R[0], hat: 'papaq', carry: 'staff', coat: 1 }); man('driver2', { col: R[4], hat: 'araq', carry: 'whip', breech: [.3, .26, .22] });
  man('peasant', { col: R[3], hat: 'papaq', carry: 'mattock', breech: [.5, .44, .34] }); man('peasant2', { col: R[6], hat: 'araq', carry: 'sack', breech: [.4, .34, .28] });
  man('porter', { col: R[5], hat: 'araq', carry: 'bundle', breech: [.45, .4, .32] }); man('water', { col: R[1], hat: 'papaq', carry: 'yoke' });
  man('elder', { pat: 'stripe', col: R[4], hat: 'papaq', beard: 2, carry: 'staff', coat: 1 }); man('mullah', { col: [.2, .22, .2], hat: 'turban', hatCol: K_.white, carry: 'book', coat: 1, cloak: [.36, .3, .2] });
  man('seyid', { col: [.24, .3, .26], hat: 'turban', hatCol: [.2, .5, .3], beard: 2, carry: 'staff', coat: 1 }); man('merchant', { pat: 'buta', col: [.5, .2, .24], hat: 'kulah', coat: 1, sash: [.8, .7, .3] });
  man('dervish', { col: [.8, .76, .66], hat: 'taj', beard: 2, carry: 'kashkul', coat: 1, cloak: [.5, .4, .28], breech: [.6, .56, .48] }); man('shepherd', { col: [.36, .3, .24], hat: 'dg', carry: 'staff', coat: 1, cloak: [.2, .18, .16], burka: 1 });
  man('noker', { col: R[2], hat: 'papaq', carry: 'staff', kit: {} }); man('sentry', { col: [.3, .22, .2], hat: 'dg', pose: 'pike', shield: 1, kit: {} }, { sc: .45 });
  man('boy', { col: R[1], hat: 'araq', boy: 1, breech: [.5, .44, .34] }, { sc: .28, gait: 4 }); man('boy2', { col: R[2], hat: 'papaq', boy: 1, breech: [.4, .34, .28] }, { sc: .3, gait: 4 });
  woman('wjug', { pat: 'buta', col: D[0], scarf: K_.white, carry: 'jug' }); woman('wjug2', { col: D[1], scarf: [.8, .25, .25], carry: 'jug' }); woman('wtray', { pat: 'stripe', col: D[3], scarf: [.9, .8, .5], carry: 'tray' }); woman('wchild', { pat: 'buta', col: D[4], scarf: K_.white, carry: 'child' });
  woman('wplain', { col: D[5], scarf: [.3, .45, .6] }); woman('chador', { col: D[0], scarf: [.9, .89, .85], chador: 1 }); woman('chador2', { col: D[0], scarf: [.16, .16, .2], chador: 1 }); woman('girl', { pat: 'stripe', col: D[2], scarf: [.8, .3, .3] }, { sc: .27, gait: 4 });
  rider('rider', { col: R[1], hat: 'papaq', cloak: [.25, .2, .18] }, H[0]); rider('guard', { col: R[2], hat: 'dg', arm: 'gun', gun: 1 }, H[1]); rider('guard2', { col: R[5], hat: 'papaq', arm: 'lance', gun: 1 }, H[4]);
  rider('bey', { pat: 'buta', col: [.55, .14, .18], hat: 'kulah', hawk: 1, cloak: [.2, .3, .5], col2: K_.red, trim: RCOL.brass }, H[3], { tack: 2 }); rider('nomad', { col: [.4, .32, .5], cul: 'st', hat: 'st', arm: 'lance', coat: 2 }, H[2]); rider('wrider', { col: D[0], woman: 1, scarf: [.9, .85, .6], carry: 'child', col2: K_.cloth1 }, H[2]);
  const cloths = [K_.cloth1, K_.cloth2, K_.cloth3, [.2, .3, .5], K_.cloth1, [.7, .68, .62]], tans = [[.74, .6, .4], [.66, .52, .34], [.8, .68, .48]];
  for (let i = 0; i < 6; i++) def('camel' + i, mb => rigCamel(mb, { hc: tans[i % 3], cloth: cloths[i], pack: [0, 1, 4, 2, 3, 0][i] }), { gait: 1.5, sc: .43 });
  def('camelbare', mb => rigCamel(mb, { hc: tans[1] }), { gait: 1.5 });
  def('mule', mb => rigHorse(mb, { hc: [.3, .22, .17], kind: 'donkey', tack: 1, cloth: [.5, .2, .14], trim: [.3, .16, .12], roll: 0, pack: 1 }), { gait: 2.6, sc: .5 });
  def('donkey', mb => { rigHorse(mb, { hc: [.56, .54, .52], kind: 'donkey', tack: 1, cloth: [.6, .2, .2], trim: [.2, .22, .36], roll: 0, pack: 4 }); }, { gait: 3, sc: .43 });
  def('ox', mb => rigHorse(mb, { hc: [.42, .3, .2], kind: 'ox' }), { gait: 2, sc: .43 });
  def('dog', mb => rigBeast(mb, 'dog'), { gait: 5, sc: .36 }); def('sheep', mb => rigBeast(mb, 'sheep'), { gait: 5, sc: .43 }); def('sheepb', mb => rigBeast(mb, 'sheep', [.3, .24, .2]), { gait: 5, sc: .43 });
  // the arba: two great wheels, a pair of oxen under the yoke, the carter on the shaft
  def('cart', mb => { const M = RG.M, wd = [.45, .33, .22]; mb.m(M.plain);
    for (const s of [-1, 1]) rigWheel(mb, s * 2.45, 2.6, -4, 2.6, .28, 12, wd); mb.m(M.plain);
    mb.limb([-2.4, 2.6, -4], [2.4, 2.6, -4], .2, .2, RCOL.wood, 6, [0, 1, 0]); mb.box(0, 3.0, -4.2, 3.9, .3, 6.4, wd, [.52, .4, .26]); for (const s of [-1, 1]) for (let i = 0; i < 5; i++) mb.limb([s * 1.9, 3.3, -7 + i * 1.4], [s * 2.1, 5.2, -7 + i * 1.4], .08, .08, RCOL.wood, 4); for (const s of [-1, 1]) mb.limb([s * 2.1, 5.2, -7.2], [s * 2.1, 5.2, -1.2], .09, .09, RCOL.wood, 4);
    mb.m(M.cloth); [[-.95, 3.85, -6.0, 0], [.95, 3.85, -6.0, 1], [-.95, 3.85, -4.3, 2], [.95, 3.85, -4.3, 3], [0, 4.85, -5.8, 4], [.1, 4.8, -4.4, 5]].forEach(([x, y, z, i]) => { const c = [[.76, .68, .48], [.66, .57, .4], [.7, .6, .46]][i % 3], q = (t, ru, rv) => ({ c: [x + t, y + Math.abs(t) * -.12, z + (i % 2 ? .1 : -.1) * t], ru, rv, f: th => 1 + .035 * Math.cos(th * 5 + t * 4 + i) }); mb.loft([q(-1.0, .12, .15), q(-.86, .4, .6), q(-.45, .55, .8), q(.1, .58, .82), q(.55, .5, .7), q(.78, .2, .24), q(.86, .16, .18), q(1.02, .24, .32)], c, { n: 12, ref: [0, 0, 1] }); }); mb.m(M.plain); // six sacks of grain
    mb.limb([0, 3.1, -1.2], [0, 7.45, 6.3], .17, .13, RCOL.wood, 8); mb.loft([-3.3, -3.1, -2.4, -1.9, -1.4, 0, 1.4, 1.9, 2.4, 3.1, 3.3].map(x => ({ c: [x, 7.78 - .14 * Math.cos((Math.abs(x) - 1.9) * 2.4) * (Math.abs(x) > .7 ? 1 : 0), 6.2], ru: Math.abs(x) > 3.2 ? .1 : .2 })), RCOL.wood, { n: 9, ref: [0, 1, 0] }); mb.m(M.leather); mb.loft([{ c: [-.16, 7.62, 6.2], ru: .26, rv: .3 }, { c: [.16, 7.62, 6.2], ru: .26, rv: .3 }], LEATHER, { n: 9, ref: [0, 1, 0] }); mb.m(M.plain); // the yoke lies on both necks before the withers
    for (const s of [-1, 1]) { for (const e of [-1, 1]) mb.limb([s * 1.9 + e * .98, 7.9, 6.2], [s * 1.9 + e * .86, 5.0, 6.35], .075, .06, RCOL.wood, 6); mb.m(M.leather); mb.limb([s * 1.9 - .86, 5.05, 6.35], [s * 1.9 + .86, 5.05, 6.35], .045, .045, LEATHER, 5); mb.m(M.plain); }
    for (const s of [-1, 1]) { mb.at(s * 1.9, 0, 3.4, 0, 1); mb.fph = s > 0 ? 0 : 1.2; rigHorse(mb, { hc: s > 0 ? [.42, .3, .2] : [.62, .56, .46], kind: 'ox' }); } mb.at(0, 0, 0); mb.fph = 0;
    mb.anchor('seat', [0, 3.8, -2.4], { hz: 1.5, what: 'cart' }); mb.at(0, 3.2, -2.0, 0, 1); figSet(77); rigCiv(mb, { col: [.4, .34, .26], hat: 'papaq', pose: 'sit' }); mb.at(0, 0, 0); }, { gait: 2, sc: .43, q: .7 });
  // a flock: a dozen sheep in one geometry, each grazing and shuffling by its own phase
  def('flockr', mb => { for (let i = 0; i < 9; i++) { mb.at((i % 2 ? 1.5 : -1.5) + ((i * 7) % 3 - 1) * .4, 0, 7 - (i >> 1) * 3.6 - (i % 2) * 1.5, ((i * 5) % 3 - 1) * .12, .9 + (i % 3) * .08); mb.fph = i * 1.3; rigBeast(mb, 'sheep', i % 4 === 3 ? [.3, .24, .2] : null); } mb.at(0, 0, 0); mb.fph = 0; }, { gait: 3, sc: .43, q: .6 });
  def('flock', mb => { for (let i = 0; i < 11; i++) { const a = i * 2.4, d = 1.3 + Math.sqrt(i) * 2.7; mb.at(Math.cos(a) * d, 0, Math.sin(a) * d, (i * 1.7) % 6.28, .9 + (i % 3) * .08); mb.fph = i * 1.3; rigBeast(mb, 'sheep', i % 4 === 3 ? [.3, .24, .2] : null); } mb.at(0, 0, 0); mb.fph = 0; }, { gait: 3, sc: .43, q: .6, graze: 1 });
}

