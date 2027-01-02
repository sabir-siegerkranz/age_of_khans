# Айван Ирана на три державы: зал без передней стены, правитель на помосте по грудь стоящим, синяя стена в золотых цветах, ниши с фигурами, алый занавес, две тонкие колонны, внизу двор и каменная чаша. Знание: znaniya/iran.md. DERJ=afs|znd|qaj меняет занавес и ковёр. Запуск: HALL=hall_iran.py python3 ../lyudi/dvor/divan.py 720 405 6 proba.png
import os
_h = open(HERE + 'hall_baku.py').read(); _a = open(HERE + 'hall.py').read(); exec(compile(_a[_a.index('\n') + 1:_a.index("if mode=='hall'")], 'hall', 'exec')); H0 = HERE; HERE = HERE + 'iran/'; DERJ = os.environ.get('DERJ', 'afs')
R, YF, YB, HP, Z = 3.9, 5.2, 8.5, 1.35, 4.1   # половина ширины айвана, край помоста, задняя стена, высота помоста, потолок
st = mat('stuk', (206, 184, 146), .92, 0, .35, 5, .12); st2 = mat('stuk2', (218, 200, 164), .9, 0, .4, 9, .1); kam = mat('kam', (176, 162, 138), .8, 0, .35, 4, .22); wine = mat('vwine', (126, 30, 32), .9, 0, .4, 60, .25); gold = mat('vgold', (190, 140, 56), .9, 0, .4, 60, .25); sin_ = mat('vsin', (34, 56, 112), .9, 0, .4, 60, .25); dr = mat('dr', (96, 58, 32), .6, 0, .3, 12, .2); zol = mat('zol', (206, 158, 66), .32, .9, .1, 20, .1)
exec(compile(_h[_h.index('def ARC('):_h.index('BK = lambda')], 'baku', 'exec'))
BK = lambda u, d, z: (u, YB + d, z); LF = lambda u, d, z: (-R - d, u, z); RT = lambda u, d, z: (R + d, u, z); FR = lambda u, d, z: (u, YF + d, z)
sw = imat('sw', 'sinyaya.png', .85, .15, 1.0); po = imat('po', 'potolok.png', .8, .1, .9); bo = imat('bo', 'bort.png', .45, .1, 1.); f1, f2 = imat('f1', 'fig1.png', .9, .1, 2.3), imat('f2', 'fig2.png', .9, .1, 2.3); c1, c2 = imat('c1', 'carpet1%s.png' % ('' if DERJ == 'afs' else '_' + DERJ)), imat('c2', 'carpet2%s.png' % ('' if DERJ == 'afs' else '_' + DERJ))
def rod(a, b, r, m, r2=None): a, b = Vector(a), Vector(b); bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=r, radius2=r if r2 is None else r2, depth=(b - a).length, location=(a + b) / 2, rotation=(b - a).to_track_quat('Z', 'Y').to_euler()); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def ris(T, u0, u1, z0, z1, m, uv=(0, 0, 1, 1), d=-.012): a, b, c, e = uv; return quad([T(u0, d, z0), T(u1, d, z0), T(u1, d, z1), T(u0, d, z1)], m, ((a, b), (c, b), (c, e), (a, e)))
def stena(T, a0, a1, op):   # кусок стены над помостом с нишей
    global Z
    o, Z = Z, Z - HP; bay(lambda u, d, z: T(u, d, z + HP), a0, a1, op, .30); Z = o
# ---- двор: утоптанная земля, плиты у помоста, войлоки и ковры, на которых стоит двор
quad([(-9, -3, 0), (9, -3, 0), (9, YF, 0), (-9, YF, 0)], mat('zem', (158, 130, 96), .95, 0, .5, 7, .25))
random.seed(5)
for k in range(3):
    for i in range(14): box(-4.9 + i * .7 + .35 * (k % 2) + .01, 3.2 + k * .667 + .01, 0, -4.9 + i * .7 + .35 * (k % 2) + .69, 3.2 + (k + 1) * .667 - .01, .020 + random.random() * .006, kam, .01)
