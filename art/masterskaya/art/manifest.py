"""Манифест о Грузии, Тифлис, 1801: на площади перед Сионским собором русский чиновник в мундире и двууголке читает свиток; перед ним три тавада — старик в парче, молодой в чёрной чохе с рукой на кинжале, плечистый со сжатыми кулаками.
Между ними стол под ковром: царская корона на подушке и сложенное знамя. Читает manifest_pole.py после ganja.py (оттуда хват). Людей считает lyudi/dvor/lyudi_manifest.py, знамя рисует tex_manifest.py. Письма и гербов нет."""
def korona(zol, barh):   # царская корона: обруч в камнях, восемь зубцов с жемчугом, дуги сходятся под державой с крестом, внутри бархат
    lathe([(.093, 0), (.103, 0), (.105, .056), (.095, .056)], 0, 0, 0, zol, 1, 64); [ring(0, 0, z, .105, .0045, zol) for z in (.003, .054)]; sph(0, 0, .082, .093, barh, 1.05)
    km = [mat('kam%d' % i, c, .08, 0, 0, 1, 0) for i, c in enumerate(((170, 16, 30), (18, 120, 70), (30, 60, 150)))]; pe = perl()
    for k in range(16): a = 6.2832 * k / 16; sph(.106 * math.cos(a), .106 * math.sin(a), .029, .012 if k % 2 == 0 else .008, km[k % 3] if k % 2 == 0 else pe, .8)
    for k in range(8):
        a = 6.2832 * k / 8; c, s = math.cos(a), math.sin(a); sph(.102 * c, .102 * s, .078, .019, zol, .7); sph(.102 * c, .102 * s, .104, .010, pe); curve([(.100 * c, .100 * s, .058), (.122 * c, .122 * s, .125), (.082 * c, .082 * s, .180), (.012 * c, .012 * s, .176)], .0058, zol)
        [sph(r_ * c, r_ * s, z_, .0065, pe) for r_, z_ in ((.119, .105), (.116, .145), (.092, .176), (.058, .184))]
    sph(0, 0, .190, .024, zol); ring(0, 0, .190, .0245, .004, km[0]); box(-.0055, -.004, .208, .0055, .004, .278, zol, .002); box(-.024, -.004, .244, .024, .004, .255, zol, .002)
def stoit(x, y, z, k, pose='belt', **kw):   # стоящий горожанин из моделей карты, лицом к чтецу
    L = _L[0]; L.HATS.extend(n for n in L.MAN['names'] if (n[:2] == 'v_' or n in ('lapc', 'lape')) and n not in L.HATS); a = math.atan2(-1.0 - x, y - .6) + (k % 5 - 2) * .06; O = L.walker(.13 * k, pose='talk' if pose == 'talk' else 'swing', A=.07, **kw)[0]; E = D.objects.new('st', None); sc.collection.objects.link(E)
    for o in O:
        if o.parent is None: o.parent = E
    E.location, E.rotation_euler, E.scale = (x, y, z), (0, 0, a), (.1, .1, .1)
