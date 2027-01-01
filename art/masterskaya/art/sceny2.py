"""Вторая партия картин событий: сцены для sobytie.py (подключаются оттуда). Стол, свет и камера те же."""
def skein(x, y, z, a, m, s=1.):   # моток крашеной нити, перекрученный посередине
    c, d = math.cos(a), math.sin(a)
    for i in range(44):
        o = R(-1, 1); h = abs(random.gauss(0, .020)); w = .062 + .018 * o; P = []
        for j in range(17): t = j / 16 * 2 - 1; k = math.sin(t * math.pi * 1.0); u = t * .22; v = w * (abs(t) ** .6) * (1 if i % 2 else -1) + .014 * math.sin(t * 9 + i); P.append((x + s * (u * c - v * d), y + s * (u * d + v * c), z + s * (.018 + h + .022 * (1 - abs(t)))))
        curve(P, .0034 * s, m, res=1)
    for e in (1, -1): curve([(x + s * (e * .22 * c - v * d), y + s * (e * .22 * d + v * c), z + s * (.03 + .02 * math.cos(v * 30))) for v in (-.075, -.03, .03, .075)], .016 * s, m)
    ring(x, y, z + .04 * s, .030 * s, .010 * s, m, (0, math.pi / 2, a), 1)
SILK = ((168, 26, 34), (214, 148, 32), (34, 84, 112), (92, 122, 52), (232, 214, 172), (128, 36, 84))
def silk_(i): return mat('silk%d' % i, SILK[i], .34, 0, .35, 120, .2)
def ipek():   # шёлк Шеки: корзина коконов, мотки, веретено, лист тута, платок келагаи
    stol(); pillow(-1.0, 2.4, .2, 1.5, .7, .5, velb); coc = [mat('coc%d' % i, c, .8, 0, .5, 40, .15) for i, c in enumerate(((236, 218, 170), (228, 194, 112), (244, 234, 206)))]
    lathe([(0, 0), (.24, 0), (.27, .02), (.33, .16), (.345, .17), (.335, .185), (.315, .17), (.26, .04), (0, .03)], -.34, .56, .004, mat('bask', (150, 104, 54), .9, 0, .8, 36, .5), 1.05, 72); [ring(-.34, .56, .02 + i * .026, .272 + i * .0125, .0125, rope) for i in range(7)]
    for i in range(170): r = .29 * math.sqrt(random.random()); a = R(0, 6.28); o = sph(-.34 + r * math.cos(a), .56 + r * math.sin(a), .17 + (.10 * (1 - (r / .29) ** 2)) + R(-.02, .03), .030, coc[i % 3], .92); o.scale = (1, 1.45, 1); o.rotation_euler = (R(-.8, .8), R(-.5, .5), R(0, 6))
    for i in range(16): o = sph(.12 + random.gauss(0, .10), .20 + random.gauss(0, .07), .030, .030, coc[i % 3], .92); o.scale = (1, 1.45, 1); o.rotation_euler = (0, R(-.3, .3), R(0, 6))
    for i, (x, y, a, z) in enumerate(((-.78, -.02, .5, .004), (-.52, -.18, .25, .004), (-.24, -.30, .55, .004), (.06, -.24, .15, .004), (-.36, -.26, 2.2, .075), (.36, -.34, .7, .004))): skein(x, y, z, a, silk_(i), 1.25)
    rod((-.10, -.56, .055), (.42, -.50, .016), .008, woodl, .011); o = lathe([(0, 0), (.05, .008), (.055, .02), (.012, .035)], 0, 0, 0, woodl); o.location = (-.06, -.555, .05); o.rotation_euler = (0, math.pi / 2, .12)
    [ring(.02 + i * .012, -.546 + i * .0014, .048 - i * .0009, .013 + .024 * math.sin(math.pi * (i + 1) / 19), .007, silk_(4), (0, math.pi / 2, .12)) for i in range(18)]
    n = 40; v = []; uv = []; K = imat('kel', 'baku/gel1.png', .35, .05, .8)
    for i in range(n + 1):
        for j in range(n + 1): u, w = i / n, j / n; v.append((.34 + u * .55, .02 + w * .50, .012 + .035 * (math.sin(u * 9 + 2.2 * math.sin(w * 4)) ** 2) * (.4 + w) + .02 * math.sin(w * 11 + u * 3) ** 2)); uv.append((u, w))
    ob('kel', v, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], K, uv, True); lamp(.46, .84, .004)
