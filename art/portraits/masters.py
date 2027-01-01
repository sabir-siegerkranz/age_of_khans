"""ART-35. Пришлые мастера двора: шесть ремёсел, по три лица. Наряд, голова и вещь каждого ремесла свои.
KHAN_WS=../ws python masters.py m_dervis_1 [lo] -> ws/out/<id>.jpg ; карточки и manifest: masters.py --card [ids]"""
import sys, os, time, hashlib, math, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TX = os.path.join(HERE, '..', 'masterskaya', 'art')
BLACK, DBROWN, BROWN, RED = '0f0b09', '1c120d', '3a2214', '4a2612'
R = lambda **k: dict(_replace=True, **k)
def suk(coat, robe, shirt='d8ccb2', **k): return R(**{**dict(k='kaftan', v4=1, coat=coat, robe=robe, shirt=shirt, v=.11, vz=6.15, robe_top=6.72, shirt_top=6.82, trim=0, edgec='2c261c', open=.44, openk=.09, coat_neck=.36, coat_off=.21, folds=1.6, stoyka=1, stn=.20, obtach=1, rfold=.045), **k})
def boroda(l, c=BLACK, g=0., **k): return {**dict(thin=.80 if g > .3 else .35, c=c, b=c, len=l, side=.14, mo=1, mow=.28, tip=(.40, -.18), mothick=1., curl=.018, dens=1., cheek=0., grey=g), **k}
def usy(c=BLACK, g=0., **k): return {**dict(c=c, b=c, len=0, side=0, mo=1, mow=.30, tip=(.50, .06), mothick=1.3, curl=.008, stubble=.35, dens=1., grey=g), **k}
VOYLOK = lambda c, wrap, h=1.05, t=2: R(k='kulah', c=wrap, top=c, t=t, h=h, hh=.28, bulk=.55, z=.44, tilt=-9)   # войлочный колпак дервиша
CHALMA = lambda c='e8e2d4', t=11, b=1.45, top='e0d8c8', hh=1.15: R(k='turban', c=c, top=top, t=t, bulk=b, hh=hh, z=.42)
PLOSK = lambda c, top, h=.72, bulk=1.25, rib=True: R(k='kavuk', c=c, top=top, t=4, h=h, hh=.36, bulk=bulk, z=.43)   # учёный: низкая широкая намотка, колпак виден
CVET = lambda c, top, t=6: R(k='turban', c=c, top=top, t=t, bulk=.5, hh=.62, z=.42)   # каллиграф: малая цветная
P = {   # id: (народ, лицо, лет, выражение, правки, вещи)
 'm_dervis_1': ('az', 1, 60, 'pious', dict(weight=.15, hat=VOYLOK('b09a74', '3a5a44'), hair=boroda(1.25, DBROWN, .75, side=.24, curl=.03, head='long', hcurl=.035), dress=suk('5e4a34', '7a6a4c', 'b8a988', open=.36), pose=dict(yaw=15, cam=-2, pitch=3, roll=-3, bot=2.75)), ('zaplaty', 'kyashkul', 'tabarzin')),
 'm_dervis_2': ('az', 3, 38, 'merry', dict(weight=.3, hat=VOYLOK('d0c4a6', '8a5a2a', .9), hair=boroda(.55, BLACK, 0, side=.10, dens=.75, curl=.026, head='long', hcurl=.05), dress=suk('6a5638', '4a5240', 'c0b290', open=.36), pose=dict(yaw=-16, cam=3, pitch=2, roll=4, bot=2.75)), ('zaplaty', 'chetki', 'kyashkul')),
 'm_dervis_3': ('az', 4, 27, 'firm', dict(weight=.1, hat=VOYLOK('6a5642', 'c8b890', 1.2), hair=boroda(.40, BLACK, 0, curl=.02, head='long', hcurl=.02), dress=suk('3c4038', '8a6a44', 'c8bca0', open=.36), pose=dict(yaw=20, cam=6, pitch=-2, roll=2, bot=2.75)), ('zaplaty', 'chetki', 'tabarzin')),
 'm_asiq_1': ('az', 5, 46, 'merry', dict(weight=.65, hat=R(k='papaq', h=.85, c='5a4632', fl=.12, taper=0, z=.45, tilt=-13), hair=usy(DBROWN, .15, mow=.36, tip=(.60, .30)), dress=suk('5a2a22', '26424a', buttons='b98c3e', btop=6.1, trim='b98c3e', edgec='b98c3e'), pose=dict(yaw=-18, cam=-3, pitch=3, roll=-4, bot=2.75)), ('saz',)),
 'm_asiq_2': ('az', 2, 35, 'merry', dict(weight=.3, hat=R(k='papaq', h=.95, c='8a7c66', fl=.10, taper=0, z=.46, tilt=-15), hair=usy(RED, 0, mow=.26, tip=(.48, .24), mothick=.9), dress=suk('2f4a3a', '7a2a24', buttons='a8a8a2', btop=6.1, edgec='8a8a86'), pose=dict(yaw=17, cam=0, pitch=4, roll=5, bot=2.75)), ('saz',)),
 'm_asiq_3': ('az', 6, 66, 'proud', dict(weight=.4, hat=R(k='papaq', c='cfc8b8', h=.84, fl=.16, n=60000, taper=0, z=.38, tilt=-11), hair=boroda(.32, BROWN, .9, mow=.36, tip=(.58, .18), mothick=1.5), dress=suk('4a4034', '5a1a1e', buttons='b98c3e', btop=6.1), pose=dict(yaw=-14, cam=4, pitch=4, roll=2, bot=2.75)), ('saz',)),
 'm_xanende_1': ('az', 5, 41, 'merry', dict(weight=.75, hat=R(k='papaq', h=1.25, c='17120f', fl=.0, taper=.16, z=.44, tilt=-9), hair=usy(BLACK, 0, mow=.24, tip=(.38, .02), stubble=.15), dress=suk('1f4a52', 'c8a45a', 'e8e0cc', silk=1, buttons='c9a24a', btop=6.38, bstep=.15, bsize=.028, trim='c9a24a', edgec='c9a24a'), pose=dict(yaw=18, cam=3, pitch=5, roll=-5, bot=2.75)), ('gaval',)),
 'm_xanende_2': ('az', 6, 23, 'pious', dict(weight=.25, hat=R(k='kulah', c='d8c890', top='5a2a5a', t=5, h=.8, hh=.55, bulk=.9, z=.43), hair=usy(DBROWN, 0, mow=.20, tip=(.31, -.02), mothick=.35, stubble=.1), dress=suk('5a2440', 'd8ccb2', 'e8e0cc', silk=1, trim='c9a24a', edgec='c9a24a', buttons='c9a24a', btop=6.38), pose=dict(yaw=-20, cam=-4, pitch=2, roll=5, bot=2.75)), ('gaval',)),
 'm_xanende_3': ('az', 1, 54, 'proud', dict(weight=.8, hat=R(k='kulah', c='7a2b2e', top='161210', t=6, h=.85, hh=.6, bulk=1., z=.42), hair=boroda(.24, BLACK, .4, mow=.32, tip=(.46, -.02)), dress=suk('3a2a4a', '8a3a22', 'e4dcc8', silk=1, trim='d8b050', edgec='d8b050', brocade=('6a2a1c', 'd8b050', '1e4854')), pose=dict(yaw=13, cam=-1, pitch=6, roll=-2, bot=2.75)), ('gaval',)),
 'm_axund_1': ('az', 6, 68, 'pious', dict(weight=.45, hat=CHALMA(), hair=boroda(1.05, DBROWN, .85, side=.22, curl=.022), dress=suk('2a2622', 'd0c6ae', 'e8e4d8', open=.50), pose=dict(yaw=-13, cam=2, pitch=-4, roll=0, bot=2.45)), ('chetki',)),
 'm_axund_2': ('az', 4, 50, 'firm', dict(weight=.55, hat=CHALMA('d2c6a8', 9, 1.25, '5a4a34', .9), hair=boroda(.50, BLACK, .35, side=.2), dress=suk('4a3c2c', '8a8068', 'e4dcc8', open=.50), pose=dict(yaw=17, cam=0, pitch=1, roll=2, bot=2.45)), ()),
 'm_axund_3': ('az', 5, 43, 'tired', dict(weight=.85, hat=CHALMA('ded6c4', 7, 1.15, '3a4a40', .72), hair=boroda(.26, DBROWN, .1, side=.12), dress=suk('26302c', 'cfc6b0', 'e8e4d8', open=.50), pose=dict(yaw=-18, cam=-3, pitch=-2, roll=-2, bot=2.45)), ('chetki',)),
 'm_xettat_1': ('az', 6, 42, 'tired', dict(weight=.25, hat=CVET('4a6e74', '7a2b2e'), hair=boroda(.30, DBROWN, .1, side=.10), dress=suk('3a4a5a', 'b8a478', 'e4dcc8'), pose=dict(yaw=16, cam=0, pitch=-4, roll=3, bot=2.75)), ('kalam', 'list', 'qelemdan')),
 'm_xettat_2': ('az', 1, 27, 'firm', dict(weight=.15, hat=R(k='skull', top='5a1a1e', band='2c1a14', h=.85, z=.42, rib=1), hair=boroda(.16, BLACK, 0, side=.07, mow=.22, mothick=.6), dress=suk('4a5038', 'd0c4a0', 'e4dcc8'), pose=dict(yaw=-17, cam=2, pitch=-3, roll=-3, bot=2.75)), ('kalam_uho', 'list', 'qelemdan')),
 'm_xettat_3': ('az', 3, 63, 'pious', dict(weight=.4, hat=CVET('9a6a34', '2a4a34', 7), hair=boroda(.7, BLACK, .85, kind='chin', chinw=.32, side=.06, dens=.55), dress=suk('5a3a2a', '7a8068', 'd8ccb2'), pose=dict(yaw=14, cam=-3, pitch=-5, roll=2, bot=2.75)), ('kalam', 'list', 'qelemdan')),
 'm_alim_1': ('az', 5, 62, 'sly', dict(weight=.6, hat=PLOSK('d8ccb2', '24364a'), hair=boroda(.55, DBROWN, .8, side=.17), dress=suk('24364a', '6a5a48', 'e4dcc8', fur='3a2a1e', furlen=(.10, .22), stoyka=0, obtach=0), pose=dict(yaw=-12, cam=4, pitch=-4, roll=-2, bot=2.45)), ('ochki',)),
 'm_alim_2': ('az', 2, 37, 'firm', dict(weight=.2, hat=PLOSK('b8ac90', '5a2a24', .64, 1.1), hair=boroda(.34, BROWN, 0, side=.10, mow=.26, mothick=.7, tip=(.38, -.05), thin=.6), dress=suk('3a3a44', 'c8bca0', 'e8e4d8'), pose=dict(yaw=18, cam=2, pitch=-3, roll=2, bot=2.45)), ('ochki',)),
 'm_alim_3': ('az', 1, 72, 'tired', dict(weight=.1, hat=PLOSK('e0d8c4', '2f4a3a', .8, 1.35), hair=boroda(.95, BLACK, 1., side=.18, curl=.026), dress=suk('4a2a3a', '8a8068', 'e4dcc8', fur='5a4a3a', furlen=(.10, .22), stoyka=0, obtach=0), pose=dict(yaw=-16, cam=-2, pitch=-2, roll=3, bot=2.45)), ('ochki',)),
}


