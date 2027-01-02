# Зал Баку: галерея второго этажа из белого известняка, открытая к морю, полдень; перед ханом модель корабля. Знание: znaniya/baku.md. Запуск: HALL=hall_more.py python3 ../lyudi/dvor/divan.py 720 405 6 proba.png
import os
_a = open(HERE + 'hall.py').read(); _h = open(HERE + 'hall_baku.py').read(); exec(compile(_a[_a.index('\n') + 1:_a.index("if mode=='hall'")], 'hall', 'exec')); H0 = HERE; HERE = HERE + 'baku/'
R, B, Z = 3.9, 6.7, 4.15   # B — линия столбов, дальше воздух
st = mat('izv', (228, 220, 202), .94, 0, .35, 5, .06); st2 = mat('izv2', (216, 206, 184), .92, 0, .45, 9, .08); pot = mat('pot', (232, 226, 212), .96, 0, .2, 4, .05); blu = mat('sin', (30, 62, 104), .9, 0, .4, 60, .25); wht = mat('bel', (214, 204, 182), .9, 0, .4, 60, .15); gold = mat('zol', (190, 142, 62), .9, 0, .4, 60, .25); ter = mat('glin', (168, 98, 62), .8, 0, .3, 14, .2); rope = mat('kan', (172, 142, 92), .95, 0, .7, 90, .3); tem = mat('tem', (26, 22, 20), 1)
exec(compile(_h[_h.index('def carve('):_h.index('cv = carve(')], 'carve', 'exec')); cv = carve('cv', 'frieze.png', .8); [setattr(q.color_ramp.elements[i], 'color', lin(c)) for q in cv.node_tree.nodes if q.type == 'VALTORGB' for i, c in ((0, (176, 164, 140)), (-1, (232, 224, 206)))]
exec(compile(_h[_h.index('def ARC('):_h.index('BK = lambda')], 'baku', 'exec'))
BK = lambda u, d, z: (u, B + d, z); LF = lambda u, d, z: (-R - d, u, z); RT = lambda u, d, z: (R + d, u, z); H1 = HERE; HERE = H0 + 'more/'
rz = carve('rz', 'rezba.png', .9); [setattr(q.color_ramp.elements[i], 'color', lin(c)) for q in rz.node_tree.nodes if q.type == 'VALTORGB' for i, c in ((0, (150, 122, 80)), (-1, (232, 218, 188)))]
def rod(a, b, r, m, r2=None): a, b = Vector(a), Vector(b); bpy.ops.mesh.primitive_cone_add(vertices=14, radius1=r, radius2=r if r2 is None else r2, depth=(b - a).length, location=(a + b) / 2, rotation=(b - a).to_track_quat('Z', 'Y').to_euler()); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def lenta(P, r, m, cyc=False, n='c'):
    cu = D.curves.new(n, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 2; s = cu.splines.new('POLY'); s.points.add(len(P) - 1); s.use_cyclic_u = cyc
    for i, p in enumerate(P): s.points[i].co = (*p, 1)
    cu.materials.append(m); o = D.objects.new(n, cu); sc.collection.objects.link(o); return o
# ---- аркада: четыре стрельчатые арки на тонких столбах
TH, ZS, ZT = .44, 2.28, 3.34; KX = [-R, -1.95, 0, 1.95, R]
for a, b in zip(KX, KX[1:]):
    ul, ur = a + .20, b - .20; P = ARC(ul, ur, ZS, ZT)
    for d in (-TH / 2, TH / 2):
        L = [(a, ZS)] + P + [(b, ZS)]; n = len(L); ob('sp', [BK(u, d, z) for u, z in L] + [BK(u, d, Z) for u, z in L], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], rz, [(u / .72, z / .72) for u, z in L] + [(u / .72, Z / .72) for u, z in L])
    n = len(P); ob('rv', [BK(u, -TH / 2, z) for u, z in P] + [BK(u, TH / 2, z) for u, z in P], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], st2)
    for w, r in ((.05, .026), (.15, .017)): lenta([BK(u, -TH / 2 - .012, z) for u, z in ARC(ul - w, ur + w, ZS, ZT + w * 1.2)], r, st2)