def hammer(x, y, z, a, s=1., ball=0):
    c, d = math.cos(a), math.sin(a); T = lambda u, v, h=0: (x + s * (u * c - v * d), y + s * (u * d + v * c), z + s * h); rod(T(-.24, 0, .03), T(.20, 0, .036), .014 * s, woodl, .012 * s); rod(T(.19, -.075, .036), T(.19, .02, .036), .030 * s, iron, .026 * s); rod(T(.19, .02, .036), T(.19, .095, .036), .026 * s, iron, .010 * s); ring(*T(.19, -.07, .036), .028 * s, .006 * s, iron, (math.pi / 2, 0, a))
def lahic():   # Лахыдж: недочеканенный кувшин на колоде, молотки, чеканы, готовая посуда, руда
    stol('baku/carpet2.png', 'baku/carpet1.png'); pillow(-1.05, 2.5, .2, 1.4, .7, .5, velv); log = mat('log', (96, 62, 38), .9, 0, .6, 12, .4); lathe([(0, 0), (.21, 0), (.20, .05), (.19, .16), (.195, .20), (0, .20)], -.30, .36, .002, log, 1.05, 48)
    o = lathe([(0, 0), (.13, 0), (.14, .02), (.115, .06), (.16, .14), (.205, .25), (.20, .34), (.14, .43), (.085, .48), (.09, .56), (.115, .60), (.105, .60), (.08, .56), (.075, .48), (.13, .42), (.19, .34)], -.44, .44, .30, cop, .70, 96); o.rotation_euler = (0, 0, .4); o.location = (-.30, .36, .212)
    lathe(JUG, .06, .78, .004, cop, 1.05, 72); lathe(JUG, .30, .60, .004, bra, .70, 72); tr = tray(.28, -.08, .004, .30, cop); [ring(.28, -.08, .030, r, .004, cop) for r in (.08, .15, .21)]
    for i in range(24): a = i * math.pi / 12; ring(.28 + .18 * math.cos(a), -.08 + .18 * math.sin(a), .030, .019, .003, cop, (0, 0, a), 1.35)
    hammer(-.52, -.34, .004, .35, 1.35); hammer(.02, -.50, .004, 2.75, 1.0)
    for i in range(6): a = 1.9 + i * .05 + R(-.06, .06); x, y = -.86 + i * .065, -.10 + R(-.02, .02); rod((x, y, .014), (x + .22 * math.cos(a), y + .22 * math.sin(a), .014), .013, iron, .005)
    ore = [mat('ore%d' % i, c, .75, .2, .7, 9, .7) for i, c in enumerate(((58, 92, 78), (120, 72, 44), (70, 60, 56)))]
    for i in range(16): o = sph(.62 + random.gauss(0, .09), -.34 + random.gauss(0, .07), .02 + .03 * (i % 3 == 0), R(.024, .052), ore[i % 3], .62); o.rotation_euler = (R(0, 3), R(0, 3), 0); tx = D.textures.new('or%d' % i, 'VORONOI'); tx.noise_scale = .07; q = o.modifiers.new('d', 'DISPLACE'); q.texture = tx; q.strength = .05
    for i in range(40): sph(-.10 + random.gauss(0, .14), .10 + random.gauss(0, .07), .005, R(.003, .008), cop, .4)
    lamp(.56, .84, .004)
