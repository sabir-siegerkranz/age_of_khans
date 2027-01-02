# Зал шекинского хана, divanxana: альков с белым камином, бассейн, роспись на оливковом, зеркальные соты, наборный потолок; шебеке за спиной зрителя. Знание: znaniya/seki.md. Запуск: HALL=hall_seki.py python3 ../lyudi/dvor/divan.py 720 405 6 proba.png
import os
_h = open(HERE + 'hall_baku.py').read(); _a = open(HERE + 'hall.py').read(); exec(compile(_a[_a.index('\n') + 1:_a.index("if mode=='hall'")], 'hall', 'exec')); H0 = HERE; HERE = HERE + 'seki/'
R, B, Z = 4.5, 5.7, 3.8; A, AB = 2.05, 7.9   # A - половина алькова, AB - его задняя стена
st = mat('stuk', (202, 184, 142), .92, 0, .35, 5, .10); st2 = mat('stuk2', (214, 198, 160), .9, 0, .4, 9, .1); mr = mat('mram', (212, 206, 192), .45, 0, .1, 3, .10); tq = mat('vtq', (34, 92, 104), .9, 0, .4, 60, .25); wine = mat('vwine', (118, 34, 36), .9, 0, .4, 60, .25); gold = mat('vgold', (186, 138, 58), .9, 0, .4, 60, .25); blu = mat('sin', (38, 66, 128), .7, 0, .2, 20, .2); mgold = mat('mgold', (176, 132, 62), .6, .2, .2, 20, .2); zer = mat('zerk', (206, 206, 196), .22, 1, .12, 30, .05)
exec(compile(_h[_h.index('def ARC('):_h.index('BK = lambda')], 'baku', 'exec'))   # арки, ниши
BK = lambda u, d, z: (u, B + d, z); LF = lambda u, d, z: (-R - d, u, z); RT = lambda u, d, z: (R + d, u, z); AL = lambda u, d, z: (-A - d, u, z); AR_ = lambda u, d, z: (A + d, u, z); AK = lambda u, d, z: (u, AB + d, z)
P_ = [imat('p%d' % i, f, .92, .15, .95) for i, f in enumerate(('panel.png', 'panel2.png', 'panel3.png'))]; fz = imat('fz', 'frieze.png', .9, .15, .95); dd = imat('dd', 'dado.png', .9, .1, .9)
def row(T, a0, a1, op, dep, z0, z1):   # кусок стены высотой z0..z1 с нишей
    global Z
    o, Z = Z, z1 - z0; bay(lambda u, d, z: T(u, d, z + z0), a0, a1, op and (op[0], op[1], *[q - z0 for q in op[2:]]), dep); Z = o
def plosk(T, u0, u1, z0, z1, m, uv=((0, 0), (1, 0), (1, 1), (0, 1)), d=-.012): quad([T(u0, d, z0), T(u1, d, z0), T(u1, d, z1), T(u0, d, z1)], m, uv)
def polka(T, u0, u1, z, v=.13): (lambda a, b: box(*[min(p, q) for p, q in zip(a, b)], *[max(p, q) for p, q in zip(a, b)], st2, .012))(T(u0, -v, z), T(u1, .0, z + .05))
def karniz(T, u0, u1):   # под потолком только деревянный карниз в два уступа: зубцы трижды прочли пологом шатра
    for d, z0, z1, m in ((-.05, Z - .36, Z - .30, gold), (-.09, Z - .30, Z - .16, wood), (-.17, Z - .16, Z, woodl)): a, b = T(u0, d, z0), T(u1, .02, z1); box(*[min(p, q) for p, q in zip(a, b)], *[max(p, q) for p, q in zip(a, b)], m, .012)