def stolb(x):
    box(x - .20, B - .20, 0, x + .20, B + .20, .14, st2, .015); lathe([(.19, 0), (.20, .05), (.15, .09), (.16, .13), (.118, .17), (.112, .9), (.104, 1.86), (.13, 1.89), (.11, 1.93), (.15, 2.02), (.20, 2.10)], x, B, .13, st, 1, 40); box(x - .22, B - .24, 2.20, x + .22, B + .24, ZS + .01, st2, .012)
for x in KX[1:-1]: stolb(x)
for s in (-1, 1): box(*((-R, B - .22, 0, -R + .22, B + .22, ZS + .01) if s < 0 else (R - .22, B - .22, 0, R, B + .22, ZS + .01)), st, .01)
quad([(-R, B - TH / 2 - .012, 3.60), (R, B - TH / 2 - .012, 3.60), (R, B - TH / 2 - .012, 3.84), (-R, B - TH / 2 - .012, 3.84)], cv, ((0, 0), (4.4, 0), (4.4, 1), (0, 1))); [box(-R, B - TH / 2 - .04, z, R, B - TH / 2, z + .05, st2, .01) for z in (3.54, 3.85)]
for a, b in zip(KX, KX[1:]): box(a + .1, B - .10, 0, b - .1, B + .10, .32, st, .01); box(a + .08, B - .15, .32, b - .08, B + .15, .38, st2, .015)   # низкий каменный борт
quad([(-R, B + .3, Z), (R, B + .3, Z), (R, -3.2, Z), (-R, -3.2, Z)], imat('ptl', 'potolok.png', .8, .15, .95), ((0, 0), (4, 0), (4, 5.13), (0, 5.13))); box(-R, B - TH / 2 - .13, Z - .13, R, B - TH / 2, Z, st2, .03)
# ---- боковые стены: гладкий камень рядами, слева одна роспись, справа ниша и дверь
shv = mat('shov', (170, 158, 132), 1)
for T in (LF, RT):
    op = (.55, 1.75, 0, 1.95, 2.62) if T is RT else None; bay(T, -3.2, 2.3, op, .6, st2); bay(T, 2.3, B, (3.55, 4.55, .95, 1.75, 2.35) if T is RT else None, .34, st2)
    for z in (.52, 1.04, 1.56, 2.08, 2.60, 3.12, 3.64): lenta([T(u, -.001, z) for u in ((4.75, B) if T is RT and z < 2.5 else (-3.2, B) if T is LF or z > 2.9 else (2.0, 3.35))], .0035, shv)
    for s_, z in ((-.05, 3.92),): box(*((-R, -3.2, z, -R + .06, B, Z) if T is LF else (R - .06, -3.2, z, R, B, Z)), st2, .015)
