"""Сцены под открытым небом. Подключает pole.py."""
def uzda(x, y, lea, st):   # узда висит на столбе: оголовье, нащёчные в серебре, удила, повод петлёй, красная кисть
    c = lambda P, r, m=lea: curve([(x + a, y + b, z) for a, b, z in P], r, m); c([(-.080, -.02, .50), (-.098, -.02, .66), (-.095, -.01, .80), (-.062, .08, .935), (0, .155, .985), (.062, .08, .935), (.095, -.01, .80), (.098, -.02, .66), (.080, -.02, .50)], .0115); c([(-.097, -.02, .78), (-.05, -.055, .765), (.05, -.055, .765), (.097, -.02, .78)], .0110); c([(-.094, -.02, .60), (-.05, -.060, .585), (.05, -.060, .585), (.094, -.02, .60)], .0110); c([(-.095, .0, .80), (-.085, -.05, .69), (0, -.075, .655), (.085, -.05, .69), (.095, .0, .80)], .0075)
    [ring(x + k * .080, y - .025, .470, .034, .0062, st, (math.pi / 2, 0, .3 * k)) for k in (-1, 1)]; rod((x - .078, y - .03, .47), (x, y - .05, .462), .0085, st); rod((x, y - .05, .462), (x + .078, y - .03, .47), .0085, st); c([(-.080, -.03, .44), (-.13, -.05, .30), (-.06, -.07, .17), (.05, -.07, .15), (.14, -.05, .28), (.080, -.03, .44)], .0095)
    [sph(x + k * .099, y - .034, z, .0115, silver, .8) for k in (-1, 1) for z in (.55, .64, .70, .84)]; [sph(x + a, y - .066, z, .0105, silver, .8) for a in (-.04, 0, .04) for z in (.766, .586)]; sph(x, y - .078, .676, .020, silver, 1); [rod((x + R(-.008, .008), y - .080, .665), (x + R(-.022, .022), y - .085 + R(-.012, .012), .555 + R(-.01, .01)), .0032, velv) for _ in range(26)]
def qarabagat():
    """кони Карабаха: вечер на летнем пастбище. Седло на жерди в низком солнце слева, на гребне за ним золотистый табун"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.46, -3.25, 1.46), (.40, .9, .77), 35, 4.2
    hf = lambda x, y: .03 * shum(x, y, 1.1, 1) * sm_(1.6, 4, y) + .012 * shum(x, y, 4, 2) * (1 - .9 * np.exp(-((x + .2) / 1.1) ** 4 - ((y - .1) / .8) ** 4)) + .52 * sm_(6, 15, y) * (1 + .18 * np.sin(x * .28 + .6)) - 3.0 * sm_(17, 36, y)
    def cf(x, y, z): k = np.clip(.5 + .5 * shum(x, y, .55, 3), 0, 1)[..., None]; c = np.array((112, 104, 50)) * (1 - k) + np.array((168, 138, 74)) * k; t = (np.exp(-((y - .5) / 1.5) ** 4) * np.exp(-((x + .1) / 1.7) ** 4) * .8)[..., None]; return c * (1 - t) + np.array((150, 116, 76)) * t
    teren(hf, cf); ok = lambda x, y: not (-1.35 < x < 1.15 and -1.2 < y < 1.0) ; kusty(6500, hf, ok, ((128, 116, 56), (158, 134, 78), (96, 102, 50))); kamni(260, hf, lambda x, y: not (-1.2 < x < .95 and -.6 < y < .8), ((140, 124, 104), (112, 102, 90)))
    gora(46, 6, 4, (122, 116, 66), (214, 160, 116), .22, 200); gora(95, 19, 9, (84, 98, 84), (206, 166, 150), .44, 320); gora(190, 58, 14, (206, 204, 210), (196, 176, 190), .46, 520, .86, 3)
    TR = [m for m in D.meshes if m.name.startswith('tr')]; qt = random.Random(9)   # табун на гребне, в дымке: двое пасутся, серый смотрит на нас, тёмный уходит; ноги в траве
    for x, y, a, t, p, m, k, n, w, z in ((-10.2, 20.6, -1.25, .1, 'paset', 'kumral', .1, 0, 0, 1), (-8.3, 19.0, .22, .3, 'stoit', 'boz', .1, 2, 14, 1), (-7.8, 21.4, 2.55, .7, 'stoit', 'tund', .1, 6, 30, 1), (-5.3, 18.8, 1.30, .6, 'paset', 'qizil', .1, 0, 0, 1), (-4.3, 18.3, .95, .45, 'stoit', 'sari', .058, 10, 0, 1.17), (-3.0, 20.8, -1.80, .4, 'stoit', 'kumral', .1, -5, -35, 1), (-1.2, 19.6, 1.85, .55, 'idet', 'tund', .1, 12, 0, 1)):
        h0 = float(hf(np.array(x), np.array(y))); kon(x, y, h0 - .06, a, t, p, m, k, n, w, z)
        for _ in range(90): u, v = x + qt.gauss(0, .75), y - .35 + qt.gauss(0, .5); o = D.objects.new('tr', qt.choice(TR)); sc.collection.objects.link(o); o.location = (u, v, float(hf(np.array(u), np.array(v)))); o.rotation_euler = (0, 0, qt.uniform(0, 6.3)); g = qt.uniform(1.5, 2.5); o.scale = (g, g, g)
    dymka(14.5, 30, 6, .016, (1, .82, .62))
    zh = mat('zherd', (128, 92, 60), .9, 0, .7, 14, .4); lea = mat('remen', (92, 46, 26), .42, 0, .4, 40, .25); st = mat('steel', (170, 166, 156), .32, 1, .3, 40, .2); mat('sedlo', (92, 40, 24), .46, 0, .5, 40, .3); sedlo(-.52, 1.05, .84, lea, zh)
    uzda(.14, .985, lea, st); cloth_(-.92, -.26, 1.42, .84, imat('chul', 'baku/gel2.png', .9, .35, 1.), .014, 5, 4)   # узда на столбе, внизу цена: кошель, письмо под сургучом, новые подковы
    zhel = mat('podk', (104, 99, 92), .46, 1, .5, 70, .35); h1 = max(pol(-.52 + a, .14 + b) for a in (-.08, 0, .08) for b in (-.08, 0, .08)) - .001; podkova2(-.52, .14, h1, .5, zhel, 1.25); g = math.atan2(.13, .15); h2 = max(pol(-.37 + a, .27 + b, .3) for a in (0, .08) for b in (0, .08)); podkova2(-.37, .27, max(h1, h2) + .0055, 2.2, zhel, 1.25, (g, .050))   # вторая краем лежит на первой
    koshel(.10, .28, pol(.10, .28) - .002, mat('kosh', (126, 52, 34), .95, 0, .5, 140, .25), mat('shnur', (64, 40, 26), .9, 0, .6, 200, .2), 1.05); [mon(u, v, pol(u, v) + .001, R(-.10, .10), R(-.10, .10)) for u, v in [(-.06 + R(-.10, .07), .09 + R(-.07, .06)) for i in range(12)]]; konvert(-.72, .34, .036, .12, .36, .23)
    nebo(((0, (238, 184, 128)), (.07, (240, 198, 148)), (.18, (216, 186, 162)), (.36, (140, 160, 186)), (1, (76, 118, 172))), (250, 220, 182), .62); solnce((.86, .44, -.27), 8.5, (1, .68, .38)); myagko(-1.9, -.5, 1.5, 34, .25, (1, .70, .40)); return dict(exp=.22, f=7, ten=.92)
def kehriz():
    """кягриз: раннее утро на сухой равнине. Ворот над устьем колодца, за ним к горам уходит цепь таких же колодцев"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.69, -3.5, 1.72), (.61, 1.1, .82), 33, 4.7; cx, cy = -.38, 1.15
    K = [(cx, cy, 1.)] + [(.90 - .25 * i - .19 * i * i, cy + 5.0 * i + .2 * i * i, 1.5) for i in range(1, 9)]
    def hf(x, y):
        z = .02 * shum(x, y, 1.3, 1) + .010 * shum(x, y, 5, 2)
        for a, b, k in K: r = np.hypot(x - a, y - b) * (1 + .05 * np.sin(3 * np.arctan2(y - b, x - a) + a)); v = 1 - .82 * np.exp(-((x - a) / .42) ** 2) * (y < b) * (k == 1.); q = .05 * (k == 1.); z = z + (.34 * k * v * np.exp(-((r - .92) / .30) ** 2) * (1 + .25 * shum(x, y, 3, 4)) - 2.6 * sm_(.52 + q, .44 + q, r))   # спереди отвал срыт: видно воду
        return z
    hx, hy, hr = -.84, .08, -1.25; el = lambda x, y: np.hypot(((x - hx) * math.cos(hr) + (y - hy) * math.sin(hr)) / .25, ((y - hy) * math.cos(hr) - (x - hx) * math.sin(hr)) / .48)   # место под обручами: эллипс, 1 — их край
    t_ = np.linspace(0, 2 * np.pi, 72, endpoint=False); ex, ey = hx + .215 * np.cos(t_) * math.cos(hr) - .445 * np.sin(t_) * math.sin(hr), hy + .215 * np.cos(t_) * math.sin(hr) + .445 * np.sin(t_) * math.cos(hr); g1, g2, g0 = np.linalg.lstsq(np.c_[ex, ey, np.ones(72)], hf(ex, ey), rcond=None)[0]; hz = g0 + g1 * hx + g2 * hy - .02; hg = (.4 * g1, .4 * g2); hf0 = hf
    def hf(x, y): w = sm_(1.9, 1.08, el(x, y)); return hf0(x, y) * (1 - w) + (hz + hg[0] * (x - hx) + hg[1] * (y - hy)) * w   # отвал здесь срыт площадкой с уклоном 9°: обручи лежат на земле всем краем
    def cf(x, y, z):
        k = np.clip(.5 + .5 * shum(x, y, .7, 3), 0, 1)[..., None]; c = np.array((176, 146, 108)) * (1 - k) + np.array((152, 122, 88)) * k
        for a, b, q in K: r = np.hypot(x - a, y - b); w = (sm_(1.45, .9, r) * (.8 if q == 1. else .62))[..., None]; c = c * (1 - w) + np.array((120, 84, 58)) * w; c = np.where((r < .50)[..., None], np.array((40, 40, 42)), c); w = (sm_(.86, .58, r) * (.75 if q == 1. else 0))[..., None]; c = c * (1 - w) + np.array((52, 42, 38)) * w   # у края земля сырая
        return c
    teren(hf, cf, bump=.9); far_ = lambda x, y: min(math.hypot(x - a, y - b) for a, b, _ in K); kusty(900, hf, lambda x, y: far_(x, y) > 1.5 and not (-1.3 < x < 1.3 and y < .2), ((150, 136, 92), (132, 128, 84)), (.35, .9)); kamni(900, hf, lambda x, y: far_(x, y) > .6 and not (-.60 < x < .62 and -.45 < y < .30), ((168, 146, 118), (138, 118, 96), (186, 166, 138)), (.008, .030))
    lish = lambda x, y: math.hypot(x + .62, y + .13) < .20 or math.hypot(x + .63, y + .19) < .17 or el(x, y) < 1.25 or min(math.hypot(x + .392, y - 2.150), math.hypot(x - .295, y - .669)) < .01
    for o in [o for o in sc.objects if o.name.split('.')[0] == 'k' and lish(o.location.x, o.location.y)]: D.objects.remove(o)   # камни у левой лампы, под обручами, за ободом ведра и у ноги ворота убраны после раскладки: исключение внутри kamni сдвинуло бы все остальные
    gora(70, 6, 21, (136, 112, 88), (196, 176, 172), .25, 240); gora(130, 24, 9, (104, 98, 104), (172, 172, 196), .42, 420); gora(230, 66, 14, (240, 240, 246), (186, 192, 218), .34, 620, .86, 2)
    zh = mat('zherd', (140, 106, 74), .9, 0, .7, 14, .4); zt = mat('zherd2', (108, 78, 52), .85, 0, .7, 14, .4); Zw = 1.02; h_ = lambda x, y: float(hf(np.array(x), np.array(y)))
    for s in (-1, 1):   # козлы: две ноги накрест, вал лежит в развилке
        x = cx + s * .62; zk = Zw - .175; zg = h_(x + s * .05, cy) ; f = (Zw + .075 - zk) / (zk - .22); [brevno((x + s * .05 + d * .030, cy + d * .36, .14), (x + d * .030, cy - d * .36 * f, Zw + .075), .038, .031, 20 + d + 3 * s, .45) for d in (-1, 1)]; [ring(x, cy, zk - .040 + .017 * i, .066, .0085, rope, (.12 * (-1) ** i, .05, i), 1.10) for i in range(5)]
    brevno((cx - .92, cy, Zw), (cx + .90, cy, Zw), .052, .050, 33, .12); tm = mat('tmn', (40, 27, 18), .95, 0, .5, 30, .2)   # один круглый вал
    for s in (-1, 1):   # рукояти продеты сквозь вал крест-накрест; вал торчит дальше них
        for x, a, sd in ((cx + s * .768, 2.25, 41), (cx + s * .838, .68, 47)):   # концы смотрят на нас: видно, где палка входит в вал и где выходит
            d = Vector((0, math.cos(a), math.sin(a))); o = Vector((x, cy, Zw)); rod(o - d * .36, o + d * .36, .0185, zh, .0165); [ring(*(o + d * e * .0515), .0215, .0065, tm, d.to_track_quat('Z', 'Y').to_euler()) for e in (-1, 1)]; rod(o - d * .074 + Vector((-.030, 0, 0)), o - d * .074 + Vector((.030, 0, 0)), .006, zt) ; rod(o + d * .074 + Vector((-.030, 0, 0)), o + d * .074 + Vector((.030, 0, 0)), .006, zt)   # тёмные гнёзда и чеки, чтобы палка не выпала
            
    [ring(cx - .17 + i * .0255, cy, Zw, .058 + .003 * math.sin(i * 3), .0135, rope, (0, math.pi / 2 + R(-.03, .03), 0)) for i in range(14)]; [ring(cx - .08 + i * .0255, cy, Zw, .082, .0135, rope, (0, math.pi / 2 + .05, 0)) for i in range(7)]
    bz = .34; rod((cx + .02, cy - .072, Zw), (cx + .02, cy - .065, bz + .46), .0125, rope); kz = mat('kozha', (88, 62, 46), .86, 0, .8, 22, .42); kz.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .08; kz.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = .2; o = lathe([(0, -.045), (.07, -.038), (.128, -.005), (.160, .05), (.171, .11), (.168, .17), (.160, .23), (.156, .28), (.160, .315), (.148, .315), (.144, .28), (.148, .23), (.155, .17), (.157, .11), (.145, .05), (.10, .01), (0, -.02)], cx + .02, cy - .065, bz, kz, 1.05, 128); tx = D.textures.new('koz', 'CLOUDS'); tx.noise_scale = .16; d = o.modifiers.new('d', 'DISPLACE'); d.texture = tx; d.strength = .034; o.scale = (1.02, .98, 1); [setattr(v, 'co', (v.co.x * f, v.co.y * f, v.co.z)) for v in o.data.vertices for t in (math.atan2(v.co.y, v.co.x),) for f in (1 - (.10 * abs(math.sin(4.5 * t + .5 + 2.2 * v.co.z)) ** .55 - .05) * math.sin(math.pi * min(1, max(0, (v.co.z + .03) / .33))) ** .7,)]   # мягкий кожаный мешок: вертикальные складки
    wx, wy = cx + .02, cy - .065; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); ev = o.evaluated_get(dg); sh_ = -1.95; W_ = []
    for i in range(15):   # шов спереди: нахлёст кожи и грубые стежки; точки берём с самой кожи
        z = bz + .005 + .295 * i / 14; oo = ev.matrix_world.inverted() @ Vector((wx + .5 * math.cos(sh_), wy + .5 * math.sin(sh_), z)); q_ = ev.ray_cast(oo, (ev.matrix_world.inverted() @ Vector((wx, wy, z)) - oo).normalized()); W_ += [ev.matrix_world @ q_[1]] if q_[0] else []
    ny = Vector((math.cos(sh_), math.sin(sh_), 0)); tx_ = Vector((-ny.y, ny.x, 0)); curve([tuple(v + ny * .003) for v in W_], .0065, kz); dr_ = mat('dratva', (186, 156, 108), .9, 0, .4, 60, .2); [curve([tuple(v - tx_ * .016 + ny * .002), tuple(v - tx_ * .006 + ny * .010), tuple(v + tx_ * .006 + ny * .010 + Vector((0, 0, .006))), tuple(v + tx_ * .016 + ny * .002 + Vector((0, 0, .008)))], .0026, dr_) for v in W_[1:-1]]
    vd = mat('vodak', (22, 34, 38), .03, 0, .05, 3, 0); lathe([(0, .245), (.130, .245)], cx + .02, cy - .065, bz, vd, 1.05, 48); lathe([(0, 0), (.62, 0)], cx, cy, -1.8, vd, 1, 64); [R(0, 1) for _ in range(18)]   # вода на дне и в ведре; капель нет, в черноте ямы они читались белыми точками; R — чтобы не сдвинуть остальные случайные числа
    ob_ = mat('obod', (172, 128, 78), .8, 0, .7, 16, .35); ring(cx + .02, cy - .065, bz + .318, .168, .0135, ob_); [ring(wx + .168 * math.cos(t), wy + .168 * math.sin(t), bz + .318, .0175, .0032, dr_, (math.pi / 2, 0, t)) for t in [2 * math.pi * i / 22 for i in range(22)]]; [curve([(cx + .02 + .150 * math.cos(a), cy - .065 + .150 * math.sin(a), bz + .32), (cx + .02 + .10 * math.cos(a), cy - .065 + .10 * math.sin(a), bz + .40), (cx + .02, cy - .065, bz + .48)], .0085, rope) for a in (.4, 2.5, 4.6)]
    gl1, gl2 = glina_mat('gl_kuv', (150, 98, 64), .33), glina_mat('gl_lam', (136, 90, 60), .10)
    # кирка прислонена к ноге козел
    a, b = Vector((.50, .24, h_(.50, .24) - .045)), Vector((.285, .930, .60)); rod(a, b, .021, woodl, .019); n = Vector((.80, .33, .0)).normalized(); w = (b - a).normalized(); q = [b + n * t - w * (t * t * 1.1) for t in (-.27, -.17, -.06, .06, .15, .22)]; curve([tuple(v) for v in q], .032, iron, taper=lambda t: max(.14, 1 - (abs(t - .5) * 2) ** 2.2)); sph(*b, .046, iron, .9)
    cl2 = glina_mat('obruch', (132, 92, 66), .11)   # крепь: узкие овальные обручи из обожжённой глины, стопка и один прислонён
    def obruch(loc, rot, a=.20, b=.43, w=.105, t=.030):
        n = 72; ry = random.Random(round(loc[0] * 97)); ph = [ry.uniform(0, 6.28) for _ in range(6)]; e_ = lambda i, z: .007 * math.sin(3 * 6.28318 * i / n + ph[0] + z * 9) + .003 * math.sin(13 * 6.28318 * i / n + ph[1]) ; V = [(( a + d + e_(i, z)) * math.cos(6.28318 * i / n), (b + d) * math.sin(6.28318 * i / n), z) for d, z in ((0, 0), (t, .012), (t, w - .012), (0, w), (-.004, w / 2)) for i in range(n)]; o = ob('obruch', V, [(k * n + i, k * n + (i + 1) % n, ((k + 1) % 5) * n + (i + 1) % n, ((k + 1) % 5) * n + i) for k in range(5) for i in range(n)], cl2, None, True); o.location = loc; o.rotation_euler = rot; return o
    nn = Vector((-hg[0], -hg[1], 1)).normalized()
    for j, (dx, dy, r) in enumerate(((0, 0, hr), (.012, .008, hr + .06))): o = obruch(tuple(Vector((hx + dx, hy + dy, hz + hg[0] * dx + hg[1] * dy)) + nn * (.104 * j - .010)), (0, 0, 0)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(nn) @ Vector((1, 0, 0)).rotation_difference(Vector((math.cos(r), math.sin(r), 0)))   # два обруча стопкой по уклону площадки, третий лежит позади
    ox, oy, oa = -1.72, 1.62, .5; K_ = [(.21 * math.cos(t) * math.cos(oa) - .44 * math.sin(t) * math.sin(oa), .21 * math.cos(t) * math.sin(oa) + .44 * math.sin(t) * math.cos(oa)) for t in [math.pi * i / 12 for i in range(24)]]; A_ = np.array([(u, v, 1) for u, v in K_]); B_ = np.array([h_(ox + u, oy + v) for u, v in K_]); g1, g2, g0 = np.linalg.lstsq(A_, B_, rcond=None)[0]; o = obruch((ox, oy, g0 - .012), (0, 0, 0)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector((-g1, -g2, 1)).normalized()) @ Vector((1, 0, 0)).rotation_difference(Vector((math.cos(oa), math.sin(oa), 0)))   # третий лежит на ровной земле за отвалом, целиком
    for k in range(5): ring(.05 + R(-.012, .012), .04 + R(-.012, .012), h_(.10, .04) + .02 + k * .032, .185 - .006 * k, .0165, rope)
    curve([(.22, .02, h_(.1, .04) + .17), (.27, -.08, .12), (.23, -.17, .04), (.12, -.22, .025), (.0, -.19, .025)], .0165, rope)
    chiraq(.36, -.03, h_(.36, -.03) - .004, -.25, gl2, 1.10, False); chiraq(-.60, -.19, h_(-.60, -.19) - .004, -3.1, gl2, 1.0, False)   # две лампы, днём не горят
    lathe(JUG, -.37, -.10, h_(-.37, -.10) - .012, gl1, .62, 96)   # один кувшин слева, у колец
    sn = holst_mat('kushak', (40, 66, 122), 60, 130, .6, .006); n, k = 46, 22; x0 = cx - .47; V = []   # синий кушак мастера переброшен через вал
    for i in range(n + 1):
        s_ = -.34 + .74 * i / n   # вдоль ткани: сзади короче, спереди длиннее
        for j in range(k + 1):
            u = j / k - .5; r = .060 + .004 * math.sin(j * 1.9); y_, z_ = (-r * math.sin(s_ / r), Zw + r * math.cos(s_ / r)) if abs(s_) < r * 1.45 else (-math.copysign(r, s_), Zw + r * .12 - (abs(s_) - r * 1.45)); q_ = min(1, max(0, (abs(s_) - .09) / .22)); w = .15 * (1 - .22 * q_); V.append((x0 + u * w + .010 * math.sin(s_ * 9) * q_, cy + y_ - math.copysign(1, s_) * (.016 * math.sin(u * 15 + 1.2 * s_) + .016) * q_, z_))
    o = ob('kushak', V, [(i * (k + 1) + j, i * (k + 1) + j + 1, (i + 1) * (k + 1) + j + 1, (i + 1) * (k + 1) + j) for i in range(n) for j in range(k)], sn, [(j / k, i / n) for i in range(n + 1) for j in range(k + 1)], True); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = .004; [curve([V[n * (k + 1) + j], tuple(Vector(V[n * (k + 1) + j]) + Vector((.004 * math.sin(j), -.003, -.030))), tuple(Vector(V[n * (k + 1) + j]) + Vector((.008 * math.sin(j * 2.), 0, -.058)))], .0022, sn) for j in range(0, k + 1, 1)]
    nebo(((0, (238, 206, 190)), (.06, (236, 214, 206)), (.16, (196, 204, 222)), (.4, (128, 164, 206)), (1, (70, 116, 180))), (250, 232, 226), .78, (.52, .74)); solnce((-.92, .20, -.27), 7.6, (1, .70, .42), .03); return dict(exp=.25, f=8)
def kirpich(n, c1, c2, sh, k=1., off=.5, w=.26, h=.055, pl='XZ', bump=.7):   # кладка по месту: плоский кирпич стены (XZ) или мощёный двор (XY)
    m = D.materials.new(n); m.use_nodes = True; t = m.node_tree; N, L = t.nodes.new, t.links.new; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .95; g = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); c = N('ShaderNodeCombineXYZ'); L(g.outputs['Position'], s.inputs[0]); L(s.outputs[pl[0]], c.inputs[0]); L(s.outputs[pl[1]], c.inputs[1]); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 7; no.inputs['Detail'].default_value = 9; L(g.outputs['Position'], no.inputs['Vector']); v = N('ShaderNodeVectorMath'); v.operation = 'MULTIPLY_ADD'; v.inputs[1].default_value = (.022, .022, 0); L(no.outputs[1], v.inputs[0]); L(c.outputs[0], v.inputs[2])
    q = N('ShaderNodeTexBrick'); q.offset = off; q.inputs['Scale'].default_value = k; q.inputs['Brick Width'].default_value = w; q.inputs['Row Height'].default_value = h; q.inputs['Mortar Size'].default_value = .0055; q.inputs['Mortar Smooth'].default_value = .3; q.inputs['Color1'].default_value = lin(c1); q.inputs['Color2'].default_value = lin(c2); q.inputs['Mortar'].default_value = lin(sh); L(v.outputs[0], q.inputs['Vector']); u = N('ShaderNodeHueSaturation'); r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .3; r.inputs['From Max'].default_value = .7; r.inputs['To Min'].default_value = .68; r.inputs['To Max'].default_value = 1.22; L(no.outputs[0], r.inputs[0]); L(r.outputs[0], u.inputs['Value']); L(q.outputs[0], u.inputs['Color']); L(u.outputs[0], b.inputs['Base Color'])
    a = N('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = -1.; L(q.outputs[1], a.inputs[0]); L(no.outputs[0], a.inputs[2]); p = N('ShaderNodeBump'); p.inputs['Strength'].default_value = bump; p.inputs['Distance'].default_value = .012; L(a.outputs[0], p.inputs['Height']); L(p.outputs[0], b.inputs['Normal']); return m
def baran(x, y, z, a, s=.1, n=34000, pov=-.16):   # баран вблизи: модель карты и настоящее руно завитками; лента на шее, хна на лбу и спине
    K0, s = s / .1, .1   # всё слеплено в размере .1, увеличиваем целиком
    d = json.load(open(H0 + '../lyudi/zveri.json'))['ram']; U = lambda q, t: np.frombuffer(base64.b64decode(d[q]), t); p = U('pos', np.float32).reshape(-1, 3); p = np.stack([p[:, 0], -p[:, 2], p[:, 1]], 1) * s; I = U('idx', np.uint16).reshape(-1, 3).astype(int); pt = U('part', np.uint8); C = (U('col', np.uint8).reshape(-1, 3) / 255.) ** 2.2
    cI = p[I].mean(1); nog = (pt[I[:, 0]] == 1) & (cI[:, 2] < .30); gol = nog | ((pt[I[:, 0]] == 1) & (cI[:, 2] > .50)) | ((cI[:, 1] < -.455) & (cI[:, 2] > .57)); I0, I = I, I[~gol]   # прежние морда и рога убраны
    me = D.meshes.new('baran'); me.from_pydata(p.tolist(), [], I.tolist()); o = D.objects.new('baran', me); sc.collection.objects.link(o); me.polygons.foreach_set('use_smooth', [True] * len(I)); me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.c_[0 * C + _lin((196, 172, 134)), np.ones(len(p))].ravel().astype(np.float32)); m = mat('shk', (120, 90, 60), .8, 0, .6, 60, 0); t = m.node_tree; k = t.nodes.new('ShaderNodeVertexColor'); k.layer_name = 'Col'; t.links.new(k.outputs[0], t.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m); g = o.modifiers.new('w', 'WELD'); g.merge_threshold = .0004; g = o.modifiers.new('s', 'SUBSURF'); g.levels = g.render_levels = 2
    E = D.objects.new('bar', None); sc.collection.objects.link(E); E.location = (x, y, z + .05 * K0); E.rotation_euler = (0, 0, a); E.scale = (K0,) * 3; o.parent = E; WC = _lin(np.array(((244, 230, 200), (234, 214, 176), (214, 190, 150), (176, 74, 30))))   # руно тремя тонами и хна
    T = I[pt[I[:, 0]] == 0]; q = np.random.RandomState(4); e1, e2 = p[T[:, 1]] - p[T[:, 0]], p[T[:, 2]] - p[T[:, 0]]; nn = np.cross(e1, e2); ar = np.linalg.norm(nn, axis=1); nn /= ar[:, None] + 1e-12; J = q.choice(len(T), n, p=ar / ar.sum()); f, h = q.rand(n), q.rand(n); w = f + h > 1; f[w], h[w] = 1 - f[w], 1 - h[w]; P = p[T[J, 0]] + e1[J] * f[:, None] + e2[J] * h[:, None]
    c = P; v = nn[J]; ok = ~((c[:, 1] < -.475) & (c[:, 2] > .60)); hx = ((c[:, 2] > .74) & (c[:, 1] < -.38) & (np.abs(c[:, 0]) < .05)) | ((np.hypot(c[:, 1] - .12, c[:, 0]) < .13 + q.normal(0, .02, n)) & (c[:, 2] > .55)); cv = WC[np.where(hx, 3, q.choice(3, n, p=(.5, .35, .15)))] * np.clip(1 + .14 * shum(c[:, 1] * 9, c[:, 2] * 9, 1., 6) + q.normal(0, .09, n), .55, 1.5)[:, None]; os.environ.get('BEZ') or runo((c - v * .004)[ok], v[ok], cv[ok], E, 7, 4, .0105, .023, .0030, 11)
    def kozha_(name, V, nr, K_, c1, c2, k_, l0, nap):   # короткая шерсть по сетке сечений: V (nr, K_, 3); k_(P) — доля тёмного
        r_ = q.randint(0, (nr - 1) * K_, 9000); i, j = r_ // K_, r_ % K_; u, w = q.rand(len(r_))[:, None], q.rand(len(r_))[:, None]; a_, b_, c_, d_ = V[i, j], V[i, (j + 1) % K_], V[i + 1, (j + 1) % K_], V[i + 1, j]; P = a_ * (1 - u) * (1 - w) + b_ * (1 - u) * w + d_ * u * (1 - w) + c_ * u * w; nn = np.cross(b_ - a_, d_ - a_); nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-9; nn *= np.sign(np.sum(nn * (P - (V.mean(1)[i] + V.mean(1)[i + 1]) / 2), 1))[:, None]
        k = np.clip(k_(P), 0, 1)[:, None]; cv = (_lin(c1) * (1 - k) + _lin(c2) * k) * np.clip(1 + q.normal(0, .17, len(P)), .5, 1.5)[:, None]; d = np.array(nap) + q.normal(0, .2, (len(P), 3)); d -= nn * np.sum(d * nn, 1)[:, None]; d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; l = l0 * q.uniform(.7, 1.3, len(P))[:, None]; _lenty(name, np.stack([P, P + (d + nn * .4) * l * .5, P + (d + nn * .25) * l], 1), nn, cv, np.full(len(P), .0026), _volos('sherst', .78, .25), E)
    nm = mat('noga', (168, 138, 104), .85, 0, .5, 60, .2); km = mat('kopyto', (46, 34, 28), .42, 0, .6, 30, .3)
    for sx in (-1, 1):
        for zad in (0, 1):   # нога: бедро, колено, пясть, бабка, раздвоенное копыто; земля на -.05
            S_ = ((.300, .345, .062, .095), (.325, .265, .052, .074), (.350, .200, .037, .050), (.362, .158, .030, .038), (.350, .115, .0235, .027), (.336, .065, .022, .025), (.330, .022, .029, .032), (.318, -.004, .026, .028), (.312, -.018, .029, .031)) if zad else ((-.235, .345, .060, .080), (-.240, .265, .047, .058), (-.246, .205, .036, .042), (-.256, .158, .038, .041), (-.250, .115, .0245, .026), (-.246, .065, .0225, .024), (-.246, .022, .029, .032), (-.258, -.004, .026, .028), (-.264, -.018, .029, .031)); K1 = 20; x_ = sx * .102
            V = np.array([[(x_ + w * math.cos(t), y_ + d * math.sin(t) * (1 + (.25 * max(0, -math.sin(t)) if .14 < z_ < .17 and not zad else 0)), z_) for t in [6.28318 * j / K1 for j in range(K1)]] for y_, z_, w, d in S_]); o = ob('noga', V.reshape(-1, 3).tolist(), [(i * K1 + j, i * K1 + (j + 1) % K1, (i + 1) * K1 + (j + 1) % K1, (i + 1) * K1 + j) for i in range(len(S_) - 1) for j in range(K1)], nm, None, True); g = o.modifiers.new('s', 'SUBSURF'); g.levels = g.render_levels = 2; o.parent = E
            kozha_('shnog', V, len(S_), K1, (214, 186, 146), (96, 62, 42), lambda P: np.maximum(sm_(.05, .0, P[:, 2]) * .8, .55 * np.exp(-((P[:, 2] - .158) / .022) ** 2)), .014, (0, .15, -1)); yk = S_[-1][0]
            for c in (-1, 1):   # две половинки копыта, носком вперёд
                H1 = [(-.016, .0145, .030, .0), (-.032, .0165, .036, -.006), (-.050, .0180, .042, -.012)]; W_ = [(x_ + c * .0165 + w * math.cos(t), yk + sh + l * math.sin(t) * (1.15 if math.sin(t) < 0 else .8), zz) for zz, w, l, sh in H1 for t in [6.28318 * j / 16 for j in range(16)]]; o = ob('kopyto', W_, [(i * 16 + j, i * 16 + (j + 1) % 16, (i + 1) * 16 + (j + 1) % 16, (i + 1) * 16 + j) for i in range(2) for j in range(16)] + [tuple(range(16)), tuple(range(32, 48))], km, None, True); o.parent = E
    gz = mat('glaz', (150, 92, 30), .06, 0, 0, 1, .1); zr = mat('zrach', (10, 7, 5), .05); uh = mat('morda', (150, 118, 92), .85, 0, .5, 70, .18, None, .15); nos = mat('nos', (120, 84, 72), .55, 0, .5, 50, .2); tem = mat('veko', (74, 52, 40), .8, 0, .3, 40, .2); rg = mat('rog', (158, 130, 92), .55, 0, .6, 24, .35)
    S = ((-.455, .700, .058, .062), (-.500, .705, .064, .070), (-.545, .697, .060, .068), (-.590, .672, .050, .058), (-.635, .640, .043, .048), (-.675, .607, .040, .041), (-.705, .583, .036, .034), (-.722, .570, .022, .020), (-.727, .566, .002, .002)); K_ = 28   # голова по сечениям: лоб, горбатый нос, губы
    V = [(w * math.cos(t) * (1 - .18 * max(0, -math.sin(t))), y - .45 * h * math.sin(t) * .6, z + h * math.sin(t)) for y, z, w, h in S for t in [6.28318 * j / K_ for j in range(K_)]]; o = ob('morda', V, [(i * K_ + j, i * K_ + (j + 1) % K_, (i + 1) * K_ + (j + 1) % K_, (i + 1) * K_ + j) for i in range(len(S) - 1) for j in range(K_)], uh, None, True); g = o.modifiers.new('s', 'SUBSURF'); g.levels = g.render_levels = 2; o.parent = E; N_ = []
    def rogP(k, t):   # рог: виден от корня на темени, дугой наружу и назад, вниз за ухом, вперёд под ним и вверх у щеки
        f = -.55 + 7.2 * t; r = .104 - .046 * t; q_ = min(1, t * 2.4); return (k * (.036 + .088 * q_ * q_ * (3 - 2 * q_) + .034 * t), -.470 + r * math.sin(f), .668 + r * math.cos(f))
    for k in (-1, 1):
        o = sph(k * .0545, -.553, .712, .0185, gz, 1); N_.append(o); o = sph(k * .0705, -.556, .712, .0075, zr, .6); o.scale = (.42, 1.7, .62); N_.append(o)
        N_ += [curve([(k * .0625, -.531, .712), (k * .069, -.543, .729), (k * .068, -.562, .731), (k * .060, -.578, .714)], .0045, tem), curve([(k * .0625, -.531, .710), (k * .068, -.548, .694), (k * .060, -.578, .707)], .0034, tem)]   # веки
        N_ += [curve([(k * .012, -.727, .590), (k * .024, -.718, .598), (k * .030, -.704, .592)], .0032, nos), curve([(0, -.729, .562), (k * .022, -.715, .556), (k * .036, -.685, .566), (k * .040, -.655, .585)], .0016, tem)]   # ноздря, рот
        o = ob('uho', [(k * (.054 + .070 * t), -.515 + .020 * t - .008 * (1 - w * w) * math.sin(math.pi * t), .668 - .052 * t ** 1.4 + .024 * w * math.sin(math.pi * min(1, .18 + .82 * t))) for t in [i / 10 for i in range(11)] for w in (-1, -.5, 0, .5, 1)], [(5 * i + j, 5 * i + j + 1, 5 * i + 6 + j, 5 * i + 5 + j) for i in range(10) for j in range(4)], uh, None, True); g = o.modifiers.new('t', 'SOLIDIFY'); g.thickness = .006; N_.append(o)
        P = [rogP(k, t) for t in [i / 90 for i in range(91)]]; N_.append(rog_(lambda t, k=k: rogP(k, t), .035))
    N_.append(curve([(0, -.728, .586), (0, -.731, .574), (0, -.729, .562)], .0025, tem))
    Vm = np.array(V); r_ = q.randint(0, (len(S) - 2) * K_, 26000); i0, j0 = r_ // K_, r_ % K_; u, w = q.rand(len(r_))[:, None], q.rand(len(r_))[:, None]; A, B_, C_, D_ = (Vm[(i0 + e) * K_ + (j0 + f) % K_] for e, f in ((0, 0), (0, 1), (1, 1), (1, 0)))   # короткая шерсть на морде: без неё голова похожа на маску
    P = A * (1 - u) * (1 - w) + B_ * (1 - u) * w + D_ * u * (1 - w) + C_ * u * w; nn = np.cross(B_ - A, D_ - A); nn /= np.linalg.norm(nn, axis=1)[:, None] + 1e-9; sr = np.stack([0 * P[:, 0], P[:, 1], np.interp(-P[:, 1], [-v[0] for v in S], [v[1] for v in S])], 1); nn *= np.sign(np.sum(nn * (P - sr), 1))[:, None]; ok = P[:, 1] > -.7205; P, nn = P[ok], nn[ok]; m_ = len(P)
    glz = np.exp(-(((P[:, 1] + .555) / .035) ** 2 + ((P[:, 2] - .705) / .030) ** 2)) * (np.abs(P[:, 0]) > .03); rylo = sm_(-.655, -.700, P[:, 1]); pyat = np.clip(shum(P[:, 1] * 9, P[:, 2] * 9 + P[:, 0] * 4, 2.2, 5) - .25, 0, 1) * .8; k = np.clip(np.maximum(np.maximum(glz * .95, rylo * .7), pyat), 0, 1)[:, None]; cv = (_lin((206, 180, 142)) * (1 - k) + _lin((112, 66, 38)) * k) * np.clip(1 + q.normal(0, .16, m_), .5, 1.5)[:, None]
    d_ = np.array([0, .95, .22]) + q.normal(0, .22, (m_, 3)); d_ -= nn * np.sum(d_ * nn, 1)[:, None]; d_ /= np.linalg.norm(d_, axis=1)[:, None] + 1e-9; l = q.uniform(.010, .019, m_)[:, None] * (1 - .4 * rylo[:, None]); gl = np.linalg.norm(np.abs(P) * [1, -1, 1] - np.array([.060, -.553, .712]), axis=1) > .0215; N_.append(_lenty('mordash', np.stack([P, P + (d_ + nn * .45) * l * .5, P + (d_ + nn * .30) * l], 1)[gl], nn[gl], cv[gl], np.full(gl.sum(), .0024), _volos('sherst', .78, .25), E))
    ok = ~((P[:, 1] < -.575) | ((P[:, 2] > .675) & (P[:, 1] < -.505))) & (q.rand(m_) < .16 * (1 + 3 * (P[:, 1] > -.53))); N_.append(runo((P - nn * .003)[ok], nn[ok], WC[q.choice(2, ok.sum())], E, 8, r=.0050, l=.014))   # руно на щеках и под челюстью, редеет к носу
    vv = q.normal(0, 1, (5200, 3)); vv /= np.linalg.norm(vv, axis=1)[:, None]; c_ = np.array([0, -.455, .590]); r_g = np.array([.078, .075, .105]); o = sph(*c_, 1., D.materials['shk'], 1.); o.scale = tuple(r_g); o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.tile([*_lin((196, 172, 134)), 1.], len(o.data.vertices)).astype(np.float32)); o.parent = E; runo(c_ + vv * r_g, vv, WC[q.choice(3, len(vv), p=(.5, .35, .15))], E, 14, 4, .0095, .020, .0030, 10)   # горло под челюстью
    HD = D.objects.new('golova', None); sc.collection.objects.link(HD); HD.parent = E; pv = Vector((0, -.44, .69)); HD.location = pv; HD.rotation_euler = (.10, 0, pov); N_.append(D.objects['morda'])   # поворот головы к зрителю
    o = sph(0, -.462, .700, .072, mat('temya', (206, 184, 148), .9, 0, .5, 60, .2), .92); N_.append(o); vv = q.normal(0, 1, (2600, 3)); vv /= np.linalg.norm(vv, axis=1)[:, None]; vv = vv[vv[:, 2] > -.5]; N_.append(runo(np.array([0, -.462, .700]) + vv * .070 * [1, 1, .92], vv, WC[q.choice(3, len(vv), p=(.5, .35, .15))], E, 12, 4, .0075, .014, .0028, 9))   # темя между рогами: без него за лбом чёрная дыра
    t, rr = q.uniform(0, 6.28, 1400), np.sqrt(q.rand(1400)); cx_, cy_ = .044 * rr * np.cos(t), -.495 + .050 * rr * np.sin(t); N_.append(runo(np.stack([cx_, cy_, .705 + .068 * np.sqrt(np.clip(1 - (cx_ / .070) ** 2, 0, 1)) - .10 * np.clip(-.50 - cy_, 0, None)], 1), np.stack([cx_ * 8, -.25 + 0 * cx_, 1 + 0 * cx_], 1), WC[np.where(rr < .75, 3, 0)] * np.clip(1 + q.normal(0, .12, 1400), .6, 1.4)[:, None], E, 9))   # чёлка и хна на лбу
    for o in N_: o.parent = HD; o.location = Vector(o.location) - pv
    return E