NIEL = None
def kindjal(x, y, z, a, s=1., bare=0, kozh=0, nozhny=0):   # кинжал: клинок с долом, рукоять с двумя заклёпками, ножны с чернью
    c, d = math.cos(a), math.sin(a); T = lambda u, v, h=0: (x + s * (u * c - v * d), y + s * (u * d + v * c), z + s * h); st = mat('steel', (190, 190, 186), .16, 1, .12, 90, .1); horn = mat('horn', (34, 24, 20), .3, 0, .2, 20, .3); nl = imat('niel', 'tx_niello.png', .28, .25); nl.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 1
    if bare or kozh: horn = mat('kost_r', (214, 190, 148), .4, 0, .3, 24, .25); st = mat('steel_k', (206, 206, 202), .30, 1, .12, 90, .1)
    if kozh: nl = mat('kozha_n', (164, 92, 44), .5, 0, .6, 46, .3); me_ = D.materials.get('med_ok') or mat('med_ok', (206, 112, 58), .28, 1, .4, 30, .2)
    if bare:
        U = [(.0, .036), (.30, .032), (.46, .024), (.60, .0)]; v = []
        for u, w in U: v += [T(u, -w, .018), T(u, -w * .38, .028), T(u, 0, .021), T(u, w * .38, .028), T(u, w, .018), T(u, 0, .010)]
        ob('kl', v, [(6 * i + j, 6 * i + 6 + j, 6 * i + 6 + (j + 1) % 6, 6 * i + (j + 1) % 6) for i in range(3) for j in range(6)], st)
    else:
        U = [(.0, .044), (.02, .046), (.30, .042), (.52, .034), (.60, .022), (.615, .0)]; v = []; uv = []; m = 16
        for u, w in U:
            for j in range(m + 1): t = 2 * math.pi * j / m; v.append(T(u, w * math.cos(t), .022 + .018 * math.sin(t) * (w > 0))); uv.append((u / .615, (1 - math.cos(t)) / 2))
        ob('nz', v, [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(len(U) - 1) for j in range(m)], nl, uv, True); sph(*T(.625, 0, .022), .016 * s, me_ if kozh else silver)
        [ring(*T(u, 0, .022), .036 * s, .007 * s, me_ if kozh else silver, (0, math.pi / 2, a), 1) for u in (.10,)]
        if kozh:   # медное устье и наконечник, шов по коже
            for W_ in ([(-.004, .047), (.0, .050), (.075, .048), (.079, .045)], [(.455, .0405), (.46, .0425), (.52, .0385), (.60, .0265), (.618, .0)]):
                v = [T(u, w * math.cos(6.28318 * j / m), .022 + .0215 * math.sin(6.28318 * j / m) * (w > 0)) for u, w in W_ for j in range(m)]; ob('okov', v, [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(len(W_) - 1) for j in range(m)], me_, None, True)
            nit = mat('nit_n', (226, 190, 130), .9); [curve([T(u, 0, .0402), T(u + .008, 0, .0425), T(u + .016, 0, .0402)], .0018 * s, nit) for u in [.115 + .024 * i for i in range(14)]]
        if nozhny: return
    H = [(-.005, .040), (-.03, .030), (-.075, .021), (-.12, .024), (-.145, .040), (-.175, .030), (-.20, .0)]; v = []; m = 14
    for u, w in H:
        for j in range(m): t = 2 * math.pi * j / m; v.append(T(u, w * math.cos(t), .022 + min(w, .018) * math.sin(t)))
    ob('rk', v, [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(len(H) - 1) for j in range(m)], horn if bare or kozh else nl, None if bare or kozh else [(j / m, .5) for _ in H for j in range(m)], True); [sph(*T(u, 0, .040), .014 * s, silver, .8) for u in (-.03, -.145)]