def lak(seed):
    """Роспись пенала: розы и листья между золотыми каймами по тёмному лаку."""
    from PIL import Image, ImageDraw
    from mh import WS
    p = f'{WS}/cache/lak_{seed % 3}.png'
    im = Image.new('RGB', (1024, 256), ('#3c120e', '#16302a', '#241a12')[seed % 3]); D = ImageDraw.Draw(im); g = '#c39a48'
    for y in (34, 222): D.line([(0, y), (1024, y)], fill=g, width=7); D.line([(0, y + (14 if y < 99 else -14)), (1024, y + (14 if y < 99 else -14))], fill=g, width=2)
    P_ = [(x, 128 + 34 * math.sin(x / 1024 * 6 * math.pi)) for x in range(0, 1025, 8)]; D.line(P_, fill='#7d8a4a', width=6)
    for k in range(9):
        x = 60 + k * 113; y = 128 + 34 * math.sin(x / 1024 * 6 * math.pi); e = 1 if k % 2 else -1
        for dx in (-44, 44): D.ellipse([x + dx - 20, y - e * 30 - 9, x + dx + 20, y - e * 30 + 9], fill='#6f7f45')
        for r_, c in ((27, '#b8483a'), (18, '#d98a72'), (8, '#ecd9a8')): D.ellipse([x - r_, y - r_, x + r_, y + r_], fill=c)
    im.save(p); return p


