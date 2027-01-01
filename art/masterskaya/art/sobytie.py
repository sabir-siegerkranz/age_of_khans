"""Картины событий вещами. python3 sobytie.py monety 720 405 6 [.2]  -> ev_monety.png. Свет, стол и камера как у плова из hall.py."""
import sys, os
NAME = sys.argv[1]; sys.argv = [sys.argv[0], 'ev'] + (sys.argv[2:] or ['720', '405', '6']); H0 = os.path.dirname(os.path.abspath(__file__)) + '/'; exec(open(H0 + 'veshi.py').read()); HERE = H0
CAM, TGT, LN, FOC = (.50, -2.05, 1.22), (.40, .18, .06), 37, 2.35; WARM = ((-1.5, -1.2, 1.3), 16); COOL = 26; R = random.uniform
def stol(a='carpet1.png', b='carpet2.png'):   # ковёр на полу, подушки в глубине
    a, b = [q.replace('baku/carpet', 'baku/gel') for q in (a, b)]   # бута в рядах читалась как «666»: в картинах ковёр с ромбами и звёздами
    ta = imat('c1', a, .95, .18); tb = imat('c2', b, .95, .18); quad([(1.53, -1.9, -.002), (3.7, -1.9, -.002), (3.7, 4.4, -.002), (1.53, 4.4, -.002)], tb); quad([(-4, -3, -.01), (6, -3, -.01), (6, 7, -.01), (-4, 7, -.01)], mat('fl', (96, 62, 40), .7, 0, .2, 5, .2)); quad([(-2.1, -1.6, 0), (1.5, -1.6, 0), (1.5, 4.2, 0), (-2.1, 4.2, 0)], ta)
