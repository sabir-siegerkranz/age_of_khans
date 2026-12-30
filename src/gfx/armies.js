'use strict';
// ===================== ARMY FIGURES =====================
const AR = { g: {}, geo: {}, pos: {}, spot: {} };
const SKIN = [.84, .66, .5], BREECH = [.22, .19, .16], SILVER = [.78, .8, .84], LEATHER = [.3, .2, .13];
function initArmies(scene) {
  AR.scene = scene; const fg = AR.flagGeo = new THREE.PlaneGeometry(10.6, 7, 10, 2); fg.translate(5.3 + .2, 0, 0);
  const pos = fg.attributes.position; for (let i = 0; i < pos.count; i++) pos.setZ(i, Math.sin(pos.getX(i) * .7) * .55 + Math.sin(pos.getY(i) * .6 + pos.getX(i) * .3) * .15); fg.computeVertexNormals();
  const fr = AR.fringeGeo = new THREE.PlaneGeometry(.5, 7, 1, 1); fr.translate(10.6 + .2 + .25, 0, Math.sin(10.8 * .7) * .55); AR.fringeMat = new THREE.MeshLambertMaterial({ color: 0xd8b24a, side: THREE.DoubleSide });
  const rg = AR.ringGeo = new THREE.RingGeometry(6.2, 7.5, 32); rg.rotateX(-Math.PI / 2); AR.ringMat = new THREE.MeshBasicMaterial({ color: 0xffe866, transparent: true, opacity: .9, depthWrite: false });
  AR.barGeo = new THREE.BoxGeometry(.8, 1, .8); AR.barGeo.translate(0, .5, 0); AR.barMat = new THREE.MeshLambertMaterial({ color: 0xf2e6c0 });
  AR.poleGeo = new THREE.CylinderGeometry(.13, .16, 1, 6); AR.poleGeo.translate(0, .5, 0); AR.poleMat = new THREE.MeshLambertMaterial({ color: 0x4a3320 }); AR.finGeo = new THREE.ConeGeometry(.34, 1.3, 6); AR.finGeo.translate(0, .65, 0);
}
function campGeo(cul) { // where an army rests: every people pitches its own way — khans' round pavilions, black goat-hair tents of the hills, felt yurts of the steppe, ridge tents in a line for the Russians, high striped pavilions for the Ottomans
  const kd = { st: 's', ru: 'r', dg: 'd', nc: 'd', ot: 't', ge: 'g' }[cul] || 'o', key = 'camp' + kd; if (AR.geo[key]) return AR.geo[key]; const mb = new MB();
  const guys = (x, z, r, h, k, n) => { for (let i = 0; i < n; i++) { const a = i / n * 6.283 + .5; mb.tube([x + Math.cos(a) * r, h, z + Math.sin(a) * r], [x + Math.cos(a) * r * 1.5, 0, z + Math.sin(a) * r * 1.5], .04, .04, 3, K_.wood); mb.box(x + Math.cos(a) * r * 1.5, 0, z + Math.sin(a) * r * 1.5, .12, .4, .12, K_.woodL); } };
  const pavilion = (x, z, k, wall, trim, stripes) => { const n = 12, r = 3.9 * k, h = 2.5 * k; for (let i = 0; i < n; i++) { const a0 = i / n * 6.2832, a1 = (i + 1) / n * 6.2832, c = stripes && i % 2 ? stripes : wall, P = (a, q, y) => [x + Math.cos(a) * q, y, z + Math.sin(a) * q]; if (i !== 2) mb.quad(P(a1, r, 0), P(a0, r, 0), P(a0, r * 1.05, h), P(a1, r * 1.05, h), c); mb.quad(P(a1, r * 1.16, h - .1), P(a0, r * 1.16, h - .1), P(a0, r * .5, h + 1.9 * k), P(a1, r * .5, h + 1.9 * k), shade(c, .95)); mb.tri(P(a1, r * .5, h + 1.9 * k), P(a0, r * .5, h + 1.9 * k), [x, h + 4.6 * k, z], shade(c, .9)); mb.quad(P(a1, r * 1.17, h - .55 * k), P(a0, r * 1.17, h - .55 * k), P(a0, r * 1.17, h - .08), P(a1, r * 1.17, h - .08), i % 2 ? trim : shade(trim, .8)); }
    mb.cyl(x, 0, z, r * .9, .06, 10, [.5, .16, .16]); mb.cyl(x, 0, z, .14, h + 4.4 * k, 6, K_.wood); mb.ball(x, h + 4.75 * k, z, .26 * k, .3 * k, .26 * k, K_.gold, 7); guys(x, z, r * 1.12, h, k, 8); };
  const ridge = (x, z, ang, w, l, h, c, open) => { const ca = Math.cos(ang), sa = Math.sin(ang), T = (u, y, v) => [x + u * ca + v * sa, y, z - u * sa + v * ca]; for (const sd of [-1, 1]) { mb.quad(T(sd * w, 0, -l), T(sd * w, 0, l), T(0, h, l), T(0, h, -l), sd > 0 ? c : shade(c, .9)); } mb.tri(T(-w, 0, -l), T(0, h, -l), T(w, 0, -l), shade(c, .8)); if (!open) mb.tri(T(-w, 0, l), T(w, 0, l), T(0, h, l), shade(c, .85)); mb.tube(T(0, h - .02, -l - .3), T(0, h - .02, l + .3), .09, .09, 5, K_.wood); for (const e of [-1, 1]) mb.tube(T(0, 0, e * (l + .05)), T(0, h, e * (l + .05)), .09, .08, 5, K_.wood); };
  const yurt = (x, z, k) => { mb.cyl(x, 0, z, 4.2 * k, 2.8 * k, 14, [.82, .78, .7]); mb.cyl(x, 2.8 * k, z, 4.35 * k, 2.1 * k, 14, [.72, .68, .6], 1.0 * k); mb.cyl(x, 4.9 * k, z, 1.05 * k, .3, 10, K_.wood, 1.0 * k, K_.dark); for (const y of [.7, 1.9]) mb.cyl(x, y * k, z, 4.25 * k, .16, 14, [.5, .26, .2]); for (let i = 0; i < 7; i++) { const a = i * .898; mb.tube([x + Math.cos(a) * 4.3 * k, 2.8 * k, z + Math.sin(a) * 4.3 * k], [x + Math.cos(a) * 1.1 * k, 4.95 * k, z + Math.sin(a) * 1.1 * k], .05, .05, 3, [.4, .3, .22]); } mb.box(x, 0, z + 4.25 * k, 1.7 * k, 2.4 * k, .2, [.6, .2, .16]); mb.box(x, .2, z + 4.38 * k, 1.2 * k, 1.9 * k, .06, [.75, .55, .25]); };
  if (kd === 's') { yurt(10, -4, 1); yurt(-11.5, -7, .85); yurt(3.5, -13, .8); for (const q of [[-3, 6], [-5, 6]]) mb.box(q[0], 0, q[1], .14, 1.7, .14, K_.wood); mb.tube([-5.2, 1.5, 6], [-2.8, 1.5, 6], .07, .07, 4, K_.woodL); }
  else if (kd === 'r') { for (let i = 0; i < 4; i++) ridge(-11 + i * 6.6, -9 - (i % 2) * .5, 0, 2.3, 2.9, 3.6, [.9, .89, .84], i === 1); pavilion(11, -1, .72, [.86, .87, .84], [.2, .36, .28]); for (let i = 0; i < 2; i++) { mb.cyl(-10 + i * 1.6, 0, 1.5, .55, 1.3, 9, [.75, .2, .16], .55, [.88, .84, .74]); mb.cyl(-10 + i * 1.6, .1, 1.5, .58, .12, 9, K_.white, .58); } }
  else if (kd === 'd') { const c = [.32, .26, .22]; ridge(9.5, -4.5, .5, 3.4, 3.8, 2.9, c, 1); ridge(-11, -6.5, -.4, 3.2, 3.4, 2.7, shade(c, 1.25), 1); ridge(2.5, -13, .1, 3.0, 3.2, 2.6, c, 1); for (let i = 0; i < 3; i++) mb.ball(6.2 + i * 1.1, .4, -.4 + (i % 2) * .8, .7, .35, .5, [[.34, .22, .16], [.5, .16, .14], [.24, .22, .2]][i], 7); }
  else if (kd === 't') { pavilion(10, -5, 1.05, [.88, .84, .74], K_.gold, [.66, .16, .16]); pavilion(-11.5, -7, .82, [.88, .84, .74], K_.gold, [.2, .42, .3]); ridge(2.5, -13, .1, 2.8, 3.2, 3.6, [.84, .8, .7], 1); mb.box(-6.8, 0, -.5, .12, 6.4, .12, K_.wood); mb.ball(-6.8, 6.5, -.5, .3, .3, .3, K_.gold, 7); for (let i = 0; i < 6; i++) mb.tube([-6.8 + Math.cos(i * 1.05) * .12, 6.2, -.5 + Math.sin(i * 1.05) * .12], [-6.8 + Math.cos(i * 1.05) * .42, 4.7, -.5 + Math.sin(i * 1.05) * .42], .09, .02, 4, i % 2 ? [.6, .1, .1] : [.14, .1, .09]); } // a horsetail standard before the pasha
  else { const g = kd === 'g'; pavilion(10, -4.5, 1, g ? [.86, .84, .78] : [.86, .78, .62], g ? [.56, .14, .18] : [.62, .18, .18]); pavilion(-11.5, -7, .8, g ? [.8, .78, .72] : [.8, .72, .58], g ? [.56, .14, .18] : [.2, .36, .46]); ridge(3.2, -13, .1, 2.8, 3.2, 3.4, [.78, .7, .56], 1); mb.box(6, 0, 1.2, 4.4, .1, 3.0, [.5, .12, .14]); mb.box(6, .1, 1.2, 3.5, .03, 2.2, [.2, .26, .46]); mb.ball(4.6, .4, 1.6, .5, .3, .3, [.7, .55, .2], 6); } // a carpet spread before the khan's tent
  // the fire and its kettle, muskets stacked, a barrel, chests, a pack saddle
  for (let i = 0; i < 3; i++) { const a = i * 2.09; mb.tube([8.5 + Math.cos(a) * 1.4, 0, 6 + Math.sin(a) * 1.4], [8.5, 3.6, 6], .08, .08, 4, K_.wood); mb.tube([8.5 + Math.cos(a) * 1.1, .15, 6 + Math.sin(a) * 1.1], [8.5 - Math.cos(a) * .6, .3, 6 - Math.sin(a) * .6], .2, .2, 5, [.25, .18, .12]); } for (let i = 0; i < 9; i++) { const a = i * .698; mb.ball(8.5 + Math.cos(a) * 1.6, .16, 6 + Math.sin(a) * 1.6, .28, .2, .26, K_.stoneD, 5); } mb.ball(8.5, 1.7, 6, .75, .6, .75, [.15, .14, .14], 8); mb.ball(8.5, .55, 6, .6, .55, .6, [1, .55, .15], 6); mb.ball(8.5, .9, 6, .3, .6, .3, [1, .85, .3], 5);
  for (const [X, Z] of [[-7, 3], [-10, 4.6]]) for (let i = 0; i < 5; i++) { const a = i * 1.257 + .4; mb.tube([X + Math.cos(a) * 1.2, 0, Z + Math.sin(a) * 1.2], [X - Math.cos(a) * .2, 5.6, Z - Math.sin(a) * .2], .11, .06, 5, K_.wood); }
  mb.cyl(12.6, 0, 6.5, .7, 1.1, 9, K_.wood, .7, K_.woodL); mb.cyl(12.6, .3, 6.5, .73, .1, 9, [.3, .3, .32], .73); mb.box(13.6, 0, 4.4, 1.6, 1, 1.1, K_.woodL, K_.wood); mb.box(13.6, .45, 4.97, .24, .24, .06, K_.bronze);
  return AR.geo[key] = mb.geo();
}
function armyGroup(id, a, lv) {
  let g = AR.g[id]; const f = a.f, L = armyLayout(a, lv), key = f + L.key + GFX.q + figWhen(f), lo = L.lv >= 2;
  if (g && g.userData.key === key) return g;
  // a closer look asks for finer figures. While they are being modelled, one to a frame, the army stands as it stood; one out of sight waits its turn
  if (g && !AR.sync && g.userData.f === f) { if (AR.pos0 && Math.hypot(g.position.x - V.tx, g.position.z - V.tz) > V.dist * 1.6 + 70) return g; const sd = (id.charCodeAt(1) + id.length * 7) % 4, n = [[L.lead, sd], [L.bear, sd]]; if (L.lv > 0 && L.ni) n.push(['drum', sd], ['zurna', sd + 1], ['zurna', sd + 2]); for (let v = 0; v < 5; v++) { if (L.ni) n.push(['inf', v, lo]); if (v < 3 && L.nc > v) n.push(['cav', v, lo]); } if (L.ng) n.push(['gun', 0]);
    for (const q of n) if (!figReady(f, q[0], q[1], q[2])) { if (AR.made !== AR.frame) { AR.made = AR.frame; armyFig(f, q[0], q[1], q[2]); } reqDraw(); return g; } }
  if (g) { (AR.g0 || (AR.g0 = {}))[id] = g.userData; AR.scene.remove(g); }
  g = AR.g[id] = new THREE.Group(); const seed = (id.charCodeAt(1) + id.length * 7) % 4, rigs = [], ranks = [], M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Pp = new THREE.Vector3();
  const blob = (x, z, rx, rz, rank) => { const sh = blobShadow(rx, rz); if (sh) { sh.position.x = x; sh.position.z = z; g.add(sh); if (rank) ranks.push(sh); } };
  const one = (role, v, x, z, sc, rank) => { const m = rigMesh(armyFig(f, role, v)); m.position.set(x, 0, z); m.scale.setScalar(sc); g.add(m); rigs.push(m); if (rank) ranks.push(m); const mt = role.includes('gen') || role.includes('cav'); blob(x, z, mt ? 2.6 * sc : 2 * sc, mt ? 5 * sc : 2 * sc, rank); return m; };
  const many = (role, v, spots, sc) => { if (!spots.length) return; const geo = armyFig(f, role, v, lo), m = new THREE.InstancedMesh(geo, GFX.fmat, spots.length); spots.forEach((p, i) => { const k = sc * (.94 + ((i * 7 + seed * 3) % 10) / 80); const dl = FACTIONS[f][3] === 'ru' || figSarbaz(f) ? .25 : 1, jx = (nhash(i * 3 + v, seed + 5) - .5) * dl, jz = (nhash(i + 11, seed * 7 + v) - .5) * dl, jr = (nhash(i * 7 + 2, v + seed) - .5) * dl; Q.setFromAxisAngle(_UPV, jr * .3); S.set(k, k, k); Pp.set(p[0] + jx * .8, 0, p[1] + jz * 1.0); /* a levy keeps its ranks, but no ruler was laid along them; drilled foot stands straighter */ M4.compose(Pp, Q, S); m.setMatrixAt(i, M4); const tn = .86 + ((i * 37 + seed * 11) % 17) / 17 * .24; m.setColorAt(i, _tc.setRGB(tn * (1 + ((i * 13) % 7 - 3) * .012), tn, tn * (1 - ((i * 13) % 7 - 3) * .014))); }); m.instanceMatrix.needsUpdate = true; m.castShadow = true; m.computeBoundingSphere(); m.boundingSphere.radius += 14; rigHooks(m); m.userData.sc = sc; g.add(m); rigs.push(m); ranks.push(m); };
  const mounted = L.bear === 'bear_cav'; one(L.lead, seed, 0, 2.5, 1, 0); one(L.bear, seed, -5.2, -.6, .95, 0); // the standard is carried a pace behind and to the side, and flies clear above the leader's head
  const px = -5.2 + 1.5 * .95, pz = -.6 + 1.05 * .95, poleH = mounted ? 27 : 25, pole = new THREE.Mesh(AR.poleGeo, AR.poleMat); pole.position.set(px, mounted ? 3 : 0, pz); pole.scale.y = poleH - (mounted ? 3 : 0); pole.castShadow = true; g.add(pole);
  if (L.lv > 0 && L.ni) { one('drum', seed, 5.0, -.4, .86, 1); one('zurna', seed + 1, 7.4, -.4, .86, 1); if (L.lv > 1 && L.ni > 30) one('zurna', seed + 2, 9.6, -.4, .86, 1); } // the band stands on the leader's other hand
  // ranks: foot in files four abreast, horse on the wings, the gun at the tail
  const iV = [[], [], [], [], []], cA = [], cB = [], cC = []; for (let i = 0; i < L.ni; i++) { const row = (i / L.cols) | 0, c = i % L.cols, inRow = Math.min(L.cols, L.ni - row * L.cols), x = (c - (inRow - 1) / 2) * 3.3 + (row % 2 ? .5 : 0), z = -3.6 - row * 4; iV[(nhash(i, seed + 3) * 5) | 0].push([x, z]); }
  const back = -3.6 - L.rows * 4; for (let i = 0; i < L.nc; i++) { const side = i % 2 ? 1 : -1, r = (i / 2) | 0, col = r % L.wing, rk = (r / L.wing) | 0; [cA, cB, cC][(i * 2 + ((i / 5) | 0)) % 3].push(L.ni ? [side * (L.half + 4.5 + col * 3.8 + (L.lv ? 0 : rk * 1.5)), -2 - rk * 6.5] : [side * (3 + col * 3.8 + (L.lv ? 0 : rk * 3.6)), -5 - rk * 6]); }
  iV.forEach((q, v) => many('inf', v, q, .84)); many('cav', 0, cA, .86); many('cav', 1, cB, .86); many('cav', 2, cC, .86);
  for (let j = 0; j < L.ng; j++) one('gun', 0, (L.ni ? 0 : 5) + (j - (L.ng - 1) / 2) * 7.5, back - 3, .9, 1);
  if (L.ni) blob(0, -3.6 - L.rows * 2 + 2, L.half + 6, L.rows * 2.4 + 1.5, 1); for (const p of cA.concat(cB, cC)) blob(p[0], p[1], 2.3, 4.4, 1);
  const pivot = new THREE.Group(); pivot.position.set(px, poleH - 4, pz); const flag = new THREE.Mesh(AR.flagGeo, flagMatOf(f)); flag.castShadow = true; pivot.add(flag); pivot.add(new THREE.Mesh(AR.fringeGeo, AR.fringeMat));
  const fin = new THREE.Mesh(AR.finGeo, a.gen ? AR.fringeMat : AR.barMat); fin.position.set(0, 4, 0); pivot.add(fin);
  const bar = new THREE.Mesh(AR.barGeo, AR.barMat); bar.position.set(-1, -3.6, 0); bar.visible = L.lv < 2; /* the tally of its strength is for the far view; near by one sees the men */ pivot.add(bar); g.add(pivot);
  const ring = new THREE.Mesh(AR.ringGeo, AR.ringMat); ring.position.y = .4; ring.visible = false; g.add(ring);
  const camp = new THREE.Mesh(campGeo(FACTIONS[f][3]), GFX.pmat); camp.castShadow = true; camp.visible = false; g.add(camp);
  g.userData = { key, f, pivot, ring, bar, camp, rigs, ranks, ph: seed * 1.7, mv: 0, cav: mounted, hw: L.hw }; { const o = AR.g0 && AR.g0[id]; if (o) { g.userData.dist = o.dist; g.userData.lx = o.lx; g.userData.lz = o.lz; g.userData.mv = o.mv; } } AR.scene.add(g); return g;
}
const _UPV = new THREE.Vector3(0, 1, 0), _tc = new THREE.Color();
const AR_PACE = .8; // on the march the men go at a run, the horses at a canter
// the speed at which a column covers the map: as fast as its men can run at the size they are drawn
function armyPace() { return clamp(4 * 5.15 * .96 * Math.sin(RIG_SW(AR_PACE)) * (AR.k || .5) * .8 * 2.7, 6, 40); }
// trees where the ranks would be: an army draws up in the open. Most weight goes to the ground it covers when seen from close by, just off the wall
function treesAt(x, y, an) { const sa = Math.sin(an), ca = Math.cos(an); let n = 0; for (let d = -1; d <= 9; d += 2.5) for (let s = -6; s <= 6; s += 3) if (treeHit(x + sa * d + ca * s, y + ca * d - sa * s, 1.4)) n++;
  for (let d = -4.6; d <= 3; d += .8) for (let s = -4.8; s <= 4.8; s += .8) if (treeHit(x + sa * d + ca * s, y + ca * d - sa * s, .5)) n += 2; return n; }