def veshi(M, L):
    """Вещи мастера в пространстве фигуры: глаза на z=M.ez, камера со стороны -y."""
    import bpy
    from mathutils import Vector
    from hats import tube, ball, clothmat
    from mh import lin, mesh, sm
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); T = [o for o in M.sc.objects if o.name.split('.')[0] in ('coat', 'robe', 'shirt')]; rng = M.rng
    def grud(x, z, up=.03):   # точка на одежде спереди
        best = None
        for o in T:
            h = o.evaluated_get(dg).ray_cast(Vector((x, -7, z)), Vector((0, 1, 0)))
            if h[0] and (best is None or h[1].y < best[0].y): best = (h[1], h[2])
        return None if best is None else np.array(best[0]) + np.array(best[1]) * up
    wood = M.mat('orekh', lin('6a3a1c'), .32, Coat_Weight=.4); svet = M.mat('tut', lin('a07a48'), .38, Coat_Weight=.3); gold = M.mat('lat', lin('b88a3a'), .32, Metallic=.9); kost = M.mat('kost', lin('d8ccb0'), .4); stal = M.mat('stal', lin('96928a'), .42, Metallic=.95); str_ = M.mat('struna', lin('c8b890'), .3, Metallic=.8)
    s = 1 if M.C['pose']['yaw'] > 0 else -1; line = lambda a, b, n=2: [tuple(np.array(a) + (np.array(b) - np.array(a)) * i / (n - 1)) for i in range(n)]
    if 'saz' in L:   # саз за спиной: гриф над плечом, ремень через грудь
        a = np.array([s * .95, 1.05, 4.9]); b = np.array([s * 2.05, .75, 9.0]); d = (b - a) / np.linalg.norm(b - a); n = np.array([0, -1., 0]); n -= d * (n @ d); n /= np.linalg.norm(n); q = np.cross(d, n); at = lambda t, u=0, v=0: tuple(a + d * t + n * v + q * u); LN = np.linalg.norm(b - a)
        tube(M, [at(0), at(LN - .75)], .105, wood, rigid=None); tube(M, [at(LN - .8), at(LN + .05)], .12, wood, radii=[1, .85], rigid=None)
        for t in np.linspace(.5, LN - .9, 13): tube(M, [at(t, -.11, .02), at(t, -.06, .10), at(t, .06, .10), at(t, .11, .02)], .012, kost, rigid=None)
        for u in (-.055, -.02, .02, .055): tube(M, [at(0, u, .15), at(LN - .75, u * .8, .125)], .0055, str_, rigid=None)
        for i, t in enumerate(np.linspace(LN - .66, LN - .06, 4)):
            for w in (1, -1): tube(M, [at(t + .05 * (w > 0), w * .08, .02), at(t + .05 * (w > 0), w * .30, .02)], .026, svet, radii=[.8, 1.1], rigid=None); ball(M, at(t + .05 * (w > 0), w * .33, .02), .052, kost, (1, 1, 1), None)
        rm = clothmat(M, 'rem', lin('3a2216'), .6, 14, .2, .02, .1); Q = [p for p in (grud(s * (1.15 - 2.3 * t), 6.32 - 1.55 * t, .05) for t in np.linspace(0, 1, 40)) if p is not None]
        PL = []   # через плечо к сазу
        for y_ in np.linspace(.75, -.62, 14):
            hs = [h[1] for h in (o.evaluated_get(dg).ray_cast(Vector((s * 1.2, y_, 8)), Vector((0, 0, -1))) for o in T) if h[0]]
            if hs: q_ = max(hs, key=lambda v: v.z); PL.append(np.array([q_.x, q_.y, q_.z + .05]))
        for o_ in (-.07, 0, .07): tube(M, [tuple(p + np.array([o_ * .6, 0, o_ * .8])) for p in PL + Q], .045, rm, rigid=None)
        for p in Q[4::7]: ball(M, tuple(p + np.array([0, -.05, 0])), .045, stal, (1, .5, 1), None)
    if 'gaval' in L:   # гавал у плеча, низ уходит за край листа
        c = np.array([s * 1.12, -1.62, 5.58]); ang = -s * .42; ex = np.array([math.cos(ang), math.sin(ang), 0]); ez = np.array([s * .10, 0, 1.]); ny = np.cross(ex, ez); r = 1.02; o3 = lambda a, k=1., v=0: tuple(c + (ex * math.cos(a) + ez * math.sin(a)) * r * k + ny * v); A = [i / 96 * 2 * math.pi for i in range(96)]
        sk = M.mat('kozh', lin('d2ba8c'), .6, Subsurface_Weight=.15); V = [tuple(c + ny * .0)] + [o3(a, k, .0) for k in (.5, .97) for a in A]; F = [[0, 1 + i, 1 + (i + 1) % 96] for i in range(96)] + [[1 + i, 97 + i, 97 + (i + 1) % 96, 1 + (i + 1) % 96] for i in range(96)]; o, _ = mesh('gav', np.array(V), F); o.data.materials.append(sk)
        nt = sk.node_tree; nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 6; mx = nt.nodes.new('ShaderNodeValToRGB'); mx.color_ramp.elements[0].color = (*lin('a8834e'), 1); mx.color_ramp.elements[1].color = (*lin('dcc89c'), 1); mx.color_ramp.elements[0].position = .32; mx.color_ramp.elements[1].position = .66; nt.links.new(nz.outputs[0], mx.inputs[0]); nt.links.new(mx.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])
        for v in (.0, .10, .20): tube(M, [o3(a, 1.0, -v * (1 if ny[1] < 0 else -1)) for a in A], .062, wood, True, rigid=None)
        for i in range(48): a = i / 48 * 2 * math.pi; ball(M, o3(a, 1.035, 0), .022, kost, (1, 1, 1), None)
    if 'tabarzin' in L:   # топорик на длинной рукояти за плечом
        a = np.array([-s * 1.25, .95, 4.8]); b = np.array([-s * 1.74, .70, 8.75]); d = (b - a) / np.linalg.norm(b - a); q = np.cross(d, np.array([0, -1., 0])); tube(M, [tuple(a), tuple(b)], .075, wood, rigid=None); c = b - d * .42
        sg = 1 if q[0] * b[0] > 0 else -1; tube(M, [tuple(c), tuple(c - q * sg * .34)], .05, stal, radii=[1, .15], rigid=None)
        for w in (1,):   # одно лезвие полумесяцем наружу, с другой стороны короткий шип
            pr = [(-.07, .05), (-.12, .24), (-.30, .40), (-.50, .48), (-.44, .60), (-.22, .72), (.06, .76), (.30, .71), (.50, .58), (.34, .42), (.16, .26), (.09, .05)]; m = len(pr); th_ = lambda v: .075 * (1 - min(1, v / .66)) ** .8 + .006; at_ = lambda u, v, y: tuple(c + d * u + q * sg * v * .80 + np.array([0, y, 0]))   # клин: у обуха толсто, к лезвию тонко, посередине грань с бликом
            V = [at_(u, v, -th_(v)) for u, v in pr] + [at_(u, v, th_(v)) for u, v in pr] + [at_(u * .80, .05 + (v - .05) * .78, -th_(v * .45) - .012) for u, v in pr] + [at_(u * .80, .05 + (v - .05) * .78, th_(v * .45) + .012) for u, v in pr]; F = []
            for i in range(m): k = (i + 1) % m; F += [[i, k, 2 * m + k, 2 * m + i], [m + k, m + i, 3 * m + i, 3 * m + k], [k, i, m + i, m + k]]
            F += [list(range(2 * m, 3 * m)), list(range(3 * m, 4 * m))[::-1]]; o, _ = mesh('lez', np.array(V), F); o.data.materials.append(M.mat('klinok', lin('b9bbb8'), .24, Metallic=.9)); [setattr(p, 'use_smooth', False) for p in o.data.polygons]
        ball(M, tuple(b), .11, gold, (1, 1, 1), None); tube(M, [tuple(c - d * .10), tuple(c + d * .10)], .10, gold, rigid=None)
    if 'kyashkul' in L:   # чаша на цепи у груди
        c = np.array([-s * .92, -1.75, 5.80]); n, m = 40, 12; V = []; F = []; ks = M.mat('kesh', lin('2a1810'), .25, Coat_Weight=.5)
        for i in range(m + 1):
            t = i / m; r = math.sin(math.pi / 2 * min(1, t * 1.02))
            for j in range(n): a = 2 * math.pi * j / n; k = 1 + .25 * max(0, math.cos(a)) ** 8 + .25 * max(0, -math.cos(a)) ** 8; V.append(tuple(c + np.array([.62 * r * math.cos(a) * k, .30 * r * math.sin(a), -.42 * math.cos(math.pi / 2 * t) + .16 * abs(math.cos(a)) ** 6 * t])))
        F = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m) for j in range(n)]; o, _ = mesh('kash', np.array(V), F, sub=1); o.data.materials.append(ks); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = .04
        for e in (1, -1):
            A0 = c + np.array([e * .74, 0, .14]); B0 = np.array([-s * .92 + e * .25, -.7, 6.75]); K = 22
            for i in range(K): p = A0 + (B0 - A0) * i / K; u = i % 2; tube(M, [tuple(p + np.array([.035 * math.cos(a) * (1 - u), .035 * math.cos(a) * u, .055 * math.sin(a)])) for a in np.linspace(0, 6.28, 12)[:-1]], .011, gold, True, rigid=None)
    if 'chetki' in L:   # крупные чётки на груди
        am = M.mat('bus', lin('5a2614'), .28, Coat_Weight=.4); lo = 5.62 if 'zaplaty' in L else 5.75; Q = []
        for t in np.linspace(-1, 1, 160): p = grud(.78 * math.sin(t * math.pi / 2) * (1 - .15 * (1 - abs(t))), 6.62 - (6.62 - lo) * math.cos(t * math.pi / 2) ** .85, .06); Q += [p] if p is not None else []
        last = None
        for p in Q:
            if last is None or np.linalg.norm(p - last) > .118: ball(M, tuple(p), .062, am, (1, 1, 1), None); last = p
    if 'zaplaty' in L:   # заплаты хирки со стежками
        for k, (x, z, w, h, c) in enumerate(((s * 1.05, 6.02, .30, .24, '6a4030'), (-s * 1.25, 5.62, .26, .28, '3e4644'), (s * 1.55, 5.45, .28, .22, '85754f'), (-s * .72, 5.42, .22, .22, '6e5836'))):
            n = 9; G = [[grud(x + (i / n - .5) * w * 2 * (1 + .06 * math.sin(j * 2 + k)), z + (j / n - .5) * h * 2 * (1 + .06 * math.sin(i * 2 + k)), .022) for i in range(n + 1)] for j in range(n + 1)]
            if any(p is None for r_ in G for p in r_): continue
            o, _ = mesh('zapl', np.array([p for r_ in G for p in r_]), [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(n) for i in range(n)], sub=1); o.data.materials.append(clothmat(M, 'zp%d' % k, lin(c), .95, 9, .5, .04, .4)); nit = M.mat('nit', lin('d8ccb0'), .8); E = [G[0][i] for i in range(n + 1)] + [G[j][n] for j in range(n + 1)] + [G[n][n - i] for i in range(n + 1)] + [G[n - j][0] for j in range(n + 1)]
            for p in E[::1]: tube(M, [tuple(p + np.array([-.018, -.02, -.022])), tuple(p + np.array([.018, -.02, .022]))], .008, nit, rigid=None)
    if 'kalam' in L or 'kalam_uho' in L:   # тростниковое перо: в складке чалмы или за ухом
        x = s * -.88; a, b = (x * .98, -.75, M.ez + .52), (x * 1.18, .35, M.ez + 1.30)
        if 'kalam_uho' in L:   # лежит на верхе уха вдоль виска: сзади спрятан за ухом, вперёд выходит свободно, кожу не протыкает
            w = math.copysign(1, x); sk = lambda y_, z_: (lambda h: abs(h[0].x) if h[0] else .9)(M.bvh.ray_cast(Vector((w * 3, y_, z_)), Vector((-w, 0, 0))))
            zu = lambda y_: M.ez + .13 - .30 * (y_ + .28); x1, x2 = sk(-.85, zu(-.85)) + .045, sk(-.42, zu(-.42)) + .045; k_ = (x2 - x1) / .43
            X = lambda y_: w * (x1 + k_ * (y_ + .85)); a, b = (X(-.74), -.74, zu(-.74)), (X(.22), .22, zu(.22))
        mir = False
        if 'kalam' in L:   # заткнут в складку чалмы сбоку спереди: низ уходит под намотку, верх прислонён к ней
            bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); w = math.copysign(1, x); Y = []; T_ = np.linspace(0, 1, 15)
            p0, p1 = M.pose(np.array([[w * .60, 0., M.ez + .60], [w * .80, 0., M.ez + 1.30]]), True)
            for t_ in T_:
                c = p0 + (p1 - p0) * t_; h = M.sc.ray_cast(dg, Vector((c[0], -7, c[2])), Vector((0, 1, 0))); Y.append(h[1].y if h[0] else 9.)
            if Y[0] < 5:   # нижняя пятая часть в складке, остальное лежит поверх намотки, кончик выше её
                y0 = Y[0] + .05; y1 = min((y_ - .035 - y0 * (1 - t_)) / t_ for t_, y_ in zip(T_, Y) if t_ > .22 and y_ < 5); a = (p0[0], y0, p0[2]); b = (p1[0], y1, p1[2]); mir = True
            print('калам в чалме', mir, a, b)
        L_ = np.array(b) - np.array(a)
        dl = np.linalg.norm(L_); e = L_ / dl; u1 = np.cross(e, [0, 0, 1.]); u1 /= np.linalg.norm(u1); u2 = np.cross(e, u1); K = 16; Rk = .024; kol = []   # калам: сухой тростник с коленцами, матовый; кончик срезан наискось и в чернилах
        for t_, r_ in ((0, 1.), (.06, 1.), (.14, 1.), (.40, .98), (.415, 1.16), (.43, 1.), (.74, .97), (.755, 1.15), (.77, .98), (1., .95), (1., .55), (.985, .5)):
            kol.append([np.array(a) + e * (t_ * dl + (.065 * dl * (1 + math.cos(q)) * max(0, 1 - t_ / .14))) + (u1 * math.sin(q) + u2 * math.cos(q)) * Rk * r_ for q in (2 * math.pi * i / K for i in range(K))])
        V = np.array([p for r_ in kol for p in r_]); V = V if mir else M.pose(V, True); F = [[j * K + i, j * K + (i + 1) % K, (j + 1) * K + (i + 1) % K, (j + 1) * K + i] for j in range(len(kol) - 1) for i in range(K)] + [list(range(K))[::-1]]
        o, _ = mesh('kalam', V, F); o.data.materials.append(clothmat(M, 'trost', lin('6e4c2a'), .92, 14, .35, .01, 0)); [(o.data.materials.append(M.mat('cher', lin('0e0b0a'), .7)), [setattr(p, 'material_index', 1) for p in o.data.polygons if p.index < K or p.index == len(F) - 1]) for _ in range(0)]   # за ухом чернил не видно: тёмный кончик читался дыркой
    if 'list' in L:   # лист насталика в нижнем углу
        c = np.array([-s * .95, -1.80, 5.52]); w, h = .82, .62; ang = s * .22; rl = s * .10; V = []; U = []; n = 16
        for j in range(n + 1):
            for i in range(n + 1): u, v = i / n, j / n; X = (u - .5) * 2 * w; Z = (v - .5) * 2 * h; Y = .10 * math.sin(u * 3.1) + .05 * (v - .5) ** 2; X, Z = X * math.cos(rl) - Z * math.sin(rl), X * math.sin(rl) + Z * math.cos(rl); V.append((c[0] + X * math.cos(ang) - Y * math.sin(ang), c[1] + X * math.sin(ang) + Y * math.cos(ang), c[2] + Z)); U.append((u, v))
        me = bpy.data.meshes.new('list'); me.from_pydata(V, [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]); ul = me.uv_layers.new()
        for l in me.loops: ul.data[l.index].uv = U[l.vertex_index]
        o = bpy.data.objects.new('list', me); M.sc.collection.objects.link(o); m = M.mat('bum', lin('e4d8b8'), .7); nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(TX, 'tx_fuzuli.png')); nt.links.new(t.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m); [setattr(p, 'use_smooth', True) for p in me.polygons]
    if 'qelemdan' in L:   # лаковый пенал за пазухой: верх виден, низ под бортом кафтана
        a = grud(s * .14, 6.02, .07); b = grud(s * .40, 5.05, .07)
        if a is not None and b is not None:
            a = a + (a - b) * .12; d = (b - a) / np.linalg.norm(b - a); q = np.cross(d, [0, -1., 0]); q /= np.linalg.norm(q); nn = np.cross(q, d); LN_ = np.linalg.norm(b - a); n, m = 48, 32; V = []; U = []
            for i in range(n + 1):
                t = i / n; e = min(t, 1 - t) * LN_; k = math.sqrt(max(0, 1 - max(0, 1 - e / .13) ** 2))
                for j in range(m): w = 2 * math.pi * j / m; cw, sw = math.cos(w), math.sin(w); V.append(a + d * LN_ * t + q * .165 * k * math.copysign(abs(cw) ** .6, cw) + nn * .07 * k * math.copysign(abs(sw) ** .8, sw)); U.append((t, .5 + .5 * cw))
            fs = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n) for j in range(m)]; me = bpy.data.meshes.new('qel'); me.from_pydata([tuple(v) for v in V], [], fs); ul = me.uv_layers.new()
            for l in me.loops: ul.data[l.index].uv = U[l.vertex_index]
            me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new('qel', me); M.sc.collection.objects.link(o); m_ = M.mat('lak', lin('3a1410'), .5, Coat_Weight=.15); nt = m_.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(lak(M.seed)); nt.links.new(t.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m_)
    for o in M.sc.objects:   # верх шапки: матовый бархат, не пластик
        for q in (o.data.materials if o.type == 'MESH' and o.name.startswith('cap') else []):
            b = q.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .97; b.inputs['Specular IOR Level'].default_value = .04; b.inputs['Sheen Weight'].default_value = .7; b.inputs['Sheen Roughness'].default_value = .5
    if 'ochki' in L:   # круглые очки в медной оправе
        import mh
        ex = M.glaz; r = .205; gl = M.mat('steklo', (.9, .95, .95), .02, Transmission_Weight=1., IOR=1.02); y = -1.0
        for w in (1, -1):
            e = np.array([w * (abs(ex[0]) + .01), ex[1] - .20, M.ez - .035]); tube(M, [tuple(e + np.array([r * math.cos(a), .05 * abs(math.cos(a)) * (1 if math.cos(a) * w > 0 else 0) - .10 * max(0, math.sin(a)), r * math.sin(a) - .015])) for a in np.linspace(0, 6.2832, 49)[:-1]], .017, gold, True)
            Q = [e + np.array([w * r, .05, .03])]   # дужка идёт по виску и заходит за верх уха
            for y_ in np.linspace(-.95, -.28, 14):
                z_ = M.ez + .015 + .03 * sm(-.7, -.35, np.array(y_)); hh = M.bvh.ray_cast(Vector((w * 3, y_, z_)), Vector((-w, 0, 0)))
                if hh[0]: Q.append(np.array([w * max(abs(hh[0].x) + .016, abs(Q[-1][0]) if len(Q) > 1 else 0, abs(Q[0][0])), y_, z_]))
            Q.append(Q[-1] + np.array([-w * .02, .10, -.10])); tube(M, [tuple(q_) for q_ in Q], .013, gold)
        e = np.array([0, ex[1] - .20, M.ez - .02]); g = abs(ex[0]) + .01 - r; tube(M, [(-g, e[1], e[2]), (-g * .5, e[1] - .05, e[2] + .06), (g * .5, e[1] - .05, e[2] + .06), (g, e[1], e[2])], .015, gold)