def kubaci():   # Кубачи: кинжалы с чернью, шашка, пистолет, резцы, чашка черни, эскиз узора
    stol('baku/carpet1.png', 'baku/carpet2.png'); pillow(-1.0, 2.4, .2, 1.5, .7, .5, velg); sheet(-.34, .16, .004, .06, 1.24, .92, '', .02, wine_()); sheet(.40, .16, .012, -.35, .42, .30, 'tx_niello_e.png', .03)
    kindjal(-.52, .36, .012, -.12, 1.2); kindjal(-.44, .06, .012, .10, 1.2, 1)
    st = mat('steel', (190, 190, 186), .16, 1, .12, 90, .1); nl = imat('niel', 'tx_niello.png', .28, .25); P = [(-.86 + 1.36 * t, -.40 + .30 * t * (1 - t) + .02 * t, .03) for t in [i / 16 for i in range(17)]]; w = lambda t: .026 * (1 - t ** 6); v = []
    for i, p in enumerate(P): t = i / 16; v += [(p[0], p[1] - w(t), .026), (p[0], p[1] + w(t) * .2, .034), (p[0], p[1] + w(t), .030), (p[0], p[1], .022)]
    ob('sh', v, [(4 * i + j, 4 * i + 4 + j, 4 * i + 4 + (j + 1) % 4, 4 * i + (j + 1) % 4) for i in range(16) for j in range(4)], st, None, True)
    lathe([(0, 0), (.05, 0), (.085, .035), (.09, .05), (.083, .05), (.05, .015), (0, .01)], .12, .52, .004, cop, 1.1, 48); lathe([(0, .042), (.078, .042)], .12, .52, .004, mat('smola', (12, 10, 12), .25, 0, .5, 30, .1), 1.1, 40)
    for i in range(6): a = 2.4 + i * .10; x, y = .56 + i * .03, -.42 + i * .035; rod((x, y, .016), (x + .13 * math.cos(a), y + .13 * math.sin(a), .016), .019, woodl, .011); rod((x + .13 * math.cos(a), y + .13 * math.sin(a), .016), (x + .24 * math.cos(a), y + .24 * math.sin(a), .010), .006, iron, .002)
    T = lambda u, v, h=0: (-.36 + u * math.cos(.30) - v * math.sin(.30), .60 + u * math.sin(.30) + v * math.cos(.30), .012 + h)   # пистолет
    rod(T(.0, 0, .035), T(.46, 0, .035), .020, iron, .014); [ring(*T(u, 0, .033), .023, .006, silver, (0, math.pi / 2, .30)) for u in (.08, .20, .32, .44)]; curve([T(.36, 0, .022), T(.05, 0, .022), T(-.08, -.01, .024), T(-.17, -.06, .026), T(-.22, -.12, .028)], .026, woodl, taper=lambda t: .75 + .4 * t); sph(*T(-.235, -.14, .03), .040, silver); box_ = T(-.02, .02, .05); sph(*box_, .022, iron); curve([T(-.04, .02, .05), T(-.06, .02, .10), T(-.02, .02, .125)], .008, iron)
    hammer(.30, -.18, .004, .5, .7); [sph(-.02 + R(-.1, .1), -.16 + R(-.05, .05), .014, .006, silver, .4) for _ in range(40)]; lamp(.52, .84, .004)
