"""Каменный аул: зал Аварии, Казикумуха, Кайтага, Тарков, Илису и Джара. Знание: znaniya/gorcy.md. Камень в саже, крыша на брёвнах с дырой, очаг с котлом посреди, столб-дерево за правителем.  HALL=hall_aul.py [DVOR=tarki|jar] python3 ../lyudi/dvor/divan.py 720 405 6 proba.png"""
import os, math, random, numpy as np
_a = open(HERE + 'hall.py').read(); exec(compile(_a[_a.index('\n') + 1:_a.index("if mode=='hall'")], 'hall', 'exec')); DVOR = os.environ.get('DVOR', '')
_h = open(HERE + 'hall_sirvan.py').read(); exec(compile(_h[_h.index('def truba('):_h.index('def nisha(')], 'sirvan', 'exec'))
R, B, Z = 3.9, 6.3, 2.72; HX, HY, HS = -.72, 3.35, .62; rn = random.Random(11); TX = 1.05   # дыра и очаг под ней, столб
BK = lambda u, d, z: (u, B + d, z); LF = lambda u, d, z: (-R - d, u, z); RT = lambda u, d, z: (R + d, u, z)
kam = [mat('kam%d' % i, c, r, 0, 1.1, 9, .45) for i, (c, r) in enumerate((((126, 112, 94), .85), ((104, 92, 78), .8), ((146, 130, 106), .88), ((58, 50, 44), .5), ((40, 35, 32), .42)))]; rast = mat('rastvor', (52, 45, 39), .95, 0, .8, 20, .3)
dub = mat('dub', (74, 46, 28), .5, 0, 1., 9, .5); dub2 = mat('dub2', (98, 64, 38), .55, 0, 1., 9, .5); brv = mat('brevno', (48, 34, 24), .45, 0, 1.2, 8, .5); ovch = mat('ovchina', (206, 190, 160), .95, 0, 0, 1, .15, None, .1); zhel = mat('zhel', (46, 44, 44), .45, .9, .5, 30, .3); med = mat('med2', (178, 92, 50), .30, 1, .35, 30, .25); fay = mat('fayans', (222, 220, 206), .2, 0, .1, 9, .08); sin_ = mat('sin', (40, 72, 128), .22, 0, .2, 14, .25)
def bx(T, u0, u1, d0, d1, z0, z1, m, b=.01): p, q = T(u0, d0, z0), T(u1, d1, z1); return box(*[min(x, y) for x, y in zip(p, q)], *[max(x, y) for x, y in zip(p, q)], m, b)
def kladka(T, u0, u1, z1, proem=()):   # кладка: камни рядами разной высоты, выпуклые лица, кверху чернее от дыма; proem — прямоугольники без камня
    S = [([], []) for _ in kam]; z = 0; quad([T(u0, .03, 0), T(u1, .03, 0), T(u1, .03, z1), T(u0, .03, z1)], rast) if not proem else None
    while z < z1 - .02:
        h = min(rn.choice((.13, .17, .20, .25, .30)), z1 - z); u = u0 - rn.uniform(0, .2)
        while u < u1:
            w = rn.uniform(.22, .62); a, b = max(u, u0), min(u + w, u1); u += w
            if b - a < .05 or any(a < p[1] and b > p[0] and z < p[3] and z + h > p[2] for p in proem): continue
            k = 3 + (rn.random() < (z + h - 1.5) * .6) if rn.random() < (z - .9) / 1.7 else rn.choice((0, 0, 1, 1, 2)); V, F = S[k]; n = len(V); g = .010; d = rn.uniform(.018, .060); j = lambda: rn.uniform(-.012, .012)
            V += [T(x, y, c) for x, y, c in ((a + g, .03, z + g), (b - g, .03, z + g), (b - g, .03, z + h - g), (a + g, .03, z + h - g))]; e = min(.03, h * .2); V += [T(x + j(), -d * .7, c + j()) for x, c in ((a + g + e, z + g + e), (b - g - e, z + g + e), (b - g - e, z + h - g - e), (a + g + e, z + h - g - e))]; m_ = ((a + b) / 2, z + h / 2); V.append(T(m_[0] + j(), -d, m_[1] + j()))
            F += [(n + i, n + (i + 1) % 4, n + 4 + (i + 1) % 4, n + 4 + i) for i in range(4)] + [(n + 4 + i, n + 4 + (i + 1) % 4, n + 8) for i in range(4)]
        z += h
    for (V, F), m in zip(S, kam):
        if V: o = ob('kladka', V, F, m); g = o.modifiers.new('b', 'BEVEL'); g.width = .010; g.segments = 2
