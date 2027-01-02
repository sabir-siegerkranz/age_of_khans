# Прошение купцов заново (ev-armenians): товар на виду — ковры и шёлк, верблюд крупно и вполоборота, колокол маленький, в арках лавки.
def shelk_mat(n, c, gl=.38):   # гладкий шёлк: блеск по сгибам
    m = mat(n, c, gl, 0, .12, 160, .10); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Sheen Weight'].default_value = .2; b.inputs['Sheen Tint'].default_value = (1, .9, .75, 1); b.inputs['Anisotropic'].default_value = .5; return m
def shtuka(x, y, z, w, d, h, a, m, seed=0, sl=5):   # штука шёлка: сложена в несколько раз, по бокам видны слои
    n, k = 26, 72; ca, sa = math.cos(a), math.sin(a); V = []; uv = []; sg = lambda v, p: math.copysign(abs(v) ** p, v)
    for i in range(n + 1):
        u = (i / n - .5) * w
        for j in range(k):
            t = 2 * math.pi * j / k; cx = sg(math.cos(t), .30) * d / 2; cz = sg(math.sin(t), .45) * h / 2; rip = .0045 * math.sin(cz / h * 2 * math.pi * sl) * abs(math.cos(t)) ** 2; cx += math.copysign(rip, cx) + .004 * math.sin(u * 9 + seed) * math.cos(t)
            V.append((x + u * ca - cx * sa, y + u * sa + cx * ca, z + h / 2 + cz + .003 * math.sin(u * 13 + seed) * max(0, math.sin(t)))); uv.append((i / n * w / .45, j / k * 2))
    F = [(i * k + j, (i + 1) * k + j, (i + 1) * k + (j + 1) % k, i * k + (j + 1) % k) for i in range(n) for j in range(k)] + [tuple(range(k))[::-1], tuple(range(n * k, n * k + k))]; return ob('shtuka', V, F, m, uv, True)
def visit(x0, w, y, z1, h, m, fol=5, seed=0, uv=(1., 1.), gl=.035):   # ткань перекинута через жердь и висит складками
    return tkan_(lambda u, v: (x0 + u * w * (1 - .10 * v * math.sin(seed)) + .012 * math.sin(v * 5 + seed), y - gl * math.sin(u * fol * 2 * math.pi + seed) * (.25 + .75 * v) - .02 * v, z1 - v * h + .010 * math.sin(u * 17 + seed) * (v > .97)), 90, 60, m, uv, .004)