NRAV = {   # лицо ремесла: что прибавить к выражению; отрицательное закрытие открывает веки
 'asiq': {'X:eye-left-opened-up': .28, 'X:eye-right-opened-up': .28, 'mouth/mouth-angles-up': .9, 'LR:cheek/cheek-trans-up': .8, 'X:mouth-corner-puller': .5, 'X:eyebrows-left-up': .7, 'X:eyebrows-right-up': .7},
 'xanende': {'X:eyebrows-left-up': .45, 'X:eyebrows-right-up': .45, 'X:eye-left-opened-up': .12, 'X:eye-right-opened-up': .12, 'mouth/mouth-angles-down': .15, 'X:mouth-compression': .25},
 'axund': {'X:eyebrows-left-down': .75, 'X:eyebrows-right-down': .75, 'X:eye-left-opened-up': .22, 'X:eye-right-opened-up': .22, 'X:mouth-compression': .4},
 'alim': {'X:eyebrows-left-up': .55, 'X:eyebrows-right-up': .30, 'X:eye-left-opened-up': .38, 'X:eye-right-opened-up': .38},
 'xettat': {'X:eyebrows-left-inner-up': .2, 'X:eyebrows-right-inner-up': .2, 'X:eye-left-opened-up': .12, 'X:eye-right-opened-up': .12},
 'dervis': {'X:eye-left-opened-up': .18, 'X:eye-right-opened-up': .18}}