def stena(T, u0, u1, n, pics, doors=()):   # панель, ниши с росписью, полка rəf, второй ряд ниш, соты
    w = (u1 - u0) / n
    for i in range(n):
        a = u0 + i * w; m = a + w / 2; r = min(w * .38, .62)
        if i in doors:
            op = (m - .52, m + .52, 0, 1.55, 1.95); row(T, a, a + w, op, .12, 0, 2.08); (lambda p, q: box(*[min(x, y) for x, y in zip(p, q)], *[max(x, y) for x, y in zip(p, q)], woodl, .01))(T(m - .56, .05, 0), T(m + .56, .10, 1.97)); [(lambda p, q: box(*[min(x, y) for x, y in zip(p, q)], *[max(x, y) for x, y in zip(p, q)], wood, .01))(T(m + s * .26 - .20, .02, z), T(m + s * .26 + .20, .06, z + .5)) for s in (-1, 1) for z in (.15, .75, 1.3)]
        else:
            op = (m - r, m + r, .80, 1.45, 1.93); row(T, a, a + w, op, .24, 0, 2.08); pl_ = lambda u, d, z: T(u, d, z); k = pics[i % len(pics)]; plosk(T, m - r - .02, m + r + .02, .78, 1.95, P_[k], ((.04, .03), (.96, .03), (.96, .97), (.04, .97)), .225); plosk(T, a + .07, a + w - .07, .10, .66, dd, ((.0, 0), (.5, 0), (.5, 1), (0, 1)))
        r2 = r * .8; op = (m - r2, m + r2, 2.24, 2.62, 2.90); row(T, a, a + w, op, .20, 2.08, 3.05); plosk(T, m - r2 - .02, m + r2 + .02, 2.22, 2.93, P_[(pics[i % len(pics)] + 1) % 3], ((.04, .30), (.96, .30), (.96, .97), (.04, .97)), .185)
        if i not in doors: lathe((JUG, POT, BOWL)[i % 3], *T(m + .1, -.02, 2.13)[:2], 2.13, (cop, cer, bra)[(i + k) % 3], .55)
    polka(T, u0, u1, 2.08); polka(T, u0, u1, .70, .05); plosk(T, u0, u1, 3.02, Z - .36, fz, ((0, 0), ((u1 - u0) / (9.6 * (Z - 3.38)), 0), ((u1 - u0) / (9.6 * (Z - 3.38)), 1), (0, 1))); karniz(T, u0, u1); plosk(T, u0, u1, 3.1, Z, st, d=.0)