def rezba(n, c, c2, gl=.014):   # резное дерево: звёздная сетка из шебеке выступает над фоном
    m = D.materials.new(n); m.use_nodes = True; t = m.node_tree; N, L = t.nodes.new, t.links.new; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .55; i = N('ShaderNodeTexImage'); i.image = D.images.load(HERE + 'sheb_l.png'); i.image.colorspace_settings.name = 'Non-Color'; x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L(i.outputs[0], x.inputs[0]); x.inputs[6].default_value, x.inputs[7].default_value = lin(c2), lin(c); L(x.outputs[2], b.inputs['Base Color']); p = N('ShaderNodeBump'); p.inputs['Strength'].default_value = 1.; p.inputs['Distance'].default_value = gl; L(i.outputs[0], p.inputs['Height']); L(p.outputs[0], b.inputs['Normal']); return m
def kover(x, y, z, w, h, m, a=0., stoit=0, vol=.004, bah=1, seed=3):   # ковёр длинной стороной w: лежит на полу или висит (stoit=1: y — стена, z — нижний край); бахрома по коротким краям
    nu, nv = 120, 70; u, v = np.meshgrid(np.linspace(-.5, .5, nu), np.linspace(0, 1, nv), indexing='ij'); H_ = vol * (1 + np.sin(u * w * 7 + seed + .8 * np.sin(v * 4))) * (.6 + .4 * np.sin(v * 5 + u * 3 + seed)); ca, sa = math.cos(a), math.sin(a); X = u * w; Y = (v - .5) * h
    P = np.stack([x + X, y - H_ * (1.15 - v), z + v * h - .018 * np.sin(np.pi * (u + .5)) * v], -1) if stoit else np.stack([x + X * ca - Y * sa, y + X * sa + Y * ca, z + H_ + .008], -1); o = setka('kover', P, m, None, False); l = np.zeros(len(o.data.loops), int); o.data.loops.foreach_get('vertex_index', l); (o.data.uv_layers.active or o.data.uv_layers.new()).data.foreach_set('uv', np.stack([v.ravel()[l], 1 - (u.ravel()[l] + .5)], -1).ravel()); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = .008; g.offset = -1
    q = random.Random(seed); nit = mat('bahroma', (222, 204, 166), .95, 0, .3, 90, .2)
    if bah:
        for i, k in ((0, -1), (nu - 1, 1)):
            for j in range(170): p = P[i, min(nv - 1, int(j / 169 * (nv - 1)))]; e = q.uniform(.045, .075); d = q.gauss(0, .012); t = (j / 169 - .5) * h; curve([tuple(p), (p[0] + k * .01, p[1] - .004, p[2] - e * .5), (p[0] + k * .014 + d, p[1] - .004, p[2] - e)] if stoit else [(x + (k * w / 2 + k * f) * ca - (t + d * g) * sa, y + (k * w / 2 + k * f) * sa + (t + d * g) * ca, z + b) for f, g, b in ((-.004, 0, .006), (e * .5, .6, .005), (e, 1, .003))], .0022, nit, res=1)
    return o
def granat(x, y, z, r, seed):   # гранат с короной
    o = sph(x, y, z + r * .93, r, D.materials.get('granat') or mat('granat', (158, 30, 26), .38, 0, .5, 14, .15, None, .1), .94); q = random.Random(seed); a = q.uniform(0, 6.28); k = D.materials['granat']
    for i in range(6): b = a + i * 1.047; c = (x + .1 * r * math.cos(a), y - .15 * r); rod((c[0] + .16 * r * math.cos(b), c[1] + .16 * r * math.sin(b), z + 1.80 * r), (c[0] + .36 * r * math.cos(b), c[1] + .36 * r * math.sin(b), z + 2.16 * r), .13 * r, k, .02 * r)
