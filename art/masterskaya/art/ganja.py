"""Штурм Гянджи, 3 января 1804: рассвет на боевом ходу стены. Джавад-хан с поднятой саблей и щитом, у зубца старый воин колет копьём в верх русской лестницы, стрелок целится из кремнёвки.
Читает ganja_pole.py после mugam.py, dervish.py и telebe.py (оттуда башмаки). Узоры рисует tex_ganja.py, людей считает lyudi/dvor/lyudi_ganja.py. Гербов и надписей нет."""
def _hvat(n, L):   # где кулак держит вещь: середина хвата и ось, вокруг которой сжаты пальцы
    f = na_ruke(L_MUG[n], TELO[n][0], TELO[n][1], L); w, k, t = f('wrist'), f('finger3-1'), f('finger3-3'); ax = (k - w).cross(t - k).normalized(); return (k + t + w * .3) / 2.3, ax, (k - w).normalized()
def sablya(p, ax, e, st, zol, kost):   # шамшир: изогнутый клинок, крестовина, костяная рукоять с загнутой головкой
    e = (e - ax * e.dot(ax)).normalized(); T = [.07 + .80 * i / 23 for i in range(24)]; P = [tuple(p + ax * t - e * (.19 * (t / .87) ** 2.2)) for t in T]; polosa(P, e, [.033 - .020 * (t / .87) ** 3 for t in T], .0055, st)
    rod(tuple(p - ax * .075), tuple(p + ax * .07), .0135, kost, .0125); rod(tuple(p + ax * .066 - e * .075), tuple(p + ax * .066 + e * .075), .0075, zol); [sph(*(p + ax * .066 + e * s), .012, zol, .8) for s in (-.075, .075)]; sph(*(p - ax * .085 + e * .018), .021, zol, .8)
def shako(x, y, z, a=0.):   # кивер русского мушкетёра: чёрный фетр, кожаный козырёк, султан; лица не видно
    do = set(D.objects); fe = mat('fetr', (22, 22, 24), .85, 0, .3, 90, .2); lathe([(0, 0), (.098, 0), (.104, .17), (.100, .178), (0, .18)], 0, 0, 0, fe, 1, 40); lathe([(.100, .0), (.104, .012), (.100, .024)], 0, 0, .004, mat('remen', (214, 206, 186), .6), 1, 40); box(-.075, -.165, -.004, .075, -.07, .006, mat('kozyr', (16, 16, 16), .3), .004)
    lathe([(0, 0), (.022, .01), (.028, .05), (.020, .10), (0, .12)], 0, -.085, .17, mat('sultan', (226, 222, 210), .9, 0, .5, 120, .2), 1, 20); sph(0, 0, -.11, .10, mat('lico_t', (150, 110, 88), .7), 1.1); return vmeste(do, (x, y, z), (0, 0, a))
def lestnica(x0, x1, y, z0, z1, m, w=.40):   # штурмовая лестница прислонена снаружи: две жерди и перекладины
    for s in (-1, 1): rod((x0, y + s * w / 2, z0), (x1, y + s * w / 2, z1), .028, m, .024)
    n = int((z1 - z0) / .30)
    for i in range(1, n): t = i / n; rod((x0 + (x1 - x0) * t, y - w / 2 - .03, z0 + (z1 - z0) * t), (x0 + (x1 - x0) * t, y + w / 2 + .03, z0 + (z1 - z0) * t), .017, m)