// houses of a neighbouring village where the ranks would stand, near and far
function housesAt(x, y, an) { const sa = Math.sin(an), ca = Math.cos(an); let n = 0; for (let d = -4.6; d <= 11; d += 1.2) { const w = d < -2.8 ? 4.8 : 7; for (let s = -w; s <= w; s += 1.2) if (occHit(x + sa * d + ca * s, y + ca * d - sa * s, .5, OK_.bld | OK_.wall)) n++; } return n; }
function updateArmies(now) {
  if (!G) return; AR.frame = (AR.frame | 0) + 1; AR.pos0 = 1; const seen = {}, k = clamp(V.dist / 190, .18, 3.2), stack = {}, yaw = V.yaw, lvNow = k < .24 ? 3 : k < .38 ? 2 : k < .62 ? 1 : 0; if (AR.lv == null || Math.abs(k - (AR.lvK || 0)) > .03 || lvNow < AR.lv) { if (lvNow !== AR.lv) AR.lvK = k; AR.lv = lvNow; } const lv = AR.lv; AR.pos = {}; AR.k = k;
  const place = (id, a, x, y, hd, moving) => {
    let cav = 0, art = 0; const n = a.units.length; for (const u of a.units) { const c = UNITS[u.t].c; if (c === 'cav') cav++; else if (c === 'art') art++; }
    const g = armyGroup(id, a, lv), gy = gAt(x, y), U = g.userData;
    g.position.set(x, gy, y); g.scale.setScalar(k * .8);
    const th = hd != null ? hd : yaw + .5; g.rotation.y = th; U.pivot.rotation.y = yaw - th + (GFX.anim ? Math.sin(now / 480 + x) * .18 : 0);
    const dt = Math.min(.1, Math.max(0, (now - (U.t || now)) / 1000)); U.t = now; U.mv += ((moving ? 1 : 0) - U.mv) * Math.min(1, dt * 6); if (U.lx != null) { const ds = Math.hypot(x - U.lx, y - U.lz); if (ds < 12) U.dist = (U.dist || 0) + ds / (k * .8); } U.lx = x; U.lz = y; // the column's legs keep time with the ground it covers
    const camped = !moving && a.city == null && !!G.armies[id], far = V.dist > 520 || Math.hypot(x - V.tx, y - V.tz) > V.dist * 2.2 + 160;
    for (const m of U.rigs) { const st = m.userData.stride || (m.userData.stride = rigStride(m.geometry, AR_PACE)); m.userData.gait.set(U.ph = (U.dist || 0) / (st * (m.userData.sc || m.scale.x)) * 6.2832, U.mv, now / 1000, AR_PACE); }
    if (moving && !far && now - (U.dT || 0) > (U.cav ? 170 : 260)) { U.dT = now; const bk = (2 + Math.random() * 9) * k * .8; dustPuff(x - Math.sin(th) * bk, gy, y - Math.cos(th) * bk, (U.cav ? 5.5 : 4) * k, now); }
    for (const m of U.ranks) m.visible = !far && !(camped && U.mv < .05);
    U.camp.visible = camped && U.mv < .05;
    U.ring.visible = id === V.army; U.bar.scale.y = Math.max(.4, n / 20 * 7);
    seen[id] = 1; AR.pos[id] = [x, gy, y];
  };
  for (const id in G.armies) {
    const a = G.armies[id], an = anims[id]; let x = a.x, y = a.y, hd = null, mv = false;
    if (an) { const p = animPos(an, now); x = p[0]; y = p[1]; hd = p[3]; mv = true; if (p[2]) delete anims[id]; }
    else if (a.city != null) { // drawn up outside the walls, on dry and fairly level ground
      const R = wallMax(a.city) + 2.2 + 8 * k, i = stack[a.city] = (stack[a.city] || 0) + 1, R0 = wallMax(a.city) + 7, a0 = .95 + (i - 1) * .8 * (i % 2 ? 1 : -1); let best = a0, bs = -1e9;
      const ck = AR.spot[a.city + '|' + i]; let off = 0; if (ck != null) { best = ck[0]; off = ck[1]; } else { for (const e of [0, 2.5, 5]) { if (e && bs > -25) break; for (let t = 0; t < 40; t++) { const an = a0 + (t % 2 ? -1 : 1) * Math.ceil(t / 2) * .15, px = W.P[a.city].x + Math.sin(an) * (R0 + e), py = W.P[a.city].y + Math.cos(an) * (R0 + e), h0 = hAt(px, py), h1 = hAt(px - Math.sin(an + .5) * 5, py - Math.cos(an + .5) * 5), sc = (h0 > .8 ? 0 : -100) + (h1 > .8 ? 0 : -60) + (hAt(px + Math.sin(an) * 7, py + Math.cos(an) * 7) > .6 ? 0 : -80) - Math.abs(h0 - h1) * 4 - t * .6 - (occHit(px, py, 2.6, OK_.bld | OK_.wall | OK_.yard) ? 200 : 0) - (onMarket(W.P[a.city], px, py) ? 300 : 0) - (riverD(px, py) < 1.5 ? 60 : 0) - treesAt(px, py, an) * 9 - housesAt(px, py, an) * 25; if (sc - e * 2 > bs) { bs = sc - e * 2; best = an; off = e; } } } AR.spot[a.city + '|' + i] = [best, off]; } // hemmed in on every side, it draws up a little farther from the walls
      x = W.P[a.city].x + Math.sin(best) * (R + off); y = W.P[a.city].y + Math.cos(best) * (R + off); if (lv > 0) hd = best + Math.PI; } // drawn up before the town, facing it: the ranks stand away from the wall behind their leader
    else { const key = 'f' + Math.round(x) + '|' + Math.round(y); let sp = AR.spot[key]; if (sp === undefined) { const mk = OK_.bld | OK_.wall | OK_.yard; sp = AR.spot[key] = occHit(x, y, 2.4, mk) ? siteNear(x, y, 2.4, 10, { mask: mk, river: .2, dry: .6 }) : null; } if (sp) { x = sp[0]; y = sp[1]; } } // an army halts beside a village, not on its roofs
    place(id, a, x, y, hd, mv);
  }
  for (const id in anims) if (!G.armies[id]) { const an = anims[id], p = animPos(an, now); if (p[2] || !an.ghost) { delete anims[id]; continue; } place(id, { f: an.ghost.f, units: an.ghost.units || [], gen: an.ghost.gen }, p[0], p[1], p[3], true); }
  for (const id in AR.g) if (!seen[id]) { AR.scene.remove(AR.g[id]); delete AR.g[id]; }
}
