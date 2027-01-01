// Шаг войска: идут ли ноги вместе с движением. Без браузера, из папки игры: node <khanates-team>/tools/shag.js [подробно]
// Настоящий updateArmies ведёт войско по дороге, а здесь записано, что получила каждая фигура: место и фаза шага.
// На месте:  ноги перебирают, а фигура стоит.      Скользит: фигура едет, а ноги застыли.
// Мелькает: за кадр прошло больше 0,35 шага, глаз не видит ног или видит их идущими назад.
const RUN = require(require('path').join(process.cwd(), 'tools/world.js'))(), loud = process.argv[2] === 'подробно';
const r = JSON.parse(RUN(`(() => {
  if (typeof anims === 'undefined') globalThis.anims = {}; if (typeof $ === 'undefined') globalThis.$ = () => ({ style: {} }); GFX.anim = true; blobShadow = () => null; flagMatOf = () => null; campGeo = () => new THREE.BufferGeometry(); dustPuff = () => { }; AR.scene = GFX.scene; if (HO && !HO.K) throw new Error('нет HO.K'); hostBegin = () => { }; hostEnd = () => { }; pxPerUnit = () => 10; reqDraw = () => { };
  let rec = null; const keep = hostFigure; hostFigure = function (U, lv, X, Y, Z, th, k, spec, dist, mv) { if (!rec) return; const s = HOST.stride[spec.horse ? 2 : 0] * HO.K, q = rec[spec.horse ? 'конь' : 'пеший'] || (rec[spec.horse ? 'конь' : 'пеший'] = []); if (q.f === rec.f) return; q.f = rec.f; q.push([X, Z, dist / s, mv, s * k]); };
  const seen0 = placeSeen; placeSeen = () => true; const out = []; const ok = new Uint8Array(W.P.length).fill(1), id = Object.keys(G.armies).find(k => G.armies[k].f === G.player), a = G.armies[id], home = W.P[a.city != null ? a.city : G.F[G.player].cap || 0], sv = [a.x, a.y, a.city];
  const ways = []; for (const j of home.adj) { const Z = W.P[j], c = astar(cellAt(home.x, home.y), cellAt(Z.x, Z.y), ok, 30000); if (!c) continue; const pts = [[home.x, home.y]]; for (let i = 0; i < c.length; i += 6) pts.push([cellX(c[i]), cellY(c[i])]); pts.push([Z.x, Z.y]); ways.push([Z, pts]); if (ways.length > 2) break; }
  for (const D of [26, 90, 300]) for (const [Z, pts] of ways) for (const fps of [60, 30, 12]) {
    V.dist = D; V.tx = home.x; V.tz = home.y; V.yaw = 0; AR.g = {}; AR.g0 = {}; AR.march = {}; AR.spot = {}; for (const k in anims) delete anims[k]; [a.x, a.y, a.city] = sv; let now = 1000; rec = null; for (let i = 0; i < 30; i++) { updateArmies(now); now += 1000 / fps; }
    let len = 0; const cum = [0]; for (let i = 1; i < pts.length; i++) cum.push(len += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); a.x = Z.x; a.y = Z.y; a.city = W.P.indexOf(Z); anims[id] = { pts, cum, len, t0: now, dur: clamp(len / armyPace() * 1000, 700, 6000) };
    rec = { f: 0 }; for (let i = 0; i < 900 && (anims[id] || i < 5); i++) { const p = AR.pos[id] || [home.x, 0, home.y]; V.tx = p[0]; V.tz = p[2]; rec.f = i + 1; updateArmies(now); now += 1000 / fps; }
    for (const who of ['конь', 'пеший']) { const q = rec[who]; if (!q || q.length < 5) continue; const dt = 1 / fps; let spot = 0, slide = 0, blur = 0, go = 0, fast = 0;
      for (let i = 1; i < q.length; i++) { const ds = Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]), st = q[i][2] - q[i - 1][2], v = ds / dt / q[i][4]; /* скорость в шагах в секунду */ if (v > .3) go += dt; fast = Math.max(fast, st / dt); if (q[i][3] > .5 && v < .3) spot += dt; if (v > .3 && st < v * dt * .5) slide += dt; if (st > .35) blur += dt; }
      out.push({ way: home.name + '–' + Z.name, D, fps, who, spot, slide, blur, go, fast }); } rec = null; }
  hostFigure = keep; placeSeen = seen0; [a.x, a.y, a.city] = sv; return JSON.stringify(out); })()`));
const bad = r.filter(x => x.spot > .15 || x.slide > .1 || (x.fps >= 30 && x.blur > .1));
for (const x of loud ? r : bad) console.log(`${x.way}, высота ${x.D}, ${x.fps} к/с, ${x.who}: на месте ${x.spot.toFixed(2)} с, скользит ${x.slide.toFixed(2)} с, мелькает ${x.blur.toFixed(2)} с из ${x.go.toFixed(1)} с хода; до ${x.fast.toFixed(1)} шага/с`);
if (!r.length) { console.log('ШАГ: ничего не измерено'); process.exit(2); } console.log(bad.length ? `ШАГ: НЕЧИСТО, ${bad.length} из ${r.length}` : `ШАГ ЧИСТ, проходов ${r.length}`); process.exit(bad.length ? 1 : 0);