def qurban():
    """Qurban bayramı: белый день во дворе. Баран с красной лентой и хной у стены, перед ним зелень, медный поднос, нож в ножнах; свет падает сквозь листву"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.50, -3.05, 1.42), (.40, 1.0, .50), 35, 4.0; wall = kirpich('stena', (206, 168, 118), (178, 134, 90), (196, 178, 148)); Y = 3.3
    quad([(-5, -4, 0), (7, -4, 0), (7, Y + .3, 0), (-5, Y + .3, 0)], kirpich('dvor', (186, 140, 98), (160, 112, 76), (122, 96, 70), 1, .5, .30, .30, 'XY', .8))
    x0, w, zs = .62, 1.26, 1.25; xm = x0 + w / 2; A = [(x0, 0), (x0, zs)] + [(xm - w / 2 * math.cos(t), zs + .62 * math.sin(t) ** .8) for t in [i * math.pi / 2 / 14 for i in range(1, 15)]]; A += [(2 * xm - a, b) for a, b in A[::-1][1:]]; n = len(A); O = [(a, 3.2) for a, b in A]; O[0] = (x0, 0)   # стена с дверью под стрельчатой аркой
    quad([(-5, Y, 0), (x0, Y, 0), (x0, Y, 3.2), (-5, Y, 3.2)], wall); quad([(x0 + w, Y, 0), (7, Y, 0), (7, Y, 3.2), (x0 + w, Y, 3.2)], wall); ob('nad', [(a, Y, b) for a, b in A[1:-1]] + [(a, Y, 3.2) for a, b in A[1:-1]], [(i, i + 1, n - 1 + i, n - 2 + i) for i in range(n - 3)], wall); ob('otk', [(a, Y, b) for a, b in A] + [(a, Y + .30, b) for a, b in A], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], mat('otkos', (190, 158, 116), .95, 0, .6, 9, .2)); curve([(a, Y - .01, b) for a, b in A], .030, mat('kant', (40, 106, 118), .35, 0, .3, 14, .25))
    dr = mat('dver', (98, 64, 40), .75, 0, .9, 9, .4)
    box(x0, Y + .30, 0, x0 + w, Y + .34, 2.1, mat('zaden', (30, 20, 14), 1))
    for k in range(8): box(x0 + w * k / 8 + .003, Y + .24, 0, x0 + w * (k + 1) / 8 - .003, Y + .30, 2.0, dr, .006)
    [box(x0 + .02, Y + .215, z, x0 + w - .02, Y + .245, z + .10, dr, .008) for z in (.22, .80, 1.34)]; [sph(x0 + w * (k + .5) / 8, Y + .212, z + .05, .019, iron, .8) for k in range(8) for z in (.22, .80, 1.34)]; [(ring(xm + s * .10, Y + .228, 1.05, .055, .009, iron, (math.pi / 2, 0, 0)), sph(xm + s * .10, Y + .232, 1.105, .017, iron, .8)) for s in (-1, 1)]; box(x0 - .12, Y - .20, 0, x0 + w + .12, Y + .1, .09, mat('porog', (178, 160, 134), .95, 0, .7, 8, .2), .02)
    rz = rezba('rezba', (168, 108, 58), (58, 32, 18))
    for s in (0, 1):
        for z0, z1 in ((.345, .785), (.925, 1.325), (1.465, 1.70)):
            a = x0 + .05 + s * w / 2; b = x0 + w / 2 * (1 + s) - .05; quad([(a, Y + .232, z0), (b, Y + .232, z0), (b, Y + .232, z1), (a, Y + .232, z1)], rz, ((0, 0), (.4, 0), (.4, (z1 - z0) * .62), (0, (z1 - z0) * .62))); [box(c - .012, Y + .218, z0, c + .012, Y + .245, z1, dr, .004) for c in (a, b)]
    kover(-.92, Y - .045, .40, 2.14, 1.30, imat('kv_st', 'baku/gel1.png', .95, .5, 1.15), 0, 1, .011); rod((-2.10, Y - .05, 1.712), (.26, Y - .05, 1.712), .017, mat('shest', (110, 74, 44), .8, 0, .6, 20, .3)); [(rod((g, Y + .01, 1.735), (g, Y - .07, 1.735), .010, iron)) for g in (-1.80, -.06)]   # ковёр вывешен на стену к празднику
    kover(-.02, -.20, 0, 2.50, 1.56, imat('kv_pol', 'carpet1.png', .95, .5, 1.1), .0, 0, .0015)
    baran(-.52, 1.10, 0, .86, .118); ca, sa = math.cos(.86), math.sin(.86); W = lambda u, v, h: (-.52 + 1.18 * (u * ca - v * sa), 1.10 + 1.18 * (u * sa + v * ca), 1.18 * (h + .05)); alaya = mat('lenta', (188, 22, 30), .32, 0, .15, 60, .15)
    sh_ = Vector(W(0, -.115, .13)) - Vector(W(0, 0, 0)); polosa([W(.172 * math.cos(t), -.345 + .146 * math.sin(t), .575 + .130 * math.sin(t)) for t in [i * 2 * math.pi / 40 for i in range(42)]], sh_, .046, .004, alaya, .0008)   # плоская лента на шее, спереди бант
    kb = Vector(W(.085, -.500, .455)); K_ = lambda a, b, c: tuple(kb + Vector((a, b, c))); sph(*K_(0, 0, 0), .021, alaya, 1.15)
    for g in (-1, 1): polosa([K_(g * a, b, c) for a, b, c in ((.006, -.004, 0), (.040, -.022, .012), (.085, -.026, .016), (.112, -.008, .008), (.088, .012, .0), (.042, .010, -.006), (.006, .004, 0))], (-.18 * g, .10, 1), (.018, .044, .056, .058, .054, .040, .018), .0035, alaya, .0008); polosa([K_(g * (.004 + .050 * t + .010 * math.sin(5 * t + g)), -.010 - .020 * math.sin(6 * t + g * min(1, 5 * t)), -.008 - .215 * t * (1 + .12 * g)) for t in [i / 16 for i in range(17)]], (1, .25 * g, .1 * g), [.016 + .030 * min(1, 3 * i / 16) for i in range(17)], .0035, alaya, .0008)
    curve([W(-.12, -.32, .55), (-1.10, 1.9, .38), (-1.75, 2.6, .50), (-2.28, Y - .04, .90)], .010, rope); ring(-2.28, Y - .03, .93, .05, .009, iron, (math.pi / 2, 0, 0))   # верёвка к кольцу в стене
    q = random.Random(9)
    for _ in range(170): a = q.gauss(-.2, .5); x, y = .36 + q.gauss(0, .08), .36 + q.gauss(0, .05); L = q.uniform(.12, .24); z = q.uniform(.020, .08); curve([(x - L * math.cos(a), y - L * math.sin(a), z), (x, y, z + q.uniform(.01, .05)), (x + L * math.cos(a), y + L * math.sin(a), max(.018, z - .02))], .0028, greenm, taper=lambda t: 1.2 - .9 * t, res=1)
    tray(-.56, .06, .014, .44, cop); [granat(*p, i) for i, p in enumerate(((-.74, .22, .036, .066), (-.60, .27, .036, .060), (-.67, .12, .036, .057)))]; hl = mat('hleb', (206, 148, 82), .9, 0, .9, 12, .5)
    for i, (a, b) in enumerate(((-.40, .14), (-.37, .10), (-.42, .09))): lathe([(0, .018), (.05, .016), (.10, .020), (.125, .026), (.140, .014), (.136, 0), (0, 0)], a, b, .037 + .022 * i, hl, 1, 40)   # гранаты и тендирный хлеб на подносе
    x, y = .22, .80; lathe([(0, 0), (.05, 0), (.095, .035), (.112, .075), (.105, .076), (.08, .03), (0, .016)], x, y, .0, cer, .95, 56); lathe([(0, .100), (.03, .094), (.07, .078), (.10, .066)], x, y, .0, mat('sol', (226, 230, 228), .9, 0, .7, 90, .1), .95, 40)   # соль у барана
    kindjal(.16, -.20, .010, .30, 1.1, 0, 1); lathe(JUG, .98, .36, .012, cop, .92, 72); lathe([(0, 0), (.10, 0), (.16, .05), (.20, .10), (.215, .105), (.20, .09), (.15, .035), (0, .02)], .70, .12, .012, cop, 1.0, 64); lathe([(0, .070), (.165, .070)], .70, .12, .012, mat('voda', (70, 96, 100), .02, 0, 0, 1, 0), 1, 48)
    lf = [mat('list%d' % i, c, .55, 0, 0, 3, .25, None, .3) for i, c in enumerate(((84, 122, 44), (112, 142, 54), (62, 98, 38)))]; G = []   # тутовая ветка над двором и её тень
    for m in lf: me = D.meshes.new('l'); me.from_pydata([(0, 0, 0), (.045, .05, .008), (.040, .10, .0), (0, .155, -.02), (-.040, .10, 0), (-.045, .05, .008), (0, .07, -.006)], [], [(0, 1, 6), (1, 2, 6), (2, 3, 6), (3, 4, 6), (4, 5, 6), (5, 0, 6)]); me.materials.append(m); G.append(me)
    def list_(p, k=1.): o = D.objects.new('l', q.choice(G)); sc.collection.objects.link(o); o.location = p; o.rotation_euler = (q.gauss(-.5, .5), q.gauss(0, .5), q.uniform(0, 6.3)); k *= q.uniform(.7, 1.25); o.scale = (k, k, k)
    vet = mat('vetka', (92, 74, 56), .9, 0, .8, 12, .3)
    for P in ([(-3.2, 2.2, 2.3), (-2.0, 2.3, 2.05), (-1.1, 2.4, 1.93), (-.2, 2.3, 1.80)], [(-2.0, 2.3, 2.05), (-1.5, 2.0, 1.85), (-1.05, 1.8, 1.66)], [(-1.1, 2.367, 1.928), (-.6, 2.6, 2.02), (.2, 2.6, 1.98)]):
        curve(P, .022, vet, taper=lambda t: 1.2 - .9 * t)
        for _ in range(120): i = q.randrange(len(P) - 1); t = q.random(); list_([P[i][j] + (P[i + 1][j] - P[i][j]) * t + q.gauss(0, .11) for j in range(3)], .8)
    sd = Vector((.52, .56, -.80)).normalized()
    for _ in range(1500):   # крона вне кадра: пятна света
        g = Vector((q.uniform(-3, 4.5), q.uniform(-2, 3.6), 0)); c = .5 + .5 * math.sin(g.x * 1.7 + 1) * math.sin(g.y * 1.9 + .6)
        if q.random() < c * 1.25 - .25 or (abs(g.x + .2) < .9 and .2 < g.y < 1.7): continue
        list_(g - sd * q.uniform(4.4, 6), 1.9)
    nebo(((0, (196, 208, 220)), (.3, (150, 186, 224)), (1, (84, 138, 206))), (255, 252, 244), .85); solnce(sd, 7.2, (1, .80, .54), .02); return dict(exp=.06, f=8, ten=.80)
def skala(x, y, z, sx, sy, sz, seed, m, det=6, sl=.022):   # глыба: слоистая, с гранями и трещинами
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=det, radius=1, location=(0, 0, 0)); o = bpy.context.object; me = o.data; n = len(me.vertices); V = np.zeros(n * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); q = np.random.RandomState(seed)
    F = q.normal(0, 1, (16, 3)); F /= np.linalg.norm(F, axis=1)[:, None]; k = q.uniform(.62, .95, 16); g = np.min(k / np.clip(V @ F.T, .05, None), axis=1); V = V * np.minimum(g, 1.12)[:, None]   # срезана плоскостями
    for f, a in ((2.1, .10), (5., .045), (11., .020), (24., .009)):
        W_ = q.normal(0, 1, (10, 3)); W_ *= f / np.linalg.norm(W_, axis=1)[:, None]; ph = q.uniform(0, 6.28, 10); V = V * (1 + a * (1 - 2 * np.abs(np.sin(V @ W_.T + ph)).mean(1, keepdims=True)) * 2.4)
    V = V * [sx, sy, sz]; L = V[:, 2] * 5 / max(.4, sz) + .5 * np.sin(V[:, 0] * 2 / sx + seed); V *= 1 + sl * np.sign(np.sin(L * 3.1))[:, None] * np.abs(np.sin(L * 3.1))[:, None] ** .4; me.vertices.foreach_set('co', V.ravel()); me.update(); me.materials.append(m); bpy.ops.object.shade_smooth(); o.location = (x, y, z); o.rotation_euler = (0, 0, q.uniform(0, 6)); return o
def kamen_mat(n, c, c2, k=1., gl=.05):   # скала: наклонные пласты, сетка трещин, зерно; k — мельче, gl — глубина
    m = D.materials.new(n); m.use_nodes = True; t, L, N, M, K, C = _uz(m); b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .9; g = t.nodes.new('ShaderNodeNewGeometry'); mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (.22, .30, 0); mp.inputs['Scale'].default_value = (.55 * k, .55 * k, 5.5 * k); L(g.outputs['Position'], mp.inputs[0])
    pl = N('TexNoise', Vector=mp.outputs[0], Scale=1.3, Detail=7., Roughness=.62)[1]; wr = t.nodes.new('ShaderNodeTexNoise'); wr.inputs['Scale'].default_value = 2.2 * k; wr.inputs['Detail'].default_value = 5; L(g.outputs['Position'], wr.inputs['Vector']); va = t.nodes.new('ShaderNodeVectorMath'); va.operation = 'MULTIPLY_ADD'; va.inputs[1].default_value = (.55 / k,) * 3; L(wr.outputs[1], va.inputs[0]); L(g.outputs['Position'], va.inputs[2]); ms = t.nodes.new('ShaderNodeMapping'); ms.inputs['Scale'].default_value = (1.5 * k, 1.5 * k, .8 * k); L(va.outputs[0], ms.inputs[0]); vo = t.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; L(ms.outputs[0], vo.inputs['Vector']); mk = N('TexNoise', Vector=g.outputs['Position'], Scale=1.1 * k, Detail=3.)[1]; tr = M('MAXIMUM', K(vo.outputs[0], .0, .035), K(mk, .44, .56))
    ze = t.nodes.new('ShaderNodeTexNoise'); ze.inputs['Scale'].default_value = 16 * k; ze.inputs['Detail'].default_value = 10; L(g.outputs['Position'], ze.inputs['Vector']); x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; L(K(pl, .38, .62), x.inputs[0]); x.inputs[6].default_value, x.inputs[7].default_value = lin(c2), lin(c); u = t.nodes.new('ShaderNodeHueSaturation'); L(x.outputs[2], u.inputs['Color']); L(M('MULTIPLY', M('ADD', .55, M('MULTIPLY', tr, .45)), M('ADD', .55, M('MULTIPLY', ze.outputs[0], .9))), u.inputs['Value']); L(u.outputs[0], b.inputs['Base Color'])
    h = M('ADD', M('ADD', M('MULTIPLY', K(pl, .30, .70), 1.), M('MULTIPLY', tr, .55)), M('MULTIPLY', ze.outputs[0], .28)); p = t.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value = 1.; p.inputs['Distance'].default_value = gl; L(h, p.inputs['Height']); L(p.outputs[0], b.inputs['Normal']); return m
def kust(P, seed=3, cols=((96, 108, 52), (124, 122, 58), (74, 88, 46))):   # горный кустарник: веточки от корня, мелкий лист. P — (x, y, z, размер)
    q = random.Random(seed); S = []
    for s in range(3):
        v = []; f = []; mi = []
        for _ in range(70):
            a = q.uniform(0, 6.28); e = q.uniform(.15, 1.1); l = q.uniform(.5, 1.); p = Vector((0, 0, 0)); d = Vector((math.sin(e) * math.cos(a), math.sin(e) * math.sin(a), math.cos(e)))
            for g in range(7):
                p2 = p + d * l / 7; w = .011 * (1 - g / 8); sd = d.cross(Vector((0, -1, .1))).normalized() * w; j = len(v); v += [tuple(p - sd), tuple(p + sd), tuple(p2 + sd * .85), tuple(p2 - sd * .85)]; f.append((j, j + 1, j + 2, j + 3)); mi.append(0); p = p2; d = (d + Vector((q.gauss(0, .2), q.gauss(0, .2), q.gauss(.05, .15)))).normalized()
                if g > 1:
                    for _ in range(5): c = p + Vector((q.gauss(0, .03), q.gauss(0, .03), q.gauss(0, .03))); u = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized(); w_ = u.orthogonal().normalized() * .013; u *= q.uniform(.03, .055); j = len(v); v += [tuple(c), tuple(c + u * .5 + w_), tuple(c + u), tuple(c + u * .5 - w_)]; f.append((j, j + 1, j + 2, j + 3)); mi.append(1 + q.randrange(2))
        me = D.meshes.new('l'); me.from_pydata(v, [], f); [me.materials.append(m) for m in [mat('prut', (92, 68, 48), .9)] + [mat('list_k%d%d' % (s, i), cols[(s + i) % 3], .7, 0, 0, 3, .25, None, .2) for i in (0, 1)]]; me.polygons.foreach_set('material_index', mi); S.append(me)
    for i, (x, y, z, k) in enumerate(P): o = D.objects.new('tr', S[i % 3]); sc.collection.objects.link(o); o.location = (x, y, z - .02); o.rotation_euler = (0, 0, q.uniform(0, 6)); o.scale = (k, k, k * .85)
def burka_brosh(x, y, z, kamen, zem, a=0., n=70000, seed=2, verh=.75, off=.40):   # бурка брошена на камень: войлок падает расчётом ткани, складки настоящие; короткий начёс, галун по полам и вороту
    from scipy.ndimage import zoom; A, B = 84, 40; t = np.linspace(-1.75, 1.75, A + 1)[:, None]; rr = np.linspace(.16, 1.00, B + 1)[None]; X = rr * np.cos(t); Y = rr * np.sin(t); X, Y = X - off, Y; ca, sa = math.cos(a), math.sin(a); P = np.stack([x + X * ca - Y * sa, y + X * sa + Y * ca, z + verh + 0 * X], -1); o = setka('tkan', P, mat('tk_', (20, 20, 20)), None, False)
    if os.path.exists(H0 + 'burka.npy'): P = np.load(H0 + 'burka.npy').astype(float); D.objects.remove(o)   # складки посчитаны один раз; удали файл, чтобы посчитать заново
    else:
        zp = ob('zemp', [(x - 2, y - 2, zem), (x + 2, y - 2, zem), (x + 2, y + 2, zem), (x - 2, y + 2, zem)], [(0, 1, 2, 3)], mat('zp', (0, 0, 0)))
        for k in (kamen, zp): c = k.modifiers.new('c', 'COLLISION'); k.collision.thickness_outer = .012; k.collision.cloth_friction = 28
        g = o.modifiers.new('c', 'CLOTH'); e = g.settings; e.quality = 10; e.mass = .9; e.tension_stiffness = e.compression_stiffness = 15; e.shear_stiffness = 5; e.bending_stiffness = .22; e.air_damping = 1.5; e.tension_damping = e.compression_damping = 8; g.collision_settings.distance_min = .006; g.collision_settings.collision_quality = 4; g.collision_settings.use_self_collision = True; g.collision_settings.self_distance_min = .004; g.point_cache.frame_start, g.point_cache.frame_end = 1, 70; s2 = D.scenes.new('tkan'); [s2.collection.objects.link(k) for k in (o, kamen, zp)]; s2.frame_start, s2.frame_end = 1, 70   # своя сцена: вся картина с каждым кадром не пересчитывается
        for f in range(1, 71):
            s2.frame_set(f)
            if f % 10 == 0: me = o.evaluated_get(s2.view_layers[0].depsgraph).data; print('БУРКА кадр', f, [round(c, 2) for c in me.vertices[len(me.vertices) // 2].co])
        dg = s2.view_layers[0].depsgraph; me = o.evaluated_get(dg).to_mesh(); V = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', V); P = V.reshape(A + 1, B + 1, 3); np.save(H0 + 'burka.npy', P.astype(np.float32)); D.objects.remove(o); D.objects.remove(zp); kamen.modifiers.remove(kamen.modifiers['c']); D.scenes.remove(s2);
    print('БУРКА', P.min((0, 1)).round(2), P.max((0, 1)).round(2)); P = np.stack([zoom(P[..., i], 3, order=3) for i in range(3)], -1); P = np.stack([gf(P[..., i], 1.2) for i in range(3)], -1); A, B = P.shape[0] - 1, P.shape[1] - 1
    fe = mat('voylok2', (22, 19, 18), .97, 0, .4, 60, .2); gl_ = mat('galun', (206, 168, 92), .35, .8, .3, 90, .2); sb = mat('zastezh', (200, 196, 186), .25, 1, .2, 60, .1); o = setka('burka', P, fe, None, False); g = o.modifiers.new('h', 'SOLIDIFY'); g.thickness = .014; g.offset = 0; N_ = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); N_ /= np.linalg.norm(N_, axis=2)[..., None] + 1e-9; N_ *= np.sign(N_[..., 2].mean())
    r = np.random.RandomState(seed); D_ = np.gradient(P, axis=1); D_ /= np.linalg.norm(D_, axis=2)[..., None] + 1e-9; ar = np.linalg.norm(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)), axis=2)[:-1, :-1]; J = r.choice(ar.size, n, p=ar.ravel() / ar.sum()); i, j = J // ar.shape[1], J % ar.shape[1]; f1, f2 = r.rand(n)[:, None], r.rand(n)[:, None]; p = P[i, j] + (P[i + 1, j] - P[i, j]) * f1 + (P[i, j + 1] - P[i, j]) * f2; nn = N_[i, j]; dn = D_[i, j] * .6 + np.array([0, 0, -.5]) * (1 - np.abs(nn[:, 2:3])); pr = shum(i * .5, j * .6, .55, 5); dn = dn + np.cross(dn, nn) * (.4 * pr + r.normal(0, .16, n))[:, None]; dn -= nn * np.sum(dn * nn, 1)[:, None] * .9; dn /= np.linalg.norm(dn, axis=1)[:, None] + 1e-9
    l = r.uniform(.022, .046, n); m_ = np.linspace(0, 1, 4)[None, :, None]; Q = p[:, None] + nn[:, None] * (.007 + .009 * np.sin(np.pi * m_ * .9)) + dn[:, None] * m_ * l[:, None, None]; Q[..., 2] = np.maximum(Q[..., 2], zem + .004); C = (_lin((11, 10, 12)) * (1 - f1) + _lin((29, 26, 27)) * f1) * np.clip(1 + r.normal(0, .22, n) + .2 * pr, .4, 1.8)[:, None]; _lenty('vors', Q, nn, C, r.uniform(.004, .008, n), _volos('vors', .62, .25), o)
    nar = lambda i, j, e=.014: tuple(P[i, j] + N_[i, j] * e); [curve([nar(i, j) for i in range(0, A + 1, 3)], k, gl_) for j, k in ((0, .010), (6, .005))]; [curve([nar(i, j) for j in range(0, B + 1, 3)], k, gl_) for i, k in ((1, .009), (7, .0045), (A - 1, .009), (A - 7, .0045))]; [sph(*nar(i, j), .016, sb, .7) for i in (4, A - 4) for j in (3, 14)]; return o
def ruzhyo(p, d, up, s=1.):   # кавказская кремнёвка: тонкий длинный ствол в серебряных кольцах, узкий приклад с костяным затылком, ударный замок с пружиной снаружи, спуск-шарик
    d = Vector(d).normalized(); n = Vector(up); n = (n - d * n.dot(d)).normalized(); b = d.cross(n); p = Vector(p); T = lambda u, v=0, w=0: tuple(p + (d * u + n * v + b * w) * s); lozh = mat('lozhe', (112, 58, 28), .38, 0, .35, 16, .35); vor = mat('stvol', (92, 88, 86), .36, 1, .3, 60, .3); krem = mat('kremen', (150, 140, 122), .5, 0, .6, 9, .3)
    P = [(.0, -.052, .019, .048), (.06, -.045, .018, .042), (.18, -.022, .017, .030), (.28, -.006, .017, .024), (.36, .0, .018, .024), (.46, .0, .017, .021), (.80, .002, .014, .016), (1.16, .004, .012, .014)]; v = []; m_ = 12
    for u, h, w, t in P: v += [T(u, h + t * math.sin(6.283 * j / m_), w * math.cos(6.283 * j / m_)) for j in range(m_)]
    o = ob('lozhe', v, [(m_ * i + j, m_ * i + (j + 1) % m_, m_ * i + m_ + (j + 1) % m_, m_ * i + m_ + j) for i in range(len(P) - 1) for j in range(m_)] + [tuple(range(m_)), tuple(range(len(v) - m_, len(v)))], lozh, None, True)
    rod(T(-.022, -.053), T(.004, -.052), .046 * s, bone, .048 * s); rod(T(.34, .020), T(1.30, .018), .0135 * s, vor, .0115 * s); rod(T(1.27, .018), T(1.305, .018), .0145 * s, silver, .0145 * s); rod(T(.55, -.018), T(1.24, -.010), .0045 * s, bone, .004 * s); e = Vector(d).to_track_quat('Z', 'Y').to_euler()
    [rod(T(u, .006), T(u + .028, .006), .0265 * s, silver, .0262 * s) for u in (.52, .68, .84, 1.00, 1.14)]; z = .022
    ob('zam', [T(u, h, z + w) for w in (-.012, .008) for u, h in ((.27, -.016), (.45, -.014), (.45, .012), (.27, .014))], [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], silver); curve([T(.30, .004, z + .014), T(.292, .030, z + .014), (T(.310, .056, z + .014)), T(.335, .062, z + .012)], .0075 * s, vor); rod(T(.322, .060, z + .010), T(.352, .052, z + .006), .0095 * s, krem, .004 * s); curve([T(.372, .016, z + .010), T(.366, .040, z + .010), T(.374, .058, z + .008)], .0085 * s, vor); curve([T(.44, -.006, z + .014), T(.34, -.014, z + .016), T(.335, -.004, z + .016), T(.40, .004, z + .014)], .0045 * s, vor); sph(*T(.315, -.040), .0105 * s, silver, 1); rod(T(.315, -.018), T(.315, -.036), .0035 * s, silver); return T
def burka(x, y, z, W=.60, D_=.44, H=.38, a=0., seed=3, n=24000, sukno=None):   # бурка переброшена через вьюк: войлок перегибается, спереди висит складками; начёс прядями вниз
    fe = mat('burka', (30, 26, 25), .95, 0, .9, 30, .3); gl_ = mat('galun', (206, 168, 92), .35, .8, .3, 90, .2); pr = [mat('nach%d' % i, c, .7, 0, 0, 1, .1) for i, c in enumerate(((34, 30, 28), (58, 51, 46), (22, 19, 19)))]; A, B = 120, 70; r = .07; P = []; ca, sa = math.cos(a), math.sin(a); Lb, Lt, Lf = .20, D_ - 2 * r, H - .02
    for i in range(A + 1):
        u = (i / A - .5) * (W + .34); e = max(0, abs(u) - W / 2 + .03); ux = math.copysign(min(abs(u), W / 2 - .03 + .05 * (1 - math.exp(-e / .05))), u) if e else u; lf = Lf + .035 * math.sin(u * 9 + 1) + .02 * math.sin(u * 23)
        for j in range(B + 1):
            t = j / B * (Lb + Lt + lf + 3.14 * r) - Lb; q1 = 1.57 * r
            if t < 0: yy, zz, h = D_ / 2 + .012, H - r + t, -t
            elif t < q1: f = t / r; yy, zz, h = D_ / 2 - r + r * math.cos(f), H - r + r * math.sin(f), 0
            elif t < q1 + Lt: yy, zz, h = D_ / 2 - r - (t - q1), H, 0
            elif t < 2 * q1 + Lt: f = (t - q1 - Lt) / r; yy, zz, h = -D_ / 2 + r - r * math.sin(f), H - r + r * math.cos(f), 0
            else: h = t - 2 * q1 - Lt; yy, zz = -D_ / 2, H - r - h
            k = min(1, h / .22); yy -= (.030 + .034 * math.sin(u * 27 + 1.7 * math.sin(u * 7)) + .05 * k) * k * (1 if t > 0 else -1); zz += .012 * math.sin(u * 15 + t * 9) * (1 - k) - e * .95 * (1 - .5 * k) + .015; zz = max(.02 + .01 * math.sin(u * 30), zz); P.append(Vector((x + ux * ca - yy * sa, y + ux * sa + yy * ca, z + zz)))
    o = ob('burka', [tuple(p) for p in P], [(i * (B + 1) + j, i * (B + 1) + j + 1, (i + 1) * (B + 1) + j + 1, (i + 1) * (B + 1) + j) for i in range(A) for j in range(B)], fe, None, True); g = o.modifiers.new('h', 'SOLIDIFY'); g.thickness = .016
    if sukno:   # не бурка, а латаная хирка: те же складки, заплаты кусками по ткани
        q = random.Random(seed); o.data.materials.clear(); [o.data.materials.append(m) for m in sukno]; L = [(q.randrange(A), q.randrange(B), q.randint(6, 15), q.randint(6, 13), q.randint(1, len(sukno) - 1)) for _ in range(34)]; o.data.polygons.foreach_set('material_index', [next((m for i0, j0, w, h, m in L if i0 <= i < i0 + w and j0 <= j < j0 + h), 0) for i in range(A) for j in range(B)]); nt = mat('nitka', (214, 196, 156), .9)
        for i0, j0, w, h, m in L[:22]:
            K = [(i, j0) for i in range(i0, i0 + w, 1)] + [(i0 + w, j) for j in range(j0, j0 + h)] + [(i, j0 + h) for i in range(i0 + w, i0, -1)] + [(i0, j) for j in range(j0 + h, j0, -1)]
            for (i, j), (i2, j2) in zip(K[::2], K[1::2]):
                if max(i, i2) <= A and max(j, j2) <= B: u, v = P[i * (B + 1) + j], P[i2 * (B + 1) + j2]; d = Vector((0, -.012, .008)); rod(tuple(u + d), tuple(v + d), .0022, nt)
        return o
    at = lambda i, j: P[i * (B + 1) + j]
    for j, r in ((0, .012), (2, .006)): curve([tuple(at(i, j) + Vector((0, 0, .010))) for i in range(0, A + 1, 2)], r, gl_)
    for i in (1, A - 1): curve([tuple(at(i, j) + Vector((0, 0, .010))) for j in range(0, B + 1, 2)], .008, gl_)
    q = random.Random(seed); M = []; from mathutils import Matrix
    for m in pr:
        for c in (.3, -.4): l = .050; d = D.meshes.new('n'); d.from_pydata([(-.0035, 0, 0), (.0035, 0, 0), (-.0024 + c * .010, -l * .5, .008), (.0024 + c * .010, -l * .5, .008), (c * .028, -l, .003)], [], [(0, 1, 3, 2), (2, 3, 4)]); d.materials.append(m); M.append(d)
    for _ in range(n):
        i, j = q.randrange(A), min(B - 1, int(B * q.random() ** .7)); p0 = at(i, j); u, w = q.random(), q.random(); p = p0 + (at(i + 1, j) - p0) * u + (at(i, j + 1) - p0) * w; dn = (at(i, j + 1) - p0).normalized(); sd = at(i + 1, j) - p0; nn = dn.cross(sd).normalized()
        if nn.z < 0 and abs(nn.z) > .2 or nn.length < .5: nn = -nn
        if nn.z < .2 and nn.y > 0: nn = -nn
        s_ = (-dn).cross(nn).normalized(); R_ = Matrix((s_, -dn, nn)).transposed().to_4x4(); R_.translation = p + nn * .009; h = D.objects.new('n', q.choice(M)); sc.collection.objects.link(h); h.matrix_world = R_ @ Matrix.Rotation(q.gauss(0, .3), 4, 'Z') @ Matrix.Scale(q.uniform(.7, 1.5), 4)
    return o
def voylok(x, y, z, H=.80, a=0., nak=.16):   # бурка накинута на камень: гладкий чёрный войлок, широкие прямые плечи, галун, застёжка у ворота, подол мягкими складками ложится на землю
    fe = mat('voylok', (21, 19, 19), .92, 0, .35, 60, .15); b_ = fe.node_tree.nodes['Principled BSDF']; b_.inputs['Sheen Weight'].default_value = .22; b_.inputs['Sheen Roughness'].default_value = .5; gl_ = mat('galun', (206, 168, 92), .35, .8, .3, 90, .2); sb = mat('zastezh', (200, 196, 186), .25, 1, .2, 60, .1); A, B = 200, 90; ca, sa = math.cos(a), math.sin(a)
    S = ((0, .105, .085, 1.), (.07, .125, .095, .925), (.11, .20, .120, .905), (.20, .42, .165, .880), (.235, .465, .185, .845), (.28, .475, .200, .775), (.55, .485, .245, .45), (.84, .535, .315, .09), (.90, .580, .360, .030), (1, .700, .480, .008)); T = [q[0] for q in S]; P = []
    for i in range(A + 1):
        u = i / A; t = -math.pi / 2 + .045 + u * (2 * math.pi - .09)
        for j in range(B + 1):
            v = j / B; w, d, h = (float(np.interp(v, T, [q[k] for q in S])) for k in (1, 2, 3)); k = max(0, v - .27) / .73; e = .42 + .30 * k; c, q = math.cos(t), math.sin(t); cx, cy = math.copysign(abs(c) ** e, c), math.copysign(abs(q) ** .72, q); cx *= 1 if q > 0 else .10 + .90 * float(sm_(.03, .34, abs(c)))   # полы спереди сходятся, а не зияют
            f = 1 + k ** 1.1 * (.060 * math.sin(7 * t + .9) + .035 * math.sin(12 * t + 2.2)); X, Y = w * f * cx, d * f * cy; op = math.exp(-(min(u, 1 - u) / .05) ** 2); X += math.copysign(.05 * k ** 1.5 * op, c)   # полы внизу расходятся
            Y += nak * h; h_z = H * h + .018 * k * math.sin(7 * t + .9) * (v > .8) - .03 * math.sin(math.pi * min(1, v / .28)) ** 2 * (1 - abs(cx)) * (v < .28); P.append(Vector((x + X * ca - Y * sa, y + X * sa + Y * ca, z + max(.006, h_z))))
    o = ob('burka', [tuple(p) for p in P], [(i * (B + 1) + j, i * (B + 1) + j + 1, (i + 1) * (B + 1) + j + 1, (i + 1) * (B + 1) + j) for i in range(A) for j in range(B)], fe, None, True); g = o.modifiers.new('g', 'SMOOTH'); g.factor = .5; g.iterations = 4; g = o.modifiers.new('h', 'SOLIDIFY'); g.thickness = .018; at = lambda i, j: P[i * (B + 1) + j]
    def naruzhu(i, j): p = at(i, j); d = Vector((p.x - x, p.y - y - nak * .5, 0)); return p + (d.normalized() * .010 if d.length else d) + Vector((0, 0, .004))
    for j, r in ((0, .009), (6, .005)): curve([tuple(naruzhu(i, j)) for i in range(0, A + 1, 2)], r, gl_)
    for i, k in ((1, 1), (A - 1, 1), (5, .45), (A - 5, .45)): curve([tuple(naruzhu(i, j)) for j in range(0, int(B * .62), 2)], .0075 * k + .001, gl_)   # галун по вороту и полам
    p, q = naruzhu(3, 8), naruzhu(A - 3, 8)
    for v in (p, q): o = lathe([(0, .012), (.010, .011), (.020, .006), (.024, 0)], v.x, v.y - .008, v.z, sb, 1, 32); o.rotation_euler = (math.pi / 2, 0, 0)
    curve([tuple(p + Vector((0, -.012, 0))), tuple((p + q) / 2 + Vector((0, -.016, -.016))), tuple(q + Vector((0, -.012, 0)))], .0042, sb)
def svet_mat(n, c, e=1., c2=None, z0=0., z1=1.):   # свой свет без теней; c2 — цвет внизу, переход по высоте z0..z1
    m = D.materials.new(n); m.use_nodes = True; t = m.node_tree; t.nodes.remove(t.nodes['Principled BSDF']); L = t.links.new; q = t.nodes.new('ShaderNodeEmission'); q.inputs[0].default_value = lin(c); q.inputs[1].default_value = e; L(q.outputs[0], t.nodes['Material Output'].inputs[0])
    if c2: g = t.nodes.new('ShaderNodeNewGeometry'); s = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeMapRange'); x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; L(g.outputs['Position'], s.inputs[0]); L(s.outputs[2], r.inputs['Value']); r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = z0, z1; L(r.outputs[0], x.inputs[0]); x.inputs[6].default_value, x.inputs[7].default_value = lin(c2), lin(c); L(x.outputs[2], q.inputs[0])
    return m
def gryada(y, ugol_, razmah, seed, c, niz):   # дальняя гряда по углу от камеры: плавный гребень на высоте ugol_ градусов, книзу светлеет в дымке
    r = np.random.RandomState(seed); u = np.linspace(-.6, .6, 700); e = sum(np.interp(u, np.linspace(-.6, .6, k), r.uniform(-1, 1, k)) * a for k, a in ((9, 1.), (23, .42), (61, .13))); w = np.hanning(15); e = np.convolve(np.pad(e, 7, 'edge'), w / w.sum(), 'valid'); d = y - CAM[1]; zt = CAM[2] + d * np.tan(np.radians(ugol_ + razmah * .5 * e)); zb = CAM[2] + d * math.tan(math.radians(2.)); n = len(u)
    o = ob('gryada', [(CAM[0] + d * a, y, b) for a, b in zip(u, zt)] + [(CAM[0] + d * a, y, zb) for a in u], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], svet_mat('gryada', c, .8, niz, CAM[2] + d * math.tan(math.radians(ugol_ - 1.4)), CAM[2] + d * math.tan(math.radians(ugol_ + .2)))); o.visible_shadow = False; return o
def zvezdy(n, y, az, el, seed):   # редкие звёзды в просвете неба, углы от камеры в градусах
    q = random.Random(seed); d = y - CAM[1]
    for i in range(n): b = q.random() ** 2.2; sph(CAM[0] + d * math.tan(math.radians(q.uniform(*az))), y, CAM[2] + d * math.tan(math.radians(el[0] + (el[1] - el[0]) * q.random() ** .7)), .05 + .06 * b, svet_mat('zvezda', q.choice(((236, 240, 255), (255, 240, 220))), 2.5 + 5 * b))
def qacaq():
    """качаги на перевале: сумерки в ущелье, тропа уходит в просвет. Вьюки брошены, бурка на камне, рядом кремнёвка и кинжал, тлеет костёр"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.70, -3.05, 1.14), (.64, 1.0, .53), 33, 3.5; xc = lambda y: .35 - .55 * np.sin(np.clip(y, 0, 30) * .22)
    def hf(x, y): e = np.abs(x - xc(y)); return .03 * shum(x, y, 1.6, 1) * sm_(.6, 1.6, e) + .012 * shum(x, y, 5, 2) + np.clip(y - 1.5, 0, None) * .115 + .55 * sm_(1.5, 4.5, e) * sm_(1.5, 5, y) * 1.6 - 1.9 * sm_(17, 26, y)
    def cf(x, y, z): e = np.abs(x - xc(y)) * (1 + .2 * shum(x, y, 1.5, 7)); k = sm_(1.05, .6, e)[..., None]; g = np.clip(.5 + .5 * shum(x, y, .9, 3), 0, 1)[..., None]; return (np.array((104, 98, 78)) * g + np.array((118, 104, 88)) * (1 - g)) * (1 - k) + np.array((158, 138, 112)) * k
    teren(hf, cf, bump=1.); h_ = lambda x, y: float(hf(np.array(x), np.array(y))); K = [kamen_mat('skal%d' % i, *c) for i, c in enumerate((((172, 132, 100), (92, 70, 62)), ((146, 120, 104), (78, 66, 64)), ((186, 140, 98), (104, 74, 58))))]; K4 = kamen_mat('skalm', (172, 142, 112), (100, 82, 70), 3.5, .014)
    for i, (x, y, z, a, b, c) in enumerate(((-3.1, 3.6, .6, 1.5, 1.5, 2.3), (-3.6, 6.8, 1.0, 1.9, 1.9, 3.6), (3.5, 4.6, .6, 1.7, 1.6, 2.5), (3.1, 8.6, 1.2, 1.7, 2.0, 3.3), (-3.4, 11.5, 1.6, 2.2, 2.4, 3.9), (3.4, 14, 1.8, 2.3, 2.5, 3.6), (-1.75, 2.0, .15, .55, .50, .50), (1.75, 2.9, .2, .55, .5, .5), (1.95, .9, .05, .30, .26, .20), (-1.55, 4.6, .5, .5, .5, .5))): skala(x, y, z, a, b, c, 11 + i, K[i % 3] if i < 6 else K4, 7 if i < 6 else 6, .05 if i < 6 else .03)
    kamni(700, hf, lambda x, y: not (-1.15 < x < 1.10 and -1.05 < y < 1.70) and (abs(x - float(xc(y))) > .55 or y < 1.2 and math.sin(x * 913 + y * 571) > 0), ((126, 116, 104), (104, 96, 88), (146, 132, 116)), (.008, .045), 12, .06); kusty(1100, hf, lambda x, y: abs(x - float(xc(y))) > .95 and y > .6, ((104, 104, 64), (128, 118, 76)), (.5, 1.1), 14)
    kust([(a, b, h_(a, b), k) for a, b, k in ((-1.55, 2.5, .62), (-1.15, 3.1, .45), (1.45, 2.3, .58), (1.85, 1.75, .42), (2.35, 2.5, .70), (-2.0, 1.75, .55), (1.25, 4.2, .6), (-1.3, 5.2, .7), (2.0, .55, .30), (2.7, 1.3, .45))])
    gryada(60, 5.1, .9, 31, (30, 28, 50), (58, 46, 72)); gryada(120, 6.1, 1.0, 14, (52, 46, 78), (104, 74, 98)); zvezdy(26, 200, (-9, 6), (6.6, 9.6), 5)
    hur = imat('hurj', 'baku/gel1.png', .95, .4, .95); hur2 = imat('hurj2', 'baku/gel2.png', .95, .4, .95); red = mat('suk1', (136, 26, 30), .7, 0, .4, 90, .2)
    pillow(-.66, .28, .20, .66, .44, .40, hur, (.08, .05, .22)); pillow(-.16, .62, .17, .56, .42, .34, hur2, (.0, -.10, -.35))
    loskut(-.10, -.37, .004, .90, 1.46, 1.57 + .06, imat('kv_q', 'carpet1.png', .95, .5, 1.1), mat('kaima', (196, 160, 104), .9, 0, .3, 90, .2), 5, .022, hf)   # ковёр вывалился из вьюка, лежит по земле
    lathe(JUG, .26, .23, h_(.26, .23) - .004, cop, .62, 72); q = random.Random(5)   # медный кувшин
    for i in range(26): a, b = .50 + q.gauss(0, .055), -.22 + q.gauss(0, .055); coin(a, b, pol(a, b) + .004, .026, silver, (), (q.gauss(0, .10), q.gauss(0, .10), 0))   # рассыпанное серебро
    vyuk(-.70, .30, .375, .56, .32, .23, .30, holst_mat('meshok', (172, 148, 112), 110, 130), .05, 3); kb_ = skala(.56, 1.36, .12, .46, .30, .44, 83, K4, 5); burka_brosh(.60, 1.34, 0, kb_, h_(.56, 1.1) + .004, -2.35, verh=.72, off=.33)   # мягкий вьюк поверх ковровых, бурка брошена на камень
    kindjal(-.30, -.55, max(pol(-.30 + .66 * t * .96, -.55 + .19 * t) for t in (-.25, 0, .3, .6, .9)) - .006, .24, 1.25, 1); kindjal(-.42, -.33, max(pol(-.42 + .6 * t, -.33 + .02 * t) for t in (0, .3, .6, .9)) - .006, .03, 1.25, 0, 0, 1)   # кинжал вынут, ножны рядом
    p0 = Vector((-.13, .07, pol(-.13, .07) + .030)); ug = 0   # ружьё клонится к вьюкам, пока ствол не ляжет на опору
    while ug < 60:
        d = Vector((-math.sin(math.radians(ug)) * .92, math.sin(math.radians(ug)) * .39, math.cos(math.radians(ug)))).normalized()
        if luch(p0 + d * .25, d, 1.1, 0): break
        ug += .5
    print('РУЖЬЁ наклон', ug); ruzhyo(p0, d, Vector((.25, -1, 0)).cross(d), 1.12)
    cx, cy = .60, .42; [skala(cx + .24 * math.cos(a), cy + .20 * math.sin(a), h_(cx, cy) + .02, .060, .052, .045, 60 + i, K4, 4) for i, a in enumerate([k * .698 for k in range(9)])]; zc = h_(cx, cy); ochag(cx, cy, zc - .004, .165, 7, 46, 95., .36, .034); plamya_ob(cx - .070, cy + .05, zc + .03, .075, .055, .27, 95., 9.1, .40); plamya_ob(cx + .085, cy + .04, zc + .03, .070, .050, .23, 95., 4.3, .36)   # костёр: три гнезда пламени
    myagko(cx - .02, cy - .02, zc + .28, 62, .09, (1, .50, .19)); myagko(cx, cy - .125, zc + .075, 3.2, .035, (1, .42, .13)); myagko(.35, -.85, .85, 34, .35, (1, .52, .22)); myagko(1.28, 1.30, .62, 16, .10, (1, .50, .20)); myagko(.05, 1.75, 1.25, 7, .15, (.72, .66, 1)); nebo(((0, (232, 140, 92)), (.085, (196, 112, 96)), (.112, (122, 80, 112)), (.140, (58, 54, 102)), (.175, (26, 32, 74)), (1, (34, 46, 88))), (120, 84, 112), .80, (.56, .80), .45); solnce((.10, -1, -.10), .8, (1, .46, .24), .05); solnce((.62, .28, -.80), 1.5, (.46, .62, 1), .02); return dict(exp=.62, f=5.6, ten=.60)
