"""Состязание ашугов: двор караван-сарая на закате, два ашуга с сазами, слушатели на ковровом помосте, на подушке награда. Читает pole.py (имя ashiq) после mugam.py и dervish.py; ashiq_proba — позы без ткани.
Узоры рисует tex_ashiq.py, людей считает lyudi/dvor/lyudi_ashiq.py."""
def saz_(deka, d1, d2, grif, st, zol):   # саз: грушевидный корпус из клёпок двух пород, дека с розеткой, длинный гриф с навязными ладами, девять колков. Ось грифа +X, лицо +Z, метры. -> (корпус, где вяжут ленты)
    from scipy.interpolate import PchipInterpolator as PI
    pr = np.array([(0, .0), (.02, .040), (.06, .078), (.13, .108), (.20, .116), (.27, .103), (.34, .076), (.40, .047), (.455, .023)]); s = np.linspace(0, 1, 90) ** 1.5 * .455; w = PI(pr[:, 0], pr[:, 1])(s); w[0] = .0006; xs = s - .215; n = 11; dp = w * (1.02 - .25 * (s / .455) ** 2)
    for i in range(n): t = np.linspace(math.pi * i / n, math.pi * (i + 1) / n, 7); b = 1 + .018 * np.sin(np.linspace(0, math.pi, 7)); setka('klepka', np.stack([np.repeat(xs[:, None], 7, 1), w[:, None] * np.cos(t) * b, -dp[:, None] * np.sin(t) * b], -1), (d1, d2)[i % 2], None, False)
    k = np.linspace(-1, 1, 24); setka('deka', np.stack([np.repeat(xs[:, None], 24, 1), w[:, None] * k, .0065 * (1 - k ** 2) * np.minimum(1, w / .08)[:, None]], -1), deka, None, False)
    for e in (1, -1):
        curve([(x, e * v * .992, .0012) for x, v in zip(xs[1::3], w[1::3])], .0026, grif); curve([(x, e * v * .90, .0034) for x, v in zip(xs[14:-12:3], w[14:-12:3])], .0011, perl())
        for x, v in zip(xs[16:-14:5], w[16:-14:5]): o = box(-.0045, -.0045, -.0006, .0045, .0045, .0006, perl()); o.location = (x, e * v * .945, .0034); o.rotation_euler = (0, 0, .785)
    for k_ in range(8): a = k_ * math.pi / 4; sph(.045 + .019 * math.cos(a), .019 * math.sin(a), .0062, .0042, grif, .2); sph(.045 + .030 * math.cos(a), .030 * math.sin(a), .0055, .0026, perl(), .3)
    sph(.045, 0, .0066, .0055, grif, .2); ring(.045, 0, .0058, .038, .0012, grif)
    box(.205, -.0165, -.026, .755, .0165, .0105, grif, .006); [box(.225, e * .0150 - .0009, .0098, .750, e * .0150 + .0009, .0115, perl()) for e in (1, -1)]; box(.20, -.021, -.020, .232, .021, .004, d1, .006)
    for i in range(17): x = .750 - .78 * (1 - 2 ** (-(i + 1) / 16)); [ring(x + d, 0, -.007, .0192, .0011, mat('ladi', (232, 214, 170), .5), (0, math.pi / 2, 0), 1.0) for d in (0, .0026)] if x > .24 else None
    for x in (.33, .43, .53, .63): o = box(-.005, -.005, -.0005, .005, .005, .0010, perl()); o.location = (x, 0, .0108); o.rotation_euler = (0, 0, .785)
    box(.750, -.019, -.030, .758, .019, .0150, perl(), .001); box(.755, -.0215, -.034, .935, .0215, .0025, d1, .007); lathe([(0, 0), (.020, .002), (.025, .012), (.013, .024), (.016, .034), (.007, .046), (0, .050)], .933, 0, -.016, grif).rotation_euler = (0, math.pi / 2, 0)
    for i in range(5): x = .778 + i * .032; rod((x, 0, .002), (x, 0, .034), .0036, grif, .0046); sph(x, 0, .041, .0094, d1 if i % 2 else perl(), .8)
    for i in range(4): x = .792 + i * .034; rod((x, .020, -.016), (x, .050, -.016), .0036, grif, .0046); sph(x, .057, -.016, .0094, perl() if i % 2 else d1, .8)
    box(-.118, -.030, .005, -.112, .030, .0165, grif, .0012); box(-.214, -.012, -.004, -.198, .012, .006, grif, .002)
    for i in range(7): y = (i - 3) * .0046 + (.0016 if i % 2 else 0); curve([(-.206, y * .6, .005), (-.115, y * 1.5, .0172), (.30, y * 1.2, .0150), (.755, y, .0148)], .00060, zol if i % 3 else st).data.splines[0].type = 'POLY'; rod((.757, y, .0140), (.778 + (i % 5) * .032, 0, .006), .0005, st)
    return Vector((.765, 0, -.012))