quad([(-1.75, -2.0, .018), (1.75, -2.0, .018), (1.75, 3.05, .018), (-1.75, 3.05, .018)], c1); box(-1.75, -2.0, 0, 1.75, 3.05, .014, dr)
for s in (-1, 1): quad([(s * 2.3 - 1.05, .3, .032), (s * 2.3 + 1.05, .3, .032), (s * 2.3 + 1.05, 5.1, .032), (s * 2.3 - 1.05, 5.1, .032)], c2)
# ---- помост: каменный, изразцовый борт, ковёр свешивается по краю; сбоку лесенка
box(-R - .5, YF, 0, R + .5, YB + .3, HP, st, .02); box(-R - .5, YF - .08, HP - .10, R + .5, YF + .1, HP, kam, .02); [ris(FR, -3.85 + i * 3.85, i * 3.85, .78, 1.17, bo, d=-.014) for i in (0, 1)]; box(-R - .5, YF - .05, 0, R + .5, YF, .16, kam, .02)
pn = imat('pn', 'cokol.png', .7, .15, 1.)
for i in range(5): u = -3.2 + i * 1.6; box(u - .66, YF - .062, .20, u + .66, YF, .74, kam, .012); ris(FR, u - .61, u + .61, .24, .70, pn, (0, .02, 1, .98), -.066)
quad([(-R, YF, HP + .006), (R, YF, HP + .006), (R, YB, HP + .006), (-R, YB, HP + .006)], c2, ((0, 0), (1, 0), (1, .5), (0, .5)))
kv = [(-1.5, YB - .5), (1.5, YB - .5)]; quad([(-1.5, YF - .10, HP + .018), (1.5, YF - .10, HP + .018), (1.5, YB - .5, HP + .018), (-1.5, YB - .5, HP + .018)], c1, ((0, .2), (1, .2), (1, .95), (0, .95)))
ob('sves', [(-1.5 + 3 * i / 40, YF - .105 - .02 * math.sin(i * .8) * j / 6, HP + .018 - .52 * j / 6) for j in range(7) for i in range(41)], [(j * 41 + i, j * 41 + i + 1, (j + 1) * 41 + i + 1, (j + 1) * 41 + i) for j in range(6) for i in range(40)], c1, [(i / 40, .2 - .2 * j / 6) for j in range(7) for i in range(41)], True)
for i in range(60): x = -1.48 + 2.96 * i / 59; rod((x, YF - .11, HP - .50), (x + random.uniform(-.01, .01), YF - .115, HP - .58), .004, st2) if 'rod' in globals() else None
# ---- задняя стена: золото по лазури, по бокам ниши с фигурами
ris(BK, -1.62, 1.62, HP + .0, Z - .30, sw, (.0, .0, 1., 1.), 0)
for s in (-1, 1):
    a0, a1 = sorted((s * 1.62, s * R)); m = (a0 + a1) / 2; stena(BK, a0, a1, (m - .52, m + .52, .28, 1.95, 2.42)); ris(BK, m - .54, m + .54, HP + .26, HP + 2.44, f1 if s < 0 else f2, (.0, .0, 1, 1), .285)
    for u0, u1 in ((a0, m - .58), (m + .58, a1)): ris(BK, u0 + .03, u1 - .03, HP + .3, Z - .42, sw, (.02, .0, .30, .9), -.008)
    x = s * 1.62; box(x - .07, YB - .07, HP, x + .07, YB + .05, Z, st2, .015)
ris(BK, -R, R, Z - .30, Z - .02, bo, (0, 0, 1.6, 1), -.03); ris(BK, -R, R, HP, HP + .24, bo, (0, 0, 1.6, 1), -.02)
for T in (LF, RT):
    for a0, a1 in ((YF, YF + 1.65), (YF + 1.65, YB)):
        m = (a0 + a1) / 2; stena(T, a0, a1, (m - .5, m + .5, .5, 1.75, 2.2)); ris(T, m - .52, m + .52, HP + .48, HP + 2.22, sw, (.2, .1, .8, .9), .285); lathe(JUG, *T(m, .08, 0)[:2], HP + .5, (cop, zol)[a0 == YF], .9)
    ris(T, YF, YB, Z - .30, Z - .02, bo, (0, 0, .8, 1), -.02); ris(T, YF, YB, HP, HP + .24, bo, (0, 0, .8, 1), -.02)