VYRAZ = dict(asiq='merry', xanende='proud', axund='firm', alim='firm')   # ашуг весёлый, ханенде гордый, ахунд строгий, учёный внимательный


BROVI = {   # шесть форм брови; все ложатся на надбровную дугу и к виску опускаются. z высота, arch дуга, pik где перелом, tilt внутренний край ниже, lift наружный край
 'pryamaya': dict(z=.125, arch=.022, pik=1., tilt=.0, lift=-.015, thick=1.15, x0=.09, x1=.52),
 'duga': dict(z=.150, arch=.052, pik=1., tilt=.0, lift=-.020, thick=.80, x0=.10, x1=.50),
 'pokataya': dict(z=.165, arch=.020, pik=.8, tilt=-.015, lift=-.085, thick=.95, x0=.08, x1=.51),
 'mohnataya': dict(z=.128, arch=.034, pik=1.1, tilt=.0, lift=-.045, thick=1.45, len=1.7, x0=.08, x1=.54),
 'perelom': dict(z=.120, arch=.066, pik=1.7, tilt=.0, lift=-.040, thick=1.0, x0=.09, x1=.53),
 'redkaya': dict(z=.145, arch=.030, pik=1., tilt=.005, lift=-.025, thick=.50, x0=.13, x1=.45),
 'sroslaya': dict(z=.118, arch=.034, pik=1.2, tilt=.012, lift=-.030, thick=1.2, x0=.035, x1=.50),
}
BROV = dict(r_bak='perelom', m_dervis_1='mohnataya', m_dervis_2='pryamaya', m_dervis_3='duga', m_asiq_1='mohnataya', m_asiq_2='redkaya', m_asiq_3='pokataya', m_xanende_1='perelom', m_xanende_2='duga', m_xanende_3='pryamaya', m_axund_1='mohnataya', m_axund_2='sroslaya', m_axund_3='redkaya',
            m_xettat_1='pokataya', m_xettat_2='pryamaya', m_xettat_3='redkaya', m_alim_1='duga', m_alim_2='perelom', m_alim_3='mohnataya',
            r_kar='pokataya', r_qub='pryamaya', r_shk='mohnataya', r_shr='redkaya', r_gan='mohnataya', r_geo='duga', r_qaj='perelom', r_eri='duga', r_tal='sroslaya', r_urm='pryamaya', p_ge_02='pokataya', p_ru_09='redkaya', p_az_09='perelom', p_az_25='duga', p_ir_07='pryamaya', p_az_17='duga', p_ir_04='mohnataya', p_az_04='pokataya', r_rus_2='redkaya', g_rus_1='pryamaya')