NAROD = [dict(face=f, coatc=c, acc=a_, hatc=h, arms=0, gun=0) for f, c, a_, h in ((1, '#5a2a22', '#d8b45a', '#1c1512'), (3, '#3a3a44', '#b9b0a0', '#2a1f18'), (5, '#27466e', '#c99a3a', '#1c1512'), (0, '#7a3a1c', '#d8b45a', '#4a3826'), (2, '#3f2a4a', '#d8b45a', '#1c1512'), (4, '#6a5a3a', '#c8b890', '#3a2a1c'), (1, '#4a1a1a', '#d8b45a', '#2a1f18'), (2, '#2c4a3a', '#c8b890', '#1c1512'), (3, '#5a4a3a', '#c8b890', '#3a2a1c'), (0, '#8a6a2a', '#7a1f1a', '#1c1512'), (5, '#223a3a', '#d8b45a', '#5a4a3a'))]
def dom_g(a, b, w, d, h, st, dr, q, balk=None, lyudi=0):   # тифлисский дом: стена, черепичная кровля, тёмные окна, резной деревянный балкон с коврами на перилах и людьми
    box(a, b, 0, a + w, b + d, h, st); tm = D.materials.get('okno_t') or mat('okno_t', (26, 20, 18), .6); n = max(2, int(w / 1.5)); ch = D.materials.get('cherep') or kirpich('cherep', (176, 84, 50), (150, 66, 40), (92, 40, 26), 1, .5, .34, .42, 'XY', 1.4)
    quad([(a - .4, b - .5, h - .05), (a + w + .4, b - .5, h - .05), (a + w + .4, b + d / 2, h + 1.5), (a - .4, b + d / 2, h + 1.5)], ch); quad([(a - .4, b + d + .5, h - .05), (a + w + .4, b + d + .5, h - .05), (a + w + .4, b + d / 2, h + 1.5), (a - .4, b + d / 2, h + 1.5)], ch); box(a - .4, b - .55, h - .12, a + w + .4, b - .45, h + .02, dr)
    for e in range(int(h / 2.7)):
        z = .9 + e * 2.7
        for i in range(n): x = a + (i + .5) * w / n; box(x - .28, b - .03, z, x + .28, b + .02, z + 1.25, tm); box(x - .36, b - .07, z - .06, x + .36, b + .02, z, dr); box(x - .36, b - .07, z + 1.25, x + .36, b + .02, z + 1.34, dr); box(x - .36, b - .05, z, x - .29, b + .02, z + 1.25, dr); box(x + .29, b - .05, z, x + .36, b + .02, z + 1.25, dr)
    if (h > 5.2 and q.random() < .75) if balk is None else balk:
        z = 2.75; box(a - .1, b - 1.0, z, a + w + .1, b, z + .10, dr); box(a - .1, b - 1.02, z + .85, a + w + .1, b - .93, z + .93, dr); box(a - .1, b - 1.0, z + .10, a + w + .1, b - .96, z + .30, dr); box(a - .2, b - 1.15, z + 2.25, a + w + .2, b, z + 2.33, dr); box(a - .1, b - 1.0, z + 2.02, a + w + .1, b - .95, z + 2.25, dr); m_ = int(w / .20)
        for i in range(m_ + 1):
            x = a + i * w / m_
            if i % 6 == 0: rod((x, b - .97, z + .1), (x, b - .97, z + 2.25), .05, dr); [box(x + s_ * .05, b - 1.0, z + 1.85 - .0, x + s_ * .32, b - .95, z + 2.02, dr) for s_ in (-1, 1)]
            else: lathe([(0, 0), (.022, 0), (.034, .10), (.016, .22), (.034, .34), (.018, .46), (.026, .55), (0, .55)], x, b - .97, z + .30, dr, 1, 10)
        kv = [D.materials.get('bk%d' % i) or imat('bk%d' % i, 'gurcu/carpet%d.png' % i, .9, .5, 1.1) for i in (1, 2, 3)]; x = a + q.uniform(.3, 1.2); k = 0
        while x + 1.1 < a + w:
            ww = q.uniform(.9, 1.25); ll = q.uniform(.95, 1.5); quad([(x, b - 1.045, z + .95 - ll), (x + ww, b - 1.045, z + .95 - ll), (x + ww, b - 1.045, z + .95), (x, b - 1.045, z + .95)], kv[k % 3], ((0, 0), (1, 0), (1, .8), (0, .8))); quad([(x, b - 1.045, z + .95), (x + ww, b - 1.045, z + .95), (x + ww, b - .90, z + .95), (x, b - .90, z + .95)], kv[k % 3], ((0, .8), (1, .8), (1, .9), (0, .9))); x += ww + q.uniform(.5, 1.6); k += 1
        for i in range(lyudi): stoit(a + (i + .5) * w / lyudi + q.uniform(-.25, .25), b - .55, z + .10, i + 3, ('belt', 'talk', 'belt')[i % 3], **NAROD[(i * 3 + int(a)) % len(NAROD)])