quad([(-R, YB, Z), (R, YB, Z), (R, YF, Z), (-R, YF, Z)], po, ((0, 0), (1.3, 0), (1.3, .55), (0, .55)))
for i in range(5): y = YF + .15 + i * .8; box(-R, y - .05, Z - .07, R, y + .05, Z, dr, .012)
# ---- лицо айвана: белёные простенки, перемычка, две тонкие колонны
for s in (-1, 1): box(min(s * (R + .02), s * 9), YF - .05, 0, max(s * (R + .02), s * 9), YF + .3, 7, st, .02); [ris(FR, s * 5.2 - .7, s * 5.2 + .7, 1.5, 3.6, st2, d=-.07)]
box(-R - .05, YF - .05, Z + .02, R + .05, YF + .3, 7, st, .02); box(-R - .1, YF - .14, Z - .12, R + .1, YF + .18, Z + .10, dr, .02)
def kol(x, y):
    P = [(0, 0), (.17, 0), (.17, .10), (.10, .16), (.12, .22), (.075, .32), (.082, 1.2), (.072, 2.2), (.066, Z - HP - .55), (.09, Z - HP - .50), (.075, Z - HP - .44), (.12, Z - HP - .30), (.20, Z - HP - .14), (.20, Z - HP - .10), (0, Z - HP - .10)]; lathe(P, x, y, HP, dr, 1.); [lathe([(0, 0), (.088, 0), (.095, .02), (.088, .04), (0, .04)], x, y, HP + q, zol, 1.) for q in (.34, 1.15, 2.1)]
for s in (-1, 1): kol(s * 2.55, YF + .16)
# ---- занавес: алый (Каджары тёмно-зелёный, Зенды охряный), подобран к колоннам, шнур с кистью
cw = {'afs': (128, 24, 26), 'znd': (150, 96, 44), 'qaj': (34, 66, 58)}[DERJ]; zn = mat('zanav', cw, .97, 0, .5, 60, .3); n, k_ = 110, 30
def zanaves(u0, u1, ya, side, tie=.52):   # тяжёлое сукно на ровном карнизе: глубокие складки, подобрано шнуром к колонне, ниже шнура висит отвесно. Без фестонов: с ними читалось театром
    V = []; end = u1 if side > 0 else u0; W_ = abs(u1 - u0); zb = HP + .03
    for j in range(k_ + 1):
        t = j / k_; e = min(1, t / tie); w = 1 - .70 * (1 - math.cos(e * math.pi / 2)) ** .8 if t <= tie else .30 + .10 * ((t - tie) / (1 - tie)) ** .6; prov = .05 * math.sin(e * math.pi) if t <= tie else 0
        for i in range(n + 1):
            q = i / n; x = end - side * W_ * w * (1 - q if side > 0 else q); f_ = (.055 + .045 * e) * (.55 + .45 * w); V.append((x, ya + f_ * math.sin(q * 2 * math.pi * 8 + .8 * math.sin(t * 2.2 + q * 3)) + .018 * math.sin(q * 37 + t * 4), Z - .04 - (Z - .04 - zb) * t - prov * (1 - abs(2 * q - 1))))
    ob('zan', V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(k_) for i in range(n)], zn, None, True)
    zt = Z - .04 - (Z - .04 - zb) * tie; xc = end - side * W_ * .15; A_ = [(xc + (W_ * .15 + .03) * math.cos(a), ya + .135 * math.sin(a), zt + .05 * math.cos(a) * side) for a in (2 * math.pi * k / 40 for k in range(41))]
    for a, b in zip(A_, A_[1:]): rod(a, b, .017, zol)
    xk = xc - side * W_ * .10; lathe([(0, 0), (.035, .01), (.045, .17), (.02, .21), (.032, .25), (0, .29)], xk, ya - .15, zt - .42, zol, 1.); rod((xk, ya - .15, zt - .14), (xk, ya - .13, zt), .008, zol)
zanaves(-R, -2.50, YF + .14, -1); zanaves(2.50, R, YF + .14, 1); box(-R, YF + .05, Z - .10, R, YF + .22, Z - .02, dr, .012)
# ---- место правителя: тюфяк, валик в жемчуге, сосуды
pillow(0, 6.35, HP + .10, 1.35, 1.1, .17, wine); pillow(0, 6.98, HP + .42, 1.25, .34, .58, gold, (-.14, 0, 0)); [cyl(s * .86, 6.50, HP + .18, .15, .72, gold, 'Y') for s in (-1, 1)]; pm_ = mat('zhem', (232, 226, 212), .2, 0, 0, 1, 0)
if DERJ == 'afs':
    for s in (-1, 1):
        for i in range(22): a = i * 2 * math.pi / 22; sph(s * .86 + .155 * math.cos(a), 6.13, HP + .18 + .155 * math.sin(a), .014, pm_)