def brov(C, pid, k=1.):   # выражение поднимало всем одну и ту же бровь: от него остаётся четверть
    f_ = BROV.get(pid) or list(BROVI)[sum(map(ord, pid)) % 7]; C['brow'] = {**BROVI[f_], 'asym': 0}; C['brow']['thick'] *= k; [C['P'].update({q: v * .25}) for q, v in C['P'].items() if q.startswith('X:eyebrows')]; return C


CHERTY = {   # свой череп там, где судья увидел одного человека дважды
 'm_xanende_1': dict(hsquare=.6, hwide=.4, nvol=.5, nwide=.35, cvol=.3, chw=.5, lipl=.35),
 'm_xanende_2': dict(hlong=.5, hnarrow=.4, nlong=.35, hump=.5, chtri=.4, esc=.35, earw=.3),
 'm_xanende_3': dict(hround=.5, nshort=.3, ntipw=.5, ebag=.5, cvol=.5, ndbl=.3),
 'm_asiq_2': dict(hdiam=.5, cbone=.5, nup=.35, nconc=.3, chcleft=.4, mw=.3),
 'm_axund_1': dict(hlong=.6, hnarrow=.4, hump=.7, ndown=.5, ebag=.6, fhh=.4, **{'cvol-': .6}),
 'm_axund_2': dict(hsquare=.7, hwide=.5, nvol=.6, nwide=.4, cbone=.3, bdown=.2),
 'm_axund_3': dict(hround=.7, hfat=.5, nshort=.45, nup=.2, cvol=.6, chh=.2, esc=.3),
 'm_alim_2': dict(hoval=.5, nnarrow=.4, hump=.35, fhh=.4, chprom=.3, **{'mw-': .2}),
 'm_alim_3': dict(hinv=.5, nlong=.4, ndown=.5, ebag=.5, **{'cvol-': .6}),
}