def saz_v_ruki(n, r, kak, do):
    import lyudi_mugam as LM
    b, M, o = TELO[n]; c, a, f = LM.MESTO[kak]; G = Matrix(M[LM.IX['spine02']].tolist()); a, f = Vector(a.tolist()), Vector(f.tolist()); R = _osi(a, f.cross(a), f); E = vmeste(do, (0, 0, 0)); E.parent = r; E.matrix_basis = G @ Matrix.Translation(Vector(c)) @ R @ Matrix.Scale(10, 4); bpy.context.view_layer.update(); return E
def lenty(E, p, cveta, L=.40, seed=1, nz=Vector((.2, -1, 0))):   # шёлковые ленты на шейке саза: петля, узел, концы свободно вниз, каждый своей волной
    q = random.Random(seed); p = E.matrix_world @ p; X = (E.matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized(); nz = nz.normalized(); sd = nz.cross(Vector((0, 0, 1))).normalized()
    for i in range(3): rod(tuple(p + X * (.004 + i * .009 - .010)), tuple(p + X * (.012 + i * .009 - .010)), .0285, cveta[i % len(cveta)])
    k = p + nz * .030; sph(*k, .012, cveta[0], .9)
    for i, c in enumerate(cveta + cveta[:2]):
        l = L * q.uniform(.62, 1.); x0 = (i - len(cveta) / 2 - .5) * .013; f = q.uniform(0, 6); A = q.uniform(.008, .020); P = []
        for j in range(26): t = j / 25; P.append(k + sd * (x0 * (1 + 3.2 * t) + A * math.sin(f + t * 7) * t) + nz * (.012 * math.sin(f * 2 + t * 9) * (.3 + t) + .018 * math.sin(math.pi * min(1, t * 3))) + Vector((0, 0, .020 * math.sin(math.pi * min(1, t * 4)) - l * t)))
        polosa(P, sd + nz * .35 * math.sin(f), .019, .0008, c, .0002)
def sazy(L_):
    deka = derevo('deka', (214, 142, 66), (158, 90, 38), .46, .15); tut = derevo('tut', (176, 84, 36), (84, 34, 14), .26, .8); oreh = derevo('oreh_t', (92, 46, 24), (36, 17, 10), .26, .7); st = mat('stal_i', (214, 210, 200), .2, 1, 0, 1, 0); zol = D.materials['zol_i']; klen = derevo('klen', (222, 164, 96), (160, 98, 48), .22, .8); S = lambda n, c: mat(n, c, .42, 0, .15, 40, .1, None, .05); cv = [S('l_k', (196, 24, 34)), S('l_z', (236, 176, 52)), S('l_t', (24, 132, 116)), S('l_b', (244, 232, 206))]; R_ = {}
    for n, (d1, d2), c, sd in (('ozan', (tut, klen), cv, 3), ('usta', (oreh, tut), [cv[2], cv[1], cv[3]], 8)):
        if n in L_: do = set(D.objects); p = saz_(deka, d1, d2, oreh, st, zol); E = saz_v_ruki(n, L_[n], n, do); lenty(E, p, c, .27 if n == 'ozan' else .30, sd); R_[n] = E
    return R_
def tufli(r, c, zol):   # кожаные башмаки поверх стопы: гладкая форма без пальцев, носок чуть вверх, золотая строчка
    import bmesh; m = D.materials.get('tuf%d' % c[0]) or kozha('tuf%d' % c[0], c, tuple(int(v * .5) for v in c))
    for o in [c_ for c_ in r.children if c_.name.startswith('boot')]:
        M = o.matrix_local; P = np.array([tuple(M @ v.co) for v in o.data.vertices]); lo = float(r['floor'])
        for e in (1, -1):
            Q = P[(np.sign(P[:, 0]) == e)]
            if len(Q) < 20: continue
            z0 = Q[:, 2].min(); Q = Q[Q[:, 2] < z0 + .95]; b = bmesh.new(); [b.verts.new(tuple(p)) for p in Q]; h = bmesh.ops.convex_hull(b, input=b.verts); bmesh.ops.delete(b, geom=[v for v in b.verts if not v.link_faces], context='VERTS'); me = D.meshes.new('tuf'); b.to_mesh(me); b.free(); t = D.objects.new('tuf', me); sc.collection.objects.link(t); t.parent = r; me.materials.append(m)
            g = t.modifiers.new('r', 'REMESH'); g.mode = 'VOXEL'; g.voxel_size = .05; g.use_smooth_shade = True; g = t.modifiers.new('s', 'SMOOTH'); g.factor = .5; g.iterations = 8; g = t.modifiers.new('d', 'DISPLACE'); g.mid_level = 0; g.strength = .07
def ashiq_proba():
    global CAM, TGT, LN, FOC; a = float(os.environ.get('PA', 0)); CAM, TGT, LN, FOC = (5.2 * math.sin(a), -5.2 * math.cos(a), 1.2), (0, 0, .78), 62, 5.; w = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_ashiq as LA; import lyudi_mugam as LM; sys.argv = w; L_ = {}; sk = mat('telo', (200, 150, 120), .7); mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1)
    for n, yaw, x, z in (('ozan', .35, -.62, .02), ('usta', -.45, .55, -.35)):
        C = LM.spec(n); b = LM.Body(C['P']); M = LM.dvor.pose(b, C['leg'], hands=C['hands'], lean=C['lean'], nod=C['nod'], turn=C['turn'])[0]; bv = [b.F[j] for j in b.bf]; r = D.objects.new('r' + n, None); sc.collection.objects.link(r); V = b.skin(M, b.V, b.W); o = LM.mobj('t', V, bv); o.data.materials.append(sk); o.parent = r; r.scale = (.1,) * 3; lo = V[sorted({i for f in bv for i in f})][:, 2].min(); r.location = (x, 0, -lo * .1); r.rotation_euler = (0, 0, yaw); TELO[n] = (b, M, None); L_[n] = r
    bpy.context.view_layer.update(); sazy(L_); quad([(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], mat('p', (120, 110, 100), .9)); prozhektor((-2, -4, 4), (0, 0, .7), 900, .8, (1, 1, 1), .3); nebo(((0, (200, 200, 210)), (1, (180, 190, 210))), (190, 190, 200), .8); return dict(exp=0., f=16, ten=0, verh=0)
def pomost(xa, xb, ya, yb, zt, Lh, tex, rt, oreh, seed=5, bah=1):   # низкий помост: резной бок, ковёр с напуском спереди
    box(xa, ya, zt - .055, xb, yb, zt - .012, oreh, .008); quad([(xa + .03, ya + .012, .02), (xb - .03, ya + .012, .02), (xb - .03, ya + .012, zt - .05), (xa + .03, ya + .012, zt - .05)], rt, ((0, 0), ((xb - xa) * .8, 0), ((xb - xa) * .8, zt * .8), (0, zt * .8))); quad([(xb - .03, ya + .012, .02), (xb - .03, yb, .02), (xb - .03, yb, zt - .05), (xb - .03, ya + .012, zt - .05)], rt, ((0, 0), ((yb - ya) * .8, 0), ((yb - ya) * .8, zt * .8), (0, zt * .8)))
    for x in (xa + .04, xb - .04): lathe([(0, 0), (.030, 0), (.036, .03), (.022, .05), (.036, .10), (.036, max(.11, zt - .10)), (.026, zt - .05)], x, ya + .03, 0, oreh, 1, 32)
    nu, nv = 150, 70; u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); dl = yb - ya; s_ = v * (Lh + dl); yy = np.where(s_ < Lh, ya - .020 - .010 * np.sin(u * 23 * (xb - xa)) * (1 - s_ / Lh), ya - .020 + (s_ - Lh)); zz = np.where(s_ < Lh, zt - Lh + s_, zt + .004); K_ = setka('kover_t', np.stack([xa - .01 + u * (xb - xa + .02), yy, zz], -1), tex, None, False); l = np.zeros(len(K_.data.loops), int); K_.data.loops.foreach_get('vertex_index', l); (K_.data.uv_layers.active or K_.data.uv_layers.new()).data.foreach_set('uv', np.stack([v.ravel()[l], 1 - u.ravel()[l]], -1).ravel()); g = K_.modifiers.new('s', 'SOLIDIFY'); g.thickness = .010
    if bah: bh = mat('bahroma', (222, 204, 166), .95, 0, .3, 90, .2); q = random.Random(seed); [curve([(x, ya - .022, zt - Lh + .004), (x + q.gauss(0, .003), ya - .026, zt - Lh - .025), (x + q.gauss(0, .006), ya - .024, zt - Lh - .050)], .0024, bh, res=1) for x in np.linspace(xa, xb, int(150 * (xb - xa)))]
