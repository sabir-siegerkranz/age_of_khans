"""Общие вещи для картин событий: одна функция — один предмет, начало координат там, где он стоит. Подключается из sobytie.py поверх помощников hall.py."""
import os, math, random
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
_h = open(HERE + 'hall.py').read(); exec(compile(_h[_h.index('\n') + 1:_h.index("if mode=='hall'")].replace("'carpet", "'carpet"), 'hall', 'exec'))
silver = mat('silver', (196, 188, 172), .3, 1, .35, 60, .2); iron = mat('iron', (70, 66, 62), .45, 1, .4, 40, .3); paper = mat('paper', (226, 206, 160), .9, 0, .12, 14, .1); rope = mat('rope', (150, 116, 70), .95, 0, .6, 90, .3); sackm = mat('sackm', (142, 112, 72), 1, 0, .8, 120, .25); straw = mat('straw', (186, 146, 70), .8, 0, .3, 60, .3); greenm = mat('greenm', (86, 128, 44), .6, 0, .3, 30, .35, None, .15); clay = mat('clay', (164, 88, 52), .85, 0, .4, 18, .25); bone = mat('bone', (222, 206, 170), .4, 0, .1, 30, .1)
def curve(P, r, m, cyc=False, taper=None, res=3):
    cu = D.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = res; cu.use_fill_caps = True; s = cu.splines.new('NURBS' if len(P) > 3 else 'POLY'); s.points.add(len(P) - 1); s.use_cyclic_u = cyc; s.use_endpoint_u = True
    for i, p in enumerate(P): s.points[i].co = (*p, 1); s.points[i].radius = taper(i / max(1, len(P) - 1)) if taper else 1
    cu.materials.append(m); o = D.objects.new('c', cu); sc.collection.objects.link(o); return o
def ring(x, y, z, R, r, m, rot=(0, 0, 0), sx=1): bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=48, minor_segments=14, location=(x, y, z), rotation=rot); o = bpy.context.object; o.scale = (sx, 1, 1); o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def rod(a, b, r, m, r2=None): a, b = Vector(a), Vector(b); bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=r, radius2=r if r2 is None else r2, depth=(b - a).length, location=(a + b) / 2, rotation=(b - a).to_track_quat('Z', 'Y').to_euler()); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def coin(x, y, z, r, m, cuts=(), tilt=(0, 0, 0)):   # cuts: [(угол, доля радиуса)] — где срезан край
    n = 56; R = [min([r] + [r * d / max(.05, math.cos(2 * math.pi * i / n - a)) for a, d in cuts if math.cos(2 * math.pi * i / n - a) > .05]) for i in range(n)]; v = []; f = []; h = r * .16
    for q, z_ in ((0.001, 0), (1, 0), (1, h), (.9, h), (.86, h * .82), (.5, h * .8), (.46, h * 1.02), (.30, h * 1.02), (.27, h * .8), (.001, h * .8)): v += [(R[i] * q * math.cos(2 * math.pi * i / n), R[i] * q * math.sin(2 * math.pi * i / n), z_) for i in range(n)]
    for j in range(9): f += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    o = ob('coin', v, f, m, None, True); o.location = (x, y, z); o.rotation_euler = tilt; return o
def sliver(x, y, z, r, m, a):   # обрезок монеты: узкий серп
    w = .75; P = [(r * math.cos(t), r * math.sin(t)) for t in [-w + 2 * w * i / 10 for i in range(11)]]; c = r * math.cos(w); Q = [(c, r * math.sin(t)) for t in [-w + 2 * w * i / 10 for i in range(11)]]; h = r * .13; v = [(*p, 0) for p in P + Q] + [(*p, h) for p in P + Q]; f = [(i + 22, i + 23, i + 34, i + 33) for i in range(10)] + [(i, i + 1, i + 23, i + 22) for i in range(10)] + [(i + 11, i + 33, i + 34, i + 12) for i in range(10)]; o = ob('sl', v, f, m, None, False); o.location = (x, y, z); o.rotation_euler = (random.uniform(-.25, .25), random.uniform(-.2, .2), a); return o
