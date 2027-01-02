"""Бунт учеников медресе: двор с айваном в изразцах, ученики и старый мюдеррис. Читает telebe_pole.py после mugam.py и dervish.py; telebe_proba — позы без ткани.
Узоры рисует tex_telebe.py, людей считает lyudi/dvor/lyudi_telebe.py."""
def telebe_proba():
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (0, -4.05, 1.35), (0, 1.35, 1.03), 40, 5.; w = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_telebe as LA; import lyudi_mugam as LM; sys.argv = w; sk = mat('telo', (200, 150, 120), .7)
    for n, x, y, z, yaw in MESTA:
        C = LM.spec(n); b = LM.Body(C['P']); M = LM.dvor.pose(b, C['leg'], hands=C['hands'], lean=C['lean'], nod=C['nod'], turn=C['turn'])[0]; bv = [b.F[j] for j in b.bf]; r = D.objects.new('r' + n, None); sc.collection.objects.link(r); V = b.skin(M, b.V, b.W); o = LM.mobj('t', V, bv); o.data.materials.append(sk); o.parent = r; k = .1 * C.get('scale', 1); r.scale = (k,) * 3; lo = V[sorted({i for f in bv for i in f})][:, 2].min(); r.location = (x, y, z - lo * k); r.rotation_euler = (0, 0, yaw)
    quad([(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], mat('p', (120, 110, 100), .9)); box(-4, 1.5, 0, 4, 6, .16, mat('p2', (120, 130, 150), .9)); prozhektor((-2, -4, 4), (0, 0, .7), 1400, 1., (1, 1, 1), .3); nebo(((0, (200, 200, 210)), (1, (180, 190, 210))), (190, 190, 200), .8); return dict(exp=0., f=16, ten=0, verh=0)
MESTA = (('guclu', -1.90, 1.02, 0, .50), ('natiq', -1.16, .50, 0, .62), ('corekci', -.76, 1.84, .16, .36), ('muderris', -.285, .62, 0, -.72))
def tufli_(r, c, zol):   # кожаные башмаки поверх стопы: гладкая форма без пальцев, носок чуть вверх, золотая строчка
    import bmesh; m = D.materials.get('tuf%d' % c[0]) or kozha('tuf%d' % c[0], c, tuple(int(v * .5) for v in c))
    for o in [c_ for c_ in r.children if c_.name.startswith('boot')]:
        M = o.matrix_local; P = np.array([tuple(M @ v.co) for v in o.data.vertices]); lo = float(r['floor'])
        for e in (1, -1):
            Q = P[(np.sign(P[:, 0]) == e)]
            if len(Q) < 20: continue
            z0 = Q[:, 2].min(); Q = Q[Q[:, 2] < z0 + .95]; b = bmesh.new(); [b.verts.new(tuple(p)) for p in Q]; h = bmesh.ops.convex_hull(b, input=b.verts); bmesh.ops.delete(b, geom=[v for v in b.verts if not v.link_faces], context='VERTS'); me = D.meshes.new('tuf'); b.to_mesh(me); b.free(); t = D.objects.new('tuf', me); sc.collection.objects.link(t); t.parent = r; me.materials.append(m)
            g = t.modifiers.new('r', 'REMESH'); g.mode = 'VOXEL'; g.voxel_size = .05; g.use_smooth_shade = True; g = t.modifiers.new('s', 'SMOOTH'); g.factor = .5; g.iterations = 8; g = t.modifiers.new('d', 'DISPLACE'); g.mid_level = 0; g.strength = .07
def grid_ob(n, P, m, uv):   # сетка точек с развёрткой: P (ряды, столбцы, 3), uv той же формы
    a, b = P.shape[:2]; i = np.arange(a * b).reshape(a, b); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); return ob(n, [tuple(map(float, p)) for p in P.reshape(-1, 3)], [tuple(map(int, f)) for f in F], m, [tuple(map(float, p)) for p in uv.reshape(-1, 2)], True)
