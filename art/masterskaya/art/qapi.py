"""Смерть у ворот Баку, февраль 1806: генералу выносят ключи города, человек хана поднимает пистолет из-под плаща. Читает qapi_pole.py после mugam.py, dervish.py, telebe.py.
Людей считает lyudi/dvor/lyudi_qapi.py."""
def zubcy(x0, x1, y, z, m, w=.62, g=.42, hz=.55, th=.30):   # зубцы по верху стены вдоль x
    n = max(1, int((x1 - x0) / (w + g))); s = (x1 - x0) / n; [box(x0 + i * s + g / 2, y, z, x0 + i * s + s - g / 2, y + th, z + hz, m, .02) for i in range(n)]
def stena_(a, b, h, th, m, z0=-4.):   # стена с зубцами от точки a до точки b
    L = math.hypot(b[0] - a[0], b[1] - a[1]); do = set(D.objects); box(0, -th / 2, z0, L, th / 2, h, m); box(0, -th / 2 - .07, h - .16, L, th / 2 + .07, h, m, .02); zubcy(0, L, -th / 2 - .07, h, m); return vmeste(do, (a[0], a[1], 0), (0, 0, math.atan2(b[1] - a[1], b[0] - a[0])))
def bashnya(x, y, r, h, m, z0=-3., n=14):   # круглая башня с зубцами
    lathe([(r * 1.06, 0), (r, h - z0 - .5), (r * 1.07, h - z0 - .42), (r * 1.07, h - z0), (0, h - z0)], x, y, z0, m, 1, 64)
    for i in range(n): a = 2 * math.pi * (i + .5) / n; do = set(D.objects); box(-.28, -.16, 0, .28, .16, .6, m, .02); vmeste(do, (x + r * 1.0 * math.cos(a), y + r * 1.0 * math.sin(a), h), (0, 0, a + math.pi / 2))
def shtany(n, r, c=(238, 232, 216)):   # лосины: бёдра и колени из самого тела, под короткими полами мундира
    import lyudi_qapi as LQ; b, M, o = TELO[n]; W = b.W; w = W[:, [i for k, i in LQ.IX.items() if k.startswith(('upperleg', 'lowerleg'))]].sum(1); PB = b.skin(M, b.V, W); bf = [b.F[i] for i in b.bf]; vn = LQ.vnorm(PB, bf); fs = [f for f in bf if all(w[v] > .4 for v in f)]; u = sorted({v for f in fs for v in f}); ix = {v: i for i, v in enumerate(u)}
    q = LQ.mobj('shtany', PB[u] + vn[u] * .075, [[ix[v] for v in f] for f in fs]); q.data.materials.append(mat('losiny', c, .8, 0, .25, 140, .08)); q.parent = r; g = q.modifiers.new('s', 'SUBSURF'); g.levels = g.render_levels = 1; return q
def tapanca(p, d, up, s=1.):   # кремнёвый пистолет: p — рукоять в кулаке, d — куда ствол, up — верх
    p, d, up = Vector(p), Vector(d).normalized(), Vector(up); up = (up - d * up.dot(d)).normalized(); st = mat('stvol', (206, 208, 214), .22, 1, .2, 120, .1); oreh = derevo('lozha_t', (92, 48, 24), (44, 20, 10)); lat = mat('latun_t', (228, 172, 78), .28, 1, .2, 60, .1)
    a = p + up * .050 * s; rod(a - d * .02 * s, a + d * .32 * s, .0125 * s, st, .0100 * s); rod(a - up * .017 * s - d * .03 * s, a - up * .017 * s + d * .20 * s, .0135 * s, oreh, .0105 * s); curve([tuple(a - up * .012 * s - d * .02 * s), tuple(p + up * .01 * s - d * .05 * s), tuple(p - up * .06 * s - d * .075 * s), tuple(p - up * .10 * s - d * .085 * s)], .0165 * s, oreh); sph(*(p - up * .112 * s - d * .087 * s), .022 * s, lat, .9)
    [ring(*(a + d * t * s), .0125 * s, .003 * s, lat, d.to_track_quat('Z', 'Y').to_euler()) for t in (.19, .285)]; b = d.cross(up); box(-.03 * s, -.004 * s, -.012 * s, .03 * s, .004 * s, .012 * s, st, .002).matrix_world = Matrix.Translation(a - up * .006 * s + b * .016 * s + d * .01 * s) @ d.to_track_quat('X', 'Z').to_matrix().to_4x4()
    curve([tuple(a + b * .018 * s + d * .0 * s), tuple(a + b * .018 * s + up * .035 * s - d * .015 * s), tuple(a + b * .018 * s + up * .045 * s + d * .012 * s)], .0045 * s, st); curve([tuple(a - up * .03 * s + d * .005 * s), tuple(a - up * .062 * s + d * .02 * s), tuple(a - up * .04 * s + d * .06 * s)], .0032 * s, lat); return a + d * .30 * s