def cherty(C, pid):
    from people import ALIAS
    F = CHERTY.get(pid)
    if not F: return C
    for k in [k for k in C['P'] if k.startswith(('nose/', 'head/head-', 'LR:cheek/', 'chin/', 'forehead/'))]: C['P'][k] *= .2
    for k, v in F.items(): C['P'][ALIAS[k]] = v
    return C


def utochnit(C, rem=''):   # общее для мастеров и правителей: кожа, волос прядями, ровные рот и глаза
    C.update(bezrta=1, rovno=.5, blik=.24, mat=.20, nosok=0)   # кожа матовая (ТЗ 6.5: шероховатость не ниже 0,55), складка у носа без красного
    C['P'] = {k: v for k, v in C['P'].items() if not k.startswith(('asym/asym-mouth', 'asym/asym-jaw', 'asym/asym-eye'))}   # рот съезжал вбок, глаза врозь
    if not C['hair'].get('len'):   # безбородые: низ лица уже, скулы, складка у носа, щетина; улыбка не поджата
        Q = C['P']; cap = lambda k, v: Q.update({k: min(Q.get(k, 0), v)}); old = C['years'] >= 30; cap('mouth/mouth-scale-horiz-decr', .25); cap('mouth/mouth-angles-up', .7); cap('LR:cheek/cheek-trans-up', .5); cap('X:mouth-corner-puller', .3); cap('head/head-round', .2); cap('head/head-fat-incr', .1); cap('LR:cheek/cheek-volume-incr', .1); cap('chin/chin-width-incr', .1); cap('mouth/mouth-dimples-in', .2)
        for k, v in (('chin/chin-width-decr', .45), ('LR:cheek/cheek-bones-incr', .65), ('LR:cheek/cheek-volume-decr', .45 if old else .25), ('chin/chin-prominent-incr', .4), ('head/head-fat-decr', .35)): Q[k] = max(Q.get(k, 0), v)
        C['naso'] = 6 if old else 2; C['hair']['stubble'] = .55 if old else .30
    if rem == 'asiq': C['P'].update({k: .04 for k in ('X:eye-left-opened-up', 'X:eye-right-opened-up')}); C['eye'] = 'brown'
    C['volos'] = 1; C['hair']['var'] = .55; B_ = C['brow']; B_.update(thick=min(B_.get('thick', 1.), 1.), asym=0, lift=min(B_.get('lift', .03), 0), arch=min(B_.get('arch', .06), .055), x1=.50)   # бровь ровная, без нити к виску
    for k in ('c', 'b'):   # чёрный волос чуть светлее: иначе пряди сливаются в пятно
        if C['hair'].get(k) in (BLACK, DBROWN): C['hair'][k] = {BLACK: '211812', DBROWN: '2c1e15'}[C['hair'][k]]
    if C['dress'].get('stoyka'): C['dress']['shirt_top'] = 6.2 if C['dress'].get('odin') else 6.56   # рубаха торчала обрывками из-под стойки
    C.setdefault('soft', .5); return C


