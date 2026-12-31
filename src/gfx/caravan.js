'use strict';
// ===================== CARAVANS =====================
// The people and camels of the road, and the merchants and guards of the towns, are the same models as the men of the armies (host.js): every kind of figure is one draw call. A string of camels is tied by ropes, halter to saddle.
// The camel, its packs and what each man of a caravan wears come from the owner's workshop; sizes there are ten centimetres to a unit.
const CVN = { K: .128, rope: null }, CV_COAT = [0x9a663a, 0xb08250, 0x764c2c, 0xa2713e, 0x885a30].map(h => new THREE.Color(h));
// what a man of the road wears: coat, colour of his sash and trimming, hat and its height, what he carries, face (a grey beard is a matter of the face too)
const CV_MEN = (() => { const B = HO_BIT, m = (coat, acc, hat, hh, wear, face, o) => Object.assign({ coat: new THREE.Color(coat), realm: new THREE.Color(acc), hat: HO_HAT[hat], hh, hw: 1, dye: 0, legs: 0, cut: 0, rich: 0, wear, face }, o || {}), war = B.beard | B.arms | B.gazyr;
  return { guard: m(0x5a261f, 0xc99a3a, 'papaq', 1.12, war | B.gun, 3), guard2: m(0x4a3022, 0xa3202c, 'papaq', 1.2, war | B.gun, 8, { dye: 2 }), cvmerch: m(0x27466e, 0xd8b45a, 'turban', 1, B.beard | B.sash, 5, { rich: 1 }), merchant: m(0x27466e, 0xd8b45a, 'turban', 1, B.beard | B.sash, 12, { rich: 1 }),
    driver: m(0x6b5338, 0x8a7a55, 'papaq', .72, B.sash, 14, { dye: 2 }), driver2: m(0x3d3a2c, 0x6b2a22, 'papaq', .8, B.sash | B.beard, 1), cvold: m(0x77695a, 0x4a3a28, 'turban', 1, B.beard | B.sash, 10), cvboy: m(0x7a6a52, 0x7d1f1a, 'papaq', .62, B.sash, 17, { dye: 2 }),
    // riders: a courier, a bey in madder and gold, a man of the steppe in his long cap
    rider: m(0x3a3a30, 0x8a6a3a, 'papaq', 1.05, war, 2, { dye: 0 }), bey: m(0x6a1a22, 0xd0a040, 'papaq', 1.45, war | B.sash, 6, { rich: 1, dye: 3 }), nomad: m(0x4a3f58, 0x9a6a1c, 'stcap', 1, B.arms | B.sash, 9, { cut: 4 }),
    // the folk about the towns: the parts of the owner's workshop (HOST.roli), each with what he holds
    sentry: m(0x352c28, 0x7a2a24, 'papaq', 1.22, war | B.gun, 3), noker: m(0x8a4028, 0x3a2a20, 'papaq', 1.25, war, 8, { dye: 2 }), shepherd: m(0x7a6a52, 0x8a7a55, 'papaq', 1.12, B.beard | B.sash | B.burka, 0, { dye: 2 + HO_THING.crook, legs: 4 }),
    elder: m(0xcbb78e, 0x8a5a2a, 'turban', 1, B.beard | B.sash, 10, { dye: 4 + HO_THING.staff }), dervish: m(0x94805c, 0x5b3a28, 'turban', 1, B.beard | B.sash, 21, { dye: 4 + HO_THING.staff }), mullah: m(0x2c3b36, 0x5c4d33, 'turban', 1, B.beard | B.sash, 7), seyid: m(0x3d4d42, 0x4a3a28, 'turban', 1, B.beard | B.sash, 10, { dye: 5 + HO_THING.staff }),
    boy: m(0x94764a, 0xa3202c, 'papaq', .7, B.sash | B.boy, 4, { dye: 2 }), boy2: m(0x5a82a8, 0x9a6a1c, 'papaq', .7, B.sash | B.boy, 13),
    // men at work (HOST.roli: motyga, nosilshik, vodonos)
    peasant: m(0x7a6a52, 0x8a7a55, 'papaq', .7, B.sash, 3, { dye: 2 + HO_THING.hoe, legs: 4 }), peasant2: m(0x50564a, 0x8a7a55, 'papaq', .8, B.beard | B.sash, 4, { dye: 2 + HO_THING.hoe, legs: 4 }), porter: m(0x5b4a38, 0x8a7a55, 'papaq', .7, B.beard | B.sash, 0, { dye: 2 + HO_THING.sack, legs: 4 }), water: m(0x4c5a5c, 0x8a7a55, 'papaq', .7, B.sash, 4, { dye: 2 + HO_THING.yoke }) }; })();