quad([(R + .6, .5, 0), (R + .6, 1.8, 0), (R + .6, 1.8, 2.7), (R + .6, .5, 2.7)], tem); quad([(R + .33, 3.5, .9), (R + .33, 4.6, .9), (R + .33, 4.6, 2.4), (R + .33, 3.5, 2.4)], st2)
pn = imat('pn', 'panel.png', .6, .2, 1.); quad([(-R + .012, 4.15, 1.12), (-R + .012, 5.65, 1.12), (-R + .012, 5.65, 3.29), (-R + .012, 4.15, 3.29)], pn)
for a, b in (((4.10, 1.07), (5.70, 1.07)), ((4.10, 3.34), (5.70, 3.34)), ((4.10, 1.07), (4.10, 3.34)), ((5.70, 1.07), (5.70, 3.34))): rod((-R + .02, *a), (-R + .02, *b), .03, st2)
# ---- пол: каменные плиты, ковёр с бута, дорожки вдоль стен
quad([(-R, -3.2, 0), (R, -3.2, 0), (R, B + .3, 0), (-R, B + .3, 0)], mat('pol', (206, 194, 168), .7, 0, .25, 3, .10)); [lenta([(x, -3, .001), (x, B, .001)], .004, shv) for x in [-4.2 + .7 * i for i in range(13)]]; [lenta([(-R, y, .001), (R, y, .001)], .004, shv) for y in [-2.8 + .7 * i for i in range(14)]]
HERE = H1; c1, c2, cT = imat('c1', 'carpet1.png'), imat('c2', 'carpet2.png'), imat('c3', 'carpet2.png', .9, .3, 1.15); HERE = H0 + 'more/'
quad([(-2.1, .95, .022), (2.1, .95, .022), (2.1, 4.60, .022), (-2.1, 4.60, .022)], c1, ((0, 0), (0, 1), (1, 1), (1, 0))); quad([(-3.75, 1.2, .012), (-2.2, 1.2, .012), (-2.2, 5.4, .012), (-3.75, 5.4, .012)], c2); quad([(2.15, 1.2, .012), (3.7, 1.2, .012), (3.7, 5.4, .012), (2.15, 5.4, .012)], c2)
# ---- место хана: слева под аркой, тюфяк и подушки, не трон
KH = (-1.45, 5.45); x, y = KH; box(x - 1.05, y - .80, 0, x + 1.05, y + .85, .15, st2, .02); quad([(x - 1.0, y - .78, .158), (x + 1.0, y - .78, .158), (x + 1.0, y + .82, .158), (x - 1.0, y + .82, .158)], cT, ((0, 0), (0, .55), (1, .55), (1, 0)))
pillow(x, y + .02, .235, 1.25, 1.05, .17, blu); [cyl(x + s * .80, y + .18, .33, .15, .74, (gold, velv)[s > 0], 'Y') for s in (-1, 1)]; pillow(x, y + .60, .54, .98, .24, .56, velv, (-.16, 0, 0))
# ---- за бортом: плоские крыши, полоса моря, мачты
def svet(n, f, e):
    a = D.materials.new(n); a.use_nodes = True; t = a.node_tree; t.nodes.clear(); o = t.nodes.new('ShaderNodeOutputMaterial'); m = t.nodes.new('ShaderNodeEmission'); i = t.nodes.new('ShaderNodeTexImage'); i.image = D.images.load(HERE + f); m.inputs[1].default_value = e; t.links.new(i.outputs[0], m.inputs[0]); t.links.new(m.outputs[0], o.inputs[0]); return a
q_ = quad([(-42, 64, -7.55), (38, 64, -7.55), (38, 64, 20.45), (-42, 64, 20.45)], svet('more', 'more.png', 1.5)); q_.visible_shadow = False; q_.visible_diffuse = False   # горизонт на высоте глаза камеры
rg = random.Random(11); dm = [mat('dom%d' % i, c, .96, 0, .4, 2.2, .12) for i, c in enumerate(((214, 198, 164), (202, 184, 148), (222, 208, 178)))]; y = 15.
while y < 33:
    x = -30 + rg.uniform(0, 3)
    while x < 30:
        w, dp, h = rg.uniform(3.2, 6.5), rg.uniform(3.5, 6), -.78 - (y - 15) * .135 + rg.uniform(-.40, .25); m = dm[rg.randrange(3)]; box(x, y, -9, x + w, y + dp, h, m)
        for u0, v0, u1, v1 in ((0, 0, w, .22), (0, dp - .22, w, dp), (0, .22, .22, dp - .22), (w - .22, .22, w, dp - .22)): box(x + u0, y + v0, h, x + u1, y + v1, h + .32, m)   # бортик плоской крыши
        for k in range(rg.randrange(1, 3)): a = x + rg.uniform(.6, w - 1.1); box(a, y - .02, h - 1.5, a + .45, y, h - .75, tem)
        if rg.random() < .25: bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=14, radius=1, location=(x + w * .5, y + dp * .5, h)); o = bpy.context.object; o.scale = (w * .26, w * .26, w * .20); o.data.materials.append(m); bpy.ops.object.shade_smooth()
        x += w + rg.uniform(.0, .8)
    y += rg.uniform(5.5, 7.5)