def svod(x0, w, y0, y1, zs, k, m, kant, zol, sh=1.1):   # айван внутри: бока и свод одной лентой в изразцах
    xm = x0 + w / 2; A = [(x0, z) for z in np.linspace(0, zs, 8)] + [(xm - w / 2 * math.cos(t), zs + k * w * math.sin(t) ** .8) for t in np.linspace(0, math.pi / 2, 24)[1:]]; A += [(2 * xm - p, q) for p, q in A[::-1][1:]]; A = np.array(A); s = np.r_[0, np.cumsum(np.hypot(*np.diff(A, axis=0).T))]; Y = np.linspace(y0, y1, 6); P = np.stack([np.stack([A[:, 0], np.full(len(A), y), A[:, 1]], -1) for y in Y], 1); uv = np.stack(np.meshgrid(s / sh, Y / sh, indexing='ij'), -1); grid_ob('svod', P, m, uv)
    for y, r in ((y0 - .012, .030), (y1 - .03, .022)): curve([(p, y, q) for p, q in A], r, kant)
    curve([(xm + (p - xm) * 1.055, y0 - .010, q if q < zs else zs + (q - zs) * 1.06) for p, q in A], .009, zol)
def nadet_abu(n, r, tex):
    import lyudi_telebe as LT
    b, M, o = TELO[n]; P = LT.aba(n, b, M, o); nu, nv = P.shape[:2]; u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(1, 0, nv), indexing='ij'); m = imat('aba' + n, 'telebe/' + tex, .85, .25, 1.15); m.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = .25; a = grid_ob('aba', P, m, np.stack([u, v], -1)); a.parent = r; g = a.modifiers.new('s', 'SOLIDIFY'); g.thickness = .09; g.offset = 1; return P
def konec_chalmy(n, r, s, P=None, niz=3.7):   # свободный конец чалмы: от затылка через плечо на грудь
    import lyudi_telebe as LT; from mathutils.bvhtree import BVHTree
    b, M, o = TELO[n]; T = lambda k, p: M[LT.IX[k]][:3, :3] @ np.array(p, float) + M[LT.IX[k]][:3, 3]; V = [tuple(map(float, v)) for v in o['top']]; F = [tuple(int(i) for i in f) for f in o['topF'] if o['topA'][f, 3].max() < .5]
    if P is not None: a, c = P.shape[:2]; h = len(V); V += [tuple(map(float, v)) for v in P.reshape(-1, 3)]; i = np.arange(a * c).reshape(a, c) + h; F += [tuple(map(int, f)) for f in np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)]
    bt = BVHTree.FromPolygons(V, F); d = Vector((M[LT.IX['spine02']][:3, :3] @ np.array((0, 1., 0))).tolist()); L = [T('head', (s * .62, .35, 9.35)), T('head', (s * 1.02, .22, 8.7)), T('head', (s * 1.12, -.05, 7.9)), T('head', (s * 1.10, -.45, 7.2))]
    for z in np.linspace(5.9, niz, 7):
        q = bt.ray_cast(Vector(T('spine02', (s * (1.02 + .05 * math.sin(z * 2)), -7, z)).tolist()), d)[0]
        if q: L.append(np.array(q - d * .16))
    L = np.array(L); t = np.linspace(0, 1, len(L)); tt = np.linspace(0, 1, 50); C = np.stack([np.interp(tt, t, L[:, k]) for k in range(3)], -1); C = np.stack([np.convolve(np.pad(C[:, k], 4, 'edge'), np.ones(9) / 9, 'valid') for k in range(3)], -1); X = M[LT.IX['spine02']][:3, 0]; w = np.linspace(-1, 1, 9); W = np.interp(tt, [0, .3, .5, 1], [.10, .22, .34, .44]); D_ = np.array(d)
    G = C[:, None] + (w[None, :, None] * W[:, None, None]) * X - D_ * (.05 * np.sin(w * 7 + 1)[None, :, None] * np.ones((50, 1, 1))); m = next(m_ for c in D.objects for m_ in (c.data.materials if c.type == 'CURVE' else ()) if m_ and m_.name.startswith('wrap') and c.parent and c.parent.parent == r); q = setka('konec', G, m, None, False); q.parent = r; g = q.modifiers.new('s', 'SOLIDIFY'); g.thickness = .05
    for k in range(18): x = C[-1] + X * W[-1] * (k / 8.5 - 1); z = curve([tuple(x), tuple(x - D_ * .03 + [0, 0, -.14]), tuple(x - D_ * .02 + [0, 0, -.28])], .016, m, res=1); z.parent = r
