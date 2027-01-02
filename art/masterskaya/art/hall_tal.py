"""Галерея в лесу: зал Талыша и Гиляна. Знание: znaniya/kaspij.md, «Зал». Слева и за углом дома столбы, низкий край рисовой соломы, дождь и мокрый лес в нескольких шагах; справа стена дома с нишами. STENA=gil — белая стена с росписью, зеркалами и мотками шёлка; без неё — глина, ниши в белой кайме, ружья и кинжалы Талыша. HALL=hall_tal.py python3 ../lyudi/dvor/divan.py 720 405 8 proba.png"""
import os, math, random, numpy as np
_a = open(HERE + 'hall.py').read(); exec(compile(_a[_a.index('\n') + 1:_a.index("if mode=='hall'")], 'hall', 'exec')); GIL = os.environ.get('STENA') == 'gil'
def iz(f, a, z): s = open(HERE + f).read(); i = s.index(a); exec(compile(s[i:s.index(z, i + 5)], f, 'exec'), globals())
iz('hall_sirvan.py', 'def truba(', 'def nisha('); iz('veshi.py', 'def curve(', '\ndef '); iz('hall_aul.py', 'def kover(', 'kover(imat'); iz('hall_pleten.py', 'def setka(', '\n')
RL, RR, B, ZE, SK = 3.75, 4.35, 5.7, 2.80, .42; WX = -.98; rn = random.Random(44); rs_ = np.random.RandomState(44)   # столбы слева, стена справа и сзади, высота края крыши, уклон; WX — угол дома
SZ = lambda x, y: ZE + SK * min(B + .75 - y, x + RL + .65)
wall = mat('stena', (232, 224, 204) if GIL else (178, 136, 96), .95, 0, .8, 7, .10 if GIL else .22); kaim = mat('kaima', (236, 228, 208), .9, 0, .5, 20, .06); zherd = mat('zherd', (134, 98, 62), .7, 0, .9, 12, .35); tes = mat('tes', (112, 72, 42), .55, 0, .9, 9, .4); zhel = mat('zhel', (84, 84, 88), .35, .9, .4, 40, .3); ser = mat('serebro', (200, 194, 180), .26, 1, .35, 40, .15); kozha = mat('kozha', (96, 44, 26), .5, 0, .4, 30, .3)
tma = mat('tma', (70, 52, 30), 1, 0, .6, 12, .4); far = mat('fayans', (226, 222, 206), .15, 0, .1, 9, .06); gol = mat('goluboy', (44, 112, 140), .15, 0, .1, 9, .2); krem = mat('krem', (214, 190, 142), .9, 0, .4, 60, .2)
cin = imat('cin', 'tal/cinovka.png', .55, .5, .95); kv = imat('kv', 'tal/kover.png', .95, .3, .95); kv2 = imat('kv2', 'tal/kover2.png', .95, .3, .95); jj = imat('jj', 'tal/jejim.png', .8, .3, 1.); jj2 = imat('jj2', 'tal/jejim2.png', .8, .3, 1.); shk = imat('shk', 'tal/shelk.png', .45, .15, 1.05)
# ---- пол: доски на брёвнах, циновки полосами, ковры
quad([(-RL - .30, -3, -.02), (RR, -3, -.02), (RR, B + .40, -.02), (-RL - .30, B + .40, -.02)], tes)
for i in range(4): x0 = -RL + .10 + i * 2.02; quad([(x0, -2.5, .004 + .001 * (i % 2)), (x0 + 1.99, -2.5, .004), (x0 + 1.99, B + .12, .004), (x0, B + .12, .004)], cin, ((0, 0), (1, 0), (1, 6.1), (0, 6.1)))
for y in np.arange(-2.5, B + .5, .24): box(-RL - .36, y, -.08, -RL + .06, y + .23, -.004, tes, .006)
for x in np.arange(-RL - .3, WX, .24): box(x, B + .14, -.08, x + .23, B + .46, -.004, tes, .006)
kover(kv, .72, 3.02, 3.25, 1.80, 0, .010) if 0 else None
def kover_d(m, cx, cy, w, h, a, z):   # узор вдоль: длинная сторона ткани идёт по ширине кадра
    kover(m, cx, cy, h, w, a + math.pi / 2, z)
