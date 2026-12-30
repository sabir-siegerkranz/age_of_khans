'use strict';
// ===================== THE AUDIT: the game checks its own picture =====================
// Used by tools/inspect.js. Each check returns plain records: {t: kind of fault, x, y, s: what, v: by how much}.
const AUD = {};
// oriented box of a living thing on the ground: centre, heading, half-width, half-length
function audBox(e) { const K = e.K, s = e.m.scale.x, shr = e.K.graze || e.kind === 'flockr' ? .6 : .82; return { x: e.px, y: e.py, a: e.m.rotation.y, hw: K.hw * s * shr, hl: K.hl * s * shr, r: Math.max(K.hw, K.hl) * s, e }; }
function audBoxHit(A, B) { // separating axes, 2D
  const dx = B.x - A.x, dy = B.y - A.y; if (dx * dx + dy * dy > (A.r + B.r) * (A.r + B.r)) return 0;
  const ax = [[Math.cos(A.a), -Math.sin(A.a)], [Math.sin(A.a), Math.cos(A.a)], [Math.cos(B.a), -Math.sin(B.a)], [Math.sin(B.a), Math.cos(B.a)]]; let pen = 1e9;
  const ext = (O, u) => Math.abs(u[0] * Math.cos(O.a) - u[1] * Math.sin(O.a)) * O.hw + Math.abs(u[0] * Math.sin(O.a) + u[1] * Math.cos(O.a)) * O.hl;
  for (const u of ax) { const d = Math.abs(dx * u[0] + dy * u[1]), ov = ext(A, u) + ext(B, u) - d; if (ov <= 0) return 0; if (ov < pen) pen = ov; } return pen;
}
function audBoxCircle(A, c) { const dx = c.x - A.x, dy = c.y - A.y, lx = dx * Math.cos(A.a) - dy * Math.sin(A.a), lz = dx * Math.sin(A.a) + dy * Math.cos(A.a), qx = clamp(lx, -A.hw, A.hw), qz = clamp(lz, -A.hl, A.hl), d = Math.hypot(lx - qx, lz - qz); return c.r - d; }
// ---- the living: figures in buildings, in one another, in water, hanging over the ground
function auditLife() {
  const out = [], bx = [], add = (t, e, s, v) => out.push({ t, x: +e.px.toFixed(1), y: +e.py.toFixed(1), s, v: +(+v).toFixed(2) });
  for (const e of LF.list) { if (e.ghost || e.px == null || !e.m.visible) continue; const B = audBox(e); bx.push(B); if (e.fly || e.sail) continue;
    const H = e.K.top * e.m.scale.x, gh = hAt(e.px, e.py);
    const onB = bridgeAt(e.px, e.py); if (onB) continue; if (gh < .45) add('in-water', e, e.kind, gh); else if (riverD(e.px, e.py) < .02) add('in-river', e, e.kind, riverD(e.px, e.py));
    // against registered things: a point test on the box
    const c = OCC.cs; for (let j = Math.floor((e.py - B.r) / c); j <= Math.floor((e.py + B.r) / c); j++) for (let i = Math.floor((e.px - B.r) / c); i <= Math.floor((e.px + B.r) / c); i++) { const a = OCC.map.get(j * 4096 + i); if (!a) continue; for (const o of a) { if (o === e.occ || !(o.k & (OK_.bld | OK_.wall | OK_.yard | OK_.still)) || o.seen === e) continue; o.seen = e; if (o.k === OK_.still && e.still) continue; const pen = audBoxCircle(B, { x: o.x, y: o.y, r: o.k === OK_.still ? o.r / LIFE_ZF * .8 : o.r * .9 }); if (pen > .12) add(o.k === OK_.still ? 'figure-in-stall' : o.k === OK_.yard ? 'figure-in-yard' : o.k === OK_.wall ? 'figure-in-wall' : 'figure-in-building', e, e.kind + (o.tag && o.tag.kind ? '/' + o.tag.kind : ''), pen); } }
    if (!e.rp && !e.graze && treeHit(e.px, e.py, .22)) add('figure-in-tree', e, e.kind, 1);
    // on the ground: the model's foot against the land under its four corners
    const y0 = e.m.position.y, rx = e.m.rotation.x, rz = e.m.rotation.z, ca = Math.cos(B.a), sa = Math.sin(B.a), man = lifeMan(e.K), fk = man ? .15 : 1; let worst = Math.abs(y0 - gh);
    for (const q of [[B.hw * fk, B.hl * fk], [-B.hw * fk, B.hl * fk], [B.hw * fk, -B.hl * fk], [-B.hw * fk, -B.hl * fk]]) { let wx, wy, py; if (e.graze && e.kind === 'flock') { wx = e.px + q[0]; wy = e.py + q[1]; py = y0 + q[0] * Math.tan(-rz) + q[1] * Math.tan(rx); } else { wx = e.px + q[0] * ca + q[1] * sa; wy = e.py - q[0] * sa + q[1] * ca; py = y0 - q[1] * Math.tan(rx) + q[0] * Math.tan(rz); } const d = Math.abs(py - Math.max(0, hAt(wx, wy))); if (d > worst) worst = d; }
    if (worst > Math.max(e.graze ? .16 : e.four ? .15 : .12, H * (e.four ? .14 : .09))) add('off-ground', e, e.kind, worst);
  }
  for (let i = 0; i < bx.length; i++) for (let j = i + 1; j < bx.length; j++) { const A = bx[i], B = bx[j]; if (A.e.fly || B.e.fly || A.e.sail || B.e.sail) continue; const pen = audBoxHit(A, B); if (pen > Math.min(A.hw, B.hw) * .55 + .03) add('figures-overlap', A.e, A.e.kind + '+' + B.e.kind + (A.e.pt || B.e.pt ? ' [party ' + (A.e.pt ? A.e.pt.id + ' road ' + A.e.rp.i + ' back ' + A.e.back.toFixed(1) : '-') + ' / ' + (B.e.pt ? B.e.pt.id + ' road ' + B.e.rp.i + ' back ' + B.e.back.toFixed(1) : '-') + ']' : ''), pen); }
  return out;
}
// ---- armies: none on top of buildings, walls or water
// an army at a town keeps its place as one zooms; and a man seen from near is neither a giant beside a house nor a speck before its door
function auditZoom() { AR.sync = 1; const out = [], d0 = V.dist, now = performance.now(), seen = {};
  for (const d of [28, 60, 130, 280]) { V.dist = d; updateArmies(now); for (const id in G.armies) { const a = G.armies[id]; if (a.city == null || !AR.pos[id] || anims[id]) continue; const P = W.P[a.city], b = Math.atan2(AR.pos[id][0] - P.x, AR.pos[id][2] - P.y); if (seen[id] == null) seen[id] = b; else if (Math.abs(Math.atan2(Math.sin(b - seen[id]), Math.cos(b - seen[id]))) > .06) { out.push({ t: 'army-moves-with-zoom', x: AR.pos[id][0], y: AR.pos[id][2], s: id + ' at ' + P.name, v: b - seen[id] }); seen[id] = b; } } }
  V.dist = d0; updateArmies(now);
  const K = typeof lifeK === 'function' && LF.geo && LF.geo.peasant ? lifeK('peasant') : null; if (K) { const man = K.top * K.bs * LIFE_ZN, wall = 1.5 * OS * 1.35, r = man / wall; if (r < .55 || r > 1.1) out.push({ t: 'man-out-of-scale-with-house', x: 0, y: 0, s: 'man ' + man.toFixed(2) + ' wall ' + wall.toFixed(2), v: r }); }
  AR.sync = 0; return out; }