def manifest():
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.45, -3.75, 1.45), (.12, 1.0, 1.42), 40, 4.4; w_ = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_manifest; sys.argv = w_; q = random.Random(7); os.makedirs(H0 + 'mugam', exist_ok=True)
    if not _L: sys.path.insert(0, H0 + '../lyudi/'); cw = os.getcwd(); import lib; os.chdir(cw); _L.append(lib)
    zol = mat('zol_m', (236, 180, 78), .22, 1, .1, 60, .1); st = mat('stal_m', (176, 178, 186), .24, 1, .3, 60, .3); barh = mat('barhat', (122, 14, 30), .9, 0, .4, 160, .2, None, .1); oreh = derevo('oreh_m', (142, 88, 48), (66, 34, 18)); dub = derevo('dub_m', (120, 84, 52), (60, 38, 22), .5, .1)
    tuf = kirpich('tuf', (216, 180, 124), (198, 160, 108), (146, 114, 80), 1, .5, .95, .46, 'XZ', .8); tufY = kirpich('tufy', (216, 180, 124), (198, 160, 108), (146, 114, 80), 1, .5, .95, .46, 'YZ', .8); plit = kirpich('plity', (196, 170, 132), (150, 126, 98), (74, 60, 48), 1, .5, .58, .58, 'XY', 1.6)
    quad([(-90, -8, 0), (90, -8, 0), (90, 130, 0), (-90, 130, 0)], plit)
    # собор вдали слева: неф под двускатной кровлей, барабан с узкими окнами и шатром, крест; колокольня
    cx, cy = -11., 60.; kr = mat('krovlya', (134, 138, 128), .8, 0, .6, 3, .3); tm = mat('proem_m', (24, 18, 16), .8)
    box(cx - 7, cy - 2, 0, cx + 7, cy + 18, 7.5, tuf); box(cx - 11, cy + 4, 0, cx + 11, cy + 10, 7.5, tuf)
    for s in (-1, 1): quad([(cx + s * 7.4, cy - 2.4, 7.4), (cx, cy - 2.4, 10.2), (cx, cy + 18, 10.2), (cx + s * 7.4, cy + 18, 7.4)], kr)
    quad([(cx - 7, cy - 2.02, 7.5), (cx + 7, cy - 2.02, 7.5), (cx, cy - 2.02, 10.1), (cx, cy - 2.02, 10.1)], tuf)
    for s in (-1, 1): quad([(cx + s * 11.3, cy + 3.7, 7.4), (cx + s * 11.3, cy + 10.3, 7.4), (cx + s * 6, cy + 10.3, 9.4), (cx + s * 6, cy + 3.7, 9.4)], kr)
    lathe([(0, 7.5), (3.5, 7.5), (3.5, 12.2), (3.75, 12.3), (3.75, 12.7), (0, 12.7)], cx, cy + 7, 0, tuf, 1, 12); lathe([(3.95, 12.6), (0, 16.6)], cx, cy + 7, 0, kr, 1, 12); box(cx - .09, cy + 6.9, 16.5, cx + .09, cy + 7.1, 18.1, zol); box(cx - .55, cy + 6.9, 17.35, cx + .55, cy + 7.1, 17.55, zol)
    for k in range(12): a = 6.2832 * (k + .5) / 12; do = set(D.objects); box(-.22, -.06, 0, .22, .06, 2.6, tm); vmeste(do, (cx + 3.42 * math.sin(a), cy + 7 - 3.42 * math.cos(a), 8.9), (0, 0, a))
    box(cx - 1.5, cy - 2.08, 0, cx + 1.5, cy - 1.95, 4.3, tm); [box(cx + s * 4.2 - .35, cy - 2.06, 2.2, cx + s * 4.2 + .35, cy - 1.95, 4.6, tm) for s in (-1, 1)]; box(cx - .3, cy - 2.06, 5.4, cx + .3, cy - 1.95, 7.6, tm)
    bx, by = cx + 19, cy + 6; box(bx - 2.3, by - 2.3, 0, bx + 2.3, by + 2.3, 9.5, tuf); [box(bx + s * .0 - .6, by - 2.34, 6.6, bx + .6, by - 2.2, 8.8, tm) for s in (1,)]; lathe([(3.0, 9.4), (0, 13.6)], bx, by, 0, kr, 1, 8)
    # дома Тифлиса с балконами, кипарисы, дальние холмы
    shtuk = [mat('shtuk%d' % i, c, .9, 0, .5, 4, .3) for i, c in enumerate(((226, 204, 164), (212, 178, 136), (232, 216, 186), (198, 160, 120)))]
    for a, b, w, d, h in ((6, 28, 9, 8, 6.2), (16, 30, 8, 8, 8.4), (25, 24, 10, 8, 5.6), (36, 34, 12, 8, 8.8), (-34, 30, 11, 8, 6.4), (-46, 40, 12, 8, 8.6), (4, 44, 10, 8, 8.6), (15, 52, 12, 8, 6.0), (30, 50, 14, 8, 9.0), (-26, 52, 8, 6, 5.4), (48, 44, 12, 8, 6.2), (-60, 50, 12, 8, 6.)): dom_g(a, b, w, d, h, q.choice(shtuk), dub, q)
    dom_g(1.9, 10.5, 8.5, 6, 6.3, tuf, oreh, q, True, 5); dom_g(-13.5, 12.5, 7.6, 6, 6.3, shtuk[1], oreh, q, True, 4); dom_g(11.5, 13, 9, 6, 6.3, shtuk[0], oreh, q, True, 4)
    kip = mat('kiparis', (34, 58, 34), .95, 0, 1., 5, .5)
    for a, b, h in ((-22, 50, 11), (-1.5, 57, 12.5), (1.2, 60, 10.5), (12, 40, 9.5), (-30, 58, 12), (22, 44, 10), (44, 60, 12)): lathe([(0, 0), (.16, 0), (.16, 1.0), (.9, 1.4), (1.25, h * .4), (.8, h * .8), (0, h)], a, b, 0, kip, 1, 20)
    gora(150, 26, 12, (122, 112, 82), (228, 204, 178), .30, 400); gora(300, 52, 21, (140, 128, 110), (232, 212, 190), .5, 700)
    # народ на площади стоит и смотрит на чтеца: модели карты
    for k, (a, b) in enumerate(((-2.7, 3.9), (-3.5, 5.0), (-1.9, 5.3), (-4.6, 4.2), (1.5, 4.3), (2.3, 3.7), (3.1, 4.6), (2.2, 5.6), (.5, 5.8), (-.7, 6.4), (4.0, 3.9), (4.9, 5.0), (3.6, 6.3), (5.8, 4.4), (-5.4, 6.0), (1.3, 7.2), (6.6, 6.0))): stoit(a, b, 0, k, ('belt', 'talk', 'belt', 'staff')[k % 4], **NAROD[k % len(NAROD)])
    # ковёр на плитах, стол под ковром, подушка с короной, сложенное знамя и его древко
    kv = imat('kov_m', 'gurcu/carpet1.png', .9, .5, 1.05); kover(-.25, .95, .004, 4.4, 2.75, kv, 0.)
    tx0, tx1, ty0, ty1, tz = -.42, .60, .22, 1.00, .80; box(tx0 + .03, ty0 + .03, 0, tx1 - .03, ty1 - .03, tz - .01, dub); k3 = imat('kov_s', 'gurcu/carpet3.png', .9, .5, 1.1)
    quad([(tx0, ty0, tz), (tx1, ty0, tz), (tx1, ty1, tz), (tx0, ty1, tz)], k3, ((.0, .18), (1, .18), (1, .82), (.0, .82))); quad([(tx0, ty0 - .004, .12), (tx1, ty0 - .004, .12), (tx1, ty0 - .004, tz), (tx0, ty0 - .004, tz)], k3, ((0, 0), (1, 0), (1, .18), (0, .18)))
    for x_ in (tx0 - .004, tx1 + .004): quad([(x_, ty1, .12), (x_, ty0, .12), (x_, ty0, tz), (x_, ty1, tz)], k3, ((0, .82), (1, .82), (1, 1), (0, 1)))
    rod((tx0, ty0 - .008, .12), (tx1, ty0 - .008, .12), .012, zol); [rod((tx0 + .017 * i, ty0 - .008, .12), (tx0 + .017 * i, ty0 - .008, .065), .0035, zol) for i in range(61)]
    pillow(-.10, .60, tz + .065, .44, .38, .13, barh); [sph(-.10 + sx * .21, .60 + sy * .18, tz + .06, .018, zol) for sx in (-1, 1) for sy in (-1, 1)]
    do = set(D.objects); korona(zol, barh); vmeste(do, (-.10, .60, tz + .105), (0, 0, .3), 1.22)
    zn = imat('znam_m', 'manifest/znamya.png', .38, .2, 1.1)
    def F(u, v):
        s = v * 1.28; x = .20 + .36 * u
        if s < .74: return (x + .012 * math.sin(7 * s), .96 - s, tz + .012 + .010 * math.sin(16 * u + 5 * s) + .016 * math.exp(-((s - .36) / .05) ** 2))
        return (x + .012 * math.sin(7 * s), .205 - .022 * math.sin(11 * u + 1.) * min(1, (s - .74) * 6), tz + .012 - (s - .74))
    tkan_(F, 30, 56, zn, (1., 1.), .004); a_, b_ = Vector((.13, 1.02, tz + .052)), Vector((.66, .26, tz + .052)); rod(tuple(a_), tuple(b_), .013, oreh); d = (b_ - a_).normalized(); rod(tuple(b_), tuple(b_ + d * .13), .018, zol, .001); sph(*b_, .021, zol, .8)
    # люди
    MESTA = (('chinovnik', -1.02, .62, .80, 0, 6), ('agsaqqal', -.02, 1.62, -.50, 0, -6), ('tavadi', -.58, 2.30, -.30, 0, 0), ('igid', .64, 1.86, -.62, 0, 8)); TK = dict(agsaqqal=('../ganja/parcha_x', .95))
    for n, x, y_, a, vv, vb in MESTA:
        L_MUG[n] = r = chelovek(n, x, y_, .008, a, vv, vb)
        tufli_(r, dict(chinovnik=(20, 18, 18), agsaqqal=(110, 40, 28), tavadi=(70, 38, 24), igid=(26, 20, 18))[n], zol)
        if n in TK: uzor(n, TK[n][0] + '.png', TK[n][1])
        for c_ in r.children_recursive:
            for g in c_.modifiers:
                if g.type == 'SUBSURF' and c_.name.startswith(('hand', 'robe', 'skirt', 'top')): g.levels = g.render_levels = 1 if c_.name.startswith(('hand', 'robe')) else 0
    bpy.context.view_layer.update()
    # белые панталоны чиновника: от полы мундира до сапог
    bel = mat('pantalony', (226, 220, 204), .85, 0, .3, 200, .1)
    for L_ in 'LR':
        f = na_ruke(L_MUG['chinovnik'], TELO['chinovnik'][0], TELO['chinovnik'][1], L_); ft = f('foot'); up = Vector((-1.02 + (ft.x + 1.02) * .7, .62 + (ft.y - .62) * .7, .70)); rod((ft.x, ft.y + .02, .40), tuple(up), .060, bel, .072)
    # свиток в руках чиновника: два валика, лист между ними, красная печать на шнуре; письма не видно
    pR, _, _ = _hvat('chinovnik', 'R'); pL, _, _ = _hvat('chinovnik', 'L'); ya = .80; fw = Vector((math.sin(ya), -math.cos(ya), 0)); sd = pL - pR; sd.z = 0; sd.normalize(); per = mat('pergament', (232, 218, 184), .7, 0, .3, 40, .15); W_ = .27
    T0, T1 = pR + fw * .030 - sd * .03, pR + fw * .030 + sd * (W_ - .03); B1, B0 = pL + fw * .030 + sd * .03, pL + fw * .030 - sd * (W_ - .03)
    tkan_(lambda u, v: tuple(T0.lerp(T1, u).lerp(B0.lerp(B1, u), v) + fw * (.022 * math.sin(3.1416 * v) + .006 * math.sin(6.3 * u))), 8, 20, per, (1., 1.), .0015)
    for a_, b_ in ((T0, T1), (B0, B1)): rod(tuple(a_ - sd * .012), tuple(b_ + sd * .012), .015, per); [sph(*(p_ + sd * s_ * .02), .013, oreh) for p_, s_ in ((a_, -1), (b_, 1))]
    c0 = B0.lerp(B1, .5); curve([tuple(c0), tuple(c0 + Vector((0, 0, -.07)) + fw * .01), tuple(c0 + Vector((0, 0, -.14)))], .0028, mat('shnur', (150, 24, 30), .7)); sph(*(c0 + Vector((0, 0, -.16))), .030, mat('surguch', (150, 20, 24), .35, 0, .3, 60, .2), .45)
    # кинжал молодого тавада: рука лежит на рукояти
    pK, _, _ = _hvat('igid', 'L'); ch = mat('rog', (22, 18, 18), .35); dk = Vector((-.22, -.10, -1)).normalized(); h0 = pK + Vector((0, 0, .045)); rod(tuple(h0), tuple(h0 + dk * .11), .013, ch); sph(*h0, .018, st, .8); n0 = h0 + dk * .11; rod(tuple(n0), tuple(n0 + dk * .34), .021, mat('nozhny', (30, 24, 24), .4), .008); [ring(*(n0 + dk * t), .020 - .012 * t / .34, .004, st, tuple(dk.to_track_quat('Z', 'Y').to_euler())) for t in (.01, .10)]; sph(*(n0 + dk * .345), .011, st)
    # низкое закатное солнце слева, длинные тени, тёплый ключ
    solnce((.80, .52, -.21), 6.2, (1, .60, .33), .02); prozhektor((-2.4, -3.4, 2.3), (-.2, .8, 1.25), 700, .72, (1, .74, .50), .4, .7); myagko(.4, -1.6, .8, 9, .5, (1, .74, .52))
    nebo(((0, (255, 196, 120)), (.06, (254, 178, 122)), (.13, (232, 160, 150)), (.22, (164, 146, 186)), (.36, (96, 124, 190)), (1, (52, 88, 160))), (255, 206, 166), .74, (.54, .74), .85); return dict(exp=.56, f=8, ten=.80, verh=.05)