kover_d(kv, .70, 2.95, 3.35, 1.95, .02, .010); kover_d(kv2, -2.20, 3.10, 2.3, 1.75, .12, .008); kover_d(kv2, 3.25, 3.05, 2.3, 1.75, -.10, .012)
# ---- стена дома: ниши под стрельчатой аркой, у каждой кайма
NI = [(-.42, .27, 1.02, 1.72, 2.06, .24), (.75, .56, .30, 1.78, 2.34, .22), (2.26, .34, 1.02, 1.74, 2.14, .24), (3.38, .34, 1.02, 1.74, 2.14, .24)]; ZT = SZ(0, B) + .1
ark = lambda u, zs, zt: zs + (zt - zs) * (1 - abs(u) ** 1.9) ** .62
def stena():
    V, F = [], []; X = np.arange(WX, RR + .15, .02)
    nr = lambda x, z: .012 * math.sin(x * 2.3 + z) + .009 * math.sin(z * 4.1 + x * 1.7) + .006 * math.sin(x * 9 + z * 7)
    for x0, x1 in zip(X[:-1], X[1:]):
        m = (x0 + x1) / 2; ni = next((q for q in NI if abs(m - q[0]) < q[1]), None); kol = [(0, ZT)] if ni is None else [(0, ni[2]), (ark((m - ni[0]) / ni[1], ni[3], ni[4]), ZT)]
        for a, b in kol:
            n = max(1, int((b - a) / .10)); k = len(V)
            for j in range(n + 1): z = a + (b - a) * j / n; V.extend([(x0, B - nr(x0, z), z), (x1, B - nr(x1, z), z)])
            F.extend([(k + 2 * j, k + 2 * j + 1, k + 2 * j + 3, k + 2 * j + 2) for j in range(n)])
    ob('stena', V, F, wall, None, True)
    for i, (c, h, z0, zs, zt, dp) in enumerate(NI):
        Q = [(c - h, z0)] + [(c + h * u, ark(u, zs, zt)) for u in -np.cos(np.linspace(0, math.pi, 41))] + [(c + h, z0)]; n = len(Q); P = [(x, B - .02, z) for x, z in Q] + [(x, B + dp, z) for x, z in Q]; ob('otkos', P, [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], kaim)
        dno = imat('ros%d' % i, 'tal/rospis%d.png' % (1 + i % 2), .9, .1, 1.) if GIL and i in (0, 2) else mat('dno%d' % i, (150, 44, 40) if not GIL else (54, 92, 128), .95, 0, .4, 8, .2); quad([(c - h, B + dp, z0), (c + h, B + dp, z0), (c + h, B + dp, zt), (c - h, B + dp, zt)], dno)
        W = .085; O = [(c + (x - c) * (1 + W / h), z + (W if z > zs else 0) * ((z - zs) / (zt - zs) if z > zs else 0)) for x, z in Q]; O[0] = (O[0][0], z0 - W); O[-1] = (O[-1][0], z0 - W); I = list(Q); V = [(x, B - .034, z) for x, z in I] + [(x, B - .034, z) for x, z in O]; ob('kaima', V, [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], kaim); truba([(x, B - .030, z) for x, z in O], .013, kaim, True); truba([(x, B - .030, z) for x, z in I], .013, kaim, True)
        cr = mat('cvk%d' % i, (168, 46, 40) if i % 2 else (40, 88, 112), .9); [sph(x, B - .040, z, .014, cr, 1) for x, z in [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(I, O)][3:-3:3]]
stena(); box(WX - .02, B + .01, -.1, WX + .10, B + .30, ZT, wall, .02); box(WX + .06, B + .27, -.1, RR + .3, B + .36, ZT, wall, 0)
quad([(WX, B + .02, 0), (WX, B + 3.5, 0), (WX, B + 3.5, 3.2), (WX, B + .02, 3.2)], wall)   # бок дома уходит в лес
for s in (0, 1): z = (.86, .90)[s]; truba([(x, B - .035, z + .008 * math.sin(x * 5)) for x in np.linspace(WX + .02, RR, 40)], (.022, .012)[s], (kaim, mat('ohr', (168, 62, 40), .9))[s]) if 0 else None
setka(lambda u, v: (WX + .06 + (RR - WX - .08) * u, B - .045 - .006 * math.sin(u * 50), .02 + .80 * v), 120, 8, jj2, ((RR - WX) / 1.5, .8)); truba([(WX + .04, B - .06, .83), (RR, B - .06, .83)], .016, tes)   # полосатый джеджим по низу стены
g = setka(lambda u, v: (.75 + (-.5 + u) * 1.02, B + .13 - .012 * math.sin(u * 26) * v - .03 * v, 2.02 - 1.66 * v), 50, 30, shk, (1, 1)); truba([(.21, B + .11, 2.03), (1.29, B + .11, 2.03)], .014, bra)   # шёлк за спиной правителя
# ---- посуда и вещи в нишах
def ves(p, x, z, m, s): lathe(p, x, B + .09, z, m, s, 44)
ves(JUG, -.50, 1.02, bra, .62); ves(POT, -.28, 1.02, gol, .44); ves(JUG, 2.10, 1.02, cop, .78); ves(BOWL, 2.40, 1.02, far, .78); ves(JUG, 3.50, 1.02, gol, .70); ves(POT, 3.22, 1.02, bra, .70)
for i, m in enumerate((velb, och, velg)): pillow(2.40, B + .10, 1.22 + .05 * i, .01, .01, .01, m) if 0 else None
def blyudo(x, y, z, r, m): lathe([(0, .0), (r * .55, .002), (r * .72, .016), (r * .96, .026), (r, .032), (r * .97, .036), (r * .70, .024), (0, .012)], x, y, z, m, 1, 56).rotation_euler = (math.pi / 2 - .12, 0, 0)
if GIL:   # два зеркала в нишах и мотки шёлка-сырца на шесте
    zer = mat('zerk', (214, 222, 220), .04, 1, 0, 1, 0)
    for c, z, h, w in ((3.38, 1.62, .34, .24), (-.42, 1.62, .0, .0)):
        if h: quad([(c - w, B + .16, z - h), (c + w, B + .16, z - h), (c + w, B + .20, z + h), (c - w, B + .20, z + h)], zer); [truba([(c + a * w, B + .15 + .02 * (b + 1), z + b * h), (c + p * w, B + .15 + .02 * (q + 1), z + q * h)], .024, bra) for a, b, p, q in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1))]
