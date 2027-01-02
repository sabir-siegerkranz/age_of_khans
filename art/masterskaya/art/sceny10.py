# Пехлеван и армянские купцы (события zorxana, armenians).
def lezhit(o, p, d, z=0):   # положить точёную вещь осью вдоль d
    v = Vector(d).normalized(); o.location = p; o.rotation_euler = (0, math.acos(max(-1, min(1, v.z))), math.atan2(v.y, v.x)); return o
def zorxana():   # пехлеван: на утоптанном полу зорханы две булавы, железный лук с цепью и кожаные штаны с вышивкой
    global CAM, TGT; CAM, TGT = (.40, -2.00, 1.26), (.30, .12, .06)
    quad([(-5, -1.55, 0), (6, -1.55, 0), (6, 6, 0), (-5, 6, 0)], mat('glina', (134, 96, 62), .95, 0, .9, 3.2, .30)); kir = [mat('kir%d' % i, c, .9, 0, .7, 14, .3) for i, c in enumerate(((150, 84, 50), (128, 70, 44), (166, 100, 62)))]; gl = [mat('glaz%d' % i, c, .18, 0, .1, 30, .15) for i, c in enumerate(((24, 112, 128), (196, 154, 62), (22, 52, 104)))]
    A = [(-3.2, .8), (-1.5, 1.62), (1.5, 1.62), (3.2, .7)]   # край ямы: гранёная стенка в три кирпича, верхний ряд изразцовый
    for (x0, y0), (x1, y1) in zip(A, A[1:]):
        L = math.hypot(x1 - x0, y1 - y0); c, q = (x1 - x0) / L, (y1 - y0) / L; n = int(L / .27)
        for r in range(4):
            for i in range(n):
                u0, u1 = (i + .03) * L / n, (i + .97) * L / n; z0, z1 = r * .105 + .004, r * .105 + .100; w = .30; m = gl[(i % 2) * (1 + (i // 2) % 2)] if r == 3 else kir[(i * 7 + r * 5) % 3]; P = [(x0 + u * c - v * q, y0 + u * q + v * c, z) for z in (z0, z1) for u, v in ((u0, 0), (u1, 0), (u1, w), (u0, w))]
                ob('kirp', P, [(0, 1, 5, 4), (4, 5, 6, 7), (1, 2, 6, 5), (3, 0, 4, 7), (2, 3, 7, 6)], m)
    der = mat('mil', (128, 74, 38), .42, 0, .35, 9, .4); der2 = mat('mil2', (92, 48, 26), .42, 0, .35, 9, .4)   # булавы: толстое тело, тонкая рукоять с шариком
    M_ = [(0, 0), (.098, 0), (.110, .012), (.120, .10), (.124, .28), (.112, .46), (.078, .58), (.036, .645), (.026, .68), (.025, .82), (.034, .845), (.036, .87), (.022, .895), (0, .90)]
    for p, d, m in (((-.90, .60, .122), (1, -.10, -.055), der), ((-.92, -.02, .122), (1, .22, -.055), der2)):
        lezhit(lathe(M_, 0, 0, 0, m, 1, 56), p, d); D_ = Vector(d).normalized()
        for t, r in ((.09, .1205), (.12, .1215), (.40, .1185), (.43, .1165)): k = Vector(p) + D_ * t; ring(k.x, k.y, k.z, r, .0042, bra, (0, math.acos(D_.z), math.atan2(D_.y, D_.x)))
    lea = mat('kozhr', (70, 30, 20), .5, 0, .5, 60, .3); st = mat('zhel', (120, 114, 106), .36, 1, .45, 40, .3); X, Y, k_ = .46, .74, .74   # кабада: железный лук, вместо тетивы цепь с кольцами
    B = [(X + .56 * k_ * math.sin(t), Y + .34 * k_ * math.cos(t), .030) for t in [-1.40 + 2.80 * i / 30 for i in range(31)]]; curve(B, .0160, st, taper=lambda t: .72 + .45 * math.sin(math.pi * t)); curve(B[13:18], .025, lea); a, b = B[0], B[-1]
    for p in (a, b): sph(*p, .024, st, .9); ring(p[0], p[1] - .026, .026, .0185, .0062, st, (.35, 0, 0))   # проушины на концах: в них продеты крайние звенья
    n = 17; C = [(a[0] + (b[0] - a[0]) * i / n, a[1] - .030 - .165 * math.sin(math.pi * i / n) ** .8 + .008 * math.sin(i * 2.1) * math.sin(math.pi * i / n), .018) for i in range(n + 1)]
    [zveno(C[i], C[i + 1], st, .0058, 0 if i % 2 else 1.2) for i in range(n)]; [ring((C[i][0] + C[i + 1][0]) / 2, (C[i][1] + C[i + 1][1]) / 2 - .030, .012, .030, .0045, bra, (.22, 0, i * 1.1)) for i in range(2, n - 1, 3)]
    nit = [mat('nit%d' % i, c, .8, 0, .3, 90, .2) for i, c in enumerate(((222, 178, 78), (36, 92, 112), (214, 200, 166)))]; shtany(-.40, -.405, .004, .60, -.04, mat('shtany', (126, 38, 30), .95, 0, .5, 110, .22), mat('poyas', (36, 66, 84), .9, 0, .5, 120, .25), nit, rope); lamp(-.06, 1.06, .004)   # толстые штаны борца до колен лежат целиком: пояс, обе штанины
def sm10_(u): t = max(0, min(1, (u - .16) / .14)); return t * t * (3 - 2 * t)
def kolokol(x, y, z, d, m, s=1.):   # небольшой колокол стоит, видны плечо и ушко
    P = [(0, .300), (.040, .298), (.085, .280), (.104, .240), (.112, .17), (.126, .10), (.150, .045), (.176, .012), (.178, 0), (.166, 0), (.140, .040), (.112, .10), (.098, .17), (.090, .23), (.070, .262), (0, .272)]; o = lezhit(lathe(P, 0, 0, 0, m, s, 72), (x, y, z), d); D_ = Vector(d).normalized(); O = Vector((x, y, z))
    for t, r in ((.030, .166), (.072, .140), (.205, .1115), (.222, .1090)): k = O + D_ * t * s; ring(k.x, k.y, k.z, r * s, .0036 * s, m, (0, math.acos(D_.z), math.atan2(D_.y, D_.x)))
    k = O + D_ * .325 * s; ring(k.x, k.y, k.z, .034 * s, .011 * s, m, (math.pi / 2, 0, math.atan2(D_.y, D_.x))); g = O + D_ * .26 * s; e = O - D_ * .010 * s + Vector((0, 0, .060 * s)); rod(g, e, .009 * s, iron, .012 * s); sph(e.x, e.y, e.z, .030 * s, iron)
def armenians():   # прошение купцов: тюк шёлка с пломбой, письмо и небольшой колокол
    stol('baku/carpet1.png', 'baku/carpet2.png'); pillow(-1.0, 2.5, .2, 1.5, .7, .5, velb); holst = holst_mat('holst', (184, 152, 108), 150, 210); svin = mat('svinec', (128, 128, 132), .42, 1, .4, 30, .25); bz = mat('bronza', (176, 118, 52), .30, 1, .5, 30, .35)
    global CAM, TGT; CAM, TGT = (.42, -1.92, 1.24), (.32, .12, .08); a = .16; c, q = math.cos(a), math.sin(a); bx, by = -.50, .56; W = lambda u, v, h: (bx + u * c - v * q, by + u * q + v * c, h)
    def T(u, t):   # мягкий тюк: осел на пол, бока провисли, верёвки врезались
        e = max(0, 1 - abs(u / .45) ** 5) ** .42; pin = 1 - .13 * math.exp(-((u + .20) / .034) ** 2) - .13 * math.exp(-((u - .20) / .034) ** 2); w = abs(math.sin(t)) ** .42 * (1 if math.sin(t) > 0 else -1); v = abs(math.cos(t)) ** .42 * (1 if math.cos(t) > 0 else -1)
        h = .165 + .165 * w; bel = 1 + .20 * math.exp(-((h - .09) / .09) ** 2); sag = .012 * math.cos(u * 14.5) ** 2 * max(0, w); wr = sum(.019 * math.exp(-abs(u - g) / .060) * (.45 - abs(math.sin(t * 5.5 + 9 * abs(u - g) + 1.3 * math.sin(2 * t + 9 * g) + 3 * g)) ** .6) for g in (-.20, .20)) + .007 * math.exp(-((t - 2.72) / .035) ** 2) + .010 * max(0, abs(u) - .30) / .15 * math.sin(t * 11)
        return W(u, (.235 * bel * v * e + wr) * pin, max(.004, (h - .165) * e * pin + .165 * (.55 + .45 * e) + .012 * math.sin(u * 5 + 1) * max(0, w) - sag + wr))
    m_, k = 120, 144; D_ = [(Vector(T(0, 6.2832 * (j + 1) / k)) - Vector(T(0, 6.2832 * j / k))).length for j in range(k)]; Lk = [sum(D_[:j]) / sum(D_) for j in range(k)]; ob('tyuk', [T(-.45 + .90 * i / m_, 6.2832 * j / k) for i in range(m_ + 1) for j in range(k)], [(i * k + j, (i + 1) * k + j, (i + 1) * k + (j + 1) % k, i * k + (j + 1) % k) for i in range(m_) for j in range(k)], holst, [(i / m_, 1 - abs(2 * Lk[j] - 1)) for i in range(m_ + 1) for j in range(k)], True)
    nit = mat('suro', (120, 88, 52), .95, 0, .5, 90, .3); [curve([tuple(Vector(T(u + e * .006, 2.72 + e * .085)) + Vector((-q * -.004, -.004, .004))) for e in (-1, -.3, .3, 1)], .0026, nit) for u in [-.40 + .029 * i for i in range(28)] if min(abs(u - .2), abs(u + .2)) > .03]   # шов через край грубой ниткой
    ko = lambda P, h=.007: [(x + (x - bx) * .012, y + (y - by) * .035, z + h) for x, y, z in P]
    for u in (-.20, .20): kanat(ko([T(u, -.75 + (4.65) * i / 60) for i in range(61)], .006), .0125, rope)
    kanat(ko([T(-.445 + .89 * i / 80, 1.72) for i in range(81)], .009), .0115, rope); sph(*(Vector(T(.20, 1.72)) + Vector((0, 0, .012))), .028, rope, .8)
    def na(u, t, e=0.): p = Vector(T(u, t)); n_ = (Vector(T(u + .004, t)) - p).cross(Vector(T(u, t + .01)) - p).normalized(); n_ = n_ if n_.dot(p - Vector(W(u, 0, .165))) > 0 else -n_; return p + n_ * e, n_   # точка на тюке и наружу
    for e in (-1, 1): curve([tuple(na(.20 + .004 * e + (.085 + .006 * e) * f, 1.78 + 1.13 * f, .007 + .004 * math.sin(3.1 * f))[0]) for f in [i / 14 for i in range(15)]], .0042, rope)   # шнур от узла по мешковине, в две нитки
    p, n_ = na(.285, 3.02, .009); o = lathe([(0, -.007), (.040, -.007), (.045, -.004), (.045, .003), (.041, .006), (.034, .006), (.032, .003), (0, .003)], 0, 0, 0, svin, .95, 56); lezhit(o, p, n_)   # плоская свинцовая пломба лежит на боку тюка: ободок и оттиск
    X = n_.cross(Vector((0, 0, 1))).normalized(); Y = X.cross(n_).normalized(); Y = Y if Y.z > 0 else -Y; Z_ = lambda a, b: tuple(p + X * a + Y * b + n_ * .0035); curve([Z_(.021 * math.cos(t), .021 * math.sin(t)) for t in [2 * math.pi * i / 24 for i in range(25)]], .0016, svin); [curve([Z_(*a), Z_(*b)], .0022, svin) for a, b in (((-.011, -.010), (.011, .010)), ((-.011, .010), (.011, -.010)), ((0, -.014), (0, .014)))]
    for e in (-1, 1): curve([tuple(p - Y * .038 + X * .006 * e), tuple(p - Y * .052 + X * .010 * e + n_ * .002), tuple(p - Y * .068 + X * .020 * e - n_ * .002)], .0040, rope)
    for i, (x, y, k, z) in enumerate(((-.74, .02, .25, .004), (-.50, -.10, .10, .004), (-.64, -.04, .60, .078))): pasma(x, y, z, k, silk_((0, 1, 2)[i]), i)
    sheet(.06, -.30, .006, -.10, .66, .46, 'tx_proshenie.png', .035); surguc(.25, -.44, .026, .036); kolokol(.28, .08, .012, (-.10, .06, 1), bz, .80); lamp(.10, .98, .004)