mz = mat('macht', (70, 48, 32), .8); ps = mat('par', (218, 208, 184), .95, 0, .4, 5, .08)
for X, Y, hh in ((-15.6, 40, 4.6), (-13.9, 40.6, 5.2)):   # мачты с убранными парусами у пристани
    rod((X, Y, -6), (X, Y, hh), .12, mz, .05)
    for z, w in ((hh * .28, 2.1), (hh * .62, 1.5), (hh * .86, .95)): rod((X - w, Y - .1, z), (X + w, Y - .1, z), .05, mz); rod((X - w * .9, Y - .15, z - .13), (X + w * .9, Y - .15, z - .13), .13, ps)
    for s in (-1, 1): rod((X, Y, hh * .9), (X + s * 1.9, Y, -5), .018, mz)
# ---- корабль: модель на низком столике
def korabl(X, Y, Z0, s, rot):
    O_ = []; dub = mat('dub', (122, 74, 38), .45, 0, .3, 22, .25); tm = mat('dubt', (62, 36, 22), .5, 0, .3, 22, .2); par = mat('parus', (232, 222, 196), .95, 0, .3, 30, .06); nt = mat('snast', (44, 32, 24), .9); par.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 0
    hw = lambda t: .155 * max(0, math.sin(math.pi * min(1, .14 + t * .93) ** .82)) ** .62 * (1 if t < .75 else 1 - .25 * ((t - .75) / .25) ** 2); deck = lambda t: .20 + .11 * (1 - t) ** 2.4 + .055 * t ** 3; keel = lambda t: .0 + .16 * max(0, (t - .84) / .16) ** 2; N, M_ = 36, 12; V = []
    for i in range(N + 1):   # корма слева, нос справа
        t = i / N; w, zd, zk = hw(t) if t < 1 else .004, deck(t), keel(t)
        for j in range(2 * M_ + 1): a = (j / M_ - 1); q = abs(a); V.append((-.52 + 1.04 * t + .05 * t * (1 - q) * 0, math.copysign(w * (q ** .48) * (1 - .10 * q ** 6), a) if q else 0, zk + (zd - zk) * q ** 1.75))
    K = 2 * M_ + 1; O_.append(ob('korp', V, [(i * K + j, (i + 1) * K + j, (i + 1) * K + j + 1, i * K + j + 1) for i in range(N) for j in range(K - 1)] + [tuple(range(K))], dub, None, True)); O_.append(ob('pal', [(-.52 + 1.04 * i / N, sg * hw(i / N) * .88, deck(i / N) - .035) for i in range(N) for sg in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N - 1)], dub))
    for f_, r in ((1., .009), (.82, .006), (.62, .005)):   # привальные брусья
        for sg in (-1, 1): O_.append(lenta([(-.52 + 1.04 * i / N, sg * (hw(i / N) * (f_ ** .27) * (1 - .10 * f_ ** 3.4) + .002), keel(i / N) + (deck(i / N) - keel(i / N)) * f_) for i in range(N)], r, tm))
    for sg in (-1, 1):
        for i in range(8): t = .20 + .075 * i; f_ = .72; O_.append(box(-.52 + 1.04 * t - .012, sg * hw(t) * .93 - .006, keel(t) + (deck(t) - keel(t)) * f_ - .012, -.52 + 1.04 * t + .012, sg * hw(t) * .93 + .006, keel(t) + (deck(t) - keel(t)) * f_ + .012, tm))
    O_.append(box(-.30, -.008, -.035, .36, .008, .01, tm, .003)); O_.append(rod((.47, 0, .27), (.74, 0, .40), .011, tm, .005))
    def parus(x, z0, z1, w0, w1, puz):   # прямой парус: снизу шире, надут вперёд
        n = 12; V = [(x + .012 + puz * math.sin(math.pi * min(1, v * 1.05 + .02)) ** .8 * (1 - (2 * u - 1) ** 2 * .75), (2 * u - 1) * (w1 + (w0 - w1) * v), z1 + (z0 - z1) * v + .018 * (1 - (2 * u - 1) ** 2) * v ** 4) for v in (j / n for j in range(n + 1)) for u in (i / n for i in range(n + 1))]; O_.append(ob('parus', V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], par, None, True)); O_.append(rod((x + .008, -w1 - .02, z1), (x + .008, w1 + .02, z1), .0065, tm))
    for x, h, k in ((-.30, .74, .72), (.02, .98, 1.), (.31, .86, .9)):
        O_.append(rod((x, 0, .15), (x, 0, h + .06), .012, tm, .004)); z = [.27, .27 + (h - .27) * .44, .27 + (h - .27) * .78, h]
        for a, b, w0, w1 in ((z[0] + .04, z[1] - .01, .23, .205), (z[1] + .01, z[2] - .01, .20, .15), (z[2] + .01, z[3] - .01, .145, .10)): parus(x, a, b, w0 * k, w1 * k, .055 * k)
        for sg in (-1, 1): [O_.append(rod((x - .01, 0, z[1 + q_ % 2]), (x - .04 - .03 * q_, sg * .13, .235), .0022, nt)) for q_ in range(3)]
        O_.append(ob('vym', [(x, 0, h + .055), (x, 0, h + .02), (x - .10, .012, h + .028), (x - .13, -.008, h + .045)], [(0, 1, 2, 3)], velv))
    for a, b in (((.74, 0, .40), (.31, 0, .90)), ((.66, 0, .36), (.31, 0, .66)), ((.31, 0, .88), (.02, 0, .98)), ((.02, 0, .96), (-.30, 0, .76)), ((-.30, 0, .76), (-.52, 0, .31))): O_.append(rod(a, b, .0022, nt))
    O_.append(ob('klv', [(.345, 0, .80), (.70, 0, .405), (.40, .03, .43)], [(0, 1, 2)], par))
    for x in (-.2, .24): O_.append(box(x - .012, -.09, -.06, x + .012, .09, .03, tm, .004))
    e = D.objects.new('korabl', None); sc.collection.objects.link(e); e.scale = (s, s, s); e.location = (X, Y, Z0 + .06 * s); e.rotation_euler = (0, 0, rot)
    for o in O_: o.parent = e
