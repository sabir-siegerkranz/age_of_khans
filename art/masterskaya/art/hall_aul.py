"""Каменный аул: зал Аварии, Казикумуха, Кайтага, Тарков, Илису и Джара. Знание: znaniya/gorcy.md. Камень в саже, крыша на брёвнах с дырой, очаг с котлом посреди, столб-дерево за правителем.  HALL=hall_aul.py [DVOR=tarki|jar] python3 ../lyudi/dvor/divan.py 720 405 6 proba.png"""
import os, math, random, numpy as np
_a = open(HERE + 'hall.py').read(); exec(compile(_a[_a.index('\n') + 1:_a.index("if mode=='hall'")], 'hall', 'exec')); DVOR = os.environ.get('DVOR', '')
_h = open(HERE + 'hall_sirvan.py').read(); exec(compile(_h[_h.index('def truba('):_h.index('def nisha(')], 'sirvan', 'exec'))
R, B, Z = 3.9, 6.3, 2.72; HX, HY, HS = -.72, 3.35, .46; rn = random.Random(11); TX = 1.05   # дыра и очаг под ней, столб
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
quad([(-R, -3, 0), (R, -3, 0), (R, B, 0), (-R, B, 0)], mat('zemlya', (92, 72, 54), .95, 0, 1.2, 5, .35)); [quad([(x0, y0, .008), (x1, y0, .008), (x1, y1, .008), (x0, y1, .008)], m) for x0, y0, x1, y1, m in ((-3.5, 1.0, -1.7, 4.9, mat('voylok', (112, 84, 60), .98, 0, .8, 60, .3)), (.25, .6, 3.5, 2.9, mat('voylok2', (132, 110, 84), .98, 0, .8, 60, .3)))]
quad([(-.05, 3.35, .014), (2.75, 3.35, .014), (2.75, 5.0, .014), (-.05, 5.0, .014)], imat('kovr', 'baku/gel2.png', .95, .3, .8), ((0, 0), (1, 0), (1, 1), (0, 1)))
# ---- стены
kladka(BK, -R, R, Z); kladka(RT, -3, B, Z); W0 = (2.35, 3.95, .55, 2.15) if DVOR == 'tarki' else (2.9, 3.35, 1.25, 1.75); kladka(LF, -3, B, Z, (W0,))
for a, b, c, d in ((W0[0] - .08, W0[1] + .08, W0[3], W0[3] + .12), (W0[0] - .08, W0[1] + .08, W0[2] - .10, W0[2])): bx(LF, a, b, -.07, .30, c, d, dub2, .012)
for a, b, c, d in ((-3, W0[0], 0, Z), (W0[1], B, 0, Z), (W0[0], W0[1], 0, W0[2]), (W0[0], W0[1], W0[3], Z)): quad([LF(a, .03, c), LF(b, .03, c), LF(b, .03, d), LF(a, .03, d)], rast)
# ---- крыша: матица на столбе, брёвна в глубину, хворост; посреди дыра
def brus(x0, y0, x1, y1, z, r, m): L = math.hypot(x1 - x0, y1 - y0); n = 9; truba([(x0 + (x1 - x0) * i / n + rn.uniform(-.012, .012), y0 + (y1 - y0) * i / n + rn.uniform(-.012, .012), z + rn.uniform(-.008, .008)) for i in range(n + 1)], r, m)
brus(-R, 5.50, R, 5.50, Z - .13, .14, brv); brus(-R, HY - HS - .16, R, HY - HS - .16, Z - .10, .10, brv); brus(-R, HY + HS + .16, R, HY + HS + .16, Z - .10, .10, brv); brus(-R, .7, R, .7, Z - .10, .10, brv)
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
for a, b, c, d in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)): x0, y0, x1, y1 = HX + a * HS, HY + b * HS, HX + c * HS, HY + d * HS; box(min(x0, x1) - .05, min(y0, y1) - .05, Z + .0, max(x0, x1) + .05, max(y0, y1) + .05, Z + .42, dub2, .015)   # сруб дымовой дыры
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
for i in range(9): w = (px1 - px0) / 9; a = px0 + i * w; box(a + .006, py, 0, a + w - .006, py + .07, 1.98, dub, .008); solnce(a + w / 2, .78, .13, py); truba([(a + .05, py - .004, .55), (a + w - .05, py - .004, .55)], .010, dub2)
for z in (1.04, 1.50, 1.98): box(px0, py - .17, z, px1, py + .07, z + .045, dub2, .008)
blyudo = lambda x, z, r, m, y=py - .05: setattr(lathe([(0, 0), (r * .62, .0), (r * .70, .02), (r, .035), (r, .045), (r * .66, .032), (0, .014)], x, y, z, m, 1, 56), 'rotation_euler', (math.pi / 2 - .16, 0, 0))
for i, x in enumerate((-.10, .33, 1.78, 2.22, 2.68, 3.14, 3.58)): blyudo(x, 1.30, (.17, .19, .18, .20, .17, .19, .17)[i], (med, med, fay, med, med, fay, med)[i]); (blyudo(x, 1.74, .145, (fay, sin_, fay, med)[i % 4]) if i % 2 or DVOR == 'tarki' else lathe(JUG, x, py - .08, 1.545, (med, sin_)[i % 3 == 2], .58, 40))
# ---- место правителя: резной деревянный диван, овчина и ковёр
SX = TX - .05
if DVOR != 'jar': box(SX - .88, 4.72, .10, SX + .88, 5.34, .40, dub, .012); [box(SX + k * .86 - .05, 4.70, 0, SX + k * .86 + .05, 4.80, .72, dub2, .015) for k in (-1, 1)]; [box(SX + k * .86 - .035, 4.74, .62, SX + k * .86 + .035, 5.34, .70, dub2, .012) for k in (-1, 1)]; box(SX - .90, 5.28, .40, SX + .90, 5.34, 1.02, dub, .012); [solnce(SX + u, .25, .095, 4.715) for u in (-.66, -.40, .40, .66)]; [sph(SX + k * .86, 4.75, .76, .055, dub2) for k in (-1, 1)]; pillow(SX, 5.02, .45, 1.66, .62, .13, mat('tyuf', (124, 30, 32), .9, 0, .5, 60, .25)); pillow(SX - .62, 5.12, .60, .40, .34, .22, mat('tyuf2', (46, 60, 92), .9, 0, .5, 60, .25), (-.2, 0, .1))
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
quad([(HX - .34, HY - .34, .03), (HX + .34, HY - .34, .03), (HX + .34, HY + .34, .03), (HX - .34, HY + .34, .03)], mat('zola', (96, 88, 80), 1, 0, .8, 30, .3)); zh = mat('zhar', (70, 26, 10), .9, 0, .5, 20, .3, ((255, 92, 24), 9)); [sph(HX + rn.gauss(0, .13), HY + rn.gauss(0, .13), .04 + rn.uniform(0, .04), rn.uniform(.018, .036), zh) for _ in range(40)]
for i in range(6): a = i * 1.047 + .3; rod_ = [(HX + .36 * math.cos(a), HY + .36 * math.sin(a), .07), (HX + .05 * math.cos(a), HY + .05 * math.sin(a), .20)]; truba(rod_, .034, brv)
_f = open(HERE + 'sceny7.py').read(); _i = _f.index('def plamya('); exec(compile(_f[_i:_f.index('\ndef ', _i + 5)], 'plamya', 'exec')); _v = open(HERE + 'veshi.py').read(); _i = _v.index('def curve('); exec(compile(_v[_i:_v.index('\ndef ', _i + 5)], 'curve', 'exec')); og = plamya(.06, .48); ro = random.Random(3)   # языки сходятся к середине, как у качагов
for i in range(15):
    a = i * 2.4; q = .030 * math.sqrt(i); x, y = HX + q * 1.3 * math.cos(a), HY + q * math.sin(a); h = (.50 - 2.3 * q) * ro.uniform(.55, 1.15); w = ro.uniform(.018, .05) * ro.choice((1, -1)); f = ro.uniform(4, 8); g = ro.uniform(0, 6)
    curve([(x + w * math.sin(f * t + g) * t ** .8 - (x - HX) * .5 * t, y + .5 * w * math.cos(f * t + g) * t, .09 + h * t) for t in [k / 18 for k in range(19)]], ro.uniform(.020, .036), og, taper=lambda t, g=g, f=f: max(.01, (1.3 * math.sin(math.pi * min(.999, .24 + .76 * t)) * (1 - .8 * t ** .7)) * (1 + .35 * math.sin(f * 2.3 * t + g))))
