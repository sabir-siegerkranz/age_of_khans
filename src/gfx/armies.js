'use strict';
// ===================== ARMY FIGURES =====================
const AR = { g: {}, geo: {}, pos: {}, spot: {} };
const SKIN = [.84, .66, .5], BREECH = [.22, .19, .16], SILVER = [.78, .8, .84], LEATHER = [.3, .2, .13];
function initArmies(scene) {
  AR.scene = scene; const fg = AR.flagGeo = new THREE.PlaneGeometry(10.6, 7, 10, 2); fg.translate(5.3 + .2, 0, 0);
  const pos = fg.attributes.position; for (let i = 0; i < pos.count; i++) pos.setZ(i, Math.sin(pos.getX(i) * .7) * .55 + Math.sin(pos.getY(i) * .6 + pos.getX(i) * .3) * .15); fg.computeVertexNormals();
  const fr = AR.fringeGeo = new THREE.PlaneGeometry(.5, 7, 1, 1); fr.translate(10.6 + .2 + .25, 0, Math.sin(10.8 * .7) * .55); AR.fringeMat = new THREE.MeshLambertMaterial({ color: 0xd8b24a, side: THREE.DoubleSide });
  const rg = AR.ringGeo = new THREE.RingGeometry(6.2, 7.5, 32); rg.rotateX(-Math.PI / 2); AR.ringMat = new THREE.MeshBasicMaterial({ color: 0xffe866, transparent: true, opacity: .9, depthWrite: false });
  AR.barMat = new THREE.MeshLambertMaterial({ color: 0xf2e6c0 });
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
function armyGroup(id, a, lv, x, y) { // null: out of sight and not modelled yet
  let g = AR.g[id]; const f = a.f, L = armyTrio(a), key = f + L.key + GFX.q + figWhen(f);
  if (g && g.userData.key === key) return g;
  // figures are modelled a few milliseconds to a frame, those in plain view first in line. A closer look asks for finer ones: meanwhile the army stands as it stood. An army is not drawn at all until it is ready; the ones in view when the game opens are made at once
  const away = Math.hypot(x - V.tx, y - V.tz) > V.dist * 1.6 + 70;
  if (!AR.sync && !(AR.open && !away) && (!g || g.userData.f === f)) { if (g && away) return g; if (!g && away && AR.want) return null; const sd = (id.charCodeAt(1) + id.length * 7) % 4, n = [[L.lead, sd], [L.bear, sd], [L.third, L.tv(sd)]];
    for (const q of n) if (!figReady(f, q[0], q[1], q[2])) { if (AR.ms > (g || away ? 0 : 14)) { reqDraw(); if (!g && !away) AR.next = 1; return g || null; } const t0 = performance.now(); armyFig(f, q[0], q[1], q[2]); AR.ms += performance.now() - t0 + .01; }
    if (!g && AR.ms > 14) { reqDraw(); if (!away) AR.next = 1; return null; } }
  const made0 = performance.now();
  if (g) { (AR.g0 || (AR.g0 = {}))[id] = g.userData; AR.scene.remove(g); }
  g = AR.g[id] = new THREE.Group(); const seed = (id.charCodeAt(1) + id.length * 7) % 4, rigs = [];
  const blob = (x, z, rx, rz) => { const sh = blobShadow(rx, rz); if (sh) { sh.position.x = x; sh.position.z = z; g.add(sh); } };
  const one = (role, v, x, z, sc) => { const m = rigMesh(armyFig(f, role, v)); m.position.set(x, 0, z); m.scale.setScalar(sc); g.add(m); rigs.push(m); const mt = role.includes('gen') || role.includes('cav'); blob(x, z, mt ? 2.6 * sc : 2 * sc, mt ? 5 * sc : 2 * sc); return m; };
  // an army is three figures, at every distance (the user, 30.12.2026): the general in front, half a pace behind him the standard-bearer and one man more, who shows what the army has most of — a horseman, a man on foot with his musket, or a gunner at his gun
  const mounted = L.bear === 'bear_cav', bx = mounted ? -4.1 : -3.5, bz = -1.4; one(L.lead, seed, 0, 2.4, 1); one(L.bear, seed, bx, bz, .95); one(L.third, L.tv(seed), L.third === 'gun' ? 7.2 : L.third === 'cav' ? 6.8 : 6.1, L.third === 'gun' ? -.8 : -.2, .95); /* as the army stands turned a little to the camera, the third would hide behind the general if he stood as close as the bearer */
  const px = bx + 1.5 * .95, pz = bz + 1.05 * .95, poleH = mounted ? 27 : 25, pole = new THREE.Mesh(AR.poleGeo, AR.poleMat); pole.position.set(px, mounted ? 3 : 0, pz); pole.scale.y = poleH - (mounted ? 3 : 0); pole.castShadow = true; g.add(pole);
  const pivot = new THREE.Group(); pivot.position.set(px, poleH - 4, pz); const flag = new THREE.Mesh(AR.flagGeo, flagMatOf(f)); flag.castShadow = true; pivot.add(flag); pivot.add(new THREE.Mesh(AR.fringeGeo, AR.fringeMat));
  const fin = new THREE.Mesh(AR.finGeo, a.gen ? AR.fringeMat : AR.barMat); fin.position.set(0, 4, 0); pivot.add(fin);
  g.add(pivot);
  const ring = new THREE.Mesh(AR.ringGeo, AR.ringMat); ring.position.y = .4; ring.visible = false; g.add(ring);
  const camp = new THREE.Mesh(campGeo(FACTIONS[f][3]), GFX.pmat); camp.castShadow = true; camp.visible = false; g.add(camp);
  g.userData = { key, f, pivot, ring, camp, rigs, ph: seed * 1.7, mv: 0, cav: mounted }; { const o = AR.g0 && AR.g0[id]; if (o) { g.userData.dist = o.dist; g.userData.lx = o.lx; g.userData.lz = o.lz; g.userData.mv = o.mv; g.userData.th = o.th; } } AR.scene.add(g); AR.ms += performance.now() - made0; return g;
}
// who the three are
function armyTrio(a) { let cav = 0, art = 0, inf = 0; for (const u of a.units) { const c = UNITS[u.t].c; if (c === 'cav') cav++; else if (c === 'art') art++; else inf++; }
  const n = a.units.length || 1, third = art > inf && art >= cav ? 'gun' : cav > inf ? 'cav' : 'inf', lead = a.gen ? 'lead_gen' : cav > n / 2 ? 'lead_cav' : 'lead_inf', bear = cav > n / 2 ? 'bear_cav' : 'bear'; return { lead, bear, third, tv: sd => third === 'gun' ? 0 : third === 'cav' ? sd % 3 : sd % 5, key: lead + bear + third }; }
const AR_FACE = .5; // which way a halted army looks: at the camera where it usually stands
const AR_PACE = .8; // on the march the men go at a run, the horses at a canter
// the speed at which a column covers the map: as fast as its men can run at the size they are drawn
function armyPace() { return clamp(4 * 5.15 * .96 * Math.sin(RIG_SW(AR_PACE)) * (AR.k || .5) * .8 * 2.7, 6, 40); }
// trees where the ranks would be: an army draws up in the open. Most weight goes to the ground it covers when seen from close by, just off the wall
function treesAt(x, y, an) { const sa = Math.sin(an), ca = Math.cos(an); let n = 0; for (let d = -1; d <= 9; d += 2.5) for (let s = -6; s <= 6; s += 3) if (treeHit(x + sa * d + ca * s, y + ca * d - sa * s, 1.4)) n++;
  for (let d = -4.6; d <= 3; d += .8) for (let s = -4.8; s <= 4.8; s += .8) if (treeHit(x + sa * d + ca * s, y + ca * d - sa * s, .5)) n += 2; return n; }
// houses of a neighbouring village where the ranks would stand, near and far
function housesAt(x, y, an) { const sa = Math.sin(an), ca = Math.cos(an); let n = 0; for (let d = -4.6; d <= 11; d += 1.2) { const w = d < -2.8 ? 4.8 : 7; for (let s = -w; s <= w; s += 1.2) if (occHit(x + sa * d + ca * s, y + ca * d - sa * s, .5, OK_.bld | OK_.wall)) n++; } return n; }
function updateArmies(now) {
  if (!G) return; AR.ms = 0; AR.want = AR.next; AR.next = 0; AR.open = 1; for (const id in AR.g) { AR.open = 0; break; } const seen = {}, k = clamp(V.dist / 190, .26, 3.2) * 1.375, stack = {}, yaw = V.yaw; AR.pos = {}; AR.k = k;
  const place = (id, a, x, y, hd, moving) => {
    const g = armyGroup(id, a, 0, x, y), gy = gAt(x, y); if (!g) { seen[id] = 1; AR.pos[id] = [x, gy, y]; return; } const U = g.userData;
    g.position.set(x, gy, y); g.scale.setScalar(k * .8);
    // on the march it looks where it goes; halted, it turns back to face the usual camera and stays so, whatever the camera does; only besiegers face the town (hd)
    const want = hd != null ? hd : AR_FACE; if (U.th == null || AR.sync) U.th = want; else { const df = Math.atan2(Math.sin(want - U.th), Math.cos(want - U.th)); U.th = Math.abs(df) < .004 ? want : U.th + df * Math.min(1, Math.min(.1, Math.max(0, (now - (U.t || now)) / 1000)) * (moving ? 9 : 4)); } const th = U.th; g.rotation.y = th; U.pivot.rotation.y = yaw - th + (GFX.anim ? Math.sin(now / 480 + x) * .18 : 0);
    const dt = Math.min(.1, Math.max(0, (now - (U.t || now)) / 1000)); U.t = now; U.mv += ((moving ? 1 : 0) - U.mv) * Math.min(1, dt * 6); if (U.lx != null) { const ds = Math.hypot(x - U.lx, y - U.lz); if (ds < 12) U.dist = (U.dist || 0) + ds / (k * .8); } U.lx = x; U.lz = y; // the column's legs keep time with the ground it covers
    const camped = !moving && a.city == null && !!G.armies[id], far = V.dist > 520 || Math.hypot(x - V.tx, y - V.tz) > V.dist * 2.2 + 160;
    for (const m of U.rigs) { const st = m.userData.stride || (m.userData.stride = rigStride(m.geometry, AR_PACE)); m.userData.gait.set(U.ph = (U.dist || 0) / (st * (m.userData.sc || m.scale.x)) * 6.2832, U.mv, now / 1000, AR_PACE); }
    if (moving && !far && now - (U.dT || 0) > (U.cav ? 170 : 260)) { U.dT = now; const bk = (2 + Math.random() * 9) * k * .8; dustPuff(x - Math.sin(th) * bk, gy, y - Math.cos(th) * bk, (U.cav ? 5.5 : 4) * k, now); }
    U.camp.visible = camped && U.mv < .05;
    U.ring.visible = id === V.army;
    seen[id] = 1; AR.pos[id] = [x, gy, y];
  };
  for (const id in G.armies) {
    const a = G.armies[id], an = anims[id]; let x = a.x, y = a.y, hd = null, mv = false;
    if (an) { const p = animPos(an, now); x = p[0]; y = p[1]; hd = p[3]; mv = true;  if (p[2]) delete anims[id]; }
    else if (a.city != null) { // drawn up outside the walls, on dry and fairly level ground
      const wR = an => townPlan(a.city) && CT.wp[a.city] ? Math.max(...[-.35, 0, .35].map(q => wallAt(CT.wp[a.city], 1.5708 - an - q))) * OS : wallMax(a.city), i = stack[a.city] = (stack[a.city] || 0) + 1, a0 = .95 + (i - 1) * .8 * (i % 2 ? 1 : -1); let best = a0, bs = -1e9;
      const ck = AR.spot[a.city + '|' + i]; let off = 0; if (ck != null) { best = ck[0]; off = ck[1]; } else { for (const e of [0, 2.5, 5]) { if (e && bs > -25) break; for (let t = 0; t < 40; t++) { const an = a0 + (t % 2 ? -1 : 1) * Math.ceil(t / 2) * .15, R0 = wR(an) + 7, px = W.P[a.city].x + Math.sin(an) * (R0 + e), py = W.P[a.city].y + Math.cos(an) * (R0 + e), h0 = hAt(px, py), h1 = hAt(px - Math.sin(an + .5) * 5, py - Math.cos(an + .5) * 5), s0 = (h0 > .8 ? 0 : -100) + (h1 > .8 ? 0 : -60) + (hAt(px + Math.sin(an) * 7, py + Math.cos(an) * 7) > .6 ? 0 : -80) - Math.abs(h0 - h1) * 4 - t * .6 - (occHit(px, py, 2.6, OK_.bld | OK_.wall | OK_.yard) ? 200 : 0) - (onMarket(W.P[a.city], px, py) ? 300 : 0) - (riverD(px, py) < 1.5 ? 60 : 0) - e * 2; if (s0 <= bs) continue; const s1 = s0 - treesAt(px, py, an) * 9; if (s1 <= bs) continue; const sc = s1 - housesAt(px, py, an) * 25; if (sc > bs) { bs = sc; best = an; off = e; } } } AR.spot[a.city + '|' + i] = [best, off]; } // hemmed in on every side, it draws up a little farther from the walls
      const c3 = AR.spot[a.city + '|' + i]; if (c3[2] == null) { const r0 = wR(best) + off; let q = 3; while (q < 32 && hAt(W.P[a.city].x + Math.sin(best) * (r0 + q + 1.5), W.P[a.city].y + Math.cos(best) * (r0 + q + 1.5)) > .6) q += .5; c3[2] = q; } /* seen from afar an army is drawn large and stands farther off, but never out in the sea */ const R = wR(best) + Math.min(2.2 + 5.8 * k, Math.max(c3[2], 4.3)); /* a long narrow town is approached to its near wall, not kept off by its farthest corner */ x = W.P[a.city].x + Math.sin(best) * (R + off); y = W.P[a.city].y + Math.cos(best) * (R + off); const sg = G.prov[a.city].siege; if (sg && sg.f === a.f) hd = best + Math.PI; }
    else { const key = 'f' + Math.round(x) + '|' + Math.round(y); let sp = AR.spot[key]; if (sp === undefined) { const mk = OK_.bld | OK_.wall | OK_.yard; const o = { mask: mk, river: .2, dry: .6 }; sp = AR.spot[key] = occHit(x, y, 2.4, mk) || treeHit(x, y, 2) ? siteNear(x, y, 2.4, 10, o, (X, Y) => !treeHit(X, Y, 2)) || (occHit(x, y, 2.4, mk) ? siteNear(x, y, 2.4, 10, o) || siteNear(x, y, 1.7, 16, o) : null) : null; } if (sp) { x = sp[0]; y = sp[1]; } } // an army halts beside a village, not on its roofs, and in a clearing if there is one
    place(id, a, x, y, hd, mv);
  }
  for (const id in anims) if (!G.armies[id]) { const an = anims[id], p = animPos(an, now); if (p[2] || !an.ghost) { delete anims[id]; continue; } place(id, { f: an.ghost.f, units: an.ghost.units || [], gen: an.ghost.gen }, p[0], p[1], p[3], true); }
  for (const id in AR.g) if (!seen[id]) { AR.scene.remove(AR.g[id]); delete AR.g[id]; }
}