def motok(x, y, z, L=.50, m=None):   # моток шёлка-сырца: петля нитей, перехвачена, блестит
    for k in range(26): a = rn.uniform(-1, 1); q = rn.uniform(.6, 1.); curve([(x + (.022 + .030 * math.sin(math.pi * t) * q) * s_ + .018 * a, y + .022 * rn.uniform(-1, 1), z - L * t * rn.uniform(.985, 1.0)) for s_, T in ((-1, np.linspace(0, 1, 8)), (1, np.linspace(1, 0, 8))) for t in T], .0065, m or syr, True, None, 1)
    truba([(x - .045, y - .03, z - .16), (x, y - .05, z - .165), (x + .045, y - .03, z - .16)], .012, red_)
syr = [mat('syrec%d' % i, c, .28, 0, 0, 1, .12, None, .1) for i, c in enumerate(((246, 226, 160), (238, 206, 120), (250, 238, 200)))]; red_ = mat('red_', (160, 34, 40), .7)
W_Y = B - .09; kol = lambda x, z: truba([(x, B - .01, z), (x, B - .16, z + .03)], .014, tes)
if GIL:
    truba([(-.75, B - .13, 2.76), (4.2, B - .13, 2.76)], .022, tes); [kol(x, 2.73) for x in (-.6, 1.5, 4.1)]; [motok(x, B - .13, 2.78, (.50, .44, .54)[i % 3], syr[i % 3]) for i, x in enumerate([-.62, -.48, -.33, -.16, .02, 1.50, 1.64, 1.80, 1.95, 2.8, 2.95, 3.9, 4.04])]
def ruzhyo(x, z, L=1.75, k=1, a=.0):   # длинное кремнёвое ружьё лежит на колышках: тонкое ложе, серебряные кольца, замок
    ca, sa = math.cos(a), math.sin(a); f = lambda u, d, h=0: (x + k * (u * ca - h * sa), W_Y - d, z + u * sa + h * ca); P = [(-.03, -.085), (.0, .030), (.20, .028), (.34, .020), (L * .86, .012), (L * .86, -.016), (.44, -.020), (.34, -.040), (.20, -.030)]; n = len(P); V = [f(u, d, h) for d in (-.020, .020) for u, h in P]; ob('lozha', V, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], lozh)
    truba([f(.36, .006, .022), f(L, .006, .022)], .0125, zhel); truba([f(L - .02, .006, .022), f(L, .006, .022)], .017, zhel); [truba([f(u, .002, .004), f(u + .022, .002, .004)], .025, ser) for u in (.62, .80, .98, 1.16, 1.34, 1.48) if u < L * .86]; [truba([f(u, .022, -.005), f(u + .03, .022, -.01)], .012, ser) for u in (.04, .10, .16)]
    truba([f(.34, .030, .012), f(.50, .030, .012)], .017, ser); curve([f(.38, .035, .02), f(.35, .035, .07), f(.39, .035, .09), f(.41, .035, .075)], .009, zhel); curve([f(.33, 0, -.04), f(.37, 0, -.085), f(.43, 0, -.03)], .006, ser); curve([f(.14, .02, -.03), f(.45, .03, -.16), f(.95, .03, -.15), f(1.25, .02, -.02)], .010, red_)
    for u in (.24, L * .78): p = f(u, 0, -.045); truba([(p[0], B, p[2]), (p[0], W_Y - .06, p[2]), (p[0], W_Y - .07, p[2] + .05)], .014, tes)
def kinjal(x, z, m, L=.62):   # широкий прямой кинжал: ножны в серебре, рукоять с двумя заклёпками
    V = [(x + a, W_Y + d, z + b) for d in (-.014, .014) for a, b in ((-.042, 0), (.042, 0), (.036, -L * .62), (0, -L * .80), (-.036, -L * .62))]; o = ob('nozh', V, [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(i, 5 + i, 5 + (i + 1) % 5, (i + 1) % 5) for i in range(5)], m); q = o.modifiers.new('b', 'BEVEL'); q.width = .006; q.segments = 2
    [box(x - w, W_Y - .020, z + a, x + w, W_Y + .018, z + b, ser, .004) for a, b, w in ((-.05, .006, .046), (-.25, -.22, .042))]; sph(x, W_Y, z - L * .81, .020, ser); curve([(x, W_Y, z), (x, W_Y, z + .05), (x, W_Y, z + .10), (x, W_Y, z + .16)], .020, kost, taper=lambda t: 1.1 - .9 * math.sin(math.pi * t) * .5 + .5 * (t > .8)); [sph(x, W_Y - .018, z + a, .011, ser) for a in (.035, .115)]; kol(x, z + .20); curve([(x, W_Y - .01, z + .22), (x - .045, W_Y - .01, z + .10), (x - .042, W_Y - .01, z - .03)], .006, kozha); curve([(x, W_Y - .01, z + .22), (x + .045, W_Y - .01, z + .10), (x + .042, W_Y - .01, z - .03)], .006, kozha)