// the women: the dress of the workshop's three (HOST.roli: zh_plat, zh_kuvshin, devochka) mixed among them, so that two going together are not dressed alike; veil: the street veil that covers all of it
const CV_DRESS = { arx: [0x2f4a52, 0x7a4a24, 0x6e2f3a], skirt: [0x6e2f2a, 0x3f5a4a, 0x8a5a24], scarf: [0xc7b189, 0xa34a34, 0xb9a36e], veil: 0x2c3547 }, CV_WOMEN = [];
function womanDress(n, veil) { const k = veil ? 27 : n % 27; return CV_WOMEN[k] || (CV_WOMEN[k] = { arx: new THREE.Color(CV_DRESS.arx[k % 3]), skirt: new THREE.Color(CV_DRESS.skirt[(k + (k / 3 | 0)) % 3]), scarf: new THREE.Color(veil ? CV_DRESS.veil : CV_DRESS.scarf[(k + (k / 9 | 0)) % 3]) }); }
// the kinds as the living land knows them; hw, hl, top: half the width and length, and the height, in model units
function caravanKinds(g) {
  const kind = (k, host, hw, hl, top) => { g[k] = { host, geo: new THREE.BufferGeometry(), parts: [], rig: 1, sc: .43, gait: 2, hw, hl, top, bs: CVN.K }; };
  for (const [k, go, stand, d] of [['driver', 'ml', 'sh'], ['driver2', 'mw', 'sb'], ['merchant', 'mt', 'st'], ['cvold', 'mf', 'sf'], ['holder', 'mw', 'sl', 'driver']]) kind(k, { t: 'man', d: CV_MEN[d || k], go, stand, staff: k === 'cvold' }, 3, 2, 19); // the drover leads with the hand behind him, the merchant talks, the old man leans on his staff, the holder keeps a standing camel by the halter
  kind('guard', { t: 'rider', d: CV_MEN.guard, coat: 1 }, 4, 13, 28); kind('guard2', { t: 'rider', d: CV_MEN.guard2, coat: 4 }, 4, 13, 28); kind('cvmerch', { t: 'rider', d: CV_MEN.cvmerch, grey: 1 }, 4, 13, 28);
  kind('rider', { t: 'rider', d: CV_MEN.rider, coat: 2 }, 4, 13, 28); kind('bey', { t: 'rider', d: CV_MEN.bey, grey: 1, up: 1, hawk: 1 }, 4, 13, 28); kind('nomad', { t: 'rider', d: CV_MEN.nomad, coat: 0, gear: 3, up: 1, lance: 1 }, 4, 13, 28); // up: the right hand is raised, with a hawk on the glove or a lance in it
  g.bey.parts.push({ geo: hawkGeo(), x: 0, y: 0, z: 0, ph: 0, amp: 0 });
  for (const [k, stand, size] of [['sentry', 'mi', 1.03], ['noker', 'mi', 1], ['shepherd', 'lean', .99], ['elder', 'staff', .95], ['dervish', 'staff', .98], ['mullah', 'talk', 1], ['seyid', 'staff', .97], ['boy', 'belt', .8], ['boy2', 'belt', .76]]) { const thing = CV_MEN[k].dye >= 10; /* a staff in the hand lies right only while he stands: on the way it is drawn as the staff of the road, set down at every other step */ kind(k, { t: 'man', d: CV_MEN[k], go: thing ? 'mf' : 'mc', stand, vary: 1, staff: thing, thing, crook: k === 'shepherd' }, 3, 2, 19); g[k].bs *= size; }
  for (const [k, go, stand, size] of [['peasant', 'mf', 'moty', .98], ['peasant2', 'mf', 'moty', .97], ['porter', 'h_mesh', 'mesh', 1], ['water', 'h_koro', 'koro', .98]]) { const hoe = go === 'mf'; /* the hoe is a staff to him on the road, the sack and the yoke stay on his shoulders */ kind(k, { t: 'man', d: CV_MEN[k], go, stand, vary: 1, staff: hoe, thing: hoe }, 3, 2, 19); g[k].bs *= size; }
  for (const [k, n, pose, size, o] of [['wplain', 0, 'belt', .93], ['wtray', 4, 'tray', .93, { item: 1 }], ['wjug', 10, 'jug', .92, { item: 2 }], ['wjug2', 14, 'jug', .93, { item: 2 }], ['chador', 0, 'belt', .92, { veil: 1 }], ['chador2', 0, 'belt', .9, { veil: 1 }], ['wchild', 7, 'belt', .93, { child: 1 }], ['girl', 23, 'belt', .66]]) { kind(k, Object.assign({ t: 'woman', n, go: 'h_' + pose, stand: pose, vary: 1 }, o), 3, 2, 19); g[k].bs *= size; }
  for (let i = 0; i < 20; i++) kind('camel' + i, { t: 'camel', coat: (i * 2 + (i >> 2)) % 5, pack: i % 4 }, 5.6, 16.5, 23); kind('camelbare', { t: 'camel', coat: 3, pack: -1 }, 3, 16.5, 23); // camel n carries pack n % 4
  kind('camelgun', { t: 'camel', coat: 1, pack: -1 }, 5, 16.5, 31); kind('cvgunner', { t: 'man', d: CV_MEN.guard2, on: 1 }, 3, 2, 31); // the zamburak: a swivel gun on a camel, and its gunner behind it
  for (let i = 0; i < 4; i++) kind('camelboy' + i, { t: 'camel', coat: 0, pack: i, boy: 1 }, 5.6, 16.5, 30);
}
// how far a figure goes in one round of its legs, in its own units
const hostPace = (K, pace) => K.host.t === 'camel' ? HOST.camel.stride : HOST.stride[K.host.t === 'rider' ? pace ? 2 : 1 : 0];
// the load of the n-th camel: the goods of the road (0 bags, 1 rolls, 2 chests, 3 sacks), but never the same as on its neighbour
const camelKind = (n, goods) => n === 3 ? 'camelboy' + goods : 'camel' + ((n * 3 + 1) % 5 * 4 + (n % 2 ? goods : (goods + 1 + (n >> 1) % 3) % 4));
const packOf = text => /silk|carpet|cloth|wool/i.test(text) ? 1 : /saffron|dye|copper|silver|madder|arms/i.test(text) ? 2 : /grain|salt|rice|wheat|fish/i.test(text) ? 3 : 0;
// where a point of bone b of a figure is in the world: q the figure as it was drawn last
function hostAt(q, b, p) { const s = q.s, v = [0, 0, 0]; for (const [c, st, w] of [[q.go, q.step, q.mv], [q.stand, q.idle, 1 - q.mv]]) if (w > .001) { const r = hostBone(q.kind, c, st, b, p); for (let i = 0; i < 3; i++) v[i] += r[i] * w; }
  let [x, y, z] = v; if (q.ax || q.az) { const a = Math.cos(q.ax), d = Math.sin(q.ax), e = Math.cos(q.az), f = Math.sin(q.az), x1 = e * x - f * y, y1 = f * x + e * y; x = x1; y = a * y1 - d * z; z = d * y1 + a * z; } const cs = Math.cos(q.th), sn = Math.sin(q.th); return [q.x + (x * cs + z * sn) * s, q.y + y * s, q.z + (z * cs - x * sn) * s]; }