// trees growing up through the ranks, as an army is seen from close by
function auditRanks() { const out = [], d0 = V.dist, now = performance.now(); AR.sync = 1; const M = new THREE.Matrix4(), q = new THREE.Vector3();
  for (const D of [28, 70]) { V.dist = D; updateArmies(now); for (const id in AR.g) { const g = AR.g[id]; if (!G.armies[id] || G.armies[id].city == null || anims[id]) continue; g.updateMatrixWorld(true); let n = 0, b = 0, all = 0; for (const m of g.userData.rigs) { for (let i = 0; i < (m.isInstancedMesh ? m.count : 1); i++) { if (m.isInstancedMesh) m.getMatrixAt(i, M); else M.identity(); q.setFromMatrixPosition(M).applyMatrix4(m.matrixWorld); all++; if (D < 40 ? treeHit(q.x, q.z, .3) : 0) n++; if (occHit(q.x, q.z, .1, OK_.bld | OK_.wall)) b++; } } if (b) out.push({ t: 'ranks-on-houses', x: +g.position.x.toFixed(1), y: +g.position.z.toFixed(1), s: id + ' ' + W.P[G.armies[id].city].key + ' from ' + D, v: b, ex: ['of ' + all] }); if (n) out.push({ t: 'tree-in-ranks', x: +g.position.x.toFixed(1), y: +g.position.z.toFixed(1), s: id + ' ' + W.P[G.armies[id].city].key, v: n, ex: ['of ' + all] }); } }
  V.dist = d0; updateArmies(now); AR.sync = 0; return out; }
// one army halted beside every village in turn: is its camp among trees or on a roof
function auditField() { const out = [], id = Object.keys(G.armies).find(k => G.armies[k].city != null && !anims[k]); if (!id) return out; const a = G.armies[id], sv = [a.x, a.y, a.city], d0 = V.dist; let trees = 0; a.city = null; V.dist = 40;
  for (const v of W.vill) { a.x = v.x; a.y = v.y; updateArmies(performance.now()); const q = AR.pos[id]; if (treeHit(q[0], q[2], 1.6)) trees++; if (occHit(q[0], q[2], 1.6, OK_.bld | OK_.wall)) out.push({ t: 'camp-on-houses', x: +q[0].toFixed(1), y: +q[2].toFixed(1), s: v.name, v: 1 }); }
  if (trees > W.vill.length * .01) out.push({ t: 'camps-in-trees', x: 0, y: 0, s: 'of ' + W.vill.length, v: trees }); // deep in a forest there is no clearing to be had: one in a hundred is let pass
  a.x = sv[0]; a.y = sv[1]; a.city = sv[2]; V.dist = d0; updateArmies(performance.now()); return out; }
