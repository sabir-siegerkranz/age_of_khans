"""Дервиш у ворот: изразцовый портал, резная створка, двор на закате; вещи дервиша. Читает pole.py (имя dervish) после mugam.py.
Узоры рисует tex_dervish.py, людей считает lyudi/dvor/lyudi_dervish.py."""
def kyashkul(dr, zol, s=.52):   # кяшкуль: лодочка из морского ореха, резной поясок, медная кайма, цепочка дугой. Начало — под дном
    do = set(D.objects); n, m = 64, 28; P = []
    for i in range(n + 1):
        u = -1 + 2 * i / n; w = .150 * max(0, 1 - abs(u) ** 2.3) ** .60; zt = .170 + .100 * abs(u) ** 3; zb = .0 + .175 * abs(u) ** 2.5; t = np.linspace(0, math.pi, m + 1); P.append(np.stack([np.full(m + 1, .33 * u), w * np.cos(t), zt - (zt - zb) * np.sin(t) ** .8], -1))
    P = np.array(P); o = setka('ksh', P, dr, None, False); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = .014
    for k in (0, m): curve([tuple(p) for p in P[::2, k]], .0095, zol)
    for k in (5, m - 5): curve([tuple(p * 1.012) for p in P[4:-4:2, k]], .0042, zol)
    for i in range(10, n - 8, 5): [sph(*(P[i, k] * (1.02, 1.03, 1)), .0085, zol, .8) for k in (3, m - 3)]
    for e in (1, -1):   # носы с кольцом
        a = P[-1 if e > 0 else 0].mean(0); sph(*a, .020, zol, 1.); ring(*(a + (e * .018, 0, .018)), .016, .0045, zol, (math.pi / 2, 0, 0))
    a, b = P[0].mean(0) + (-.02, 0, .03), P[-1].mean(0) + (.02, 0, .03); N = 46
    for i in range(N + 1): t = i / N; x = a[0] + (b[0] - a[0]) * t; z = a[2] - .215 * math.sin(math.pi * t) ** .7; ring(x, -.150 * math.sin(math.pi * t) ** .6, z, .0125, .0036, zol, ((math.pi / 2) * (i % 2), .9 * math.cos(math.pi * t), 0), 1.35)
    E = vmeste(do, (0, 0, 0)); E.scale = (s, s, s); return E
def teber(L_, dr, st, zol, kr):   # тебер дервиша: точёное древко с поясками, лезвие полумесяцем с золотой насечкой, обушок и копьецо. Ось +Z, лезвие в +X
    do = set(D.objects); rod((0, 0, 0), (0, 0, L_), .0135, dr, .0125); [ring(0, 0, z, .0140, .0035, zol) for z in (.02, .05, L_ * .30, L_ * .32, L_ * .74, L_ * .76, L_ - .17, L_ - .02)]; lathe([(0, -.035), (.007, -.02), (.016, 0), (.016, .05), (.013, .055)], 0, 0, 0, zol)
    zc = L_ - .095; t = np.linspace(-1, 1, 41); R_ = .205; out = [(.185 * math.cos(1.15 * v) + .005, zc + .215 * math.sin(1.15 * v)) for v in t]; inn = [(.020 + .058 * abs(v) ** 1.1, zc + (.030 + .160 * abs(v) ** 1.5) * (1 if v > 0 else -1) * (abs(v) > .01)) for v in t]; inn = [(a if abs(v) > .22 else .010, z) for (a, z), v in zip(inn, t)]
    def plast(k, th, m):   # k — от обуха к кромке; кромка тонкая
        V = []; 
        for s in (1, -1):
            for (a, z), (b, w) in zip(inn, out):
                for f in (0, .35, .8, 1.): V.append((a + (b - a) * f, s * th * (1 - f ** 4), z + (w - z) * f))
        n_ = 41 * 4; F = [(i * 4 + j, i * 4 + j + 1, i * 4 + 5 + j, i * 4 + 4 + j) for i in range(40) for j in range(3)]; F += [tuple(n_ + v for v in f[::-1]) for f in F]; F += [(i * 4, i * 4 + 4, n_ + i * 4 + 4, n_ + i * 4) for i in range(40)]; ob('lez', V, F, m, None, True)
    plast(1, .008, st); [curve([(a + (b - a) * f, s * .0078 * (1 - f ** 4) + s * .001, z + (w - z) * f) for (a, z), (b, w) in zip(inn[3:-3], out[3:-3])], .0019, zol) for s in (1, -1) for f in (.22, .66)]
    for s in (1, -1):
        for v in range(8, 34, 5): (a, z), (b, w) = inn[v], out[v]; sph(a + (b - a) * .44, s * .0078, z + (w - z) * .44, .0068, zol, .4)
    box(-.026, -.017, zc - .045, .028, .017, zc + .045, zol, .004); box(-.070, -.011, zc - .018, -.024, .011, zc + .018, zol, .004); sph(-.076, 0, zc, .016, zol); lathe([(0, 0), (.013, .005), (.017, .03), (.010, .075), (0, .135)], 0, 0, L_ - .01, st)
    for k in range(20): a = k * .314; curve([(.012 * math.cos(a), .012 * math.sin(a), zc - .06), (.022 * math.cos(a), .022 * math.sin(a), zc - .10), (.016 * math.cos(a) , .016 * math.sin(a), zc - .19)], .0022, kr, res=1)
    return vmeste(do, (0, 0, 0))
