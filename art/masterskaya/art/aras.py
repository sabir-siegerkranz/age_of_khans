"""Шах переходит Аракс, 1795: Ага Мухаммед-хан Каджар верхом в броде, знаменосец, зембуреки на верблюдах, конница сходит с дальнего берега, горы за рекой, вода с отражением.
Читает aras_pole.py после mugam.py и ohota.py. Узоры — tex_aras.py, люди — lyudi/dvor/lyudi_aras.py."""
def _verhom(n, hx, hy, ha, z0, mast, chep, parcha, shag, vv, vb, lea, krn, ser, zol, KT=.30, nod=6, pov=6):   # конь под седлом и всадник двора в седле, как в большой охоте
    import lyudi_aras
    k_ = kon_gl(hx, hy, z0, ha, KT, 'idet', mast, .1, nod, pov); bpy.context.view_layer.update(); VB = sbruya(k_, hx, hy, z0, ha, .1, chep, lea, ser, krn, 0, .66, 1., 0); HM = Matrix.Translation((hx, hy, z0)) @ Matrix.Rotation(ha, 4, 'Z')
    uzdechka(*VB, HM, krn, ser, zol, pov); bpy.context.view_layer.update(); p = HM @ Vector((0, -.07, 3)); ok, seat, *_ = sc.ray_cast(bpy.context.view_layer.depsgraph, p, Vector((0, 0, -1))); print('СЕДЛО', n, ok, seat)
    L_MUG[n] = r = chelovek(n, hx, hy, 0, ha, vv, vb); b, M, o = TELO[n]; IX_ = lyudi_aras.IX; hp = b.H('upperleg01.L'); R3 = Matrix.Rotation(ha, 3, 'Z'); r.location = seat - R3 @ Vector((0, float(hp[1]), float(hp[2]) - .95)) * .1 - Vector((0, 0, .015)); bpy.context.view_layer.update(); W_ = lambda p: r.matrix_world @ Vector([float(c) for c in p]); uzor(n, parcha, shag)
    for sd, L_ in ((1, 'L'), (-1, 'R')):
        ft = b.t[IX_['foot.' + L_]]; Mf = M[IX_['foot.' + L_]]; p = Mf[:3, :3] @ ft + Mf[:3, 3]; p = W_(p) + Vector((0, 0, -.035)); do = set(D.objects); curve([(-.075, 0, -.005), (-.085, 0, .05), (-.055, 0, .12), (0, 0, .145), (.055, 0, .12), (.085, 0, .05), (.075, 0, -.005)], .0095, ser); box(-.080, -.055, -.022, .080, .055, -.008, ser, .004); ring(0, 0, .160, .018, .005, ser, (math.pi / 2, 0, 0)); vmeste(do, p, (0, 0, ha + sd * .2)); k = HM @ Vector((sd * .36, -.02, seat.z - z0 - .12)); polosa([tuple(p + Vector((0, 0, .17))), tuple(p * .5 + k * .5 + Vector((0, 0, .09))), tuple(k)], tuple(R3 @ Vector((0, 1, 0))), .030, .006, lea)
    try:   # круги на воде у ног коня
        pena = D.materials.get('pena') or mat('pena', (206, 204, 190), .25, 0, 0); P = np.array([tuple(k_.matrix_world @ v.co) for v in k_.data.vertices]); P = P[np.abs(P[:, 2]) < .03]; seen = []
        for x, y, _ in P:
            if all((x - a) ** 2 + (y - b_) ** 2 > .05 for a, b_ in seen): seen.append((x, y)); [ring(x, y, .002, R_, t, pena) for R_, t in ((.085, .0035), (.14, .0025))]
        print('НОГИ', n, len(seen))
    except Exception as e: print('НОГИ нет', e)
    return r, b, M, W_, HM, seat