korabl(3.75, 60, -2.25, 9.2, -.42); [setattr(o_, 'visible_shadow', False) for o_ in D.objects['korabl'].children]; D.objects['korabl'].name = 'reyd'
def voda(y, zt, x0, x1):   # вода перед кораблём: та же картина моря, спроецированная из глаза, режет корпус по ватерлинии
    C = (.10, -2.55, 1.78); k = (64 - C[1]) / (y - C[1]); n = 60; X = [x0 + (x1 - x0) * i / n for i in range(n + 1)]; P = [(x, y, -4.2) for x in X] + [(x, y, zt + .05 * math.sin(x * 5.1) + .035 * math.sin(x * 11.3)) for x in X]
    U = [((C[0] + (a - C[0]) * k + 42) / 80, (C[2] + (c - C[2]) * k + 7.55) / 28) for a, b, c in P]; o = ob('voda', P, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], D.materials['more'], U); o.visible_shadow = False; o.visible_diffuse = False
voda(56, -.98, -4, 12)
SX, SY = .28, 3.50; box(SX - .50, SY - .24, .18, SX + .50, SY + .24, .22, woodl, .012); [box(SX + a - .025, SY + b - .025, .02, SX + a + .025, SY + b + .025, .18, woodl, .008) for a in (-.43, .43) for b in (-.18, .18)]; korabl(SX - .03, SY, .222, .74, .12)
# ---- карта берега на ковре, чернильница и подзорная труба прижимают углы
MX, MY, MA = -.55, 2.62, .18; mp = lambda u, v, h=0: (MX + u * math.cos(MA) - v * math.sin(MA), MY + u * math.sin(MA) + v * math.cos(MA), .032 + h); n = 20; W2, H2 = .50, .66
ob('karta', [mp((2 * i / n - 1) * W2, (2 * j / n - 1) * H2, .006 * math.sin(i * .7 + j * .4) + .006 + .09 * max(0, (j / n - .9) / .1) ** 2) for j in range(n + 1) for i in range(n + 1)], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], imat('krt', 'karta.png', .9, .05, 1.05), [(i / n, j / n) for j in range(n + 1) for i in range(n + 1)], True)
lathe([(0, 0), (.055, 0), (.065, .02), (.06, .06), (.03, .08), (.034, .10), (.022, .10), (.018, .07)], *mp(-.40, -.50), cop); a, b = Vector(mp(.05, -.54, .03)), Vector(mp(.44, -.42, .03))
for f0, f1, r in ((0, .42, .030), (.40, .74, .025), (.72, 1., .020)): rod(a + (b - a) * f0, a + (b - a) * f1, r, bra)
# ---- товары Апшерона: соль, нефть, шафран; медь; бухта каната
lathe([(0, 0), (.20, 0), (.25, .03), (.26, .045), (.23, .03), (0, .02)], -1.83, 2.92, .03, cop)
sol = mat('sol', (236, 234, 228), .35, 0, .6, 18, .05, None, .3); rs = random.Random(3)
for x, y, r in ((-1.85, 2.94, .115), (-1.73, 2.88, .07), (-1.92, 2.84, .055)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r, location=(x, y, .06 + r * .7)); o = bpy.context.object; [setattr(v, 'co', v.co * rs.uniform(.78, 1.15)) for v in o.data.vertices]; o.data.materials.append(sol)
lathe([(0, 0), (.09, 0), (.14, .08), (.155, .18), (.12, .30), (.05, .37), (.045, .43), (.065, .46), (.05, .46), (.035, .40)], 1.78, 3.86, .02, ter, .80); lathe([(0, 0), (.06, 0), (.085, .02), (.09, .045), (.07, .05), (.03, .03), (0, .03)], 1.52, 3.62, .025, ter)
lathe([(0, 0), (.07, .005), (.095, .05), (.085, .10), (.04, .13), (.055, .17), (.03, .15)], -2.15, 2.72, .025, gold); lathe(JUG, -2.40, 6.10, 0, cop, 1.15); lathe([(0, 0), (.07, 0), (.08, .02), (.12, .06), (.135, .10), (.12, .09), (.05, .03)], -2.66, 5.86, 0, cop)
for k in range(5): lenta([(-3.30 + (.27 - .008 * k) * math.cos(a), 6.10 + (.27 - .008 * k) * math.sin(a), .035 + .062 * k + .006 * math.sin(3 * a + k)) for a in (2 * math.pi * i / 48 for i in range(48))], .031, rope, True)
lenta([(-3.03, 6.10, .33), (-2.96, 5.97, .20), (-2.90, 5.83, .04), (-2.98, 5.71, .032), (-3.15, 5.66, .032)], .031, rope)
for s, y in ((-1, 3.6), (1, 2.8), (1, 3.9)): pillow(s * 3.42, y, .12, .80, 1.0, .22, (velv, blu, gold)[int(y)% 3])
# ---- богатство: паласы на борту, фонари в арках, серебро, осётр рыбака
def visit(m, xc, w, z0=.02, k=(0, 1)):   # палас перекинут через борт, низ чуть волной
    V, U, F = [], [], []; n, P = 20, [(B + .17, .30, 0), (B + .17, .395, .06), (B - .165, .395, .30), (B - .17, .30, .40), (B - .185, z0 + .08, .85), (B - .19, z0, 1.)]
    for y, z, v in P:
        for i in range(n + 1): u = i / n; V.append((xc + (u - .5) * w, y - .012 * math.sin(u * 15) * (v > .5), z + .008 * math.sin(u * 9) * (v > .8))); U.append((v * .55, u))
    for a in range(len(P) - 1):
        for i in range(n): F.append((a * (n + 1) + i, a * (n + 1) + i + 1, (a + 1) * (n + 1) + i + 1, (a + 1) * (n + 1) + i))
    return ob('palas', V, F, m, U, True)
