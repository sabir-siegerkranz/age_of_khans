# Зал шекинского хана, divanxana: альков с белым камином, бассейн, роспись на оливковом, зеркальные соты, наборный потолок; шебеке за спиной зрителя. Знание: znaniya/seki.md. Запуск: HALL=hall_seki.py python3 ../lyudi/dvor/divan.py 720 405 6 proba.png
import os
_h = open(HERE + 'hall_baku.py').read(); _a = open(HERE + 'hall.py').read(); exec(compile(_a[_a.index('\n') + 1:_a.index("if mode=='hall'")], 'hall', 'exec')); H0 = HERE; HERE = HERE + 'seki/'
R, B, Z = 4.5, 5.7, 3.8; A, AB = 2.05, 7.9   # A - половина алькова, AB - его задняя стена
st = mat('stuk', (202, 184, 142), .92, 0, .35, 5, .10); st2 = mat('stuk2', (214, 198, 160), .9, 0, .4, 9, .1); mr = mat('mram', (212, 206, 192), .45, 0, .1, 3, .10); tq = mat('vtq', (34, 92, 104), .9, 0, .4, 60, .25); wine = mat('vwine', (118, 34, 36), .9, 0, .4, 60, .25); gold = mat('vgold', (186, 138, 58), .9, 0, .4, 60, .25); blu = mat('sin', (38, 66, 128), .7, 0, .2, 20, .2); mgold = mat('mgold', (176, 132, 62), .6, .2, .2, 20, .2); zer = mat('zerk', (196, 200, 196), .08, 1, .12, 30, .05)
exec(compile(_h[_h.index('def ARC('):_h.index('BK = lambda')], 'baku', 'exec'))   # арки, ниши
BK = lambda u, d, z: (u, B + d, z); LF = lambda u, d, z: (-R - d, u, z); RT = lambda u, d, z: (R + d, u, z); AL = lambda u, d, z: (-A - d, u, z); AR_ = lambda u, d, z: (A + d, u, z); AK = lambda u, d, z: (u, AB + d, z)
P_ = [imat('p%d' % i, f, .92, .15, .95) for i, f in enumerate(('panel.png', 'panel2.png', 'panel3.png'))]; fz = imat('fz', 'frieze.png', .9, .15, .95); dd = imat('dd', 'dado.png', .9, .1, .9)
def row(T, a0, a1, op, dep, z0, z1):   # кусок стены высотой z0..z1 с нишей
    global Z
    o, Z = Z, z1 - z0; bay(lambda u, d, z: T(u, d, z + z0), a0, a1, op and (op[0], op[1], *[q - z0 for q in op[2:]]), dep); Z = o
def plosk(T, u0, u1, z0, z1, m, uv=((0, 0), (1, 0), (1, 1), (0, 1)), d=-.012): quad([T(u0, d, z0), T(u1, d, z0), T(u1, d, z1), T(u0, d, z1)], m, uv)
def polka(T, u0, u1, z, v=.13): (lambda a, b: box(*[min(p, q) for p, q in zip(a, b)], *[max(p, q) for p, q in zip(a, b)], st2, .012))(T(u0, -v, z), T(u1, .0, z + .05))
def soty(T, u0, u1, z0, z1, n=5, w=.19, out=.42):   # сталактиты: ярусы мелких стрельчатых чашек, каждый нависает над нижним, рёбра свисают каплей, внутри тень
    V, F, M_ = [], [], []; h = (z1 - z0) / n; K = max(3, round((u1 - u0) / w)); w = (u1 - u0) / K; N = 6; ms = (st2, blu, zer, mgold)
    for t in range(n):
        for i in range(-1 if t % 2 else 0, K):
            c = u0 + (i + .5 + (.5 if t % 2 else 0)) * w; b0 = len(V); st_ = out / n
            for a in range(N + 1):
                for q in range(N + 1):
                    x = -1 + 2 * a / N; v = q / N; cav = (1 - v ** 1.7) * max(0, 1 - abs(x) ** 1.6) ** .6; o = st_ * t + st_ * 1.9 * (1 - cav)
                    V.append(T(min(u1, max(u0, c + x * w / 2)), -max(.006, o), z0 + h * (t + v * 1.04 - .42 * abs(x) ** 2.5 * (1 - v))))
            k = 0
            for a in range(N):
                for q in range(N): j = b0 + a * (N + 1) + q; F.append((j, j + N + 1, j + N + 2, j + 1)); M_.append(k if 0 < a < N - 1 and q < N - 2 else 0)
    o = ob('soty', V, F, ms[0], None, True); [o.data.materials.append(m) for m in ms[1:]]; o.data.polygons.foreach_set('material_index', M_)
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
    polka(T, u0, u1, 2.08); polka(T, u0, u1, .70, .05); plosk(T, u0, u1, 3.02, Z - .36, fz, ((0, 0), ((u1 - u0) / (9.6 * (Z - 3.38)), 0), ((u1 - u0) / (9.6 * (Z - 3.38)), 1), (0, 1))); soty(T, u0, u1, Z - .30, Z, 2, .15, .15); plosk(T, u0, u1, 3.1, Z, st, d=.0)