def sebeke():   # мастера шебеке: рама без гвоздей наполовину собрана, стёкла цветными кучками, рейки, пила, циркуль, чертёж
    stol(); pillow(-1.0, 2.5, .2, 1.5, .7, .5, och); sheet(.30, .40, .004, -.30, .62, .50, 'tx_chert.png', .05); walnut = mat('wal', (104, 62, 34), .5, 0, .3, 30, .35); gl = []
    for i, c in enumerate(((190, 24, 30), (226, 146, 26), (30, 76, 150), (36, 122, 78), (240, 224, 184))): m = mat('gg%d' % i, c, .06, 0, .05, 9, .08); m.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = .55; m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .6; gl.append(m)
    A = .16; L0, D0 = -.36, .14; M = lambda x, y, h=0: (L0 + x * math.cos(A) - y * math.sin(A), D0 + x * math.sin(A) + y * math.cos(A), .010 + h); S_ = .20; hh = S_ * math.sqrt(3) / 2; bw = .0085
    def bar(p, q, w=bw, h=.026): n = Vector((q[0] - p[0], q[1] - p[1])); L = n.length; u = n / L; k = Vector((-u.y, u.x)) * w; e = u * w * .5; a, b = Vector(p) - e, Vector(q) + e; c = [a - k, b - k, b + k, a + k]; v = [M(t.x, t.y, 0) for t in c] + [M(t.x, t.y, h * .8) for t in c] + [M(*(a), h), M(*(b), h)]; ob('br', v, [(0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 9, 5), (3, 0, 4, 8, 7), (4, 5, 9, 8), (6, 7, 8, 9)], walnut)
    def pane(P, m): c = sum((Vector(p) for p in P), Vector((0, 0))) / len(P); Q = [c + (Vector(p) - c) * .93 for p in P]; n = len(Q); v = [M(p.x, p.y, .006) for p in Q] + [M(p.x, p.y, .013) for p in Q]; ob('pn', v, [tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m)
    X, Y = .52, .36
    for a, b in (((-X, -Y), (X, -Y)), ((-X, Y), (X, Y)), ((-X, -Y), (-X, Y)), ((X, -Y), (X, Y))): bar(a, b, .022, .045)
    for i in range(-3, 4):   # звезда и шестиугольник: сетка треугольников, стёкла вставлены слева
        for j in range(-3, 4):
            x, y = i * S_ + (j % 2) * S_ / 2, j * hh
            if abs(x) > X - .02 or abs(y) > Y - .01: continue
            P = [(x + S_ / 2 * math.cos(k * math.pi / 3 + math.pi / 6) * .62, y + S_ / 2 * math.sin(k * math.pi / 3 + math.pi / 6) * .62) for k in range(6)]; ok = all(abs(p[0]) < X and abs(p[1]) < Y for p in P)
            if ok and (x < .22 or random.random() < .15): [bar(P[k], P[(k + 1) % 6]) for k in range(6)]
            for k in range(6):
                q = (x + S_ * math.cos(k * math.pi / 3), y + S_ * math.sin(k * math.pi / 3)); mid = ((x + q[0]) / 2, (y + q[1]) / 2)
            if ok and x < .10: pane(P, gl[(i * 2 + j) % 5])
            for k in (0, 1, 2):
                q = (x + S_ * math.cos(k * math.pi / 3), y + S_ * math.sin(k * math.pi / 3)); e = S_ * .27 / S_; a = (x + (q[0] - x) * .27, y + (q[1] - y) * .27); b = (x + (q[0] - x) * .73, y + (q[1] - y) * .73)
                if x < .20 and all(abs(p[0]) < X and abs(p[1]) < Y for p in (a, b)): bar(a, b)
            for k in (0, 1):   # треугольные стёкла между шестиугольниками
                a0 = k * math.pi / 3; c0 = (x + S_ / math.sqrt(3) * math.cos(a0 + math.pi / 6), y + S_ / math.sqrt(3) * math.sin(a0 + math.pi / 6)); T3 = [(c0[0] + .064 * math.cos(a0 + math.pi / 6 + t), c0[1] + .064 * math.sin(a0 + math.pi / 6 + t)) for t in (0, 2.094, 4.189)]
                if x < .02 and all(abs(p[0]) < X - .02 and abs(p[1]) < Y - .02 for p in T3): pane(T3, gl[4 if k else 1])
    for g_, (x, y) in enumerate(((.42, -.30), (.60, -.16), (.30, -.48), (.52, -.52), (.74, -.36))):
        for i in range(9): px, py = x + random.gauss(0, .035), y + random.gauss(0, .03); n = 3 if i % 2 else 6; r = .036; a0 = R(0, 6); z = .004 + .008 * (i % 4); v = [(px + r * math.cos(a0 + k * 6.283 / n), py + r * math.sin(a0 + k * 6.283 / n), z + h + .006 * math.cos(k + a0)) for h in (0, .007) for k in range(n)]; ob('ps', v, [tuple(range(n, 2 * n))] + [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)], gl[g_])
    for i in range(8): x, y, a = .02 + R(-.05, .05), .72 + i * .022, R(-.12, .12); o = box(-.26, -.008, 0, .26, .008, .016, walnut, .002); o.location = (x - .1, y, .005 + .014 * (i % 2)); o.rotation_euler = (0, 0, a)
    for i in range(50): ring(.05 + random.gauss(0, .35), -.42 + random.gauss(0, .05), .010, R(.007, .014), .0018, straw, (R(0, 3), R(0, 3), 0))
    c0 = (.20, .16); [rod((c0[0], c0[1], .055), (c0[0] + .24 * math.cos(a), c0[1] + .24 * math.sin(a), .022), .009, bra, .002) for a in (.7, 1.25)]; sph(c0[0], c0[1], .055, .016, bra); lamp(.62, .80, .004)