def rehle(x, y, z, a, dr, rz, s=1.):   # рехле: две резные доски крест-накрест
    do = set(D.objects)
    for e in (1, -1):
        d2 = set(D.objects); box(-.15, -.009, -.25, .15, .009, .25, dr, .006); quad([(-.13, -.0105, -.22), (.13, -.0105, -.22), (.13, -.0105, .22), (-.13, -.0105, .22)], rz, ((0, 0), (.25, 0), (.25, .42), (0, .42))); quad([(.13, .0105, -.22), (-.13, .0105, -.22), (-.13, .0105, .22), (.13, .0105, .22)], rz, ((0, 0), (.25, 0), (.25, .42), (0, .42))); vmeste(d2, (0, 0, .20), (e * .62, 0, 0))
    return vmeste(do, (x, y, z), (0, 0, a), s)
def telebe():
    """бунт учеников медресе: вечер, двор с изразцовым айваном. Молодой вожак с раскрытой книгой поднял палец, за ним плечистый в абе и мальчишка с лепёшкой (дело в цене хлеба); напротив старый мюдеррис с посохом просит тишины. Справа худжры, у двери баррикада из сундука и скамьи"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (0, -4.05, 1.35), (0, 1.35, 1.03), 38.4, 4.75; w_ = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_telebe; sys.argv = w_; q = random.Random(4)
    zol = mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1); med = mat('latun', (222, 158, 74), .30, .95, .3, 40, .2); bir = mat('biryuza', (18, 112, 122), .16, 0, .25, 9, .3); oreh = derevo('oreh', (168, 92, 44), (74, 34, 17)); rz = rezba('rvor', (206, 126, 62), (70, 32, 18), .018)
    pl = imat('plitka', 'sirvan/plitka.png', .16, .2, 1.); iz = imat('izr', 'telebe/izrazec.png', .18, .25, 1.15); kl = imat('kladka', 'ashiq/kladka.png', .5, .5, 1.1); fr = imat('friz', 'baku/frieze.png', .2, .3, 1.1); dd = imat('dado', 'baku/dado.png', .18, .35, 1.1)
    Ys, Y, Yb, h = 1.50, 2.45, 3.95, .16; pol_ = kirpich('most', (196, 128, 82), (160, 98, 66), (100, 70, 50), 1, .5, .30, .22, 'XY', .9)
    quad([(-7, -5, -.004), (8, -5, -.004), (8, Ys, -.004), (-7, Ys, -.004)], pol_); quad([(-7, Ys, h), (8, Ys, h), (8, 9, h), (-7, 9, h)], pol_); quad([(-7, Ys, 0), (8, Ys, 0), (8, Ys, h - .03), (-7, Ys, h - .03)], fr, ((0, 0), (11.5, 0), (11.5, 1), (0, 1))); box(-7, Ys - .03, h - .035, 8, Ys + .10, h + .004, bir, .008)
    # айван
    do = set(D.objects); x0, w, zs, k = -2.42, 2.46, 1.30, .36; xm = x0 + w / 2; prolyot(Y, x0, w, zs, 3.0, iz, .02, pl, bir, .02, .02, k); svod(x0, w, Y, Yb, zs, k, pl, bir, zol, .9)
    for a in (x0 - .42, x0 + w + .03): quad([(a, Y - .05, 0), (a + .39, Y - .05, 0), (a + .39, Y - .05, 3.), (a, Y - .05, 3.)], pl, ((0, 0), (.5, 0), (.5, 3.85), (0, 3.85))); [box(x - .02, Y - .09, 0, x + .02, Y + .02, 3., bir, .01) for x in (a, a + .39)]; [curve([(x, Y - .094, 0), (x, Y - .094, 3.)], .005, zol) for x in (a, a + .39)]
    quad([(x0 - .1, Yb, 0), (x0 + w + .1, Yb, 0), (x0 + w + .1, Yb, 3), (x0 - .1, Yb, 3)], imat('rosp', 'sirvan/rospis.png', .8, .15, 1.0), ((0, 0), (3.4, 0), (3.4, 3.85), (0, 3.85))); quad([(x0, Yb - .01, 0), (x0 + w, Yb - .01, 0), (x0 + w, Yb - .01, .30), (x0, Yb - .01, .30)], dd, ((0, 0), (1.5, 0), (1.5, 1), (0, 1)))
    vt = vitrazh('vitr', 1.5); dw = .96; A = [(xm - dw / 2 * math.cos(t), 1.36 + .42 * math.sin(t) ** .8) for t in np.linspace(0, math.pi, 41)]; ob('lun', [(p, Yb - .03, z) for p, z in A], [tuple(range(41))], vt, [((p - xm) * .5 + .3, z * .5) for p, z in A]); curve([(xm - dw / 2, Yb - .04, 0)] + [(p, Yb - .04, z) for p, z in A] + [(xm + dw / 2, Yb - .04, 0)], .032, bir); box(xm - dw / 2, Yb - .07, 1.33, xm + dw / 2, Yb, 1.39, oreh, .006)
    for s in (0, 1): a = xm - dw / 2 + s * dw / 2; quad([(a + .01, Yb - .035, 0), (a + dw / 2 - .01, Yb - .035, 0), (a + dw / 2 - .01, Yb - .035, 1.33), (a + .01, Yb - .035, 1.33)], rz, ((0, 0), (.24, 0), (.24, .55), (0, .55))); [sph(a + dw / 2 * (i + .5) / 4, Yb - .05, z, .018, zol, .8) for z in (.35, .95) for i in range(4)]; ring(xm + (.07 if s else -.07), Yb - .06, .66, .045, .008, zol, (math.pi / 2, 0, 0))
    for i, x in enumerate((xm - .86, xm + .86)): quad([(x - .27, Yb - .02, .36), (x + .27, Yb - .02, .36), (x + .27, Yb - .02, 1.33), (x - .27, Yb - .02, 1.33)], imat('pan%d' % i, 'baku/' + ('panel.png', 'panel2.png')[i], .45, .25, 1.1)); curve([(x - .28, Yb - .03, .35), (x + .28, Yb - .03, .35), (x + .28, Yb - .03, 1.34), (x - .28, Yb - .03, 1.34)], .014, bir, True).data.splines[0].type = 'POLY'
    svetilnik(-.44, 2.9, 1.42, .085, med, zol, 2.4, 9); svetilnik(-1.60, 2.9, 1.50, .085, med, zol, 2.4, 9); vmeste(do, (0, 0, h))
    # худжры справа: резные двери в арках, пояс с цветами, купол мечети в закатном небе
    do = set(D.objects); X1, cw, cs, tp = .76, .92, .36, 1.74
    for i in range(5):
        a = X1 + i * (cw + cs); prolyot(Y + .12, a, cw, .92, tp, kl, .34, pl, bir, cs if i == 0 else 0, cs, .36); quad([(a, Y + .44, 0), (a + cw, Y + .44, 0), (a + cw, Y + .44, 1.0), (a, Y + .44, 1.0)], rz, ((0, 0), (.46, 0), (.46, .48), (0, .48))); quad([(a, Y + .45, 1.0), (a + cw, Y + .45, 1.0), (a + cw, Y + .45, 1.5), (a, Y + .45, 1.5)], vt, ((0, 0), (.45, 0), (.45, .25), (0, .25))); box(a, Y + .40, .97, a + cw, Y + .46, 1.02, oreh, .005); [sph(a + cw * (j + .5) / 7, Y + .43, z, .017, zol, .8) for z in (.25, .75) for j in range(7)]
    quad([(X1 - cs, Y + .09, tp), (8, Y + .09, tp), (8, Y + .09, tp + .16), (X1 - cs, Y + .09, tp + .16)], fr, ((0, 0), (6, 0), (6, 1), (0, 1))); [box(X1 - cs, Y + .04, z, 8, Y + .5, z + .035, bir, .008) for z in (tp - .03, tp + .16)]; vmeste(do, (0, 0, h))
    lathe([(1.0, 0), (1.0, .62), (1.04, .64), (1.04, .70), (1.0, .72), (1.10, .95), (1.06, 1.25), (.86, 1.62), (.52, 1.94), (.16, 2.16), (0, 2.24)], 2.1, 9.5, 1.15, bir, 1.0, 96); rod((2.1, 9.5, 3.35), (2.1, 9.5, 3.8), .025, zol); [curve([(2.1 + r_ * math.cos(a), 9.5 + r_ * math.sin(a), 1.15 + z_) for r_, z_ in ((1.02, .74), (1.11, .95), (1.07, 1.25), (.87, 1.62), (.53, 1.95), (.16, 2.17))], .022, zol) for a in np.arange(math.pi, 2 * math.pi, .33)]
    lathe([(.20, 0), (.19, 2.6), (.26, 2.66), (.26, 2.78), (.17, 2.8), (.16, 3.1), (.2, 3.14), (.12, 3.36), (0, 3.55)], .62, 9., .6, kl, 1., 48)
    # ковёр урока, рехле, книги, медь, надломленная лепёшка
    kover(-1.02, .62, 0, 3.0, 1.62, imat('kv1', 'carpet1.png', .95, .5, 1.25), 0, 0, .003)
    # люди
    TK = dict(natiq=('alaca_g', 1.0), corekci=('alaca_q', 1.0), guclu=('parcha_y', .9), muderris=('parcha_s', .9)); GL = dict(natiq=(6, 16), corekci=(1, 14), guclu=(0, 16), muderris=(3, -5))
    for n, x, y, z, a in MESTA:
        L_MUG[n] = r = chelovek(n, x, y, z + (.010 if z == 0 else .004), a, *GL[n]); uzor(n, '../telebe/' + TK[n][0] + '.png', TK[n][1]); bpy.context.view_layer.update(); P = nadet_abu(n, r, dict(guclu='aba_g.png', muderris='aba_m.png')[n]) if n in ('guclu', 'muderris') else None
        if n != 'guclu': konec_chalmy(n, r, 1 if n == 'muderris' else -1, P, 3.4 if n == 'muderris' else 4.2)
        tufli_(r, dict(natiq=(150, 60, 34), corekci=(112, 62, 34), guclu=(84, 40, 24), muderris=(176, 128, 62))[n], zol)
    for n, r in L_MUG.items():   # чистовая должна уместиться в 5 ГБ: лишние деления сетки там, где их не видно
        for c_ in r.children_recursive:
            for g in c_.modifiers:
                if g.type == 'SUBSURF' and c_.name.startswith(('hand', 'robe', 'skirt', 'top')): g.levels = g.render_levels = 1 if c_.name.startswith(('hand', 'robe')) else 0
            if c_.type == 'CURVE' and c_.name.startswith('sash'): c_.data.resolution_u = 4; c_.data.bevel_resolution = 3
    bpy.context.view_layer.update(); H_ = lambda n, L: na_ruke(L_MUG[n], TELO[n][0], TELO[n][1], L)
    f = H_('natiq', 'L'); p = (f('finger3-1') + f('wrist') * .2 + f('finger3-2')) / 2.2; do = set(D.objects); openbook(0, 0, 0, 0, 'telebe/kniga.png', .52, kozha('per', (150, 34, 32), (80, 16, 18), .36)); vmeste(do, p + Vector((-.005, -.005, .058)), (.50, .16, .50)); print('КНИГА', p)
    f = H_('corekci', 'R'); p = (f('finger3-1') + f('finger3-3') + f('finger1-3')) / 3; do = set(D.objects); corek(0, 0, 0, .135, 3); vmeste(do, p + Vector((.0, -.035, .055)), (1.30, .12, .12)); print('ХЛЕБ', p)
    f = H_('muderris', 'L'); p = (f('finger3-1') + f('finger3-2') + f('finger3-3')) / 3; niz = Vector((p.x + .02, p.y - .05, .014)); d = (p - niz).normalized(); v = niz + d * 1.17; rod(tuple(niz), tuple(v), .0135, oreh, .0150); sph(*v, .034, oreh, .9); [sph(*(niz + d * t), .0185, zol, .6) for t in (.05, 1.11, .90)]; print('ПОСОХ', p)
    rt = rezba('rtax', (214, 136, 66), (70, 30, 18), .010); rehle(-.70, .74, .012, .30, oreh, rt, .95); kniga_(-.66, .30, .014, .5, .20, .28, .045, (28, 86, 78), zol); kniga_(-.64, .31, .060, .1, .17, .24, .035, (150, 36, 34), zol)
    lathe([(0, 0), (.062, 0), (.066, .010), (.040, .030), (.034, .045), (.072, .085), (.098, .140), (.092, .195), (.052, .245), (.028, .285), (.024, .340), (.034, .352), (.026, .362), (.030, .392), (.040, .405), (.034, .404), (.022, .380)], .30, 1.28, 0, cop, 1.15, 72); curve([(.386, 1.24, .15), (.44, 1.21, .20), (.46, 1.20, .30), (.49, 1.18, .36), (.52, 1.17, .375)], .012, cop, taper=lambda t: 1.5 - .8 * t); curve([(.27, 1.29, .43), (.215, 1.31, .42), (.19, 1.32, .32), (.215, 1.31, .22)], .008, cop)
    # баррикада у двери: сундук, на нём скамья и ещё рехле; розы в кадке
    do = set(D.objects); box(-.36, -.20, 0, .36, .20, .38, oreh, .01); quad([(-.33, -.205, .04), (.33, -.205, .04), (.33, -.205, .34), (-.33, -.205, .34)], rt, ((0, 0), (.6, 0), (.6, .28), (0, .28))); [box(x - .02, -.21, 0, x + .02, .21, .385, med, .004) for x in (-.30, .30)]; d2 = set(D.objects); box(-.45, -.13, .26, .45, .13, .30, oreh, .006); [box(x - .02, -.12, 0, x + .02, .12, .26, oreh, .004) for x in (-.38, .38)]; vmeste(d2, (.02, 0, .39), (0, .10, .08)); rehle(-.18, .0, .73, .5, oreh, rt, .7); vmeste(do, (1.24, 2.22, h), (0, 0, -.08))
    lathe([(0, 0), (.16, 0), (.20, .05), (.24, .26), (.27, .30), (.25, .32), (.22, .27), (0, .25)], .60, 1.95, h, cer, .8, 64); kust([(.60, 1.95, h + .20, .52)], cols=((70, 112, 46), (96, 134, 58), (54, 88, 40))); rz_ = mat('roza', (206, 34, 52), .6, 0, .3, 40, .3, None, .1)
    for i in range(16): a_, b_, c_ = q.uniform(0, 6.28), q.uniform(.06, .24), q.uniform(.34, .74); [sph(.60 + b_ * math.cos(a_) + q.gauss(0, .009), 1.9 + b_ * .7 * math.sin(a_) + q.gauss(0, .009), h + c_ + q.gauss(0, .008), .017, rz_, .8) for _ in range(6)]
    # низкое солнце слева спереди, тёплый свет в айване, кромка сзади
    solnce((.62, .70, -.36), 5.2, (1, .68, .38), .02); prozhektor((-2.2, -3.4, 2.5), (-1.0, .8, 1.1), 420, .66, (1, .80, .58), .35, .7); prozhektor((1.5, -2.9, 2.1), (-.7, .9, 1.1), 260, .6, (1, .76, .54), .4, .7); myagko(xm, 3.1, 1.9, 42, .35, (1, .68, .38)); prozhektor((.7, 3.0, 2.3), (-.5, .9, 1.4), 90, .6, (1, .62, .36), .15, .7); myagko(-1.0, -1.0, .8, 7, .4, (1, .78, .56))
    nebo(((0, (255, 198, 140)), (.2, (232, 168, 150)), (.5, (134, 134, 186)), (1, (86, 104, 168))), (255, 214, 180), .55); return dict(exp=.34, f=7, ten=.78, verh=.05)