# ---- пол, ковры, потолок
quad([(-R, -3, 0), (R, -3, 0), (R, B, 0), (-R, B, 0)], mat('fl', (134, 104, 74), .7, 0, .2, 5, .15)); quad([(-A, B, 0), (A, B, 0), (A, AB, 0), (-A, AB, 0)], D.materials['fl'])
c1, c2 = imat('c1', 'carpet1.png'), imat('c2', 'carpet2.png'); quad([(-1.7, -1.2, .02), (1.7, -1.2, .02), (1.7, 3.45, .02), (-1.7, 3.45, .02)], c1); box(-1.7, -1.2, 0, 1.7, 3.45, .017, wood)
for s in (-1, 1): quad([(s * 2.95 - 1.05, -.2, .014), (s * 2.95 + 1.05, -.2, .014), (s * 2.95 + 1.05, 5.5, .014), (s * 2.95 - 1.05, 5.5, .014)], c2)
po = imat('po', 'potolok.png', .6, .1, 1.1); quad([(-R, B, Z), (R, B, Z), (R, -3, Z), (-R, -3, Z)], po, ((0, 0), (1.5, 0), (1.5, 1.45), (0, 1.45))); quad([(-A, AB, Z - .3), (A, AB, Z - .3), (A, B, Z - .3), (-A, B, Z - .3)], po, ((0, 0), (.7, 0), (.7, .36), (0, .36)))
# ---- стены
stena(LF, -2.9, B, 6, (0, 1, 2), (4,)); stena(RT, -2.9, B, 6, (2, 0, 1), (4,)); stena(BK, -R, -A - .12, 2, (1, 0)); stena(BK, A + .12, R, 2, (0, 1))
for s in (-1, 1): x = s * (A + .06); box(x - .09, B - .06, 0, x + .09, B + .1, Z, st2, .015); plosk(BK, x - .07, x + .07, .1, 3.1, fz, ((0, 0), (0, 1), (2.2, 1), (2.2, 0)), -.064)
quad([(-A, B, 3.16), (A, B, 3.16), (A, B, Z), (-A, B, Z)], st); plosk(BK, -A, A, Z - .62, Z - .30, fz, ((0, 0), (1.35, 0), (1.35, 1), (0, 1))); soty(BK, -A, A, Z - .28, Z, 2, .15, .13)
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
# ---- возвышение, тюфячок и валики хана
box(-1.45, 5.55, 0, 1.45, AB - .42, .22, woodl, .02); quad([(-1.35, 5.56, .232), (1.35, 5.56, .232), (1.35, 7.4, .232), (-1.35, 7.4, .232)], c2, ((0, 0), (1, 0), (1, .30), (0, .30))); quad([(-1.35, 5.535, .02), (1.35, 5.535, .02), (1.35, 5.535, .232), (-1.35, 5.535, .232)], c2, ((0, .30), (1, .30), (1, .33), (0, .33)))
pillow(0, 6.45, .31, 1.35, 1.1, .17, wine); [cyl(s * .84, 6.62, .40, .15, .74, tq, 'Y') for s in (-1, 1)]; pillow(0, 7.02, .62, 1.0, .26, .62, gold, (-.16, 0, 0))
# ---- бассейн: низкий, фигурный, белый; струйка
X0, Y0 = 0, 4.35; n = 96; rr = lambda a, r: r * (1 + .10 * abs(math.cos(4 * a)) ** .7); V = []; PR = [(.86, 0), (.86, .13), (.82, .16), (.72, .16), (.69, .13), (.67, .03)]
for r, h in PR: V += [(X0 + rr(2 * math.pi * i / n, r) * math.cos(2 * math.pi * i / n), Y0 + rr(2 * math.pi * i / n, r) * .82 * math.sin(2 * math.pi * i / n), h) for i in range(n)]
ob('bas', V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(PR) - 1) for i in range(n)], mr, None, True)
wa = mat('voda', (30, 74, 82), .04, 0, .25, 9, .1); ob('vod', [(X0, Y0, .115)] + [(X0 + rr(2 * math.pi * i / n, .70) * math.cos(2 * math.pi * i / n), Y0 + rr(2 * math.pi * i / n, .70) * .82 * math.sin(2 * math.pi * i / n), .115) for i in range(n)], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], wa)
lathe([(0, 0), (.10, 0), (.07, .05), (.035, .10), (.05, .16), (.13, .21), (.15, .24), (.10, .225), (0, .21)], X0, Y0, .10, mr, 1.); gw = mat('struya', (214, 226, 228), .12, 0, 0, 1, 0, None); gw.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .45
for k in range(7):
    a = k * 2 * math.pi / 7; cu = D.curves.new('str', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0055; s_ = cu.splines.new('POLY'); s_.points.add(11)
    for i in range(12): t = i / 11; s_.points[i].co = (X0 + .14 * t * math.cos(a), Y0 + .14 * t * math.sin(a), .32 + .62 * t - .74 * t * t, 1); s_.points[i].radius = 1 - .5 * t
    cu.materials.append(gw); sc.collection.objects.link(D.objects.new('str', cu))
# ---- жаровня, мотки шёлка на подносе, подушки у стен
for s in (-1, 1):
    for y, m, b in ((1.6, wine, gold), (3.3, tq, wine), (4.9, gold, tq)): pillow(s * 3.85, y, .12, .95, 1.5, .22, m); cyl(s * 4.22, y, .42, .17, 1.2, b, 'Y')
lathe([(0, 0), (.36, 0), (.42, .03), (.43, .045), (.40, .035), (.34, .02), (0, .02)], -.52, 1.95, .03, cop, 1.)
shl = [mat('shl%d' % i, c, .35, 0, .6, 90, .2, None, .1) for i, c in enumerate(((226, 200, 138), (206, 170, 92), (232, 220, 188)))]
for i, (x, y, a) in enumerate(((-.62, 1.90, .3), (-.44, 2.02, 1.2), (-.50, 1.80, -.5))): o = cyl(x, y, .095 + .03 * (i == 1), .05, .30, shl[i], 'X'); o.rotation_euler = (0, math.pi / 2, a)
# ---- подставка и книга писца: как в Баку
_b = _h[_h.index('for r in (.5, -.5): o = box('):_h.index('# ---- кто где сидит')].replace('HERE', 'H1'); H1 = H0 + 'baku/'; exec(compile(_b.replace('.80, 2.22', '.98, 2.05'), 'kniga', 'exec'))
PLACES = {'khan': (0, 6.30, .385, .05), 'general': (-2.42, 5.02, .03, .62), 'bek': (-2.72, 4.28, .03, .85), 'heir': (1.62, 5.28, .03, -.40), 'ulema': (2.22, 4.98, .03, -.58), 'bazaar': (2.16, 3.95, .03, -.85), 'scribe': (1.22, 2.95, .03, -1.60), 'petitioner': (-1.02, 3.80, .03, math.pi - .12)}
PEOPLE = 'lyudi_seki'; CAM = ((1.20, -.45, 1.64), (-.10, 5, 1.30), 29); FOG = .007; EXP = .0; SKY = 1.2; BACK = AB - .02
LIGHTS = [((.8, 1.2, 3.1), (0, 6.4, 1.1), 120, .8, (1, .84, .64), 44), ((2.7, .0, 2.8), (-2.6, 4.0, .7), 15, 1.4, (1, .80, .58)), ((-2.7, .0, 2.8), (2.6, 4.0, .7), 15, 1.4, (1, .80, .58)), ((0, 6.0, 3.2), (0, 7.8, 1.6), 9, .8, (1, .8, .55))]
# ---- шебеке за спиной зрителя: камере не видно, но цветной свет и отражения в зеркалах от него
G = glass(); [setattr(q.inputs[7], 'default_value', (1, .97, .9, 1)) for q in G.node_tree.nodes if q.type == 'MIX']; [setattr(q.inputs[1], 'default_value', 1.25) for q in G.node_tree.nodes if q.type == 'GAMMA']   # цвет стекла спокойнее: пятна тёплые, не радуга
WY = -1.0; hid = []
for i in range(4): a = -4.1 + i * 2.1; hid += [quad([(a, WY, .45), (a + 1.75, WY, .45), (a + 1.75, WY, 3.55), (a, WY, 3.55)], G, ((0, 0), (1, 0), (1, 1), (0, 1))), box(a + 1.75, WY - .1, 0, a + 2.1, WY + .1, Z, wood)]
hid += [box(-R - 1, WY - .1, 0, R + 1, WY + .1, .45, wood), box(-R - 1, WY - .1, 3.55, R + 1, WY + .1, Z + .3, wood), box(-R - 1, WY - .1, 0, -4.1, WY + .1, Z, wood), box(4.3, WY - .1, 0, R + 1, WY + .1, Z, wood)]
for o in hid: o.visible_camera = False
sk = mat('sky', (255, 236, 200), 1, 0, 0, 1, 0, ((255, 226, 180), 1.6)); q_ = quad([(-R - 1, WY - 1.5, 0), (R + 1, WY - 1.5, 0), (R + 1, WY - 1.5, Z + 1), (-R - 1, WY - 1.5, Z + 1)], sk); q_.visible_camera = False; q_.visible_shadow = False
su = D.lights.new('s', 'SUN'); su.energy = 21; su.angle = .035; su.color = (1, .84, .60); o = D.objects.new('s', su); sc.collection.objects.link(o); o.rotation_euler = Vector((-.22, 1, -.30)).to_track_quat('-Z', 'Y').to_euler()
wd=D.worlds.new