def spec_of(pid):
    from people import spec
    pe, face, y, ex, ov, L = P[pid]; rem = pid.split('_')[1]; ex = VYRAZ.get(rem, ex); ov = dict(ov); C = spec(pid, pe, face, y, 'poet', ex, idn=6, idw=(.35, .8), **ov); C['v4'] = 1
    if rem == 'alim': [C['P'].pop(k, 0) for k in ('X:eyebrows-left-down', 'X:eyebrows-right-down', 'mouth/mouth-angles-down')]
    for k, v in NRAV[rem].items(): C['P'][k] = C['P'].get(k, 0) + v
    C['P'].update({k: 0 for k in ('X:eye-left-closure', 'X:eye-right-closure')})
    for k in ('X:mouth-compression', 'mouth/mouth-angles-down'): C['P'][k] = C['P'].get(k, 0) * (.15 if C['years'] > 40 else .5)   # поджатые губы вспухали у носа
    import people as _p; hk = _p.ALIAS['hold']; C['P'][hk] = 0; C['naso'] = 0; C['nosok'] = 1. if C['years'] > 40 else 0; C['flush'] = .45; C['wr'] = min(C.get('wr', 1.), .9) if C['years'] > 40 else C.get('wr', 1.)   # складка у носа: у стариков вспухала валиком
    if C['years'] > 40 and C['hair'].get('len', 0) > .25: C['hair']['cheek'] = max(C['hair'].get('cheek', 0), .09)
    if rem == 'axund': C['brow'] = {**C.get('brow', {}), 'tilt': .06, 'z': .135, 'lift': .045}
    if rem == 'asiq': C['brow'] = {**C.get('brow', {}), 'tilt': -.01, 'z': .20, 'arch': .10, 'lift': .0}; [C['P'].update({k: .06}) for k in ('X:eye-left-slit', 'X:eye-right-slit')]
    if rem in ('alim', 'xanende'): C['brow'] = {**C.get('brow', {}), 'tilt': .0, 'z': .185, 'arch': .085}
    if 'head' in ov['hair']: C['hair']['head'] = ov['hair']['head']
    utochnit(C, rem); cherty(C, pid); brov(C, pid); C['pory'] = 1. if C['years'] > 30 else .8; return C, L


if __name__ == '__main__':
    from mh import WS
    if sys.argv[1] == '--card':
        import post; from PIL import Image
        D = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); mf = os.path.join(D, 'manifest.json'); E = json.load(open(mf))
        for pid in sys.argv[2:] or P:
            f = f'{WS}/out/{pid}.jpg'
            if not os.path.exists(f): continue
            p = os.path.join(D, pid + '.jpg'); im = Image.open(f); q = im.width // 160; post.save_card(im.crop((q, q * 5 // 4, im.width - q, im.height - q * 5 // 4)), p, (300, 375), 86); E = [m for m in E if m['id'] != pid] + [dict(id=pid, people=P[pid][0], face=P[pid][1], age=P[pid][2], role=pid.split('_')[1], expr=VYRAZ.get(pid.split('_')[1], P[pid][3]), ruler=None, name=None)]; print(pid, os.path.getsize(p) // 1024, 'KB')
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    import khan, post
    from mh import eyes
    pid = sys.argv[1]; lo = 'lo' in sys.argv; C, L = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/{pid}.png'
    M = khan.Man(C, seed).build(); veshi(M, L); fc = M.shoot(png, *((360, 450, 24) if lo else (720, 900, 40))); post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
