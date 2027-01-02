"""Поход Зубова, 1796: русское войско перед Дербентом. Каменные стены спускаются от Нарын-калы на горе к Каспию и уходят в воду, на море суда флотилии; впереди молодой генерал в седле, пушкарь с банником у бронзовой пушки, гренадер с ружьём, дальше роты пехоты, батарея и палатки.
Читает zubov_pole.py после mugam.py, ohota.py и aras.py. Узор — tex_zubov.py, люди — lyudi/dvor/lyudi_zubov.py."""
def _pushka(br, dr, zh):   # полевая пушка: бронзовый ствол вдоль +y, дубовый лафет в железе, колёса со спицами; ось колёс над нулём
    R = .62; P2 = math.pi / 2; rod((0, -.95, .98), (0, .95, 1.06), .105, br, .074)
    for t, k in ((.0, .020), (.13, .016), (.46, .016), (.90, .014)): ring(0, -.95 + 1.9 * t, .98 + .08 * t, .105 - .031 * t + .008, k, br, (P2, 0, 0))
    ring(0, .93, 1.06, .082, .028, br, (P2, 0, 0)); rod((0, .93, 1.06), (0, .962, 1.061), .046, zh); sph(0, -1.0, .978, .088, br); sph(0, -1.11, .974, .048, br); rod((-.21, -.05, 1.0), (.21, -.05, 1.0), .046, br)
    pr = [(.30, .98), (.32, .80), (-.25, .66), (-1.95, .06), (-2.12, .06), (-2.12, .16), (-.70, .86), (-.15, 1.02)]; n = len(pr)
    for x0 in (-.20, .14): ob('shek', [(x, y, z) for x in (x0, x0 + .06) for y, z in pr], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], dr)
    box(-.17, -1.95, .07, .17, -1.72, .13, dr); box(-.17, -.62, .70, .17, -.46, .80, dr); rod((-.64, 0, R), (.64, 0, R), .045, zh)
    for y_, z_ in ((.12, .90), (-.9, .56), (-1.6, .24)): box(-.21, y_ - .03, z_ - .12, .21, y_ + .03, z_ + .10, zh)
    for x in (-.53, .53):
        ring(x, 0, R, R - .05, .046, dr, (0, P2, 0)); ring(x, 0, R, R, .016, zh, (0, P2, 0)); rod((x - .10, 0, R), (x + .10, 0, R), .088, dr); rod((x - .12, 0, R), (x + .12, 0, R), .04, zh)
        for i in range(12): a = 6.2832 * i / 12; rod((x, 0, R), (x, (R - .06) * math.cos(a), R + (R - .06) * math.sin(a)), .024, dr)
def _korabl(can, bort, och, der, L=30., seed=0):   # судно флотилии: две мачты, прямые паруса, кливер; нос в +y, вода в нуле
    q = random.Random(seed); n, k = 18, 11; V = []; top = lambda t: 2.6 + 2.2 * (2 * t - 1) ** 2 + (1.2 if t < .18 else 0); wd = lambda t: 3.7 * max(0, 1 - abs(2 * t - 1.06) ** 3.2) ** .5 + .05
    for i in range(n):
        t = i / (n - 1)
        for j in range(k): a = math.pi * j / (k - 1); V.append((wd(t) * math.cos(a) * (1 - .25 * math.sin(a)), L * (t - .5), top(t) - (top(t) + 1.4) * math.sin(a) ** .7))
    ob('korp', V, [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(n - 1) for j in range(k - 1)], bort, None, True)
    for s in (0, k - 1): curve([V[i * k + s] for i in range(n)], .16, och)
    for s in (1, k - 2): curve([V[i * k + s] for i in range(n)], .10, och)
    for ym, hm, ws in ((-3., 27., 15.), (7.5, 23., 13.)):
        rod((0, ym, 1.5), (0, ym, hm), .30, der, .13)
        for z0, hs, w in ((5.2, hm * .40, ws), (5.8 + hm * .40, hm * .30, ws * .78)):
            rod((-w / 2 - .4, ym + .25, z0 + hs), (w / 2 + .4, ym + .25, z0 + hs), .13, der); nu, nv = 13, 9; P = []
            for a in range(nv):
                for b_ in range(nu): u = 2 * b_ / (nu - 1) - 1; v = a / (nv - 1); P.append((u * w / 2 * (1 - .04 * (1 - v)), ym + .3 + 1.6 * (1 - u * u) * math.sin(math.pi * (.15 + .8 * v)) ** .8, z0 + v * hs))
            ob('parus', P, [(a * nu + b_, a * nu + b_ + 1, (a + 1) * nu + b_ + 1, (a + 1) * nu + b_) for a in range(nv - 1) for b_ in range(nu - 1)], can, None, True)
        for sd in (-1, 1): [rod((sd * 3.2, ym - 1.5 - 1.2 * i, 3.0), (0, ym, hm * (.60 + .18 * i)), .035, der) for i in range(2)]
    rod((0, L / 2 - 1.5, 4.2), (0, L / 2 + 7, 6.8), .17, der, .09); ob('kliver', [(0, L / 2 + 6.6, 6.9), (0, 8.2, 20.5), (.9, L / 2 + .5, 5.4)], [(0, 1, 2)], can); rod((0, L / 2 + 6.9, 6.8), (0, 7.5, 22.5), .03, der); rod((0, -3., 26.5), (0, -L / 2 + .5, 5.), .03, der)