# ---- пол: утоптанная земля, войлоки и овчины
quad([(-R - .4, -3, 0), (R + .4, -3, 0), (R + .4, B + .4, 0), (-R - .4, B + .4, 0)], mat('zemlya', (92, 72, 54), .95, 0, 1.2, 5, .35)); dav = imat('davagin', 'aul/davagin.png', .92, .35, .82); kai_ = imat('kaitag', 'aul/kaitag.png', .7, .25, .9); rez = imat('rezba', 'aul/rezba.png', .5, 1.2, 1.15)
def kover(m, cx, cy, w, h, a, z=.008):   # ковёр или войлок на полу: края чуть волной
    n, k = 24, 16; ca, sa = math.cos(a), math.sin(a); V = []; U = []
    for p in range(k + 1):
        for q in range(n + 1): u, v = (q / n - .5) * w, (p / k - .5) * h; u2 = u + .018 * math.sin(v * 5 + cx) * (abs(u) / w * 2); v2 = v + .018 * math.sin(u * 4 + cy) * (abs(v) / h * 2); V.append((cx + u2 * ca - v2 * sa, cy + u2 * sa + v2 * ca, z + .005 + .005 * math.sin(u * 7 + v * 3))); U.append((q / n, p / k))
    return ob('kover', V, [(p * (n + 1) + q, p * (n + 1) + q + 1, (p + 1) * (n + 1) + q + 1, (p + 1) * (n + 1) + q) for p in range(k) for q in range(n)], m, U, True)
kover(imat('vo1', 'aul/voylok1.png', .98, .2, .95), -2.45, 3.0, 2.9, 1.9, 1.5); kover(imat('vo2', 'aul/voylok2.png', .98, .2, .8), 1.75, 1.75, 2.7, 1.7, -.06, .012); kover(dav, 1.35, 3.62, 2.7, 1.66, -.03, .022)
# ---- стены
[quad([(s_ * (R + .035), B - .3, 0), (s_ * (R + .035), B + .3, 0), (s_ * (R + .035), B + .3, Z + .3), (s_ * (R + .035), B - .3, Z + .3)], rast) for s_ in (-1, 1)]; [quad([(s_ * (R + .05), -3, Z - .06), (s_ * (R + .05), B + .3, Z - .06), (s_ * (R + .05), B + .3, Z + .4), (s_ * (R + .05), -3, Z + .4)], rast) for s_ in (-1, 1)]; quad([(-R - .4, B + .034, 0), (R + .4, B + .034, 0), (R + .4, B + .034, Z + .3), (-R - .4, B + .034, Z + .3)], rast); kladka(BK, -R, R, Z); kladka(RT, -3, B, Z); W0 = (2.35, 3.95, .55, 2.15) if DVOR == 'tarki' else (2.9, 3.35, 1.25, 1.75); kladka(LF, -3, B, Z, (W0,))
for a, b, c, d in ((W0[0] - .08, W0[1] + .08, W0[3], W0[3] + .12), (W0[0] - .08, W0[1] + .08, W0[2] - .10, W0[2])): bx(LF, a, b, -.07, .30, c, d, dub2, .012)
for a, b, c, d in ((-3, W0[0], 0, Z), (W0[1], B, 0, Z), (W0[0], W0[1], 0, W0[2]), (W0[0], W0[1], W0[3], Z)): quad([LF(a, .03, c), LF(b, .03, c), LF(b, .03, d), LF(a, .03, d)], rast)
# ---- крыша: матица на столбе, брёвна в глубину, хворост; посреди дыра
def brus(x0, y0, x1, y1, z, r, m): L = math.hypot(x1 - x0, y1 - y0); n = 9; truba([(x0 + (x1 - x0) * i / n + rn.uniform(-.012, .012), y0 + (y1 - y0) * i / n + rn.uniform(-.012, .012), z + rn.uniform(-.008, .008)) for i in range(n + 1)], r, m)
brus(-R, 5.50, R, 5.50, Z - .13, .14, brv); brus(-R, HY + HS + .16, R, HY + HS + .16, Z - .10, .10, brv);
x = -R + .15
while x < R:
    r = rn.uniform(.060, .085)
    if abs(x - HX) < HS + r: brus(x, -3, x, HY - HS - .05, Z + .05, r, brv); brus(x, HY + HS + .05, x, B, Z + .05, r, brv)
    else: brus(x, -3, x, B, Z + .05, r, brv)
    x += rn.uniform(.30, .40)