def corek(x, y, z, r, seed=1):   # лепёшка: пухлый край, насечка ромбами, кунжут
    m = D.materials.get('corek') or mat('corek', (206, 140, 66), .62, 0, .5, 20, .35, None, .08); g = D.materials.get('kunj') or mat('kunj', (246, 226, 176), .7); k = D.materials.get('podg') or mat('podg', (134, 74, 30), .8); lathe([(0, .014), (r * .3, .015), (r * .62, .017), (r * .80, .026), (r * .92, .025), (r, .012), (r * .95, 0), (0, 0)], x, y, z, m, 1, 48); q = random.Random(seed); a0 = q.uniform(0, 1)
    for s in (0, 1.1):
        for i in range(-2, 3): c_, n_ = math.cos(a0 + s), math.sin(a0 + s); d = i * r * .25; l = math.sqrt(max(0, (r * .68) ** 2 - d * d)); curve([(x + c_ * t - n_ * d, y + n_ * t + c_ * d, z + .0165) for t in (-l, 0, l)], .0022, k)
    for _ in range(40): a, b = q.uniform(0, 6.28), r * .9 * math.sqrt(q.random()); sph(x + b * math.cos(a), y + b * math.sin(a), z + .018 + .008 * (b > r * .7), .0030, g, .6)
def vinograd(x, y, z, s, m, seed=2):
    q = random.Random(seed)
    for _ in range(46): a, t = q.uniform(0, 6.28), q.random(); r = .040 * s * (1 - t * .55) * math.sqrt(q.random()); sph(x + (t - .5) * .13 * s + r * .3 * math.cos(a), y + r * math.sin(a), z + .012 + abs(r * math.cos(a)) * .9 + .014 * (1 - t), .0125 * s, m, 1.)