def _stena(A, B, H, th, zf, m, bash=9, zub=1.7):   # крепостная стена по земле от A к B: зубцы по гребню, квадратные башни через равные промежутки
    A, B = Vector(A), Vector(B); Ln = (B - A).length; d = (B - A) / Ln; nr = Vector((d.y, -d.x)); N = int(Ln / 1.5); V = []; F = []
    for i in range(N + 1):
        p = A + d * (Ln * i / N); z = max(zf(p.x, p.y), 0.)
        for s, zz in ((1, z - 3), (1, z + H), (-1, z + H), (-1, z - 3)): V.append((p.x + nr.x * th / 2 * s, p.y + nr.y * th / 2 * s, zz))
    for i in range(N): a, b_ = 4 * i, 4 * i + 4; F += [(a, b_, b_ + 1, a + 1), (a + 1, b_ + 1, b_ + 2, a + 2), (a + 2, b_ + 2, b_ + 3, a + 3)]
    for j in range(int(Ln / zub)):
        if j % 2: continue
        p = A + d * (zub * (j + .5)); z = max(zf(p.x, p.y), 0.) + H; c = p + nr * (th / 2 - .3); k = len(V)
        for zz in (z - .1, z + 1.0):
            for sa, sb in ((-1, -1), (1, -1), (1, 1), (-1, 1)): q_ = c + d * (zub * .5 * sa) + nr * (.3 * sb); V.append((q_.x, q_.y, zz))
        F += [(k + 4, k + 5, k + 6, k + 7)] + [(k + i, k + (i + 1) % 4, k + 4 + (i + 1) % 4, k + 4 + i) for i in range(4)]
    ob('stena', V, F, m)
    for i in range(bash):
        p = A + d * (Ln * (i + .5) / bash) + nr * (th * .5); z = max(zf(p.x, p.y), 0.); r = th * .72; box(p.x - r, p.y - r, z - 3, p.x + r, p.y + r, z + H + 2.0, m)
        for sx in (-1, 1):
            for sy in (-1, 1): box(p.x + sx * r - .45 * (sx > 0) - .0, p.y + sy * r - .45 * (sy > 0), z + H + 2.0, p.x + sx * r + .45 * (sx < 0), p.y + sy * r + .45 * (sy < 0), z + H + 2.9, m)
def _golova(r, ang):   # где шапка человека: середина, низ, верх, радиус, вперёд и вбок
    bpy.context.view_layer.update(); hts = [c for c in r.children_recursive if c.name.startswith('hat') and c.type == 'MESH']; P = np.array([tuple(c.matrix_world @ v.co) for c in hts for v in c.data.vertices]); lo, hi = P.min(0), P.max(0)
    f = np.array((math.sin(ang), -math.cos(ang), 0.)); return (lo + hi) / 2, lo, hi, max(hi[0] - lo[0], hi[1] - lo[1]) / 2 * .93, f, np.cross(f, (0, 0, 1.))