def lamp(x, y, z, e=62):
    lathe([(0, 0), (.12, 0), (.13, .02), (.05, .05), (.03, .1), (.045, .13), (.028, .16), (.025, .3), (.05, .33), (.12, .36), (.13, .385), (.11, .375), (0, .35)], x, y, z, bra, 1., 56); fl = mat('flm', (255, 190, 90), .5, 0, 0, 1, 0, ((255, 142, 32), 1.35)); lathe([(0, 0), (.012, .006), (.019, .022), (.020, .036), (.014, .060), (.006, .084), (0, .100)], x, y, z + .375, fl, 1., 24)
    l = D.lights.new('p', 'POINT'); l.energy = e; l.color = (1, .6, .28); l.shadow_soft_size = .035; o = D.objects.new('p', l); sc.collection.objects.link(o); o.location = (x, y - .02, z + .53)
def purse(x, y, z, m, s=1.05):
    o = lathe([(0, 0), (.1, .005), (.145, .05), (.15, .1), (.11, .16), (.062, .19), (.07, .215), (.1, .245), (.094, .246), (.06, .215), (.05, .19)], x, y, z, m, s, 48); tx = D.textures.new('tt', 'CLOUDS'); tx.noise_scale = .06; d = o.modifiers.new('d', 'DISPLACE'); d.texture = tx; d.strength = .035; ring(x, y, z + .2 * s, .068 * s, .009, bra)
def tray(x, y, z, r, m): return lathe([(0, 0), (r * .82, 0), (r * .95, .03), (r * .99, .075), (r, .08), (r * .96, .05), (r * .79, .022), (0, .022)], x, y, z, m, 1, 96)
def scales(x, y, z, tip=.12, s=1., rot=.2):
    """весы менялы; tip: насколько перетянула левая чаша. возвращает середины чаш"""
    lathe([(0, 0), (.15, 0), (.16, .02), (.06, .05), (.035, .1), (.05, .14), (.025, .18), (.02, .66), (.035, .69), (.02, .72), (.0, .76)], x, y, z, bra, s, 48); L = .36 * s; ca, sa = math.cos(rot), math.sin(rot); top = z + .70 * s; E = [(x - L * ca, y - L * sa, top - tip * s), (x + L * ca, y + L * sa, top + tip * s)]
    curve([E[0], (x - L * .5 * ca, y - L * .5 * sa, top - tip * .4 * s + .03 * s), (x, y, top + .035 * s), (x + L * .5 * ca, y + L * .5 * sa, top + tip * .4 * s + .03 * s), E[1]], .011 * s, bra, taper=lambda t: 1.5 - abs(t - .5)); rod((x, y, top), (x + .02 * sa, y, top + .1 * s), .006 * s, bra, .001); out = []
    for e in E:
        p = (e[0], e[1], e[2] - .38 * s); out.append(p); lathe([(0, 0), (.06, .003), (.115, .022), (.14, .05), (.143, .052), (.136, .048), (.11, .028), (.05, .01), (0, .008)], *p, bra, s, 64); ring(e[0], e[1], e[2] - .012, .012 * s, .003 * s, bra, (math.pi / 2, 0, rot))
        for k in range(3): a = k * 2.094 + .5; q = (p[0] + .138 * s * math.cos(a), p[1] + .138 * s * math.sin(a), p[2] + .05 * s); n = 26; [ring(*(e[i] + (q[i] - e[i]) * (j + .5) / n for i in range(3)), .0062 * s, .0018 * s, bra, (math.pi / 2 * (j % 2), .3, a)) for j in range(n)]
    return out