def na_ruke(r, b, M, L): bpy.context.view_layer.update(); return lambda nm: r.matrix_world @ Vector([float(c) for c in b.pt(M, nm + '.' + L)])
def dervish():
    """дервиш у ворот: вечернее солнце на изразцовом портале. Старый дервиш сидит босой на ковровой тахте, в руке кяшкуль, у плеча тебер; из резных ворот вышел слуга с хлебом и гранатами, за ним двор на закате"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.0, -4.05, 1.50), (.0, 1.35, .64), 40, 4.3; Y = 1.75; w_ = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_dervish; sys.argv = w_
    zol = mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1); med = mat('latun', (222, 158, 74), .30, .95, .3, 40, .2); st = mat('stal_i', (150, 154, 160), .30, 1, .25, 30, .15); ser = mat('srb', (222, 216, 204), .20, 1, .25, 50, .12); bir = mat('biryuza', (18, 112, 122), .16, 0, .25, 9, .3); oreh = derevo('oreh', (168, 92, 44), (74, 34, 17)); kr = mat('kist_k', (176, 26, 34), .7, 0, 0, 1, .2)
    quad([(-7, -5, -.004), (8, -5, -.004), (8, 9, -.004), (-7, 9, -.004)], kirpich('most', (186, 120, 78), (152, 92, 62), (96, 66, 48), 1, .5, .30, .22, 'XY', .9))
    # портал: изразцы вокруг проёма, по краю золотая нить, выше пояс с цветами; за ним кирпич с росписью в нишах
    X0, w, zs, k = -1.80, 1.60, 1.36, .44; pl = imat('plitka', 'sirvan/plitka.png', .16, .2, 1.); ot = imat('otkos', 'mugam/stena.png', .6, .15, 1.1); prolyot(Y - .10, X0, w, zs, 2.36, pl, .42, ot, bir, .36, .36, k)
    a, b = X0 - .36, X0 + w + .36; iz = imat('dado', 'baku/dado.png', .18, .35, 1.1); quad([(a, Y - .10, 2.36), (b, Y - .10, 2.36), (b, Y - .10, 2.80), (a, Y - .10, 2.80)], iz, ((0, 0), (.94, 0), (.94, 1), (0, 1))); box(a - .05, Y - .15, 2.33, b + .05, Y, 2.375, bir, .01); [box(x - .035, Y - .15, 0, x + .035, Y + .02, 3.2, bir, .012) for x in (a, b)]; [curve([(x, Y - .156, 0), (x, Y - .156, 3.2)], .006, zol) for x in (a, b)]
    fr = imat('friz', 'baku/frieze.png', .2, .3, 1.1); quad([(a, Y - .115, .0), (X0, Y - .115, .0), (X0, Y - .115, .16), (a, Y - .115, .16)], fr, ((0, 0), (.22, 0), (.22, 1), (0, 1))); quad([(X0 + w, Y - .115, .0), (b, Y - .115, .0), (b, Y - .115, .16), (X0 + w, Y - .115, .16)], fr, ((0, 0), (.22, 0), (.22, 1), (0, 1)))
    sten = kirpich('nst', (206, 142, 88), (176, 108, 66), (116, 82, 58), 1, .5, .24, .070); arkada(Y, b + .22, 3, 1.02, .30, 1.22, 5, sten, .24, None, bir, .55); arkada(Y, a - 1.22, 1, 1.0, .22, 1.22, 5, sten, .24, None, bir, .55)
    for i, x in enumerate((a - 1.22, b + .22, b + 1.54, b + 2.86)): quad([(x, Y + .22, .04), (x + 1.02, Y + .22, .04), (x + 1.02, Y + .22, 1.86), (x, Y + .22, 1.86)], imat('pan%d' % i, 'baku/' + ('panel.png', 'panel2.png')[i % 2], .45, .25, 1.05))
    # створки: левая закрыта, правая отворена во двор
    A = lambda u: zs + k * w * max(0, 1 - (u / (w / 2)) ** 2) ** .4; rz = rezba('rvor', (206, 126, 62), (70, 32, 18), .018); xm = X0 + w / 2
    for s, ug in ((1, 0.), (-1, -1.28)):
        do = set(D.objects); W_ = w / 2 - .012; P = [(s * W_ * i / 24, A(w / 2 - W_ * i / 24) - .02) for i in range(25)]; B = [(0, .03)] + P + [(s * W_, .03)]; B_ = B if s < 0 else B[::-1]; m_ = len(B); ob('stv', [(p, -.045, q) for p, q in B_], [tuple(range(m_))], rz, [(p * .50, q * .35) for p, q in B_]); ob('stz', [(p, .03, q) for p, q in B_], [tuple(range(m_))], rz, [(p * .50, q * .35) for p, q in B_]); curve([(p, -.03, q) for p, q in B], .034, oreh, True).data.splines[0].type = 'POLY'
        for z in (.34, .92, 1.42): box(min(0, s * W_), -.062, z - .032, max(0, s * W_), -.040, z + .032, med, .005); [sph(s * W_ * (i + .5) / 7, -.066, z, .021, zol, .8) for i in range(7)]
        ring(s * (W_ - .13), -.088, 1.06, .062, .0105, zol, (math.pi / 2, 0, 0)); sph(s * (W_ - .13), -.070, 1.125, .036, zol, .7); vmeste(do, (X0 if s > 0 else X0 + w, Y + .16, 0), (0, 0, ug))
    n_ = D.materials.new('zakat'); n_.use_nodes = True; t = n_.node_tree; im = t.nodes.new('ShaderNodeTexImage'); im.image = D.images.load(H0 + 'dervish/zakat.png'); e = t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = .95; t.links.new(im.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], t.nodes['Material Output'].inputs[0]); s = 1.45; xn, yn = -.34, 4.6; quad([(xn - s, yn, -.15), (xn + s, yn, -.15), (xn + s, yn, 2 * s - .15), (xn - s, yn, 2 * s - .15)], n_)
    # дервиш и тахта по его посадке
    n = 'dervis'; dx, dy, da = -1.22, .46, .16; L_MUG[n] = r = chelovek(n, dx, dy, 0, da, 4, 8); b, M, o = TELO[n]; uzor(n, '../dervish/loskut.png', 2.5, .9); h = b.H('upperleg01.L'); f0 = float(r['floor']); zt = (float(h[2]) - 4.30 - lyudi_dervish.SID - f0) * .1; ye = (float(h[1]) - 2.75) * .1; kz = D.materials['handskin' + n]; print('ТАХТА', zt, ye)
    for c in r.children:
        if c.name.startswith('boot'): c.data.materials.clear(); c.data.materials.append(kz)
    do = set(D.objects); rt = rezba('rtax', (214, 136, 66), (70, 30, 18), .010); xa, xb, yb = -.66, .62, ye + .74; box(xa, ye, zt - .055, xb, yb, zt - .012, oreh, .008); quad([(xa + .03, ye + .012, zt - .20), (xb - .03, ye + .012, zt - .20), (xb - .03, ye + .012, zt - .05), (xa + .03, ye + .012, zt - .05)], rt, ((0, 0), (1.1, 0), (1.1, .12), (0, .12)))
    for x in (xa + .04, xb - .04):
        for y in (ye + .04, yb - .04): lathe([(0, 0), (.022, 0), (.030, .02), (.018, .05), (.034, .10), (.036, .15), (.020, .19), (.032, .22), (.032, zt - .05)], x, y, 0, oreh, 1, 40)
    nu, nv = 120, 60; u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); Lh = .25; s_ = v * (Lh + .72); yy = np.where(s_ < Lh, ye - .020 - .010 * np.sin(u * 23) * (1 - s_ / Lh), ye - .020 + (s_ - Lh)); zz = np.where(s_ < Lh, zt - Lh + s_, zt + .004); K_ = setka('kover_t', np.stack([xa - .01 + u * (xb - xa + .02), yy, zz], -1), imat('kv_t', 'baku/gel2.png', .95, .4, 1.2), None, False); l = np.zeros(len(K_.data.loops), int); K_.data.loops.foreach_get('vertex_index', l); (K_.data.uv_layers.active or K_.data.uv_layers.new()).data.foreach_set('uv', np.stack([v.ravel()[l], 1 - u.ravel()[l]], -1).ravel()); g = K_.modifiers.new('s', 'SOLIDIFY'); g.thickness = .010
    bh = mat('bahroma', (222, 204, 166), .95, 0, .3, 90, .2); q = random.Random(5); [curve([(x, ye - .022, zt - Lh + .004), (x + q.gauss(0, .003), ye - .026, zt - Lh - .025), (x + q.gauss(0, .006), ye - .024, zt - Lh - .050)], .0024, bh, res=1) for x in np.linspace(xa, xb, 190)]
    mu = cyl(xa + .13, yb - .16, zt + .10, .10, .30, imat('mut', 'ohota/parcha_r.png', .8, .2, 1.2), 'Y') if 0 else pillow(xa + .15, yb - .18, zt + .13, .26, .34, .24, imat('mut', 'ohota/parcha_r.png', .8, .2, 1.3), (0, .1, .1)); kniga_(xb - .17, ye + .20, zt + .014, .35, .17, .23, .045, (28, 86, 78), zol); vmeste(do, (dx, dy, 0), (0, 0, da))
    kosh = mat('kesh', (74, 36, 20), .22, 0, .5, 14, .4); amb = mat('amb', (196, 96, 22), .14, 0, .1, 8, .3, None, .3); H_ = na_ruke(r, b, M, 'L'); p = (H_('finger3-1') * 2 + H_('wrist') + H_('finger2-2')) / 4; E = kyashkul(kosh, zol, .46); E.location = p + Vector((-.01, -.005, .020)); E.rotation_euler = (-.06, .04, .30); print('КЯШКУЛЬ', p)
    H_ = na_ruke(r, b, M, 'R'); p = (H_('finger3-1') + H_('finger3-2') + H_('finger3-3')) / 3; niz = Vector((p.x - .05, p.y - .07, 0)); d = (p - niz).normalized(); E = teber(1.58, oreh, st, zol, kr); E.rotation_mode = 'QUATERNION'; ex = Vector((-1, -.25, 0)); ex = (ex - d * ex.dot(d)).normalized(); E.rotation_quaternion = _osi(ex, d.cross(ex), d).to_quaternion(); E.location = niz + d * .03; print('ТЕБЕР', p)
    from mathutils.bvhtree import BVHTree; Mc = M[lyudi_dervish.IX['spine02']]; T_ = lambda p: Mc[:3, :3] @ np.array(p, float) + Mc[:3, 3]; bt = BVHTree.FromPolygons([tuple(map(float, v)) for v in o['top']], [tuple(int(i) for i in f) for f in o['topF'] if o['topA'][f, 3].max() < .35]); fr_ = Vector((Mc[:3, :3] @ np.array((0, 1., 0))).tolist()); last = None   # чётки на груди
    for t in np.linspace(-1, 1, 400):
        a_ = bt.ray_cast(Vector(T_((1.30 * math.sin(t * 1.57) * (1 - .25 * (1 - abs(t))), -6, 2.75 + 3.1 * abs(t) ** 1.7)).tolist()), fr_)[0]
        if a_ and (last is None or (a_ - last).length > .205): last = a_; sph(*(a_ - fr_ * .11), .105, amb, .95).parent = r
    kis = a_ = bt.ray_cast(Vector(T_((0, -6, 2.70)).tolist()), fr_)[0]
    if a_: [setattr(curve([tuple(a_ - fr_ * .12), tuple(a_ - fr_ * .16 + Vector((math.cos(c) * .09, math.sin(c) * .05, -.45))), tuple(a_ - fr_ * .14 + Vector((math.cos(c) * .11, math.sin(c) * .06, -.85)))], .022, kr, res=1), 'parent', r) for c in np.linspace(0, 6.28, 22)]
    # слуга с подносом
    n = 'nokar'; sx, sy, sa = -.38, .92, -.52; L_MUG[n] = r2 = chelovek(n, sx, sy, 0, sa, 2, -12); b2, M2, _ = TELO[n]; uzor(n, '../dervish/parcha_n.png', 1.0); HL, HR = na_ruke(r2, b2, M2, 'L'), na_ruke(r2, b2, M2, 'R'); p = (HL('finger3-1') + HR('finger3-1') + HL('finger3-2') + HR('finger3-2')) / 4; print('ПОДНОС', p, HL('finger3-1'), HR('finger3-1')); do = set(D.objects)
    tray(0, 0, 0, .215, cop); [corek(-.07 + .010 * i, .035 - .008 * i, .024 + .024 * i, .100 - .004 * i, i) for i in range(3)]; [granat(x, y, .022, r_, i) for i, (x, y, r_) in enumerate(((.085, .085, .042), (.135, .02, .040), (.07, -.01, .038)))]; vinograd(.03, -.115, .024, 1.05, mat('vin', (104, 130, 40), .18, 0, .1, 9, .3, None, .35)); lathe(BOWL, -.095, -.105, .024, cer, .26, 48); vmeste(do, p + Vector((0, 0, .030)), (.10, .06, 0))
    # на земле: ковёр перед тахтой, медный кувшин и чаша, гранаты
    kover(-1.05, -.16, 0, 2.05, .98, imat('kv1', 'sirvan/carpet1.png', .95, .5, 1.25), .05, 0, .003)
    lathe([(0, 0), (.062, 0), (.066, .010), (.040, .030), (.034, .045), (.072, .085), (.098, .140), (.092, .195), (.052, .245), (.028, .285), (.024, .340), (.034, .352), (.026, .362), (.030, .392), (.040, .405), (.034, .404), (.022, .380)], -.36, .05, .014, cop, 1.0, 72); curve([(-.288, .015, .13), (-.23, -.012, .17), (-.215, -.02, .26), (-.185, -.035, .315), (-.16, -.047, .325)], .0105, cop, taper=lambda t: 1.5 - .8 * t); curve([(-.385, .063, .375), (-.435, .085, .365), (-.455, .094, .28), (-.435, .085, .19)], .0070, cop)
    lathe(BOWL, -.60, -.22, .014, cer, .50, 64); [granat(-.60 + a_, -.22 + b_, .050, r_, i) for i, (a_, b_, r_) in enumerate(((-.03, .0, .036), (.035, .02, .034), (.01, -.035, .032)))]
    # справа в тени: розовый куст в кадке и фонарь
    svetilnik(.02, Y - .42, 1.72, .085, med, zol, 2.9, 7)
    lathe([(0, 0), (.16, 0), (.20, .05), (.24, .26), (.27, .30), (.25, .32), (.22, .27), (0, .25)], .62, 1.25, 0, cer, 1, 64); kust([(.62, 1.25, .25, .62)], cols=((70, 112, 46), (96, 134, 58), (54, 88, 40))); rz_ = mat('roza', (206, 34, 52), .6, 0, .3, 40, .3, None, .1)
    for i in range(16): a_, b_, c_ = q.uniform(0, 6.28), q.uniform(.08, .30), q.uniform(.42, .90); [sph(.62 + b_ * math.cos(a_) + q.gauss(0, .010), 1.2 + b_ * .7 * math.sin(a_) + q.gauss(0, .010), c_ + q.gauss(0, .008), .020, rz_, .8) for _ in range(6)]
    # низкое солнце слева спереди, свет двора из ворот, мягкая подсветка
    solnce((.74, .62, -.38), 5.8, (1, .66, .36), .02); myagko(-.55, 2.9, 1.5, 46, .5, (1, .64, .34)); myagko(-.9, -2.6, 1.9, 34, .7, (1, .78, .54)); myagko(-1.0, -1.1, 1.25, 9, .3, (1, .76, .52)); prozhektor((1.0, 2.6, 2.3), (-.40, .9, 1.35), 90, .6, (1, .60, .34), .15, .7)
    nebo(((0, (255, 198, 140)), (.2, (226, 168, 160)), (.5, (134, 134, 186)), (1, (86, 104, 168))), (255, 214, 180), .50); return dict(exp=.18, f=6.5, ten=.80, verh=.06)