def baku1806():
    """у ворот Баку, 1806: слева русский генерал в тёмно-зелёном мундире и шляпе с султаном тянет руку к ключам; старик хана держит серебряное блюдо с ключами; за ним человек в плаще поднимает пистолет. Двойные стены с зубцами, ворота, вдали Девичья башня и море"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (0, -3.6, 1.25), (0, 1.35, 1.22), 38.4, 4.45; w_ = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_qapi as LQ; sys.argv = w_; q = random.Random(6)
    if not _L: sys.path.insert(0, H0 + '../lyudi/'); cw = os.getcwd(); import lib; os.chdir(cw); _L.append(lib)
    zol = mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1); st = mat('kl_st', (122, 116, 108), .36, 1, .4, 40, .3); lat = mat('kl_lat', (226, 168, 66), .28, 1, .3, 60, .15)
    hf = lambda x, y: .025 * shum(x, y, 1.1, 1) * sm_(1.5, 4, np.abs(x + .9) + 0 * y) + .008 * shum(x, y, 4, 2) - 6. * (sm_(40, 120, y) * (1 - sm_(-4.5, -7, x)) + sm_(9, 40, y) * sm_(-4.5, -7, x))
    def cf(x, y, z): g = np.clip(.5 + .5 * shum(x, y, .8, 3), 0, 1); c = mix_((206, 170, 112), (168, 132, 84), g); d = np.exp(-((x + 1.1 + .0 * y) / (2.2 + .08 * y)) ** 2); return mix_(mix_(c, (150, 128, 78), sm_(12, 50, y) * .6), (222, 192, 138), d * .55)
    teren(hf, cf, far=128, n=520, bump=.5); h_ = lambda x, y: float(hf(np.array(float(x)), np.array(float(y))))
    kusty(1500, hf, lambda x, y: y > 1.9 and abs(x + 1.1) > 2.0 + .08 * y, ((176, 150, 84), (150, 128, 70), (120, 112, 62)), (.4, .95), 18); kamni(80, hf, lambda x, y: abs(x + .9) > 1.7 or y > 2.6, ((188, 160, 122), (160, 134, 104), (204, 178, 136)), (.015, .05), 10, .10)
    # стены: внешняя с воротами и башнями, за ней внутренняя выше; от угла стена уходит к морю
    kam = kirpich('izv', (218, 180, 122), (184, 146, 96), (112, 88, 62), 1, .5, .74, .36, 'XZ', .8); kam2 = kirpich('izv2', (200, 162, 110), (168, 130, 88), (104, 82, 60), 1, .5, .80, .40, 'XZ', .8); tem = mat('proem', (58, 42, 30), .95, 0, .4, 20, .3); kant = mat('kant', (226, 192, 138), .8, 0, .3, 30, .2)
    Y1, H1, gx, gw = 20., 3.7, -2.45, 2.6; prolyot(Y1, gx, gw, 1.9, H1, kam, 1.5, kam2, kant, 1.45, 16., .42); box(gx - 1.45, Y1, H1 - .16, gx + gw + 16, Y1 + 1.5, H1, kam); box(gx - 1.45, Y1 - .08, H1 - .2, gx + gw + 16, Y1, H1, kam, .02); zubcy(gx - 1.3, gx + gw + 16, Y1 - .08, H1, kam); box(gx - .3, Y1 - .10, 3.05, gx + gw + .3, Y1, 3.17, kant, .02)
    bashnya(gx - 1.55, Y1 + .5, 1.3, 5.3, kam); bashnya(gx + gw + 1.55, Y1 + .5, 1.3, 5.3, kam)
    wd = derevo('vorota', (128, 76, 40), (62, 32, 16)); iron_ = mat('zhelezo', (74, 68, 62), .5, 1, .4, 40, .3)
    for s_, x_, a_ in ((1, gx + .05, 1.2), (-1, gx + gw - .05, math.pi - 1.2)):
        do = set(D.objects); box(0, -.05, 0, 1.28, .05, 2.75, wd, .01); [sph(.14 + .25 * i, -.06 * s_, .3 + .42 * j, .03, iron_, .7) for i in range(5) for j in range(6)]; [box(0, -.065, z_, 1.28, .065, z_ + .09, iron_, .01) for z_ in (.5, 1.4, 2.3)]; vmeste(do, (x_, Y1 + 1.45, h_(x_, Y1)), (0, 0, a_))
    Y2, H2 = 28., 6.9; prolyot(Y2, gx + .2, gw - .4, 2.0, H2, kam2, 1.8, kam, kant, 2.2, 24., .42); box(gx - 2., Y2 - .06, H2 - .2, gx + gw + 24, Y2 + 1.8, H2, kam2); zubcy(gx - 2., gx + gw + 24, Y2 - .06, H2, kam2, .8, .55, .7); bashnya(gx - 2.1, Y2 + .8, 1.9, 8.6, kam2, -3, 16); bashnya(gx + gw + 5.5, Y2 + .6, 1.8, 8.6, kam2, -3, 16)
    cx0, cy0 = gx - 1.55, Y1 + .5; P_ = [(-27.5, 118.), (-6., 108.)]
    
    
    # город за стеной: плоские крыши, купол и минарет; Девичья башня у моря
    dm = [mat('dom%d' % i, c, .9, 0, .5, 12, .3) for i, c in enumerate(((214, 180, 128), (196, 160, 112), (226, 196, 146)))]
    for i in range(46):
        y = q.uniform(84, 114); x = q.uniform(-24, 20); w = q.uniform(3, 6); d = q.uniform(3, 6); z = h_(x, y); hh = q.uniform(2.6, 5.4)
        if ((x + 35) / 12) ** 2 + ((y - 118) / 12) ** 2 > 1: box(x - w, y - d, z - 2, x + w, y + d, z + hh, dm[i % 3])
    biryuza = mat('biryuza', (40, 132, 140), .3, 0, .2, 9, .3); lathe([(3.6, 0), (3.6, 1.2), (3.2, 2.6), (2.1, 3.9), (.8, 4.6), (0, 4.8)], -8., 96., h_(-8, 96) + 4.4, biryuza, 1, 48); lathe([(.9, 0), (.8, 13), (1.2, 13.3), (1.2, 14), (.7, 14.2), (.6, 16), (0, 17.5)], -2.5, 99., h_(-2.5, 99) - 1, dm[2], 1, 24)
    tx, ty = -44.5, 170.; tz = -7.6; lathe([(9.6, 0), (8.8, 1.5), (0, 1.8)], tx, ty, tz, dm[1], 1, 48); qk = kirpich('qiz', (206, 170, 120), (170, 136, 94), (110, 88, 64), 1, .5, 2.2, .9, 'XZ', .8); pr = [(8.0, 0), (7.6, 12.)]; z_ = 12.
    while z_ < 27.5: pr += [(7.55, z_), (7.55, z_ + .40), (7.40, z_ + .44), (7.40, z_ + .76), (7.55, z_ + .80)]; z_ += .80
    pr += [(7.6, 28.2), (7.75, 28.4), (7.75, 29.6), (7.2, 29.6), (7.2, 28.8), (0, 28.8)]; lathe(pr, tx, ty, tz, qk, 1, 96); do = set(D.objects); box(-13.5, -2.1, 0, -6, 2.1, 26.5, qk); lathe([(2.1, 0), (2.1, 26.5), (0, 26.5)], -13.5, 0, 0, qk, 1, 32); vmeste(do, (tx, ty, tz), (0, 0, math.pi * .78))
    o = reka(100, 900, -6.4, (22, 84, 120), 1.); o.scale = (9, 1, 1); [setattr(nd.inputs[0], 'default_value', .42) for nd in o.data.materials[0].node_tree.nodes if nd.type == 'MIX_SHADER']
    # ковёр у ворот и люди
    kover(-1.02, .78, h_(-1., .8) + .006, 2.7, 1.45, imat('kv1', 'baku/carpet1.png', .95, .5, 1.25), .06, 0, .003)
    MESTA = (('sisianov', -1.62, .75, 1.15, -5, 6), ('acarci', -.60, .85, -1.15, 5, -4), ('atici', .20, 1.50, -1.09, 0, 0))
    for n, x, y, a, vv, vb in MESTA: L_MUG[n] = r = chelovek(n, x, y, h_(x, y) + .008, a, vv, vb); bpy.context.view_layer.update()
    uzor('acarci', '../ashiq/parcha_q.png', .9); shtany('sisianov', L_MUG['sisianov'])
    n = 'atici'; b, M, o = TELO[n]; P = LQ.LT.aba(n, b, M, o); nu, nv = P.shape[:2]; u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(1, 0, nv), indexing='ij'); m = imat('aba' + n, 'telebe/aba_g.png', .85, .25, .62); m.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = .25; a = grid_ob('aba', P, m, np.stack([u, v], -1)); a.parent = L_MUG[n]; g = a.modifiers.new('s', 'SOLIDIFY'); g.thickness = .09; g.offset = 1
    for n, r in L_MUG.items():
        for c_ in r.children_recursive:
            for g in c_.modifiers:
                if g.type == 'SUBSURF' and c_.name.startswith(('hand', 'robe', 'skirt', 'top')): g.levels = g.render_levels = 1 if c_.name.startswith(('hand', 'robe')) else 0
            if c_.type == 'CURVE' and c_.name.startswith('sash'): c_.data.resolution_u = 4; c_.data.bevel_resolution = 3
    bpy.context.view_layer.update(); H_ = lambda n, L: na_ruke(L_MUG[n], TELO[n][0], TELO[n][1], L)
    # блюдо с ключами в руках старика
    fl, fr = H_('acarci', 'L'), H_('acarci', 'R'); pl, pr_ = [(f('finger3-1') + f('wrist')) / 2 for f in (fl, fr)]; c = (pl + pr_) / 2; d = (pl - pr_).normalized(); fw = Vector((0, 0, 1)).cross(d); fw = fw if fw.y < 0 else -fw; c = c + fw * .10 + Vector((0, 0, .030)); print('БЛЮДО', c, (pl - pr_).length)
    do = set(D.objects); tray(0, 0, 0, .235, silver); ring(0, 0, .078, .233, .006, zol); klyuch((-.01, .03, .040), .5, .74, st); klyuch((.03, -.04, .048), -.35, .70, st, .05); klyuch((-.04, -.01, .062), 1.5, .62, lat, .08); ring(-.12, .07, .040, .05, .006, st); vmeste(do, tuple(c), (.22, 0, 0))
    # пистолет
    f = H_('atici', 'R'); f2, f5, wr = f('finger2-1'), f('finger5-1'), f('wrist'); kn = (f2 + f5) / 2; up = (f2 - f5).normalized(); fd = (kn - wr).normalized(); tg = Vector((-1.62, .75, 1.50)); dd = (tg - kn).normalized(); dd = (dd * .6 + fd * .4).normalized(); print('ПИСТОЛЕТ', kn, fd, dd); tapanca(kn - up * .01 + fd * .012, dd, up, 1.35)
    # шпага генерала
    f = H_('sisianov', 'L'); ph = (f('finger3-1') + f('wrist')) / 2; fa = Vector((math.sin(1.15), -math.cos(1.15), 0)); dn = (Vector((0, 0, -1)) - fa * .55).normalized(); chn = kozha('nozhny', (40, 30, 26), (16, 12, 10)); rod(ph + dn * .04, ph + dn * .88, .014, chn, .009); rod(ph + dn * .80, ph + dn * .90, .0105, zol, .006); rod(ph - dn * .13, ph + dn * .045, .0125, zol, .0135); sph(*(ph - dn * .145), .022, zol, 1); ring(*(ph + dn * .04), .045, .006, zol, dn.to_track_quat('Z', 'Y').to_euler()); curve([tuple(ph + dn * .04 + fa * .045), tuple(ph - dn * .05 + fa * .06), tuple(ph - dn * .13 + fa * .012)], .005, zol)
    # казаки конвоя слева, люди хана у ворот
    for i, (x, y, a, p, kw) in enumerate(((-15.6, 30., 1.25, 0, dict(face=1, coatc='#1f2a4a', acc='#b8b0a0', hatc='#15110f', gun=1)), (-17.5, 34., 1.1, 0, dict(face=3, coatc='#27304e', acc='#b8b0a0', hatc='#1c1512', hs=dict(mul=.5))), (-40., 60., 1.3, 0, dict(face=4, coatc='#1f2a4a', acc='#b8b0a0', hatc='#15110f', gun=1, hs=dict(mul=.75))))): vsadnik(x, y, h_(x, y) - .02, a, (i * .37) % 1, p, **kw)
    for i, (x, y, a, kw) in enumerate(((-2.9, 15.5, -.5, dict(face=2, coatc='#7a2a22', acc='#d8b45a', hatc='#1c1512', gun=1)), (.9, 16.5, -.9, dict(face=5, coatc='#2f5a3c', acc='#d8b45a', hatc='#2a1f18', gun=1)), (3.0, 15., -1.1, dict(face=4, coatc='#8a6a2a', acc='#d8b45a', hatc='#1c1512', gun=1)), (5.2, 17.5, -1.0, dict(face=1, coatc='#24466a', acc='#c99a3a', hatc='#2a1f18')))): vsadnik(x, y, h_(x, y) - .01, a, (i * .31) % 1, 1, **kw)
    # низкое зимнее солнце слева спереди, тёплый свет на лицах
    solnce((.70, .58, -.30), 7.0, (1, .66, .36), .015); prozhektor((-2.6, -3.4, 2.5), (-1.0, .8, 1.2), 380, .66, (1, .82, .60), .35, .7); prozhektor((1.8, -2.9, 2.2), (-.6, 1.0, 1.25), 300, .62, (1, .78, .56), .4, .7); myagko(-1.0, -1.2, .9, 8, .4, (1, .80, .58))
    nebo(((0, (255, 192, 96)), (.08, (255, 156, 92)), (.20, (232, 124, 122)), (.38, (132, 122, 200)), (1, (50, 90, 180))), (255, 214, 170), .72, (.48, .70), .8); return dict(exp=.34, f=11, ten=.78, verh=.05)