def slit(O):   # сотни нитей бахромы и швов — одной вещью: каждая отдельная вещь стоит памяти при расчёте
    O = [o for o in O if o.type == 'CURVE' and o.parent is None and not o.name.startswith('pasma')]
    if len(O) < 2: return
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in O]; bpy.context.view_layer.objects.active = O[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join()
def rulon(x, y, z, L, r, a, m, seed=0):   # ковёр скатан целиком и лежит
    do = set(D.objects); raskatan(0, 0, L, .03, r, 0, m, 4.6, seed); slit(set(D.objects) - do)
    E = D.objects.new('rul', None); sc.collection.objects.link(E)
    for o in set(D.objects) - do - {E}:
        if o.parent is None: o.parent = E
    E.location = (x, y, z); E.rotation_euler = (0, 0, a)
def armenians():
    """прошение купцов: утро во дворе караван-сарая. Купцы разложили товар на ковре: тюк с пломбой, штуки шёлка, пасмы, скатанные ковры и маленький колокол; за ними верблюд под вьюком, в арках висят ковры и шёлк"""
    _bz = os.environ.get('KUP_BEZ', ''); g = globals(); nol = lambda *a, **k: None   # замер памяти: KUP_BEZ=буквы убирает части
    if 'r' in _bz: g['raskatan'] = nol
    if 'p' in _bz: g['pasma'] = nol
    if 'k' in _bz: g['kover'] = nol
    if 'i' in _bz: g['imat'] = lambda n, f, r=.9, bump=.3, mul=1: mat(n, (150, 60, 40), r)
    global CAM, TGT, LN, FOC; DY = .25; starye(_arm, ('stol', 'pillow', 'sheet', 'surguc', 'lamp', 'kolokol'), .016, -.30, DY); CAM, TGT, LN, FOC = (.50, -2.60, .95), (.40, .65, .80), 32, 3.6
    wall = kirpich('ks', (196, 160, 118), (166, 128, 90), (180, 158, 128), 1, .5, .42, .17); bir = mat('biryuza', (20, 118, 126), .16, 0, .25, 9, .3); bz = mat('bronza2', (186, 124, 52), .28, 1, .5, 30, .35); kam = mat('plita', (176, 156, 128), .9, 0, .9, 5, .28)
    quad([(-9, -4, 0), (11, -4, 0), (11, 9, 0), (-9, 9, 0)], kirpich('dv', (178, 146, 110), (150, 120, 90), (108, 88, 68), 1, .5, .46, .34, 'XY', .9))
    # товар на ковре
    kover(-.50, .50 + DY, 0, 2.9, 1.80, imat('kv_pol', 'baku/carpet1.png', .95, .5, 1.12), .05, 0, .004)
    sh = [shelk_mat('sh%d' % i, c) for i, c in enumerate(((206, 138, 26), (150, 22, 34), (22, 96, 110), (226, 206, 160), (110, 30, 78), (60, 110, 50)))]; sht = imat('sh_buta', 'tal/shelk.png', .50, .10, 1.0); b = sht.node_tree.nodes['Principled BSDF']; b.inputs['Sheen Weight'].default_value = .3
    sx, sy = .04, .66 + DY; z = .016
    for i, (m, w, d, h, a) in enumerate(((sh[2], .56, .36, .060, .10), (sh[0], .54, .35, .058, .04), (sh[4], .55, .34, .056, .16), (sh[3], .52, .34, .055, .08), (sht, .54, .35, .060, .12))): shtuka(sx + .012 * math.sin(i * 2.1), sy + .010 * math.cos(i * 1.7), z, w, d, h, a, m, i); z += h - .004
    zt = z + .004; st = lambda a, b, t: max(0., min(1., (t - a) / (b - a))) ** 2 * (3 - 2 * max(0., min(1., (t - a) / (b - a))))   # верхняя штука развёрнута к зрителю
    tkan_(lambda u, v: (sx + (u - .5) * (.48 + .10 * v) + .06 * math.sin(v * 3.6) * v + .16 * v, sy + .12 - v * .98, .022 + (zt - .016) * (1 - st(.14, .40, v)) + .020 * (1 + math.sin(u * 19 + v * 4 + 1.5 * math.sin(v * 9))) * st(.22, .50, v) * (1 - .45 * v) + .03 * math.exp(-((v - .27) / .07) ** 2)), 90, 120, sh[1], (1., 1.), .004)
    shtuka(sx + .50, sy + .34, .016, .50, .32, .062, -.22, sh[0], 7); shtuka(sx + .51, sy + .33, .074, .48, .31, .058, -.12, sh[5], 8); shtuka(sx + .50, sy + .34, .128, .47, .30, .056, -.30, sh[1], 9)
    for i, (x, y, k, zz) in enumerate(((.52, -.08, .5, .016), (.72, .05, -.2, .016), (.62, -.02, .9, .088), (-1.55, .06, -.4, .016), (-1.40, -.10, .3, .016))): pasma(x, y + DY, zz, k, silk_((3, 5, 4, 1, 2)[i]), 10 + i)
    kolokol(-.17, .24 + DY, .018, (-.08, .05, 1), bz, .50)   # колокол — малый, с ладонь выше локтя
    cv = [imat('kv%d' % i, f, .95, .5, 1.1) for i, f in enumerate(('baku/gel1.png', 'baku/gel2.png', 'tal/kover.png', 'tal/kover2.png'))]
    raskatan(.42, 2.05 + DY, 1.30, .62, .115, .14, cv[0]); rulon(-.95, 1.42 + DY, 0, 1.30, .115, .06, cv[1], 3); rulon(-.90, 1.68 + DY, 0, 1.25, .11, .10, cv[2], 5); rulon(1.30, 1.45 + DY, 0, 1.20, .105, 1.05, cv[3], 7)
    # аркада: бирюзовый кант, изразцовый пояс, в каждой арке своё
    X0, Y, w, stp, zs, kk = -5.85, 5.0, 1.75, .62, 1.25, .62; arkada(Y, X0, 6, w, stp, zs, 3.9, wall, 1.5, mat('tenk', (120, 88, 62), .95, 0, .5, 6, .25), bir, kk); A = [X0 + i * (w + stp) for i in range(6)]
    quad([(-9, Y - .012, 2.52), (11, Y - .012, 2.52), (11, Y - .012, 2.84), (-9, Y - .012, 2.84)], imat('friz', 'baku/frieze.png', .25, .3, 1.1), ((0, 0), (6.5, 0), (6.5, 1), (0, 1))); [box(-9, Y - .05, z_, 11, Y, z_ + .04, kam, .008) for z_ in (2.47, 2.85)]
    zh = derevo('zherd', (120, 72, 40), (60, 34, 18)); yh = Y + .30
    for i in (0, 1, 2): rod((A[i] - .05, yh, 2.06), (A[i] + w + .05, yh, 2.06), .028, zh)
    tkan_(lambda u, v: (A[1] + .10 + u * 1.55, yh - .03 - .012 * math.sin(u * 7) * v, 2.09 - v * 1.86), 40, 40, cv[2], (1., 1.), .012); tkan_(lambda u, v: (A[0] + .30 + u * 1.40, yh - .03 - .012 * math.sin(u * 6 + 1) * v, 2.09 - v * 1.80), 40, 40, cv[3], (1., 1.), .012)   # ковры на жерди
    for i, (m, x_, w_, h_, f_) in enumerate(((sh[0], .06, .50, 1.72, 4), (sht, .50, .62, 1.50, 5), (sh[2], 1.08, .30, 1.78, 3), (sh[1], 1.32, .38, 1.36, 3))): visit(A[2] + x_, w_, yh - .03, 2.10, h_, m, f_, i * 1.7, (1., 1.6) if m is sht else (1., 1.))
    rz = rezba('rdver', (176, 104, 50), (58, 28, 15), .018); yd = Y + .55; quad([(A[3], yd, 0), (A[3] + w, yd, 0), (A[3] + w, yd, 2.45), (A[3], yd, 2.45)], rz, ((0, 0), (1.09, 0), (1.09, 1.05), (0, 1.05))); box(A[3] + w / 2 - .03, yd - .03, 0, A[3] + w / 2 + .03, yd, 2.4, zh, .006)   # резная дверь лавки
    for z_ in (.45, 1.15, 1.80): box(A[3], yd - .025, z_ - .03, A[3] + w, yd - .005, z_ + .03, bz, .005); [sph(A[3] + w * (j + .5) / 10, yd - .03, z_, .020, bz, .8) for j in range(10)]
    pn = imat('pnv', 'baku/panel.png', .5, .25, 1.); [quad([(A[i] + .12, Y + .40, .12), (A[i] + w - .12, Y + .40, .12), (A[i] + w - .12, Y + .40, 2.25), (A[i] + .12, Y + .40, 2.25)], pn) for i in (4, 5)]
    for i, (x, y, z_, L_, c) in enumerate(((A[3] + .55, 4.55, 0, .98, (170, 140, 98)), (A[3] + 1.30, 4.70, 0, .90, (150, 120, 84)), (A[3] + .85, 4.62, .40, .84, (182, 152, 110)))): vyuk(x, y, z_, L_, .60, (.50, .47, .40)[i], (.06, -.10, .16)[i], holst_mat('tk%d' % i, c, 74, 84, .8, .012), 0., 11 + 4 * i, rv=.015, skl=1.9)
    [myagko(A[i] + w / 2, Y + .75, 1.7, e, .2, (1, .62, .32)) for i, e in ((0, 14), (1, 14), (2, 18), (3, 22))]
    # верблюд идёт к зрителю вполоборота
    if not _L: sys.path.insert(0, H0 + '../lyudi/'); cw = os.getcwd(); import lib; os.chdir(cw); _L.append(lib)
    L = _L[0]; O, a, b = L.camel(3, 1, 0, 2, 0.); do = list(O) if isinstance(O, (list, tuple)) else [O]; do = verblyud(do, a); L.group(do, -1.35, 3.45, .98, 0, .097)
    slit(list(D.objects)); soloma(150, -1.8, 2.4, 1.9, 4.2); nebo(((0, (236, 208, 186)), (.15, (206, 206, 216)), (1, (110, 150, 200))), (250, 236, 224), .7); solnce((.74, .58, -.40), 6.2, (1, .78, .52), .015); return dict(exp=.1, f=5.6, ten=.90)