hv_ = mat('hvorost', (62, 46, 32), .9, 0, 0, 1, .4)
for i in range(300):
    y = -1.2 + i * .0252
    for a, b in (((-R, HX - HS), (HX + HS, R)) if abs(y - HY) < HS + .03 else ((-R, R),)): truba([(a + (b - a) * t, y + rn.uniform(-.02, .02), Z + .15 + rn.uniform(-.012, .012)) for t in (0, .3, .6, 1)], .0145, hv_)
[quad([(a, c, Z + .175), (b, c, Z + .175), (b, d, Z + .175), (a, d, Z + .175)], rast) for a, b, c, d in ((-R, R, -3, HY - HS), (-R, R, HY + HS, B), (-R, HX - HS, HY - HS, HY + HS), (HX + HS, R, HY - HS, HY + HS))]
for a, b, c, d in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)): x0, y0, x1, y1 = HX + a * HS, HY + b * HS, HX + c * HS, HY + d * HS; box(min(x0, x1) - .05, min(y0, y1) - .05, Z + .0, max(x0, x1) + .05, max(y0, y1) + .05, Z + .18, dub2, .015)   # сруб дымовой дыры
# ---- столб-дерево: толстый ствол, сверху широкая резная подушка с завитками, круги-солнца
def kontur(): 
    P = [(.30, 0), (.30, .12), (.235, .20), (.215, .9), (.225, 1.45), (.27, 1.66)]; P += [(.27 + .52 * t, 1.66 + .36 * t ** 1.8) for t in [i / 10 for i in range(1, 11)]]; c = (.79, 2.15); P += [(c[0] + .135 * math.sin(a), c[1] - .135 * math.cos(a)) for a in [i * .26 for i in range(1, 10)]]; P += [(.62, 2.30), (.62, Z - .25)]; return P
K = kontur(); Q = [(TX + a, b) for a, b in K] + [(TX - a, b) for a, b in K[::-1]]; n = len(Q); m2 = n // 2; y0, y1 = 5.36, 5.68
o = ob('stolb', [(a, y0, b) for a, b in Q] + [(a, y1, b) for a, b in Q], [(i, i + 1, n - 2 - i, n - 1 - i) for i in range(m2 - 1)] + [(n + i + 1, n + i, 2 * n - 1 - i, 2 * n - 2 - i) for i in range(m2 - 1)] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], dub); g = o.modifiers.new('b', 'BEVEL'); g.width = .016; g.segments = 2; g.limit_method = 'ANGLE'
truba([(TX + a * .90, y0 - .004, b) for a, b in K[3:-2]], .014, dub2); truba([(TX - a * .90, y0 - .004, b) for a, b in K[3:-2]], .014, dub2)
def solnce(x, z, r, y=y0):   # круг-солнце: обод, лучи из середины
    truba([(x + r * math.cos(a), y - .006, z + r * math.sin(a)) for a in [i * 6.28318 / 40 for i in range(40)]], .012, dub2, True); [truba([(x + r * (.16 + .74 * t) * math.cos(a + .55 * t), y - .004, z + r * (.16 + .74 * t) * math.sin(a + .55 * t)) for t in (0, .33, .66, 1)], .0085, dub2) for a in [i * 6.28318 / 12 for i in range(12)]]; sph(x, y - .004, z, r * .14, dub2)