def starye(f, bez, dz=0., dx=0., dy=0.):   # вещи из прежнего наброска без названных помощников (ковёр, свеча…), при нужде подняты на новое место
    g = globals(); was = {n: g[n] for n in bez}; do = set(D.objects); g.update({n: (lambda *a, **k: None) for n in bez}); f(); g.update(was)
    for o in set(D.objects) - do:
        if o.parent is None: o.location.x += dx; o.location.y += dy; o.location.z += dz
def arkada(y, x0, n, w, st, zs, top, wall, gl=1.2, dno=None, kant=None, k=.62):   # ряд стрельчатых арок вдоль x: проём w, простенок st, пята на высоте zs
    for i in range(n):
        a = x0 + i * (w + st); xm = a + w / 2; A = [(a, 0), (a, zs)] + [(xm - w / 2 * math.cos(t), zs + k * w * math.sin(t) ** .8) for t in [j * math.pi / 2 / 12 for j in range(1, 13)]]; A += [(2 * xm - p, q) for p, q in A[::-1][1:]]; m = len(A)
        ob('nad', [(p, y, q) for p, q in A[1:-1]] + [(p, y, top) for p, q in A[1:-1]], [(j, j + 1, m - 1 + j, m - 2 + j) for j in range(m - 3)], wall); ob('otk', [(p, y, q) for p, q in A] + [(p, y + gl, q) for p, q in A], [(j, j + 1, m + j + 1, m + j) for j in range(m - 1)], dno or wall); quad([(a - st, y, 0), (a, y, 0), (a, y, top), (a - st, y, top)], wall); quad([(a, y + gl, 0), (a + w, y + gl, 0), (a + w, y + gl, top), (a, y + gl, top)], dno or wall)
        if kant: curve([(p, y - .01, q) for p, q in A], .026, kant)
    b = x0 + n * (w + st); quad([(b - st, y, 0), (b, y, 0), (b, y, top), (b - st, y, top)], wall)
