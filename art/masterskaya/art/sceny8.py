"""Восьмая партия: землетрясение, паломничество."""
def zelzele():   # после землетрясения: битый кирпич и изразцы, расколотый кувшин, упавшая лампа погасла, ключ от дома; без людей
    global CAM, TGT, COOL, WARM; COOL = 30; WARM = (WARM[0], WARM[1] * .4); CAM, TGT = (.40, -2.25, 1.35), (.32, .20, .06); zemlya((112, 98, 82), 240, ((150, 134, 112), (120, 104, 86), (168, 152, 130)))
    br = [mat('kr%d' % i, c, .95, 0, .7, 22, .4) for i, c in enumerate(((158, 96, 62), (176, 118, 80), (140, 84, 58)))]; ash = mat('izv', (196, 184, 160), .98, 0, .6, 14, .4); sin_ = [mat('izr%d' % i, c, .12, 0, .2, 30, .1) for i, c in enumerate(((24, 108, 128), (26, 58, 130), (214, 200, 164)))]
    def kirp(x, y, z, a, b, c, m, L=.26, W=.125, H=.062, face=None):
        o = box(-L / 2, -W / 2, -H / 2, L / 2, W / 2, H / 2, m, .006); o.location = (x, y, z); o.rotation_euler = (b, c, a)
        if face: q = box(-L / 2 + .004, -W / 2 + .004, H / 2, L / 2 - .004, W / 2 - .004, H / 2 + .010, face, .003); q.location = (x, y, z); q.rotation_euler = (b, c, a)
    for r_ in range(6):   # уцелевший угол кладки, край ступенями
        for k in range(6 - r_): kirp(-1.10 + k * .272 + (r_ % 2) * .136, 1.02, .034 + r_ * .070, R(-.02, .02), 0, 0, br[(k + r_) % 3])
    for i in range(46):   # осыпь
        t = R(0, 1); x = -.80 + .95 * t + random.gauss(0, .16); y = .66 - .20 * t + random.gauss(0, .11); z = max(.034, .20 * (1 - t) - abs(y - .66) * .3 + R(0, .05)); s = R(.55, 1); kirp(x, y, z, R(0, 3.1), R(-.5, .5), R(-.4, .4), (br + [ash])[i % 4], .26 * s, .125, .062)
    for x, y, a, b, k in ((-.62, -.10, .4, .06, 0), (-.40, -.32, 1.1, -.05, 1), (-.76, -.34, 2.2, .04, 2), (.40, .30, -.3, .12, 0), (.60, -.10, .9, .05, 1)): kirp(x, y, .030, a, b, .03, br[2], .19, .19, .036, sin_[k])   # изразцы
    for i in range(26): o = sph(R(-.95, .75), R(-.55, .35), .008, R(.010, .024), (br + sin_)[i % 6], .6); o.rotation_euler = (R(0, 3), R(0, 3), 0)
    # кувшин лежит расколотый: тулово с выбитым краем и черепки
    n, m_ = 48, 14; pr = [(0, 0), (.06, 0), (.075, .01), (.10, .06), (.135, .13), (.150, .20), (.145, .27), (.115, .33), (.075, .37), (.055, .40), (.052, .44), (.062, .47), (.070, .48), (.064, .485)]; V = [(r * math.cos(a), r * math.sin(a), z) for r, z in pr for a in [2 * math.pi * j / n for j in range(n)]]; hole = lambda i, j: 4 <= i <= 8 and abs((j - 14)) < (7 - abs(i - 6) * 1.6 + (2 if (i + j) % 3 == 0 else 0)); f_ = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m_ - 1) for j in range(n) if not hole(i, j)]
    o = ob('bit', V, f_, clay, None, True); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .012; o.location = (-.12, -.14, .146); o.rotation_euler = (math.pi / 2, 0, .95)
    for x, y, a, s in ((.24, -.22, .3, 1.), (.02, -.44, 1.9, .8), (.36, -.14, 2.7, .7), (-.14, -.50, .9, .55), (.18, -.08, 1.2, .5)):
        P = [(u * s, v * s, .030 * s * (1 - (u / .09) ** 2)) for u, v in ((-.08, -.03), (-.03, -.07), (.05, -.05), (.085, .01), (.03, .06), (-.05, .05))]; o = ob('cher', P + [(0, 0, .032 * s)], [(k, (k + 1) % 6, 6) for k in range(6)], clay); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .012; o.location = (x, y, .010); o.rotation_euler = (0, 0, a)
    o = lathe([(0, 0), (.10, 0), (.105, .012), (.05, .035), (.030, .06), (.028, .12), (.040, .15), (.026, .18), (.026, .26), (.05, .285), (.105, .305), (.115, .325), (.10, .325), (.04, .30), (0, .30)], 0, 0, 0, bra, 1.05, 56); o.location = (.72, .22, .112); o.rotation_euler = (1.61, 0, -1.9)   # светильник упал
    K_ = (.30, -.46, .026); klyuch(K_, 2.75, .95, mat('klz', (150, 142, 128), .30, 1, .4, 40, .3))   # ключ от дома, которого больше нет; луч падает на него
    S_ = (-1.25, 1.35, 2.35); d = [a - b for a, b in zip(K_, S_)]; q = math.sqrt(sum(a * a for a in d)); l = D.lights.new('luch', 'SPOT'); l.energy = 170; l.color = (.80, .89, 1); l.spot_size = .15; l.spot_blend = .5; l.shadow_soft_size = .03; o = D.objects.new('luch', l); sc.collection.objects.link(o); o.location = S_; o.rotation_euler = (math.acos(-d[2] / q), 0, math.atan2(-d[0], d[1]))
    m = D.materials.new('pyl'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N_, L_ = t.nodes.new, t.links.new; o_ = N_('ShaderNodeOutputMaterial'); mx = N_('ShaderNodeMixShader'); tr = N_('ShaderNodeBsdfTransparent'); e = N_('ShaderNodeEmission'); e.inputs[0].default_value = (.50, .62, .82, 1); e.inputs[1].default_value = .55; u = N_('ShaderNodeTexCoord'); sp = N_('ShaderNodeSeparateXYZ'); no = N_('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 4; no.inputs['Detail'].default_value = 6; L_(u.outputs['Object'], no.inputs['Vector']); L_(u.outputs['UV'], sp.inputs[0])   # пыль в луче
    def M_(op, a_, b_): q_ = N_('ShaderNodeMath'); q_.operation = op; q_.use_clamp = True; [L_(v, q_.inputs[i]) if hasattr(v, 'links') else setattr(q_.inputs[i], 'default_value', v) for i, v in enumerate((a_, b_))]; return q_.outputs[0]
    X_, Y_ = sp.outputs[0], sp.outputs[1]; ed = M_('MULTIPLY', M_('MULTIPLY', X_, M_('SUBTRACT', 1., X_)), 4.); f_ = M_('MULTIPLY', M_('MULTIPLY', M_('MULTIPLY', ed, ed), M_('MULTIPLY', no.outputs[0], M_('MULTIPLY', Y_, 6.))), .30); L_(f_, mx.inputs[0]); L_(tr.outputs[0], mx.inputs[1]); L_(e.outputs[0], mx.inputs[2]); L_(mx.outputs[0], o_.inputs[0])
    P = lambda t, w: (S_[0] + d[0] * t + w * .86, S_[1] + d[1] * t + w * .1, S_[2] + d[2] * t + w * .5); ob('luch', [P(0, -.05), P(0, .05), P(.99, .17), P(.99, -.17)], [(0, 1, 2, 3)], m, [(0, 1), (1, 1), (1, 0), (0, 0)])
    pl = mat('pylk', (200, 215, 240), .5, 0, 0, 1, 0, ((190, 212, 245), 1.6)); [sph(*[a + random.gauss(0, .045) * (.4 + t) for a in P(t, 0)], R(.0012, .0032), pl) for t in [R(.35, .96) for i in range(90)]]
def ziyaret():   # паломничество: посох с узлом, фляга, чётки, медная лампа, Коран в чехле на подставке, хлеб в платке, зелёный платок
    stol('carpet2.png', 'carpet1.png'); pillow(-1.0, 2.4, .2, 1.5, .7, .5, velg); lea = mat('kj', (112, 58, 30), .55, 0, .6, 30, .3); gold_ = mat('zoloto', (226, 168, 66), .26, 1, .3, 60, .15); grn = mat('plt', (34, 92, 58), .9, 0, .5, 90, .3); kn = mat('koja', (92, 24, 26), .5, 0, .5, 50, .25)
    for s in (1, -1):   # складная подставка-рахле: две доски крестом
        V = []; w = .19; th = .008; U = lambda t, d: (d * s * (t - .30) * .42, 0, .02 + t * .34)
        for y in (-w, w):
            for t, q in ((0, th), (1, th), (1, -th), (0, -th)): p = U(t, 1); V.append((p[0] - .24 + q * .8, y - .08, p[2] + q * s * .6))
        ob('rah', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], woodl)
    B0 = set(sc.objects); box(-.20, -.145, 0, .20, .145, .012, kn, .004); box(-.20, -.145, .064, .20, .145, .076, kn, .004); box(-.20, -.145, 0, -.186, .145, .076, kn, .005); box(-.188, -.135, .012, .188, .135, .064, paper)
    for k in (.45, .40): P = [(.40 * k * u, .29 * k * v, .0775) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; [rod(P[i], P[(i + 1) % 4], .0022, gold_) for i in range(4)]
    n = 32; ob('med', [(0, 0, .079)] + [((.070 + .012 * math.cos(4 * b)) * math.cos(b), (.052 + .010 * math.cos(4 * b)) * math.sin(b), .078) for b in [i * 6.2832 / n for i in range(n)]], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], gold_); E = D.objects.new('kn', None); sc.collection.objects.link(E)
    for o in set(sc.objects) - B0 - {E}: o.parent = E
    E.location = (-.24, -.08, .296); E.rotation_euler = (.0, 0, 0)
    rod((-1.05, .36, .030), (.44, .60, .030), .019, woodl, .016); sph(.445, .601, .030, .030, gold_, .9)   # посох
    B0 = set(sc.objects); V = []; F_ = []; n, k_ = 40, 12   # узел из зелёного платка на посохе
    for i in range(k_ + 1):
        t = i / k_
        for j in range(n): b = 2 * math.pi * j / n; r = .185 * math.sin(math.pi * min(.97, .08 + .86 * t)) ** .62 * (1 + .05 * math.sin(7 * b + 3 * t) * t); V.append((r * math.cos(b), r * .86 * math.sin(b), .235 * t ** .9))
    F_ = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k_) for j in range(n)]; ob('uzel', V, F_, grn, None, True); sph(0, 0, .245, .040, grn, .8); [curve([(0, 0, .25), (.05 * math.cos(b), .05 * math.sin(b), .29), (.12 * math.cos(b), .12 * math.sin(b), .262), (.165 * math.cos(b), .165 * math.sin(b), .205)], .024, grn, taper=lambda t: .6 + .8 * math.sin(math.pi * min(1, t * .9))) for b in (.4, 2.3, 3.6, 5.3)]; E = D.objects.new('uz', None); sc.collection.objects.link(E)
    for o in set(sc.objects) - B0 - {E}: o.parent = E
    E.location = (-.60, .66, .008)
    o = lathe([(0, 0), (.09, .004), (.135, .03), (.150, .065), (.135, .10), (.09, .126), (0, .13)], 0, 0, 0, lea, 1.05, 56); o.location = (.32, .26, .008); rod((.43, .36, .07), (.505, .43, .07), .026, bra); sph(.515, .44, .07, .023, bra, .9); curve([(.24, .37, .075), (.16, .40, .03), (.06, .30, .012), (.06, .12, .012), (.20, .04, .012), (.40, .04, .012), (.49, .12, .03), (.455, .19, .075)], .008, lea)   # кожаная фляга на ремне
    B = [(.40 + .19 * math.cos(t) * (1 + .10 * math.sin(3 * t)), -.20 + .095 * math.sin(t) * (1 + .12 * math.cos(2 * t))) for t in [2 * math.pi * i / 34 for i in range(34)]]; am = mat('yantar', (178, 84, 22), .15, 0, .1, 9, .1, None, .3); [sph(x, y, .017, .0155, am) for x, y in B]; sph(.612, -.20, .020, .021, gold_); curve([(.62, -.20, .018), (.66, -.225, .012), (.70, -.26, .010)], .008, grn)
    lamp(.58, .86, .004)