# ---- пол, ковры, потолок
quad([(-R, -3, 0), (R, -3, 0), (R, B, 0), (-R, B, 0)], mat('fl', (134, 104, 74), .7, 0, .2, 5, .15)); quad([(-A, B, 0), (A, B, 0), (A, AB, 0), (-A, AB, 0)], D.materials['fl'])
c1, c2 = imat('c1', 'carpet1.png'), imat('c2', 'carpet2.png'); quad([(-1.7, -1.2, .02), (1.7, -1.2, .02), (1.7, 3.45, .02), (-1.7, 3.45, .02)], c1); box(-1.7, -1.2, 0, 1.7, 3.45, .017, wood)
for s in (-1, 1): quad([(s * 2.95 - 1.05, -.2, .014), (s * 2.95 + 1.05, -.2, .014), (s * 2.95 + 1.05, 5.5, .014), (s * 2.95 - 1.05, 5.5, .014)], c2)
po = imat('po', 'potolok.png', .6, .1, 1.1); quad([(-R, B, Z), (R, B, Z), (R, -3, Z), (-R, -3, Z)], po, ((0, 0), (1.5, 0), (1.5, 1.45), (0, 1.45))); quad([(-A, AB, Z - .3), (A, AB, Z - .3), (A, B, Z - .3), (-A, B, Z - .3)], po, ((0, 0), (.7, 0), (.7, .36), (0, .36)))
# ---- стены
stena(LF, -2.9, B, 6, (0, 1, 2), (4,)); stena(RT, -2.9, B, 6, (2, 0, 1), (4,)); stena(BK, -R, -A - .12, 2, (1, 0)); stena(BK, A + .12, R, 2, (0, 1))
for s in (-1, 1): x = s * (A + .06); box(x - .09, B - .06, 0, x + .09, B + .1, Z, st2, .015); plosk(BK, x - .07, x + .07, .1, 3.1, fz, ((0, 0), (0, 1), (2.2, 1), (2.2, 0)), -.064)
quad([(-A, B, 3.16), (A, B, 3.16), (A, B, Z), (-A, B, Z)], st); plosk(BK, -A, A, Z - .62, Z - .30, fz, ((0, 0), (1.35, 0), (1.35, 1), (0, 1))); karniz(BK, -A, A)
Zo, Z = Z, Z - .3
for T, a0, a1 in ((AL, B, AB), (AR_, B, AB)): stena(T, a0, a1, 2, (2, 0))
stena(AK, -A, -.72, 1, (1,)); stena(AK, .72, A, 1, (1,)); plosk(AK, -.72, .72, 0, Z, st, d=.0); Z = Zo
# ---- камин buxarı: белый, зеркальная рама, колпак сужается кверху
box(-.70, AB - .34, 0, -.44, AB, 1.25, mr, .02); box(.44, AB - .34, 0, .70, AB, 1.25, mr, .02); box(-.72, AB - .38, 1.2, .72, AB, 1.34, mr, .02); box(-.44, AB - .05, 0, .44, AB, 1.2, mat('sazha', (26, 20, 17), 1, 0, .3, 9, .2))
Q = [(-.66, AB - .32, 1.34), (.66, AB - .32, 1.34), (.66, AB, 1.34), (-.66, AB, 1.34)]; U = [(-.26, AB - .14, 3.3), (.26, AB - .14, 3.3), (.26, AB, 3.3), (-.26, AB, 3.3)]; ob('kol', Q + U, [(0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7)], mr)
random.seed(6)
def gran(x0, x1, z0, z1, y, c=.062):
    nx, nz = round((x1 - x0) / c), round((z1 - z0) / c)
    for a in range(nx):
        for b in range(nz):
            x, z = x0 + (a + .5) * (x1 - x0) / nx, z0 + (b + .5) * (z1 - z0) / nz; q = c * .44; e, f = random.uniform(-.009, .009), random.uniform(-.009, .009); quad([(x - q, y + e + f, z - q), (x + q, y - e + f, z - q), (x + q, y - e - f, z + q), (x - q, y + e - f, z + q)], zer)