def _dvuugolka(r, ang, fetr, zol, per, q):   # генеральская шляпа: два поля подняты и сшиты по углам, золотой галун и петлица, белый плюмаж по краю
    cc, lo, hi, rad, f, sd = _golova(r, ang); z0 = lo[2] + .012; Wd = rad * 1.85; nu, nv = 25, 6; up = np.array((0, 0, 1.))
    for sg, hk in ((1, 1.45), (-1, 1.62)):
        P = []
        for b_ in range(nv):
            for a in range(nu): u = 2 * a / (nu - 1) - 1; v = b_ / (nv - 1); e = max(0, 1 - u * u); p = np.array((cc[0], cc[1], z0)) + sd * Wd * u * (1 + .04 * v) + f * sg * rad * ((1.06 * (1 - v) + .42 * v) * e ** .5 + .03 * math.sin(3.14 * v)) + up * (rad * hk * e ** .65 * v - .012 * abs(u) ** 2); P.append(tuple(p))
        o = ob('pole', P, [(b_ * nu + a, b_ * nu + a + 1, (b_ + 1) * nu + a + 1, (b_ + 1) * nu + a) for b_ in range(nv - 1) for a in range(nu - 1)], fetr, None, True); w = o.modifiers.new('s', 'SOLIDIFY'); w.thickness = .006; curve([P[(nv - 1) * nu + a] for a in range(nu)], .0045, zol)
        for a in range(2, nu - 2):
            for _ in range(7): e = np.array(P[(nv - 1) * nu + a]) + sd * q.uniform(-.006, .006); l = q.uniform(.012, .026); curve([tuple(e), tuple(e + up * l * .6 + f * sg * q.uniform(-.004, .006)), tuple(e + up * l + sd * q.uniform(-.008, .008) - f * sg * .006)], .0022, per, res=1)
        if sg > 0: c = P[2 * nu + nu // 2 + 3]; t = P[(nv - 1) * nu + nu // 2 + 2]; curve([c, tuple((np.array(c) + np.array(t)) / 2 + f * .004), t], .0035, zol); sph(*(np.array(c) + f * .004), .011, zol, 1)
def _kaska(r, ang, med, grb, kozh_):   # каска потёмкинской формы: войлочный колпак с медной бляхой, козырёк, поперечный гребень из шерсти
    cc, lo, hi, rad, f, sd = _golova(r, ang); up = np.array((0, 0, 1.)); h = hi[2] - lo[2]; zc = lo[2] + .30 * h; c0 = np.array((cc[0], cc[1], 0.))
    curve([tuple(c0 + sd * rad * 1.04 * math.cos(t) + up * (zc + (hi[2] - zc + .030) * math.sin(t))) for t in np.linspace(-.12, math.pi + .12, 19)], .024, grb)
    nu, nv = 9, 5; P = [tuple(c0 + (f * math.cos(a) + sd * math.sin(a)) * rad * 1.045 + up * (lo[2] + .012 + (.72 * h) * v * (1 - .25 * (a / .5) ** 2))) for v in np.linspace(0, 1, nv) for a in np.linspace(-.5, .5, nu)]; ob('blyaha', P, [(b_ * nu + a, b_ * nu + a + 1, (b_ + 1) * nu + a + 1, (b_ + 1) * nu + a) for b_ in range(nv - 1) for a in range(nu - 1)], med, None, True)
    A_ = np.linspace(-.95, .95, 13); P = [tuple(c0 + (f * math.cos(a) + sd * math.sin(a)) * (rad * 1.0 + k * .045 * math.cos(a * 1.5)) + up * (lo[2] + .014 - k * .012)) for k in (0, 1) for a in A_]; ob('kozyr', P, [(a, a + 1, 13 + a + 1, 13 + a) for a in range(12)], kozh_, None, True).modifiers.new('s', 'SOLIDIFY').thickness = .004
def _v_ruke(n, r, zf, L):   # древко в правой руке человека: от земли у ноги через кулак; отдаёт низ и направление
    b, M, o = TELO[n]; bpy.context.view_layer.update(); W = lambda nm: r.matrix_world @ Vector([float(c) for c in b.pt(M, nm + '.R')]); p = (W('finger3-1') + W('finger3-2') + W('finger3-3')) / 3; niz = Vector((p.x - .04, p.y - .06, 0)); niz.z = zf(niz.x, niz.y); d = (p - niz).normalized(); return niz, d
def _stroy(PR, k, x, y, z, a, t, **kw):   # строй: первые двенадцать солдат настоящие, остальные — их копии с той же сеткой, память не растёт
    if len(PR) < k:
        do = set(D.objects); vsadnik(x, y, z, a, t, 1, .1, **kw); PR.append(next(o for o in set(D.objects) - do if o.name.startswith('vs'))); return
    E = PR[int(t * 977) % len(PR)]; E2 = E.copy(); sc.collection.objects.link(E2); mp = {E: E2}
    for c in E.children_recursive: c2 = c.copy(); sc.collection.objects.link(c2); mp[c] = c2
    for c, c2 in mp.items():
        if c is not E: c2.parent = mp[c.parent]; c2.matrix_parent_inverse = c.matrix_parent_inverse.copy()
    E2.location, E2.rotation_euler = (x, y, z), (0, 0, a)
def _shtany(n, r, m):   # ноги в штанах: от бедра к колену и в голенище, чтобы сапог не висел под подолом
    b, M, o = TELO[n]; bpy.context.view_layer.update(); W = lambda nm: r.matrix_world @ Vector([float(c) for c in b.pt(M, nm)])
    for L_ in 'LR': a, k, f = W('upperleg01.' + L_), W('lowerleg01.' + L_), W('foot.' + L_); rod(tuple(a), tuple(k), .088, m, .064); sph(*k, .064, m); rod(tuple(k), tuple(k + (f - k) * .75), .064, m, .048)
def _sustav(px, py):   # закрыть щель на суставе коня: луч из камеры в точку кадра, туда — шар той же масти
    bpy.context.view_layer.update(); c = Vector(CAM); f = (Vector(TGT) - c).normalized(); rt = f.cross(Vector((0, 0, 1))).normalized(); up = rt.cross(f); dg = bpy.context.view_layer.depsgraph; H_ = []
    for dy in (-14, 14):
        d = (f + rt * ((px / 1600 - .5) * 2 * 18 / LN) + up * ((.5 - (py + dy) / 900) * 2 * 18 / LN * 9 / 16)).normalized(); h = sc.ray_cast(dg, c, d); print('СУСТАВ', h[0], h[1], h[4].name if h[4] else None); H_.append((h, d))
    if all(h[0] and h[4].name.startswith('kon') for h, d in H_): p = (H_[0][0][1] + H_[1][0][1]) / 2 + H_[0][1] * .035; o = sph(*p, .030, D.materials.get('sustav') or mat('sustav', (40, 24, 16), .9, 0, .3, 40, .3), 1.2); print('СУСТАВ закрыт', p)
def zubov():
    global MEH, CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (0, -3.6, 1.30), (0, 1.35, 1.40), 34, 4.6; q = random.Random(8); w = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_zubov; sys.argv = w
    xs = lambda y: -2.6 - (y + 3.6) * (.25 - .04 * sm_(12, 40, y))   # берег: море слева, залив подходит ближе к середине
    def hf(x, y):
        d = x - xs(y); land = sm_(-.5, 2.5 + .03 * np.clip(y, 0, 200), d + .6 * shum(x, y, .35, 5)); hill = 42 * np.exp(-((x - 14) / 50) ** 2 - ((y - 204) / 42) ** 2)
        return -.55 + .67 * land + .03 * shum(x, y, 1.1, 1) * land + .012 * shum(x, y, 4, 2) + hill * land + 30 * sm_(40, 220, d) + .5 * sm_(3, 30, d)
    def cf(x, y, z):
        d = x - xs(y); g = np.clip(.5 + .5 * shum(x, y, .9, 3), 0, 1); c = mix_((156, 146, 70), (104, 126, 54), g); c = mix_(c, (176, 144, 100), np.clip(.55 - .5 * shum(x, y, .5, 9), 0, 1) * sm_(9, 2, y)); c = mix_((222, 204, 160), c, sm_(1.2, 5 + .04 * np.clip(y, 0, 200), d + .8 * shum(x, y, .4, 6)))
        return mix_(c, mix_((204, 180, 132), (116, 126, 62), np.clip(.5 + .8 * shum(x, y, .09, 11) + .5 * shum(x, y, .31, 12), 0, 1)), sm_(3, 26, z) * .85)
    teren(hf, cf, far=330, n=360, bump=.5); h_ = lambda x, y: float(hf(np.array(float(x)), np.array(float(y))))
    o = reka(-9, 60, 0, (40, 92, 112), 1.)
    for v, p in zip(o.data.vertices, ((-900, -9), (140, -9), (140, 1500), (-900, 1500))): v.co = (*p, 0)
    kusty(300, hf, lambda x, y: y < 14 and x - xs(y) > 2.2, ((150, 150, 70), (196, 176, 96), (112, 128, 56)), (.8, 1.8), 14, 9)
    kamni(90, hf, lambda x, y: y < 8 and x - xs(y) > .3, ((196, 180, 150), (160, 140, 116), (214, 198, 166), (130, 114, 100)), (.015, .05), 6, .08)
    lea = kozha('kozhr', (60, 34, 20), (28, 16, 10)); krn = mat('nedouz', (120, 22, 26), .5, 0, .4, 90, .3); zol = mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1); ser = mat('srb', (222, 216, 204), .20, 1, .25, 50, .12)
    br = mat('bronza_p', (196, 138, 62), .28, 1, .3, 40, .25); dr = derevo('lafet', (86, 58, 30), (46, 30, 16), .3, .25); zh = mat('zhelezo', (34, 32, 32), .45, 1, .3, 50, .3); fetr = mat('fetr', (14, 13, 12), .9, 0, .2, 120, .15); per = mat('pero', (244, 240, 228), .6, 0, 0); stal = mat('stal', (190, 192, 196), .22, 1, .1, 60, .1)
    # генерал
    uz_ = globals()['uzor']; globals()['uzor'] = lambda *a, **k: None
    hx, hy, ha = -.52, 1.42, -.66; r, b, M, W_, HM, seat = _verhom('zubov', hx, hy, ha, h_(hx, hy) - .02, 'tund', imat('chepr_z', 'zubov/chepr.png', .92, .35, 1.1), '', 1., 2, 40, lea, krn, ser, zol)
    globals()['uzor'] = uz_; [_sustav(px_, py_) for px_, py_ in ((547, 667), (558, 672), (569, 677), (579, 681))]; _dvuugolka(r, ha + math.radians(40), fetr, zol, per, q)
    # пушка, пушкарь с банником, ядра, ведро
    px, py, pa = 2.05, 3.55, .30; do = set(D.objects); _pushka(br, dr, zh); vmeste(do, (px, py, h_(px, py) - .01), (0, 0, pa))
    gx, gy = .62, 3.05; r2 = chelovek('pushkar', gx, gy, h_(gx, gy), -.50, 0, 18); _kaska(r2, -.50 + math.radians(18), zol, mat('greben', (226, 188, 84), .95, 0, .6, 200, .3), lea)
    niz, d = _v_ruke('pushkar', r2, h_, 2.3); ov = mat('ovchina', (226, 214, 188), .95, 0, .8, 150, .3); rod(tuple(niz), tuple(niz + d * 2.25), .017, wood); rod(tuple(niz + d * 2.0), tuple(niz + d * 2.32), .058, ov); rod(tuple(niz), tuple(niz + d * .13), .046, wood)
    sht = mat('shtany', (150, 30, 26), .9, 0, .4, 120, .2); _shtany('pushkar', r2, sht)
    ch = mat('chugun', (30, 30, 32), .5, 1, .3, 60, .3)
    for i, (a, b_, c) in enumerate(((0, 0, 0), (1, 0, 0), (2, 0, 0), (.5, .87, 0), (1.5, .87, 0), (1, 1.73, 0), (.5, .29, .82), (1.5, .29, .82), (1, 1.16, .82), (1, .58, 1.63))): x, y = 2.9 + a * .125, 2.35 + b_ * .125; sph(x, y, h_(x, y) + .06 + c * .125, .062, ch)
    lathe([(.0, 0), (.12, 0), (.15, .30), (.155, .31), (.14, .31), (.11, .02)], 1.15, 2.2, h_(1.15, 2.2), dr, 1, 24); [ring(1.15, 2.2, h_(1.15, 2.2) + z_, .128 + z_ * .1, .008, zh) for z_ in (.05, .24)]
    # гренадер с ружьём позади
    ex, ey = 1.25, 5.2; r3 = chelovek('grenader', ex, ey, h_(ex, ey), .30, 0, -14); _kaska(r3, .30 - math.radians(14), zol, mat('greben2', (236, 230, 214), .95, 0, .6, 200, .3), lea)
    niz, d = _v_ruke('grenader', r3, h_, 1.5); sd = Vector((d.y, -d.x, 0)).normalized() * .0; lz = mat('lozha', (70, 40, 20), .4, 0, .3, 30, .3); rod(tuple(niz), tuple(niz + d * .36), .040, lz, .026); rod(tuple(niz + d * .34), tuple(niz + d * 1.12), .024, lz, .016); rod(tuple(niz + d * .40 + Vector((0, -.02, 0))), tuple(niz + d * 1.46 + Vector((0, -.012, 0))), .0105, stal); rod(tuple(niz + d * 1.44 + Vector((.012, -.012, 0))), tuple(niz + d * 1.86 + Vector((.012, -.012, 0))), .006, stal, .002)
    _shtany('grenader', r3, sht)
    for t in (.62, .88, 1.10): rod(tuple(niz + d * t), tuple(niz + d * (t + .03)), .027, zol)
    # пехота: роты идут к стенам, офицеры верхом
    SOL = lambda i, c='#1f4a2e': dict(face=i % 6, coatc=c, acc='#b0221c', hat='tricorn', hatc='#141210', gun=1, gaz=0, arms=0, beard=0, sash='#e6dfcc')
    PEH = []; PUS = []
    for (x0, y0, ya, nr, nf) in ((2.2, 15., math.pi + .30, 3, 12), (10.5, 25., math.pi + .42, 3, 14)):
        fx, fy = math.cos(ya), math.sin(ya)
        for i in range(nr):
            for j in range(nf): x = x0 + (j - nf / 2) * .78 * fx + i * 1.15 * fy + q.uniform(-.05, .05); y = y0 + (j - nf / 2) * .78 * fy - i * 1.15 * fx; _stroy(PEH, 12, x, y, h_(x, y), ya, ((i * nf + j) * .37) % 1, **SOL(i * nf + j))
    for i, (x, y) in enumerate(((3.6, 10.6), (5.0, 12.0), (13., 33.))): vsadnik(x, y, h_(x, y), math.pi + .5 - .5 * i, (i * .41) % 1, 0, .105, **{**SOL(i + 2), 'arms': 1})
    # батарея бьёт по стене
    for i, (x, y) in enumerate(((6.5, 33.), (9.2, 34.4), (11.9, 35.8))):
        do = set(D.objects); _pushka(br, dr, zh); vmeste(do, (x, y, h_(x, y)), (0, 0, .35))
        for k in range(2): _stroy(PUS, 2, x + (-.9 if k else .95), y - .5 - .3 * k, h_(x, y), math.pi + .3, (i * 2 + k) * .31 % 1, **{**SOL(i + k, '#a3261e'), 'gun': 0, 'acc': '#161412'})
    dm = D.materials.new('dym'); dm.use_nodes = True; t = dm.node_tree; t.nodes.clear(); v = t.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Color'].default_value = (1, .97, .92, 1); v.inputs['Density'].default_value = .10; t.links.new(v.outputs[0], t.nodes.new('ShaderNodeOutputMaterial').inputs['Volume'])
    for i in range(16): k = i / 15; sph(8.6 - 1.6 * k + q.uniform(-.8, .8) * (.4 + k), 37. + 3. * k + q.uniform(-.8, .8), 1.3 + 2.4 * k ** 1.3 + q.uniform(-.3, .3), .7 + 1.2 * k + q.uniform(0, .4), dm, .8)
    # палатки лагеря
    can = mat('holst', (232, 222, 198), .95, 0, .35, 30, .12); tm = mat('temno', (40, 30, 24), .9, 0, 0)
    for i in range(7):
        for j in range(6):
            x = 12 + i * 5.2 + j * 2.2 + q.uniform(-.3, .3); y = 40 + j * 7.5 - i * 1.4; z = h_(x, y); a = .35 + q.uniform(-.06, .06)
            if (i + j) % 5 == 4: continue
            do = set(D.objects); ob('pal', [(-1.25, -1.7, 0), (1.25, -1.7, 0), (0, -1.7, 2.05), (-1.25, 1.7, 0), (1.25, 1.7, 0), (0, 1.7, 2.05)], [(0, 1, 2), (5, 4, 3), (0, 2, 5, 3), (1, 4, 5, 2)], can); ob('vh', [(-.30, -1.72, 0), (.30, -1.72, 0), (0, -1.72, 1.45)], [(0, 1, 2)], tm); vmeste(do, (x, y, z - .02), (0, 0, a))
    for i in range(35): x = (-1.5, 1.6, 4.6)[i] if i < 3 else 10 + (i % 8) * 4.6 + (i // 8) * 2.; y = 30 + i if i < 3 else 72 + (i // 8) * 9.5 - (i % 8) * 1.2; do = set(D.objects); kp = 1 if i < 3 else 1.7; ob('pal', [(-1.25 * kp, -1.7 * kp, 0), (1.25 * kp, -1.7 * kp, 0), (0, -1.7 * kp, 2.05 * kp), (-1.25 * kp, 1.7 * kp, 0), (1.25 * kp, 1.7 * kp, 0), (0, 1.7 * kp, 2.05 * kp)], [(0, 1, 2), (5, 4, 3), (0, 2, 5, 3), (1, 4, 5, 2)], can); ob('vh', [(-.30 * kp, -1.72 * kp, 0), (.30 * kp, -1.72 * kp, 0), (0, -1.72 * kp, 1.45 * kp)], [(0, 1, 2)], tm); vmeste(do, (x, y, h_(x, y) - .02), (0, 0, .3)); continue
    for i in range(0): x = -7 + i * 3.1; y = 47 + (i % 2) * 5.5; do = set(D.objects); ob('pal', [(-1.25, -1.7, 0), (1.25, -1.7, 0), (0, -1.7, 2.05), (-1.25, 1.7, 0), (1.25, 1.7, 0), (0, 1.7, 2.05)], [(0, 1, 2), (5, 4, 3), (0, 2, 5, 3), (1, 4, 5, 2)], can); ob('vh', [(-.30, -1.72, 0), (.30, -1.72, 0), (0, -1.72, 1.45)], [(0, 1, 2)], tm); vmeste(do, (x, y, h_(x, y) - .02), (0, 0, .3))
    # Дербент: две стены от моря к Нарын-кале, дома между ними, цитадель на горе
    km = kirpich('stena_d', (214, 186, 134), (190, 160, 110), (150, 124, 88), 1., .5, 1.1, .5, 'XZ', .7); A, B = (-40., 91.), (12., 178.); _stena(A, B, 8., 3., h_, km, 10); _stena((-44., 133.), (-10.5, 191.), 8., 3., h_, km, 6)
    gp = Vector(A) + (Vector(B) - Vector(A)) * .72 + Vector((1.5, -.87)); box(gp.x - 1.2, gp.y - 1.2, h_(gp.x, gp.y) - 1, gp.x + 1.2, gp.y + 1.2, h_(gp.x, gp.y) + 4.6, tm)
    gl = [mat('glina%d' % i, c, .95, 0, .4, 8, .15) for i, c in enumerate(((206, 180, 134), (188, 158, 112), (220, 200, 160), (170, 140, 100)))]
    SAD = []
    for k_ in range(5):   # кроны садов: пять мятых шаров на всех, ставятся копиями
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1, location=(0, 0, -80)); o_ = bpy.context.object; tx = D.textures.new('sad%d' % k_, 'VORONOI'); tx.noise_scale = .55 + .12 * k_; w_ = o_.modifiers.new('d', 'DISPLACE'); w_.texture = tx; w_.strength = .7; w_.texture_coords = 'LOCAL'; bpy.ops.object.modifier_apply(modifier='d'); o_.data.materials.append(mat('sad%d' % k_, ((46, 70, 38), (64, 86, 42), (38, 60, 36), (78, 94, 48), (54, 76, 36))[k_], .95, 0, .9, 2.5, .45)); bpy.ops.object.shade_smooth(); SAD.append(o_.data)
    def sad_(x, y, z, k_, sq): o_ = D.objects.new('sad', q.choice(SAD)); sc.collection.objects.link(o_); o_.location = (x, y, z); o_.rotation_euler = (q.uniform(-.3, .3), q.uniform(-.3, .3), q.uniform(0, 6.3)); o_.scale = (k_ * q.uniform(.8, 1.3), k_, k_ * sq)
    for i in range(220):
        t = q.uniform(.22, 1.05); s = q.uniform(4, 22); p = Vector(A) + (Vector(B) - Vector(A)) * t + Vector((-.866, .5)) * s; z = h_(p.x, p.y); a, b_, c = q.uniform(1.3, 2.5), q.uniform(1.3, 2.4), q.uniform(2.2, 3.8); box(p.x - a, p.y - b_, z - 2, p.x + a, p.y + b_, z + c, q.choice(gl)); [box(p.x - a + (k_ + .5) * a * 2 / 3 - .22, p.y - b_ - .06, z + c - 1.5, p.x - a + (k_ + .5) * a * 2 / 3 + .22, p.y - b_, z + c - .7, tm) for k_ in range(3) if q.random() < .7]
        if i % 2 == 0: t = q.uniform(.3, 1.); s = q.uniform(3, 24); p = Vector(A) + (Vector(B) - Vector(A)) * t + Vector((-.866, .5)) * s; k_ = q.uniform(.7, 1.3); sad_(p.x, p.y, h_(p.x, p.y) + k_ * 1.2, k_, q.uniform(1.1, 1.7))
    for i in range(420):
        y = q.uniform(40, 300); x = xs(y) + q.uniform(4, 150); k_ = q.uniform(.3, .9) * (1 + y / 200)
        if abs(x - 2) < 16 and y < 80 or (8 < x < 52 and 62 < y < 116) or 0 < (x + 40) * .866 - (y - 91) * .5 < 3: continue
        sad_(x, y, h_(x, y) + k_ * .4, k_, q.uniform(.6, 1.2))
    cx, cy = 7.5, 197.; cz = h_(cx, cy) - 2
    for P0, P1 in (((-15, -8), (15, -8)), ((15, -8), (15, 9)), ((15, 9), (-15, 9)), ((-15, 9), (-15, -8))): _stena((cx + P0[0], cy + P0[1]), (cx + P1[0], cy + P1[1]), 6.5, 2.4, lambda x, y: cz, km, 3)
    box(cx - 7, cy - 2, cz - 4, cx + 4, cy + 5, cz + 9., gl[2]); box(cx - 7.5, cy - 2.5, cz + 9., cx + 4.5, cy + 5.5, cz + 9.5, gl[1]); sph(cx + 9, cy + 1, cz + 7., 2.6, gl[2], .8); box(cx + 6.4, cy - 1.6, cz - 4, cx + 11.6, cy + 3.6, cz + 7., gl[2])
    # суда на море
    bort = mat('bort', (58, 40, 28), .7, 0, .3, 20, .2); och = mat('ohra', (196, 150, 70), .7, 0, 0); mch = derevo('machta', (120, 84, 46), (70, 46, 24), .3, .2)
    for i, (x, y, a, s) in enumerate(((-97., 210., 2.3, 1.), (-185., 480., 2.0, 1.1), (-52., 330., 2.6, 1.))): do = set(D.objects); _korabl(can, bort, och, mch, 30., i); vmeste(do, (x, y, 0), (0, 0, a), s)
    # хребет уходит вдоль берега вдаль
    for hh, cxy, c, hz, sd_ in ((70, (100, 525), (96, 110, 92), .34, 12), (120, (230, 640), (92, 104, 128), .50, 9)):
        do = set(D.objects); gora(0, hh, sd_, c, (196, 186, 196), hz, 430, rough=.9, sg=2); [setattr(o_, 'rotation_euler', (0, 0, math.radians(-67))) or setattr(o_, 'location', (*cxy, 0)) for o_ in set(D.objects) - do]
    sc.cycles.use_auto_tile = True; sc.cycles.tile_size = 512; nebo(((0, (255, 222, 170)), (.06, (250, 208, 160)), (.14, (226, 200, 186)), (.24, (150, 182, 214)), (.42, (72, 128, 198)), (1, (38, 84, 164))), (255, 236, 208), .66, (.52, .72), .85); solnce((.74, .60, -.44), 9., (1, .76, .46), .012); myagko(-.9, -2.6, 2.1, 46, .7, (1, .80, .56)); return dict(exp=.20, f=10, ten=.70, verh=.06)