// one of the few faces of the same age as the one given, so that two of a kind side by side are not twins (the colour of the beard goes with the face)
const hostGrey = f => { const t = (f * .271 + .1) % 1; return t >= .7 && t < .86; }, hostKin = (f, u) => { const L = []; for (let i = 0; i < 23; i++) if (hostGrey(i) === hostGrey(f)) L.push(i); return L[(u * 7919 | 0) % L.length]; };
// one figure of the road: at x, y, z looking th, ph the turns its legs have made, mv 0 standing … 1 walking; ax, az the slope a camel stands on
function hostDraw(K, lv, x, y, z, th, s, ph, mv, t, o) {
  o = o || {}; const H = K.host, D = H.d, idle = t * (H.t === 'man' || H.t === 'woman' ? .16 : .12) + (o.off || 0), step = ph + (o.off || 0), pose = (kind, go, stand) => mv < .02 ? [hostClip(kind, stand), idle, 0, 0] : [hostClip(kind, go), step, hostClip(kind, stand), 1 - mv], ax = o.ax || 0, az = o.az || 0;
  const man = (go, stand) => hostAdd('man', lv, { iA: pose('man', go, stand), iB: [x, y, z, th], iC: [D.hh, D.hw, D.hat, D.wear], iD: [D.coat.r, D.coat.g, D.coat.b, s], iE: [H.vary && o.off ? hostKin(D.face, o.off) : D.face, H.thing && mv >= .5 ? D.dye % 10 : D.dye, D.legs + 10 * D.cut, idle], iF: [D.realm.r, D.realm.g, D.realm.b, D.rich] });
  if (H.on) { y += 6.6 * s; man('rs', 'rs'); return null; }
  if (H.t === 'man') { man(H.go, H.stand); return { kind: 'man', go: H.go, stand: H.stand, step, idle, mv, x, y, z, th, s }; }
  if (H.t === 'woman') { const one = (n, x, z, s, step) => { const W = womanDress(n, H.veil), P = pose('man', H.go, H.stand); if (mv >= .02) P[1] = step; hostAdd('zhen', lv, { iA: P, iB: [x, y, z, th], iC: [W.scarf.r, W.scarf.g, W.scarf.b, (H.item || 0) + (H.veil ? 10 : 0)], iD: [W.arx.r, W.arx.g, W.arx.b, s], iE: [n % 23, 0, 0, idle], iF: [W.skirt.r, W.skirt.g, W.skirt.b, 0] }); }, u = H.vary && o.off ? Math.floor(o.off * 27) : 0; one(H.n + u, x, z, s, step);
    if (H.child) one(H.n + u + 13, x + Math.cos(th) * 3.4 * s, z - Math.sin(th) * 3.4 * s, s * .62, step / .62); // the child at her side makes more steps to keep up
    return { kind: 'man', go: H.go, stand: H.stand, step, idle, mv, x, y, z, th, s }; }
  if (H.t === 'rider') { const c = H.grey ? [.86, .82, .74] : HO_COAT[H.coat % HO_COAT.length]; const go = (H.up ? 'l' : 'r') + (o.pace ? 't' : 'w'), stand = H.up ? 'ls' : 'rs'; man(go, stand); hostAdd('horse', lv, { iA: pose('horse', o.pace ? 'ht' : 'hw', 'hs'), iB: [x, y, z, th], iC: [H.grey ? 1 : .85, H.grey ? 1 : 0, .8, H.gear || 0], iD: [c[0], c[1], c[2], s], iE: [0, 0, 0, idle], iF: [D.realm.r, D.realm.g, D.realm.b, D.rich] }); return { kind: 'man', go, stand, step, idle, mv, x, y, z, th, s }; }
  const c = CV_COAT[H.coat], e = { iA: pose('camel', 'cw', 'cs'), iB: [x, y, z, th], iC: [.94 + .06 * Math.sin(H.coat * 7), 0, 0, 0], iD: [c.r, c.g, c.b, s], iE: [ax, az, 0, idle], iF: [0, 0, 0, 0] }, q = { kind: 'camel', go: 'cw', stand: 'cs', step, idle, mv, x, y, z, th, s, ax, az };
  hostAdd('camel', lv, e); if (H.pack >= 0) hostAdd('pack' + H.pack, lv, e); if (H.boy) { const p = hostAt(q, 3, [0, 7.4, 0]), d = CV_MEN.cvboy; hostAdd('man', lv, { iA: [hostClip('man', 'rs'), idle, 0, 0], iB: [p[0], p[1], p[2], th], iC: [d.hh, d.hw, d.hat, d.wear], iD: [d.coat.r, d.coat.g, d.coat.b, s * .88], iE: [d.face, d.dye, 0, 0], iF: [d.realm.r, d.realm.g, d.realm.b, 0] }); } return q;
}
// the foot of a staff, before or behind the hand and above the ground: with the left step it is set down and stays in its place while the man goes on, then it is carried forward
function staffTip(step) { const u = ((step % 1) + 1) % 1, S = HOST.stride[0], w = (u - .6) / .4; return u < .6 ? [S * (.3 - u), 0] : [S * (.6 * w * w * (3 - 2 * w) - .3), 1.2 * Math.sin(Math.PI * w)]; }
// ropes and staffs: thin three-sided tubes, all in one mesh, written anew each frame
const CV_ROPES = 64, CV_SEG = 8, CV_ROPE = [.30, .19, .08], CV_WOOD = [.13, .065, .025], CV_STEEL = [.32, .33, .34];
function ropesBuild() { const n = CV_ROPES * (CV_SEG + 1) * 3, g = new THREE.BufferGeometry(), idx = []; for (const k of ['position', 'normal', 'color']) { const a = new THREE.BufferAttribute(new Float32Array(n * 3), 3); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, a); } for (let r = 0; r < CV_ROPES; r++) for (let i = 0; i < CV_SEG; i++) for (let k = 0; k < 3; k++) { const a = (r * (CV_SEG + 1) + i) * 3, b = a + 3, q = (k + 1) % 3; idx.push(a + k, b + k, a + q, a + q, b + k, b + q); } g.setIndex(idx); const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .95, side: THREE.DoubleSide })); m.castShadow = true; m.frustumCulled = false; m.visible = false; GFX.scene.add(m); return CVN.rope = { m, g, n: 0 }; }
function rope(a, b, sag, r0, col, thin) { const R = CVN.rope || ropesBuild(); if (R.n >= CV_ROPES) return; const P = R.g.attributes.position.array, N = R.g.attributes.normal.array, C = R.g.attributes.color.array, dx = b[0] - a[0], dz = b[2] - a[2], l = Math.hypot(dx, dz) || 1, sx = l < 1e-4 ? 1 : -dz / l, sz = l < 1e-4 ? 0 : dx / l, up = l < Math.abs(b[1] - a[1]) * .3; let o = R.n++ * (CV_SEG + 1) * 9;
  for (let i = 0; i <= CV_SEG; i++) { const t = i / CV_SEG, r = thin ? r0 * (1 - .95 * t) : r0, x = a[0] + dx * t, z = a[2] + dz * t, y = a[1] + (b[1] - a[1]) * t - sag * 4 * t * (1 - t); for (const [u, v] of [[0, 1], [.87, -.5], [-.87, -.5]]) { const nx = up ? u : sx * u, ny = up ? 0 : v, nz = up ? v : sz * u; P[o] = x + nx * r; P[o + 1] = y + ny * r; P[o + 2] = z + nz * r; N[o] = nx; N[o + 1] = ny; N[o + 2] = nz; C[o] = col[0]; C[o + 1] = col[1]; C[o + 2] = col[2]; o += 3; } } }