def xalca():   # ковёр для святыни: начатый ковёр на станке лёжа, гребень-хевэ, нож, клубки, ножницы, эскиз
    stol('baku/carpet2.png', 'carpet2.png'); wool = [mat('wl%d' % i, c, .98, 0, .8, 70, .3) for i, c in enumerate(((140, 24, 30), (196, 134, 40), (30, 54, 92), (84, 98, 52), (222, 202, 160), (60, 34, 26)))]; pillow(-1.0, 2.6, .2, 1.5, .7, .5, velb)
    A = .10; M = lambda u, v, h: (-.36 + u * math.cos(A) - v * math.sin(A), .30 + u * math.sin(A) + v * math.cos(A), h); [rod(M(-.66, v, .06), M(.60, v, .06), .045, woodl) for v in (-.52, .78)]; ct = imat('nk', 'carpet1.png', .95, .3); ob('kv', [M(-.52, -.48, .075), M(.46, -.48, .075), M(.46, .10, .075), M(-.52, .10, .075)], [(0, 1, 2, 3)], ct, [(0, 0), (1, 0), (1, .42), (0, .42)])
    [rod(M(-.515 + i * .0142, .08, .078), M(-.515 + i * .0142, .76, .070), .0026, bone) for i in range(69)]; E = [(c_, -.52 + i * .0142, R(.0, .035)) for i, c_ in enumerate([random.randrange(6) for _ in range(69)])]; [curve([M(u, .095, .082), M(u + R(-.01, .01), .12, .10), M(u + R(-.015, .015), .14 + l, .085)], .0052, wool[c_]) for c_, u, l in E]
    for i, (x, y, r) in enumerate(((.36, .02, .085), (.54, .10, .075), (.44, .22, .080), (.30, -.36, .070), (.62, -.10, .070), (.50, -.24, .085))):
        sph(x, y, r + .002, r * .95, wool[i], 1.)
        for k in range(26): ring(x, y, r + .002, r * R(.955, 1.0), .0052, wool[i], (R(0, 3.14), R(0, 3.14), 0))
        if i % 2: curve([(x + r * .9, y, r * .4), (x + r * 1.3, y - .04, .006), (x + r * 1.1, y - .13, .006), (x + r * 1.8, y - .17, .006)], .0045, wool[i])
    T = lambda u, v, h: (-.40 + u * math.cos(.5) - v * math.sin(.5), -.42 + u * math.sin(.5) + v * math.cos(.5), h); curve([T(-.26, 0, .04), T(-.14, 0, .045), T(-.05, 0, .04)], .024, woodl); o = box(-.06, -.09, 0, .02, .09, .035, woodl, .008); o.location = T(0, 0, .022); o.rotation_euler = (0, 0, .5); [rod(T(.01, -.082 + i * .0126, .038), T(.12, -.082 + i * .0126, .026), .0042, iron, .0016) for i in range(14)]
    shears(.08, -.50, .004, 2.9, 1.15, .42); sheet(-.92, -.30, .004, .35, .42, .42, 'baku/gel1.png', .05); lamp(.60, .76, .004)