lozh = mat('lozha', (110, 50, 24), .35, 0, .5, 14, .4); kost = mat('kost', (216, 200, 164), .35, 0, .2, 30, .15); nog = mat('nozhny', (40, 24, 22), .4, 0, .5, 40, .3)
if not GIL:
    ruzhyo(-.22, 2.66, 1.85, 1, .02); ruzhyo(4.10, 2.46, 1.70, -1, .03)
    for x, z, m, L in ((1.60, 2.06, nog, .66), (2.82, 2.02, kozha, .62), (.045, 2.02, kozha, .60), (3.99, 1.96, nog, .62)): kinjal(x, z, m, L)
    for x, z in ((1.60, 1.34),): kol(x, z + .16); curve([(x - .06, W_Y, z + .10), (x - .02, W_Y, z - .02), (x + .06, W_Y, z - .02), (x + .10, W_Y, z + .09)], .030, kost, taper=lambda t: .35 + .9 * t); truba([(x + .095, W_Y, z + .07), (x + .105, W_Y, z + .10)], .031, ser); curve([(x - .06, W_Y, z + .10), (x, W_Y, z + .18), (x + .10, W_Y, z + .09)], .005, kozha)   # рог с порохом
    [blyudo(x, B - .06, z, r, m) for x, z, r, m in ((-.44, 2.42, .15, cop), (1.97, 2.52, .17, cop))]; truba([(x, B - .02, 2.90 + .006 * math.sin(x * 6)) for x in np.linspace(WX + .03, RR, 50)], .022, kaim)
else: [blyudo(x, B - .06, z, r, m) for x, z, r, m in ((1.60, 1.62, .17, gol), (2.82, 1.62, .15, bra))]
# ---- правая стена: дверь во всю высоту, за ней отсвет очага
DY0, DY1 = 4.15, 5.15
for a, b, c, d in ((-3, DY0, 0, 3.6), (DY1, B, 0, 3.6), (DY0, DY1, 2.15, 3.6)): setka(lambda u, v: (RR - .010 * math.sin(3 * (a + (b - a) * u) + 2 * v), a + (b - a) * u, c + (d - c) * v), max(3, int((b - a) * 8)), 14, wall)
for y in (DY0, DY1): box(RR - .05, y - .05, 0, RR + .14, y + .05, 2.22, tes, .01)
box(RR - .05, DY0 - .10, 2.14, RR + .14, DY1 + .10, 2.25, tes, .01); quad([(RR + 1.5, 2.5, 0), (RR + 1.5, 7.5, 0), (RR + 1.5, 7.5, 2.6), (RR + 1.5, 2.5, 2.6)], wall); quad([(RR, 2.5, -.01), (RR + 1.6, 2.5, -.01), (RR + 1.6, 7.5, -.01), (RR, 7.5, -.01)], tes); quad([(RR + .1, 2.5, 2.4), (RR + 1.6, 2.5, 2.4), (RR + 1.6, 7.5, 2.4), (RR + .1, 7.5, 2.4)], tma); quad([(RR + .1, 7.5, 0), (RR + 1.6, 7.5, 0), (RR + 1.6, 7.5, 2.6), (RR + .1, 7.5, 2.6)], wall); l_ = D.lights.new('ochag', 'POINT'); l_.energy = 26; l_.color = (1, .42, .14); l_.shadow_soft_size = .15; o_ = D.objects.new('ochag', l_); sc.collection.objects.link(o_); o_.location = (RR + .95, 5.35, .45); setka(lambda u, v: (RR + .02 + .035 * math.sin(u * 22) * (1 - .4 * v), DY1 - .05 - .46 * u * (1 - .35 * math.sin(math.pi * v) * (v < .7)), 2.10 - 2.02 * v), 50, 20, jj, (.5, 1.2))   # занавесь отдёрнута
# ---- столбы простые, тонкие; обвязка
def stolb(x, y): P = [(x + .010 * math.sin(z * 2.2 + x), y + .010 * math.cos(z * 1.7 + y), z) for z in np.linspace(-.6, SZ(x, y) + .05, 9)]; curve(P, .062, zherd, taper=lambda t: 1.12 - .22 * t)
for x, y in ((-RL, B + .25), (-2.32, B + .25), (WX - .05, B + .22), (-RL, 4.35), (-RL, 2.7), (-RL, .9)): stolb(x, y)
truba([(-RL - .15, B + .25, ZE + .16), (RR, B + .25, ZE + .16)], .050, zherd); truba([(-RL, -3, ZE + .22), (-RL, B + .45, ZE + .22)], .050, zherd)
truba([(-RL, B + .25, .80), (-2.32, B + .25, .82)], .030, zherd); truba([(-RL, B + .25, .80), (-RL, 2.7, .80)], .030, zherd)   # жердь меж столбов, на ней джеджим
o = setka(lambda u, v: (-3.50 + .80 * u, B + .25 + .045 * math.cos((v - .42) * 30 if abs(v - .42) < .05 else 0) * (-1 if v < .42 else 1) - .010 * math.sin(u * 20) * abs(v - .42), .85 - abs(v - .42) * 1.15), 50, 40, jj, (.8, 1.3))
# ---- крыша: жерди по скату, обрешётка, солома слоем; край бахромой
xh = lambda y: B + .75 - y - RL - .65   # ребро вальмы
ob('krov', [(-RL - .65, B + .75, ZE + .17), (RR + .3, B + .75, ZE + .17), (RR + .3, -3, SZ(99, -3) + .17), (xh(-3), -3, SZ(99, -3) + .17), (-RL - .65, -3, ZE + .17)], [(0, 1, 2, 3), (0, 3, 4)], tma)
ob('krov2', [(-RL - .75, B + .85, ZE + .42), (RR + .3, B + .85, ZE + .42), (RR + .3, -3, SZ(99, -3) + .5), (xh(-3), -3, SZ(99, -3) + .5), (-RL - .75, -3, ZE + .42)], [(0, 1, 2, 3), (0, 3, 4)], tma)
x = -RL + .15
while x < RR:
    y1 = max(-2.5, B + .75 - (x + RL + .65)); truba([(x, y, SZ(99, y) + .05) for y in (B + .72, (B + y1) / 2, y1)], rn.uniform(.026, .034), zherd); x += rn.uniform(.40, .48)