def _zembur(x, y, z, yaw, fr, tone, seed, kw, s=.1):   # зембурек: лёгкая пушка на вертлюге у седла верблюда, пушкарь сидит за ней, сзади флажок
    if not _L: sys.path.insert(0, H0 + '../lyudi/'); cw = os.getcwd(); import lib; os.chdir(cw); _L.append(lib)
    L = _L[0]; O, a, b = L.camel(fr, tone, 0, seed, 0.); do = list(O) if isinstance(O, (list, tuple)) else [O]; h, m = L.rider((fr / 24) % 1, 1, **kw); [D.objects.remove(c, do_unlink=True) for c in list(h.children_recursive) + [h]]; import bmesh
    for c in [m] + list(m.children_recursive):   # без коня у пушкаря остаются повод и стремена в воздухе: убираем всё, что дальше локтя от тела
        if c.type != 'MESH': continue
        bm = bmesh.new(); bm.from_mesh(c.data); bad = [v for v in bm.verts if abs(v.co.x) > 4.3 and v.co.z > 14.5 or v.co.y < -5.5]; print('ПУШКАРЬ', c.name, len(bm.verts), len(bad), [round(k, 1) for k in (min(v.co.x for v in bm.verts), max(v.co.x for v in bm.verts), min(v.co.y for v in bm.verts), max(v.co.y for v in bm.verts))]); bmesh.ops.delete(bm, geom=bad, context='VERTS'); bm.to_mesh(c.data); bm.free()
    m.location = Vector(m.location) + Vector((0, 1.6, float(os.environ.get('ZDZ', 7.0)))); do.append(m); d0 = set(D.objects)
    br = D.materials.get('bronza_z') or mat('bronza_z', (190, 128, 56), .30, 1, .3, 30, .3); dr = D.materials.get('lafet') or mat('lafet', (92, 52, 30), .6, 0, .3, 60, .3); fl = D.materials.get('flazhok') or mat('flazhok', (176, 28, 30), .7, 0, .3, 90, .3)
    rod((0, -1.0, 23.4), (0, -13.5, 26.6), .62, br, .44); [ring(0, -1.0 - 12.5 * t, 23.4 + 3.2 * t, .63 - .17 * t, .13, br, (1.32, 0, 0)) for t in (.02, .45, .98)]; rod((0, -4.6, 20.2), (0, -4.6, 23.6), .22, dr); rod((-1.1, -4.6, 21.6), (1.1, -4.6, 21.6), .18, dr); sph(0, -1.7, 23.1, .55, br, 1)
    rod((0, 6.2, 19.5), (0, 6.2, 33.5), .13, dr); ob('fl', [(0, 6.2, 33.3), (0, 6.2, 29.6), (0, 11.4, 31.2)], [(0, 1, 2)], fl)
    return L.group(do + list(set(D.objects) - d0), x, y, yaw, z, s)