// the keepers of the stalls: 0 spices, he talks; 1 crockery, he shows it; 2 cloth, he holds a length of it. n: which stall it is of all that were put up, so that neighbours have other faces and coats
const KEEPER = { z: -3.45, stand: ['talk', 'show', 'show'], thing: [0, 0, HO_THING.length], dress: [], young: null };
function keeperKind(goods, n) {
  const B = HO_BIT, L = KEEPER.young || (KEEPER.young = [...Array(23).keys()].filter(f => !hostGrey(f))), key = goods + '|' + n % (L.length * 4); if (KEEPER.dress[key]) return KEEPER.dress[key];
  const [coat, acc, hat, hh, dye] = [[0x27466e, 0xd8b45a, 'turban', 1, 0], [0x5a5a34, 0xc9b27a, 'papaq', .72, 2], [0x6b4a34, 0x8c3a2a, 'turban', 1, 4], [0x4c5358, 0x7d2a2a, 'papaq', .9, 0]][n % 4];
  return KEEPER.dress[key] = { host: { t: 'man', go: 'mc', stand: KEEPER.stand[goods], d: { coat: new THREE.Color(coat), realm: new THREE.Color(acc), hat: HO_HAT[hat], hh, hw: 1, dye: dye + KEEPER.thing[goods], legs: 0, cut: 0, rich: 0, wear: B.beard | B.sash, face: L[n * 5 % L.length] } } };
}
// at x, y, z the stall, th the way it looks, sc its size on the map
function keeperDraw(goods, n, lv, x, y, z, th, sc, t) { const d = KEEPER.z * sc; hostDraw(keeperKind(goods, n), lv, x + Math.sin(th) * d, y, z + Math.cos(th) * d, th, CVN.K * sc / (LS * .53 * 1.4), 0, 0, t, { off: n * .37 % 1 }); }
// who sits or works in a scene of the street: [x, z, height of what he sits on, where he looks, dress]; the glass, the hammer are things in the hand (HOST.roli: chay, kuznec)
const STREET_MEN = (() => { const B = HO_BIT, m = (coat, acc, hat, hh, wear, face, thing, legs) => ({ coat: new THREE.Color(coat), realm: new THREE.Color(acc), hat: HO_HAT[hat], hh, hw: 1, dye: thing, legs: legs || 0, cut: 0, rich: 0, wear, face }), C = B.beard | B.sash, at = (x, z, y, th, stand, d) => ({ x, z, y, th, K: { host: { t: 'man', go: stand, stand, d } } });
  return { chay: [at(-4.6, .6, .55, 1.57, 'sit', m(0x4a4034, 0x7d2a2a, 'papaq', .9, C, 10, 4 + HO_THING.glass)), at(4.6, .6, .55, -1.57, 'sit', m(0x5a5a34, 0xc9b27a, 'papaq', .72, C, 1, 2)), at(0, -3.8, .55, 0, 'sit', m(0x27466e, 0xd8b45a, 'turban', 1, C, 12, HO_THING.glass))],
    nard: [at(-2.9, 0, .56, 1.57, 'sit', m(0x6b4a34, 0x8c3a2a, 'papaq', .9, C, 7, 0)), at(2.9, 0, .56, -1.57, 'sit', m(0x4c5358, 0x7d2a2a, 'papaq', .72, C, 5, 2 + HO_THING.glass))],
    smith: [at(.5, .1, 0, 0, 'udar', m(0x3c342e, 0x6b4a2a, 'papaq', .62, C, 5, HO_THING.hammer))],
    weaver: [{ x: 0, z: .8, y: .1, th: 3.1416, K: { host: { t: 'woman', n: 12, go: 'weave', stand: 'weave' } } }] }; })();