def shears(x, y, z, rot=0., s=1., op=.32):   # портновские ножницы по металлу
    for k in (1, -1):
        c, d = math.cos(rot + k * op / 2), math.sin(rot + k * op / 2); T = lambda u, v, h: (x + s * (u * c - v * d), y + s * (u * d + v * c), z + s * h); P = [(-.02, .022), (.10, .030), (.30, .004), (.30, -.002), (.10, -.012), (-.02, -.014)]; P = [(u, v * k) for u, v in P]; h0 = .012 + .008 * k; v = [T(u, w, h0) for u, w in P] + [T(u, w, h0 + .009) for u, w in P]; n = 6; ob('bl', v, [tuple(range(n)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], iron)
        curve([T(0, 0, h0 + .005), T(-.10, -k * .02, h0 + .005), T(-.18, -k * .05, h0 + .004)], .009 * s, iron); q = T(-.235, -k * .062, h0 + .004); ring(*q, .048 * s, .0085 * s, iron, (0, 0, rot), 1.35)
    sph(x, y, z + .03 * s, .014 * s, bra, .5)
def openbook(x, y, z, rot, tex, s=1., cover=velv):
    """раскрытая книга: два выпуклых блока страниц с рисунком текста"""
    W, H = .30 * s, .44 * s; c, d = math.cos(rot), math.sin(rot); T = lambda u, v, h: (x + u * c - v * d, y + u * d + v * c, z + h); g = lambda t: .052 * s * (math.sin(min(1, t * 1.5) * math.pi / 2) ** .7) * (1 - .55 * t) + .004; pm = imat('pg' + tex, tex, .85, .05); o = ob('cv', [T(u, v, h) for h in (0, .006) for u, v in ((-W - .015, -H / 2 - .015), (W + .015, -H / 2 - .015), (W + .015, H / 2 + .015), (-W - .015, H / 2 + .015))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], cover)
    for k in (1, -1):
        n = 24; v = []; uv = []
        for i in range(n + 1):
            t = i / n
            for w in (0, 1): v.append(T(k * W * t, (w - .5) * H, .006 + g(t))); uv.append((.5 + k * .5 * t, w))
        m = len(v); v += [T(k * W * i / n, (w - .5) * H, .006) for i in range(n + 1) for w in (0, 1)]; ob('pg', v[:m], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], pm, uv, True); ob('ed', v, [(2 * i, m + 2 * i, m + 2 * i + 2, 2 * i + 2) for i in range(n)] + [(2 * i + 1, 2 * i + 3, m + 2 * i + 3, m + 2 * i + 1) for i in range(n)] + [(2 * n, m + 2 * n, m + 2 * n + 1, 2 * n + 1)], paper)
def sheet(x, y, z, rot, w, h, tex, curl=.03, m=None):
    n = 22; c, d = math.cos(rot), math.sin(rot); m = m or imat('sh' + tex, tex, .8, .04); v = []; uv = []
    for i in range(n + 1):
        for j in range(n + 1): u, q = i / n, j / n; k = curl * (abs(2 * u - 1) ** 3 * .7 + abs(2 * q - 1) ** 3) + .003 * math.sin(u * 9 + q * 5) + .003; a, b = (u - .5) * w, (q - .5) * h; v.append((x + a * c - b * d, y + a * d + b * c, z + k)); uv.append((u, q))
    return ob('sheet', v, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], m, uv, True)
def key(x, y, z, rot, s=1.):   # ключ от амбара
    c, d = math.cos(rot), math.sin(rot); T = lambda u, v, h=0: (x + s * (u * c - v * d), y + s * (u * d + v * c), z + .018 * s + h); ring(*T(-.17, 0), .055 * s, .012 * s, iron, (0, 0, rot)); rod(T(-.115, 0), T(.2, 0), .013 * s, iron); [ring(*T(u, 0), .017 * s, .007 * s, iron, (0, math.pi / 2, rot)) for u in (-.1, -.06)]
    for u, l in ((.185, .07), (.155, .05), (.125, .07)): o = box(-.011 * s, 0, -.008 * s, .011 * s, l * s, .008 * s, iron, .002); o.location = T(u, 0); o.rotation_euler = (0, 0, rot)
def sack(x, y, z, s=1., m=None, flat=1.):   # холщовый мешок с отвёрнутым краем, пустой при flat < 1
    o = lathe([(0, 0), (.17, .0), (.235, .05), (.25, .17), (.23, .30 * flat), (.19, .40 * flat), (.20, .45 * flat), (.235, .455 * flat), (.24, .42 * flat), (.225, .41 * flat), (.2, .43 * flat), (.175, .38 * flat), (.18, .2 * flat), (0, .14 * flat)], x, y, z, m or sackm, s, 64); tx = D.textures.new('sk', 'CLOUDS'); tx.noise_scale = .13; d = o.modifiers.new('d', 'DISPLACE'); d.texture = tx; d.strength = .075 * s; return o
def ear(p, a, tilt, L=.55, s=1., bare=0, m=None):
    """колос на стебле от точки p; bare: сколько зёрен съедено (0..1)"""
    m = m or straw; d = Vector((math.cos(a) * math.cos(tilt), math.sin(a) * math.cos(tilt), math.sin(tilt))); q = Vector(p); P = [q + d * L * t - Vector((0, 0, .10 * L * t ** 3)) for t in (0, .3, .6, .85, 1)]; P = [(v.x, v.y, max(.006, v.z)) for v in P]; curve(P, .0042 * s, m); e = Vector(P[-1]); d = (e - Vector(P[-2])).normalized(); u = d.orthogonal().normalized(); w = d.cross(u)
    for i in range(18):
        if random.random() < bare: continue
        b = i * 2.4; c = e + d * (i * .0085 * s) + (u * math.cos(b) + w * math.sin(b)) * .009 * s; bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=1, location=c); o = bpy.context.object; o.scale = (.0062 * s, .0062 * s, .0125 * s); o.rotation_euler = (d + (c - e - d * (c - e).dot(d)) * 22).to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(m); bpy.ops.object.shade_smooth(); rod(c, c + (d * 1.6 + (u * math.cos(b) + w * math.sin(b)) * .55).normalized() * .075 * s, .0008 * s, m, .0002)
    if bare: curve([tuple(e), tuple(e + d * .15 * s)], .0025 * s, m)