for s in (-1, 1): gran(*sorted((s * .445, s * .695)), .05, 1.2, AB - .356)
gran(-.71, .71, 1.205, 1.335, AB - .396)
plosk(lambda u, d, z: (u * (1 - .6 * (z - 1.34) / 1.96), AB - .325 + .18 * (z - 1.34) / 1.96 + d, z), -.42, .42, 1.48, 2.5, P_[2], ((.04, .03), (.96, .03), (.96, .97), (.04, .97)), -.012)
# ---- возвышение хана: передняя стенка набором, как потолок; тюфячок и валики
KY, KH = 5.45, .34
box(-1.28, KY - .62, 0, 1.28, AB - .42, KH - .01, woodl, .02); quad([(-1.22, KY - .61, KH), (1.22, KY - .61, KH), (1.22, 7.3, KH), (-1.22, 7.3, KH)], c2, ((0, 0), (1, 0), (1, .34), (0, .34)))
nab = imat('nab', 'potolok.png', .32, .25, 1.5); quad([(-1.24, KY - .626, .045), (1.24, KY - .626, .045), (1.24, KY - .626, KH - .03), (-1.24, KY - .626, KH - .03)], nab, ((0, 0), (1.74, 0), (1.74, .2), (0, .2))); [box(-1.29, KY - .645, z, 1.29, KY - .61, z + .035, mgold, .006) for z in (.012, KH - .035)]
pillow(0, KY, KH + .09, 1.5, 1.1, .17, wine); [cyl(s * .86, KY + .18, KH + .18, .15, .72, tq, 'Y') for s in (-1, 1)]; pillow(0, KY + .60, KH + .42, 1.05, .26, .66, gold, (-.16, 0, 0))
# ---- бассейн: низкий, фигурный, белый; струйка
X0, Y0 = .06, 4.02; n = 96; rr = lambda a, r: r * (1 + .10 * abs(math.cos(4 * a)) ** .7); V = []; PR = [(.72, 0), (.72, .12), (.69, .15), (.60, .15), (.57, .12), (.55, .03)]
for r, h in PR: V += [(X0 + rr(2 * math.pi * i / n, r) * math.cos(2 * math.pi * i / n), Y0 + rr(2 * math.pi * i / n, r) * .82 * math.sin(2 * math.pi * i / n), h) for i in range(n)]
ob('bas', V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(PR) - 1) for i in range(n)], mr, None, True)
wa = mat('voda', (30, 74, 82), .04, 0, .25, 9, .1); ob('vod', [(X0, Y0, .115)] + [(X0 + rr(2 * math.pi * i / n, .58) * math.cos(2 * math.pi * i / n), Y0 + rr(2 * math.pi * i / n, .58) * .82 * math.sin(2 * math.pi * i / n), .115) for i in range(n)], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], wa)
lathe([(0, 0), (.10, 0), (.07, .05), (.035, .10), (.05, .16), (.13, .21), (.15, .24), (.10, .225), (0, .21)], X0, Y0, .10, mr, 1.); gw = mat('struya', (214, 226, 228), .12, 0, 0, 1, 0, None); gw.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .45
for k in range(7):
    a = k * 2 * math.pi / 7; cu = D.curves.new('str', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0055; s_ = cu.splines.new('POLY'); s_.points.add(11)
    for i in range(12): t = i / 11; s_.points[i].co = (X0 + .14 * t * math.cos(a), Y0 + .14 * t * math.sin(a), .32 + .62 * t - .74 * t * t, 1); s_.points[i].radius = 1 - .5 * t
    cu.materials.append(gw); sc.collection.objects.link(D.objects.new('str', cu))
# ---- жаровня, мотки шёлка на подносе, подушки у стен
for s in (-1, 1):
    for y, m, b in ((1.6, wine, gold), (3.3, tq, wine), (4.9, gold, tq)): pillow(s * 3.85, y, .12, .95, 1.5, .22, m); cyl(s * 4.22, y, .42, .17, 1.2, b, 'Y')
lathe([(0, 0), (.36, 0), (.42, .03), (.43, .045), (.40, .035), (.34, .02), (0, .02)], -1.02, 3.02, .03, cop, 1.)
shl = [mat('shl%d' % i, c, .35, 0, .6, 90, .2, None, .1) for i, c in enumerate(((226, 200, 138), (164, 30, 48), (216, 168, 70), (36, 84, 150)))]
for i, (x, y, a) in enumerate(((-1.16, 3.00, .5), (-.94, 3.13, 1.1), (-.98, 2.90, -.4), (-1.05, 3.04, 2.2))):   # мотки шёлка: пряди петлёй, перекручены восьмёркой
    for k in range(34):
        cu = D.curves.new('mot', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0042; s_ = cu.splines.new('NURBS'); s_.use_cyclic_u = True; s_.points.add(23); q, w = random.uniform(0, 6.28), random.uniform(.2, 1) * .026
        for m in range(24): t = m / 24 * 2 * math.pi; u, v = .20 * math.cos(t), .050 * math.sin(2 * t); c_, d_ = u, v + w * math.cos(q + 2 * t); s_.points[m].co = (x + c_ * math.cos(a) - d_ * math.sin(a), y + c_ * math.sin(a) + d_ * math.cos(a), .088 + .05 * (i == 3) + .012 * math.cos(t) * (1 if math.sin(t) > 0 else -1) + w * math.sin(q + 2 * t), 1)
        cu.materials.append(shl[i]); sc.collection.objects.link(D.objects.new('mot', cu))
# ---- подставка и книга писца: как в Баку
_b = _h[_h.index('for r in (.5, -.5): o = box('):_h.index('# ---- кто где сидит')].replace('HERE', 'H1'); H1 = H0 + 'baku/'; exec(compile(_b.replace('.80, 2.22', '.55, 2.55'), 'kniga', 'exec'))
PLACES = {'khan': (0, KY - .05, KH + .165, .10), 'general': (-2.0, 4.85, .03, .62), 'bek': (-2.12, 3.95, .03, .95), 'poet': (-1.84, 3.16, .03, 1.15), 'heir': (1.62, 5.08, .03, -.45), 'ulema': (1.98, 4.45, .03, -.72), 'bazaar': (2.2, 3.45, .03, -.95), 'scribe': (1.30, 3.22, .03, -1.75), 'petitioner': (-.92, 3.95, .03, math.pi - .22), 'guard1': (-3.0, 5.35, 0, .25), 'guard2': (2.62, 5.35, 0, -.2)}
PEOPLE = 'lyudi_seki'; CAM = ((1.15, -.55, 1.64), (-.05, 5, 1.20), 32); FOG = .007; EXP = .12; SKY = 1.2; BACK = AB - .02
LIGHTS = [((-2.3, 3.6, 2.9), (-3.0, 5.4, 1.5), 3, .5, (1, .80, .56), 60), ((2.2, 3.6, 2.9), (2.7, 5.4, 1.5), 5, .5, (1, .80, .56), 60), ((.9, 1.4, 2.9), (0, 5.45, 1.1), 25, .6, (1, .78, .54), 44), ((1.6, .0, 2.7), (-2.3, 4.2, .7), 13, 1.2, (1, .82, .60)), ((-1.2, .2, 2.7), (2.3, 4.2, .7), 19, 1.2, (1, .82, .60)), ((0, 5.4, 2.9), (0, 7.8, 1.6), 16, .8, (1, .8, .55)), ((0, 6.0, 1.9), (0, 6.6, 3.5), 9, .8, (1, .80, .55)), ((.2, 3.0, 2.9), (0, 3.9, 0), 14, 1.2, (1, .82, .60))]
# ---- шебеке за спиной зрителя: камере не видно, но цветной свет и отражения в зеркалах от него
G = glass(); [setattr(q.inputs[7], 'default_value', (1, .97, .9, 1)) for q in G.node_tree.nodes if q.type == 'MIX']; [setattr(q.inputs[1], 'default_value', .34) for q in G.node_tree.nodes if q.type == 'GAMMA']   # цвет стекла спокойнее: пятна тёплые, не радуга
WY = -1.0; hid = []
for i in range(4): a = -4.1 + i * 2.1; hid += [quad([(a, WY, .45), (a + 1.75, WY, .45), (a + 1.75, WY, 3.55), (a, WY, 3.55)], G, ((0, 0), (1, 0), (1, 1), (0, 1))), box(a + 1.75, WY - .1, 0, a + 2.1, WY + .1, Z, wood)]
hid += [box(-R - 1, WY - .1, 0, R + 1, WY + .1, .45, wood), box(-R - 1, WY - .1, 3.55, R + 1, WY + .1, Z + .3, wood), box(-R - 1, WY - .1, 0, -4.1, WY + .1, Z, wood), box(4.3, WY - .1, 0, R + 1, WY + .1, Z, wood)]
for o in hid: o.visible_camera = False
sk = mat('sky', (255, 236, 200), 1, 0, 0, 1, 0, ((255, 226, 180), 1.6)); q_ = quad([(-R - 1, WY - 1.5, 0), (R + 1, WY - 1.5, 0), (R + 1, WY - 1.5, Z + 1), (-R - 1, WY - 1.5, Z + 1)], sk); q_.visible_camera = False; q_.visible_shadow = False
su = D.lights.new('s', 'SUN'); su.energy = 21; su.angle = .035; su.color = (1, .84, .60); o = D.objects.new('s', su); sc.collection.objects.link(o); o.rotation_euler = Vector((-.22, 1, -.30)).to_track_quat('-Z', 'Y').to_euler()
import sys; sys.path.insert(0, H0 + '../../../../khanates-team/tools'); import metal; metal.vklyuchi(sc)
wd=D.worlds.new