CZ = .74; lathe([(0, 0), (.10, .005), (.19, .05), (.235, .13), (.225, .22), (.205, .255), (.225, .275), (.215, .28), (.19, .25), (.20, .14), (0, .03)], HX, HY, CZ, med, 1, 56); truba([(HX + .215 * math.cos(a), HY, CZ + .26 + .20 * math.sin(a)) for a in [i * math.pi / 16 for i in range(17)]], .010, zhel)
i = 0; z = CZ + .46
while z < Z + .5: truba([(HX + (.020 * math.cos(a) if i % 2 else 0), HY + (0 if i % 2 else .020 * math.cos(a)), z + .030 + .034 * math.sin(a)) for a in [k * .5236 for k in range(12)]], .0065, zhel, True); z += .052; i += 1
# ---- скамеечки на трёх ногах, овчины
SK = ((-1.62, 2.75), (.50, 3.55))
for i, (x, y) in enumerate(SK): a0 = i * .7; o = ob('sk', [(x + .24 * math.cos(a0 + k * 2.0944 + e), y + .24 * math.sin(a0 + k * 2.0944 + e), z) for z in (.22, .27) for k in range(3) for e in (-.25, .25)], [tuple(range(5, -1, -1)), tuple(range(6, 12))] + [(j, (j + 1) % 6, 6 + (j + 1) % 6, 6 + j) for j in range(6)], dub2); g = o.modifiers.new('b', 'BEVEL'); g.width = .012; g.segments = 2; [truba([(x + .17 * math.cos(a0 + k * 2.0944), y + .17 * math.sin(a0 + k * 2.0944), .23), (x + .22 * math.cos(a0 + k * 2.0944), y + .22 * math.sin(a0 + k * 2.0944), 0)], .024, dub2) for k in range(3)]; shkura(x, y, .27, a0, .50, 260)
[shkura(x, y, z, a, .95, 700) for i, (x, y) in enumerate(((-2.15, 4.7), (-2.91, 3.7), (-2.58, 1.75), (2.23, 4.6), (2.72, 3.5), (2.59, 1.75), (0.13, 1.25)) + (((1.0, 4.45),) if DVOR == 'jar' else ())) for z, a in ((.03, i * .8), (.055, i * .8 + .7))]   # старейшины и кадий сидят на овчинах в два слоя
# ---- слева на стене ружьё и сабля; у стены лари, медь
def ruzhyo(y, z, L=1.5, T=LF): truba([T(y, -.10, z), T(y + L * .74, -.10, z + .10)], .014, zhel); P = [(0, -.06), (.02, .07), (.30, .045), (L * .62, .085), (L * .62, .060), (.30, -.005)]; o = ob('lozha', [T(y - .30 + u, d, z - .03 + h) for d in (-.085, -.125) for u, h in P], [tuple(range(6)), tuple(range(11, 5, -1))] + [(i, 6 + i, 6 + (i + 1) % 6, (i + 1) % 6) for i in range(6)], dub2); [truba([T(y + u, -.13, z - .05 + h), T(y + u, -.07, z + .05 + h)], .012, bra) for u, h in ((.25, .03), (.60, .08))]
ruzhyo(4.25, 1.72); ruzhyo(4.35, 1.42, 1.35); truba([LF(4.05 + 1.05 * t, -.09, 1.16 - .16 * math.sin(3.0 * t)) for t in [i / 14 for i in range(15)]], .020, mat('nozhny', (36, 26, 22), .45, 0, .3, 40, .3)); [bx(LF, y, y + .05, -.16, .03, z, z + .05, dub2, .01) for y, z in ((4.3, 1.66), (5.1, 1.76), (4.4, 1.36), (5.1, 1.44), (4.2, 1.07), (4.95, 1.04))]
blyudo(-2.55, 1.55, .30, med, B - .07); blyudo(-1.75, 1.72, .22, med, B - .07); blyudo(-3.25, 1.78, .18, fay, B - .07)
box(-3.55, 5.55, 0, -1.55, 6.22, .55, dub, .015); [solnce(x, .29, .16, 5.545) for x in (-3.15, -2.55, -1.95)]; [lathe(p, x, y, .555, m, s, 48) for p, x, y, m, s in ((JUG, -3.2, 5.85, med, .9), (POT, -2.7, 5.9, fay, .8), (JUG, -2.1, 5.85, med, .75))]; lathe(JUG, 3.45, 5.55, 0, med, 1.15, 56); lathe(JUG, 3.10, 5.68, 0, med, .9, 56)
if DVOR == 'tarki':   # Тарки: проём на крыши уступами, ковры на стене и полу
    quad([LF(y, -.065, z) for y, z in ((.2, .5), (2.0, .5), (2.0, 2.1), (.2, 2.1))], imat('kovr2', 'baku/gel2.png', .95, .3, .8)); kr = mat('krysha', (150, 128, 98), .95, 0, .8, 6, .3)
    for i in range(26): y = rn.uniform(.5, 7); d = rn.uniform(5, 16); z = .9 - d * .10 + rn.uniform(0, .5); bx(LF, y * d / 6 - d * .3, y * d / 6 - d * .3 + 1.9, d, d + 1.7, z - 1.6, z, kr, .05)