_zor, _arm, _mel = zorxana, armenians, meliks
def derevo(n, c1, c2, gl=.34, lak=.35):   # точёное дерево под маслом: волокно вдоль оси вещи, тёмные поры, тонкий блеск
    m = D.materials.new(n); m.use_nodes = True; t = m.node_tree; N, L = t.nodes.new, t.links.new; b = t.nodes['Principled BSDF']; b.inputs['Coat Weight'].default_value = lak; b.inputs['Coat Roughness'].default_value = .18; g = N('ShaderNodeTexCoord'); H = []
    for s, sc_, dt in (((7, 7, .9), 2.2, 6), ((60, 60, 2.2), 2.0, 4)):
        p = N('ShaderNodeMapping'); p.inputs['Scale'].default_value = s; L(g.outputs['Object'], p.inputs[0]); q = N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = sc_; q.inputs['Detail'].default_value = dt; q.inputs['Distortion'].default_value = .9; L(p.outputs[0], q.inputs['Vector']); H.append(q)
    w = N('ShaderNodeMath'); w.operation = 'MULTIPLY_ADD'; w.inputs[1].default_value = .45; L(H[1].outputs[0], w.inputs[0]); L(H[0].outputs[0], w.inputs[2]); r = N('ShaderNodeValToRGB'); E = r.color_ramp.elements; E[0].position = .50; E[0].color = lin(c2); E[1].position = .92; E[1].color = lin(c1); e = E.new(.68); e.color = lin([(a + b_) / 2 for a, b_ in zip(c1, c2)]); L(w.outputs[0], r.inputs[0]); L(r.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = gl; p = N('ShaderNodeBump'); p.inputs['Strength'].default_value = .25; p.inputs['Distance'].default_value = .004; L(H[1].outputs[0], p.inputs['Height']); L(p.outputs[0], b.inputs['Normal']); return m
def kozha(n, c, c2, gl=.42, zr=150):   # кожа: мелкое зерно, потёртости светлее, мягкий блеск на сгибах
    m = D.materials.new(n); m.use_nodes = True; t = m.node_tree; N, L = t.nodes.new, t.links.new; b = t.nodes['Principled BSDF']; g = N('ShaderNodeTexCoord'); v = N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = zr; L(g.outputs['Object'], v.inputs['Vector']); q = N('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 9; q.inputs['Detail'].default_value = 9; L(g.outputs['Object'], q.inputs['Vector']); r = N('ShaderNodeValToRGB'); E = r.color_ramp.elements; E[0].position = .36; E[0].color = lin(c2); E[1].position = .70; E[1].color = lin(c); L(q.outputs[0], r.inputs[0]); L(r.outputs[0], b.inputs['Base Color'])
    k = N('ShaderNodeMapRange'); k.inputs['From Min'].default_value = .3; k.inputs['From Max'].default_value = .7; k.inputs['To Min'].default_value = gl + .14; k.inputs['To Max'].default_value = gl - .08; L(q.outputs[0], k.inputs[0]); L(k.outputs[0], b.inputs['Roughness']); w = N('ShaderNodeMath'); w.operation = 'MULTIPLY_ADD'; w.inputs[1].default_value = .6; L(v.outputs[0], w.inputs[0]); L(q.outputs[0], w.inputs[2]); p = N('ShaderNodeBump'); p.inputs['Strength'].default_value = .5; p.inputs['Distance'].default_value = .004; L(w.outputs[0], p.inputs['Height']); L(p.outputs[0], b.inputs['Normal']); return m
def vitrazh(n, e=1.5):   # шебеке на просвет: цветное стекло светится, переплёт тёмный
    m = D.materials.new(n); m.use_nodes = True; t = m.node_tree; N, L = t.nodes.new, t.links.new; a, c = N('ShaderNodeTexImage'), N('ShaderNodeTexImage'); a.image = D.images.load(HERE + 'baku/sheb_g.png'); c.image = D.images.load(HERE + 'baku/sheb_l.png'); c.image.colorspace_settings.name = 'Non-Color'; x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L(c.outputs[0], x.inputs[0]); L(a.outputs[0], x.inputs[6]); x.inputs[7].default_value = lin((34, 18, 10)); q = N('ShaderNodeEmission'); q.inputs[1].default_value = e; L(x.outputs[2], q.inputs[0]); L(q.outputs[0], t.nodes['Material Output'].inputs[0]); return m
def vmeste(do, p, r=(0, 0, 0), s=1.):   # всё сделанное после do — одной вещью: место, поворот, размер
    E = D.objects.new('gr', None); sc.collection.objects.link(E)
    for o in set(D.objects) - do - {E}:
        if o.parent is None: o.parent = E
    E.location, E.rotation_euler, E.scale = p, r, (s, s, s); return E
def mil(m, rz, kr):   # булава стоя: литое тело с резными ложками, крашеный пояс, медные обручи, рукоять с шаром
    Z = [0, .012, .05, .10, .16, .28, .40, .48, .56, .62, .66, .70, .78, .84, .856, .875, .893, .90]; Rr = [.098, .110, .116, .121, .125, .1265, .118, .104, .080, .052, .034, .027, .024, .027, .035, .037, .024, .002]; nz, nt = 220, 160; zz = [.90 * i / nz for i in range(nz + 1)]; V = []
    from scipy.interpolate import PchipInterpolator as Pc; R_ = Pc(Z, Rr)
    for z in zz:
        k = float(sm_(.155, .175, z) * sm_(.455, .425, z)); r = float(R_(z))
        V += [(r * (1 - k * .055 * abs(math.sin(8 * t + 7 * z)) ** .6 * 1.0) * math.cos(t), r * (1 - k * .055 * abs(math.sin(8 * t + 7 * z)) ** .6) * math.sin(t), z) for t in [6.283185 * j / nt for j in range(nt)]]
    V.append((0, 0, 0)); c = len(V) - 1; ob('mil', V, [(i * nt + j, i * nt + (j + 1) % nt, (i + 1) * nt + (j + 1) % nt, (i + 1) * nt + j) for i in range(nz) for j in range(nt)] + [(c, (j + 1) % nt, j) for j in range(nt)], m, None, True)
    for z, w, q in ((.108, .034, kr), (.500, .030, kr)): lathe([(float(R_(z - w / 2)) + .0006, z - w / 2), (float(R_(z)) + .0022, z), (float(R_(z + w / 2)) + .0006, z + w / 2)], 0, 0, 0, q, 1, 96)
    for z in (.084, .132, .478, .522, .655, .842): ring(0, 0, z, float(R_(z)) + .0008, .0046 if z < .6 else .0032, bra)
    for i in range(22): t = 6.2832 * i / 22; sph((float(R_(.108)) + .002) * math.cos(t), (float(R_(.108)) + .002) * math.sin(t), .108, .0062, bra)
def zorxana():
    """пехлеван: зорхана ждёт схватки. Столб солнца из купола падает на ковёр посреди ямы: булавы борца, кожаные штаны с вышивкой; у изразцового борта железный лук. Наверху место хана под шебеке, резной щит, барабан и колокол"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.60, -3.10, 1.52), (.50, 1.0, .64), 36, 3.9; B = .42; Y1 = 2.05; Yw = 4.2; brz = mat('bronza', (190, 124, 50), .26, 1, .5, 30, .35); med = cop
    quad([(-7, -5, -.004), (8, -5, -.004), (8, 9, -.004), (-7, 9, -.004)], kirpich('polz', (176, 92, 56), (150, 74, 46), (92, 62, 44), 1, .5, .30, .30, 'XY', .6)); wall = kirpich('zk', (204, 146, 92), (172, 112, 68), (196, 172, 136)); biryuza = mat('biryuza', (20, 118, 126), .16, 0, .25, 9, .3)
    quad([(-6, Y1, B + .004), (7, Y1, B + .004), (7, 6, B + .004), (-6, 6, B + .004)], kirpich('polv', (186, 128, 84), (160, 104, 66), (110, 84, 62), 1, .5, .24, .24, 'XY', .6)); iz = imat('izraz', 'baku/dado.png', .2, .35, 1.0); K = [(-3.9, .75), (-1.9, Y1), (2.3, Y1), (4.3, .75)]; u0 = 0
    for (a, b), (c, d) in zip(K, K[1:]):   # борт ямы: изразцы с цветами, бирюзовый край
        l = math.hypot(c - a, d - b); u1 = u0 + l / 1.96; quad([(a, b, .035), (c, d, .035), (c, d, B - .035), (a, b, B - .035)], iz, ((u0, 0), (u1, 0), (u1, 1), (u0, 1))); u0 = u1; n = max(1, int(l / .21)); ex, ey = (c - a) / l, (d - b) / l
        for i in range(n):
            p, q = (i + .02) * l / n, (i + .98) * l / n; W = lambda u, v, z: (a + ex * u - ey * v, b + ey * u + ex * v, z)
            for z0, z1, o in ((-.01, .035, -.03), (B - .038, B + .012, -.03)): V = [W(u, v, z) for z in (z0, z1) for u, v in ((p, o), (q, o), (q, .16), (p, .16))]; g = ob('kr', V, [(0, 1, 5, 4), (4, 5, 6, 7), (1, 2, 6, 5), (3, 0, 4, 7)], biryuza); e = g.modifiers.new('b', 'BEVEL'); e.width = .006; e.segments = 2
    do = set(D.objects); x0, w, st = -4.10, 1.20, .42; arkada(Yw, x0, 6, w, st, .92, 4.5, wall, .45, mat('nisha', (150, 96, 60), .95, 0, .5, 8, .25), biryuza)
    P = [imat('pan%d' % i, 'baku/' + f, .8, .2, 1.0) for i, f in enumerate(('panel.png', 'panel2.png'))]; vt = vitrazh('vitr', 1.25)
    for i in range(6):
        a = x0 + i * (w + st); y = Yw + .44; quad([(a, y, 0), (a + w, y, 0), (a + w, y, 1.90), (a, y, 1.90)], vt if i == 2 else P[i % 2], ((0, 0), (.62, 0), (.62, .68), (0, .68)) if i == 2 else ((0, 0), (1, 0), (1, 1), (0, 1)))
    vmeste(do, (0, 0, B)); xm = x0 + 2 * (w + st) + w / 2; fr = imat('friz', 'baku/frieze.png', .5, .2, 1.0); quad([(-6, Yw - .02, B + 1.80), (7, Yw - .02, B + 1.80), (7, Yw - .02, B + 2.10), (-6, Yw - .02, B + 2.10)], fr, ((0, 0), (4.5, 0), (4.5, 1), (0, 1)))
    # дорожка от места хана через край ямы
    L_ = 2.55; hw = .50; kv = imat('kv_dor', 'baku/gel2.png', .95, .5, 1.1); nu, nv = 150, 30; V = []; yk = Y1 - .045
    for i in range(nu + 1):
        s = L_ * i / nu; up = L_ - .36
        for j in range(nv + 1):
            x = xm + (j / nv - .5) * 2 * hw; h = .014 + .004 * math.sin(7 * s + 3 * x); d = s - up; r = .03; f = max(0, min(1, d / (r * 1.57))); V.append((x, yk + (up - s), B + h) if d <= 0 else (x, yk - r * math.sin(f * 1.57) - .010 * math.sin(9 * x) ** 2 * max(0, d), B + h - r * (1 - math.cos(f * 1.57)) - max(0, d - r * 1.57)))
    o = ob('dorozhka', V, [(i * (nv + 1) + j, (i + 1) * (nv + 1) + j, (i + 1) * (nv + 1) + j + 1, i * (nv + 1) + j + 1) for i in range(nu) for j in range(nv)], kv, [(j / nv, 1 - i / nu) for i in range(nu + 1) for j in range(nv + 1)], True); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = .008; nb = mat('bahr', (222, 204, 166), .95, 0, .3, 90, .2); q = random.Random(4); e = V[-1]
    for j in range(110): x = xm - hw + 2 * hw * j / 109; curve([(x, e[1], e[2]), (x + q.gauss(0, .004), e[1] - .004, e[2] - .03), (x + q.gauss(0, .008), e[1] - .002, e[2] - q.uniform(.045, .06))], .0024, nb, res=1)
    zol = mat('galun', (222, 164, 62), .4, .5, .4, 160, .2)   # место хана: низкий тюфяк, на нём мутаки — валики с галуном и кистями
    pillow(xm, 3.52, B + .075, 1.28, .86, .13, mat('bar2', (196, 120, 30), .75, 0, .3, 120, .25))
    for x_, y_, z_, l, r_, c_, a_ in ((xm, 3.86, B + .27, 1.08, .145, (156, 18, 30), 0), (xm - .47, 3.50, B + .235, .56, .105, (24, 74, 132), 1.35)):
        do = set(D.objects); bt = mat('barh%d' % int(l * 100), c_, .75, 0, .3, 120, .25); lathe([(0, -l / 2), (r_ * .35, -l / 2 - .004), (r_ * .80, -l / 2 + .012), (r_ * .97, -l / 2 + .05), (r_, -l / 4), (r_ * 1.02, 0), (r_, l / 4), (r_ * .97, l / 2 - .05), (r_ * .80, l / 2 - .012), (r_ * .35, l / 2 + .004), (0, l / 2)], 0, 0, 0, bt, 1., 64)
        for g in (-1, 1):
            lathe([(r_ * 1.005, g * (l / 2 - .13)), (r_ * 1.03, g * (l / 2 - .105)), (r_ * 1.0, g * (l / 2 - .08))], 0, 0, 0, zol, 1., 64); sph(0, 0, g * (l / 2 + .012), .026, zol)
            for j in range(26): t = j * .2417; curve([(.008 * math.cos(t), .008 * math.sin(t), g * (l / 2 + .02)), (.022 * math.cos(t), .022 * math.sin(t), g * (l / 2 + .045)), (.05 + .016 * math.cos(t), .016 * math.sin(t), g * (l / 2 + .05)), (.115 + .004 * math.cos(3 * t), .020 * math.sin(t), g * (l / 2 + .045))], .0028, zol, res=1)
        vmeste(do, (x_, y_, z_), (0, math.pi / 2, a_))
    # поднос с гранатами и кувшин для гостя
    tray(-1.52, 2.62, B + .010, .30, med); [granat(-1.52 + a, 2.62 + b, B + .032, r, i) for i, (a, b, r) in enumerate(((-.09, .05, .060), (.06, .08, .056), (-.01, -.07, .058)))]; lathe(JUG, -2.06, 2.70, B + .006, med, 1.0, 72)
    # резной щит-сенг у простенка
    rz = rezba('reznoy', (176, 104, 50), (62, 30, 16)); ram = derevo('ramka', (132, 74, 36), (66, 32, 16)); do = set(D.objects); A = [(-.27, 0), (.27, 0), (.27, .78)] + [(.27 * math.cos(t), .78 + .30 * math.sin(t) ** .85) for t in [i * math.pi / 24 for i in range(1, 24)]] + [(-.27, .78)]; n = len(A); ob('seng', [(a, -.03, b) for a, b in A], [tuple(range(n))], rz, [((a + .27) * .62, b * .43) for a, b in A]); curve([(a, -.028, b) for a, b in A], .026, ram, True).data.splines[0].type = 'POLY'; [sph(a * .999, -.056, b, .0115, brz, .9) for a, b in A[::2]]; ob('zad', [(a, .02, b) for a, b in A], [tuple(range(n))], ram)
    lathe([(0, .030), (.02, .028), (.05, .012), (.066, .0), (.066, -.004)], 0, 0, 0, brz, 1., 48)
    vmeste(do, (.56, 3.86, B + .03), (-.16, 0, 0), 1.15)
    # нагара на боку
    zk = mat('dere', (176, 72, 34), .35, 0, .3, 12, .3); kb = mat('kozhb', (232, 208, 164), .6, 0, .3, 7, .12); r_, h_ = .20, .36; do = set(D.objects); lathe([(0, 0), (r_ - .01, 0), (r_, .02), (r_ + .012, h_ / 2), (r_, h_ - .02), (r_ - .01, h_), (0, h_)], 0, 0, 0, zk, 1., 64); [lathe([(0, z), (r_ - .004, z), (r_ + .006, z - s * .01), (r_ + .008, z - s * .05)], 0, 0, 0, kb, 1., 64) for z, s in ((h_ + .004, 1), (-.004, -1))]; [ring(0, 0, z, r_ + .010, .010, brz) for z in (.045, h_ - .045)]; curve([((r_ + .018) * math.cos(6.28318 * i / 28), (r_ + .018) * math.sin(6.28318 * i / 28), (.05, h_ - .05)[i % 2]) for i in range(28)], .0055, rope, True).data.splines[0].type = 'POLY'
    vmeste(do, (.37, 2.95, B + .232), (math.pi / 2, 0, .5), 1.05)
    kolokol(-1.62, 2.75, 1.42, (0, 0, 1), brz, 1.0); C = [(-1.62, 2.75, 1.775 + .046 * i) for i in range(20)]; [zveno(C[i], C[i + 1], brz, .006, 1.57 * (i % 2)) for i in range(19)]
    # ковёр ямы и вещи борца
    kover(-.22, .62, 0, 2.60, 1.62, imat('kv_ya', 'baku/gel1.png', .95, .5, 1.15), 0, 0, .002); d1 = derevo('oreh', (176, 98, 44), (74, 32, 14)); d2 = derevo('oreh2', (150, 76, 34), (58, 24, 12)); kr = mat('lak1', (22, 104, 112), .2, 0, .1, 30, .15); kr2 = mat('lak2', (160, 26, 22), .2, 0, .1, 30, .15)
    do = set(D.objects); mil(d1, 0, kr); vmeste(do, (-.94, 1.02, .016), (0, 0, .3), 1.12); do = set(D.objects); mil(d2, 0, kr2); vm = Vector((1, -.42, -.060)).normalized(); vmeste(do, (-1.19, .52, .148), (0, math.acos(vm.z), math.atan2(vm.y, vm.x)), 1.05)
    nit = [mat('nit%d' % i, c, .55, 0, .3, 90, .2) for i, c in enumerate(((240, 184, 66), (40, 140, 150), (238, 224, 186)))]; shtany(-.06, 1.04, .016, .92, -1.42, kozha('kozh', (176, 50, 30), (104, 22, 16)), kozha('kozhp', (92, 44, 22), (48, 22, 12)), nit, rope)
    lea = kozha('kozhr', (110, 44, 24), (58, 20, 12)); s_ = mat('zhel', (168, 160, 150), .30, 1, .4, 40, .3); do = set(D.objects); k_ = .74; Bw = [(.56 * k_ * math.sin(t), .34 * k_ * math.cos(t), 0) for t in [-1.40 + 2.80 * i / 30 for i in range(31)]]; curve(Bw, .0170, s_, taper=lambda t: .72 + .45 * math.sin(math.pi * t)); curve(Bw[13:18], .026, lea); a, b = Bw[0], Bw[-1]
    for p in (a, b): sph(*p, .026, brz, .9); ring(p[0], p[1] - .026, 0, .0185, .0062, s_)
    n = 17; C = [(a[0] + (b[0] - a[0]) * i / n, a[1] - .030 - .165 * math.sin(math.pi * i / n) ** .8, 0) for i in range(n + 1)]; [zveno(C[i], C[i + 1], s_, .0062, 0 if i % 2 else 1.2) for i in range(n)]; [ring((C[i][0] + C[i + 1][0]) / 2, (C[i][1] + C[i + 1][1]) / 2 - .030, 0, .030, .0048, brz, (.22, 0, i * 1.1)) for i in range(2, n - 1, 3)]
    vmeste(do, (.56, 1.82, .235), (1.20, 0, 0), 1.3)
    for e, p, t, w, c in ((3600, (-1.9, .9, 5.6), (-.30, .72, 0), .40, (1, .84, .58)), (1500, (-2.1, 2.4, 5.4), (-.30, 3.1, .5), .34, (1, .80, .52)), (700, (-.4, -.6, 5.2), (.55, 1.9, .2), .24, (1, .80, .52))):   # солнце из отверстий купола
        l = D.lights.new('sp', 'SPOT'); l.energy = e; l.color = c; l.spot_size = w; l.spot_blend = .35; l.shadow_soft_size = .05; o = D.objects.new('sp', l); sc.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(t) - o.location).to_track_quat('-Z', 'Y').to_euler()
    myagko(-2.2, -1.2, 1.8, 46, .6, (1, .66, .36)); myagko(-1.6, 2.2, 2.6, 46, .5, (1, .64, .34)); myagko(.6, 2.6, 2.7, 26, .5, (1, .66, .38))
    m = D.materials.new('pylz'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); v = t.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Color'].default_value = (1, .88, .70, 1); v.inputs['Density'].default_value = .020; v.inputs['Anisotropy'].default_value = .2; t.links.new(v.outputs[0], t.nodes.new('ShaderNodeOutputMaterial').inputs['Volume']); box(-5, -2.2, .01, 6, 4.1, 5, m)
    nebo(((0, (96, 74, 62)), (1, (70, 66, 78))), (90, 76, 70), .22); return dict(exp=.52, f=6.5, ten=.74, verh=.06)
def pasma(x, y, z, a, m, seed=0, n=420, L=.27, r=.050):   # пасма шёлка: сотни тонких нитей одним витым жгутом, концы петлями, перехвачена посередине
    q = random.Random(seed); c, d = math.cos(a), math.sin(a); cu = D.curves.new('pasma', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .00135; cu.bevel_resolution = 0; cu.materials.append(m)
    for _ in range(n):
        f, h, l, w = q.uniform(0, 6.283), math.sqrt(q.random()), q.uniform(.93, 1.04), q.uniform(-.25, .25); sp = cu.splines.new('POLY'); sp.points.add(28)
        for i in range(29):
            t = i / 14 - 1; R1 = r * (.50 + .62 * min(1, abs(t) * 1.5) ** 1.4) * max(.0, 1 - abs(t) ** 7) ** .5; g = f + 2.6 * t + w * math.sin(3 * t); u = t * L * l; v = R1 * h * math.cos(g) * 1.25 + .012 * math.sin(2.4 * t + seed); e = .046 + R1 * h * math.sin(g) * .72 - .010 * abs(t); sp.points[i].co = (x + u * c - v * d, y + u * d + v * c, z + max(.003, e), 1)
    o = D.objects.new('pasma', cu); sc.collection.objects.link(o); [ring(x + k * c, y + k * d, z + .046, .029, .0045, m, (0, math.pi / 2, a), 1) for k in (-.007, .0, .007)]
def armenians():
    """прошение купцов: утро во дворе караван-сарая. На каменном возвышении тюк с пломбой, мотки шёлка и колокол; за ними аркада и навьюченный верблюд"""
    global CAM, TGT, LN, FOC; H_ = .40; starye(_arm, ('stol', 'pillow', 'sheet', 'surguc', 'lamp'), H_, -.06); CAM, TGT, LN, FOC = (.50, -2.95, 1.42), (.40, .80, .86), 32, 3.6; kam = mat('plita', (168, 152, 128), .9, 0, .9, 5, .28); wall = kirpich('ks', (190, 160, 122), (160, 128, 94), (178, 160, 132), 1, .5, .42, .17)
    quad([(-9, -4, 0), (11, -4, 0), (11, 9, 0), (-9, 9, 0)], kirpich('dv', (160, 146, 124), (134, 120, 100), (104, 92, 74), 1, .5, .46, .34, 'XY', .9)); q = random.Random(4); xs = [-1.20, -.42, .34, 1.02]
    [box(a + .006, -.42, -.02, b - .006, .36, H_ - q.uniform(.003, .008), kam, .009) for a, b in zip(xs, xs[1:])]; [box(a + .006, .37, -.02, b - .006, 1.12, H_ - q.uniform(.003, .008), kam, .009) for a, b in zip([-1.20, -.05, 1.02], [-.05, 1.02])]; box(-.10, -.80, -.02, .78, -.44, .19, kam, .025)   # камень для погрузки со ступенью
    arkada(6.2, -6.6, 6, 1.75, .62, 1.35, 3.7, wall, 1.5, mat('tenk', (118, 92, 70), .95, 0, .5, 6, .25)); box(-9, 6.1, 3.7, 11, 7.8, 3.85, kam, .02)
    if not _L: sys.path.insert(0, H0 + '../lyudi/'); cw = os.getcwd(); import lib; os.chdir(cw); _L.append(lib)
    L = _L[0]; O, a, b = L.camel(3, 1, 0, 2, 0.); do = list(O) if isinstance(O, (list, tuple)) else [O]; do = verblyud(do, a); L.group(do, -1.15, 5.2, 1.15, 0, .1)
    for i, (x, y, z, L, c) in enumerate(((-3.18, 4.9, 0, .98, (170, 140, 98)), (-2.36, 5.15, 0, .90, (150, 120, 84)), (-2.84, 5.0, .40, .84, (182, 152, 110)))): vyuk(x, y, z, L, .60, (.50, .47, .40)[i], (.06, -.10, .16)[i], holst_mat('tk%d' % i, c, 74, 84, .8, .012), 0., 11 + 4 * i, rv=.015, skl=1.9)   # вьюки у стены: та же мешковина в верёвках
    soloma(140, -1.6, 2.2, -1.3, 3.4); nebo(((0, (236, 208, 186)), (.15, (206, 206, 216)), (1, (110, 150, 200))), (250, 236, 224), .7); solnce((.74, .58, -.40), 6.2, (1, .78, .52), .015); return dict(exp=.1, f=5.6, ten=.93)
def meliks():
    """пять меликов: вечер в доме мелика, горит камин. На столе лист с пятью именами, четыре печати с перстнями; пятый перстень лежит отдельно"""
    global CAM, TGT, LN, FOC; starye(_mel, ('stol', 'pillow', 'lamp'), 0, -.24); CAM, TGT, LN, FOC = (.38, -1.88, 1.00), (.30, .62, .33), 25, 2.0; q = random.Random(8); dr = [mat('dosk%d' % i, c, .55, 0, .8, 7, .4) for i, c in enumerate(((104, 66, 38), (88, 54, 32), (118, 76, 44)))]
    ys = [-.95, -.55, -.12, .30, .70, 1.05]; [box(-1.9, a + .003, -.07, 2.3, b - .003, -.001 - q.uniform(0, .002), dr[i % 3], .006) for i, (a, b) in enumerate(zip(ys, ys[1:]))]   # стол из досок
    quad([(-1.85, -.94, .003), (1.9, -.94, .003), (1.9, .96, .003), (-1.85, .96, .003)], imat('skat', 'baku/gel1.png', .95, .4, .95), ((0, 0), (0, 1), (1, 1), (1, 0)))   # ковёр на столе
    F = -.44; quad([(-5, -3, F), (6, -3, F), (6, 2.5, F), (-5, 2.5, F)], kirpich('plity', (134, 116, 98), (112, 96, 80), (78, 66, 54), 1, .5, .52, .40, 'XY', .9)); wall = kirpich('kmen', (158, 138, 114), (126, 108, 88), (104, 90, 74), 1, .5, .46, .20, 'XZ', 1.2); sazha = mat('sazha', (24, 19, 17), 1, 0, .8, 9, .5); tes = mat('tes', (176, 156, 128), .9, 0, .9, 7, .28)
    X, w = -.62, 1.08; do = set(D.objects); arkada(2.5, X - w / 2, 1, w, 4.4, .50, 3.2, wall, .55, sazha, None, .34)
    for o in set(D.objects) - do: o.location.z += F
    n = 11; zs, xm = F + .50, X   # тёсаные клинья свода и столбы очага
    for i in range(n):
        t0, t1 = (math.pi * (i + e) / n for e in (.03, .97)); Pt = lambda t, r: (xm - (w / 2 + r) * math.cos(t), zs + (.34 * w + r) * math.sin(t) ** .8); a, b, c, d = Pt(t0, -.014), Pt(t1, -.014), Pt(t1, .17), Pt(t0, .17); o = ob('klin', [(x, y, z) for y in (2.43, 2.66) for x, z in (a, b, c, d)], [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], tes); g = o.modifiers.new('b', 'BEVEL'); g.width = .010; g.segments = 2
    for k in (-1, 1): [box(min(xm + k * (w / 2 - .014), xm + k * (w / 2 + .17)), 2.43, F + .25 * i, max(xm + k * (w / 2 - .014), xm + k * (w / 2 + .17)), 2.66, F + .25 * i + .249, tes, .008) for i in range(2)]
    box(xm - .95, 2.24, .62, xm + .95, 2.52, .70, mat('balka', (86, 54, 32), .7, 0, .9, 8, .4), .012); box(xm - .80, 2.0, F, xm + .80, 2.5, F + .07, tes, .015)   # деревянная полка и порог очага
    lathe(JUG, xm - .66, 2.37, .70, cop, .78, 64); lathe([(0, 0), (.05, 0), (.095, .035), (.112, .075), (.105, .076), (.08, .03), (0, .016)], xm - .28, 2.36, .70, cer, 1.1, 48); lathe([(0, 0), (.07, 0), (.11, .05), (.115, .13), (.07, .20), (.05, .23), (.06, .25), (.045, .25), (0, .22)], xm + .62, 2.37, .70, mat('glin', (150, 84, 52), .8, 0, .5, 12, .3), 1.1, 48)
    fy = 2.80; ochag(xm, fy, F + .005, .36, 3, 60, 70., .34, .062)   # прогоревший очаг: поленья в раскалённых трещинах, угли в золе, низкое пламя за ними
    myagko(xm, 2.70, F + .22, 13, .14, (1, .45, .16)); myagko(xm, 2.90, F + .17, 8, .12, (1, .50, .20)); a = D.lights.new('ot_ognya', 'AREA'); a.energy = 34; a.size = .7; a.color = (1, .50, .21); o = D.objects.new('a', a); sc.collection.objects.link(o); o.location = (xm, 2.20, .02); o.rotation_euler = (Vector((-.05, 0, 0)) - o.location).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = o.visible_glossy = False   # огонь освещает и стол
    for p, e, z, c in (((-1.7, .5, 1.2), 44, .6, (1, .60, .29)), ((2.4, -1.2, 2.2), 12, 1.6, (.50, .64, 1))): a = D.lights.new('a', 'AREA'); a.energy = e; a.size = z; a.color = c; o = D.objects.new('a', a); sc.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector((-.2, 0, 0)) - o.location).to_track_quat('-Z', 'Y').to_euler()
    nebo(((0, (40, 38, 46)), (1, (30, 34, 48))), (44, 42, 50), .10); return dict(exp=.35, f=5, ten=.66, verh=.2)
def dervish():
    """дервиш у ворот: раннее утро на каменном пороге ворот Шуши. Сам ушёл: посох у стены, хирка на камне, кяшкюль на цепочке, краюха хлеба"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.46, -3.0, 1.18), (.38, .9, .60), 33, 3.5; st = kirpich('vst', (188, 166, 136), (154, 134, 108), (128, 110, 88), 1, .5, .56, .27, 'XZ', 1.3); tes = mat('tes', (190, 170, 140), .9, 0, .9, 6, .28); q = random.Random(5)
    quad([(-7, -4, 0), (8, -4, 0), (8, 9, 0), (-7, 9, 0)], kirpich('most', (150, 136, 116), (124, 112, 96), (92, 82, 68), 1, .5, .42, .30, 'XY', 1.1)); arkada(2.1, -.15, 1, 1.9, 5.5, 1.45, 4.2, st, .9, None, None, .50)   # ворота: тёсаный камень, створка приоткрыта
    for s_, x in ((-1, -.15), (1, 1.75)): [box(min(x, x + s_ * (.24 + .10 * (i % 2))), 2.0, i * .24, max(x, x + s_ * (.24 + .10 * (i % 2))), 2.14, i * .24 + .232, tes, .012) for i in range(6)]
    dr = mat('dver', (104, 72, 46), .8, 0, .9, 9, .4); D_ = set(D.objects); [box(.19 * i + .003, 0, .02, .19 * (i + 1) - .003, .07, 1.95, dr, .006) for i in range(5)]; [box(.0, -.02, z, .95, .02, z + .10, iron, .006) for z in (.30, .95, 1.55)]; [sph(.095 + .19 * i, -.03, z + .05, .020, iron, .8) for i in range(5) for z in (.30, .95, 1.55)]; E = D.objects.new('stvor', None); sc.collection.objects.link(E)
    for o in set(D.objects) - D_ - {E}: o.parent = E
    E.location = (-.15, 2.75, 0); E.rotation_euler = (0, 0, .95)
    quad([(-.15, 3.0, 0), (1.75, 3.0, 0), (1.75, 9, .0), (-.15, 9, .0)], mat('ulica', (186, 160, 124), .95, 0, .6, 4, .2)); box(-2.5, 8.2, 0, 4.5, 8.6, 5, mat('dom', (206, 180, 142), .95, 0, .6, 3, .2)); box(.9, 8.1, 1.2, 1.5, 8.3, 2.0, mat('okno', (60, 44, 32), .9))   # за воротами светлая улица
    H_ = .17; xs = (-1.55, -.62, .30, 1.10, 2.0); [box(a + .006, -.30, 0, b - .006, 1.02, H_ - q.uniform(.0, .006), tes, .014) for a, b in zip(xs, xs[1:])]   # порог
    skala(-.98, .98, .28, .46, .34, .24, 71, mat('kamn', (150, 134, 112), .95, 0, .9, 4, .35), 5); wool = [mat('xw%d' % i, c, .97, 0, .7, 60, .25) for i, c in enumerate(((116, 92, 66), (70, 82, 72), (138, 62, 42), (164, 138, 96), (54, 66, 92), (96, 70, 50)))]; burka(-.96, .88, H_ - .02, .70, .46, .42, .08, 9, sukno=wool)   # хирка
    sh = mat('kesh', (62, 38, 24), .24, 0, .35, 16, .35); cx, cy, a = -.05, .16, .22; ca, sa = math.cos(a), math.sin(a); n, m = 48, 24; V = []   # кяшкюль: лодочка из скорлупы, носы загнуты вверх
    for i in range(n + 1):
        u = -1 + 2 * i / n; w = .135 * max(0, 1 - abs(u) ** 2.4) ** .62; zt = .165 + .085 * abs(u) ** 3; zb = .004 + .150 * abs(u) ** 2.6
        for j in range(m + 1): t = math.pi * j / m; X, Y, Z_ = .32 * u, w * math.cos(t), zt - (zt - zb) * math.sin(t) ** .8; V.append((cx + X * ca - Y * sa, cy + X * sa + Y * ca, H_ + Z_))
    o = ob('ks', V, [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j) for i in range(n) for j in range(m)], sh, None, True); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = .012
    for k in (0, m): curve([V[i * (m + 1) + k] for i in range(0, n + 1, 2)], .0065, bra)   # медная кайма
    E0, E1 = Vector(V[1 * (m + 1)]), Vector(V[(n - 1) * (m + 1)]); N = 62; W = [E0.lerp(E1, t) + Vector((.03 * math.sin(t * 9), -.10 - .20 * math.sin(math.pi * t), 0)) for t in [i / N for i in range(N + 1)]]
    for i, p in enumerate(W): f = min(1, 6 * min(i, N - i) / N); z = E0.z * (1 - f) + (H_ + .012) * f; b = E0 if i < N / 2 else E1; p = Vector((b.x + (p.x - b.x) * f, b.y + (p.y - b.y) * f, z)); nx = W[min(N, i + 1)] - W[max(0, i - 1)]; ring(*p, .0120, .0032, bra, (1.35 * (i % 2) + .12, 0, math.atan2(nx.y, nx.x)), 1.35)
    hl = mat('kraj', (196, 138, 78), .85, 0, .8, 14, .45, None, .1); mk = mat('myak', (232, 206, 156), .95, 0, 1., 50, .25, None, .15); cloth_(.22, -.20, .40, .30, mat('plat', (214, 200, 168), .95, 0, .3, 60, .15), .014, 5, 3).location.z = H_; n = 40   # краюха: разломанная лепёшка на платке
    for (x, y, z, r, a0, a1, rz) in ((.42, -.04, .012, .135, .5, 4.4, .0), (.48, -.07, .045, .105, 2.6, 5.9, .2)):
        K = [(x + r * f * math.cos(t) * (1 + .03 * math.sin(7 * t)), y + r * f * math.sin(t), H_ + z + .034 * (1 - f ** 3) ** .5) for f in [j / 8 for j in range(9)] for t in [a0 + (a1 - a0) * i / n for i in range(n + 1)]]; o = ob('hl', K, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(8) for i in range(n)], hl, None, True); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = .020; g.offset = -1
        for t in (a0, a1): curve([(x + r * f * math.cos(t), y + r * f * math.sin(t), H_ + z + .012 + .006 * math.sin(f * 40)) for f in [j / 10 for j in range(11)]], .013, mk)
    [sph(.40 + q.gauss(0, .10), -.16 + q.gauss(0, .05), H_ + .016, q.uniform(.003, .007), mk, .8) for _ in range(16)]
    ps = mat('posox', (112, 74, 44), .6, 0, .8, 16, .4); curve([(-.58, .62, H_), (-.56, .95, .62), (-.60, 1.35, 1.10), (-.55, 1.72, 1.50), (-.57, 1.97, 1.78)], .021, ps, taper=lambda t: .9 + .25 * t + .08 * math.sin(t * 37)); curve([(-.57, 1.95, 1.76), (-.54, 1.97, 1.86), (-.46, 1.97, 1.90), (-.41, 1.96, 1.83)], .024, ps); [ring(-.565, 1.80 + .012 * i, 1.585 + .014 * i, .030, .006, wool[2], (.9, .1, 0)) for i in range(4)]   # посох прислонён к стене
    beads([(-.44, -.10, H_ + .004), (-.34, -.06, H_ + .004), (-.28, -.13, H_ + .004), (-.34, -.21, H_ + .004), (-.46, -.22, H_ + .004), (-.54, -.17, H_ + .004)], .0115, mat('amb', (150, 74, 20), .18, 0, 0, 1, 0, None, .3), (-.40, -.28, H_ + .004))
    nebo(((0, (240, 206, 168)), (.15, (206, 204, 214)), (1, (104, 146, 198))), (250, 232, 212), .55); solnce((.80, .58, -.34), 7.5, (1, .72, .44), .015); myagko(.9, 5.0, 2.2, 90, .6, (1, .84, .62)); return dict(exp=.1, f=5.6, ten=.90)