// the people of a stall or of a scene; n: which one it is of all that were put up
function crewDraw(K, n, lv, x, y, z, th, sc, t) {
  if (K.keep != null) return keeperDraw(K.keep, n, lv, x, y, z, th, sc, t); const c = Math.cos(th), d = Math.sin(th);
  K.men.forEach((p, i) => hostDraw(p.K, lv, x + (p.x * c + p.z * d) * sc, y + p.y * sc, z + (p.z * c - p.x * d) * sc, th + p.th, CVN.K * sc / (LS * .53 * 1.4), 0, 0, t, { off: (n * .37 + i * .41) % 1 }));
}
// what is in the hand of a figure and is no part of it: the staff on the way, the lance, the falcon (bird: its mesh, a child of the figure's own place); y the ground under it, s its size
function hostHeld(K, q, y, s, bird) {
  if (K.host.up) { const h = HOST.hand, at = (dy, dz) => hostUp(q, h, dy, dz); if (K.host.hawk) bird.position.fromArray(hostUp(Object.assign({}, q, { x: 0, y: 0, z: 0, th: 0, s: 1 }), h, .4, .5)); else { rope(at(-11, .9), at(15, -1.2), 0, .17 * s, CV_WOOD); rope(at(15, -1.2), at(18, -1.45), 0, .42 * s, CV_STEEL, 1); } }
  if (K.host.staff && !(K.host.thing && q.mv < .5)) { const h = HOST.hand, w = hostAt(q, h.i, h.p); const [along, up] = staffTip(q.step), f = along * q.mv * s, tip = [w[0] + Math.sin(q.th) * f, y + up * q.mv * s, w[2] + Math.cos(q.th) * f], l = 1 + 3.2 * s / (w[1] - tip[1]); const head = tip.map((v, i) => v + (w[i] - v) * l); rope(tip, head, 0, .16 * s, CV_WOOD); if (K.host.crook) { let a = head; for (const [dy, dz] of [[1.3, .5], [1.6, 1.7], [.7, 2.5]]) { const b = [head[0] + Math.sin(q.th) * dz * s, head[1] + dy * s, head[2] + Math.cos(q.th) * dz * s]; rope(a, b, 0, .16 * s, CV_WOOD); a = b; } } }
}
// all figures of the road that are in sight; called after the armies have been placed and the living land has moved. HO.only: a painted scene draws its own people instead
function caravanDraw(now) {
  for (const k in HO.cr) HO.cr[k].n = HO.only ? 0 : HO.cr[k].base; if (CVN.rope) CVN.rope.n = 0; const t = GFX.anim ? now / 1000 : 0;
  if (HO.only) HO.only(t); else if (LF.list) { let near = 12; const tied = new Map();
    for (const e of LF.list) { const K = e.K; if ((K.keep != null || K.men) && e.m.visible && e.px != null && !e.ghost) { const p = e.m.position, s = e.m.scale.x, px = 19 * CVN.K * s / K.bs * pxPerUnit(p.x, p.y, p.z), lv = px > 190 && near > 0 ? 0 : px > 44 ? 1 : 2; if (!lv) near--; crewDraw(K, e.nk || (e.nk = CVN.nk = (CVN.nk || 0) + 1), lv, p.x, p.y, p.z, e.m.rotation.y, s, t); continue; } if (!K.host || !e.m.visible || e.px == null || e.ghost) continue; const m = e.m, p = m.position, s = m.scale.x, px = K.top * s * pxPerUnit(p.x, p.y, p.z), lv = px > 190 && near > 0 ? 0 : px > 44 ? 1 : 2; if (!lv) near--;
      const cam = K.host.t === 'camel', q = hostDraw(K, lv, p.x, p.y, p.z, m.rotation.y, s, (e.ph || 0) / 6.2832, e.mvk || 0, t, { ax: cam ? m.rotation.x : 0, az: cam ? m.rotation.z : 0, pace: e.pace, off: e.off || (e.off = Math.random()) }); if (K.host.hawk) e.parts[0].visible = px >= 30; if (!q || px < 30) continue; if (e.pt || e.held) tied.set(e, q);
      hostHeld(K, q, p.y, s, e.parts[0]); }
    for (const [e, q] of tied) { const a = e.tie && tied.get(e.tie); if (!a) continue; const from = hostAt(q, 7, HOST.camel.points.halter), h = HOST.hand, to = a.kind === 'man' ? hostAt(a, h.i, h.p) : hostAt(a, 3, HOST.camel.points.tail), s = q.s; if (Math.hypot(from[0] - to[0], from[2] - to[2]) < 40 * s) rope(from, to, (a.kind === 'man' ? 1.4 : 2.5) * s, .1 * s, CV_ROPE); } }
  hostEnd(); const R = CVN.rope; if (R) { R.m.visible = R.n > 0; R.g.setDrawRange(0, R.n * CV_SEG * 18); if (R.n) for (const k of ['position', 'normal', 'color']) R.g.attributes[k].needsUpdate = true; }
}
// a caravan in its order: guard, merchant, drover, the string of camels, those who walk beside it, the rear guard. n camels; o: guard, lost, goods, head (a rider of the realm's own)
function caravanList(n, o) {
  const U = CVN.K, W1 = { walk: 1 }, L = []; if (o.lost) return [['driver', -.1, null], ...Array.from({ length: n }, (_, i) => ['camelbare', 0, (i ? 1 : 3) * U, { tied: 1 }])]; // robbed: this alone is the camel without a load
  if (o.head) L.push([o.head, 0, null, W1]); if (o.guard) L.push(['guard', -.35, L.length ? U : null, W1]); L.push(['cvmerch', .4, L.length ? U : null, W1], ['driver', -.1, 3 * U]);
  for (let k = 1; k <= n; k++) { L.push([camelKind(k, o.goods || 0), 0, (k === 1 ? 3 : 1) * U, { tied: 1 }]); if (k === 2) L.push(['driver2', -1.3, 'side']); if (k === Math.min(4, n)) L.push(['cvold', 1.3, 'side']); }
  if (o.guard) L.push(['guard2', .3, 2 * U, W1]); return L;
}
function caravanParty(P) { let prev = null; if (P.length) P[0].pt.string = 1; for (const e of P) if (e.tied) { e.tie = prev; prev = e; } else if (e.kind === 'driver') prev = e; return P; }
// a point above or below the hand of a rider and a little before or behind it, in the units of the figure
function hostUp(q, h, dy, dz) { const w = hostAt(q, h.i, h.p); return [w[0] + Math.sin(q.th) * dz * q.s, w[1] + dy * q.s, w[2] + Math.cos(q.th) * dz * q.s]; }
// a hunting falcon sitting on the glove, looking the way the horse goes; the feet are at nought
function hawkGeo() { const mb = new MB(), M = RG.M, back = [.23, .165, .11], pale = [.62, .52, .38]; mb.m(M.fur);
  mb.loft([[-.1, -.35, .3], [.7, -.1, .72], [1.9, .1, .98], [3.0, .28, .8], [3.6, .36, .5]].map(([y, z, r]) => ({ c: [0, y, z], ru: r, rv: r * .85, u: [1, 0, 0], v: [0, 0, 1] })), pale, { n: 10 });
  for (const e of [-1, 1]) mb.ell(e * .68, 1.75, -.18, .42, 1.6, .72, back, 8, 6); mb.ell(0, -.5, -.95, .4, 1.5, .2, back, 7, 5); mb.ell(0, 4.05, .5, .58, .56, .64, back, 9, 7); mb.ell(0, 3.9, 1.12, .17, .2, .28, [.05, .045, .04], 6, 5);
  for (const e of [-1, 1]) mb.ell(e * .3, -.05, .25, .16, .22, .34, [.62, .42, .08], 5, 4); mb.m(0); const g = mb.geo(); g.scale(.78, .78, .78); return g; }