def boya():   # марена: корни пучками, ступка с красным порошком, чан краски, крашеная пряжа и полоса сукна
    stol('baku/carpet1.png', 'baku/carpet2.png'); pillow(-1.0, 2.4, .2, 1.5, .7, .5, och); rt = [mat('rt%d' % i, c, .9, 0, .6, 40, .5) for i, c in enumerate(((134, 48, 30), (110, 36, 26), (158, 76, 46)))]; red = mat('kr', (150, 16, 20), .97, 0, .5, 60, .3)
    for b, (x, y, a, z) in enumerate(((-.62, -.18, .35, .01), (-.36, -.34, .15, .01), (-.48, -.24, .30, .09))):
        for i in range(30):
            w, h = random.gauss(0, .032), abs(random.gauss(0, .025)); L = R(.36, .60); c, d = math.cos(a), math.sin(a); P = [(x + u * c - (w * (1 + 1.2 * abs(u / L)) + .02 * math.sin(u * 14 + i)) * d, y + u * d + (w * (1 + 1.2 * abs(u / L)) + .02 * math.sin(u * 14 + i)) * c, z + h + .006 + .012 * math.sin(u * 17 + i * 2) ** 2) for u in [-L / 2 + L * k / 6 for k in range(7)]]; curve(P, R(.006, .012), rt[i % 3], taper=lambda t: 1.25 - .9 * t)
        ring(x, y, z + .03, .062, .010, rope, (0, math.pi / 2, a), .8)
    lathe([(0, 0), (.24, 0), (.30, .06), (.33, .20), (.35, .215), (.34, .23), (.31, .21), (.28, .07), (0, .03)], -.30, .54, .004, cop, 1.0, 96); lathe([(0, .175), (.31, .175)], -.30, .54, .004, mat('vat', (110, 6, 14), .04, 0, .08, 7, .1), 1, 72); rod((-.46, .40, .10), (-.02, .74, .46), .018, woodl)
    lathe([(0, 0), (.12, 0), (.125, .02), (.08, .05), (.09, .07), (.135, .20), (.155, .215), (.145, .225), (.08, .10), (0, .08)], .20, .20, .004, bra, 1.1, 64); lathe([(0, .215), (.05, .19), (.125, .16)], .20, .20, .004, red, 1.1, 40); rod((.22, .22, .18), (.36, .34, .46), .021, bra, .016); sph(.363, .343, .465, .029, bra)
    for i in range(120): sph(.18 + random.gauss(0, .12), -.06 + random.gauss(0, .05), .005, R(.003, .008), red, .6)
    for i, (x, y, a) in enumerate(((.12, -.40, .35), (.36, -.30, .8))): skein(x, y, .004, a, mat('kp%d' % i, ((168, 18, 24), (196, 70, 44))[i], .85, 0, .5, 80, .2), 1.3)
    n = 40; v = []; S0 = mat('sukno', (160, 14, 20), .95, 0, .5, 90, .15, None, 0)
    for i in range(n + 1):
        for j in range(n + 1): u, w = i / n, j / n; v.append((.40 + u * .42, -.14 + w * .86, .014 + .05 * math.sin(u * 15 + 1.5 * math.sin(w * 4)) ** 2 * (.5 + .5 * w)))
    ob('sk', v, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], S0, None, True); lamp(.24, .90, .004)