HERE = H0; pl1, pl2 = imat('pl1', 'tal/kover2.png', .95, .3, 1.05), imat('pl2', 'baku/carpet2.png', .95, .3, 1.05); HERE = H0 + 'more/'
visit(pl2, -2.95, 1.25); visit(pl1, 1.00, 1.30); visit(pl2, 2.95, 1.25)
ser = mat('serebro', (206, 202, 190), .22, 1, .35, 40, .12); glo = mat('ogon', (255, 214, 150), .4, 0, 0, 1, 0, ((255, 206, 140), .15))
def fonar(x, y, z, s=1.):   # медный фонарь на цепи: гранёный, с прорезью
    rod((x, y, z + .30 * s), (x, y, Z - .02), .006, bra); lathe([(0, .30), (.02, .28), (.03, .24), (.10, .20), (.115, .185), (.11, .17)], x, y, z, bra, s, 8); lathe([(.085, .17), (.095, .02)], x, y, z, glo, s * .93, 8); lathe([(.11, .02), (.115, .0), (.07, -.05), (.02, -.08), (.025, -.10), (0, -.13)], x, y, z, bra, s, 8)
    for k in range(8): a = k * math.pi / 4; rod((x + .100 * s * math.cos(a), y + .100 * s * math.sin(a), z + .01), (x + .096 * s * math.cos(a), y + .096 * s * math.sin(a), z + .18 * s), .008, bra)