solnce(TX, 1.98, .185); solnce(TX - .55, 2.18, .10); solnce(TX + .55, 2.18, .10); [truba([(TX + k * (.06 + .10 * abs(math.sin(z * 9))), y0 - .004, z) for z in [1.05 + .03 * i for i in range(22)]], .010, dub2) for k in (-1, 1)]
[box(TX - .60, 5.34, Z - .29, TX + .60, 5.70, Z - .24, dub2, .01)]
# ---- перегородка-ларь за столбом: дубовые доски, пояс резьбы, полки с медью
px0, px1, py = -.35, 3.86, 6.02
for i in range(9): w = (px1 - px0) / 9; a = px0 + i * w; box(a + .006, py, 0, a + w - .006, py + .07, 1.98, dub, .008); 0
quad([(px0, py - .012, .50), (px1, py - .012, .50), (px1, py - .012, .99), (px0, py - .012, .99)], rez, ((0, 0), (2.1, 0), (2.1, 1), (0, 1))); quad([(px0, py - .178, 1.985), (px1, py - .178, 1.985), (px1, py - .178, 2.19), (px0, py - .178, 2.19)], rez, ((0, .5), (4.6, .5), (4.6, 1), (0, 1)))
for z in (1.04, 1.50, 1.96): box(px0, py - .17, z, px1, py + .07, z + .045, dub2, .008)
blyudo = lambda x, z, r, m, y=py - .05: setattr(lathe([(0, 0), (r * .62, .0), (r * .70, .02), (r, .035), (r, .045), (r * .66, .032), (0, .014)], x, y, z, m, 1, 56), 'rotation_euler', (math.pi / 2 - .16, 0, 0))
for i, x in enumerate((-.10, .33, 1.78, 2.22, 2.68, 3.14, 3.58)): blyudo(x, 1.30, (.17, .19, .18, .20, .17, .19, .17)[i], (med, med, fay, med, med, fay, med)[i]); (blyudo(x, 1.74, .145, (fay, sin_, fay, med)[i % 4]) if i % 2 or DVOR == 'tarki' else lathe(JUG, x, py - .08, 1.545, (med, sin_)[i % 3 == 2], .58, 40))
# ---- место правителя: резной деревянный диван, овчина и ковёр
SX = TX - .05
if DVOR != 'jar': box(SX - .88, 4.72, .10, SX + .88, 5.34, .40, dub, .012); [box(SX + k * .86 - .05, 4.70, 0, SX + k * .86 + .05, 4.80, .72, dub2, .015) for k in (-1, 1)]; [box(SX + k * .86 - .035, 4.74, .62, SX + k * .86 + .035, 5.34, .70, dub2, .012) for k in (-1, 1)]; box(SX - .90, 5.28, .40, SX + .90, 5.34, 1.02, dub, .012); quad([(SX - .80, 4.715, .12), (SX + .80, 4.715, .12), (SX + .80, 4.715, .385), (SX - .80, 4.715, .385)], rez, ((0, 0), (1.55, 0), (1.55, 1), (0, 1))); quad([(SX - .86, 5.272, .46), (SX + .86, 5.272, .46), (SX + .86, 5.272, 1.0), (SX - .86, 5.272, 1.0)], rez, ((.25, 0), (1.05, 0), (1.05, 1), (.25, 1))); [sph(SX + k * .86, 4.75, .76, .055, dub2) for k in (-1, 1)]; pillow(SX, 5.02, .45, 1.66, .62, .13, mat('tyuf', (124, 30, 32), .9, 0, .5, 60, .25)); [pillow(SX + k * .60, 5.10, .60, .44, .30, .26, kai_, (-.35, 0, k * -.12)) for k in (-1, 1)]
def shkura(x, y, z, a, s, n=900):   # овчина: неровное пятно с прядями
    V = [(0, 0, 0)]; k = 40; pr = lambda t: s * (.42 + .10 * math.cos(2 * t) + .07 * abs(math.cos(2 * t + .8)) ** 4); tr = lambda u, v: (x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)); ob('shk', [(x, y, z + .012)] + [(*tr(pr(t) * 1.3 * math.cos(t), pr(t) * .85 * math.sin(t)), z + .004) for t in [i * 6.28318 / k for i in range(k)]], [(0, i + 1, (i + 1) % k + 1) for i in range(k)], ovch)
    cu = D.curves.new('pr', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .006; cu.bevel_resolution = 1; cu.materials.append(ovch)
    for _ in range(n):
        t, r = rn.uniform(0, 6.283), rn.random() ** .5; u, v = tr(pr(t) * 1.3 * r * math.cos(t), pr(t) * .85 * r * math.sin(t)); q = rn.uniform(0, 6.28); sp = cu.splines.new('POLY'); sp.points.add(3)
        for i, (d, h) in enumerate(((0, 0), (.014, .020), (.034, .022), (.048, .008))): sp.points[i].co = (u + d * math.cos(q + i * .3), v + d * math.sin(q + i * .3), z + .006 + h, 1); sp.points[i].radius = 1.2 - .28 * i
    o = D.objects.new('pryadi', cu); sc.collection.objects.link(o)
if DVOR != 'jar': shkura(SX + .15, 4.98, .525, .1, .95)
# ---- очаг: тёсаные камни, жар, дрова, огонь; котёл на цепи из дыры
for a, b, c, d in ((-.44, -.44, .44, -.33), (-.44, .33, .44, .44), (-.44, -.33, -.33, .33), (.33, -.33, .44, .33)): box(HX + a, HY + b, 0, HX + c, HY + d, .13, kam[1], .018)
_n = dict(globals()); _p = open(HERE + 'pole.py').read(); _k = _p.index('def shum('); exec(compile(_p[_k:_p.index('def teren(', _k)], 'shum', 'exec'), _n); exec(compile(open(HERE + 'veshi2.py').read(), 'veshi2', 'exec'), _n)   # свои имена отдельно, как в зале Ширвана
_n['ochag'](HX, HY, .006, .30, 5, 50, 120., .60, .046)   # тот же очаг, что в картинах событий: тлеющие поленья, угли в золе, пламя до дна котла
CZ = .80; lathe([(0, 0), (.10, .005), (.19, .05), (.235, .13), (.225, .22), (.205, .255), (.225, .275), (.215, .28), (.19, .25), (.20, .14), (0, .03)], HX, HY, CZ, med, 1, 56); truba([(HX + .215 * math.cos(a), HY, CZ + .26 + .20 * math.sin(a)) for a in [i * math.pi / 16 for i in range(17)]], .010, zhel)
i = 0; z = CZ + .46
while z < Z + .5: truba([(HX + (.020 * math.cos(a) if i % 2 else 0), HY + (0 if i % 2 else .020 * math.cos(a)), z + .030 + .034 * math.sin(a)) for a in [k * .5236 for k in range(12)]], .0065, zhel, True); z += .052; i += 1
# ---- скамеечки на трёх ногах, овчины
SK = [(x - .10 * math.sin(a), y + .10 * math.cos(a)) for x, y, a in ((-1.78, 4.72, .42), (-2.32, 3.80, .72), (-2.58, 2.65, .95), (2.35, 4.20, -.70))]
for i, (x, y) in enumerate(SK): a0 = i * .7; o = ob('sk', [(x + .24 * math.cos(a0 + k * 2.0944 + e), y + .24 * math.sin(a0 + k * 2.0944 + e), z) for z in (.22, .27) for k in range(3) for e in (-.25, .25)], [tuple(range(5, -1, -1)), tuple(range(6, 12))] + [(j, (j + 1) % 6, 6 + (j + 1) % 6, 6 + j) for j in range(6)], dub2); g = o.modifiers.new('b', 'BEVEL'); g.width = .012; g.segments = 2; [truba([(x + .17 * math.cos(a0 + k * 2.0944), y + .17 * math.sin(a0 + k * 2.0944), .23), (x + .22 * math.cos(a0 + k * 2.0944), y + .22 * math.sin(a0 + k * 2.0944), 0)], .024, dub2) for k in range(3)]; shkura(x, y, .27, a0, .50, 260)
[shkura(x, y, z, a, .95, 700) for x, y in ((2.50, 2.85), (1.27, 2.50)) for z, a in ((.03, .8), (.05, 1.5))]   # поэт и писец сидят на овчинах
quad([LF(y, -.07, z) for y, z in ((4.05, .85), (5.75, .85), (5.75, 2.05), (4.05, 2.05))], imat('vo3', 'aul/voylok2.png', .98, .2, .9)); bx(LF, 3.95, 5.85, -.10, -.04, 2.04, 2.09, dub2, .01)
# ---- слева на стене ружьё и сабля; у стены лари, медь
def ruzhyo(y, z, L=1.5, T=LF): truba([T(y, -.10, z), T(y + L * .74, -.10, z + .10)], .014, zhel); P = [(0, -.06), (.02, .07), (.30, .045), (L * .62, .085), (L * .62, .060), (.30, -.005)]; o = ob('lozha', [T(y - .30 + u, d, z - .03 + h) for d in (-.085, -.125) for u, h in P], [tuple(range(6)), tuple(range(11, 5, -1))] + [(i, 6 + i, 6 + (i + 1) % 6, (i + 1) % 6) for i in range(6)], dub2); [truba([T(y + u, -.13, z - .05 + h), T(y + u, -.07, z + .05 + h)], .012, bra) for u, h in ((.25, .03), (.60, .08))]
ruzhyo(4.25, 1.72); ruzhyo(4.35, 1.42, 1.35); truba([LF(4.05 + 1.05 * t, -.09, 1.16 - .16 * math.sin(3.0 * t)) for t in [i / 14 for i in range(15)]], .020, mat('nozhny', (36, 26, 22), .45, 0, .3, 40, .3)); [bx(LF, y, y + .05, -.16, .03, z, z + .05, dub2, .01) for y, z in ((4.3, 1.66), (5.1, 1.76), (4.4, 1.36), (5.1, 1.44), (4.2, 1.07), (4.95, 1.04))]
quad([(-3.55, B - .075, .98), (-1.15, B - .075, .98), (-1.15, B - .075, 2.34), (-3.55, B - .075, 2.34)], dav); box(-3.65, B - .11, 2.33, -1.05, B - .05, 2.38, dub2, .01); [blyudo(x, 1.72, q, m, B - .07) for x, q, m in ((-.78, .22, med),)]
quad([RT(y, -.07, z) for y, z in ((5.75, .75), (4.55, .75), (4.55, 2.25), (5.75, 2.25))], kai_); bx(RT, 4.45, 5.85, -.10, -.04, 2.24, 2.29, dub2, .01); ruzhyo(2.9, 1.62, 1.4, RT); ruzhyo(3.0, 1.92, 1.3, RT); blyudo(-.78, 2.12, .15, fay, B - .07)
box(-3.55, 5.55, 0, -1.55, 6.22, .55, dub, .015); quad([(-3.5, 5.543, .05), (-1.6, 5.543, .05), (-1.6, 5.543, .5), (-3.5, 5.543, .5)], rez, ((0, 0), (2, 0), (2, 1), (0, 1))); [lathe(p, x, y, .555, m, s, 48) for p, x, y, m, s in ((JUG, -3.2, 5.85, med, .9), (POT, -2.7, 5.9, fay, .8), (JUG, -2.1, 5.85, med, .75))]; lathe(JUG, 3.45, 5.55, 0, med, 1.15, 56); lathe(JUG, 3.10, 5.68, 0, med, .9, 56)
if DVOR == 'tarki':   # Тарки: проём на крыши уступами, ковры на стене и полу
    quad([LF(y, -.065, z) for y, z in ((.2, .5), (2.0, .5), (2.0, 2.1), (.2, 2.1))], imat('kovr2', 'baku/gel2.png', .95, .3, .8)); kr = mat('krysha', (150, 128, 98), .95, 0, .8, 6, .3)
    for i in range(26): y = rn.uniform(.5, 7); d = rn.uniform(5, 16); z = .9 - d * .10 + rn.uniform(0, .5); bx(LF, y * d / 6 - d * .3, y * d / 6 - d * .3 + 1.9, d, d + 1.7, z - 1.6, z, kr, .05)
PLACES = {'khan': (1.0, 4.90, 0, -.16), 'general': (-1.78, 4.72, 0, .42), 'bazaar': (-2.32, 3.80, 0, .72), 'bek': (-2.58, 2.65, 0, .95), 'petitioner': (-1.22, 5.35, 0, .25), 'heir': (2.05, 5.20, 0, -.30), 'ulema': (2.35, 4.20, 0, -.70), 'poet': (2.50, 2.85, .03, -.90), 'scribe': (1.27, 2.50, .03, -.72), 'guard2': (3.35, 5.1, 0, -.45)}
if DVOR == 'jar': PLACES['khan'] = (1.0, 4.45, .095, -.10)   # Джар: старшина в кругу, наравне с другими, на овчине, без дивана
pg = mat('pg', (196, 172, 124), .9, 0, .1, 20, .08)   # лист в руках писца
PEOPLE = 'lyudi_aul'; CAM = ((.05, -2.0, 1.78), (.0, 5.4, 1.30), 28); FOG = .030; EXP = .17; SKY = .35; BACK = B - .05
# лица читаются от огня (тёплый, снизу-сбоку) и от столба света (холодный, сверху); углы и потолок остаются тёмными
LIGHTS = [((.6, -1.4, 2.4), (.2, 5, .9), 30, 1.8, (1, .86, .70)), ((HX + .45, HY - .25, .80), (SX, 4.9, 1.45), 66, .30, (1, .66, .38)), ((HX - .35, HY - .2, .80), (-2.5, 3.6, 1.05), 42, .30, (1, .64, .36)), ((HX + .55, HY - .4, .85), (2.6, 3.5, 1.05), 72, .35, (1, .66, .38)), ((HX - .1, HY + .1, Z - .1), (-1.22, 5.35, 1.45), 26, .5, (.90, .94, 1)), ((HX + .3, HY - .1, Z - .1), (1.2, 4.9, 1.2), 30, .8, (.90, .94, 1)), ((-1.5, 1.2, 2.5), (-3.7, 4.6, 1.4), 16, .8, (1, .80, .56)), ((1.5, 1.2, 2.5), (3.7, 4.6, 1.4), 12, .8, (1, .80, .56))]
# ---- свет: столб дневного света из дыры, холоднее огня
sk = mat('sky', (226, 236, 255), 1, 0, 0, 1, 0, ((216, 230, 255), 2.2)); q_ = quad([(-R - 4, -3, -3), (-R - 4, B + 3, -3), (-R - 4, B + 3, 5), (-R - 4, -3, 5)] if DVOR != 'tarki' else [(-R - 26, -30, -9), (-R - 26, 40, -9), (-R - 26, 40, 16), (-R - 26, -30, 16)], sk); q_.visible_shadow = False
sp = D.lights.new('luch', 'SPOT'); sp.energy = 5200; sp.color = (.86, .93, 1); sp.spot_size = .42; sp.spot_blend = .25; sp.shadow_soft_size = .10; o = D.objects.new('luch', sp); sc.collection.objects.link(o); o.location = (HX - .55, HY - .25, Z + 2.2); o.rotation_euler = (Vector((HX + .35, HY + .30, 0)) - o.location).to_track_quat('-Z', 'Y').to_euler()
# ---- сам столб света виден в дыму: воздух под дырой гуще
def dym(d):
    m = D.materials.new('dym'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); o_ = t.nodes.new('ShaderNodeOutputMaterial'); v = t.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Density'].default_value = d; v.inputs['Anisotropy'].default_value = .2; t.links.new(v.outputs[0], o_.inputs['Volume']); return m
for q in range(5): a, h_ = (HS - .06) * (1 - .16 * q), .66 * (1 - .17 * q); ob('dym', [(HX + x * a, HY + y * a, Z + .1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [(HX + .42 + x * h_, HY + .34 + y * h_, .05) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(3, 2, 1, 0), (4, 5, 6, 7)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], dym(.022))
import sys; sys.path.insert(0, HERE + '../../../../khanates-team/tools'); import metal; metal.vklyuchi(sc)
wd=D.worlds.new