PLACES = {'khan': (1.0, 4.98, 0.525, -0.08), 'general': (-2.15, 4.7, 0.075, 0.6), 'bazaar': (-2.91, 3.7, 0.075, 0.95), 'bek': (-2.58, 1.75, 0.075, 1.2), 'petitioner': (-1.38, 5.25, 0, 0.45), 'heir': (2.23, 4.6, 0.075, -0.55), 'ulema': (2.72, 3.5, 0.075, -0.95), 'poet': (2.59, 1.75, 0.075, -1.15), 'scribe': (0.13, 1.25, 0.075, -0.9), 'guard1': (-3.65, 4.15, 0, 0.5), 'guard2': (3.62, 4.3, 0, -0.5)}
if DVOR == 'jar': PLACES['khan'] = (1.0, 4.45, .095, -.10)   # Джар: старшина в кругу, наравне с другими, на овчине, без дивана
pg = mat('pg', (196, 172, 124), .9, 0, .1, 20, .08)   # лист в руках писца
PEOPLE = 'lyudi_aul'; CAM = ((.10, -2.62, 1.70), (.0, 5.4, 1.30), 27); FOG = .030; EXP = .1; SKY = .35; BACK = B - .05
# лица читаются от огня (тёплый, снизу-сбоку) и от столба света (холодный, сверху); углы и потолок остаются тёмными
LIGHTS = [((.6, -1.4, 2.3), (.4, 5, 1.0), 20, 1.6, (1, .86, .70)), ((HX + .45, HY - .1, .75), (SX, 4.9, 1.25), 60, .30, (1, .60, .30)), ((HX - .35, HY - .1, .75), (-2.6, 3.6, .95), 34, .30, (1, .58, .28)), ((HX + .55, HY - .3, .80), (2.7, 3.4, .95), 40, .35, (1, .60, .30)), ((HX, HY - .1, Z - .05), (HX + .6, HY + .6, .6), 30, .8, (.84, .92, 1))]
# ---- свет: столб дневного света из дыры, холоднее огня
sk = mat('sky', (226, 236, 255), 1, 0, 0, 1, 0, ((216, 230, 255), 2.2)); q_ = quad([(-R - 4, -3, -3), (-R - 4, B + 3, -3), (-R - 4, B + 3, 5), (-R - 4, -3, 5)] if DVOR != 'tarki' else [(-R - 26, -30, -9), (-R - 26, 40, -9), (-R - 26, 40, 16), (-R - 26, -30, 16)], sk); q_.visible_shadow = False
sp = D.lights.new('luch', 'SPOT'); sp.energy = 2600; sp.color = (.86, .93, 1); sp.spot_size = .42; sp.spot_blend = .25; sp.shadow_soft_size = .10; o = D.objects.new('luch', sp); sc.collection.objects.link(o); o.location = (HX - .55, HY - .25, Z + 2.2); o.rotation_euler = (Vector((HX + .35, HY + .30, 0)) - o.location).to_track_quat('-Z', 'Y').to_euler()
wd=D.worlds.new