for x, z in ((-2.92, 2.62), (-.97, 2.62), (.97, 2.62), (2.92, 2.62)): fonar(x, B - .42, z, 1.15)
def osetr(x, y, z, rot, L=.92):   # осётр на плетёном блюде: острый нос, ряд костяных бляшек, хвост вверх
    N, M_ = 40, 14; c, s_ = math.cos(rot), math.sin(rot); W = lambda u, v, h: (x + u * c - v * s_, y + u * s_ + v * c, z + h); V = []; r = lambda t: .078 * (min(1, t / .30) ** .75) * (1 - max(0, t - .35) / .65 * .86)
    ax = lambda t: (L * (t - .5), .05 * math.sin(t * 4.2))
    for i in range(N + 1):
        t = i / N; u, v = ax(t); q = max(.004, r(t))
        for j in range(M_): a = 2 * math.pi * j / M_; V.append(W(u, v + q * math.cos(a), .075 + q * .82 * math.sin(a) + .02 * max(0, t - .8)))
    sp = mat('ryba', (104, 108, 104), .25, .15, .5, 30, .25); ob('osetr', V, [(i * M_ + j, i * M_ + (j + 1) % M_, (i + 1) * M_ + (j + 1) % M_, (i + 1) * M_ + j) for i in range(N) for j in range(M_)], sp, None, True); bl = mat('blyashki', (206, 200, 178), .4, 0, .3, 40, .1)
    for i in range(13):
        t = .22 + i * .055; u, v = ax(t); q = r(t)
        for a in (math.pi / 2, .35, math.pi - .35): p = W(u, v + q * math.cos(a), .075 + q * .84 * math.sin(a)); rod(p, (p[0], p[1] - .004 * (a != math.pi / 2), p[2] + .016), .012, bl, .002)
    u, v = ax(1); ob('hvost', [W(u - .04, v, .09), W(u + .13, v + .02, .20), W(u + .05, v + .01, .10), W(u + .07, v, .045)], [(0, 1, 2), (0, 2, 3)], sp); u, v = ax(.80); ob('plav', [W(u - .05, v, .12), W(u + .05, v, .165), W(u + .05, v, .10)], [(0, 1, 2)], sp)
    for t, d in ((.30, 1), (.30, -1)): u, v = ax(t); ob('pl', [W(u - .02, v + d * .06, .06), W(u + .09, v + d * .14, .035), W(u + .07, v + d * .06, .05)], [(0, 1, 2)], sp)
    u, v = ax(.10); [rod(W(u, v + d * .030, .105), W(u, v + d * .034, .107), .007, tem) for d in (-1, 1)]