def svitok(x, y, z, L, r, a, m, l=None, s=0.):   # свёрнутый лист: трубка с видной закруткой на концах, перевязана лентой
    n, k = 72, 2.6; ca, sa = math.cos(a), math.sin(a); P = [(r * (.45 + .55 * i / n), 2 * math.pi * k * i / n + s) for i in range(n + 1)]; V = [(x + u * ca - q * math.cos(t) * sa, y + u * sa + q * math.cos(t) * ca, z + r + q * math.sin(t)) for u in (-L / 2, L / 2) for q, t in P]
    o = ob('svitok', V, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], m, None, True); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = min(.006, r * .09)
    if l: ring(x, y, z + r, r * 1.03, r * .10, l, (math.pi / 2, 0, a + math.pi / 2), 1)
def sunduk(x, y, z, w, d, h, a, m, kr=0., gv=None):   # дорожный сундук: доски, кованые полосы с гвоздями, скоба замка; kr — насколько откинута крышка
    do = set(D.objects); n = 4; gv = gv or iron
    for i in range(n): box(-w / 2, -d / 2, h * i / n + .002, w / 2, -d / 2 + .022, h * (i + 1) / n - .002, m, .004)
    for s in (-1, 1): box(s * w / 2 - .011, -d / 2 + .01, 0, s * w / 2 + .011, d / 2, h, m, .004)
    box(-w / 2, d / 2 - .022, 0, w / 2, d / 2, h, m, .004); box(-w / 2, -d / 2, 0, w / 2, d / 2, .02, m, .004); us = [-w * .36, 0, w * .36]
    for u in us: box(u - .022, -d / 2 - .006, 0, u + .022, -d / 2 + .004, h, iron, .002); [sph(u, -d / 2 - .007, h * f, .008, gv, .9) for f in (.14, .38, .62, .86)]
    for s in (-1, 1): box(min(s * w / 2, s * (w / 2 + .004)) - .022, -d / 2 - .005, 0, max(s * w / 2, s * (w / 2 + .004)) + .022, -d / 2 + .03, h, iron, .003)
    niz = set(D.objects) - do; do2 = set(D.objects); K = 9; V = []   # крышка слегка горбом
    for u in (-w / 2 - .012, w / 2 + .012):
        for j in range(K + 1): t = j / K; V.append((u, -d / 2 - .012 + (d + .024) * t, .05 + .07 * math.sin(math.pi * t)))
    N_ = K + 1; o = ob('krysh', V, [(j, j + 1, N_ + j + 1, N_ + j) for j in range(K)], m, None, True); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = .024
    for s in (-1, 1): ob('tor', [V[(0 if s < 0 else N_) + j] for j in range(N_)] + [(s * (w / 2 + .012), d / 2 + .012, 0), (s * (w / 2 + .012), -d / 2 - .012, 0)], [tuple(range(N_ + 2))], m)
    box(-w / 2 - .012, -d / 2 - .016, 0, w / 2 + .012, -d / 2 + .006, .055, m, .004)
    for u in us: polosa([(u, V[j][1], V[j][2] + .0255) for j in range(N_)], (1, 0, 0), .044, .004, iron); box(u - .022, -d / 2 - .021, 0, u + .022, -d / 2 - .010, .078, iron, .002)   # полоса лежит поверх крышки толщиной .024
    box(-.035, -d / 2 - .025, -.075, .035, -d / 2 - .012, .02, iron, .004); ring(0, -d / 2 - .018 - .014 * max(0, math.cos(kr)) + .020 * math.sin(kr), -.055 - .020 * math.cos(kr), .024, .006, iron, (kr - math.pi / 2, 0, 0))   # кольцо свисает отвесно и у откинутой крышки
    vr = set(D.objects) - do2; E = D.objects.new('sund', None); H = D.objects.new('petli', None); [sc.collection.objects.link(q) for q in (E, H)]; E.location = (x, y, z); E.rotation_euler = (0, 0, a); H.parent = E; H.location = (0, d / 2, h); H.rotation_euler = (-kr, 0, 0)   # минус: крышка откидывается вверх и назад, а не сквозь дно
    for o in niz: o.parent = E
    for o in vr: o.parent = H; o.matrix_parent_inverse = Matrix.Translation((0, -d / 2, 0))