for y in np.arange(-2.4, B + .5, .44): x1 = B + .75 - y - RL - .65; truba([(-RL - .62, y, SZ(-RL - .62, 0) + .05), (max(-RL - .5, x1), y, ZE + SK * (x1 + RL + .65) + .05)], .030, zherd)
for k in range(1, 14): d = k * .45; truba([(-RL - .65 + d, -2.8, ZE + SK * d + .095), (-RL - .65 + d, B + .75 - d, ZE + SK * d + .095), (RR, B + .75 - d, ZE + SK * d + .095)], .013, zherd)
tr = [mat('solom%d' % i, c, r, 0, 0, 1, .25, None, .05) for i, (c, r) in enumerate((((196, 158, 86), .7), ((156, 118, 62), .7), ((220, 190, 120), .65), ((118, 88, 50), .5)))]
def puk(m, N, f, r=.0065, n=3):   # пучки соломин одной кривой
    cu = D.curves.new('sol', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 1; cu.materials.append(m)
    for _ in range(N):
        P = f(); s = cu.splines.new('POLY'); s.points.add(len(P) - 1)
        for p, q in zip(s.points, P): p.co = (*q, 1); p.radius = rn.uniform(.8, 1.2)
    o = D.objects.new('sol', cu); sc.collection.objects.link(o)
def nizom():   # по скату изнутри
    while 1:
        x, y = rn.uniform(-RL - .6, RR), rn.uniform(.6, B + .7); l = rn.uniform(.4, .8); a = rn.gauss(0, .05); za = B + .75 - y < x + RL + .65; P = [(x + a * t, y - l * t) if za else (x + l * t, y + a * t) for t in (0, .5, 1)]; return [(p, q, SZ(p, q) + .11 + rn.uniform(0, .05)) for p, q in P]
def kray(lo, hi, sl):   # бахрома: стрехи свисают за край, нижние концы неровны
    def f():
        u = rn.random(); d = rn.uniform(0, sl); L = rn.uniform(lo, hi); q = rn.gauss(0, .05); k = rn.uniform(.10, .26)
        if u < .58: x = rn.uniform(-RL - .75, 1.0 if sl > .2 else 0.); b = (x, B + .78 + d * .5); g = lambda t: (b[0] + q * t, b[1] + k * t)
        else: y = rn.uniform(.8, B + .85); b = (-RL - .68 - d * .5, y); g = lambda t: (b[0] - k * t, b[1] + q * t)
        z0 = ZE + .20 + d * .55; return [(*g(t), z0 - L * t ** 1.15) for t in (-.25, .1, .45, .75, 1)]
    def w():
        P = f(); return [(p[0], p[1], p[2] if p[2] == p[2] and not isinstance(p[2], complex) else ZE + .2) for p in P]
    def h():
        u = rn.random(); d = rn.uniform(0, sl); pz = .05 * math.sin(u * 60) + .04 * math.sin(u * 141); L = rn.uniform(lo, hi) + pz; q = rn.gauss(0, .05); k = rn.uniform(.10, .26); z0 = ZE + .20 + d * .55
        if u < .58: x = -RL - .75 + (u / .58) * (RL + .75 + 1.0); g = lambda t: (x + q * t, B + .78 + d * .5 + k * t)
        else: y = .8 + (u - .58) / .42 * (B + .05); g = lambda t: (-RL - .68 - d * .5 - k * t, y + q * t)
        return [(*g(t), z0 + .25 * .4 - (.1 + L) * t ** 1.2) for t in (0, .3, .6, .82, 1)]
    return h
for i, m in enumerate(tr): puk(m, 1500 if i < 3 else 700, nizom); puk(m, (1700, 1900, 1300, 1500)[i], kray(.24, .44, .30), .0068)
for z, d in ((.02, .03), (.14, .10)): truba([(-RL - .70 - d, -2.5, ZE + .13 + z), (-RL - .70 - d, B + .80 + d, ZE + .13 + z), (1.2, B + .80 + d, ZE + .13 + z)], .018, zherd) if 0 else None
# ---- дождь: струи и капли с края, редкие нити в лесу
voda = mat('voda', (220, 236, 232), .05, 0, 0, 1, 0, ((214, 232, 226), .55)); nit = mat('nit', (210, 226, 220), .3, 0, 0, 1, 0, ((206, 224, 216), .30))
def kaplya():
    u = rn.random(); x, y = (rn.uniform(-RL - .9, WX + .2), B + rn.uniform(1.0, 1.15)) if u < .6 else (-RL - rn.uniform(.95, 1.1), rn.uniform(3.2, B + 1)); z = rn.uniform(-.3, ZE - .15); l = rn.uniform(.03, .14); return [(x, y, z), (x, y, z - l)]
puk(voda, 260, kaplya, .0036); puk(nit, 420, lambda: (lambda x, y, z, l: [(x, y, z), (x + .03 * l, y, z - l)])(rn.uniform(-11, 1.5), rn.uniform(B + 1.3, B + 5), rn.uniform(-.2, 4.5), rn.uniform(.2, .5)), .0018)
for x in np.arange(-RL - .8, WX + .1, .27): x += rn.uniform(-.05, .05); y = B + 1.06; z = ZE - .10; truba([(x, y, z), (x + .004, y, z - rn.uniform(.10, .5))], .0030, voda)
# ---- лес: ель не растёт, здесь граб, железное дерево, самшит; стволы во мху, папоротник, плющ
_g = open(HERE + 'hall_gurcu.py').read(); exec(compile(_g[_g.index('def listm('):_g.index('def derevo(')].replace('(92, 116, 44), (126, 136, 54), (74, 104, 52)', '(110, 152, 54), (146, 172, 66), (78, 126, 58)').replace('(26, 36, 18)', '(40, 62, 24)').replace('KP = krona', 'KP = 0 and krona'), 'les', 'exec')); mh = [mat('kora%d' % i, c, .75, 0, 1., 6, .5) for i, c in enumerate(((84, 82, 62), (104, 100, 84), (72, 66, 50)))]; moh = mat('moh', (92, 116, 44), 1, 0, 1., 20, .5)
for m_ in D.materials:
    if m_.name.startswith('list'): m_.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .32; m_.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .5   # мокрый лист блестит
LZ = -.55; quad([(-30, B + .5, LZ), (14, B + .5, LZ), (14, B + 30, LZ + 1.2), (-30, B + 30, LZ + 1.2)], mat('podstil', (74, 78, 42), .8, 0, 1., 4, .5)); quad([(-30, -3, LZ), (-RL - .4, -3, LZ), (-RL - .4, B + .6, LZ), (-30, B + .6, LZ)], D.materials['podstil'])
def kr(x, y, z, r, s=.8, k=None): o = D.objects.new('krona', MS[rn.randrange(3) if k is None else k]); sc.collection.objects.link(o); o.location = (x, y, z); o.scale = (r, r, r * s); o.rotation_euler = (rn.uniform(-.3, .3), rn.uniform(-.3, .3), rn.uniform(0, 6))
def stvol(x, y, r, h=7): a, b = rn.uniform(-.06, .06), rn.uniform(0, 6); f = lambda z: (x + a * z + .10 * math.sin(z * .9 + b), y + .08 * math.cos(z * .8 + b), LZ + z); curve([f(z) for z in np.linspace(-.1, h, 10)], r, rn.choice(mh), taper=lambda t: 1.0 - .45 * t + .5 * max(0, .08 - t) / .08, res=5); curve([(p[0] - r * .25, p[1] - r * .35, p[2]) for p in [f(z) for z in np.linspace(0, h * .35, 6)]], r * .82, moh, taper=lambda t: 1.05 - .5 * t, res=5); return f
def paporot(x, y, s):   # куст папоротника: вайи дугой, перья по сторонам
    V, F = [], []
    for i in range(11):
        a = i * .571 + rn.uniform(-.2, .2); L = s * rn.uniform(.75, 1.15); ca, sa = math.cos(a), math.sin(a)
        for j in range(2, 17):
            t = j / 17; q = L * t; z = L * (1.05 * t - .95 * t * t); w = L * .26 * math.sin(math.pi * min(1, t + .08)) ** .8; c = (x + q * ca, y + q * sa, LZ + .03 + z)
            for d in (-1, 1): k = len(V); V += [c, (c[0] + .018 * ca - d * sa * w * .5, c[1] + .018 * sa + d * ca * w * .5, c[2] + .010), (c[0] + .05 * ca - d * sa * w, c[1] + .05 * sa + d * ca * w, c[2] - .03), (c[0] + .030 * s * ca, c[1] + .030 * s * sa, c[2] + .005)]; F.append((k, k + 1, k + 2, k + 3))
    ob('pap', V, F, pap)
pap = listm('listpap', (104, 142, 52), .35)
for x, y, r in ((-4.6, B + 2.3, .17), (-2.75, B + 3.2, .21), (-1.55, B + 2.2, .12), (-6.0, B + .9, .20), (-5.7, B + 4.6, .25), (-3.7, B + 5.6, .22), (-1.9, B + 5.0, .24), (-7.6, B + 3.1, .26), (-.9, B + 6.5, .22), (-8.5, B + 6.0, .3), (-4.9, B + 8.2, .28), (-2.7, B + 8.8, .26), (-6.6, B + 8.0, .24), (-10, B + 8, .3), (-1.2, B + 9.6, .26), (-3.6, B + 11, .28), (-7.8, B + 11, .3)):
    f = stvol(x, y, r, 8)
    for z in np.arange(.4, 3.3, .045): p = f(z); a = rn.uniform(3.4, 6.0); kr(p[0] + r * math.cos(a), p[1] + r * math.sin(a), p[2], rn.uniform(.05, .125) * (1.15 - .15 * z), 1.3, 2) if rn.random() < .55 + .4 * math.sin(z * 3 + x) and y < B + 6 else None   # плющ
for _ in range(64): y = B + rn.uniform(1.9, 7.5); x = rn.uniform(-.62 * (y + 2.1) - 1.0, .2); paporot(x, y, rn.uniform(.45, .8))
for _ in range(70): y = B + rn.uniform(3.2, 12); x = rn.uniform(-.68 * (y + 2.1) - 1, .6); kr(x, y, LZ + .25 + .04 * (y - B), rn.uniform(.45, .85), .75)   # подлесок
for _ in range(95): y = B + rn.uniform(3.0, 13); x = rn.uniform(-.68 * (y + 2.1) - 1, .6); kr(x, y, rn.uniform(2.3, 4.0) + .22 * (y - B) * .8, rn.uniform(.7, 1.35), .6)   # полог
for x, y, z, r in ((-4.9, B + 1.7, 2.35, .6), (-3.1, B + 2.3, 2.75, .7), (-1.5, B + 1.9, 2.55, .5), (-5.6, B - .3, 2.2, .6)): kr(x, y, z, r, .55)   # ветки у самого края
def mgla(y, a):   # пар над лесом слоями, внизу гуще
    m = D.materials.new('mgla'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N_ = t.nodes.new; o = N_('ShaderNodeOutputMaterial'); x = N_('ShaderNodeMixShader'); p = N_('ShaderNodeBsdfTransparent'); e = N_('ShaderNodeEmission'); e.inputs[0].default_value = lin((170, 200, 158)); e.inputs[1].default_value = .62; c = N_('ShaderNodeTexCoord'); n = N_('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .5; r = N_('ShaderNodeMapRange'); r.inputs[1].default_value = .3; r.inputs[2].default_value = .7; r.inputs[3].default_value = a * .65; r.inputs[4].default_value = a * 1.25
    for f, k in ((c.outputs['Object'], n.inputs['Vector']), (n.outputs[0], r.inputs[0]), (r.outputs[0], x.inputs[0]), (p.outputs[0], x.inputs[1]), (e.outputs[0], x.inputs[2]), (x.outputs[0], o.inputs[0])): t.links.new(f, k)
    q = quad([(-24, y, -1), (3, y, -1), (3, y, 9), (-24, y, 9)], m); q.visible_shadow = False; q.visible_diffuse = False; q.visible_glossy = False
for y, a in ((B + 3.9, .13), (B + 7.0, .22), (B + 10.2, .30), (B + 13.5, .5)): mgla(y, a)
q_ = quad([(-40, B + 17, -3), (20, B + 17, -3), (20, B + 17, 16), (-40, B + 17, 16)], mat('nebo', (160, 184, 160), 1, 0, 0, 1, 0, ((164, 188, 162), .55))); q_.visible_shadow = False
# ---- место правителя: низкий помост, ковёр, тюфяк, валики; тюфяки гостей
KX, KY = .75, 4.86; box(KX - 1.15, KY - .62, 0, KX + 1.15, B - .06, .13, tes, .015); setka(lambda u, v: (KX - 1.12 + 2.24 * u, KY - .60 - .012 + 1.40 * max(0, v - .09) / .91, .145 - .135 * max(0, .09 - v) / .09), 30, 33, kv2, None) if 0 else None
ob('kvp', [(KX - 1.13, KY - .635, .02), (KX + 1.13, KY - .635, .02), (KX + 1.13, KY - .63, .140), (KX - 1.13, KY - .63, .140), (KX + 1.13, B - .08, .140), (KX - 1.13, B - .08, .140)], [(0, 1, 2, 3), (3, 2, 4, 5)], kv2, [(0, 0), (0, 1), (.13, 1), (.13, 0), (.95, 1), (.95, 0)])
pillow(KX, KY, .20, 1.25, .86, .13, velv); pillow(KX, KY + .52, .46, 1.05, .22, .46, shk, (-.14, 0, 0))
for s in (-1, 1): cyl(KX + s * .88, KY + .18, .27, .125, .62, och if s < 0 else velb, 'Y'); [truba([(KX + s * .88 + .128 * math.cos(a), KY + .18 + d, .27 + .128 * math.sin(a)) for a in np.linspace(0, 6.283, 25)[:-1]], .010, bra, True) for d in (-.20, .20)]
PLACES = {'khan': (KX, KY, .265, -.04), 'petitioner': (-.62, 4.35, 0, .95), 'general': (-1.60, 5.28, 0, .80), 'bek': (-2.82, 5.05, 0, .38), 'bazaar': (-1.72, 3.75, .07, .55), 'poet': (-2.15, 2.62, .07, .75), 'heir': (2.98, 4.78, .07, -.42), 'ulema': (3.42, 3.62, .07, -.72), 'scribe': (1.50, 2.45, .05, -.45)}
for n, m in (('bazaar', velg), ('poet', velb), ('heir', och), ('ulema', velg), ('scribe', velv)): x, y, z, a = PLACES[n]; pillow(x, y + .02, .045, .98, .88, .085, m, (0, 0, a))
# ---- угощение: медный поднос, померанцы, кофейник; кальян; мотки шёлка у купца
fr = mat('pomeranec', (226, 120, 24), .4, 0, .4, 60, .12); lst = mat('listok', (50, 92, 40), .5); TX, TY = .62, 3.45
lathe([(0, .0), (.30, .0), (.34, .022), (.355, .030), (.345, .034), (.30, .012), (0, .010)], TX, TY, .03, bra, 1, 64); lathe(BOWL, TX - .10, TY + .02, .045, gol, .95, 48)
for dx, dy, dz in ((-.06, -.05, .13), (.06, -.05, .13), (0, .06, .13), (-.085, .045, .125), (.08, .05, .13), (0, -.005, .205)): sph(TX - .10 + dx, TY + .02 + dy, .045 + dz, .047, fr)
quad([(TX - .10, TY - .03, .30), (TX - .04, TY - .07, .33), (TX + .01, TY - .03, .31), (TX - .05, TY, .30)], lst); lathe([(0, 0), (.07, 0), (.085, .03), (.07, .10), (.04, .16), (.038, .19), (.055, .21), (.03, .235), (.008, .25), (0, .27)], TX + .17, TY - .03, .045, cop, 1, 48); curve([(TX + .23, TY - .05, .12), (TX + .29, TY - .07, .16), (TX + .30, TY - .08, .23)], .012, cop, taper=lambda t: 1.3 - .6 * t); curve([(TX + .11, TY, .22), (TX + .06, TY + .01, .19), (TX + .10, TY, .11)], .008, cop); [lathe([(0, 0), (.018, 0), (.030, .035), (.027, .035), (0, .008)], TX + x, TY + y, .045, far, 1, 24) for x, y in ((.10, -.20), (.20, -.17), (.0, -.22))]
KLX, KLY = -.02, 4.16; lathe([(0, 0), (.10, 0), (.125, .05), (.12, .12), (.06, .18), (.03, .22), (.035, .25), (.022, .28), (.020, .36), (.036, .40), (.018, .44), (.018, .56), (.034, .60), (.02, .63), (.045, .67), (.060, .71), (.05, .72), (0, .69)], KLX, KLY, .012, gol if 0 else bra, 1.0, 48); lathe([(.030, .175), (.066, .185), (.123, .13), (.128, .06)], KLX, KLY, .012, gol, 1.02, 48); curve([(KLX - .02, KLY, .30), (KLX + .15, KLY - .05, .44), (KLX + .25, KLY - .10, .22), (KLX + .33, KLY + .08, .20), (KLX + .40, KLY + .32, .30)], .014, mat('chub', (150, 34, 40), .7)); [sph(KLX + .02 * i, KLY + .01 * i, .735, .018, mat('ugol', (80, 24, 10), .9, 0, 0, 1, .2, ((255, 90, 24), 5))) for i in (-1, 0, 1)]
SX, SY = -1.02, 3.38; lathe([(0, .0), (.23, .0), (.26, .025), (.27, .03), (.255, .034), (.225, .010), (0, .008)], SX, SY, .03, cop, 1, 56)
for i in range(7 if GIL else 5):   # мотки на подносе, крутые жгуты
    a = i * .9; x, y, z = SX + .09 * math.cos(a), SY + .09 * math.sin(a), .075 + .055 * (i // 3); b = a * 1.7; [curve([(x + (.15 * t) * math.cos(b) + .032 * math.cos(t * 9 + k * 1.26) * -math.sin(b), y + (.15 * t) * math.sin(b) + .032 * math.cos(t * 9 + k * 1.26) * math.cos(b), z + .030 * math.sin(t * 9 + k * 1.26)) for t in np.linspace(-1, 1, 15)], .020, syr[(i + k) % 3], taper=lambda t: .55 + .55 * math.sin(math.pi * t)) for k in range(5)]
pg = mat('pg', (210, 190, 146), .9, 0, .1, 20, .08)
STOYAT = ('general', 'bek')
PEOPLE = 'lyudi_tal'; CAM = ((.50, -2.10, 1.70), (.48, 5.4, 1.24), 27.5); FOG = .004; EXP = .12; SKY = .55; BACK = B - .05
LIGHTS = [((-.2, -1.3, 2.5), (.7, 5, 1.0), 50, .8, (1, .80, .58)), ((2.6, -.4, 2.5), (3.1, 4.7, 1.15), 62, .9, (1, .81, .60)), ((-1.8, -.4, 2.4), (-2.3, 4.2, 1.1), 36, .8, (1, .80, .58)), ((RR - .1, 4.6, 1.1), (1.5, 4.0, .9), 22, .7, (1, .55, .25)), ((-6.2, 3.2, 2.0), (-.5, 4.2, .6), 260, 2.4, (.80, .96, .84)), ((-3.0, B + 1.6, 1.9), (-.8, 3.6, .8), 55, 1.8, (.82, .96, .86))]
# ---- свет: пасмурное небо над лесом, без луча
su = D.lights.new('s', 'SUN'); su.energy = 5.5; su.angle = 1.6; su.color = (.88, 1, .90); q_ = quad([(-9, -3.05, 3.2), (9, -3.05, 3.2), (9, -3.05, 10), (-9, -3.05, 10)], tma); o = D.objects.new('s', su); sc.collection.objects.link(o); o.rotation_euler = Vector((.15, .90, -.72)).to_track_quat('-Z', 'Y').to_euler()
import sys; sys.path.insert(0, HERE + '../../../../khanates-team/tools'); import metal; metal.vklyuchi(sc)
wd=D.worlds.new