RX, RY = -1.12, 3.72; HERE = H0; cn = imat('cn', 'aul/cinovka.png', .95, .4, .9); HERE = H0 + 'more/'
lathe([(0, .012), (.30, .012), (.40, .03), (.43, .06), (.445, .055), (.42, .02), (.30, 0), (0, 0)], RX, RY, .03, cn, 1.12, 56); osetr(RX, RY, .05, .10, 1.0)
lathe(JUG, -3.42, 4.02, .0, ser, 1.0); lathe([(0, .0), (.26, .0), (.30, .022), (.315, .030), (.305, .034), (.26, .012), (0, .010)], -2.10, 4.16, .03, ser, 1, 64)
for dx, dy, r_, c in ((-.10, .02, .045, 0), (.02, .07, .047, 1), (.08, -.05, .044, 0), (-.03, -.07, .046, 1), (0, 0, .045, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=r_, location=(-2.10 + dx, 4.16 + dy, .03 + .012 + r_ + (.06 if dx == 0 else 0))); o = bpy.context.object; o.data.materials.append(D.materials.get('granat') or mat('granat', (168, 40, 30), .3, 0, .3, 30, .2)); bpy.ops.object.shade_smooth()
# ---- правая стена: ковёр, в нише медь и серебро; слева медные блюда
HERE = H0; kv_ = imat('kvs', 'tal/kover.png', .95, .3, 1.0); HERE = H0 + 'more/'
ob('kovst', [(R - .02 - .012 * math.sin(i * .9), 4.98 + 1.22 * i / 24, 2.92 - 1.95 * j / 12) for j in range(13) for i in range(25)], [(j * 25 + i, j * 25 + i + 1, (j + 1) * 25 + i + 1, (j + 1) * 25 + i) for j in range(12) for i in range(24)], kv_, [(i / 24, 1 - j / 12) for j in range(13) for i in range(25)], True); rod((R - .04, 4.90, 2.94), (R - .04, 6.28, 2.94), .016, bra)
lathe(JUG, R + .14, 3.86, .95, cop, 1.05); lathe(JUG, R + .16, 4.28, .95, ser, .80); lathe([(0, 0), (.07, 0), (.08, .02), (.12, .06), (.135, .10), (.12, .09), (.05, .03)], R + .10, 4.06, .95, bra, .8)
for y, z, r_, m in ((3.62, 1.55, .20, cop), (3.62, 2.12, .16, bra), (3.62, 2.60, .20, cop)): lathe([(0, .0), (r_ * .55, .002), (r_ * .72, .016), (r_ * .96, .026), (r_, .032), (r_ * .97, .036), (r_ * .70, .024), (0, .012)], -R + .02, y, z, m, 1, 56).rotation_euler = (0, math.pi / 2, 0)
# ---- кто где: хан слева под аркой, двор дугой вокруг корабля, проситель стоит справа лицом к хану и к нам
PLACES = {'khan': (KH[0], KH[1], .30, .42), 'heir': (-2.78, 4.72, .03, .80), 'bek': (-3.06, 3.40, .03, 1.10), 'ulema': (-.16, 5.62, .03, .10), 'petitioner': (1.70, 5.25, .03, -.52), 'general': (2.48, 4.45, .03, -.90), 'bazaar': (2.92, 3.78, .03, -.80), 'poet': (2.98, 2.50, .03, -1.15), 'scribe': (.98, 2.30, .03, -2.15), 'guard1': (-3.55, 5.75, 0, .55), 'strazh': (3.52, 3.98, 0, -.62)}
pg = mat('pg', (222, 206, 166), .9, 0, .1, 20, .08)
PEOPLE = 'lyudi_more'; CAM = ((.10, -2.55, 1.78), (.0, 5, 1.24), 27); FOG = .0008; EXP = -.15; SKY = 1.1; BACK = B - .3
LIGHTS = [((0, -1.9, 1.45), (0, 5, 1.2), 48, 2.4, (1, .95, .87)), ((.3, -2.2, 3.3), (0, 5.2, .9), 120, 3.2, (1, .97, .92)), ((-3.2, 1.2, 3.2), (-1.6, 5.4, .9), 26, 1.2, (1, .95, .86)), ((3.4, .8, 3.2), (1.6, 4.8, .9), 44, 1.3, (1, .93, .84)), ((.9, 1.6, 2.3), (1.9, 4.9, 1.2), 26, .9, (1, .93, .84))]
su = D.lights.new('s', 'SUN'); su.energy = 6.5; su.angle = .009; su.color = (1, .95, .84); o = D.objects.new('s', su); sc.collection.objects.link(o); o.rotation_euler = Vector((.42, -.72, -.86)).to_track_quat('-Z', 'Y').to_euler()   # полдень: тени арок ложатся на пол к зрителю
wd=D.worlds.new