lathe(JUG, 1.0, 5.68, HP + .02, zol if DERJ != 'znd' else cop, .78); lathe([(0, 0), (.16, 0), (.2, .03), (.22, .05), (.19, .04), (.15, .02), (0, .02)], -.98, 5.62, HP + .02, zol if DERJ != 'znd' else cop, 1.)
for i in range(16): a = i * 2.4; sph(-.98 + .035 * math.sqrt(i) * math.cos(a), 5.62 + .035 * math.sqrt(i) * math.sin(a), HP + .06 + .012 * (i < 6), .022, mat('shel%d' % (i % 3), ((232, 226, 206), (222, 214, 186), (210, 200, 176))[i % 3], .5) if i < 3 else D.materials['shel%d' % (i % 3)])
# ---- каменная чаша с водой внизу
X0, Y0 = .45, 4.05; lathe([(0, 0), (.34, 0), (.34, .06), (.16, .12), (.12, .26), (.20, .36), (.52, .48), (.64, .60), (.66, .66), (.60, .66), (.50, .56), (.30, .50), (0, .48)], X0, Y0, .02, kam, 1.); wa = mat('voda', (30, 78, 92), .04, 0, .2, 9, .1); nn = 48; ob('vod', [(X0, Y0, .645)] + [(X0 + .585 * math.cos(2 * math.pi * i / nn), Y0 + .585 * math.sin(2 * math.pi * i / nn), .645) for i in range(nn)], [(0, 1 + i, 1 + (i + 1) % nn) for i in range(nn)], wa)
# ---- кто где: наверху правитель, наследник и оруженосец; внизу два крыла полукруга; проситель спиной у чаши
PLACES = {'khan': (0, 6.28, HP + .155, .0), 'heir': (-1.34, 6.75, HP + .02, .34), 'oruj': (1.36, 6.80, HP + .02, -.34), 'general': (-1.58, 4.92, .035, .50), 'bek': (-2.10, 4.46, .035, .74), 'poet': (-2.46, 3.88, .035, .92), 'ulema': (1.60, 4.92, .035, -.50), 'bazaar': (2.12, 4.46, .035, -.74), 'scribe': (2.50, 3.88, .035, -.92), 'petitioner': (-.66, 3.50, .035, math.pi - .22)}
Q_ = dict(PLACES); [PLACES.update({a: Q_[b], b: Q_[a]}) for a, b in {'znd': (('bazaar', 'poet'), ('general', 'ulema')), 'qaj': (('general', 'bazaar'), ('bek', 'scribe'))}.get(DERJ, ())]   # люди на других местах, расчёт тот же
PEOPLE = 'lyudi_iran'; CAM = ((.18, -.95, 1.75), (0, 5, 1.80), 30.5); FOG = .002; EXP = .0; SKY = .5; BACK = YB - .02
LIGHTS = [((-2.3, 6.4, 3.8), (-2.76, 8.8, 2.9), 7, .6, (1, .82, .58), 90), ((2.3, 6.4, 3.8), (2.76, 8.8, 2.9), 7, .6, (1, .82, .58), 90), ((-1.6, 1.0, 3.9), (0, 6.3, 2.1), 42, 1.0, (1, .80, .56), 60), ((3.0, -.8, 3.0), (-2.4, 4.2, 1.3), 20, 1.6, (1, .84, .64)), ((-3.0, -.8, 3.0), (2.4, 4.2, 1.3), 16, 1.6, (1, .82, .60)), ((0, 5.9, 3.7), (0, 8.4, 2.5), 13, 1.2, (1, .78, .50))]
# ---- солнце из двора слева: косой свет на людях и тень занавеса на синей стене. Без листвы: её пятна на платье читались грязью
su = D.lights.new('s', 'SUN'); su.energy = 6.5; su.angle = .03; su.color = (1, .80, .54); o = D.objects.new('s', su); sc.collection.objects.link(o); o.rotation_euler = Vector((.62, 1, -.60)).to_track_quat('-Z', 'Y').to_euler()
import sys; sys.path.insert(0, H0 + '../../../../khanates-team/tools'); import metal; metal.vklyuchi(sc)
wd=D.worlds.new
