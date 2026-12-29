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
function campGeo(cul) { // tents, a fire and stacked muskets: shown while an army rests in the field
  const key = 'camp' + (cul === 'st' ? 's' : cul === 'ru' ? 'r' : 'o'); if (AR.geo[key]) return AR.geo[key]; const mb = new MB(), cv = cul === 'ru' ? [.9, .9, .86] : [.86, .8, .68], tp = cul === 'st' ? [.7, .68, .62] : cul === 'ru' ? [.82, .82, .78] : [.62, .2, .2];
  const tent = (x, z, k) => { if (cul === 'st') { mb.cyl(x, 0, z, 4.4 * k, 3 * k, 12, [.8, .78, .72]); mb.cone(x, 3 * k, z, 4.6 * k, 2.4 * k, 12, tp); mb.cyl(x, 5.2 * k, z, .8 * k, .3, 8, K_.dark); mb.box(x, 0, z + 4.3 * k, 1.5 * k, 2.6 * k, .2, [.55, .2, .2]); } else if (cul === 'ru') { mb.tri([x - 3 * k, 0, z + 3.4 * k], [x + 3 * k, 0, z + 3.4 * k], [x, 4.6 * k, z + 3.4 * k], cv); mb.tri([x + 3 * k, 0, z - 3.4 * k], [x - 3 * k, 0, z - 3.4 * k], [x, 4.6 * k, z - 3.4 * k], cv); mb.quad([x - 3 * k, 0, z - 3.4 * k], [x - 3 * k, 0, z + 3.4 * k], [x, 4.6 * k, z + 3.4 * k], [x, 4.6 * k, z - 3.4 * k], cv); mb.quad([x + 3 * k, 0, z + 3.4 * k], [x + 3 * k, 0, z - 3.4 * k], [x, 4.6 * k, z - 3.4 * k], [x, 4.6 * k, z + 3.4 * k], shade(cv, .9)); mb.box(x, 0, z + 3.45 * k, 1.2 * k, 2.6 * k, .1, K_.dark); } else { mb.cyl(x, 0, z, 3.8 * k, 2.4 * k, 10, cv, 4 * k); mb.cone(x, 2.4 * k, z, 4.3 * k, 3.8 * k, 10, shade(cv, .94)); mb.cyl(x, 2.3 * k, z, 4.05 * k, .35 * k, 10, tp, 4.3 * k); mb.cone(x, 6.1 * k, z, .3, 1.2, 5, K_.gold); mb.box(x, 0, z + 3.9 * k, 1.6 * k, 2.2 * k, .2, K_.dark); for (let i = 0; i < 5; i++) { const a = i * 1.257 + .5; mb.tube([x + Math.cos(a) * 4.1 * k, 2.4 * k, z + Math.sin(a) * 4.1 * k], [x + Math.cos(a) * 6 * k, 0, z + Math.sin(a) * 6 * k], .04, .04, 3, K_.wood); } } };
  tent(10, -4, 1); tent(-11.5, -7, .85); tent(4, -13, .8);
  for (let i = 0; i < 3; i++) { const a = i * 2.09; mb.tube([8.5 + Math.cos(a) * 1.4, 0, 5 + Math.sin(a) * 1.4], [8.5, 3.6, 5], .08, .08, 4, K_.wood); mb.tube([8.5 + Math.cos(a) * 1.1, .15, 5 + Math.sin(a) * 1.1], [8.5 - Math.cos(a) * .6, .3, 5 - Math.sin(a) * .6], .2, .2, 5, [.25, .18, .12]); } mb.ball(8.5, 1.7, 5, .75, .6, .75, [.15, .14, .14], 7); mb.ball(8.5, .55, 5, .6, .55, .6, [1, .55, .15], 6); mb.ball(8.5, .9, 5, .3, .6, .3, [1, .85, .3], 5);
  for (let i = 0; i < 3; i++) { const a = i * 2.09 + .4; mb.tube([-7 + Math.cos(a) * 1.3, 0, 3 + Math.sin(a) * 1.3], [-7, 5.6, 3], .11, .07, 4, K_.wood); } mb.cyl(11.5, 0, 6.5, .7, 1.1, 8, K_.wood, .7); mb.box(13, 0, 5, 1.6, 1, 1.1, K_.woodL, K_.wood);
  return AR.geo[key] = mb.geo();
}
function armyGroup(id, a, lv) {
  let g = AR.g[id]; const f = a.f, L = armyLayout(a, lv), key = f + L.key + GFX.q, lo = L.lv >= 2;
  if (g && g.userData.key === key) return g;
  if (g) { (AR.g0 || (AR.g0 = {}))[id] = g.userData; AR.scene.remove(g); }
  g = AR.g[id] = new THREE.Group(); const seed = (id.charCodeAt(1) + id.length * 7) % 4, rigs = [], ranks = [], M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = new THREE.Vector3(), Pp = new THREE.Vector3();
  const blob = (x, z, rx, rz, rank) => { const sh = blobShadow(rx, rz); if (sh) { sh.position.x = x; sh.position.z = z; g.add(sh); if (rank) ranks.push(sh); } };
  const one = (role, v, x, z, sc, rank) => { const m = rigMesh(armyFig(f, role, v)); m.position.set(x, 0, z); m.scale.setScalar(sc); g.add(m); rigs.push(m); if (rank) ranks.push(m); const mt = role.includes('gen') || role.includes('cav'); blob(x, z, mt ? 2.6 * sc : 2 * sc, mt ? 5 * sc : 2 * sc, rank); return m; };
  const many = (role, v, spots, sc) => { if (!spots.length) return; const geo = armyFig(f, role, v, lo), m = new THREE.InstancedMesh(geo, GFX.fmat, spots.length); spots.forEach((p, i) => { const k = sc * (.94 + ((i * 7 + seed * 3) % 10) / 80); Q.setFromAxisAngle(_UPV, ((i * 13) % 7 - 3) * .02); S.set(k, k, k); Pp.set(p[0], 0, p[1]); M4.compose(Pp, Q, S); m.setMatrixAt(i, M4); const tn = .86 + ((i * 37 + seed * 11) % 17) / 17 * .24; m.setColorAt(i, _tc.setRGB(tn * (1 + ((i * 13) % 7 - 3) * .012), tn, tn * (1 - ((i * 13) % 7 - 3) * .014))); }); m.instanceMatrix.needsUpdate = true; m.castShadow = true; m.computeBoundingSphere(); m.boundingSphere.radius += 14; rigHooks(m); m.userData.sc = sc; g.add(m); rigs.push(m); ranks.push(m); };
  const mounted = L.bear === 'bear_cav'; one(L.lead, seed, 0, 2.5, 1, 0); one(L.bear, seed, -5.2, -.6, .95, 0); // the standard is carried a pace behind and to the side, and flies clear above the leader's head
  const px = -5.2 + 1.5 * .95, pz = -.6 + 1.05 * .95, poleH = mounted ? 27 : 25, pole = new THREE.Mesh(AR.poleGeo, AR.poleMat); pole.position.set(px, mounted ? 3 : 0, pz); pole.scale.y = poleH - (mounted ? 3 : 0); pole.castShadow = true; g.add(pole);
  if (L.lv > 0 && L.ni) { one('drum', seed, 5.0, -.4, .86, 1); one('zurna', seed + 1, 7.4, -.4, .86, 1); if (L.lv > 1 && L.ni > 30) one('zurna', seed + 2, 9.6, -.4, .86, 1); } // the band stands on the leader's other hand
  // ranks: foot in files four abreast, horse on the wings, the gun at the tail
  const iA = [], iB = [], iC = [], cA = [], cB = [], cC = []; for (let i = 0; i < L.ni; i++) { const row = (i / L.cols) | 0, c = i % L.cols, inRow = Math.min(L.cols, L.ni - row * L.cols), x = (c - (inRow - 1) / 2) * 3.3 + (row % 2 ? .5 : 0), z = -3.6 - row * 4; [iA, iB, iC][(i * 2 + row) % 3].push([x, z]); }
  const back = -3.6 - L.rows * 4; for (let i = 0; i < L.nc; i++) { const side = i % 2 ? 1 : -1, r = (i / 2) | 0, col = r % L.wing, rk = (r / L.wing) | 0; [cA, cB, cC][(i * 2 + ((i / 5) | 0)) % 3].push(L.ni ? [side * (L.half + 4.5 + col * 3.8 + (L.lv ? 0 : rk * 1.5)), -2 - rk * 6.5] : [side * (3 + col * 3.8 + (L.lv ? 0 : rk * 3.6)), -5 - rk * 6]); }
  many('inf', 0, iA, .84); many('inf', 1, iB, .84); many('inf', 2, iC, .84); many('cav', 0, cA, .86); many('cav', 1, cB, .86); many('cav', 2, cC, .86);
  for (let j = 0; j < L.ng; j++) one('gun', 0, (L.ni ? 0 : 5) + (j - (L.ng - 1) / 2) * 7.5, back - 3, .9, 1);
  if (L.ni) blob(0, -3.6 - L.rows * 2 + 2, L.half + 6, L.rows * 2.4 + 1.5, 1); for (const p of cA.concat(cB, cC)) blob(p[0], p[1], 2.3, 4.4, 1);
  const pivot = new THREE.Group(); pivot.position.set(px, poleH - 4, pz); const flag = new THREE.Mesh(AR.flagGeo, flagMatOf(f)); flag.castShadow = true; pivot.add(flag); pivot.add(new THREE.Mesh(AR.fringeGeo, AR.fringeMat));
  const fin = new THREE.Mesh(AR.finGeo, a.gen ? AR.fringeMat : AR.barMat); fin.position.set(0, 4, 0); pivot.add(fin);
  const bar = new THREE.Mesh(AR.barGeo, AR.barMat); bar.position.set(-1, -3.6, 0); pivot.add(bar); g.add(pivot);
  const ring = new THREE.Mesh(AR.ringGeo, AR.ringMat); ring.position.y = .4; ring.visible = false; g.add(ring);
  const camp = new THREE.Mesh(campGeo(FACTIONS[f][3]), GFX.pmat); camp.castShadow = true; camp.visible = false; g.add(camp);
  g.userData = { key, pivot, ring, bar, camp, rigs, ranks, ph: seed * 1.7, mv: 0, cav: mounted, hw: L.hw }; { const o = AR.g0 && AR.g0[id]; if (o) { g.userData.dist = o.dist; g.userData.lx = o.lx; g.userData.lz = o.lz; g.userData.mv = o.mv; } } AR.scene.add(g); return g;
}
const _UPV = new THREE.Vector3(0, 1, 0), _tc = new THREE.Color();
const AR_PACE = .8; // on the march the men go at a run, the horses at a canter
// the speed at which a column covers the map: as fast as its men can run at the size they are drawn
function armyPace() { return clamp(4 * 5.15 * .96 * Math.sin(RIG_SW(AR_PACE)) * (AR.k || .5) * .8 * 2.7, 6, 40); }
// how many trees stand where the ranks would: an army draws up in the open
function treesAt(x, y, an) { let n = 0; for (let d = 0; d <= 9; d += 3) for (let s = -6; s <= 6; s += 3) if (treeHit(x + Math.sin(an) * d + Math.cos(an) * s, y + Math.cos(an) * d - Math.sin(an) * s, 1.4)) n++; return n; }
function updateArmies(now) {
  if (!G) return; const seen = {}, k = clamp(V.dist / 190, .18, 3.2), stack = {}, yaw = V.yaw, lvNow = k < .24 ? 3 : k < .38 ? 2 : k < .62 ? 1 : 0; if (AR.lv == null || Math.abs(k - (AR.lvK || 0)) > .03 || lvNow < AR.lv) { if (lvNow !== AR.lv) AR.lvK = k; AR.lv = lvNow; } const lv = AR.lv; AR.pos = {}; AR.k = k;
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
      const ck = AR.spot[a.city + '|' + i]; if (ck != null) best = ck; else { for (let t = 0; t < 14; t++) { const an = a0 + (t % 2 ? -1 : 1) * Math.ceil(t / 2) * .42, px = W.P[a.city].x + Math.sin(an) * R0, py = W.P[a.city].y + Math.cos(an) * R0, h0 = hAt(px, py), h1 = hAt(px - Math.sin(an + .5) * 5, py - Math.cos(an + .5) * 5), sc = (h0 > .8 ? 0 : -100) + (h1 > .8 ? 0 : -60) - Math.abs(h0 - h1) * 4 - t * 1.5 - (occHit(px, py, 2.6, OK_.bld | OK_.wall | OK_.yard) ? 200 : 0) - (onMarket(W.P[a.city], px, py) ? 300 : 0) - (riverD(px, py) < 1.5 ? 60 : 0) - treesAt(px, py, an) * 14; if (sc > bs) { bs = sc; best = an; } } AR.spot[a.city + '|' + i] = best; }
      x = W.P[a.city].x + Math.sin(best) * R; y = W.P[a.city].y + Math.cos(best) * R; if (lv > 0) hd = best + Math.PI; } // drawn up before the town, facing it: the ranks stand away from the wall behind their leader
    else { const key = 'f' + Math.round(x) + '|' + Math.round(y); let sp = AR.spot[key]; if (sp === undefined) { const mk = OK_.bld | OK_.wall | OK_.yard; sp = AR.spot[key] = occHit(x, y, 2.4, mk) ? siteNear(x, y, 2.4, 10, { mask: mk, river: .2, dry: .6 }) : null; } if (sp) { x = sp[0]; y = sp[1]; } } // an army halts beside a village, not on its roofs
    place(id, a, x, y, hd, mv);
  }
  for (const id in anims) if (!G.armies[id]) { const an = anims[id], p = animPos(an, now); if (p[2] || !an.ghost) { delete anims[id]; continue; } place(id, { f: an.ghost.f, units: an.ghost.units || [], gen: an.ghost.gen }, p[0], p[1], p[3], true); }
  for (const id in AR.g) if (!seen[id]) { AR.scene.remove(AR.g[id]); delete AR.g[id]; }
}