_loc = {}
def locust(x, y, z, rot, s=1.):   # саранча: собирается один раз, дальше копии
    if not _loc:
        b = mat('loc', (214, 174, 88), .6, 0, .8, 120, .55); b2 = mat('loc2', (178, 130, 62), .6, 0, .8, 120, .55); e = mat('loce', (40, 16, 10), .15, 0, 0, 1, 0); wg = mat('locw', (222, 190, 124), .5, 0, .6, 110, .55); P = []; add = lambda o: (P.append(o), o)[1]
        def el(c, r, m, rx=0): bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=1, location=c); o = bpy.context.object; o.scale = r; o.rotation_euler = (0, rx, 0); o.data.materials.append(m); bpy.ops.object.shade_smooth(); return add(o)
        el((.066, 0, .034), (.017, .0165, .022), b, .25); el((.040, 0, .036), (.028, .0215, .024), b2, .1); el((-.012, 0, .029), (.062, .0185, .0180), b, .07); [el((.066, k * .0105, .041), (.0062, .004, .0075), e) for k in (1, -1)]; [add(curve([(.070, k * .004, .046), (.088, k * .012, .062), (.108, k * .022, .066)], .0009, b2)) for k in (1, -1)]
        for i in range(6): add(ring(-.052 + i * .013, 0, .0285, .0182 - .0016 * abs(i - 4), .0018, b2, (0, math.pi / 2 + .07, 0)))
        for k in (1, -1):
            n = 14; v = []
            for i in range(n + 1): t = i / n; xw = .040 - t * .150; w = .013 * math.sin(math.pi * (t * .80 + .16)) ** .5; v += [(xw, k * .0005, .056 - .018 * t), (xw, k * (.002 + w), .049 - .020 * t - w * 1.1)]
            add(ob('w', v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], wg, None, True))
            add(curve([(.008, k * .014, .030), (-.020, k * .026, .044), (-.048, k * .029, .062)], .0068, b, taper=lambda t: 1.3 - .85 * t)); add(curve([(-.048, k * .029, .062), (-.060, k * .032, .030), (-.074, k * .036, .003)], .0030, b2)); add(curve([(-.074, k * .036, .003), (-.092, k * .038, .002)], .0018, b2))
            for u, w_ in ((.050, .030), (.030, .034)): add(curve([(u, k * .012, .026), (u + .006, k * .024, .024), (u + .006, k * w_, .002)], .0027, b2))
        for o in P: o.location.z -= 0
        _loc['P'] = P; [setattr(o, 'hide_render', True) for o in P]
    r = D.objects.new('locust', None); sc.collection.objects.link(r)
    for o in _loc['P']: c = o.copy(); c.hide_render = False; sc.collection.objects.link(c); c.parent = r
    r.location = (x, y, z); r.rotation_euler = rot if hasattr(rot, '__len__') else (0, 0, rot); r.scale = (s,) * 3; return r
def candle(x, y, z, h=.22, r=.022, e=14):
    lathe([(0, 0), (r, 0), (r * 1.02, h * .5), (r * .98, h - .01), (r * .8, h), (r * .3, h - .006), (0, h - .008)], x, y, z, bone); rod((x, y, z + h - .01), (x, y, z + h + .012), .002, iron); fl = mat('flm', (255, 190, 90), .5, 0, 0, 1, 0, ((255, 142, 32), 1.35)); lathe([(0, 0), (.006, .003), (.0095, .012), (.0095, .020), (.006, .036), (.002, .050), (0, .056)], x, y, z + h + .006, fl, 1., 24); l = D.lights.new('p', 'POINT'); l.energy = e; l.color = (1, .6, .28); l.shadow_soft_size = .02; o = D.objects.new('p', l); sc.collection.objects.link(o); o.location = (x, y - .01, z + h + .06)
exec(compile(open(HERE + 'veshi2.py').read(), 'veshi2', 'exec'))