def ashiq():
    """состязание ашугов: закат во дворе караван-сарая. Слева поёт стоя ашуг в алом, напротив на ковровой скамье старый мастер в синем гладит бороду и ждёт строки; за ними слушатели на помосте, глазурованная кладка, ковры с галереи, солнце над крышами"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.0, -4.05, 1.30), (.0, 1.35, .80), 35.5, 4.5; w_ = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_ashiq; sys.argv = w_
    zol = mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1); med = mat('latun', (222, 158, 74), .30, .95, .3, 40, .2); ser = mat('srb', (222, 216, 204), .20, 1, .25, 50, .12); bir = mat('biryuza', (18, 112, 122), .16, 0, .25, 9, .3); oreh = derevo('oreh', (168, 92, 44), (74, 34, 17)); mat('kist_k', (176, 26, 34), .7, 0, 0, 1, .2); rt = rezba('rtax', (214, 136, 66), (70, 30, 18), .010); q = random.Random(9)
    quad([(-9, -5, -.004), (10, -5, -.004), (10, 9, -.004), (-9, 9, -.004)], kirpich('most', (196, 136, 92), (160, 104, 74), (100, 72, 52), 1, .5, .30, .22, 'XY', .9))
    # двор: глазурованная кладка, арки лавок, над ними голубой пояс; ковры перекинуты через парапет
    Y = 5.0; zv = 2.02; kl = imat('kladka', 'ashiq/kladka.png', .5, .5, 1.1); tem = mat('glub', (96, 44, 26), .9, 0, .4, 8, .2); w, st = 1.34, .72; x0 = -5.30; KV = ('sirvan/carpet2.png', 'carpet1.png', 'baku/gel2.png', 'carpet2.png', 'sirvan/carpet1.png')
    for i in range(6):
        a = x0 + i * (w + st); prolyot(Y, a, w, .98, zv, kl, .30, tem, bir, st if i == 0 else 0, st, .42); quad([(a - .6, Y + 1.1, 0), (a + w + .6, Y + 1.1, 0), (a + w + .6, Y + 1.1, 2), (a - .6, Y + 1.1, 2)], tem); myagko(a + w / 2, Y + .55, 1.25, 7, .10, (1, .58, .24))
        kover(a + w / 2, Y + 1.0, .25, w * .86, 1.25, imat('kvl%d' % i, KV[i % 5], .95, .4, 1.2), 0, 1, .012, 0, i)
        x = a + w + st / 2; kover(x, Y - .10, zv - 1.12, .52, 1.16, imat('kvp%d' % i, KV[(i + 2) % 5], .95, .4, 1.25), 0, 1, .012, 0, i + 7) if i != 1 else None
    fr = imat('friz', 'baku/frieze.png', .2, .3, 1.15); quad([(-7, Y - .06, zv), (8, Y - .06, zv), (8, Y - .06, zv + .15), (-7, Y - .06, zv + .15)], fr, ((0, 0), (11, 0), (11, 1), (0, 1))); box(-7, Y - .10, zv - .03, 8, Y + .3, zv, bir, .01); box(-7, Y - .10, zv + .15, 8, Y + .3, zv + .19, bir, .01)
    n_ = D.materials.new('zakat'); n_.use_nodes = True; t = n_.node_tree; im = t.nodes.new('ShaderNodeTexImage'); im.image = D.images.load(H0 + 'ashiq/nebo.png'); e = t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = .95; t.links.new(im.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], t.nodes['Material Output'].inputs[0]); im.extension = 'MIRROR'; yn = 12.; h = 3.6; zn = 1.76; xn = -6.9; a, b = -.4, 1.8; o = quad([(xn + a * 3 * h, yn, zn), (xn + b * 3 * h, yn, zn), (xn + b * 3 * h, yn, zn + h), (xn + a * 3 * h, yn, zn + h)], n_, ((a, 0), (b, 0), (b, 1), (a, 1))); o.visible_shadow = False
    # ковры во дворе
    kover(-.95, .25, 0, 3.3, 2.0, imat('kv1', 'carpet2.png', .95, .5, 1.3), 0, 0, .003); kover(2.5, .9, 0, 2.5, 1.45, imat('kv2', 'sirvan/carpet2.png', .95, .5, 1.1), 1.57, 0, .003, 0)
    # помост со слушателями
    zp = .30; pomost(-3.3, .02, 1.55, 2.75, zp, .24, imat('kv_p', 'baku/gel2.png', .95, .4, 1.25), rt, oreh, 6); [pillow(x, 2.56, zp + .17, .66, .30, .34, mat('mut%d' % i, t_, .75, 0, .3, 120, .25)) for i, (x, t_) in enumerate(((-2.75, (22, 104, 104)), (-1.92, (176, 28, 36)), (-.72, (206, 138, 42))))]
    H_K = dict(z=.33, k='papaq', n=20000)
    SL = (('bazaar', -1.14, 2.00, -.02, 4, -12, dict(coat='1f6b50', hat=dict(k='turban', c='e7b84e', top='8a2438', t=11, bulk=1.15)), ('../ashiq/parcha_z.png', .95)), ('bek', -.27, 1.98, -.42, 2, -8, dict(coat='d8c8a0', hat=dict(h=1.2, c='17110e', fl=.06, **H_K)), ('parcha_a.png', .9)))
    for n, x, y, a, vv, vb, pr, uz in SL:
        L_MUG[n] = chelovek(n, x, y, zp + .012, a, vv, vb, **pr)
        if uz: uzor(n, *uz)
    # ашуг поёт стоя
    n = 'ozan'; L_MUG[n] = chelovek(n, -1.66, .50, .010, .36, 9, 10); uzor(n, '../ashiq/parcha_q.png', 1.12)
    # старый мастер на скамье по его посадке
    n = 'usta'; dx, dy, da = -.56, .62, -.44; L_MUG[n] = r = chelovek(n, dx, dy, .010, da, 7, -6); b, M, o = TELO[n]; uzor(n, '../ashiq/parcha_m.png', 1.12); h_ = b.H('upperleg01.L'); f0 = float(r['floor']); zt = (float(h_[2]) - 4.30 - lyudi_ashiq.SID - f0) * .1 + .010; ye = (float(h_[1]) - 2.75) * .1; do = set(D.objects); pomost(-.44, .44, ye, ye + .62, zt, .20, imat('kv_s', 'ohota/chepr.png', .95, .4, 1.2), rt, oreh, 8); vmeste(do, (dx, dy, 0), (0, 0, da)); print('СКАМЬЯ', zt, ye)
    bpy.context.view_layer.update(); sazy(L_MUG)
    for n, c in (('ozan', (150, 84, 34)), ('usta', (120, 34, 24))): tufli(L_MUG[n], c, zol)
    # награда: на подушке сложенный парчовый халат, кошель и серебро; рядом медь и шербет
    px, py = -1.06, -.34; pillow(px, py, .065, .50, .38, .12, mat('bar_o', (222, 150, 46), .7, 0, .3, 120, .25)); [pillow(px - .05 + .006 * i, py + .02, .135 + .026 * i, .30 - .008 * i, .24, .040, imat('xal', 'ohota/parcha_r.png', .6, .2, 1.3), (0, 0, .25 + .03 * i)) for i in range(3)]
    koshel(px + .15, py - .05, .118, mat('zamsha', (36, 92, 84), .8, 0, .4, 60, .25), zol, .75); [coin(px + q.uniform(.10, .21), py + q.uniform(-.17, -.11), .118 + .004 * i, .017, ser, (), (q.uniform(-.2, .2), q.uniform(-.2, .2), 0)) for i in range(7)]
    tray(-.32, -.40, .012, .20, cop); [lathe(BOWL, -.32 + a, -.40 + b_, .034, cer if i else ser, .32, 48) for i, (a, b_) in enumerate(((-.08, -.05), (.08, -.06)))]; vinograd(-.31, -.33, .034, 1.1, mat('vin', (88, 26, 62), .18, 0, .1, 9, .3, None, .3))
    do = set(D.objects); lathe([(0, 0), (.062, 0), (.066, .010), (.040, .030), (.034, .045), (.072, .085), (.098, .140), (.092, .195), (.052, .245), (.028, .285), (.024, .340), (.034, .352), (.026, .362), (.030, .392), (.040, .405), (.034, .404), (.022, .380)], -1.98, -.05, .012, cop, 1.1, 72); curve([(-1.90, -.09, .15), (-1.84, -.12, .20), (-1.82, -.13, .29), (-1.79, -.145, .35), (-1.765, -.155, .36)], .0115, cop, taper=lambda t: 1.5 - .8 * t); curve([(-2.005, -.037, .42), (-2.06, -.01, .41), (-2.08, .0, .32), (-2.06, -.01, .22)], .0078, cop); vmeste(do, (.16, -.34, 0))
    # медные лампы на верёвке через двор, на помосте свечи
    vr = mat('ver', (120, 88, 56), .95); R_ = [(-3.4, 1.7, 2.45), (-2.15, 2.2, 2.05), (-.95, 2.7, 1.98), (.25, 3.2, 2.06), (1.5, 3.7, 2.28), (3.0, 4.2, 2.62), (5.6, 4.9, 3.25)]; curve(R_, .006, vr)
    for x, y, z in (R_[1], R_[3], R_[4]): svetilnik(x, y, z - .46, .085, med, zol, z, 6)
    shamdan(.16, 1.42, 0, .46, med, 1.1, 5); shamdan(-2.42, 1.30, 0, .50, med, 1.1, 6)
    # справа в тени: скатанные ковры и глиняный кувшин
    raskatan(2.0, 2.9, 1.3, .55, .15, .12, imat('rul', 'sirvan/carpet1.png', .95, .4, 1.2)); lathe([(0, 0), (.12, 0), (.20, .14), (.25, .34), (.22, .52), (.12, .64), (.09, .70), (.13, .75), (.11, .75), (.07, .68)], .72, 2.7, 0, bir, 1, 64)
    # низкое солнце из-за крыш даёт кромку, спереди тёплый свет двора
    solnce((-.50, -.72, -.58), 6.5, (1, .62, .30), .02); prozhektor((-2.4, -3.4, 2.7), (-1.0, .6, .95), 760, .66, (1, .78, .54), .35, .7); prozhektor((1.4, -2.9, 2.0), (-.75, .7, .9), 240, .6, (1, .72, .50), .4, .7); myagko(-1.0, 1.0, 2.9, 14, .5, (1, .70, .44)); prozhektor((-.5, .2, 3.4), (-1.0, 5., 1.0), 420, 1.3, (1, .72, .44), .6, .8)
    nebo(((0, (255, 198, 140)), (.2, (226, 168, 160)), (.5, (134, 134, 186)), (1, (86, 104, 168))), (255, 214, 180), .55); return dict(exp=.30, f=7, ten=.80, verh=.06)