def aras():
    global MEH, CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (0, -3.6, 1.18), (0, 1.35, 1.22), 34, 4.6; q = random.Random(8); w = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_aras; sys.argv = w
    def hf(x, y):
        bank = sm_(24, 29, y + 2.2 * shum(x, y, .12, 5)); kos = sm_(0, .5, x - .55 - .5 * (y + 1.5) + .15 * shum(x, y, .8, 3)) * sm_(2.6, .6, y)
        return -.58 + .03 * shum(x, y, 1.1, 1) + .012 * shum(x, y, 4, 2) + .74 * bank + 1.1 * sm_(30, 70, y) + .68 * kos
    def cf(x, y, z): g = np.clip(.5 + .5 * shum(x, y, .9, 3), 0, 1); d = sm_(27, 34, y); c = mix_((188, 160, 118), (150, 124, 92), g); p = mix_((160, 150, 74), (112, 128, 56), np.clip(.5 + .6 * shum(x, y * 2.2, .16, 7), 0, 1)); return mix_(c, p, d)
    teren(hf, cf, far=95, n=340, bump=.5); h_ = lambda x, y: float(hf(np.array(x), np.array(y))); gr = ((112, 132, 44), (146, 146, 56), (84, 116, 40), (186, 168, 84))
    reka(-9, 60, 0, (74, 84, 70), 1.)
    sush = lambda x, y: h_(x, y) > .03
    kusty(260, hf, lambda x, y: y < 2.6 and sush(x, y), ((150, 150, 70), (196, 176, 96), (112, 128, 56)), (.9, 2.0), 3, 9)
    kamni(70, hf, lambda x, y: y < 2.6 and h_(x, y) > -.02, ((176, 156, 130), (150, 128, 108), (196, 176, 146), (120, 104, 94)), (.02, .07), 4, .10)
    kust([(a, b, h_(a, b), k) for a, b, k in ((-12, 30, 1.6), (-7, 31.5, 1.3), (-2.5, 30.5, 1.8), (3.5, 31, 1.5), (9, 30, 1.9), (14, 32, 1.6), (-17, 33, 2.0), (19, 34, 2.1))], cols=((122, 138, 48), (168, 150, 54), (92, 120, 44)))
    lea = kozha('kozhr', (172, 92, 44), (96, 40, 20)); krn = mat('nedouz', (150, 30, 28), .5, 0, .4, 90, .3); zol = mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1); ser = mat('srb', (222, 216, 204), .20, 1, .25, 50, .12)
    # шах
    hx, hy, ha = -.94, 1.42, -.66; r, b, M, W_, HM, seat = _verhom('agha', hx, hy, ha, h_(hx, hy) - .02, 'narinc', imat('chepr', 'aras/chepr.png', .92, .35, 1.1), '../aras/parcha_sh.png', .80, 2, 40, lea, krn, ser, zol)
    hts = [c for c in r.children_recursive if c.name.startswith('hat') and c.type == 'MESH']; print('ШАПКА', [c.name for c in r.children_recursive][:40])
    if hts:   # джига: золотая розетка с рубином и султан из перьев цапли спереди на шапке
        bpy.context.view_layer.update(); P = np.array([tuple(c.matrix_world @ v.co) for c in hts for v in c.data.vertices]); lo, hi = P.min(0), P.max(0); cc = (lo + hi) / 2; f = np.array((math.sin(ha + math.radians(40)), -math.cos(ha + math.radians(40)), 0)); rad = max(hi[0] - lo[0], hi[1] - lo[1]) / 2 * .93; c = cc + f * rad; c[2] = lo[2] + (hi[2] - lo[2]) * .50; gem = mat('yaqut', (150, 14, 24), .08, 0, 0); zh = mat('incu', (236, 230, 214), .25, 0, 0); per = mat('pero', (244, 240, 228), .6, 0, 0); sd = np.cross(f, (0, 0, 1.))
        sph(*c, .024, zol, .6); sph(*(c + f * .012), .012, gem, 1); [sph(*(c + sd * .03 * math.cos(t) + np.array((0, 0, .03 * math.sin(t))) + f * .004), .0065, zh, 1) for t in [6.2832 * i / 10 for i in range(10)]]
        for i in range(70): t = q.uniform(-1, 1); l = q.uniform(.12, .21); e = c + np.array((0, 0, .02)); curve([tuple(e), tuple(e + sd * t * .02 + np.array((0, 0, l * .5)) + f * .004), tuple(e + sd * t * .075 + np.array((0, 0, l)) - f * .03 * q.random())], .0016, per, res=1)
    # знаменосец за шахом
    bx, by, ba = -.05, 3.45, -.52; r2, b2, M2, W2, HM2, seat2 = _verhom('elemdar', bx, by, ba, h_(bx, by) - .02, 'boz', imat('chepr2', 'baku/gel1.png', .95, .5, 1.05), '../aras/parcha_e.png', .92, 2, -10, lea, krn, ser, zol, KT=.62, nod=2, pov=-4)
    wr = W2(b2.pt(M2, 'wrist.R')); f3 = W2(b2.pt(M2, 'finger3-1.R')); pp = (wr + f3) / 2; znamya(pp.x, pp.y, pp.z - .95, pp.z + 1.75, -1.30, .84, imat('znam_a', 'aras/znamya.png', .42, .15, 1.15), 2); print('ЗНАМЯ', pp)
    # зембуреки в броде
    ZK = (dict(face=1, coatc='#8a2420', acc='#d8b45a', hatc='#1c1512'), dict(face=3, coatc='#2f5a3c', acc='#d8b45a', hatc='#2a1f18'), dict(face=2, coatc='#1f4f74', acc='#c99a3a', hatc='#1c1512'), dict(face=5, coatc='#7a3a1c', acc='#d8b45a', hatc='#241c16'), dict(face=4, coatc='#5a2460', acc='#d8b45a', hatc='#1c1512'))
    for i, (x, y) in enumerate(((-6.3, 11.0), (1.75, 9.2), (4.6, 11.2))): _zembur(x, y, h_(x, y) - .02, -.62 + q.uniform(-.1, .1), 3 + 5 * i, i % 3, i, ZK[i])
    # конница сходит с дальнего берега в воду
    VK = [dict(face=i % 6, coatc=c, acc='#d8b45a', hatc=hc, gun=i % 2) for i, (c, hc) in enumerate((('#8a2420', '#1c1512'), ('#1f4f74', '#2a1f18'), ('#2f5a3c', '#1c1512'), ('#7a3a1c', '#241c16'), ('#5a2460', '#1c1512'), ('#a02a20', '#2a1f18'), ('#27466e', '#1c1512'), ('#8a6a20', '#1c1512')))]
    for i in range(9):
        f = i / 8; y = 19 + 21 * f + q.uniform(-.8, .8); x = -15 + 27 * ((i * .618) % 1) + q.uniform(-.6, .6); vsadnik(x, y, h_(x, y) - .02, -.62 + q.uniform(-.15, .15), (i * .37) % 1, 0, .115, **VK[i % 8])
        if i % 4 == 0: z = h_(x, y); rod((x + .2, y, z + 1.2), (x + .2, y, z + 3.6), .022, wood); ob('fl', [(x + .2, y, z + 3.55), (x + .2, y, z + 2.95), (x - .9, y + .1, z + 3.1), (x - .95, y - .1, z + 3.4)], [(0, 1, 2, 3)], red_)
    gora(70, 6.5, 12, (134, 122, 70), (232, 184, 120), .26, 170, sg=3, z0=-3); gora(130, 19, 9, (84, 96, 124), (168, 156, 190), .42, 300, rough=.9, sg=2); gora_sneg(255, 54, 21, (104, 100, 150), (228, 190, 192), .40, 620, .56, .72, rough=.86, sg=3)
    sc.cycles.use_auto_tile = True; sc.cycles.tile_size = 512; nebo(((0, (255, 216, 150)), (.06, (255, 198, 140)), (.14, (238, 190, 166)), (.24, (156, 178, 208)), (.42, (74, 124, 194)), (1, (40, 82, 160))), (255, 232, 200), .66, (.52, .72), .85); solnce((.74, .60, -.44), 9., (1, .74, .42), .012); myagko(-.9, -2.6, 2.1, 46, .7, (1, .80, .56)); return dict(exp=.20, f=6, ten=.70, verh=.06)
