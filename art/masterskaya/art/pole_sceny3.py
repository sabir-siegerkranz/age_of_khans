"""Четыре картины взамен ковра (reviews/kartiny-dalshe.md): мугам, дервиш зимой, знание, охота. Исполняет pole.py после pole_sceny.py."""
def balyasa(x, y, h, m): lathe([(0, 0), (.040, 0), (.040, .05), (.022, .07), (.040, h * .30), (.030, h * .46), (.014, h * .55), (.026, h * .78), (.022, h * .88), (.040, h * .91), (.040, h), (0, h)], x, y, 0, m, 1, 16)
def dom_noch(x, y, w, d, z0, h, m, okna, q):   # глинобитный дом вдали: плоская крыша с парапетом, редкие тёплые окна
    box(x, y, z0, x + w, y + d, z0 + h, m, .03); p = .10
    for a in ((x, y, x + w, y + p), (x, y + d - p, x + w, y + d), (x, y, x + p, y + d), (x + w - p, y, x + w, y + d)): box(a[0], a[1], z0 + h, a[2], a[3], z0 + h + .22, m, .02)
    for i in range(int(w // .9)):
        if q.random() < .42: a = x + .45 + .9 * i; b = z0 + h * q.uniform(.45, .62); box(a - .11, y - .012, b - .18, a + .11, y + .02, b + .16, okna[q.randrange(2)])
def mugham():
    """вечер мугама: открытый айван над ночным городом, встаёт луна. Тар на валике, кяманча у перил, гавал; музыкантов ещё нет. В кадре ничего мусульманского: картина и для Сайят-Новы"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.42, -2.35, 1.05), (.36, .6, .70), 30, 3.05; q = random.Random(4); wd = [mat('pol%d' % i, c, .6, 0, .8, 6, .4) for i, c in enumerate(((92, 58, 36), (78, 48, 30), (104, 68, 42)))]; der = mat('reznoe', (112, 66, 36), .5, 0, .6, 14, .35)
    [box(-4 + .30 * i, -1.6, -.06, -4 + .30 * (i + 1) - .008, 2.42, -.001 - q.uniform(0, .003), wd[i % 3], .006) for i in range(30)]   # пол айвана
    quad([(-1.55, .02, .004), (1.15, .02, .004), (1.15, 1.72, .004), (-1.55, 1.72, .004)], imat('kover_m', 'baku/gel2.png', .95, .4, .9), ((0, 0), (0, 1), (1, 1), (1, 0)))
    for x in (-3.55, -1.42, 1.62, 3.9):   # гранёный столб: база, ствол, резной раструб
        o = lathe([(.15, 0), (.15, .14), (.095, .20), (.085, 1.50), (.10, 1.54), (.075, 1.60), (.17, 1.84), (.20, 1.94), (0, 1.94)], x, 2.24, 0, der, 1, 8); o.modifiers.clear(); [setattr(p, 'use_smooth', False) for p in o.data.polygons]
    box(-5, 2.10, 1.94, 6, 2.38, 2.14, der, .01); [box(-4.4 + .42 * i, 1.2, 2.14, -4.4 + .42 * i + .13, 2.72, 2.26, der, .01) for i in range(24)]
    box(-5, 2.18, .62, 6, 2.30, .68, der, .012); box(-5, 2.20, .05, 6, 2.28, .10, der, .01); [balyasa(-3.4 + .145 * i, 2.24, .62, der) for i in range(50) if min(abs(-3.4 + .145 * i - x) for x in (-3.55, -1.42, 1.62, 3.9)) > .12]
    # город внизу и холмы
    gl = [mat('glina%d' % i, c, .95, 0, .5, 2, .3) for i, c in enumerate(((150, 128, 104), (132, 112, 92), (166, 146, 120)))]; ok = [mat('okno%d' % i, c, 1, 0, 0, 1, 0, (c, e)) for i, (c, e) in enumerate((((255, 168, 74), 2.2), ((255, 140, 52), 1.2)))]
    quad([(-60, 5, -5.2), (60, 5, -5.2), (60, 70, -3.6), (-60, 70, -3.6)], gl[1])
    for r in range(7):
        y = 9 + 4.1 * r; x = -7 - 3.4 * r
        while x < 8 + 3.4 * r: w = q.uniform(2.0, 4.2); dom_noch(x, y + q.uniform(-.5, .5), w, q.uniform(2.0, 3.0), -5.2, 2.0 + .32 * r + q.uniform(0, 1.3), gl[q.randrange(3)], ok, q); x += w + q.uniform(.1, 1.2)
    gora(150, 17, 11, (52, 62, 92), (58, 74, 116), .55); gora(95, 7, 23, (38, 46, 70), (46, 58, 94), .40)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1.55, location=(-15.5, 88, 14.6)); o = bpy.context.object; o.data.materials.append(mat('luna', (255, 232, 190), 1, 0, 0, 1, 0, ((255, 232, 190), 2.6))); bpy.ops.object.shade_smooth()
    # вещи: валик, на нём шейка тара; кяманча стоит на шпиле, прислонена к перилам; гавал у валика
    val = mat('valik', (116, 24, 40), .8, 0, .5, 70, .25); cyl(.06, .88, .20, .20, 1.34, val); [ring(.06 + k * .60, .88, .20, .196, .012, och, (0, math.pi / 2, 0)) for k in (-1, 1)]
    def post(imya, f, loc, rot, s):
        do = set(D.objects); f(0, 0, 0, 0, s); E = [o for o in set(D.objects) - do if o.type == 'EMPTY'][0]; E.location = loc; E.rotation_euler = rot
    post('tar', tar_, (-.96, .34, .095), (0, -.235, .50), 1.10); post('km', kamanca, (-.86, 1.86, .315), (0, -1.22, math.pi / 2 + .10), 1.40)
    gx, gy = .40, .60; ring(gx, gy, .285, .265, .026, woodl, (1.24, 0, .12)); bpy.ops.mesh.primitive_cylinder_add(vertices=72, radius=.262, depth=.006, location=(gx, gy - .018, .290), rotation=(1.24, 0, .12)); bpy.context.object.data.materials.append(mat('kozha_g', (188, 148, 98), .7, 0, .3, 5, .15))
    curve([(-.62, .16, .020), (-.30, .12, .046), (.02, .14, .046), (.22, .20, .020)], .0095, woodl); curve([(-.60, .155, .014), (.20, .195, .014)], .0045, bone)   # смычок лежит перед таром
    chiraq(.86, .36, .006, 2.5, glina_mat('chir', (150, 88, 54), .1), 1.15); myagko(.80, .34, .26, 15, .05, (1, .56, .24)); myagko(-1.9, -.9, 1.7, 9, .6, (1, .66, .40))   # глиняный светильник и тёплый отсвет из комнаты за спиной
    solnce((.34, -.86, -.30), .85, (.56, .70, 1), .02); nebo(((0, (62, 78, 122)), (.10, (44, 60, 104)), (.3, (24, 36, 74)), (1, (10, 16, 40))), (74, 92, 138), .42, (.52, .76), .6); return dict(exp=.25, f=5.6, ten=.55, verh=.12)
# ---- дервиш: вещи и ворота из наброска pole_sceny.py, но зимний пасмурный день и снег
_d = open(H0 + 'pole_sceny.py').read(); _d = _d[_d.index('def dervish():'):]; _d = _d[:_d.index('\ndef ', 5)]; _d = _d[:_d.index("    nebo(")].replace('def dervish():', 'def dervish_veshi():'); _a = _d.index('curve([(-.57, 1.95, 1.76)'); _d = _d[:_a] + 'pass' + _d[_d.index('   # посох прислонён', _a):]; _b = "    for k in (0, m): curve([V[i * (m + 1) + k]"; assert _d.count(_b) == 1
_d = _d.replace(_b, """    def na(u, t, g=.004): i = min(n, max(0, (u + 1) / 2 * n)); j = t / math.pi * m; i0, j0 = min(n - 1, int(i)), min(m - 1, int(j)); p = [Vector(V[a * (m + 1) + b]) for a, b in ((i0, j0), (i0 + 1, j0), (i0, j0 + 1), (i0 + 1, j0 + 1))]; f, h = i - i0, j - j0; q_ = (p[0] * (1 - f) + p[1] * f) * (1 - h) + (p[2] * (1 - f) + p[3] * f) * h; c_ = Vector((cx + .32 * u * ca, cy + .32 * u * sa, H_ + .15)); return tuple(q_ + (q_ - c_).normalized() * g)
    rez = mat('rezba', (112, 72, 44), .38, 0, .3, 40, .2)   # резьба по скорлупе: два пояска вдоль борта, между ними побег с листьями
    for T_ in (1, -1):
        W_ = lambda d: d if T_ > 0 else math.pi - d
        for d in (.24, .74): curve([na(-.86 + 1.72 * i / 60, W_(d)) for i in range(61)], .0026, rez)
        curve([na(-.84 + 1.68 * i / 90, W_(.49 + .13 * math.sin(i / 90 * 14 * math.pi))) for i in range(91)], .0022, rez)
        for k in range(14): u = -.84 + 1.68 * (k + .5) / 14; e = 1 if k % 2 == 0 else -1; curve([na(u, W_(.49 - e * .02)), na(u + .025, W_(.49 - e * .09)), na(u + .050, W_(.49 - e * .13))], .0050, rez, taper=lambda t: .35 + .9 * math.sin(math.pi * t))
""" + _b); exec(compile(_d, 'dervish_veshi', 'exec'))   # посох: простая палка, навершия в источниках нет
def sled(X, Y, x, y, a, s, lev, g=.018):   # след босой ноги в снегу: пятка, свод, подушечка, пять пальцев
    c, d = math.cos(a), math.sin(a); u = ((X - x) * c + (Y - y) * d) / s; v = (-(X - x) * d + (Y - y) * c) / s * lev; G = lambda p, q, a_, b_: np.exp(-(((u - p) / a_) ** 2 + ((v - q) / b_) ** 2) ** 2)
    z = np.maximum.reduce([G(-.13, 0, .055, .046), G(-.03, -.018, .09, .030), G(.075, 0, .060, .060)] + [G(.160 - .012 * k ** 1.3, .040 - .024 * k, .020 - .0016 * k, .015 - .0012 * k) for k in range(5)]); return g * z
def sneg_list(x0, x1, y0, y1, step, zf, m):   # снег одним листом; где zf ниже камня, камень виден
    X, Y = np.meshgrid(np.arange(x0, x1, step), np.arange(y0, y1, step)); Z = zf(X, Y); a, b = X.shape; i = np.arange(a * b).reshape(a, b); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); F = F[(Z.ravel()[F] > -.02).any(1)]
    me = D.meshes.new('sneg'); me.from_pydata(np.stack([X, Y, Z], -1).reshape(-1, 3).tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(F)); me.materials.append(m); o = D.objects.new('sneg', me); sc.collection.objects.link(o)
def dervish():
    """дервиш у ворот: зимний пасмурный день, снег на пороге, следы босых ног уходят в ворота. Сам ушёл: посох, латаная хирка на камне, кяшкюль на цепочке, краюха хлеба"""
    global CAM, TGT, LN, FOC; dervish_veshi(); CAM, TGT, LN, FOC = (.46, -3.0, 1.18), (.38, .9, .60), 33, 3.3; q = random.Random(8)
    for o in list(D.objects):   # глухая стенка в глубине проёма: за воротами улица
        if o.type == 'MESH' and len(o.data.vertices) == 4 and all(abs(v.co.y - 3.0) < .01 and -.2 < v.co.x < 1.8 for v in o.data.vertices) and max(v.co.z for v in o.data.vertices) > 1: D.objects.remove(o)
    m = mat('sneg', (236, 241, 250), .75, 0, .5, 120, .04, None, .25); m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value = (.02, .03, .05)
    tropa = lambda x, y: .62 + .22 * np.sin(y * .9 + .4)   # середина натоптанной дорожки
    def zemlya_(X, Y): return .030 + .020 * shum(X, Y, 1.7, 3) + .006 * shum(X, Y, 9, 4) - .075 * np.exp(-((X - tropa(X, Y)) / .42) ** 2) * (1 + .5 * shum(X, Y, 5, 6))
    sneg_list(-4.5, 5.5, -2.6, -.31, .025, zemlya_, m); sneg_list(-.14, 1.74, 1.03, 8.1, .025, zemlya_, m)
    S = [(.74, .02, 1.50, 1), (.94, .24, 1.56, -1), (.76, .50, 1.58, 1), (.95, .74, 1.60, -1)]
    def porog(X, Y):
        z = .17 + .016 + .010 * shum(X, Y, 2.1, 7) + .004 * shum(X, Y, 11, 8); z -= .040 * np.exp(-(((X + .05) / .46) ** 2 + ((Y - .14) / .34) ** 2) ** 2) + .034 * np.exp(-(((X - .44) / .30) ** 2 + ((Y + .05) / .24) ** 2) ** 2)   # у вещей снег обмели
        for x, y, a, l in S: z -= sled(X, Y, x, y, a, .95, l, .024)
        return z - .05 * sm_(.0, .03, -.27 - Y) - .05 * sm_(.0, .03, Y - 1.0)
    sneg_list(-1.54, 1.99, -.295, 1.015, .008, porog, m)
    kam = [o for o in D.objects if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('tes')]
    for o in kam:   # снег на углах тёсаных камней у земли
        b = [o.matrix_world @ v.co for v in o.data.vertices]; x0, x1, y0, y1, z1 = min(v.x for v in b), max(v.x for v in b), min(v.y for v in b), max(v.y for v in b), max(v.z for v in b)
        if z1 < .30 and y0 > 1.5: box(x0, y0 - .05, 0, x1, y0 + .01, .05 + q.uniform(0, .03), m, .02)
    fl = mat('hlop', (244, 248, 255), .8, 0, 0, 1, 0, ((226, 234, 248), .35)); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=.006, location=(0, 0, -50)); k = bpy.context.object; k.data.materials.append(fl)
    for _ in range(420): y = q.uniform(-1.9, 6); o = D.objects.new('hl', k.data); sc.collection.objects.link(o); o.location = (.4 + q.uniform(-1, 1) * (.7 + .62 * (y + 3)), y, q.uniform(.05, 2.6)); o.scale = (q.uniform(.6, 1.5),) * 3
    nebo(((0, (206, 212, 222)), (.3, (190, 199, 214)), (1, (168, 180, 200))), (216, 221, 230), 1.05, (.45, .75), .6); solnce((.25, .55, -.9), 1.1, (.86, .92, 1), .9); myagko(-.9, -1.0, 1.0, 7, .5, (1, .86, .70)); return dict(exp=.05, f=6.3, ten=.82, verh=.15)
def cirkul(a, b, h, m, m2):   # измерительный циркуль стоит на листе: две ножки из точек a и b сходятся в шарнире на высоте h
    a, b = Vector(a), Vector(b); t = (a + b) / 2 + Vector((.02, .05, h)); 
    for p in (a, b): k = p.lerp(t, .30); rod(tuple(p), tuple(k), .0016, iron, .0055); rod(tuple(k), tuple(t), .0075, m, .0100)
    n = (a - b).cross(t - a).normalized(); rod(tuple(t - n * .016), tuple(t + n * .016), .019, m, .019); sph(*(t + Vector((0, 0, .032))), .012, m2, 1.2); rod(tuple(t), tuple(t + Vector((0, 0, .030))), .006, m)
def bilik():
    """новое знание: мастерская в полдень, верстак у открытого на улицу проёма. Чертёж с циркулем и раскрытая книга; рядом, мельче, ружьё с кремнёвым замком: картина годится к любому знанию"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.38, -1.92, 1.12), (.32, .62, .30), 27, 2.15; q = random.Random(21)
    if not os.path.exists(H0 + 'tx_bilik.png'): import tex_bilik; tex_bilik.chertezh(); tex_bilik.figury()
    dr = [mat('verst%d' % i, c, .7, 0, .9, 6, .45) for i, c in enumerate(((168, 124, 80), (150, 108, 68), (184, 138, 92)))]; ys = [-1.1, -.72, -.30, .14, .56, .98]
    [box(-2.3, a + .003, -.09, 2.6, b - .003, -.001 - q.uniform(0, .003), dr[i % 3], .007) for i, (a, b) in enumerate(zip(ys, ys[1:]))]
    # мастерская: стена с проёмом, за ним улица на солнце
    st = kirpich('bst', (176, 150, 120), (150, 124, 98), (120, 100, 80), 1, .5, .26, .07, 'XZ', .9); F = -.75; brus = mat('brus', (92, 60, 38), .8, 0, .8, 8, .4)
    box(.62, 2.0, F, 6, 2.4, 3, st); box(-6, 2.0, F, -2.3, 2.4, 3, st); box(-2.3, 2.0, 1.26, .62, 2.4, 3, st); box(-2.45, 1.94, 1.16, .78, 2.44, 1.28, brus, .012); box(-2.3, 1.98, F, .62, 2.42, -.02, st); box(-2.34, 1.92, -.02, .66, 2.46, .04, brus, .01)
    quad([(-14, 2.4, F), (10, 2.4, F), (10, 11, F), (-14, 11, F)], mat('ulica_b', (196, 172, 138), .95, 0, .5, 3, .2)); gl = mat('dom_b', (206, 184, 150), .95, 0, .6, 2.5, .2); do = set(D.objects); arkada(7.2, -7.2, 5, 1.5, .75, 1.35, 3.4, gl, .8, mat('ten_b', (58, 44, 36), 1))
    for o in set(D.objects) - do: o.location.z += F
    nav = [mat('nav%d' % i, c, .9, 0, .4, 60, .15) for i, c in enumerate(((150, 52, 40), (214, 194, 156)))]   # полосатый навес над лавкой напротив
    [ob('nav', [(-6.4 + .3 * i, 7.15, 1.75 + F), (-6.1 + .3 * i, 7.15, 1.75 + F), (-6.1 + .3 * i, 5.9, 1.28 + F), (-6.4 + .3 * i, 5.9, 1.28 + F)], [(0, 1, 2, 3)], nav[i % 2]) for i in range(20)]
    [rod((x, 5.92, F), (x, 5.92, 1.28 + F), .03, brus) for x in (-6.3, -3.4, -.5)]; [sack(x, y, F, 1.5, None, .8) for x, y in ((-3.0, 6.3), (-2.2, 6.5))]
    for i in range(16): rod((-4.6 + .24 * i, -.6, 1.95 + .02 * (i % 3)), (-4.4 + .24 * i, 1.9, 1.90 + .03 * (i % 2)), .035, brus)   # жерди навеса над верстаком: от них полосы тени
    # чертёж, циркуль, линейка
    sheet(-.50, -.16, .004, .10, 1.02, .72, 'tx_bilik.png', .022); cirkul((-.64, -.09, .012), (-.38, -.06, .012), .30, bra, silver); o = box(-.36, -.018, 0, .36, .018, .008, mat('lin', (190, 142, 82), .5, 0, .4, 20, .3), .002); o.location = (-.36, -.50, .030); o.rotation_euler = (0, .01, .17)
    for x, y in ((-.94, .10), (-.06, -.40)): lathe([(0, 0), (.032, 0), (.038, .010), (.034, .026), (.014, .034), (.014, .044), (.020, .050), (0, .056)], x, y, .016, bra, 1, 40)   # гирьки держат лист
    # книга на низкой подставке, чернильница, калам
    openbook(-.02, .46, .012, -.10, 'tx_figury.png', 1.32, mat('pereplet', (104, 30, 28), .5, 0, .5, 50, .25)); lathe([(0, 0), (.07, 0), (.085, .02), (.08, .09), (.05, .12), (.055, .135), (.045, .135), (.04, .10), (0, .09)], .50, .22, .004, cer, 1., 56); rod((.49, .21, .10), (.60, .33, .33), .0105, mat('kalam', (142, 86, 38), .5, 0, .3, 30, .3))
    ruzhyo((-1.52, .70, .060), (1, .10, 0), (0, .55, 1), .74)   # ружьё лежит в глубине верстака, замок кверху
    for k, (x, y) in enumerate(((.34, -.34), (.41, -.30), (.37, -.25))): o = sph(x, y, .016, .026, mat('krem%d' % k, (128, 118, 104), .45, 0, .6, 12, .3), .5); o.scale = (1.2, .8, .5); o.rotation_euler = (0, 0, k)
    [curve([(x, y, .008), (x + .03, y + .02, .022), (x + .05, y + .05, .008), (x + .03, y + .07, .016)], .004, dr[2]) for x, y in [(q.uniform(.5, 1.5), q.uniform(-.5, .7)) for _ in range(14)]]   # стружка
    solnce((.66, .30, -.69), 6.0, (1, .93, .82), .010); myagko(-1.6, -1.3, 1.5, 16, .5, (.86, .92, 1)); nebo(((0, (226, 226, 222)), (.2, (176, 204, 232)), (1, (92, 142, 204))), (252, 250, 244), .75); return dict(exp=.0, f=6.3, ten=.80, verh=.15)
def sokol_(x, y, z, a, s):   # сокол из sokol.py: перья, клобучок, путцы
    import sokol; M = dict(pero=cmat('pero', .85, .5, 90), kozha=cmat('kozha_s', .45, .5, 60), zoloto=cmat('zoloto_s', .3, .2, 40, .9), lapa=cmat('lapa', .5, .8, 120), kogot=cmat('kogot', .25, .1, 30)); c, q = math.cos(a), math.sin(a)
    for n, V, F, C in sokol.chasti():
        P = np.stack([x + s * (V[:, 0] * c - V[:, 1] * q), y + s * (V[:, 0] * q + V[:, 1] * c), z + s * V[:, 2]], -1); me = D.meshes.new(n); me.from_pydata(P.tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(F)); k = np.clip(C, 0, 255) / 255; k = np.where(k <= .04045, k / 12.92, ((k + .055) / 1.055) ** 2.4); me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.c_[k, np.ones(len(k))].ravel().astype(np.float32)); me.materials.append(M[n]); sc.collection.objects.link(D.objects.new(n, me))
# джейран сбоку из выпуклых частей, высота в холке около .7; PAS — голова у травы
DJ_T = [(0, .60), (.05, .67), (.16, .695), (.36, .675), (.56, .69), (.66, .68), (.72, .60), (.71, .50), (.64, .43), (.50, .42), (.34, .45), (.20, .48), (.08, .50), (.01, .54)]
DJ_N = [[(.05, .58), (.20, .56), (.155, .36), (.095, .30), (.065, .33)], [(.065, .345), (.108, .33), (.135, .02), (.140, 0), (.112, 0), (.110, .03)], [(.20, .54), (.08, .56), (.145, .33), (.175, .34)], [(.145, .35), (.178, .34), (.200, 0), (.174, 0)], [(.58, .50), (.70, .52), (.672, .28), (.640, .28)], [(.640, .30), (.672, .30), (.668, 0), (.642, 0)], [(.62, .48), (.70, .50), (.742, .27), (.712, .26)], [(.712, .28), (.742, .28), (.728, 0), (.702, 0)], [(-.01, .62), (.03, .64), (.01, .50), (-.025, .49)]]
DJ_G = [[(.58, .68), (.72, .58), (.805, .90), (.800, .97), (.745, .96)], [(.745, .96), (.775, 1.005), (.825, 1.00), (.935, .915), (.930, .885), (.825, .890), (.770, .905)], [(.755, .97), (.700, 1.03), (.715, 1.035), (.785, .99)], [(.772, .995), (.752, 1.09), (.768, 1.095), (.795, 1.00)], [(.752, 1.085), (.772, 1.190), (.784, 1.188), (.768, 1.085)]]
DJ_P = [[(.58, .69), (.71, .52), (.895, .20), (.870, .165), (.815, .19)], [(.815, .19), (.845, .235), (.900, .205), (.965, .055), (.945, .035), (.870, .115)], [(.830, .22), (.770, .27), (.785, .285), (.860, .235)], [(.850, .23), (.905, .31), (.920, .30), (.880, .22)], [(.900, .305), (.880, .405), (.893, .407), (.920, .303)]]
def jeyran(x, y, z, s, k, m, pas=0):
    for P in [DJ_T] + DJ_N + (DJ_P if pas else DJ_G): ob('jey', [(x + k * s * p, y, z + s * q) for p, q in P], [tuple(range(len(P)))], m)
ov_veshi = ov
def ov():
    """большая охота: степь Ширвана до восхода, иней. Сокол в клобучке сидит на чурбаке (присады в источниках нет, предположение), рядом перчатка, рог и перья на войлоке; вдали в тумане джейраны"""
    global CAM, TGT, LN, FOC; do = set(D.objects); starye(ov_veshi, ('zemlya', 'cloth_')); bpy.context.view_layer.update()
    for o in set(D.objects) - do:   # из прежнего набора нужны перчатка, рог и перо: лук, колчан и фляга спорят с соколом
        p = o.parent or o; b = [p.matrix_world @ Vector(v) for v in o.bound_box] if o.type in ('MESH', 'CURVE') and not o.parent else [p.matrix_world.translation]; x, y = sum(v.x for v in b) / len(b), sum(v.y for v in b) / len(b)
        if o.name.startswith('trava') or not ((x > .10 and y < .42) or (x < -.10 and y < -.38)): D.objects.remove(o)
        elif x < -.10: o.location.x += .36; o.location.y += .02
    CAM, TGT, LN, FOC = (.42, -2.75, 1.02), (.34, .7, .62), 33, 2.95; hf = lambda x, y: .035 * shum(x, y, .7, 2) * sm_(1.0, 3.0, y) - .9 * sm_(7, 26, y) + .5 * shum(x, y, .06, 9) * sm_(14, 40, y)
    def cf(x, y, z): k = (.5 + .5 * np.clip(shum(x, y, 1.1, 5), -1, 1))[..., None]; g = (.5 + .5 * np.clip(shum(x, y, 6.5, 6), -1, 1))[..., None]; return np.array((126, 110, 82)) * (1 - k) + np.array((156, 142, 108)) * k + np.array((54, 64, 80)) * .8 * g * sm_(.35, .9, k)   # сухая трава, пятна инея
    teren(hf, cf, 90); voi = lambda x, y: -1.28 < x < 1.02 and -.66 < y < .92; kusty(2600, hf, lambda x, y: not voi(x, y) and y > -1.2, ((168, 152, 112), (190, 182, 158), (206, 210, 210), (142, 122, 84)), (.6, 1.5), 30, 11)
    quad([(-60, -6, -2.2), (60, -6, -2.2), (60, 95, -2.2), (-60, 95, -2.2)], mat('dno_s', (150, 138, 110), 1)); cloth_(-1.22, -.60, 2.18, 1.46, mat('kecha', (118, 42, 36), .98, 0, .8, 60, .3), .020, 5, 3)
    X, Y, h = -.52, .36, .46; tk = mat('tumba', (112, 78, 50), .85, 0, .9, 9, .5); n_ = 56; zz = [0, .02, .12, .24, .36, h - .012, h]; V = []   # присада: простой чурбак, сверху прибит войлок
    for z in zz:
        for j in range(n_): t = 2 * math.pi * j / n_; r = (.168 - .018 * z / h) * (1 + .035 * math.sin(3 * t + 1) + .016 * math.sin(7 * t + 4 * z)) - (.008 if z == h else 0); V.append((X + r * math.cos(t), Y + r * math.sin(t), z))
    ob('tumba', V, [(i * n_ + j, i * n_ + (j + 1) % n_, (i + 1) * n_ + (j + 1) % n_, (i + 1) * n_ + j) for i in range(len(zz) - 1) for j in range(n_)], tk, None, True); lathe([(.153, -.045), (.158, -.02), (.155, .012), (.138, .026), (0, .030)], X, Y, .01 + h, mat('verh', (104, 84, 62), .95, 0, .7, 70, .3), 1, 56)
    sokol_(X, Y, h + .036, -.50, 1.22)
    jm = [mat('jey%d' % i, c, .95, 0, .2, 3, .2) for i, c in enumerate(((122, 92, 66), (104, 80, 60)))]; [jeyran(x, y, float(hf(np.array(x), np.array(y))) - .02, s, k, jm[i % 2], p) for i, (x, y, s, k, p) in enumerate(((-8.6, 25, 1.5, 1, 0), (-6.2, 26, 1.5, 1, 1), (-3.4, 24.5, 1.45, -1, 1), (-1.6, 27, 1.5, 1, 0), (-10.8, 28, 1.5, 1, 1), (-.4, 29, 1.3, 1, 0)))]
    gora(190, 15, 31, (70, 78, 104), (170, 150, 168), .62); gora(130, 5.5, 17, (62, 70, 92), (150, 142, 164), .50); dymka(16, 90, .9, .010, (.86, .88, 1), .3)
    nebo(((0, (240, 176, 150)), (.045, (238, 178, 160)), (.11, (196, 170, 186)), (.24, (120, 138, 180)), (1, (44, 66, 116))), (236, 186, 178), .95, (.50, .74), .7); solnce((-.30, -.90, -.16), .8, (1, .66, .52), .12); myagko(-1.7, -1.3, 1.5, 11, .5, (1, .82, .66)); return dict(exp=.20, f=5.6, ten=.72, verh=.10)