function auditArmies() { const out = auditRanks().concat(auditField()); for (const v of auditZoom()) out.push(v); for (const id in AR.pos) { const p = AR.pos[id], g = AR.g[id]; if (!g || !g.visible) continue; const o = occHit(p[0], p[2], 1.2, OK_.bld | OK_.wall | OK_.yard | OK_.still); if (o) out.push({ t: o.k === OK_.still ? 'army-on-market' : 'army-on-building', x: +p[0].toFixed(1), y: +p[2].toFixed(1), s: String(o.tag), v: 1 }); if (hAt(p[0], p[2]) < .4 && !(G.armies[id] && G.armies[id].sea)) out.push({ t: 'army-in-water', x: +p[0].toFixed(1), y: +p[2].toFixed(1), s: id, v: hAt(p[0], p[2]) }); } return out; }
// ---- the still world: towns, villages, yards, fields
function auditStatic() {
  const out = auditPaint().concat(auditBanks()), add = (t, x, y, s, v) => out.push({ t, x: +x.toFixed(1), y: +y.toFixed(1), s, v: +(+v).toFixed(2) }), seen = new Set(), items = [];
  for (const a of OCC.map.values()) for (const o of a) if (!seen.has(o)) { seen.add(o); items.push(o); }
  for (const o of items) {
    const h = hAt(o.x, o.y);
    if (o.k & (OK_.bld | OK_.yard | OK_.wall)) { if (h < .55) add('built-in-water', o.x, o.y, String(o.tag), h); else if (riverD(o.x, o.y) < (o.k === OK_.wall ? 0 : o.r * .5)) add('built-in-river', o.x, o.y, String(o.tag), riverD(o.x, o.y)); }
    if ((o.k & (OK_.bld | OK_.yard)) && typeof o.tag === 'string' && o.tag[0] === 'v') { if (roadD(o.x, o.y) < o.r * .35) add('built-on-road', o.x, o.y, o.tag, roadD(o.x, o.y)); const sl = slopeAt(o.x, o.y, o.r); if (sl > (o.k === OK_.yard ? .82 : .85)) add('built-on-steep', o.x, o.y, o.tag, sl); }
    if (o.k === OK_.field && (riverD(o.x, o.y) < o.r * .4 || roadD(o.x, o.y) < o.r * .3)) add('field-on-water-or-road', o.x, o.y, 'field', Math.min(riverD(o.x, o.y), roadD(o.x, o.y)));
    if (o.k & (OK_.bld | OK_.yard | OK_.field)) { const q = occHit(o.x, o.y, o.r * .55, o.k === OK_.field ? OK_.bld | OK_.yard : OK_.bld | OK_.yard | OK_.wall, o); if (q && q.r * .55 + o.r * .55 > Math.hypot(q.x - o.x, q.y - o.y) && (o.x < q.x || (o.x === q.x && o.y < q.y) || o.k === OK_.field)) add(o.k === OK_.field ? 'field-under-building' : 'buildings-overlap', o.x, o.y, o.tag + '/' + q.tag, Math.hypot(q.x - o.x, q.y - o.y)); }
  }
  // the town's ground: level from the centre to the wall, and dry
  for (let p = 0; p < W.P.length; p++) { const P = W.P[p], R = (CT.R[p] || 4) + 1.2, hc = hAt(P.x, P.y); let worst = 0, wet = 0, n = 0; for (let d = 1; d <= R; d += 1) for (let k = 0; k < 16; k++) { const a = k / 16 * 6.283, x = P.x + Math.cos(a) * d, y = P.y + Math.sin(a) * d, h = hAt(x, y), ki = Math.floor(y / HS) * HT.hw + Math.floor(x / HS), shore = !(HT.land[ki] && HT.land[ki + 1] && HT.land[ki + HT.hw] && HT.land[ki + HT.hw + 1]); n++; if (h < .5) wet++; else if (!shore) worst = Math.max(worst, Math.abs(h - hc)); } if (worst > .3) add('town-ground-uneven', P.x, P.y, P.name, worst); if (wet / n > .3) add('town-in-water', P.x, P.y, P.name, wet / n); }
  // roads: a made road climbs gently and lies level from side to side
  for (let i = 0; i < W.roads.length; i++) { const rp = roadPts(i); let wg = 0, wc = 0, at = null; for (let k = 1; k < rp.pts.length; k++) { const a = rp.pts[k - 1], b = rp.pts[k], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < .2) continue; const n = Math.max(1, Math.round(L)); for (let q = 0; q < n; q++) { const x = a[0] + (b[0] - a[0]) * (q + .5) / n, y = a[1] + (b[1] - a[1]) * (q + .5) / n, ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L; if (hAt(x, y) < .6 || riverD(x, y) < 1.6) continue; { const ki = Math.floor(y / HS) * HT.hw + Math.floor(x / HS), L = HT.land; if (!(L[ki] && L[ki + 1] && L[ki + HT.hw] && L[ki + HT.hw + 1] && L[ki - 1] && L[ki - HT.hw] && L[ki + 2] && L[ki + 2 * HT.hw])) continue; } const g = Math.abs(hAt(x + ux * .8, y + uy * .8) - hAt(x - ux * .8, y - uy * .8)) / 1.6, c = Math.abs(hAt(x + uy * .9, y - ux * .9) - hAt(x - uy * .9, y + ux * .9)) / 1.8; if (g > wg) { wg = g; at = [x, y]; } if (c > wc) { wc = c; if (c > .3) at = [x, y]; } } } if (wg > 1.2 || wc > .85) add(wg > 1.2 ? 'road-too-steep' : 'road-tilted-sideways', at[0], at[1], 'road ' + i, Math.max(wg, wc)); else if (wg > .6 || wc > .3) (AUD.roadNote = AUD.roadNote || []).push([i, +wg.toFixed(2), +wc.toFixed(2)]); } // (between .6 and 1 a short ramp is noted for the terrain stage, not failed)
  // villages with nothing built (no room was found)
  W.vill.forEach((v, vi) => { if (!PR.vh[vi] || PR.vh[vi].length < 5) add('village-too-small', v.x, v.y, v.name, PR.vh[vi] ? PR.vh[vi].length : 0); if (!v.yard) add('village-no-yard', v.x, v.y, v.name + ' ' + v.res, 0); });
  { let k = 0; GFX.scene.updateMatrixWorld(); GFX.scene.traverse(o => { if (!o.isMesh || o.isInstancedMesh || !(o.material && o.material.vertexColors) || !o.geometry.attributes.position) return; const p = o.geometry.attributes.position, e = o.matrixWorld.elements; for (let q = 0; q < p.count; q++) if (Math.abs(p.getX(q) + e[12]) < 6 && Math.abs(p.getZ(q) + e[14]) < 6 && p.getY(q) + e[13] > Math.max(0, hAt(1, 1)) + 1) k++; }); if (k > 60) out.push({ t: 'stray', s: 'a building left at the corner of the map', v: k, ex: [] }); } // a builder that forgot where it stood
  return out;
}
// ---- the scene itself: broken geometry, things that are never culled
// a map laid over the land must not be flipped (its north is its first row); and no mesh may have a broken bound
// roads and fields are one-sided sheets on the ground: a face that looks down is never drawn, so the whole road silently disappears
function auditSheets() { const out = []; for (const [name, L] of [['road', PR.roads], ['field', PR.fields]]) { if (!L || !L.length) { out.push({ t: 'sheet-missing', x: 0, y: 0, s: name, v: 1 }); continue; } let n = 0, bad = 0, at = null; for (const m of L) { if (m.material.side === THREE.DoubleSide) continue; const P = m.geometry.attributes.position, I = m.geometry.index, at3 = i => I ? I.getX(i) : i; for (let k = 0; k + 2 < (I || P).count; k += 3) { const i = at3(k), i1 = at3(k + 1), i2 = at3(k + 2), ux = P.getX(i1) - P.getX(i), uz = P.getZ(i1) - P.getZ(i), vx = P.getX(i2) - P.getX(i), vz = P.getZ(i2) - P.getZ(i), up = uz * vx - ux * vz; n++; if (up < -.002) { bad++; at = at || [P.getX(i), P.getZ(i)]; } } } if (bad > n * .01) out.push({ t: 'sheet-faces-down', x: at[0], y: at[1], s: name, v: +(bad / n).toFixed(2) }); } return out; }
// the land never rises through the water between a river's banks (a road's own embankment apart)
function auditBanks() { let n = 0, at = null, mx = 0; (OCC.beds || []).forEach((b, ri) => { const w = riverW(ri); for (let i = 1; i < b.length - 1; i++) { const p = b[i]; if (p[2] < -.3) continue; const dx = b[i + 1][0] - b[i - 1][0], dz = b[i + 1][1] - b[i - 1][1], l = Math.hypot(dx, dz) || 1; for (const s of [-.85, -.4, .4, .85]) { const x = p[0] - dz / l * w * s, z = p[1] + dx / l * w * s, o = hAt(x, z) - Math.max(.02, p[2] + .3); if (o > .03 && roadD(x, z) >= 2.2) { n++; if (o > mx) { mx = o; at = [x, z]; } } } } }); return n ? [{ t: 'land-through-river', x: at[0], y: at[1], s: 'worst ' + mx.toFixed(2) + ' at ' + at.map(Math.round), v: n }] : []; }
// the painted ground carries no water colour on dry land: along every river the paint is read back and must not be blue
function auditPaint() { const out = [], im = groundCanvas(), c = im.getContext('2d'), kx = im.width / MAP.W, ky = im.height / MAP.H; let n = 0, at = null; RIVERS.forEach((R, ri) => { const L = riverLine(R); for (let i = 2; i < L.length; i += 6) { if (hAt(L[i][0], L[i][1]) < .3) continue; const d = c.getImageData(clamp((L[i][0] * kx) | 0, 0, im.width - 1), clamp((L[i][1] * ky) | 0, 0, im.height - 1), 1, 1).data; if (d[2] > d[0] * 1.25) { n++; at = at || L[i]; } } }); if (n) out.push({ t: 'ground-painted-as-water', x: at[0], y: at[1], s: 'river', v: n }); return out; }
function auditScene() { const out = auditSheets(); { const gl = GFX.r.getContext(); for (const pr of GFX.r.info.programs || []) if (pr.program && !gl.getProgramParameter(pr.program, gl.LINK_STATUS)) out.push({ t: 'shader-does-not-build', x: 0, y: 0, s: String(pr.name) + ' ' + String(pr.cacheKey || '').slice(0, 40), v: 1 }); } if (GFX.sun.castShadow && !(TR.shade || []).some(m => m.castShadow && m.visible && m.material.visible)) out.push({ t: 'mountains-cast-no-shadow', x: 0, y: 0, s: 'land', v: 1 }); { const A = PR.treeAll || []; for (let o = 0; o < A.length; o += 8) for (const T of W.P) { const dx = A[o] - T.x, dz = A[o + 2] - T.y; if (Math.abs(dx) < 16 && Math.abs(dz) < 16 && Math.hypot(dx, dz) < wallReach(T.id, A[o], A[o + 2]) + .5) { out.push({ t: 'tree-inside-town', x: A[o], y: A[o + 2], s: T.name, v: 1 }); break; } } } { let run = 0; (OCC.beds || []).forEach((bed, ri) => { for (const q of bed) { if (q[2] < -.3) continue; const g1 = hAt(q[0], q[1]), over = q[2] + .3 - g1; if (over > .75 && g1 > .15) { if (run++ % 12 === 0) out.push({ t: 'river-above-its-channel', x: q[0], y: q[1], s: 'river ' + ri, v: over }); } } }); } for (const [nm, t] of [['ground colour', TR.uni.tGround.value], ['borders', TR.uni.tPol.value], ['reach', TR.uni.tReach.value], ['sea depth', TR.waterU.tD.value]]) if (t && t.flipY) out.push({ t: 'map-laid-mirrored', x: 0, y: 0, s: nm, v: 1 }); GFX.scene.traverse(o => { if (!o.isMesh || !o.geometry || !o.geometry.attributes.position) return; const g = o.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); if (!(g.boundingSphere.radius >= 0) || !isFinite(g.boundingSphere.radius)) out.push({ t: 'geometry-nan', x: 0, y: 0, s: o.name || o.type, v: 0 }); }); return out; }
function auditAll() { return auditStatic().concat(auditScene(), auditArmies(), auditLife()); }
// ---- T8: is every composite figure put together rightly? Read from the models themselves, by the bone each vertex hangs from.
function auditRigGeo(name, g, bs) {
  const out = [], add = (t, v) => out.push({ t, x: 0, y: 0, s: name, v: +(+v).toFixed(2) }), p = g.attributes.position, b = g.attributes.aB; if (!b) return out;
  const T = {}, V = {}; for (let i = 0; i < p.count; i++) { const k = Math.round(b.getX(i)), x = p.getX(i), y = p.getY(i), z = p.getZ(i), o = T[k] || (T[k] = { x0: 1e9, x1: -1e9, y0: 1e9, y1: -1e9, z0: 1e9, z1: -1e9, n: 0 }); (V[k] || (V[k] = [])).push(x, y, z); o.x0 = Math.min(o.x0, x); o.x1 = Math.max(o.x1, x); o.y0 = Math.min(o.y0, y); o.y1 = Math.max(o.y1, y); o.z0 = Math.min(o.z0, z); o.z1 = Math.max(o.z1, z); o.n++; }
  const col = (k, f) => { const a = V[k] || [], r = []; for (let i = 0; i < a.length; i += 3) if (f(a[i], a[i + 1], a[i + 2])) r.push([a[i], a[i + 1], a[i + 2]]); return r; }, B = RG.T;
  if (/^(flock|flockr)$/.test(name)) return out; // many beasts in one model: judged as a flock on the ground
  // whoever sits, sits on something made for it: a saddle, a bench, a floor — and at the right height
  const an = g.userData.an || [], seats = an.filter(a => a.k === 'seat'), floors = an.filter(a => a.k === 'floor');
  for (const h of an) { if (h.k !== 'hip') continue; let best = null, bd = 1e9; for (const q of seats) { const d = Math.hypot(q.p[0] - h.p[0], q.p[2] - h.p[2]); if (d < bd) { bd = d; best = q; } }
    if (best && Math.abs(best.p[0] - h.p[0]) < .5 && Math.abs(best.p[2] - h.p[2]) < best.hz * best.sc) { const dy = (h.p[1] - best.p[1]) / h.sc; if (dy > .35 || dy < -.3) add('seat-gap', dy); continue; }
    if (h.pose === 'ride') { add(best ? 'rider-beside-saddle' : 'rides-nothing', bd); continue; }
    let fy = 0; for (const q of floors) if (Math.hypot(q.p[0] - h.p[0], q.p[2] - h.p[2]) < (q.r || 9) * q.sc) fy = Math.max(fy, q.p[1]); const dy = (h.p[1] - fy) / h.sc; if (dy > .95 || dy < .38) add(dy > 2 ? 'sits-in-the-air' : 'sits-sunk-or-raised', dy); }
  // trousers under a coat stay under it: the skirt is a cone, so its width at any height lies between its waist and its hem
  { const sk = V[B.skirt] || [], th = V[B.thigh] || []; if (sk.length && th.length) { let y0 = 1e9, y1 = -1e9; for (let i = 1; i < sk.length; i += 3) { y0 = Math.min(y0, sk[i]); y1 = Math.max(y1, sk[i]); } const H = y1 - y0, half = f => { let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (let i = 0; i < sk.length; i += 3) if (f(sk[i + 1])) { x0 = Math.min(x0, sk[i]); x1 = Math.max(x1, sk[i]); z0 = Math.min(z0, sk[i + 2]); z1 = Math.max(z1, sk[i + 2]); } return [(x1 - x0) / 2, (z1 - z0) / 2, (x0 + x1) / 2, (z0 + z1) / 2]; }, lo = half(y => y < y0 + H * .03), hi = half(y => y > y1 - H * .03); let worst = 0; if (lo[0] < H) for (let i = 0; i < th.length; i += 3) { const t = (th[i + 1] - y0) / H; if (t < .06 || t > .9) continue; worst = Math.max(worst, Math.hypot((th[i] - hi[2]) / (lo[0] + (hi[0] - lo[0]) * t), (th[i + 2] - hi[3]) / (lo[1] + (hi[1] - lo[1]) * t))); } if (worst > .96) add('trousers-through-coat', worst); // and at full stride: the thigh swung forward from the hip, the skirt pushed out by it as rigAll does (SKIRT_PUSH)
      let st = 0; if (lo[0] < H) { let hy = -1e9; for (let i = 1; i < th.length; i += 3) hy = Math.max(hy, th[i]); hy -= .3 * (H / 3.3 < 1 ? H / 3.3 : 1); for (let i = 0; i < th.length; i += 3) { const x = th[i] - hi[2], dy = hy - th[i + 1], dz = th[i + 2] - hi[3], a = .5, y = hy - dy * Math.cos(a) + dz * Math.sin(a), z = dy * Math.sin(a) + dz * Math.cos(a), t = (y - y0) / H; if (t < .06 || t > .8) continue; const rx = lo[0] + (hi[0] - lo[0]) * t, rz = lo[1] + (hi[1] - lo[1]) * t, u = Math.min(1, Math.abs(x) / rx), kk = hi[1] / .62, dep = Math.min(2.4 * kk, Math.max(0, y1 - y - .5 * kk)), push = SKIRT_PUSH * .5 * dep * Math.min(1, Math.abs(x) / (.42 * kk)); st = Math.max(st, z / (rz * Math.sqrt(Math.max(.05, 1 - u * u)) + push)); } } if (st > 1.04) add('knee-through-coat', st); } }
  // feet and hooves on the ground
  if (bs && T[B.foot] && !T[B.rtorso] && (T[B.foot].y0 < -.12 || T[B.foot].y0 > .25)) add('feet-off-ground', T[B.foot].y0);
  if (T[B.hshin] && (T[B.hshin].y0 < -.15 || T[B.hshin].y0 > .3)) add('hooves-off-ground', T[B.hshin].y0);
  // the head sits on the shoulders
  if (T[B.head] && T[B.torso] && T[B.thigh]) { const gap = T[B.head].y0 - T[B.torso].y1; if (gap > .35) add('head-off-shoulders', gap); const off = Math.abs((T[B.head].x0 + T[B.head].x1) / 2 - (T[B.torso].x0 + T[B.torso].x1) / 2); if (off > .9) add('head-beside-body', off); }
  return out;
}
// sizes that must agree: a man against his horse, a sheep against a man (world sizes at each kind's own scale)
function auditRigs() {
  const out = []; LF.geo = LF.geo || lifeGeos(); const B = RG.T, H = {};
  const top = (g, k) => { const p = g.attributes.position, b = g.attributes.aB; let m = -1e9; for (let i = 0; i < p.count; i++) if (Math.round(b.getX(i)) === k && p.getY(i) > m) m = p.getY(i); return m; };
  for (const k in LF.geo) { const K = lifeK(k), g = K.geo; if (!g.attributes.aB) continue; for (const v of auditRigGeo(k, g, K.rig ? K.bs : 0)) out.push(v); if (!K.rig || /flock/.test(k)) continue; const hip = top(g, B.thigh), leg = top(g, B.hleg), mounted = (g.userData.an || []).some(a => a.k === 'hip'); if (hip > 0 && leg < 0) H[k] = [/boy|girl|child/.test(k) ? 'child' : 'man', hip * K.bs]; else if (leg > 0 && !mounted && !/cart/.test(k)) H[k] = [/camel/.test(k) ? 'camel' : /donkey/.test(k) ? 'donkey' : /mule/.test(k) ? 'mule' : /sheep|goat/.test(k) ? 'sheep' : /dog/.test(k) ? 'dog' : /ox/.test(k) ? 'ox' : 'horse', leg * K.bs]; }
  const men = Object.values(H).filter(v => v[0] === 'man').map(v => v[1]).sort((a, b) => a - b), sh = men[men.length >> 1] || 1; // a man's hip height: the yardstick (a beast is measured to the top of its legs)
  const lim = { man: [.88, 1.13], child: [.5, .86], horse: [1.0, 1.55], camel: [1.3, 2.0], donkey: [.7, 1.15], mule: [.9, 1.4], ox: [.8, 1.4], sheep: [.33, .6], dog: [.3, .6] };
  for (const k in H) { const r = H[k][1] / sh, L = lim[H[k][0]]; if (r < L[0] || r > L[1]) out.push({ t: 'size-out-of-scale', x: 0, y: 0, s: k + ' (' + H[k][0] + ')', v: +r.toFixed(2) }); }
  for (const f of [G.player]) for (const ro of ['lead_gen', 'lead_cav', 'lead_inf', 'bear', 'bear_cav', 'inf', 'cav', 'gun']) for (const v of [0, 1]) { let g = null; try { g = armyFig(f, ro, v); } catch (e) { out.push({ t: 'figure-fails-to-build', x: 0, y: 0, s: ro, v: 0 }); continue; } for (const q of auditRigGeo('army:' + ro + v, g, 1)) out.push(q); }
  return out;
}
// ---- T9: the surfaces of a model. Shells turned inside out (lit from the wrong side), and faces lying in one plane on top of one another (they flicker).
function auditMesh(name, g) {
  const out = [], p = g.attributes.position, idx = g.index, n = idx ? idx.count / 3 : p.count / 3, key = new Map(), par = [], vid = new Int32Array(idx ? idx.count : p.count);
  const find = a => { while (par[a] !== a) { par[a] = par[par[a]]; a = par[a]; } return a; };
  for (let i = 0; i < vid.length; i++) { const v = idx ? idx.getX(i) : i, k = Math.round(p.getX(v) * 500) + '|' + Math.round(p.getY(v) * 500) + '|' + Math.round(p.getZ(v) * 500); let id = key.get(k); if (id == null) { id = par.length; par.push(id); key.set(k, id); } vid[i] = id; }
  for (let t = 0; t < n; t++) { const a = find(vid[t * 3]), b = find(vid[t * 3 + 1]), c = find(vid[t * 3 + 2]); par[b] = a; par[find(c)] = a; }
  const edges = new Map(), open = new Set(); for (let t = 0; t < n; t++) for (let e = 0; e < 3; e++) { const a = vid[t * 3 + e], b = vid[t * 3 + (e + 1) % 3], k = a < b ? a * 1e6 + b : b * 1e6 + a; edges.set(k, (edges.get(k) || 0) + 1); } for (const [k, c] of edges) if (c !== 2) open.add(find(Math.floor(k / 1e6)));
  const comp = new Map(), planes = new Map(), P = i => { const v = idx ? idx.getX(i) : i; return [p.getX(v), p.getY(v), p.getZ(v)]; };
  for (let t = 0; t < n; t++) { const A = P(t * 3), B = P(t * 3 + 1), C = P(t * 3 + 2), r = find(vid[t * 3]); let c = comp.get(r); if (!c) comp.set(r, c = { vol: 0, area: 0, n: 0, cx: 0, cy: 0, cz: 0 });
    const ux = B[0] - A[0], uy = B[1] - A[1], uz = B[2] - A[2], vx = C[0] - A[0], vy = C[1] - A[1], vz = C[2] - A[2], nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, ar = Math.hypot(nx, ny, nz) / 2;
    c.vol += (A[0] * (B[1] * C[2] - B[2] * C[1]) - A[1] * (B[0] * C[2] - B[2] * C[0]) + A[2] * (B[0] * C[1] - B[1] * C[0])) / 6; c.area += ar; c.n++; c.cx += A[0]; c.cy += A[1]; c.cz += A[2];
    if (ar < 1e-4) continue; const l = ar * 2, qx = Math.round(nx / l * 40), qy = Math.round(ny / l * 40), qz = Math.round(nz / l * 40), d = Math.round((nx * A[0] + ny * A[1] + nz * A[2]) / l * 250), pk = qx + ',' + qy + ',' + qz + ',' + d; let a = planes.get(pk); if (!a) planes.set(pk, a = []); a.push([r, A, B, C, ar]); }
  // shells whose faces look inward (a volume clearly negative for its surface)
  let inv = 0, ivA = 0; const bad = []; for (const [r, c] of comp) { if (c.n < 8 || open.has(r)) continue; const k = c.vol / Math.pow(c.area, 1.5); if (k < -.004) { inv++; ivA += c.area; bad.push(c.n + ' faces at ' + [c.cx, c.cy, c.cz].map(v => (v / c.n).toFixed(2)).join(',') + ' area ' + c.area.toFixed(2)); } } /* only closed shells have an inside */ if (inv) out.push({ t: 'shell-inside-out', x: 0, y: 0, s: name, v: inv, ex: bad.slice(0, 6) });
  // different parts sharing a plane and overlapping there
  let zf = 0; const ex = []; for (const a of planes.values()) { if (a.length < 2 || a.length > 400) continue; for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { if (a[i][0] === a[j][0]) continue; const T1 = a[i], T2 = a[j]; let ov = true; for (let ax = 0; ax < 3 && ov; ax++) { const lo1 = Math.min(T1[1][ax], T1[2][ax], T1[3][ax]), hi1 = Math.max(T1[1][ax], T1[2][ax], T1[3][ax]), lo2 = Math.min(T2[1][ax], T2[2][ax], T2[3][ax]), hi2 = Math.max(T2[1][ax], T2[2][ax], T2[3][ax]), ex = Math.min(hi1 - lo1, hi2 - lo2); if (ex > 1e-3 && Math.min(hi1, hi2) - Math.max(lo1, lo2) < ex * .35) ov = false; if (hi1 < lo2 - 1e-4 || hi2 < lo1 - 1e-4) ov = false; } if (ov && Math.min(T1[4], T2[4]) > .2) { zf++; if (ex.length < 2) ex.push([T1, T2].map(T => T.slice(1, 4).map(q => q.map(v => +v.toFixed(2)).join(',')).join(' ')).join(' || ')); } } }
  if (zf) out.push({ t: 'faces-in-one-plane', x: 0, y: 0, s: name, v: zf, ex });
  return out;
}
// no flagstaff grows out of a roof
function auditPole(p) {
  const m = CT.mesh[p], fg = CT.flag[p]; if (!m || !fg) return []; townDetail(p); const q = m.geometry.attributes.position, ix = m.geometry.index, N = ix ? ix.count : q.count, s = m.scale.x, x = (fg.position.x - m.position.x) / s + .013, z = (fg.position.z - m.position.z) / s + .021, base = CT.pole && CT.pole[p] ? CT.pole[p][1] / s : 0; // a hair off the middle, or a dome's very tip slips between its faces
  for (let t = 0; t < N; t += 3) { const v = [0, 1, 2].map(i => ix ? ix.getX(t + i) : t + i), X = v.map(i => q.getX(i) - x), Z = v.map(i => q.getZ(i) - z); if (Math.max(q.getY(v[0]), q.getY(v[1]), q.getY(v[2])) < base + .6) continue; const c = [0, 1, 2].map(i => X[i] * Z[(i + 1) % 3] - X[(i + 1) % 3] * Z[i]); if ((c[0] > 0 && c[1] > 0 && c[2] > 0) || (c[0] < 0 && c[1] < 0 && c[2] < 0)) return [{ t: 'flagstaff-through-roof', x: fg.position.x, y: fg.position.z, s: 'town:' + W.P[p].name, v: 1 }]; } return [];
}
// nothing in a town hangs in the air: its parts are joined where their boxes touch, and every such cluster must somewhere reach the ground (or the water, for boats)
function auditFloat(p) {
  const m = CT.mesh[p], g = m && townDetail(p); if (!g) return []; const q = g.attributes.position, ix = g.index, N = ix ? ix.count : q.count, key = new Map(), par = [], vid = new Int32Array(N), find = a => { while (par[a] !== a) { par[a] = par[par[a]]; a = par[a]; } return a; }, X = m.position.x, Y = m.position.y, Z = m.position.z, sx = m.scale.x;
  for (let i = 0; i < N; i++) { const v = ix ? ix.getX(i) : i, k = Math.round(q.getX(v) * 500) + '|' + Math.round(q.getY(v) * 500) + '|' + Math.round(q.getZ(v) * 500); let id = key.get(k); if (id == null) { id = par.length; par.push(id); key.set(k, id); } vid[i] = id; }
  for (let t = 0; t < N; t += 3) { const a = find(vid[t]); par[find(vid[t + 1])] = a; par[find(vid[t + 2])] = a; }
  const bx = new Map(); for (let i = 0; i < N; i++) { const v = ix ? ix.getX(i) : i, r = find(vid[i]), x = q.getX(v) * sx, y = q.getY(v) * sx, z = q.getZ(v) * sx; let b = bx.get(r); if (!b) bx.set(r, b = [x, y, z, x, y, z, 1e9]); if (x < b[0]) b[0] = x; if (y < b[1]) b[1] = y; if (z < b[2]) b[2] = z; if (x > b[3]) b[3] = x; if (y > b[4]) b[4] = y; if (z > b[5]) b[5] = z; const gap = y + Y - Math.max(0, hAt(X + x, Z + z)); if (gap < b[6]) b[6] = gap; }
  const B = [...bx.values()], E = .04, up = B.map((_, i) => i), fd = a => { while (up[a] !== a) { up[a] = up[up[a]]; a = up[a]; } return a; }, or = B.map((_, i) => i).sort((a, b) => B[a][0] - B[b][0]);
  for (let i = 0; i < or.length; i++) { const a = B[or[i]]; for (let j = i + 1; j < or.length; j++) { const b = B[or[j]]; if (b[0] > a[3] + E) break; if (b[1] > a[4] + E || b[4] < a[1] - E || b[2] > a[5] + E || b[5] < a[2] - E) continue; up[fd(or[j])] = fd(or[i]); } }
  const cl = new Map(); B.forEach((b, i) => { const r = fd(i); let c = cl.get(r); if (!c) cl.set(r, c = { gap: 1e9, n: 0, b }); c.n++; if (b[6] < c.gap) { c.gap = b[6]; c.b = b; } });
  const bad = [...cl.values()].filter(c => c.gap > .08).sort((a, b) => b.gap - a.gap); if (!bad.length) return []; const c = bad[0]; return [{ t: 'hangs-in-the-air', x: X + c.b[0], y: Z + c.b[2], s: 'town:' + W.P[p].name + ' (' + styleOf(W.P[p]) + ')', v: bad.length, ex: bad.slice(0, 4).map(c => c.n + ' parts gap ' + c.gap.toFixed(2) + ' box ' + c.b.slice(0, 6).map(v => v.toFixed(1)).join(',')) }];
}
function auditMeshes() {
  const out = []; LF.geo = LF.geo || lifeGeos(); for (const k in LF.geo) for (const v of auditMesh('life:' + k, LF.geo[k].geo)) out.push(v);
  for (const ro of ['lead_gen', 'lead_inf', 'bear', 'inf', 'cav', 'gun', 'drum', 'zurna']) for (const v of auditMesh('army:' + ro, armyFig(G.player, ro, 0))) out.push(v);
  for (let p = 5; p < W.P.length; p += 60) for (const v of auditMesh('siege:' + W.P[p].name, siegeGeo(p))) out.push(v);
  for (const c of ['az', 'st', 'ru', 'dg', 'ot', 'ge']) for (const v of auditMesh('camp:' + c, campGeo(c))) out.push(v);
  const seen = {}; for (let p = 0; p < W.P.length; p++) { const st = styleOf(W.P[p]) + '|' + (G.prov[p].pop >= 9 ? 'big' : 'small'); if ((seen[st] && !SIGHTS[W.P[p].key] && p % 6) || !CT.mesh[p]) continue; seen[st] = 1; for (const v of auditMesh('town:' + W.P[p].name + ' (' + st + ')', townDetail(p))) out.push(v); }
  for (const p in CT.mesh) for (const v of auditFloat(+p).concat(auditPole(+p))) out.push(v);
  for (const p in CT.mesh) townPlain(+p);
  { const done = new Set(); for (const k in PR.inst) { const g = PR.inst[k].userData.g ? PR.inst[k].userData.g[0] : PR.inst[k].geometry; if (done.has(g)) continue; done.add(g); for (const v of auditMesh('house:' + k.split('@')[0], g)) out.push(v); } }
  return out;
}
// every kind of building at every level in every style, most of which stand nowhere when a game begins. Changes the towns it tries: only for a page that is thrown away afterwards
function auditLevels(per) {
  const out = [], pick = {}; W.P.forEach((P, i) => { const s = styleOf(P); (pick[s] = pick[s] || []).push(i); });
  for (const st in pick) { const L = pick[st], N = Math.min(per || 6, L.length); for (let j = 0; j < N; j++) { const p = L[Math.floor(j * L.length / N)], lv = j % 3 + 1, b = G.prov[p].b; for (const k of ['faith', 'court', 'market', 'barracks', 'works', 'stable', 'school', 'mint', 'mission', 'fort']) b[k] = Math.min(lv, k === 'mint' || k === 'mission' ? 1 : 3); if (W.P[p].coast) b.port = Math.min(lv, 3); G.prov[p].pop = [6, 11, 16][lv - 1]; } }
  refreshCities(); for (const st in pick) { const L = pick[st], N = Math.min(per || 6, L.length); for (let j = 0; j < N; j++) { const p = L[Math.floor(j * L.length / N)]; for (const v of auditMesh('town:' + W.P[p].name + ' (' + st + ')', townDetail(p)).concat(auditFloat(p), auditPole(p))) { v.s += ' level ' + (j % 3 + 1); out.push(v); } } } return out;
}
// ---- T7: how the living behave. A recorder that watches every creature while the land runs, and a judgement at the end.
// The stride is worked out here from the walk as the shader draws it (hip swing over the half-cycle the foot is down), not from the game's own book-keeping.
function audStride(e) { const st = e.K.geo.userData.st || {}, pace = e.pace || 0; if (st.leg) { const a = .42 + .3 * pace; return 2 * (st.leg * .93) * (Math.sin(a) - Math.sin(-a)); } const a = .5 + .25 * pace; return 2 * ((st.hip || 5.15) * .96) * (Math.sin(a) - Math.sin(-a)); }
function motionStart() { AUD.mo = new Map(); AUD.moT = null; AUD.clock = {}; AUD.moN = 0; }
function motionStep(t) {
  const dt = AUD.moT == null ? 0 : (t - AUD.moT) / 1000; AUD.moT = t; AUD.moN++; if (!dt) return;
  for (const e of LF.list) { if (e.ghost || e.fly || e.sail || e.px == null) continue; let r = AUD.mo.get(e); if (!r) { AUD.mo.set(e, r = { kind: e.kind, x: e.px, y: e.py, hd: e.m.rotation.y, ph: e.ph, dist: 0, dph: 0, tm: 0, turn: 0, look: 0, lookN: 0, stops: 0, was: false, life: 0, x0: e.px, y0: e.py }); continue; }
    const ds = Math.hypot(e.px - r.x, e.py - r.y), hd = e.m.rotation.y; let dh = hd - r.hd; dh = Math.atan2(Math.sin(dh), Math.cos(dh)); r.life += dt;
    if (ds > 1e-5 && ds < 2) { if (e.rig && !e.graze) { r.dist += ds / e.m.scale.x; r.dph += e.ph - r.ph; r.tm += dt; } if (!r.was) r.stops++; r.was = true; } else r.was = false;
    if (r.life > .3 && !e.still) r.turn = Math.max(r.turn, Math.abs(dh) / dt);
    if (e.look && !(ds > 1e-5) && r.life > 2.5) { const L = e.look, th = Math.atan2((L.px != null ? L.px : L[0]) - e.px, (L.py != null ? L.py : L[1]) - e.py); let d = th - hd; d = Math.abs(Math.atan2(Math.sin(d), Math.cos(d))); r.look += d; r.lookN++; }
    r.x = e.px; r.y = e.py; r.hd = hd; r.ph = e.ph; r.e = e; }
  // marching in step like clockwork: two of a kind, close together, legs in the same phase
  if (AUD.moN % 10 === 0) for (let i = 0; i < LF.list.length; i++) for (let j = i + 1; j < LF.list.length; j++) { const a = LF.list[i], b = LF.list[j]; if (a.kind !== b.kind || !a.rig || a.graze || a.mvk < .5 || b.mvk < .5 || Math.hypot(a.px - b.px, a.py - b.py) > 4) continue; const d = Math.abs(Math.atan2(Math.sin(a.ph - b.ph), Math.cos(a.ph - b.ph))), k = a.kind + '@' + Math.round(a.px / 6) + ',' + Math.round(a.py / 6), c = AUD.clock[k] || (AUD.clock[k] = [0, 0, a]); c[0]++; if (d < .2) c[1]++; }
}
function motionEnd() {
  const out = [], add = (t, r, v) => out.push({ t, x: +r.x.toFixed(1), y: +r.y.toFixed(1), s: r.kind, v: +(+v).toFixed(2) }), beast = k => /camel|mule|donkey|flock|sheep|ox|cart/.test(k), human = e => e.K.rig && lifeMan(e.K);
  for (const [e, r] of AUD.mo) {
    if (r.tm > 1.5 && r.dist > 1) { const cyc = r.dph / 6.2832, got = r.dist / cyc, want = audStride(e), slip = Math.abs(got - want) / want; if (slip > .1) add('feet-slide', r, slip); const cad = cyc / r.tm, small = (e.K.geo.userData.st || {}).leg && e.K.geo.userData.st.leg < 3.2; if (cad < (human(e) ? .42 : .25) || cad > (small ? 5.4 : e.pace ? 3 : 1.45)) add(cad < 1 ? 'walks-in-slow-motion' : 'legs-too-fast', r, cad); }
    if (r.turn > 3.3) add('turns-with-a-jerk', r, r.turn);
    if (r.lookN > 5 && r.look / r.lookN > .45) add('not-facing-its-work', r, r.look / r.lookN);
    if (r.life > 8 && r.stops / r.life > .5) add('fidgets', r, r.stops / r.life);
  }
  for (const k in AUD.clock) { const c = AUD.clock[k]; if (c[0] >= 12 && c[1] / c[0] > .9) out.push({ t: 'in-step-like-clockwork', x: +c[2].px.toFixed(1), y: +c[2].py.toFixed(1), s: c[2].kind, v: +(c[1] / c[0]).toFixed(2) }); }
  // a beast with nobody to answer for it; work out of season
  for (const e of LF.list) { if (e.ghost || e.px == null) continue; if (beast(e.kind) && e.m.visible && !(e.kind === 'cart') && !LF.list.some(o => o !== e && o.K.rig && (human(o) || (o.K.geo.userData.an || []).some(a => a.k === 'hip')) && Math.hypot(o.px - e.px, o.py - e.py) < 14 && (o.pt === e.pt || (e.vill && o.vill === e.vill) || (e.town != null && o.town === e.town)))) out.push({ t: 'animal-without-keeper', x: +e.px.toFixed(1), y: +e.py.toFixed(1), s: e.kind, v: 0 });
    if (G.season === 3 && (e.work || (e.kind === 'flock' && e.vill))) out.push({ t: 'out-of-season', x: +e.px.toFixed(1), y: +e.py.toFixed(1), s: e.kind, v: 3 }); }
  return out;
}