// felt, saddle, fork and barrel of the zamburak, in the units of the camel
function zamGun() { if (CVN.gun) return CVN.gun; const mb = new MB(), M = RG.M, iron = [.2, .19, .19], ring = (z, w, y0, y1) => ({ c: [0, (y0 + y1) / 2, z], ru: w, rv: (y1 - y0) / 2, u: [1, 0, 0], v: [0, 1, 0] }); mb.m(M.cloth); mb.loft([ring(-6.4, 3.3, 14.6, 19.6), ring(-6, 3.75, 13.6, 20.6), ring(-1, 3.8, 13.4, 23), ring(4.6, 3.7, 13.6, 20.6), ring(5, 3.3, 14.6, 19.8)], [.42, .1, .1], { n: 16 }); mb.m(M.plain);
  for (const s of [-1, 1]) { mb.limb([s * 2.6, 17.4, 3.4], [-s * .5, 23.6, 3.4], .34, .28, RCOL.wood, 6); mb.limb([s * 3.9, 16.4, 4.2], [s * 3.9, 16.4, -5], .3, .3, RCOL.wood, 6); } mb.m(M.metal); mb.limb([0, 22.6, 3.4], [0, 24.5, 3.4], .3, .26, iron, 7);
  mb.loft([[-1.6, .16], [-1.4, .42], [-1, .3], [-.6, .72], [2.6, .62], [2.7, .74], [3.1, .74], [3.2, .56], [10.4, .44], [10.5, .62], [11.2, .62], [11.3, .3]].map(([z, r]) => ({ c: [0, 24.9 + z * .06, z], ru: r, rv: r, u: [1, 0, 0], v: [0, 1, 0] })), RCOL.brass, { n: 12 }); mb.m(0); return CVN.gun = mb.geo(); }
// figures that stand still on a stage of their own (the soldiers' cards): list of [kind, x, z, yaw]
function hostStage(scene, list, lv) { const cr = HO.cr, keep = HO.scene, out = []; HO.cr = {}; HO.scene = scene; try { for (const [k, x, z, th] of list) hostDraw(LF.geo[k], lv, x, 0, z, th, 1, .1, 0, 0); hostEnd(); for (const k in HO.cr) out.push(HO.cr[k].me); } finally { HO.cr = cr; HO.scene = keep; } return out; }