def raskatan(x, y, L, hv, r, a, m, n=5.2, seed=2):   # ковёр наполовину скатан: хвост длиной hv лежит к зрителю, дальше рулон радиуса r; кайма и бахрома на краю
    nt, ns, nu = 60, 260, 60; P = [(-hv * (1 - i / nt), .010) for i in range(nt)]; P += [(p * math.cos(t), r + .010 + p * math.sin(t)) for i in range(ns + 1) for p, t in ((r * (1 - .80 * i / ns), -math.pi / 2 + 2 * math.pi * n * i / ns),)]; ca, sa = math.cos(a), math.sin(a); S = [0]
    for p, q in zip(P, P[1:]): S.append(S[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    V = []; uv = []
    for (d, z), s in zip(P, S):
        k = max(0, 1 - s / hv)
        for j in range(nu + 1): u = (j / nu - .5) * L; h = .010 * k ** .5 * (1 + math.sin(u * 8 + seed + 3 * s)); V.append((x + u * ca - d * sa, y + u * sa + d * ca, z + h)); uv.append((j / nu, s / (L * 1.6)))
    N_ = nu + 1; o = ob('rulon', V, [(i * N_ + j, i * N_ + j + 1, i * N_ + N_ + j + 1, i * N_ + N_ + j) for i in range(len(P) - 1) for j in range(nu)], m, uv, True); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = .009; nb = mat('bahr2', (222, 204, 166), .95, 0, .3, 90, .2); q = random.Random(seed)
    for j in range(150): u = (j / 149 - .5) * L; e = q.uniform(.045, .07); W = lambda du, d, z: (x + (u + du) * ca - d * sa, y + (u + du) * sa + d * ca, z); curve([W(0, -hv, .016), W(.003, -hv - e * .5, .008), W(q.gauss(0, .010), -hv - e, .004)], .0023, nb, res=1)
    for k in (-.34, .34): kanat([(x + k * L * ca - (r + .012) * math.cos(t) * sa, y + k * L * sa + (r + .012) * math.cos(t) * ca, r + .014 + (r + .010) * math.sin(t)) for t in [2 * math.pi * i / 60 for i in range(61)]], .009, rope)
def mashal(x, y, h, seed=3):   # машал: железная корзина с углями на высоком шесте, воткнутом между камней
    brevno((x, y, 0), (x, y, h), .024, .020, 5, .1); lathe([(.028, -.10), (.034, -.02), (.05, .0), (0, .005)], x, y, h, iron, 1, 32); z = h + .01; n = 10
    for i in range(n): t = 6.2832 * i / n; curve([(x + r * math.cos(t), y + r * math.sin(t), z + b) for r, b in ((.03, 0), (.085, .03), (.105, .10), (.115, .17), (.135, .205))], .0060, iron)
    [ring(x, y, z + b, r, .0065, iron) for r, b in ((.088, .035), (.107, .105), (.117, .172))]; zm = zhar_mat('ugl', .035, 11., .7, .3); q = random.Random(seed); [ugol(x + r * math.cos(t), y + r * math.sin(t), z + .05 + .045 * (i % 3), .036, zm, q) for i in range(16) for r, t in ((.055 * q.random() ** .5, q.uniform(0, 6.28)),)]
    plamya_ob(x, y, z + .10, .085, .075, .36, 100., 4.); plamya_ob(x - .03, y - .01, z + .10, .06, .05, .26, 90., 8.)
def stolica():
    """столица потеряна: ночь у распахнутых резных ворот, за ними тёмный город без огней. Двор уходит: мул под ковровыми вьюками, раскрытый сундук с архивом и серебром, ковёр не успели скатать, на нём ключ от города. Светит один машал"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.60, -3.1, 1.15), (.52, 1.0, .655), 34, 3.9; q = random.Random(12); brz = mat('bronza', (196, 132, 54), .28, 1, .5, 30, .35); bir = mat('biryuza', (20, 118, 126), .16, 0, .25, 9, .3)
    st = kirpich('nst', (196, 148, 100), (164, 116, 76), (120, 98, 78), 1, .5, .26, .075); quad([(-9, -4, 0), (10, -4, 0), (10, 22, 0), (-9, 22, 0)], kirpich('most', (150, 104, 70), (112, 76, 54), (66, 48, 38), 1, .5, .34, .24, 'XY', 1.2)); X, Y, w, zs, kk = -1.02, 5.2, 2.54, 1.25, .43; arkada(Y, X - w / 2, 1, w, 1.5, zs, 6, st, .9, None, bir, kk); quad([(-9, Y, 0), (X - w / 2 - 1.5, Y, 0), (X - w / 2 - 1.5, Y, 6), (-9, Y, 6)], st); xn = X + w / 2 + 1.5
    for o in [o for o in D.objects if o.type == 'MESH' and len(o.data.polygons) == 1 and abs(o.data.vertices[0].co.y - Y - .9) < .01 and o.data.vertices[0].co.x > X - w / 2 - .01 and o.data.vertices[1].co.x < X + w / 2 + .01]: D.objects.remove(o)   # задняя стенка ниши: ворота сквозные
    A = lambda u: zs + kk * w * max(0, 1 - (u / (w / 2)) ** 2) ** .4   # высота проёма на расстоянии u от середины: та же дуга, что в arkada
    arkada(Y, xn + .28, 3, 1.25, .28, 1.15, 6, st, .26, None, bir, .55); pn = [imat('pnv%d' % i, 'baku/' + f, .5, .25, 1.) for i, f in enumerate(('panel.png', 'panel2.png'))]; [quad([(a, Y + .25, .10), (a + 1.25, Y + .25, .10), (a + 1.25, Y + .25, 2.0), (a, Y + .25, 2.0)], pn[i % 2]) for i in range(3) for a in (xn + .28 + 1.53 * i,)]   # глухие ниши с изразцовым букетом вдоль стены
    n = 40; U = [-w / 2 - .0 + w * i / n for i in range(n + 1)]; iz = imat('izr', 'baku/dado.png', .2, .35, 1.1); V = [(X + u, Y - .018, A(u) + .03) for u in U] + [(X + u, Y - .018, 2.75) for u in U]; ob('tim', V, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], iz, [((a - X) / 1.3, (c - 1.5) / .45) for a, b, c in V])   # над проёмом изразцы
    rz = rezba('rvor', (190, 112, 54), (62, 30, 16), .018); ram = derevo('rama', (146, 82, 40), (66, 32, 16))
    for s, ug in ((1, -.30), (-1, .22)):   # створки распахнуты наружу: к петлям ниже, к середине проёма выше
        do = set(D.objects); W_ = w / 2 - .02; P = [(s * W_ * i / 24, A(w / 2 - W_ * i / 24) - .03) for i in range(25)]; B = [(0, .03)] + P + [(s * W_, .03)]; B_ = B if s < 0 else B[::-1]; m_ = len(B); ob('stv', [(a, -.045, b) for a, b in B_], [tuple(range(m_))], rz, [(a * .62, b * .43) for a, b in B_]); ob('stz', [(a, .03, b) for a, b in B_], [tuple(range(m_))], ram); curve([(a, -.03, b) for a, b in B], .036, ram, True).data.splines[0].type = 'POLY'
        for z in (.34, .80, 1.24): box(min(0, s * W_), -.062, z - .030, max(0, s * W_), -.040, z + .030, brz, .005); [sph(s * W_ * (i + .5) / 9, -.064, z, .019, brz, .8) for i in range(9)]
        ring(s * (W_ - .15), -.085, .98, .070, .0105, brz, (math.pi / 2, 0, 0)); sph(s * (W_ - .15), -.070, 1.05, .034, brz, .7); vmeste(do, (X + s * w / 2, Y - .07, 0), (0, 0, ug * 1.0))
    dom = kirpich('dom', (112, 110, 124), (92, 90, 106), (70, 70, 84), 1, .5, .3, .09); okn = mat('okno', (8, 9, 14), .9); kup = mat('kup', (44, 96, 116), .4, 0, .4, 12, .3)   # за воротами ни одного огня
    for a, b, y_, h_ in ((-5.2, -3.4, 12, 2.1), (-3.3, -2.3, 14, 2.9), (-1.7, -.5, 15, 1.75), (-.3, 1.2, 12, 1.5)): box(a, y_, 0, b, y_ + 3, h_, dom, .02); box(a - .08, y_ - .1, h_, b + .08, y_ + 3.1, h_ + .10, dom, .02); [box(a + .25 + .55 * i, y_ - .02, h_ - 1.1, a + .50 + .55 * i, y_ + .2, h_ - .55, okn, .01) for i in range(2)]
    lathe([(.95, 0), (.95, 2.45), (1.06, 2.5), (1.06, 2.58), (0, 2.58)], -1.12, 20, 0, dom, 1, 64); lathe([(.98, 0), (1.06, .25), (1.0, .62), (.74, 1.0), (.36, 1.28), (.05, 1.46), (.03, 1.62), (0, 1.64)], -1.12, 20, 2.55, kup, 1, 64)
    gryada(60, 3.4, 1.2, 31, (34, 44, 72), (62, 78, 108)); zvezdy(34, 200, (-21, -2), (5.0, 10.5), 5)
    # мул под вьюками
    g1 = imat('hurj', 'baku/gel1.png', .95, .4, 1.0); g2 = imat('hurj2', 'baku/gel2.png', .95, .4, 1.05); lea = kozha('kozhr', (150, 52, 30), (84, 22, 15)); mx, my, ma = -.52, 2.85, -1.02
    m = kon(mx, my, 0, ma, .3, 'stoit', 'boz', .088, 8, 8); bpy.context.view_layer.update(); me = m.data; V = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); zt = V[:, 2].max(); g = V[:, 2] > zt - 1.1; V[g, 2] += (V[g, 2] - (zt - 1.1)) * .9; me.vertices.foreach_set('co', V.ravel()); me.update()   # уши длиннее конских
    bpy.context.view_layer.update(); H_ = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', H_); H_ = H_.reshape(-1, 3) @ np.array(m.matrix_world)[:3, :3].T + np.array(m.matrix_world)[:3, 3]; a_ = np.array((math.sin(ma), -math.cos(ma), 0)); mr = H_[(H_ @ a_).argmax()]; ve = H_[H_[:, 2].argmax()] - np.array((0, 0, .20)); ax = mr - ve; l_ = np.linalg.norm(ax); ax /= l_; bo = np.cross(ax, (0, 0, 1)); bo /= np.linalg.norm(bo); vv = np.cross(bo, ax); krn = mat('nedouz', (176, 30, 28), .6, 0, .4, 90, .3); pt_ = {}
    from scipy.spatial import ConvexHull
    for f in (.40, .76):   # недоуздок: ремни обхватывают морду по её сечению
        d = (H_ - ve) @ ax; g = np.abs(d - f * l_) < .030; Q = np.c_[(H_[g] - ve) @ bo, (H_[g] - ve) @ vv]; Q = Q[np.hypot(*Q.T) < .17]; Q = Q[np.hypot(*(Q - np.median(Q, 0)).T) < .13]; c_ = Q.mean(0); h = Q[ConvexHull(Q).vertices]; h = c_ + (h - c_) * 1.05; W3 = [tuple(ve + ax * f * l_ + bo * a + vv * b) for a, b in h]; curve(W3, .0100, krn, True).data.splines[0].type = 'POLY'; pt_[f] = [W3[h[:, 0].argmin()], W3[h[:, 0].argmax()], W3[h[:, 1].argmin()]]
    for i in (0, 1): rod(pt_[.40][i], pt_[.76][i], .0095, krn); [sph(*pt_[f][i], .018, brz, .8) for f in pt_]
    p = pt_[.76][2]; kanat([p, (p[0] + .05, p[1] - .03, p[2] - .28), (p[0] + .20, p[1] + .05, .55), (p[0] + .45, p[1] + .20, .62), (mx - .05, my - .30, .92)], .009, rope)
    do = set(D.objects); [pillow(s * .36, .06, .98, .28, .70, .46, g, (0, s * .10, 0)) for s, g in ((-1, g1), (1, g2))]; 
    for y_ in (-.16, .28): kanat([(.53 * math.sin(t), y_, 1.00 + .30 * math.cos(t)) for t in [-2.0 + 4.0 * i / 40 for i in range(41)]], .010, rope)
    vyuk(0, .06, 1.27, .74, .44, .24, math.pi / 2, holst_mat('tk1', (188, 158, 112), 150, 170), 0., 7, rv=.011); do2 = set(D.objects); vmeste(do, (mx, my, 0), (0, 0, ma))
    # раскрытый сундук: красная кожа в медных полосах, архив и серебро
    zh = globals()['iron']; globals()['iron'] = brz; sx, sy = -.70, 1.02; sunduk(sx, sy, 0, .86, .50, .40, .14, lea, 1.80, silver); pt = [o for o in D.objects if o.name.startswith('petli')][-1]; K = 12; V = [(u, .22 - .44 * i / K, .012 + .07 * math.sin(math.pi * (.06 + .88 * i / K))) for i in range(K + 1) for u in (-.395, .395)]; o = ob('podkl', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(K)], imat('rosp', 'baku/panel.png', .45, .2, 1.), [(u / .395, .40 + .58 * i / K) for i in range(K + 1) for u in (-1 * .395, .395)], True); o.parent = pt; o.matrix_parent_inverse = Matrix.Translation((0, -.25, 0))   # крышка изнутри расписана цветами
    sunduk(-1.62, 1.55, 0, .74, .48, .42, -.12, derevo('sund2', (150, 84, 40), (70, 34, 16)), 0., silver); key(-.30, .08, .020, .50, 1.15); globals()['iron'] = zh
    bum = mat('bumaga', (222, 194, 142), .9, 0, .3, 30, .12, None, .1); lent = [mat('len%d' % i, c, .6, 0, .3, 60, .2) for i, c in enumerate(((168, 26, 30), (30, 84, 142), (206, 150, 50)))]; quad([(sx - .36, sy - .24, .26), (sx + .40, sy - .12, .26), (sx + .36, sy + .24, .26), (sx - .40, sy + .12, .26)], lent[1])
    for i in range(24): svitok(sx - .16 + q.uniform(-.06, .06), sy + q.uniform(-.14, .15), .26 + .042 * (i // 6), q.uniform(.34, .42), q.uniform(.026, .036), .16 + q.gauss(0, .14), bum, lent[i % 3], q.uniform(0, 6))
    lathe(JUG, sx + .25, sy + .02, .26, silver, .50, 72); tray(sx + .10, sy - .06, .40, .13, silver)
    pillow(-1.60, 1.52, .70, .62, .42, .30, g2, (0, .03, -.10))
    raskatan(-.52, .36, 1.34, .80, .105, .10, imat('kv_s', 'baku/gel1.png', .95, .5, 1.15))
    svitok(-.92, .02, .022, .38, .036, .5, bum, lent[0]); svitok(-.74, -.15, .022, .34, .030, -.2, bum, lent[1]); svitok(1.02, .98, 0, .36, .032, -.5, bum, lent[0]); svitok(1.45, .45, 0, .34, .028, .7, bum, lent[2]); [curve([(a + R(-.1, .1), b + R(-.1, .1), .004), (a, b, .007), (a + R(-.1, .1), b + R(-.1, .1), .004)], .0022, straw, res=1) for _ in range(170) for a, b in ((q.uniform(-.2, 2.6), q.uniform(.9, 3.4)),)]; pechat(-.50, -.14, .024, .030, 6, 2)
    lathe(JUG, .30, .66, 0, cop, .84, 72); tray(.58, .38, .004, .21, cop); purse(.62, .40, .028, lent[0], .62)
    for i in range(20): a, b = .40 + q.gauss(0, .06), .14 + q.gauss(0, .05); coin(a, b, pol(a, b) + .004, .024, silver, (), (q.gauss(0, .08), q.gauss(0, .08), 0))
    fx, fy = .42, 1.42; tes = kamen_mat('skalm', (172, 142, 112), (100, 82, 70), 3.5, .014); [skala(fx + .16 * math.cos(a), fy + .14 * math.sin(a), .05, .12, .11, .10, 30 + i, tes, 5) for i, a in enumerate((.2, 1.5, 2.7, 3.9, 5.2))]; mashal(fx, fy, 1.22)
    myagko(fx - .05, fy - .24, 1.60, 170, .07, (1, .54, .22)); myagko(-.25, 4.3, 2.0, 30, .25, (1, .52, .22)); myagko(.30, -.75, 1.25, 40, .35, (1, .57, .27)); myagko(-1.9, 1.2, 1.7, 34, .3, (1, .58, .28))
    nebo(((0, (70, 104, 142)), (.08, (52, 82, 128)), (.16, (30, 50, 98)), (.3, (18, 30, 70)), (1, (16, 26, 58))), (96, 122, 158), .75, (.54, .80), .5); solnce((.55, .60, -.62), 1.1, (.46, .62, 1), .02); return dict(exp=.60, f=6.5, ten=.72, verh=.06)
def sneg_na(m, lo=.50, hi=.74, c=(226, 232, 242), sc_=7.):   # снег лёг на верхние грани вещи: чем положе место, тем белее, край рваный
    t = m.node_tree; N, L = t.nodes.new, t.links.new; b = t.nodes['Principled BSDF']; i = b.inputs['Base Color']; g = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'], s.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc_; n.inputs['Detail'].default_value = 9; L(g.outputs['Position'], n.inputs['Vector'])
    a = N('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .9; a.inputs[2].default_value = -.45; L(n.outputs[0], a.inputs[0]); q = N('ShaderNodeMath'); L(a.outputs[0], q.inputs[0]); L(s.outputs[2], q.inputs[1]); r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = lo, hi; L(q.outputs[0], r.inputs['Value'])
    x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L(r.outputs[0], x.inputs[0]); x.inputs[7].default_value = lin(c); k = i.links[0].from_socket if i.links else None
    if k: L(k, x.inputs[6])
    else: x.inputs[6].default_value = i.default_value
    L(x.outputs[2], i); nb = b.inputs['Normal']
    if nb.links and nb.links[0].from_node.type == 'BUMP': bu = nb.links[0].from_node.inputs['Strength']; w = N('ShaderNodeMapRange'); w.inputs['To Min'].default_value = bu.default_value; w.inputs['To Max'].default_value = .12 * bu.default_value; L(r.outputs[0], w.inputs['Value']); L(w.outputs[0], bu)   # под снегом трещин не видно
    return m
def gora_sneg(y, h, seed, kam, haze, hz, w, lo=.30, hi=.52, **k):   # хребет под снегом: круча голая, положе — снег, даль в дымке
    gora(y, h, seed, kam, haze, hz, w, **k); m = D.objects[-1].data.materials[0] if D.objects[-1].name.startswith('gora') else [o for o in D.objects if o.name.startswith('gora')][-1].data.materials[0]; t = m.node_tree; N, L = t.nodes.new, t.links.new; d = [n for n in t.nodes if n.type == 'BSDF_DIFFUSE'][0]
    g = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'], s.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 14. / h; n.inputs['Detail'].default_value = 12; n.inputs['Roughness'].default_value = .65; L(g.outputs['Position'], n.inputs['Vector']); a = N('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .9; a.inputs[2].default_value = -.45; L(n.outputs[0], a.inputs[0]); q = N('ShaderNodeMath'); L(a.outputs[0], q.inputs[0]); L(s.outputs[2], q.inputs[1]); r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = lo, hi; L(q.outputs[0], r.inputs['Value']); x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L(r.outputs[0], x.inputs[0]); x.inputs[6].default_value = lin(kam); x.inputs[7].default_value = lin((236, 238, 246)); L(x.outputs[2], d.inputs[0])
    p = N('ShaderNodeBump'); p.inputs['Strength'].default_value = .8; p.inputs['Distance'].default_value = h * .02; L(n.outputs[0], p.inputs['Height']); L(p.outputs[0], d.inputs['Normal'])
def nagara(x, y, z, r, rx, ry, kozh_, med, obod):   # походная литавра: медный котёл, кожа в шнурах, бубенцы по краю
    do = set(D.objects); lathe([(0, 0), (.30, .015), (.62, .12), (.86, .36), (.97, .66), (1., .92), (1.03, .95), (1.03, 1.), (.99, 1.)], 0, 0, 0, med, r, 72); lathe([(0, 1.005), (.6, 1.005), (.98, 1.002), (1.045, .985), (1.05, .90), (1.03, .86)], 0, 0, 0, kozh_, r, 72); ring(0, 0, r * .88, r * 1.05, r * .030, obod); ring(0, 0, r * .30, r * .83, r * .022, obod); n = 18
    ring(0, 0, r * 1.006, r * .70, r * .016, red_); ring(0, 0, r * 1.006, r * .60, r * .010, red_); [ring(r * .65 * math.cos(t), r * .65 * math.sin(t), r * 1.006, r * .022, r * .010, red_) for t in [6.2832 * k / 20 for k in range(20)]]
    for i in range(n):
        f = lambda t, R_, h: (r * R_ * math.cos(t), r * R_ * math.sin(t), r * h); a, c, e = [6.2832 * (i + k) / n for k in (0, .5, 1)]; curve([f(a, 1.055, .88), f((a + c) / 2, 1.02, .60), f(c, .86, .30)], r * .018, rope); curve([f(c, .86, .30), f((c + e) / 2, 1.02, .60), f(e, 1.055, .88)], r * .018, rope); sph(*f(a, 1.085, .88), r * .035, silver, 1)
    vmeste(do, (x, y, z), (rx, ry, .3))
def znamya(x, y, z0, z1, w, h, m, seed=0):   # знамя на ветру: шёлк волнами, конец с двумя языками, золотая бахрома, на древке кованое копьё и бунчук
    dr = derevo('drevko', (134, 58, 34), (64, 24, 16)); gold_ = mat('zol_kist', (214, 158, 62), .42, .6, .3, 90, .2); rod((x, y, z0), (x, y, z1), .019, dr, .016); brz = D.materials.get('bronza') or mat('bronza', (196, 132, 54), .28, 1, .5, 30, .35)
    lathe([(0, -.01), (.022, 0), (.034, .03), (.020, .055), (.016, .07), (.040, .13), (.030, .20), (.010, .29), (0, .31)], x, y, z1, brz, 1, 40); nu, nv = 150, 60; V = []; U = []; q = random.Random(seed)
    def P(u, v): a = u * w; e = .045 + .10 * u; f = e * math.sin(9.5 * u + 1.9 * v + seed) + .35 * e * math.sin(21 * u - 3.1 * v + 1); return (x + .018 + a * .965, y - .02 + f, z1 - .05 - v * h - .20 * u ** 1.6 * w * .45 - .030 * math.sin(7 * u + 2 * v) * u)
    for i in range(nu + 1):
        for j in range(nv + 1): v = j / nv; yz = 1 - .34 * (1 - abs(2 * abs(v - .5) * 2 - 1)) * 0 - .36 * max(0, 1 - abs(v - .5) / .5); u = i / nu * yz; V.append(P(u, v)); U.append((u, 1 - v))
    N_ = nv + 1; o = ob('znam', V, [(i * N_ + j, i * N_ + j + 1, i * N_ + N_ + j + 1, i * N_ + N_ + j) for i in range(nu) for j in range(nv)], m, U, True); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = .004
    K = [V[i * N_ + nv] for i in range(0, nu + 1, 3)] + [V[nu * N_ + j] for j in range(nv, -1, -2)]; curve(K, .0075, gold_); curve([V[i * N_] for i in range(0, nu + 1, 3)], .0075, gold_)
    for p, r_ in zip(K, K[1:]):
        for k in range(3): f = k / 3; a = [p[c] * (1 - f) + r_[c] * f for c in range(3)]; rod(a, (a[0] + .035 + q.gauss(0, .006), a[1] + q.gauss(0, .006), a[2] - .045), .0032, gold_, .002)
    [ring(x, y, z1 - .07 - h * f, .024, .006, gold_) for f in (0, .25, .5, .75, .98)]
    for i in range(150): t = q.uniform(0, 6.28); l = q.uniform(.24, .36); r = q.uniform(.012, .05); curve([(x + .02 * math.cos(t), y + .02 * math.sin(t), z1 - .005), (x + .05 + r * math.cos(t), y + r * math.sin(t), z1 - .05), (x + .10 + 1.8 * r * math.cos(t), y + 1.5 * r * math.sin(t), z1 - l)], .0024, red_, res=1)
def sbruya(o, x, y, z, a, s, chul, kozh_, serebro, krn):   # конь под седлом: узорная попона по спине, кожаное седло, нагрудник и узда в серебре
    from mathutils.bvhtree import BVHTree; from scipy.spatial import ConvexHull
    me = o.data; V = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3) * s; B = BVHTree.FromPolygons(V.tolist(), [tuple(p.vertices) for p in me.polygons]); do = set(D.objects); gold_ = mat('tesma', (206, 158, 70), .4, .7, .2, 90, .2)
    def verh(y_): q = B.ray_cast(Vector((0, y_, 9)), Vector((0, 0, -1)))[0]; return q.z if q else 0
    def prof(y_, L_, off, lift=0., n=46):   # поперечный обвод: по спине и боку, дальше ткань висит отвесно
        zt = verh(y_) + off; zz = np.linspace(zt - .002, zt - 1.1, 110); w = 0; R_ = [(0., zt + lift)]
        for h_ in zz:
            q = B.ray_cast(Vector((1.2, y_, h_ - off * .4)), Vector((-1, 0, 0)))[0]; w = max(w, min(q.x, .42) + off if q else 0); R_.append((w, h_ + lift * max(0, 1 - w / .16)))
        R_ = np.array(R_); l = np.r_[0, np.cumsum(np.hypot(*np.diff(R_, axis=0).T))]; t = np.linspace(0, L_, n); return np.interp(t, l, R_[:, 0]), np.interp(t, l, R_[:, 1])
    def list_(ys, L_, off, m, lift=lambda u: 0, uv=(1., 1.), th=.010, vol=0.):
        V_ = []; U = []; n = 46
        PR_ = [prof(float(c), L_(i / (len(ys) - 1)), off, lift(i / (len(ys) - 1)), n) for i, c in enumerate(ys)]; XX = gf(np.array([p[0] for p in PR_]), (2.5, 1)); ZZ = gf(np.array([p[1] for p in PR_]), (2.5, .6)); XX[:, 0] = 0
        for i, c in enumerate(ys):
            for j in range(-n + 1, n): k = abs(j); vis = (k / (n - 1)) ** 2 * vol * math.sin(i * .55 + (1 if j > 0 else 2)); V_.append(((XX[i, k] + vis) * (1 if j > 0 else -1), float(c), ZZ[i, k])); U.append((i / (len(ys) - 1) * uv[0], (j + n - 1) / (2 * n - 2) * uv[1]))
        M_ = 2 * n - 1; q = ob('pokr', V_, [(i * M_ + j, i * M_ + j + 1, i * M_ + M_ + j + 1, i * M_ + M_ + j) for i in range(len(ys) - 1) for j in range(M_ - 1)], m, U, True); g = q.modifiers.new('s', 'SOLIDIFY'); g.thickness = th; g.offset = 0; E = [V_[i * M_] for i in range(len(ys))]; F = [V_[i * M_ + M_ - 1] for i in range(len(ys))]; return [E, F, V_[:M_], V_[-M_:]]
    ym = V[np.abs(V[:, 0]) < .05]; y0, y1 = -.46 * s / .1, .62 * s / .1; y0, y1 = y0 + KX, y1 + KX   # от холки до крупа
    K = list_(np.linspace(y0, y1, 70), lambda u: .80 - .03 * math.cos(u * 6.28), .030, chul, uv=(1, 1), vol=.012)
    for c in K: curve(c[::2], .0085, gold_)
    for c in K[:2]:
        for p, r_ in zip(c, c[1:]):
            for f in (0, .5): a_ = [p[i] * (1 - f) + r_[i] * f for i in range(3)]; rod(a_, (a_[0], a_[1] + R(-.006, .006), a_[2] - .060), .0045, velv if R(0, 1) < .6 else gold_)
    c0 = y0 + .36 * s / .1; h = .30 * s / .1; S_ = list_(np.linspace(c0 - h * .72, c0 + h * .72, 50), lambda u: .20 + .24 * math.sqrt(max(0, 1 - (2 * u - 1) ** 2)), .048, kozh_, lambda u: .030 + .11 * max(0, (.24 - u) / .24) ** 1.4 + .075 * max(0, (u - .76) / .24) ** 1.4, th=.018)
    for c in S_: curve(c[::2], .0075, serebro)
    zl = S_[2][len(S_[2]) // 2][2] - .005; sph(0, c0 - h * .74, zl + .035, .033, serebro, 1.15); pd = B.ray_cast(Vector((1.2, c0, verh(c0) - .42)), Vector((-1, 0, 0)))[0]
    for k in (-1, 1):   # путлище и стремя, подпруга поверх попоны
        xs = (pd.x if pd else .3) + .085; zs = verh(c0) - .36; vmeste_ = polosa([(k * xs, c0 - .02, zs), (k * (xs + .012), c0 - .02, zs - .36)], (0, 1, 0), .030, .006, kozh_); ring(k * (xs + .012), c0 - .02, zs - .435, .068, .0085, serebro, (math.pi / 2, 0, math.pi / 2)); box(k * (xs + .012) - .045, c0 - .085, zs - .508, k * (xs + .012) + .045, c0 + .045, zs - .494, serebro, .004)
    N_ = 40; W3 = []   # нагрудник
    for i in range(N_ + 1):
        t = -1.35 + 2.7 * i / N_; h_ = verh(y0) - .30 - .16 * math.cos(t * 1.1); d_ = Vector((math.sin(t), -math.cos(t) * 1.0, 0)); q = B.ray_cast(Vector((0, y0 + .10, h_)) + d_ * 1.6, -d_, 1.6)[0]
        if q: W3.append(q + d_.normalized() * .022)
    polosa([tuple(p) for p in W3], (0, 0, 1), .044, .008, kozh_)
    for i, p in enumerate(W3[2:-2:3]): n_ = Vector((p.x, p.y - y0 - .10, 0)).normalized(); sph(*(p + n_ * .008), .020, serebro, 1); rod(p + n_ * .012 - Vector((0, 0, .02)), p + n_ * .012 - Vector((0, 0, .075)), .0045, serebro); sph(*(p + n_ * .014 - Vector((0, 0, .088))), .0155, serebro, 1)
    H_ = V; mr = H_[(H_[:, 1]).argmin()]; ve = H_[H_[:, 2].argmax()] - np.array((0, 0, .11)); ax = mr - ve; l_ = np.linalg.norm(ax); ax /= l_; bo = np.array((1., 0, 0)); vv = np.cross(bo, ax); pt_ = {}   # узда
    for f in (.13, .52, .76):
        d = (H_ - ve) @ ax; g = np.abs(d - f * l_) < .028; Q = np.c_[(H_[g] - ve) @ bo, (H_[g] - ve) @ vv]; Q = Q[np.hypot(*Q.T) < .22]; Q = Q[np.hypot(*(Q - np.median(Q, 0)).T) < .16]
        if len(Q) < 8: print('УЗДА: мало точек', f); continue
        c_ = Q.mean(0); h_ = Q[ConvexHull(Q).vertices]; h_ = c_ + (h_ - c_) * 1.07; W4 = [tuple(ve + ax * f * l_ + bo * a_ + vv * b) for a_, b in h_]; curve(W4, .0105, krn, True).data.splines[0].type = 'POLY'; pt_[f] = [W4[h_[:, 0].argmin()], W4[h_[:, 0].argmax()], W4[h_[:, 1].argmin()], W4[h_[:, 1].argmax()]]
    F_ = sorted(pt_); gl = mat('glaz', (22, 12, 8), .06, 0, 0, 3, 0); ve_k = mat('veko', (44, 24, 16), .6)
    for k in (-1, 1):   # глаз: тёмный, влажный, в веках
        p = (Vector(pt_[F_[0]][(k + 1) // 2]) + Vector(pt_[F_[1]][(k + 1) // 2])) / 2 - Vector(vv) * .060; p.x = 0; q_ = B.ray_cast(p + Vector((k * .6, 0, 0)), Vector((-k, 0, 0)))[0]
        print('ГЛАЗ', k, q_, 'голова', l_)
        if q_: q_ = q_ + Vector((k * .020, 0, 0)); e = sph(q_.x - k * .004, q_.y, q_.z, .030, gl, 1); sph(q_.x + k * .0235, q_.y - .006, q_.z + .012, .0052, mat('blik', (255, 244, 226), .3, 0, 0, 3, 0, ((255, 244, 226), 1.2)), 1); u = Vector(ax); w_ = Vector(vv); [curve([q_ + Vector((k * (.010 + .012 * math.sin(math.pi * t)), 0, 0)) + u * (-.036 + .072 * t) + w_ * d_ * .024 * math.sin(math.pi * t) for t in [j / 10 for j in range(11)]], .0062, ve_k) for d_ in (-1, 1)]
    for i in (0, 1):
        for f, g in zip(F_, F_[1:]): rod(pt_[f][i], pt_[g][i], .0095, krn)
        for f in F_: sph(*pt_[f][i], .021, serebro, .8)
        e = pt_[F_[-1]][i]; k = 1 if i else -1; ring(e[0] + k * .01, e[1], e[2] - .02, .032, .006, serebro, (0, math.pi / 2, 0)); curve([(e[0] + k * .01, e[1], e[2] - .04), (e[0] + k * .05, e[1] + .22, e[2] - .18), (k * .20, y0 - .10, verh(y0) - .10), (k * .08, c0 - h * .66, zl - .04)], .0105, krn)
    vmeste(do, (x, y, z), (0, 0, a))
KX = 0.; red_ = mat('bunchuk', (158, 24, 28), .7, 0, .3, 90, .3)
def vsadnik(x, y, z, a, t=.3, peshij=0, s=.1, **k):   # дальний воин отряда из моделей карты
    L = _L[0]; L.HATS.extend(n for n in L.MAN['names'] if (n[:2] == 'v_' or n in ('lapc', 'lape')) and n not in L.HATS); O = L.walker(t, **k)[0] if peshij else L.rider(t, 1, **k); E = D.objects.new('vs', None); sc.collection.objects.link(E)
    for o in O:
        if o.parent is None: o.parent = E
    E.location, E.rotation_euler, E.scale = (x, y, z), (0, 0, a), (s, s, s)
def pohod2():
    """поход через горы: вечернее солнце на снежном перевале. Конь под узорной попоной и седлом в серебре, знамя на ветру, у огня медный котёл, вьюки и литавры; отряд уже тянется вверх к седловине"""
    global MEH, CAM, TGT, LN, FOC; MEH = .50; CAM, TGT, LN, FOC = (.62, -3.15, 1.30), (.60, 1.0, .99), 31, 4.4; q = random.Random(8); xc = lambda y: 1.05 + 1.7 * np.sin(np.clip(y - 4, 0, 40) * .145) * sm_(3, 10, y)
    SL = [(float(xc(v)) + (.20 if i % 2 else -.20) + q.gauss(0, .07), v) for i, v in enumerate(np.arange(-2.6, 9, .19))] + [(q.uniform(-1.5, 1.6), q.uniform(-.9, 2.2)) for _ in range(46)]
    def hf(x, y):
        e = np.abs(x - xc(y)); h = .05 * shum(x, y, 1.2, 1) * sm_(.5, 1.8, e) + .012 * shum(x, y, 4, 2) + np.clip(y - 2.2, 0, None) * .095 + .45 * sm_(1.5, 5.5, e) * sm_(2.2, 7, y) * 1.7 - 2.4 * sm_(27, 38, y) - .05 * sm_(.75, .45, e)
        if np.size(x) > 9:
            for a, b in SL: d = ((x - a) / .060) ** 2 + ((y - b) / .078) ** 2; h = h - .040 * np.exp(-d ** 2) + .010 * np.exp(-(np.sqrt(d) - 1.55) ** 2 * 5)
        return h
    def cf(x, y, z): e = np.abs(x - xc(y)) * (1 + .2 * shum(x, y, 1.5, 7)); k = (sm_(.80, .35, e) * (.28 + .22 * shum(x, y, 3.1, 4)))[..., None].clip(0, 1); k2 = (np.exp(-((x - .42) ** 2 + ((y - .62) * 1.2) ** 2) / .16) * .85)[..., None]; c = np.array((232, 236, 244)) * (1 - k) + np.array((150, 128, 112)) * k; return c * (1 - k2) + np.array((96, 76, 62)) * k2
    o = teren(hf, cf, far=75, n=620, bump=.22, rough=.62); h_ = lambda x, y: float(hf(np.array(x), np.array(y))); t = o.data.materials[0].node_tree
    for n in t.nodes:
        if n.type == 'MAP_RANGE': n.inputs['To Min'].default_value, n.inputs['To Max'].default_value = .94, 1.05
    K = [sneg_na(kamen_mat('skal%d' % i, *c), .26, .44, sc_=2.2) for i, c in enumerate((((158, 112, 84), (84, 58, 54)), ((134, 104, 92), (70, 56, 58)), ((172, 120, 82), (92, 62, 52))))]; K4 = sneg_na(kamen_mat('skalm', (168, 128, 98), (92, 70, 60), 3.5, .014), .52, .72, sc_=6.)
    for i, (x, y, a, b, c) in enumerate(((-4.6, 7.4, 1.9, 1.9, 2.3), (-6.4, 13.5, 2.4, 2.4, 3.0), (5.9, 7.2, 1.7, 1.7, 1.9), (7.8, 13, 2.2, 2.2, 2.6), (-5.4, 21., 2.4, 2.6, 2.6), (10.2, 21, 2.6, 2.6, 2.9), (-2.3, 3.9, .62, .55, .55), (2.9, 3.4, .55, .5, .45), (2.4, 1.3, .30, .26, .22), (3.6, 5.4, .6, .6, .6))): skala(x, y, h_(x, y) + c * .22, a, b, c, 31 + i, K[i % 3] if i < 6 else K4, 7 if i < 6 else 6, .05 if i < 6 else .03)
    kamni(160, hf, lambda x, y: not (-1.9 < x < 1.9 and -1.2 < y < 3.6), ((126, 108, 98), (104, 90, 86), (146, 122, 104)), (.02, .07), 16, .10)
    for m in D.materials:
        if m.name.startswith('kamen') and m.name[5:6].isdigit(): sneg_na(m, .45, .65)
    kust([(a, b, h_(a, b), k) for a, b, k in ((-2.6, 2.9, .62), (2.1, 2.7, .50), (2.8, 2.2, .62), (3.3, 4.4, .7), (-3.1, 5.2, .8), (1.9, .5, .34))], cols=((176, 92, 38), (150, 62, 30), (196, 128, 56)))   # осенний лист в снегу
    gora_sneg(64, 9.5, 12, (104, 76, 74), (186, 172, 200), .06, 150, .50, .66); gora_sneg(130, 27, 9, (112, 82, 84), (212, 168, 184), .14, 300, .46, .60, rough=.9, sg=2); gora_sneg(260, 62, 21, (124, 92, 102), (232, 172, 170), .24, 620, .46, .60, rough=.86, sg=3)
    # конь
    mx, my, ma, ms = -.62, 2.55, 1.12, .094; z0 = h_(mx, my); k_ = kon(mx, my, z0 - .03, ma, .3, 'stoit', 'kumral', ms, -4, -14); bpy.context.view_layer.update(); lea = kozha('kozhr', (164, 60, 34), (92, 26, 17)); krn = mat('nedouz', (172, 30, 30), .55, 0, .4, 90, .3)
    sbruya(k_, mx, my, z0 - .03, ma, ms, imat('chul', 'baku/gel1.png', .95, .5, 1.05), lea, silver, krn)
    znamya(-1.62, 2.75, h_(-1.62, 2.75) - .1, 2.72, 1.55, .92, imat('znam', 'baku/znamya.png', .42, .15, 1.15), 1)
    # отряд уходит к седловине
    for i, (y, dx, p, kw) in enumerate(((8.4, .55, 0, dict(face=1, coatc='#8a2420', acc='#d8b45a', hatc='#1c1512', gun=1)), (10.0, -.30, 0, dict(face=2, coatc='#1f4f74', acc='#c99a3a', hatc='#2a1f18', gun=1, hs=dict(grey=(.62, .60, .57)))), (12.4, .75, 0, dict(face=3, coatc='#2f5a3c', acc='#d8b45a', hatc='#1c1512', gun=1, hs=dict(mul=.6))), (14.8, -.35, 0, dict(face=4, coatc='#7a3a1c', acc='#c99a3a', hatc='#4a3826', burka=1)), (17.2, .6, 0, dict(face=5, coatc='#5a2460', acc='#d8b45a', hatc='#1c1512', gun=1)), (19.6, -.5, 0, dict(face=0, coatc='#8a2420', acc='#c99a3a', hatc='#241c16', gun=1, hs=dict(grey=(.7, .68, .64)))), (21.8, .5, 0, dict(face=1, coatc='#27466e', acc='#d8b45a', gun=1)), (23.6, -.5, 0, dict(face=2, coatc='#7a3a1c', acc='#d8b45a')), (25.2, .5, 0, dict(face=3, coatc='#2f5a3c', acc='#d8b45a')), (26.6, -.2, 0, dict(face=4, coatc='#8a2420', acc='#d8b45a')))):
        x = float(xc(y)) + dx; g = float(xc(y + .5) - xc(y - .5)); vsadnik(x, y, h_(x, y) - .04, math.pi - math.atan(g), (i * .37) % 1, p, **kw)
    for y, dx in ((14.8, -.35), (21.8, .5)): x = float(xc(y)) + dx + .25; z = h_(x, y); rod((x, y, z + 1.2), (x, y, z + 3.3), .022, wood); ob('fl', [(x, y, z + 3.25), (x, y, z + 2.55), (x + 1.0, y + .15, z + 2.75), (x + 1.05, y - .1, z + 3.05)], [(0, 1, 2, 3)], red_)
    # вьюки, литавры, котёл
    g1, g2 = [sneg_na(imat(n, 'baku/' + f, .95, .5, 1.05), .93, 1.12, sc_=9.) for n, f in (('hurj', 'gel1.png'), ('hurj2', 'gel2.png'))]; z = h_(-1.05, .7); pillow(-1.18, .62, z + .20, .74, .46, .42, g2, (.04, .03, .16)); pillow(-.60, .86, h_(-.6, .86) + .17, .56, .42, .36, g1, (0, -.06, -.30)); vyuk(-1.16, .66, z + .40, .62, .34, .24, .22, holst_mat('meshok', (196, 156, 104), 110, 130), .05, 3)
    med = mat('med', (206, 104, 56), .24, 1, .35, 46, .22); kz = mat('bychya', (226, 190, 138), .55, 0, .3, 16, .22, None, .1); nagara(-.66, .10, h_(-.66, .10) + .01, .185, .42, .12, kz, med, silver); nagara(-.24, .26, h_(-.24, .26) + .01, .145, .46, -.16, kz, med, silver); [(rod(a, b, .009, wood, .012), sph(*b, .020, lea, 1)) for a, b in (((-.52, -.10, .30), (-.74, .16, .225)),)]
    shx, shy = -1.05, .12; do = set(D.objects); st = mat('bulat', (150, 150, 156), .26, 1, .4, 60, .3); gd = mat('nasech', (222, 168, 74), .28, 1, .3, 40, .2)   # булатный щит с золотой насечкой у вьюка
    lathe([(0, .085), (.09, .078), (.18, .052), (.245, .012), (.262, 0), (.262, -.008), (.24, .0)], 0, 0, 0, st, 1, 96); [ring(0, 0, h, r, .0055, gd) for r, h in ((.258, .004), (.215, .034), (.105, .077))]; [sph(.155 * math.cos(a), .155 * math.sin(a), .066, .022, gd, .7) for a in [.785 * i + .4 for i in range(4)]]; [sph(.232 * math.cos(a), .232 * math.sin(a), .024, .0065, gd, 1) for a in [6.2832 * i / 36 for i in range(36)]]
    for i in range(16): a = 6.2832 * i / 16; f = lambda r, d: (r * math.cos(a + d), r * math.sin(a + d), .085 - .9 * r ** 2 * 1.20 + .003); curve([f(.112, 0), f(.150, .13), f(.185, 0), f(.208, .10)], .0034, gd)
    vmeste(do, (shx, shy, h_(shx, shy) + .245), (1.22, .10, .22))
    cx, cy = .42, .62; zc = h_(cx, cy); tr = [(cx + .36 * math.cos(a), cy + .34 * math.sin(a)) for a in (3.5, 5.7, 1.45)]; [brevno((a, b, h_(a, b) - .04), (cx + (cx - a) * .09, cy + (cy - b) * .09, zc + 1.02), .019, .015, 4 + i, .45) for i, (a, b) in enumerate(tr)]; kanat([(cx - .03, cy - .045, zc + .90), (cx + .03, cy - .045, zc + .92), (cx + .03, cy + .045, zc + .90), (cx - .03, cy + .045, zc + .92), (cx - .03, cy - .045, zc + .90)], .010, rope)
    [ring(cx, cy, zc + .88 - .032 * i, .019, .0048, iron, (math.pi / 2, 0, 1.57 * (i % 2)), .7) for i in range(9)]; lathe([(0, 0), (.09, .006), (.165, .05), (.205, .12), (.205, .18), (.175, .225), (.170, .245), (.198, .262), (.200, .270), (.165, .262), (.158, .23), (.190, .18), (.19, .12), (0, .10)], cx, cy, zc + .235, med, 1, 96); ring(cx, cy, zc + .235 + .115, .2065, .005, silver); ring(cx, cy, zc + .235 + .155, .2075, .005, silver); curve([(cx - .19, cy, zc + .49), (cx - .15, cy, zc + .57), (cx, cy, zc + .615), (cx + .15, cy, zc + .57), (cx + .19, cy, zc + .49)], .0095, iron)
    lathe([(0, 0), (.165, 0)], cx, cy, zc + .235 + .225, mat('plov', (226, 176, 84), .7, 0, 1., 60, .3), 1, 48); [skala(cx + .27 * math.cos(a), cy + .22 * math.sin(a), zc + .02, .062, .055, .048, 60 + i, K4, 4) for i, a in enumerate([k * .785 for k in range(8)])]; ochag(cx, cy, zc - .004, .17, 7, 46, 80., .28, .034); plamya_ob(cx - .07, cy - .02, zc + .03, .07, .05, .24, 80., 9.1, .40)
    lathe(JUG, .80, .28, h_(.80, .28) - .006, med, .56, 72)
    myagko(cx, cy - .18, zc + .20, 34, .08, (1, .46, .16)); myagko(-.10, -1.0, 1.25, 22, .4, (1, .62, .34))
    nebo(((0, (255, 184, 110)), (.07, (252, 166, 116)), (.14, (214, 142, 150)), (.20, (146, 130, 178)), (.32, (78, 108, 178)), (1, (48, 84, 150))), (255, 206, 168), .74, (.54, .74), .55); solnce((.86, .42, -.27), 7.4, (1, .60, .31), .012); return dict(exp=.42, f=7, ten=.80, verh=.04)
_LD = []
def chelovek(n, x, y, z, yaw, vverh=0., vbok=0., **pr):   # vverh, vbok — поворот головы в градусах; человек двора (лицо, волосы, посчитанная ткань из lyudi/dvor/cache) в картине события; pr — что сменить в одежде
    if not _LD: w = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_sirvan; sys.argv = w; _LD.append(lyudi_sirvan)
    S = _LD[0]; f = S.spec; g = lambda k: {**f(k), **pr}; S.LB.spec = S.court.spec = S.spec = g; m0 = set(D.materials); r, b, M, o = S.build(n); S.LB.spec = S.court.spec = S.spec = f; k = .1 * f(n).get('scale', 1); r.scale = (k, k, k); r.rotation_euler = (0, 0, yaw); r.location = (x, y, z - r['floor'] * k)
    hd = next(c for c in r.children if c.name.startswith(n + '_head')); p_ = Vector([float(c) for c in b.H('head')]); R_ = Matrix.Translation(p_) @ Matrix.Rotation(math.radians(vbok), 4, 'Z') @ Matrix.Rotation(math.radians(-vverh), 4, 'X') @ Matrix.Translation(-p_)
    for c in hd.children:   # голова поворачивается, шея сгибается, грудь и плечи на месте
        if c.name.startswith('body'):
            for v in c.data.vertices: v.co = v.co.lerp(R_ @ v.co, float(sm_(p_.z - .75, p_.z + .25, v.co.z)))
        else: c.matrix_basis = R_ @ c.matrix_basis
    for m in set(D.materials) - m0:   # человек здесь в десять раз меньше своей модели: и кожа, и нить тоже
        if m.use_nodes:
            for q in m.node_tree.nodes:
                if q.type == 'BUMP': q.inputs['Distance'].default_value *= .1
                if q.type == 'BSDF_PRINCIPLED': q.inputs['Subsurface Scale'].default_value *= .1
    return r
def reka(y0, y1, z, c=(16, 44, 58), sh=1.):   # вода в сумерках: зеркало неба в мелкой ряби
    m = D.materials.new('reka'); m.use_nodes = True; t = m.node_tree; N, L = t.nodes.new, t.links.new; t.nodes.remove(t.nodes['Principled BSDF']); g = N('ShaderNodeNewGeometry'); H_ = None
    for s, e in (((.9, 3.6, 1), .020), ((3.2, 11., 1), .006)):
        p = N('ShaderNodeMapping'); p.inputs['Scale'].default_value = s; L(g.outputs['Position'], p.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = 3; L(p.outputs[0], n.inputs['Vector']); b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .55 * sh; b.inputs['Distance'].default_value = e; L(n.outputs[0], b.inputs['Height'])
        if H_: L(H_.outputs[0], b.inputs['Normal'])
        H_ = b
    a = N('ShaderNodeBsdfGlossy'); a.inputs['Roughness'].default_value = .035; a.inputs[0].default_value = (.95, .93, .95, 1); d = N('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = lin(c); x = N('ShaderNodeMixShader'); x.inputs[0].default_value = .84; L(H_.outputs[0], a.inputs['Normal']); L(d.outputs[0], x.inputs[1]); L(a.outputs[0], x.inputs[2]); L(x.outputs[0], t.nodes['Material Output'].inputs[0]); return quad([(-60, y0, z), (70, y0, z), (70, y1, z), (-60, y1, z)], m)
def tkan_(F, nu, nv, m, uv=(1., 1.), th=.006):   # полотнище по точкам F(u, v)
    V = [F(i / nu, j / nv) for i in range(nu + 1) for j in range(nv + 1)]; N_ = nv + 1; o = ob('polotno', V, [(i * N_ + j, i * N_ + j + 1, i * N_ + N_ + j + 1, i * N_ + N_ + j) for i in range(nu) for j in range(nv)], m, [(i / nu * uv[0], 1 - j / nv * uv[1]) for i in range(nu + 1) for j in range(nv + 1)], True); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = th; return o
def sedlo(x, y, z, a, chul, kozh_, serebro, gold_, h=.30):   # седло снято с коня: лежит на козлах поверх узорного чепрака с кистями, стремена свисают
    do = set(D.objects); q = random.Random(4); dr = derevo('kozly', (140, 82, 42), (70, 36, 18))
    for s in (-1, 1):
        for e in (-1, 1): rod((s * .05, e * .24, h + .05), (s * .22, e * .30, -.02), .016, dr, .018)
    rod((0, -.34, h + .05), (0, .34, h + .05), .030, dr, .027)
    def prof(t, r, L_):   # дуга над перекладиной, дальше бок почти отвесно; t — длина от гребня
        k = r * 1.35; return (r * math.sin(t / r), h + .08 + r * math.cos(t / r) - r + .0) if t < k else (r * math.sin(1.35) + (t - k) * .26, h + .08 + r * math.cos(1.35) - r - (t - k) * .966)
    def list_(y0, y1, L_, r, m, up=lambda u: 0, th=.010, n=40, k=46):
        V = []; U = []
        for i in range(n + 1):
            for j in range(-k, k + 1): u = i / n; t = abs(j) / k * L_(u); p, c = prof(t, r, 0); w = .010 * (abs(j) / k) ** 2 * math.sin(i * .5 + (j > 0) * 2); V.append(((p + w) * (1 if j > 0 else -1), y0 + (y1 - y0) * u, c + up(u) * max(0, 1 - t / .17))); U.append((u, (j + k) / (2 * k)))
        M_ = 2 * k + 1; o = ob('sedlo', V, [(i * M_ + j, i * M_ + j + 1, i * M_ + M_ + j + 1, i * M_ + M_ + j) for i in range(n) for j in range(2 * k)], m, U, True); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = th; g.offset = 0; return [[V[i * M_] for i in range(n + 1)], [V[i * M_ + M_ - 1] for i in range(n + 1)], V[:M_], V[-M_:]]
    K = list_(-.40, .40, lambda u: .44, .15, chul); [curve(c[::2], .0065, gold_) for c in K]
    for c in K[:2]:
        for p, r_ in zip(c, c[1:]):
            for f in (0, .5): b = [p[i] * (1 - f) + r_[i] * f for i in range(3)]; rod(b, (b[0] + q.uniform(-.004, .004), b[1] + q.uniform(-.006, .006), b[2] - .045), .0038, velv if q.random() < .6 else gold_)
    S = list_(-.235, .235, lambda u: .15 + .17 * math.sqrt(max(0, 1 - (2 * u - 1) ** 2)), .170, kozh_, lambda u: .025 + .11 * max(0, (.24 - u) / .24) ** 1.4 + .075 * max(0, (u - .76) / .24) ** 1.4, .018); [curve(c[::2], .0065, serebro) for c in S]; c_ = S[2][len(S[2]) // 2]; sph(c_[0], c_[1] - .004, c_[2] + .022, .027, serebro, 1.1)
    for s in (-1, 1): p = prof(.30, .18, 0); polosa([(s * (p[0] + .01), -.02, p[1]), (s * (p[0] + .05), -.02, p[1] - .13)], (0, 1, 0), .026, .005, kozh_); ring(s * (p[0] + .055), -.02, p[1] - .185, .052, .0070, serebro, (math.pi / 2, 0, math.pi / 2)); box(s * (p[0] + .055) - .034, -.07, p[1] - .243, s * (p[0] + .055) + .034, .03, p[1] - .232, serebro, .003)
    vmeste(do, (x, y, z), (0, 0, a))
def palatka(x, y, z, r, h, m, seed=0):   # дальний шатёр лагеря: стенка и островерхий купол, вход светится
    n = 48; P = [(1., 0), (1.02, .30), (1.06, .42), (.78, .56), (.50, .72), (.24, .88), (.03, 1.)]; V = []; U = []
    for i, (q, b) in enumerate(P):
        for k in range(n + 1): a = 6.2832 * k / n + seed; V.append((x + q * r * math.cos(a) * (1 + .02 * math.cos(a * 12)), y + q * r * math.sin(a) * (1 + .02 * math.cos(a * 12)), z + b * h)); U.append((k / n * 3, b))
    ob('palatka', V, [(i * (n + 1) + k, i * (n + 1) + k + 1, (i + 1) * (n + 1) + k + 1, (i + 1) * (n + 1) + k) for i in range(len(P) - 1) for k in range(n)], m, U, True); sph(x, y, z + h * 1.02, r * .06, bra); ob('vhod', [(x - r * .24, y - r * 1.05, z + .02), (x + r * .24, y - r * 1.05, z + .02), (x + r * .10, y - r * 1.07, z + h * .36), (x - r * .10, y - r * 1.07, z + h * .36)], [(0, 1, 2, 3)], svet_mat('vhod', (255, 128, 44), .8))
def pohod3():
    """поход: лагерь у реки на закате. Узорный шатёр открыт, у огня двое, котёл над костром, седло на чепраке; кони пьют, река держит закатное небо, на том берегу шатры и костры войска"""
    global MEH, CAM, TGT, LN, FOC; MEH = .6; CAM, TGT, LN, FOC = (.62, -3.4, 1.45), (.60, 1.0, .92), 32, 4.6; q = random.Random(21); ZV = -.30
    ber = lambda x: 5.3 + .10 * x + .25 * np.sin(x * .55 + 1) + 2.6 * sm_(-.9, -1.7, x); dal = lambda x: 25 + 1.2 * np.sin(x * .3)
    def hf(x, y): return .03 * shum(x, y, 1.1, 1) * sm_(1.2, 3.5, np.abs(x + .6) + np.abs(y - 1.3) * .8) + .008 * shum(x, y, 5, 2) - .75 * sm_(ber(x) - 1.5, ber(x) + 1.6, y) + 1.15 * sm_(dal(x) - 1.2, dal(x) + 2.5, y) + .012 * np.clip(y - 29, 0, None) * sm_(0, 1, y - 29)
    def cf(x, y, z): g = np.clip(.5 + .5 * shum(x, y, .9, 3), 0, 1)[..., None]; c = np.array((84, 104, 42)) * g + np.array((138, 128, 56)) * (1 - g); k = (np.exp(-(((x + .2) / 1.7) ** 2 + ((y - 1.1) / 1.1) ** 2) ** 2) * .55)[..., None]; m = sm_(-.10, -.26, z)[..., None]; c = c * (1 - k) + np.array((150, 108, 66)) * k; return c * (1 - m) + np.array((112, 84, 58)) * m
    teren(hf, cf, far=80, bump=.8); h_ = lambda x, y: float(hf(np.array(x), np.array(y))); reka(3.6, 34, ZV)
    chist = lambda x, y: z_ok(x, y) and not (x < -.70 and 1.9 < y < 4.8) and not (-1.95 < x < .85 and .1 < y < 2.35); z_ok = lambda x, y: h_(x, y) > ZV + .04
    kusty(3600, hf, lambda x, y: chist(x, y) and y < 30, ((96, 122, 48), (142, 134, 62), (72, 98, 44)), (.45, 1.15), 9); kusty(2200, hf, lambda x, y: ZV - .10 < h_(x, y) < ZV + .10 and y < 9 and not (x < 1.9), ((104, 126, 54), (150, 132, 66)), (1.9, 3.4), 9, 8)   # камыш у воды
    kamni(260, hf, lambda x, y: chist(x, y) or (not z_ok(x, y) and y < 8.5), ((138, 120, 102), (112, 98, 90), (160, 138, 110)), (.02, .07), 10, .08)
    # шатёр: крыша провисает, подзор фестонами, стенка-канат в арках, занавес подобран к столбу
    kr = imat('shater', 'baku/shater.png', .85, .25, 1.05); qn = imat('qanat', 'baku/qanat.png', .85, .25, 1.05); dr = derevo('stolb', (168, 62, 34), (84, 28, 18)); gold_ = mat('zol_kist', (222, 166, 66), .42, .6, .3, 90, .2); brz = mat('bronza', (206, 142, 58), .26, 1, .5, 30, .35); bir = mat('shelk_b', (18, 108, 114), .55, 0, .3, 70, .25)
    XL, XR, Y0, Y1, ZE, ZK = -4.9, -.80, 2.35, 4.5, 2.04, 3.35; prov = lambda u: -.07 * abs(math.sin(math.pi * u * 2)) ** 1.2
    tkan_(lambda u, v: (XL + (XR + .10 - XL) * u, Y0 - .10 + (Y1 - 1.0 - Y0 + .1) * v, ZE + (ZK - ZE) * v ** .86 + prov(u) * (1 - v) ** 1.5 + .012 * math.sin(u * 60) * (1 - v)), 160, 40, kr, (4.1 / 1.7, .8))
    tkan_(lambda u, v: (XL + (XR - XL) * u, Y1 + .02 * math.sin(u * 40), 2.5 * (1 - v)), 160, 8, qn, (4.1 / 2.5, 1.)); tkan_(lambda u, v: (XR + .025 * math.sin(u * 22), Y0 + .05 + (Y1 - Y0 - .05) * u, (ZE + .06) * (1 - v)), 80, 8, qn, (2.1 / 2.5, 1.))
    ob('frnt', [(XR + .05, Y0 - .08, ZE), (XR + .05, Y1, ZE), (XR + .05, Y1 - 1.0, ZK)], [(0, 1, 2)], kr, [(0, 0), (1, 0), (.55, .8)])
    def podzor(P, D_, n):   # P(u) — линия края, фестоны с бахромой
        for s, m, L_, e in ((0, bir, .20, 0), (1, velv, .11, -.008)):
            F = lambda u, v: (lambda p: (p[0] + D_[0] * e, p[1] + D_[1] * abs(e) - .0, p[2] - v * L_ * (.55 + .45 * abs(math.sin(math.pi * u * n)) ** .6)))(P(u)); tkan_(F, n * 16, 6, m, (1, 1), .004); E = [F(i / (n * 16), 1) for i in range(n * 16 + 1)]; c = curve(E, .0065, gold_); c.data.splines[0].type = 'POLY'
            if s == 0:
                for a, b in zip(E, E[1:]): rod(a, (a[0], a[1], a[2] - .045), .0042, gold_, .003)
                [(rod(F(i / n, 1), (F(i / n, 1)[0], F(i / n, 1)[1], F(i / n, 1)[2] - .05), .005, gold_), sph(F(i / n, 1)[0], F(i / n, 1)[1], F(i / n, 1)[2] - .055, .017, red_, 1.2)) for i in range(n + 1)]
    podzor(lambda u: (XL + (XR + .10 - XL) * u, Y0 - .115, ZE + .01 + prov(u)), (0, -1), 20); podzor(lambda u: (XR + .115, Y0 - .10 + (Y1 - Y0 + .1) * u, ZE + .01), (1, 0), 10)
    for x in (XR + .03, -2.85):
        rod((x, Y0 - .04, -.05), (x, Y0 - .04, ZE + .02), .030, dr, .026); [ring(x, Y0 - .04, z, .034, .008, brz) for z in (.5, 1.0, 1.5, 1.72)]; lathe([(0, 0), (.030, .01), (.050, .05), (.034, .10), (.012, .14), (.020, .17), (0, .24)], x, Y0 - .04, ZE + .04, brz, 1, 32)
    def zanaves(u, v): z = 1.92 * (1 - v) + .02; w = .07 + .30 * abs(z - .95) ** 1.1 * (1 if z > .95 else .62); return (XR - .03 - w * u, Y0 + .02 + .045 * math.sin(u * 26 + 2 * v) * (.35 + min(1, w * 3)), z)
    tkan_(zanaves, 90, 50, mat('zanav', (150, 22, 34), .6, 0, .3, 70, .25), (1, 1), .004); ring(XR - .065, Y0 + .02, .95, .058, .014, gold_, (0, 0, 0))
    gz = imat('kovsh', 'carpet2.png', .95, .4, 1.); quad([(XL, Y0 - .02, .022), (XR - .05, Y0 - .02, .022), (XR - .05, Y1, .022), (XL, Y1, .022)], gz, ((0, 0), (0, 1), (1, 1), (1, 0))); pillow(-2.05, 4.05, .17, 1.5, .55, .30, velb); cyl(-1.45, 4.22, .44, .14, .55, och); cyl(-2.45, 4.22, .44, .14, .55, velv)
    fx, fy, fz = -1.75, 3.1, 1.62; lathe([(0, 0), (.05, .01), (.075, .05), (.08, .07), (.080, .21), (.06, .26), (.02, .31), (0, .33)], fx, fy, fz, svet_mat('fonar', (255, 190, 104), 3.2), 1, 32).visible_shadow = False; [ring(fx, fy, fz + b, r, .007, brz) for r, b in ((.078, .05), (.082, .135), (.082, .21), (.03, .30))]; [rod((fx + .083 * math.cos(a), fy + .083 * math.sin(a), fz + .05), (fx + .083 * math.cos(a), fy + .083 * math.sin(a), fz + .21), .005, brz) for a in [.785 * i for i in range(8)]]; rod((fx, fy, fz + .32), (fx, fy, 2.7), .004, brz); myagko(fx, fy - .02, fz + .1, 34, .08, (1, .62, .30))
    # у огня
    kover(-.93, 1.34, .012, 1.90, 1.42, imat('kv3', 'baku/gel1.png', .95, .5, 1.1), .05, seed=4)
    chelovek('general', -1.16, 1.55, .035, .42, 13, 6, trim='d8b45a', robe='a03026', look=(0, -20, 8.)); chelovek('bek', -.28, 1.86, .035, -.36, 13, -6, look=(0, -20, 8.), coat='2f6a48', robe='c4622a', hat=dict(k='papaq', h=1.15, c='4a3222', fl=.05, n=20000, z=.33))
    cx, cy = .34, .98; zc = h_(cx, cy); med = mat('med', (212, 108, 56), .22, 1, .35, 46, .22); K4 = kamen_mat('skalm', (172, 142, 112), (100, 82, 70), 3.5, .014); tr = [(cx + .36 * math.cos(a), cy + .34 * math.sin(a)) for a in (3.5, 5.7, 1.45)]; [brevno((a, b, h_(a, b) - .04), (cx + (cx - a) * .09, cy + (cy - b) * .09, zc + 1.02), .019, .015, 4 + i, .45) for i, (a, b) in enumerate(tr)]; kanat([(cx - .03, cy - .045, zc + .90), (cx + .03, cy - .045, zc + .92), (cx + .03, cy + .045, zc + .90), (cx - .03, cy + .045, zc + .92), (cx - .03, cy - .045, zc + .90)], .010, rope)
    [ring(cx, cy, zc + .88 - .032 * i, .019, .0048, iron, (math.pi / 2, 0, 1.57 * (i % 2)), .7) for i in range(9)]; lathe([(0, 0), (.09, .006), (.165, .05), (.205, .12), (.205, .18), (.175, .225), (.170, .245), (.198, .262), (.200, .270), (.165, .262), (.158, .23), (.190, .18), (.19, .12), (0, .10)], cx, cy, zc + .235, med, 1, 96); [ring(cx, cy, zc + .235 + b, .2065, .005, silver) for b in (.115, .155)]; curve([(cx - .19, cy, zc + .49), (cx - .15, cy, zc + .57), (cx, cy, zc + .615), (cx + .15, cy, zc + .57), (cx + .19, cy, zc + .49)], .0095, iron); lathe([(0, 0), (.165, 0)], cx, cy, zc + .235 + .225, mat('plov', (230, 180, 84), .7, 0, 1., 60, .3), 1, 48)
    [skala(cx + .28 * math.cos(a), cy + .23 * math.sin(a), zc + .02, .062, .055, .048, 60 + i, K4, 4) for i, a in enumerate([k * .785 for k in range(8)])]; ochag(cx, cy, zc - .004, .17, 7, 46, 90., .30, .034); plamya_ob(cx - .07, cy - .02, zc + .03, .07, .05, .26, 90., 9.1, .40); plamya_ob(cx + .09, cy + .03, zc + .03, .07, .05, .24, 90., 4.3, .38)
    tray(-.44, .92, .035, .25, med); lathe(JUG, -.50, 1.0, .055, silver, .42, 72); [lathe(BOWL, a, b, .055, m, .36, 48) for a, b, m in ((-.33, .88, cer), (-.46, .80, cer))]; lathe([(0, 0), (.085, .004), (.095, .014), (.06, .026), (0, .028)], -.58, .88, .055, mat('chorek', (214, 158, 88), .8, 0, .6, 24, .3), 1, 48)
    sedlo(-1.24, .62, h_(-1.24, .62), 1.42, imat('chul', 'baku/gel2.png', .95, .5, 1.1), kozha('kozhs', (172, 62, 34), (96, 28, 17)), silver, gold_, .20); lathe(JUG, .80, .62, h_(.80, .62) - .006, med, .62, 72); lathe([(0, 0), (.09, .006), (.155, .05), (.185, .12), (.18, .18), (.15, .215), (.17, .235), (.14, .23), (.13, .2), (.16, .12), (0, .05)], .93, 1.25, h_(.93, 1.25), med, .8, 72)
    ruzhyo(Vector((XR + .17, Y0 - .32, .09)), Vector((-.07, .20, 1)), Vector((-.3, -1, 0)), 1.12); ruzhyo(Vector((XR + .30, Y0 - .28, .09)), Vector((-.15, .18, 1)), Vector((.3, -1, 0)), 1.12)
    # кони у воды
    lea = kozha('kozhr', (164, 60, 34), (92, 26, 17)); krn = mat('nedouz', (172, 30, 30), .55, 0, .4, 90, .3); S_ = [(.50, 5.9, -1.75, 'stoit', 'boz'), (2.35, 7.0, 2.1, 'paset', 'qizil'), (4.3, 6.6, -2.3, 'paset', 'tund'), (1.3, 9.2, 1.9, 'paset', 'sari')]
    for x, y, a, p, m in S_:
        z = max(h_(x, y), ZV - .16); k_ = kon(x, y, z, a, .3 + x * .1, p, m, .094, -4, -20 if p == 'stoit' else 0)
        if p == 'stoit': bpy.context.view_layer.update(); sbruya(k_, x, y, z, a, .094, imat('chulk', 'baku/gel1.png', .95, .5, 1.1), lea, silver, krn)
    L = _L[0]; L.HATS.extend(n for n in L.MAN['names'] if (n[:2] == 'v_' or n in ('lapc', 'lape')) and n not in L.HATS); O, _ = L.stander(.2, 2, 'halter', coatc='#8a2420', acc='#d8b45a', hatc='#1c1512'); e = D.objects.new('kx', None); sc.collection.objects.link(e); [setattr(o, 'parent', e) for o in O if o.parent is None]; e.location = (-.84, 5.55, h_(-.84, 5.55)); e.rotation_euler = (0, 0, 1.15); e.scale = (.1, .1, .1)
    # тот берег
    pk = [imat('pal%d' % i, 'baku/' + f, .9, .2, v) for i, (f, v) in enumerate((('shater.png', 1.1), ('znamya.png', 1.1), ('qanat.png', 1.1)))]
    for i, (x, y, r, h) in enumerate(((-4.6, 31, 1.7, 3.0), (-1.7, 29.5, 1.5, 2.8), (1.3, 31.5, 1.9, 3.4), (4.9, 30, 1.5, 2.7), (8.4, 32, 1.8, 3.1), (-7.6, 33, 1.7, 3.0), (-.3, 36, 1.7, 3.1), (3.2, 37, 1.8, 3.2), (12, 31, 1.6, 2.8))): palatka(x, y, h_(x, y) - .05, r, h, pk[i % 3], i)
    for i, x in enumerate((-3.1, -.1, 3.1, 6.6, 10.2)): y = 28.3 + .5 * (i % 2); z = h_(x, y); [plamya_ob(x + a, y, z, .22, .18, e, 60., i * 3.1 + a, 1.1) for a, e in ((0, .9), (.2, .6))]; myagko(x, y - .3, z + .6, 130, .2, (1, .50, .18))
    for i in range(9): x = -4 + 1.35 * i + q.uniform(-.3, .3); y = 27.9 + q.uniform(0, 1.5); vsadnik(x, y, h_(x, y), q.uniform(0, 6.28), .1 * i, 1, face=i % 5, coatc=('#8a2420', '#27466e', '#2f5a3c', '#7a3a1c')[i % 4], acc='#d8b45a')
    gora(70, 4.2, 12, (60, 58, 62), (150, 92, 104), .45, 150, sg=3); gora(140, 11, 9, (74, 62, 88), (206, 116, 112), .62, 300, rough=.9, sg=3); gora(270, 29, 21, (96, 76, 110), (244, 158, 122), .75, 620, rough=.86, sg=4)
    myagko(cx - .02, cy - .10, zc + .30, 46, .09, (1, .50, .19)); myagko(-.2, -1.3, 1.6, 58, .5, (1, .66, .38)); myagko(-1.9, .2, 1.9, 18, .5, (1, .70, .46))
    nebo(((0, (255, 196, 96)), (.035, (255, 158, 74)), (.075, (246, 112, 84)), (.12, (196, 84, 118)), (.18, (112, 74, 142)), (.28, (54, 62, 128)), (1, (34, 48, 104))), (255, 142, 104), .95, (.48, .70), .75); solnce((-.66, -.70, -.235), 6.5, (1, .54, .27), .02); return dict(exp=.62, f=8, ten=.76, verh=.04)