def monety(): # обрезанные монеты: весы врут, ножницы лежат на счётной книге
    stol('baku/carpet1.png', 'baku/carpet2.png'); pillow(-1.0, 2.4, .2, 1.5, .7, .5, velg); cyl(.8, 2.6, .2, .2, 1.4, och); tray(-.12, .28, .004, .72, bra); a, b = scales(-.20, .56, .026, .09, .92, .12)
    for i in range(7): coin(a[0] + R(-.05, .05), a[1] + R(-.05, .05), a[2] + .012 + .009 * (i // 2), .046, silver, [(R(0, 6.28), R(.62, .8)), (R(0, 6.28), .85)], (R(-.15, .15), R(-.15, .15), 0))
    for i in range(3): coin(b[0] + R(-.035, .035), b[1] + R(-.035, .035), b[2] + .012 + .01 * i, .048, silver, (), (R(-.1, .1), R(-.1, .1), 0))
    for i in range(26): q = random.gauss(0, 1); coin(-.36 + q * .10, .0 + random.gauss(0, .06), .03 + .009 * (i % 4), .058, silver, [(R(0, 6.28), R(.55, .8))] + ([(R(0, 6.28), R(.7, .85))] if i % 2 else []), (random.gauss(0, .16), random.gauss(0, .16), 0))
    for i in range(7): coin(.30, .16, .028 + i * .0095, .057, silver, (), (0, 0, R(0, 6)))
    coin(.22, .0, .028, .057, silver, (), (0, 0, 0)); shears(.16, -.50, .004, 2.85, 1.35, .5)
    for i in range(70): sliver(-.34 + random.gauss(0, .13), -.47 + random.gauss(0, .06), .006 + abs(random.gauss(0, .006)), .056, silver, R(0, 6.28))
    purse(.72, -.30, .002, wine_(), 1.25); [coin(.50 + R(-.06, .06), -.52 + R(-.06, .06), .004 + .008 * (i % 2), .047, silver, [(R(0, 6), .7)], (R(-.1, .1), R(-.1, .1), 0)) for i in range(6)]; openbook(-.86, -.32, .004, .32, 'tx_hesab.png', 1.15, velb); lamp(.42, .84, .004); lathe(JUG, -1.12, 1.0, .004, cop, 1.3, 56)
def wine_(): return mat('wine', (112, 26, 34), .9, 0, .4, 60, .25)
def sarancha():   # саранча: объеденные колосья, пустая мерка, ключ от амбара
    stol(); pillow(-1.0, 2.5, .2, 1.5, .7, .5, och); sack(-.62, .82, .002, 1.5, None, .72); sack(.10, 1.05, .002, 1.25, None, .9); lathe([(0, 0), (.15, 0), (.16, .01), (.17, .15), (.185, .155), (.185, .17), (.165, .17), (.155, .02), (0, .02)], .36, .42, .004, woodl, 1.15, 56)
    for i in range(60): a = random.gauss(3.6, .7); r = abs(random.gauss(0, .16)); g = sph(.18 + r * math.cos(a), .22 + r * math.sin(a), .012, .010, straw, 1.); g.scale = (.55, 1, .55); g.rotation_euler = (0, 0, R(0, 6))
    for i in range(34): ear((R(.02, .34), R(-.62, -.42), .012 + .014 * (i % 4)), 2.55 + random.gauss(0, .13), R(.02, .16), R(.55, .75), 1.35, R(.35, .95), straw if i % 4 else greenm)
    curve([(.03, -.44, .03), (.10, -.36, .10), (.17, -.40, .08), (.19, -.52, .02)], .008, rope)
    for k in range(26): locust(.16 - R(0, .75), -.50 + R(-.05, .34), R(.045, .085), (R(-.15, .15), R(-.3, .1), R(0, 6.28)), R(.75, 1.0))   # на снопе
    for k in range(34): locust(R(-1.15, .78), R(-.78, .75), .003, (R(-.05, .05), R(-.1, .02), R(0, 6.28)), R(.75, 1.0))   # по ковру
    for p in ((.30, .30, .20), (.46, .33, .20), (.24, .46, .20), (.38, .44, .03)): locust(*p, (0, R(-.2, .1), R(0, 6.28)), .9)
    for k in range(9): a = R(3.4, 6.0); locust(-.62 + .35 * math.cos(a), .82 + .35 * math.sin(a), .47 + R(-.01, .02), (0, R(-.2, .1), R(0, 6.28)), .9)
    for k in range(7): a = R(3.4, 6.0); locust(.10 + .29 * math.cos(a), 1.05 + .29 * math.sin(a), .50, (0, R(-.2, .1), R(0, 6.28)), .9)
    [ear((.66, -.70 + .05 * k, .016 + .02 * k), 2.92 + .10 * k, .03, .62, 1.9, .55) for k in range(2)]; locust(.36, -.60, .045, (0, -.10, 2.75), 1.75); locust(.12, -.70, .012, (0, -.08, .45), 1.5)   # две крупные спереди, на колосе
    key(.62, -.20, .002, .7, 1.35); sheet(-1.0, -.55, .004, .25, .5, .36, 'tx_mektub.png', .05); lamp(.58, .82, .004)
def xettat():   # каллиграф: строка Физули, калам, чернильница, нож, золото
    stol('baku/carpet2.png', 'baku/carpet1.png'); pillow(-1.0, 2.4, .2, 1.5, .7, .5, velb); cyl(.8, 2.6, .2, .2, 1.4, velv); box(-1.05, -.25, .004, .62, .85, .05, woodl, .012); sheet(-.24, .24, .054, .05, .98, .66, 'tx_fuzuli.png', .028); lathe([(0, 0), (.07, 0), (.085, .02), (.08, .09), (.05, .12), (.055, .135), (.045, .135), (.04, .10), (0, .09)], .44, .44, .054, cer, 1.25, 56); sph(.44, .44, .165, .046, mat('ink', (8, 6, 8), .08, 0, 0, 1, 0), .12)
    for (a, b, r) in (((.30, .02, .068), (.64, -.22, .075), .0135), ((.40, .36, .23), (.62, .62, .50), .0125), ((-.72, -.12, .064), (-.40, -.18, .064), .0125)): rod(a, b, r, mat('reed', (142, 86, 38), .5, 0, .3, 30, .3)); a, b = Vector(a), Vector(b); rod(a, a - (b - a).normalized() * .05, r * .95, bone, .001)
    o = box(-.30, -.055, 0, .30, .055, .075, imat('lk', 'baku/frieze.png', .2, .05), .03); o.location = (-.45, -.48, .004); o.rotation_euler = (0, 0, .18); [quad([(-.45 + math.cos(.18) * u - math.sin(.18) * v, -.48 + math.sin(.18) * u + math.cos(.18) * v, .081) for u, v in ((-.28, -.05), (.28, -.05), (.28, .05), (-.28, .05))], imat('lk2', 'baku/frieze.png', .18, .05), ((0, 0), (.62, 0), (.62, 1), (0, 1)))]
    gold_ = mat('leafg', (232, 182, 74), .22, 1, .6, 30, .1); [sheet(.62 + R(-.02, .02), -.46 + R(-.02, .02), .006 + i * .007, .3 + R(-.12, .12), .22, .22, '', .012, paper if i % 2 else gold_) for i in range(6)]; rod((.02, -.56, .016), (.26, -.48, .016), .012, bone); ob('nz', [(.26, -.492, .012), (.44, -.432, .012), (.42, -.415, .012), (.26, -.468, .012), (.26, -.48, .02), (.43, -.425, .014)], [(0, 1, 5, 4), (4, 5, 2, 3), (0, 3, 2, 1)], silver); lamp(.72, .82, .004); [openbook(-1.02, .98, .06 + .0, -.2, 'tx_hesab.png', .9, velv)]
def novruz():   # Новруз: семени с красной лентой, крашеные яйца, шекербура, свечи, зеркало
    stol(); pillow(-1.0, 2.4, .2, 1.5, .7, .5, velv); tray(-.16, .28, .004, .74, cop); lathe([(0, 0), (.14, 0), (.19, .03), (.21, .07), (.2, .075), (.17, .05), (0, .045)], -.18, .46, .026, cer, 1.05, 64)
    ribbon = mat('rib', (176, 22, 28), .45, 0, .2, 50, .15); ring(-.18, .46, .20, .150, .013, ribbon); [curve([(-.18 + k * .01, .30, .20), (-.18 + k * .06, .27, .235), (-.18 + k * .09, .28, .20), (-.18 + k * .02, .29, .195)], .009, ribbon) for k in (1, -1)]; [curve([(-.18, .30, .195), (-.18 + k * .03, .25, .13), (-.18 + k * .05, .235, .07)], .008, ribbon) for k in (1, -1)]
    g = [mat('gr%d' % i, c, .5, 0, .3, 20, .2, None, .25) for i, c in enumerate(((92, 146, 40), (116, 166, 54), (70, 120, 36)))]
    for i in range(420):
        r = .145 * math.sqrt(random.random()); a = R(0, 6.283); x, y = -.18 + r * math.cos(a), .46 + r * math.sin(a); h = R(.17, .25); k = r / .145 * .07; curve([(x, y, .07), (x + k * .3 * math.cos(a), y + k * .3 * math.sin(a), .07 + h * .6), (x + k * math.cos(a) + R(-.02, .02), y + k * math.sin(a) + R(-.02, .02), .07 + h)], .0034, g[i % 3], taper=lambda t: 1.2 - t, res=1)
    ec = [mat('eg%d' % i, c, .32, 0, .25, 30, .1) for i, c in enumerate(((168, 26, 28), (214, 140, 26), (40, 92, 120), (98, 128, 44), (134, 44, 80)))]
    for i, (x, y) in enumerate(((.26, .30), (.37, .24), (.30, .16), (.41, .36), (.20, .19), (.36, .10))): o = sph(x, y, .072, .043, ec[i % 5], 1.); o.scale = (1, 1.28, 1); o.rotation_euler = (R(-.2, .2), 0, R(0, 6))
    dough = mat('dough', (206, 156, 88), .8, 0, .3, 40, .25)
    for i in range(9):   # шекербура: полумесяц с витым краем
        x, y = -.60 + (i % 3) * .150 + (i // 3) * .05, .00 + (i // 3) * .130; z = .034; a0 = .3 + R(-.15, .15); T = lambda u, v, h: (x + u * math.cos(a0) - v * math.sin(a0), y + u * math.sin(a0) + v * math.cos(a0), z + h); n, m = 20, 8; v = []
        for a in range(n + 1):
            for b in range(m + 1): t = math.pi * a / n; q = b / m; rr = .082 * q; v.append(T(rr * math.cos(t), rr * math.sin(t) - .02, .046 * math.sqrt(max(0, 1 - q * q)) * math.sin(t) ** .4))
        ob('sk', v, [(a * (m + 1) + b, a * (m + 1) + b + 1, (a + 1) * (m + 1) + b + 1, (a + 1) * (m + 1) + b) for a in range(n) for b in range(m)], dough, None, True); [sph(*T(.082 * math.cos(math.pi * q / 15), .082 * math.sin(math.pi * q / 15) - .02, .006), .0105, dough, .8) for q in range(16)]; [rod(T(u, .002, .046), T(u + .014, .034, .036), .0028, dough) for u in (-.03, -.015, 0, .015)]
    for x, y, h in ((-.66, .40, .26), (-.55, .52, .20), (.12, .70, .23), (.10, -.08, .15)): candle(x, y, .026, h, .02, 5)
    lathe([(0, 0), (.09, 0), (.1, .02), (.04, .05), (.03, .13), (0, .14)], .60, .74, .004, bra, 1, 48); mir = mat('mir', (225, 225, 220), .02, 1, 0, 1, 0); wl = ob('stena', [(-5, -4, -.5), (5, -4, -.5), (5, -4, 4), (-5, -4, 4)], [(0, 1, 2, 3)], mat('stena', (150, 96, 54), .9, 0, 0, 1, 0, ((190, 104, 44), .22))); wl.visible_camera = wl.visible_diffuse = wl.visible_shadow = False; bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=.19, depth=.012, location=(.60, .74, .33), rotation=(1.42, 0, .35)); bpy.context.object.data.materials.append(mir); ring(.60, .74, .33, .195, .02, bra, (1.42, 0, .35))
    for i in range(46): sph(.52 + random.gauss(0, .07), -.40 + random.gauss(0, .05), .014 + .012 * (i % 2), .014, mat('nut', (124, 78, 40), .6, 0, .4, 40, .4), .85)
    sheet(-.62, -.50, .004, .2, .5, .36, '', .01, imat('rm', 'baku/frieze.png', .9, .1))
def hekim():   # лекарь: ступка, склянки, травы, книга, весы
    stol('baku/carpet2.png', 'baku/carpet1.png'); pillow(-1.0, 2.4, .2, 1.5, .7, .5, velb); openbook(-.52, .12, .004, .12, 'tx_hekim.png', 1.5, wine_())
    lathe([(0, 0), (.12, 0), (.125, .02), (.08, .05), (.09, .07), (.135, .22), (.155, .235), (.155, .25), (.13, .245), (.08, .10), (0, .08)], .18, .28, .004, bra, 1.2, 64); rod((.20, .30, .14), (.36, .40, .46), .022, bra, .017); sph(.363, .402, .465, .030, bra)
    glass = [D.materials.new('gl%d' % i) for i in range(3)]
    for q, c in zip(glass, ((.55, .8, .62, 1), (.9, .62, .28, 1), (.45, .66, .85, 1))): q.use_nodes = True; b = q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = c; b.inputs['Transmission Weight'].default_value = .92; b.inputs['Roughness'].default_value = .04; b.inputs['IOR'].default_value = 1.45
    liq = [mat('lq%d' % i, c, .15, 0, 0, 1, 0) for i, c in enumerate(((120, 20, 24), (186, 120, 24), (40, 84, 60)))]
    for i, (x, y, k) in enumerate(((-.10, .72, 1.1), (.10, .80, .9), (-.30, .80, .95), (.50, .06, .75))): lathe([(0, 0), (.07, 0), (.088, .03), (.088, .10), (.05, .16), (.026, .19), (.026, .25), (.04, .262), (.036, .262), (.022, .25), (.022, .19), (.046, .155), (.083, .10), (.083, .03), (0, .008)], x, y, .004, glass[i % 3], k, 48); lathe([(0, .01), (.078, .012), (.081, .03), (.081, .08), (0, .08)], x, y, .004, liq[i % 3], k, 40); rod((x, y, .004 + .235 * k), (x, y, .004 + .30 * k), .021 * k, woodl, .026 * k)
    for i in range(30): a = 2.7 + random.gauss(0, .11); P0 = (.42 + R(-.05, .05), -.42 + R(-.05, .05), .012 + .008 * (i % 4)); L = R(.4, .55); d = (math.cos(a), math.sin(a)); curve([P0, (P0[0] + d[0] * L * .5, P0[1] + d[1] * L * .5, P0[2] + .02), (P0[0] + d[0] * L, P0[1] + d[1] * L, P0[2] + .01)], .0036, greenm); [(lambda o: (setattr(o, 'scale', (1.7, .7, .22)), setattr(o, 'rotation_euler', (R(-.5, .5), R(-.4, .4), a + R(-1, 1)))))(sph(P0[0] + d[0] * L * t + R(-.014, .014), P0[1] + d[1] * L * t + R(-.014, .014), P0[2] + .018, .013, greenm if j % 3 else mat('fw', (150, 96, 140), .7, 0, .2, 30, .1), 1)) for j, t in enumerate((.45, .55, .64, .73, .82, .9, .97))]
    curve([(.33, -.44, .035), (.36, -.37, .055), (.40, -.36, .03), (.38, -.47, .02)], .008, rope)
    for x, y, m in ((.60, -.16, och), (.68, .02, mat('spr', (150, 50, 24), .95, 0, .3, 80, .3))): lathe([(0, 0), (.05, 0), (.085, .035), (.09, .05), (.083, .05), (.05, .015), (0, .01)], x, y, .004, cer, 1, 48); lathe([(0, .068), (.03, .056), (.06, .038), (.078, .03)], x, y, .004, m, 1, 32)
    lamp(.44, .80, .004)
def ulduz():   # звездочёт: астролябия, гороскоп, песочные часы, лампа
    stol('baku/carpet1.png', 'baku/carpet2.png'); pillow(-1.0, 2.4, .2, 1.5, .7, .5, och); sheet(-.42, -.10, .006, .10, .98, .92, 'tx_ulduz.png', .035); sheet(-.86, .50, .004, .35, .5, .37, 'tx_mektub.png', .05)
    cx, cy = .17, .02; B0 = set(sc.objects); o = []; rot = .35; pl = mat('pl', (206, 168, 92), .42, .35, .1, 50, .1); box_ = lathe([(0, 0), (.235, 0), (.24, .008), (.24, .032), (.215, .034), (.212, .02), (0, .02)], cx, cy, .05, pl, 1, 96); o.append(box_); [ring(cx + .04 - k * .012, cy - .03 + k * .028, .0705, .035 + k * .024, .0014, iron) for k in range(5)]; [rod((cx, cy, .0705), (cx + .205 * math.cos(k * math.pi / 6), cy + .205 * math.sin(k * math.pi / 6), .0705), .0012, iron) for k in range(12)]
    for r, w in ((.135, .006), (.085, .005)): ring(cx, cy, .076, r, w, bra)
    ring(cx + .035, cy + .03, .077, .115, .006, bra)
    for i in range(72): a = i * math.pi / 36; r1 = .216; r2 = .226 if i % 6 else .234; rod((cx + r1 * math.cos(a), cy + r1 * math.sin(a), .0850), (cx + r2 * math.cos(a), cy + r2 * math.sin(a), .0850), .0012, iron)
    for i in range(8): a = i * .785; r = .20 if i % 2 else .165; curve([(cx + .115 * math.cos(a) * .9, cy + .115 * math.sin(a) * .9, .077), (cx + (r - .03) * math.cos(a + .12), cy + (r - .03) * math.sin(a + .12), .08), (cx + r * math.cos(a + .05), cy + r * math.sin(a + .05), .077)], .0055, bra, taper=lambda t: 1.2 - t)
    rod((cx - .20 * math.cos(rot), cy - .20 * math.sin(rot), .088), (cx + .20 * math.cos(rot), cy + .20 * math.sin(rot), .088), .008, silver); sph(cx, cy, .092, .018, bra, .6); [box(cx + k * .15 * math.cos(rot) - .012, cy + k * .15 * math.sin(rot) - .004, .088, cx + k * .15 * math.cos(rot) + .012, cy + k * .15 * math.sin(rot) + .004, .125, silver, .001) for k in (1, -1)]
    ring(cx + .255 * math.cos(1.2), cy + .255 * math.sin(1.2), .066, .026, .007, bra); ring(cx + .315 * math.cos(1.2), cy + .315 * math.sin(1.2), .06, .038, .006, bra); E = D.objects.new('ast', None); sc.collection.objects.link(E)
    for q in set(sc.objects) - B0 - {E}: q.parent = E
    E.scale = (1.12,) * 3; E.rotation_euler = (.92, 0, .06); E.location = (cx - 0, cy, 0); bpy.context.view_layer.update(); w0 = E.matrix_world @ Vector((cx, cy, .06)); E.location = E.location + Vector((cx, cy, .245)) - w0; pillow(cx + .02, cy + .27, .10, .46, .28, .24, velv, (0, 0, .06))
    gl = D.materials.new('g'); gl.use_nodes = True; b = gl.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value = .95; b.inputs['Roughness'].default_value = .02; b.inputs['Base Color'].default_value = (.92, .97, .95, 1); hx, hy = -.30, .74
    lathe([(.0, .02), (.07, .022), (.088, .07), (.07, .14), (.02, .185), (.009, .2), (.02, .215), (.07, .26), (.088, .33), (.07, .378), (0, .38)], hx, hy, .02, gl, 1.1, 56); [rod((hx, hy, z - .013), (hx, hy, z + .013), .115, woodl) for z in (.004, .435)]; [rod((hx + .1 * math.cos(a), hy + .1 * math.sin(a), .02), (hx + .1 * math.cos(a), hy + .1 * math.sin(a), .44), .009, bra) for a in (.3, 1.87, 3.44, 5.01)]; lathe([(0, .028), (.066, .03), (.074, .05), (.04, .075), (0, .095)], hx, hy, .02, och, 1.1, 40); lathe([(.006, .215), (.05, .25), (.066, .275), (0, .27)], hx, hy, .02, och, 1.1, 40)
    rod((-.02, -.52, .016), (.38, -.42, .016), .011, mat('reed', (142, 86, 38), .5, 0, .3, 30, .3)); lamp(.50, .72, .004)
def ashiq():   # состязание ашугов: два саза, гавал, чаша, свеча
    stol(); pillow(-1.0, 2.4, .2, 1.5, .7, .5, velg); cyl(.8, 2.6, .2, .2, 1.4, velv); belly = mat('belly', (196, 138, 70), .32, 0, .25, 9, .1); rib = [mat('rb%d' % i, c, .28, 0, .3, 14, .1) for i, c in enumerate(((112, 54, 26), (150, 84, 40)))]; dark = mat('drk', (30, 16, 10), .35, 0, .1, 20, .1)
    def saz(x, y, z, a, s, tilt=0):
        E = D.objects.new('saz', None); sc.collection.objects.link(E); n = 40; prof = [(-.24, 0), (-.225, .055), (-.18, .105), (-.11, .135), (-.03, .135), (.05, .108), (.12, .07), (.18, .04), (.22, .024)]
        def W(u):
            for (a0, w0), (a1, w1) in zip(prof, prof[1:]):
                if u <= a1: t = (u - a0) / (a1 - a0); return w0 + (w1 - w0) * t
            return prof[-1][1]
        U = [-.24 + .46 * (1 - math.cos(math.pi * i / n)) / 2 for i in range(n + 1)]; Ws = [sum(W(max(-.24, min(.22, u + d))) for d in (-.012, 0, .012)) / 3 for u in U]; Ws[0] = 0; O = []; v = [(u, w * q, .10 + .006 * (1 - q * q)) for u, w in zip(U, Ws) for q in (-1, -.5, 0, .5, 1)]; O.append(ob('b', v, [(5 * i + j, 5 * i + 5 + j, 5 * i + 6 + j, 5 * i + 1 + j) for i in range(n) for j in range(4)], belly, None, True))
        for k in range(9): t0, t1 = math.pi * k / 9, math.pi * (k + 1) / 9; v = [(u, w * math.cos(t), .10 - w * .85 * math.sin(t)) for u, w in zip(U, Ws) for t in (t0, (t0 + t1) / 2, t1)]; O.append(ob('r', v, [(3 * i + j, 3 * i + 1 + j, 3 * i + 4 + j, 3 * i + 3 + j) for i in range(n) for j in range(2)], rib[k % 2], None, True))
        O.append(box(.20, -.017, .078, .86, .017, .108, woodl, .008)); O.append(box(.86, -.022, .072, 1.02, .022, .104, dark, .008)); O.append(box(-.155, -.045, .104, -.143, .045, .124, dark, .002))
        O += [ring(.26 + .038 * i * (1 - i * .012), 0, .095, .0185, .0016, bone, (0, math.pi / 2, 0)) for i in range(16)]; O += [rod((-.235, y0 * .6, .10), (-.149, y0, .125), .0009, silver) for y0 in (-.02, -.012, 0, .008, .02)]; O += [rod((-.149, y0, .125), (.90, y0 * .5, .112), .0009, silver) for y0 in (-.02, -.012, 0, .008, .02)]
        for i in range(6): k = 1 if i % 2 else -1; O.append(rod((.885 + i * .022, 0, .09), (.885 + i * .022, k * .06, .094), .0045, woodl, .006)); O.append(sph(.885 + i * .022, k * .064, .094, .0105, bone, .8))
        O += [sph(-.02 + .022 * math.cos(b), .022 * math.sin(b), .1062, .0045, dark, .2) for b in [j * 1.047 for j in range(6)]]
        for q in O: q.parent = E
        E.location = (x, y, z); E.rotation_euler = (tilt, 0, a); E.scale = (s,) * 3
    saz(-.42, .06, .012, .38, 1.12, .10); saz(.30, -.12, .012, 2.62, 1.0, -.12)
    gx, gy = -.02, .86; ring(gx, gy, .30, .27, .022, woodl, (1.25, 0, .2)); bpy.ops.mesh.primitive_cylinder_add(vertices=72, radius=.268, depth=.006, location=(gx, gy - .016, .30), rotation=(1.25, 0, .2)); bpy.context.object.data.materials.append(mat('skin_', (176, 134, 84), .7, 0, .25, 6, .1)); pillow(gx, gy + .28, .1, .5, .3, .3, velb)
    lathe([(0, 0), (.05, 0), (.085, .035), (.09, .05), (.083, .05), (.05, .015), (0, .01)], .42, .30, .004, cer, 1.3, 48); lathe([(0, .042), (.078, .042)], .42, .30, .004, mat('serbet', (150, 24, 34), .08, 0, 0, 1, 0), 1.3, 40); purse(-.50, -.44, .003, wine_(), .95); [coin(-.30 + R(-.07, .07), -.46 + R(-.05, .05), .005 + .008 * (i % 2), .045, silver, (), (R(-.1, .1), R(-.1, .1), 0)) for i in range(9)]; lamp(.58, .98, .004)
def multan():   # купцы из Мультана: кубы индиго, пряности горками, рупии, штуки ткани, счётная книга
    stol(); indigo = mat('indigo', (22, 32, 96), .85, 0, .45, 30, .35); chintz = imat('chz', 'baku/panel.png', .9, .15)
    for i, (y, z, m) in enumerate(((1.30, .16, velb), (1.34, .44, wine_()), (1.30, .70, och))):
        o = cyl(-.62 + i * .06, y, z, .15, 1.15 - i * .12, m); o.rotation_euler = (0, math.pi / 2, .1 - i * .08); e = lathe([(0, 0), (.03, .004), (.05, 0), (.075, .004), (.1, 0), (.125, .004), (.15, 0)], 0, 0, 0, m, 1, 48)
        d = (1.15 - i * .12) / 2; e.location = (-.62 + i * .06 + d * math.cos(.1 - i * .08), y + d * math.sin(.1 - i * .08), z); e.rotation_euler = (0, math.pi / 2, .1 - i * .08)
    tray(-.22, .30, .004, .66, cop)
    for i, (x, y, z, a) in enumerate(((-.62, .02, .004, .2), (-.48, -.06, .004, .5), (-.60, .00, .115, .8), (-.40, .10, .03, -.2), (-.74, .13, .004, 1.0))): o = box(-.062, -.062, 0, .062, .062, .108, indigo, .014); o.location = (x, y - .28, z); o.rotation_euler = (R(-.05, .05), R(-.05, .05), a)
    for i in range(90): sph(-.52 + random.gauss(0, .13), -.40 + random.gauss(0, .06), .007, R(.004, .012), indigo, .8)
    sp = [mat('s%d' % i, c, .95, 0, .35, 60, .35) for i, c in enumerate(((206, 140, 24), (150, 42, 20), (92, 58, 34), (34, 26, 24)))]
    for i, (x, y) in enumerate(((-.42, .44), (-.10, .56), (.18, .42), (.02, .16))):
        lathe([(0, 0), (.07, 0), (.125, .045), (.135, .07), (.126, .07), (.08, .02), (0, .012)], x, y, .026, cer if i % 2 else bra, 1, 56); lathe([(0, .185), (.012, .175), (.05, .125), (.10, .078), (.124, .062)], x, y, .026, sp[i], 1, 48)
        for k in range(26 if i != 2 else 0): a, r = R(0, 6.28), R(.09, .13); sph(x + r * math.cos(a), y + r * math.sin(a), .10, R(.004, .008), sp[i], .9)
    for i in range(9): a = 2.5 + random.gauss(0, .2); x, y = .30 + R(-.05, .05), .10 + R(-.05, .05); rod((x, y, .012 + .012 * (i % 3)), (x + .24 * math.cos(a), y + .24 * math.sin(a), .014 + .012 * (i % 3)), .0125, mat('cin', (132, 70, 34), .8, 0, .4, 40, .4))
    for i in range(24): coin(.26 + random.gauss(0, .055), -.36 + random.gauss(0, .045), .005 + .0095 * (i % 4), .05, silver, (), (random.gauss(0, .13), random.gauss(0, .13), 0))
    for i in range(9): coin(.46, -.20, .005 + i * .009, .05, silver)
    purse(.56, -.42, .003, mat('pg_', (150, 96, 26), .9, 0, .4, 60, .25), 1.1); openbook(-.14, -.50, .004, -.12, 'tx_hesab.png', .95, velv); lamp(.52, .78, .004)
def kehriz():   # кяхриз: кирка, верёвка от ворота, лампа, глиняные кольца, кувшин и чаша с водой, земля на полу
    quad([(-4, -3, 0), (6, -3, 0), (6, 7, 0), (-4, 7, 0)], mat('earth', (122, 84, 52), .98, 0, .45, 2.2, .7)); water = mat('water', (30, 62, 66), .02, 0, 0, 1, 0)
    for i in range(420): x, y = R(-1.8, 2.8), R(-1.4, 3.4); x += 9 * (abs(x + .10) < .38 and abs(y + .54) < .19); r = abs(random.gauss(0, .013)) + .005; o = sph(x, y, r * .2, r, mat('st%d' % (i % 3), ((132, 104, 74), (104, 80, 58), (150, 126, 96))[i % 3], .95, 0, .4, 20, .4), .7); o.scale = (1.2, R(.55, .9), R(.45, .7)); o.rotation_euler = (R(-.3, .3), R(-.3, .3), R(0, 6))
    for x, y, z, rx, a in ((-.86, 1.02, .0, 0, 0), (-.80, 1.05, .30, 0, .4), (.02, 1.22, .0, 0, 0)):   # глиняные кольца, которыми крепят ход
        o = lathe([(.30, 0), (.345, 0), (.355, .03), (.345, .06), (.345, .24), (.355, .27), (.345, .295), (.30, .295), (.296, .15), (.30, 0)], x, y, z, clay, 1, 72)
    bpy.ops.object.select_all(action='DESELECT'); hd = [(-.62, -.36, .035), (.34, .10, .060)]; rod(hd[0], hd[1], .024, woodl, .021); hx, hy, hz = .30, .08, .062   # кирка
    n = Vector((-.46, .96, 0)).normalized(); q = [(Vector((hx, hy, hz)) + n * t + Vector((.03, .01, 0)) * (-(t / .3) ** 2)) for t in (-.34, -.2, -.07, .07, .2, .32)]; curve([(v.x, v.y, v.z + .0) for v in q], .034, iron, taper=lambda t: max(.12, 1 - (abs(t - .5) * 2) ** 2.2)); sph(hx, hy, hz, .05, iron, .8)
    for k in range(5):   # бухта верёвки
        ring(-.40 + R(-.015, .015), .42 + R(-.015, .015), .022 + k * .036, .23 - .008 * k, .020, rope)
    curve([(-.20, .36, .16), (-.08, .28, .12), (.02, .32, .03), (.14, .46, .022), (.10, .62, .022), (.24, .74, .022)], .020, rope); lathe([(0, 0), (.10, 0), (.135, .02), (.15, .24), (.155, .25), (.142, .25), (.125, .03), (0, .02)], -.40, .42, .02, mat('kova', (92, 56, 34), .85, 0, .4, 24, .4), 1.05, 56); ring(-.40, .42, .285, .158, .008, iron)
    curve([(-.55, .42, .285), (-.50, .42, .42), (-.40, .42, .47), (-.30, .42, .42), (-.25, .42, .285)], .009, iron)
    lathe(JUG, .56, .42, .0, clay, .80, 64); lathe([(0, 0), (.06, 0), (.12, .035), (.145, .085), (.137, .085), (.11, .04), (0, .02)], .66, -.36, .002, cer, 1.05, 64); lathe([(0, .072), (.132, .072)], .66, -.36, .002, water, 1.05, 56)
    pud = []; n = 60
    for i in range(n): a = i * 2 * math.pi / n; r = .20 + .025 * math.sin(3 * a + 1) + .012 * math.sin(7 * a); pud.append((-.10 + r * 1.5 * math.cos(a), -.54 + r * .62 * math.sin(a), .006))
    ob('pud', pud + [(-.10, -.54, .006)], [(i, (i + 1) % n, n) for i in range(n)], mat('luzha', (24, 40, 42), .22, 0, .05, 6, .2), None, True); ring_ = [(p[0], p[1], .001) for p in pud]; curve(ring_, .010, mat('mud', (66, 44, 28), .5, 0, .3, 10, .3), True); lamp(.30, .84, .0)
exec(open(H0 + 'sceny2.py').read()); exec(open(H0 + 'sceny3.py').read()); exec(open(H0 + 'sceny4.py').read()); exec(open(H0 + 'sceny5.py').read()); exec(open(H0 + 'sceny6.py').read()); exec(open(H0 + 'sceny7.py').read()); exec(open(H0 + 'sceny8.py').read()); exec(open(H0 + 'sceny9.py').read()); exec(open(H0 + 'sceny10.py').read()); exec(open(H0 + 'sceny11.py').read())
if NAME == 'kover': WARM = (WARM[0], WARM[1] * .16); COOL = 9
TGT = dict(monety=(.40, .20, .13)).get(NAME, TGT)
globals()[NAME]()
wd = D.worlds.new('w'); sc.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs[0].default_value = (.05, .07, .12, 1); wd.node_tree.nodes['Background'].inputs[1].default_value = .25
def area(loc, d, e, s, c, g=True): l = D.lights.new('a', 'AREA'); l.energy = e; l.size = s; l.color = c; o = D.objects.new('a', l); sc.collection.objects.link(o); o.location = loc; o.visible_glossy = g; o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler()
area(WARM[0], (1.6, 1.5, -1.2), WARM[1], .8, (.62, .78, 1) if NAME == 'zelzele' else (1, .66, .36)); area((-.3, 1.9, 1.5), (.1, -1.7, -1.5), dict(kover=1.5, zelzele=5).get(NAME, 14), 1.1, (.60, .74, 1) if NAME == 'zelzele' else (1, .74, .46), NAME != 'kehriz'); area((2.4, 2.6, 1.9), (-2.2, -2.4, -1.8), COOL, 1.3, (.5, .65, 1))
c = D.cameras.new('c'); c.lens = LN; o = D.objects.new('c', c); sc.collection.objects.link(o); o.location = CAM; o.rotation_euler = (Vector(TGT) - Vector(CAM)).to_track_quat('-Z', 'Y').to_euler(); sc.camera = o; c.dof.use_dof = True; c.dof.focus_distance = FOC; c.dof.aperture_fstop = 3.2
sc.render.engine = 'CYCLES'; sc.cycles.samples = SM; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 7; sc.cycles.sample_clamp_indirect = 6; sc.render.resolution_x = W; sc.render.resolution_y = H; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = float(sys.argv[5]) if len(sys.argv) > 5 else .2; ITOG = H0 + 'ev_' + NAME + '.png'; PR = [int(k) for k in sys.argv[6].split('/')] if len(sys.argv) > 6 else [1, 1]   # проход k/n: чистовая короткими заходами, последний сводит
sc.cycles.seed = PR[0] * 977; prh = lambda k: ITOG if PR[1] == 1 else ITOG[:-4] + f'_p{k}.png'; sc.render.filepath = prh(PR[0]); bpy.ops.render.render(write_still=True)
if PR[0] < PR[1]: print('ПРОХОД', NAME, sys.argv[6]); sys.exit()
import numpy as np; from PIL import Image
im = np.mean([np.asarray(Image.open(prh(k)).convert('RGB')).astype(float) for k in range(1, PR[1] + 1)], axis=0); sc.render.filepath = ITOG; [os.remove(prh(k)) for k in range(1, PR[1] + 1) if PR[1] > 1]; xx = np.linspace(0, 1, im.shape[1])[None, :, None]; yy = np.linspace(0, 1, im.shape[0])[:, None, None]; st = lambda a, b, t: (lambda k: k * k * (3 - 2 * k))(np.clip((t - a) / (b - a), 0, 1)); L0 = im.min(axis=2, keepdims=True); m =  (1 - .80 * st(.46, .80, xx)) * (1 - .30 * st(.10, 0, xx)) * (1 - .30 * st(.82, 1, yy)) * (1 - .35 * st(.16, 0, yy)); m = m + (1 - m) * st(225, 250, L0); im *= m * (1 - np.array([0, .07, .30]) * st(225, 250, L0)); Image.fromarray(im.clip(0, 255).astype('uint8')).save(sc.render.filepath); print('ГОТОВО', NAME)
