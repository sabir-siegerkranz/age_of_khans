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
    lea = mat('kozhr', (70, 30, 20), .5, 0, .5, 60, .3); st = mat('zhel', (120, 114, 106), .36, 1, .45, 40, .3); X, Y = .50, .78   # кабада: железный лук, вместо тетивы цепь с кольцами
    B = [(X + .56 * math.sin(t), Y + .30 * math.cos(t) - .02, .030) for t in [-1.32 + 2.64 * i / 24 for i in range(25)]]; curve(B, .0165, st); curve([(X - .07, Y + .275, .030), (X, Y + .282, .030), (X + .07, Y + .275, .030)], .026, lea); a, b = B[0], B[-1]; [ring(p[0], p[1] - .02, .026, .026, .007, st) for p in (a, b)]
    n = 22; C = [(a[0] + (b[0] - a[0]) * i / n, a[1] - .03 - .20 * math.sin(math.pi * i / n) + .012 * math.sin(i * 2.1), .022) for i in range(n + 1)]
    for i in range(n): u, v = C[i], C[i + 1]; ring((u[0] + v[0]) / 2, (u[1] + v[1]) / 2, .020, .026, .0062, st, (0 if i % 2 else 1.1, 0, math.atan2(v[1] - u[1], v[0] - u[0])), 1.3)
    [ring((C[i][0] + C[i + 1][0]) / 2, C[i][1] - .035, .016, .036, .005, bra, (.25, 0, i * 1.1)) for i in range(3, n - 2, 4)]
    kz = mat('shtany', (126, 40, 30), .9, 0, .7, 90, .25); nit = [mat('nit%d' % i, c, .8, 0, .3, 90, .2) for i, c in enumerate(((222, 178, 78), (36, 92, 112), (214, 200, 166)))]   # толстые шерстяные штаны борца до колен: пояс, обе штанины врозь
    sx, sy, sa = .16, -.06, .16; c, q = 1.25 * math.cos(sa), 1.25 * math.sin(sa); G = lambda u, v, h=0: (sx + v * c + u * q, sy - u * c + v * q, .010 + h); fc = lambda s, u: s * (.100 + .150 * u ** 1.4); hw = lambda u: .104 + .030 * math.sin(math.pi * min(1, u * 1.1)) * (u > .0) - .012 * u
    def Hh(s, u, w): return .060 * max(0, 1 - abs(w) ** 2.6) ** .6 * (.75 + .25 * math.sin(math.pi * u)) + .007 * math.sin(u * 26 + 4 * w * s) * (1 - w * w) + .006 * math.sin(w * 9 + u * 11) * (1 - w * w)
    V_ = lambda s, u, w, h=0: G(.56 * u, fc(s, u) + w * hw(u), max(0, Hh(s, u, w)) + h)
    for s in (-1, 1):
        k, l = 44, 22; ob('shtan', [V_(s, i / k, -1 + 2 * j / l) for i in range(k + 1) for j in range(l + 1)], [(i * (l + 1) + j, (i + 1) * (l + 1) + j, (i + 1) * (l + 1) + j + 1, i * (l + 1) + j + 1) for i in range(k) for j in range(l)], kz, None, True)
        for u, m, r in ((.90, 0, .006), (.94, 1, .008), (.98, 0, .006), (.84, 2, .004)): curve([V_(s, u, -.97 + 1.94 * i / 24, .002) for i in range(25)], r, nit[m])   # кайма у колена
        for n_, (u0, m) in enumerate(((.26, 0), (.44, 1), (.62, 0))): [curve([V_(s, u0 + .075 * e * a, .30 * e * b, .003) for a, b in ((1, 0), (.5, .5), (0, 1), (-.5, .5), (-1, 0), (-.5, -.5), (0, -1), (.5, -.5))], .0042, nit[(m + k_) % 3], True) for k_, e in enumerate((1, .5))]   # вышивка: ромбы в ряд по штанине
        [curve([V_(s, .14 + .62 * i / 24, .62 * e + .03 * math.sin(i * 1.57), .003) for i in range(25)], .0032, nit[0]) for e in (-1, 1)]
    for u, m, r in ((.0, 2, .016), (.05, 2, .006), (.09, 1, .005)): curve([V_(-1, u, -.97 + 1.94 * i / 16, .003) for i in range(17)] + [V_(1, u, -.90 + 1.87 * i / 16, .003) for i in range(17)], r, nit[m])   # пояс и шнур
    curve([G(-.02, -.02, .07), G(.06, -.05, .07), G(.12, -.02, .065), G(.17, -.07, .06)], .007, rope); curve([G(-.02, .02, .07), G(.05, .05, .07), G(.10, .03, .065), G(.15, .08, .06)], .007, rope); lamp(-.06, 1.06, .004)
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
    curve([W(.20, -.03, .325), W(.24, -.13, .318), W(.27, -.225, .27), W(.275, -.285, .19)], .006, rope); o = lathe([(0, -.008), (.040, -.008), (.046, 0), (.040, .008), (.030, .006), (.028, .010), (0, .010)], 0, 0, 0, svin, 1.05, 40); lezhit(o, W(.257, -.292, .205), (q * .9, -c * .9, .25))   # свинцовая пломба на шнуре
    for i, (x, y, k, z) in enumerate(((-.74, .02, .25, .004), (-.50, -.10, .10, .004), (-.64, -.04, .60, .078))): pasma(x, y, z, k, silk_((0, 1, 2)[i]), i)
    sheet(.06, -.30, .006, -.10, .66, .46, 'tx_proshenie.png', .035); surguc(.25, -.44, .026, .036); kolokol(.46, .10, .012, (-.10, .06, 1), bz, .80); lamp(.10, .98, .004)