def ganja():
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.45, -3.75, 1.45), (.12, 1.0, 1.44), 40, 4.1; w_ = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_ganja; sys.argv = w_; q = random.Random(5); os.makedirs(H0 + 'mugam', exist_ok=True)
    if not _L: sys.path.insert(0, H0 + '../lyudi/'); cw = os.getcwd(); import lib; os.chdir(cw); _L.append(lib)
    zol = mat('zol_g', (232, 176, 78), .25, 1, .1, 60, .1); bir = mat('biryuza', (18, 124, 132), .14, 0, .25, 9, .3); st = mat('bulat', (168, 170, 178), .22, 1, .3, 60, .3); kost = mat('kost', (232, 220, 190), .4, 0, .2, 30, .1); sn = mat('sneg', (236, 240, 250), .8, 0, .6, 14, .06, None, .2); oreh = derevo('oreh', (150, 92, 50), (70, 36, 18))
    fr = imat('friz', 'baku/frieze.png', .2, .3, 1.1); iz = imat('izr', 'telebe/izrazec.png', .18, .25, 1.15)
    kY = sneg_na(kirpich('kl_y', (190, 124, 84), (160, 100, 70), (112, 84, 66), 1, .5, .27, .065, 'YZ', .9), .80, 1.0, sc_=5.); kX = sneg_na(kirpich('kl_x', (190, 124, 84), (160, 100, 70), (112, 84, 66), 1, .5, .27, .065, 'XZ', .9), .80, 1.0, sc_=5.); pol_ = sneg_na(kirpich('hod', (176, 118, 84), (148, 96, 70), (96, 72, 58), 1, .5, .30, .22, 'XY', .9), .93, 1.10, sc_=1.6)
    X0, X1, Y0, Y1 = -1.70, 2.45, -6., 14.6
    quad([(X0, Y0, 0), (X1, Y0, 0), (X1, Y1, 0), (X0, Y1, 0)], pol_); box(X0 - .55, Y0, -9, X0, Y1, 1.0, kY); box(X1, Y0, -9, X1 + .22, Y1, .22, kY, .01); box(X1 - .02, Y0, .22, X1 + .24, Y1, .27, sn, .02)
    quad([(X0 + .004, Y0, .66), (X0 + .004, Y1, .66), (X0 + .004, Y1, .88), (X0 + .004, Y0, .88)], fr, ((0, 0), (52, 0), (52, 1), (0, 1))); [box(X0 - .01, Y0, z, X0 + .022, Y1, z + .035, bir, .008) for z in (.625, .88)]
    y = -2.9; i = 0
    while y < Y1 - .8:   # зубцы: кладка, изразцовая вставка, шапка снега
        a, b = y, y + .75; box(X0 - .55, a, 1.0, X0, b, 1.62, kY, .012); quad([(X0 - .55, a - .002, 1.0), (X0, a - .002, 1.0), (X0, a - .002, 1.62), (X0 - .55, a - .002, 1.62)], kX); quad([(X0 + .003, a + .16, 1.14), (X0 + .003, b - .16, 1.14), (X0 + .003, b - .16, 1.48), (X0 + .003, a + .16, 1.48)], iz, ((0, 0), (.5, 0), (.5, .4), (0, .4)))
        curve([(X0 + .006, a + .15, 1.13), (X0 + .006, b - .15, 1.13), (X0 + .006, b - .15, 1.49), (X0 + .006, a + .15, 1.49)], .011, bir, True).data.splines[0].type = 'POLY'
        if i not in (4,): o = pillow(X0 - .275, (a + b) / 2, 1.635, .60 + q.uniform(-.06, .03), .80, .09 + q.uniform(0, .05), sn)
        box(X0 - .56, b, .985, X0 + .01, b + .55, 1.03, sn, .02) if i % 3 != 1 else None; y += 1.30; i += 1
    # башня в конце хода, знамя
    tx, ty = .35, 18.2; kT = kirpich('kl_t', (184, 120, 84), (156, 98, 70), (110, 82, 66), 1, .5, .42, .10, 'XZ', .9); lathe([(0, -9), (3.7, -9), (3.62, 2.55), (3.80, 2.62), (3.80, 3.25), (3.25, 3.25), (3.25, 2.9), (0, 2.9)], tx, ty, 0, kT, 1, 72); lathe([(3.63, 1.75), (3.655, 1.78), (3.655, 2.28), (3.63, 2.31)], tx, ty, 0, bir, 1, 72); [lathe([(3.64, z), (3.68, z + .03), (3.64, z + .06)], tx, ty, 0, zol, 1, 72) for z in (1.70, 2.31)]
    for k in range(18): a = 6.2832 * k / 18; do = set(D.objects); box(-.42, -.28, 0, .42, .28, .62, kT, .01); pillow(0, 0, .65, .80, .56, .10, sn); vmeste(do, (tx + 3.52 * math.sin(a), ty - 3.52 * math.cos(a), 3.25), (0, 0, a))
    box(tx - .55, ty - 3.78, 0, tx + .55, ty - 3.4, 1.9, mat('proem', (12, 8, 6), .9)); curve([(tx - .58, ty - 3.74, 0), (tx - .58, ty - 3.74, 1.5), (tx, ty - 3.74, 2.0), (tx + .58, ty - 3.74, 1.5), (tx + .58, ty - 3.74, 0)], .05, bir).data.splines[0].type = 'POLY'
    zm = imat('znam', 'ganja/znamya.png', .42, .15, 1.15); znamya(tx, ty - 1.2, 2.9, 6.4, 2.3, 1.35, zm, 2); znamya(-1.45, 5.25, 0, 3.55, 1.45, .88, zm, 1)
    # город справа внизу: плоские крыши под снегом, купол и минареты мечети
    quad([(-400, -40, -9), (400, -40, -9), (400, 400, -9), (-400, 400, -9)], mat('ravnina', (214, 222, 238), .9, 0, .5, .4, .2)); gl = mat('glina_g', (168, 128, 98), .95, 0, .6, 5, .3); ok = [svet_mat('okno%d' % k, c, 2.2) for k, c in enumerate(((255, 176, 86), (255, 150, 70)))]
    for k in range(46): a = q.uniform(4.5, 46); b = q.uniform(-3, 62); w = q.uniform(3, 6); d = q.uniform(3, 5.5); h = q.uniform(2.6, 5.2); dom_noch(a, b, w, d, -9, h, gl, ok, q); box(a + .1, b + .1, -9 + h, a + w - .1, b + d - .1, -9 + h + .07, sn)
    mx, my = 21., 44.; box(mx - 5, my - 5, -9, mx + 5, my + 5, -2.5, kT); lathe([(4.2, 0), (4.3, .5), (4.0, 1.9), (3.0, 3.2), (1.5, 4.1), (.3, 4.5), (0, 5.2)], mx, my, -2.5, bir, 1, 64)
    for s in (-1, 1): lathe([(.62, 0), (.55, 9.5), (.82, 9.7), (.82, 10.3), (.5, 10.4), (.45, 11.6), (0, 12.8)], mx + s * 6.2, my - 4.6, -9, kT, 1, 32); lathe([(.57, 8.4), (.585, 8.42), (.58, 9.1), (.56, 9.12)], mx + s * 6.2, my - 4.6, -9, bir, 1, 32)
    gora_sneg(150, 24, 12, (104, 80, 84), (206, 170, 190), .12, 400, .46, .62, rough=.9, sg=2, z0=-10); gora_sneg(300, 60, 21, (124, 92, 102), (236, 180, 176), .24, 700, .46, .60, rough=.86, sg=3, z0=-10)
    # лестницы снаружи, кивера и штыки над зубцами; дальние защитники и солдаты — модели карты
    ld = derevo('lest', (156, 116, 72), (84, 56, 32), .5, .1); stv = mat('stvol2', (120, 118, 116), .3, 1, .3, 60, .3)
    for yl, top in ((2.02, 2.25), (7.22, 2.0), (11.12, 2.0)): lestnica(X0 - 1.55, X0 - .30, yl, -1.2, top, ld)
    shako(X0 - .50, 2.04, 1.74, 1.3); rod((X0 - .98, 2.26, .5), (X0 - .42, 2.22, 1.86), .011, stv, .009); rod((X0 - .42, 2.22, 1.86), (X0 - .30, 2.21, 2.16), .006, st, .002)
    shako(X0 - .80, 7.30, 1.20, 1.5); rod((X0 - .9, 7.05, .7), (X0 - .55, 7.02, 2.05), .011, stv, .004)
    RU = dict(hat='shako', coatc='#27452f', acc='#e6dfca', hatc='#161616', gun=1, gaz=0, beard=0, arms=0, sash='#e6dfca')
    vsadnik(X0 - .2, 11.2, .55, 1.57, .1, 1, face=2, **RU); vsadnik(X0 + .5, 12.4, 0, 1.2, .55, 1, face=4, **RU)
    for k, (a, b, r, kw) in enumerate(((-.9, 6.3, -1.75, dict(face=1, coatc='#8a2420', acc='#d8b45a', hatc='#1c1512', gun=1)), (-.2, 8.0, -1.4, dict(face=3, coatc='#2f5a3c', acc='#d8b45a', hatc='#2a1f18', gun=1)), (-1.0, 9.7, -1.6, dict(face=5, coatc='#27466e', acc='#c99a3a', hatc='#1c1512', gun=1)), (.9, 11.6, -1.9, dict(face=0, coatc='#7a3a1c', acc='#d8b45a', hatc='#4a3826')), (.2, 13.2, -1.2, dict(face=2, coatc='#5a2460', acc='#d8b45a', hatc='#1c1512', gun=1)))): vsadnik(a, b, 0, r, (k * .37) % 1, 1, **kw)
    # люди
    MESTA = (('cavad', -.25, .30, -.52, 3, 10), ('nizeci', -1.02, 1.62, -.80, 0, 0), ('tufeng', .92, 2.25, -2.02, 0, 14)); TK = dict(cavad=('parcha_x', .95), tufeng=('parcha_t', 1.0))
    for n, x, y_, a, vv, vb in MESTA:
        L_MUG[n] = r = chelovek(n, x, y_, .008, a, vv, vb)
        tufli_(r, dict(cavad=(138, 31, 28), nizeci=(90, 42, 28), tufeng=(58, 36, 24))[n], zol)
        if n in TK: uzor(n, '../ganja/' + TK[n][0] + '.png', TK[n][1])
        for c_ in r.children_recursive:
            for g in c_.modifiers:
                if g.type == 'SUBSURF' and c_.name.startswith(('hand', 'robe', 'skirt', 'top')): g.levels = g.render_levels = 1 if c_.name.startswith(('hand', 'robe')) else 0
    bpy.context.view_layer.update()
    p, ax, e = _hvat('cavad', 'R'); ax = Vector((.50, .12, .86)).normalized(); e = Vector((-.8, 0, .5)); sablya(p, ax, e, st, zol, kost); print('САБЛЯ', p, ax)
    f = na_ruke(L_MUG['cavad'], TELO['cavad'][0], TELO['cavad'][1], 'L'); c = (f('wrist') + f('finger3-1')) / 2; ya = -.52 + .25; fw = Vector((math.sin(ya), -math.cos(ya), 0)); do = set(D.objects); gd = mat('nasech', (226, 172, 76), .26, 1, .3, 40, .2)   # булатный щит с золотой насечкой
    lathe([(0, .085), (.09, .078), (.18, .052), (.245, .012), (.262, 0), (.262, -.008), (.24, .0)], 0, 0, 0, st, 1, 96); [ring(0, 0, h, r_, .0055, gd) for r_, h in ((.258, .004), (.215, .034), (.105, .077))]; [sph(.155 * math.cos(t), .155 * math.sin(t), .066, .022, gd, .7) for t in [.785 * k + .4 for k in range(8)][::2]]; [sph(.232 * math.cos(t), .232 * math.sin(t), .024, .0065, gd, 1) for t in [6.2832 * k / 36 for k in range(36)]]
    for k in range(16): t = 6.2832 * k / 16; g_ = lambda r_, d: (r_ * math.cos(t + d), r_ * math.sin(t + d), .085 - .9 * r_ ** 2 * 1.20 + .003); curve([g_(.112, 0), g_(.150, .13), g_(.185, 0), g_(.208, .10)], .0034, gd)
    vmeste(do, tuple(c + fw * .06), (math.pi / 2 - .12, 0, ya + .45), .74); print('ЩИТ', c)
    pR, _, _ = _hvat('nizeci', 'R'); pL, _, _ = _hvat('nizeci', 'L'); d = (Vector((X0 - .62, 2.06, 1.55)) - pR).normalized(); a_, b_ = pR - d * .62, pR + d * 1.15; rod(tuple(a_), tuple(b_), .0155, oreh, .0140); rod(tuple(b_), tuple(b_ + d * .30), .024, st, .001); sph(*(b_ + d * .005), .026, zol, .8); [ring(*(b_ - d * .06), .020, .006, zol, tuple(d.to_track_quat('Z', 'Y').to_euler()))]; print('КОПЬЁ', pR, pL)
    pR, _, _ = _hvat('tufeng', 'R'); pL, _, _ = _hvat('tufeng', 'L'); d = (pL - pR).normalized(); ruzhyo(tuple(pR - d * .27 + Vector((0, 0, .025))), tuple(d), (0, 0, 1)); print('РУЖЬЁ', pR, pL)
    # ядра, литавра и машал у внутреннего края
    ch = mat('chugun', (52, 50, 50), .5, 1, .5, 30, .3); [sph(1.62 + .2 * a, .55 + .2 * b, .10 + .16 * c, .10, ch) for a, b, c in ((0, 0, 0), (1, 0, 0), (.5, .87, 0), (.5, .29, 1), (2, 0, 0), (1.5, .87, 0), (1.5, .29, 1))]
    mashal(2.05, 1.75, 1.45, 4); plamya_ob(2.05, 1.75, 1.50, .12, .10, .40, 110., 3.3, .6); myagko(2.05, 1.72, 1.85, 90, .10, (1, .52, .20))
    # рассвет слева сзади, тёплый ключ спереди слева, огонь машала справа
    solnce((.80, -.50, -.13), 5.6, (1, .62, .36), .02); prozhektor((-1.9, -3.6, 2.6), (0, .5, 1.25), 1150, .62, (1, .80, .60), .4, .7); prozhektor((2.4, -2.6, 2.0), (-.2, 1.6, 1.2), 520, .7, (1, .74, .52), .4, .7); myagko(.2, -1.4, .7, 8, .5, (1, .78, .58))
    nebo(((0, (255, 190, 118)), (.06, (252, 166, 118)), (.13, (222, 146, 150)), (.21, (150, 132, 180)), (.34, (84, 110, 176)), (1, (46, 78, 146))), (255, 208, 172), .74, (.54, .74), .55); return dict(exp=.50, f=8, ten=.80, verh=.05)
