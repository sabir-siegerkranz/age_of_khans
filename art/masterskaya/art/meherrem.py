"""Məhərrəm: изразцовый портал мечети в сумерках, чёрные знамёна, медный алам-пятерня, свечи, чаша воды. Узоры: tex_meherrem.py.
python meherrem.py meherrem 720 405 8 [экспозиция или -] [проход/всего] -> ev_meherrem.png"""
import os
_m = os.path.dirname(os.path.abspath(__file__)) + '/'; _p = open(_m + 'pole.py').read()
def pyaternya(x, y, z, s, m, zol):   # навершие: плоская литая ладонь, пять пальцев, чеканный круг в ладони
    V, F = [], []
    def kap(a, b, r0, r1, t=.26):   # палец: плоская капсула
        n, k = 22, 20; a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); e = np.array((-d[1], d[0])); i0 = len(V); L = np.linalg.norm(b - a)
        for i in range(n + 1):
            u = -1 + 2 * i / n; c = a + d * ((u + 1) / 2 * (L + r0 + r1) - r0); r = (r0 + (r1 - r0) * (i / n)) * max(1e-3, 1 - abs(u) ** (2 * (L / (r0 + r1) + 1.0))) ** .5
            for j in range(k): w = 2 * math.pi * j / k; q = c + e * r * math.cos(w); V.append((q[0], .034 * (r / .05) ** .5 * math.sin(w) * (t / .34), q[1]))
        for i in range(n):
            for j in range(k): F.append((i0 + i * k + j, i0 + i * k + (j + 1) % k, i0 + (i + 1) * k + (j + 1) % k, i0 + (i + 1) * k + j))
        F.append(tuple(i0 + j for j in range(k))[::-1]); F.append(tuple(i0 + n * k + j for j in range(k)))
    kap((0, .10), (0, .30), .150, .165); kap((0, .0), (0, .12), .075, .10)
    for a, b, r in (((-.122, .36), (-.165, .66), .040), ((-.042, .38), (-.055, .76), .043), ((.040, .38), (.052, .74), .042), ((.118, .36), (.155, .62), .037), ((.10, .17), (.275, .40), .043)): kap(a, b, r * 1.08, r * .80)
    o = ob('pyat', V, F, m, None, True); g = o.modifiers.new('r', 'REMESH'); g.mode = 'VOXEL'; g.voxel_size = .007; g.use_smooth_shade = True; g = o.modifiers.new('s', 'SMOOTH'); g.iterations = 6; o.location = (x, y, z); o.scale = (s, s, s)
    yy = y - .046 * s; [ring(x, yy, z + .24 * s, R * s, .0062 * s, zol, (math.pi / 2, 0, 0)) for R in (.105, .060)]; [sph(x + .083 * s * math.cos(a), yy, z + .24 * s + .083 * s * math.sin(a), .010 * s, zol) for a in [k * math.pi / 6 for k in range(12)]]; sph(x, yy + .008 * s, z + .24 * s, .034 * s, D.materials['biryuza'], 1)
    for a, b, r in (((-.122, .36), (-.165, .66), .040), ((-.042, .38), (-.055, .76), .043), ((.040, .38), (.052, .74), .042), ((.118, .36), (.155, .62), .037)):   # литьё, а не живая рука: пояски и камень на каждом пальце
        for f in (.22, .52, .80): px, pz = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f; o = ring(x + px * s, y, z + pz * s, r * (1.06 - .22 * f) * s, .0062 * s, zol, (0, math.atan2(b[0] - a[0], b[1] - a[1]), 0)); o.scale = (1, .86, 1.3)
        px, pz = a[0] + (b[0] - a[0]) * .37, a[1] + (b[1] - a[1]) * .37; sph(x + px * s, y - .030 * s, z + pz * s, .013 * s, D.materials['biryuza'], 1)
    [sph(x + .150 * s * math.sin(t), y - .030 * s, z + .24 * s - .150 * s * math.cos(t), .0085 * s, zol) for t in np.linspace(-1.9, 1.9, 21)]
def drevko(x, y, z1, m, med, zol, r=.019):   # древко с медными яблоками и втулкой под навершие
    rod((x, y, 0), (x, y, z1), r, m); lathe([(0, -.16), (.024, -.15), (.030, -.13), (.022, -.11), (.060, -.075), (.066, -.045), (.050, -.015), (.026, 0), (.034, .02), (.024, .04), (0, .04)], x, y, z1, med, 1, 48); [ring(x, y, z, r + .002, .006, zol) for z in np.linspace(.25, z1 - .25, 5)]
def stag(x, y, zt, w, h, m, med, zol, bh, seed):   # хоругвь: чёрный шёлк на поперечине, складки книзу глубже, низ углом, золотая бахрома
    nu, nv = 110, 90; u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); L_ = h * (.80 + .20 * (1 - np.abs(2 * u - 1))); f = .008 + .028 * v; X = x + (u - .5) * w * (1 - .07 * v) + .012 * np.sin(v * 5 + seed); Yy = y - .03 - f * np.sin(u * 6.28 * 3.2 + seed + .9 * np.sin(v * 2.6)) - .012 * np.sin(v * 7 + u * 5); Zz = zt - v * L_ - .018 * np.sin(u * math.pi) * (1 - v)
    o = setka('stag', np.stack([X, Yy, Zz], -1), m, None, False); l = np.zeros(len(o.data.loops), int); o.data.loops.foreach_get('vertex_index', l); (o.data.uv_layers.active or o.data.uv_layers.new()).data.foreach_set('uv', np.stack([u.ravel()[l], 1 - v.ravel()[l]], -1).ravel()); g = o.modifiers.new('s', 'SOLIDIFY'); g.thickness = .005
    rod((x - w / 2 - .07, y, zt + .01), (x + w / 2 + .07, y, zt + .01), .014, zol); [sph(x + s * (w / 2 + .08), y, zt + .01, .028, med) for s in (-1, 1)]
    for i in range(0, nu, 1): p = (X[i, -1], Yy[i, -1], Zz[i, -1]); curve([p, (p[0] + .003 * math.sin(i * 2.3), p[1], p[2] - .03), (p[0] + .005 * math.sin(i * 1.7), p[1] - .003, p[2] - .065)], .0028, bh, res=1)
    for s in (-1, 1): q = x + s * (w / 2 + .05); lathe([(0, -.17), (.020, -.165), (.022, -.06), (.010, -.045), (.016, -.03), (0, -.015)], q, y - .01, zt - .04, bh, 1, 24); rod((q, y - .01, zt - .06), (q, y, zt + .01), .003, zol)
def meherrem():
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.0, -5.6, 1.85), (.0, 1.5, 1.20), 38, 6.5; Y = 1.75
    zol = mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1); med = mat('latun', (222, 146, 74), .24, 1, .3, 26, .22); bir = mat('biryuza', (18, 112, 122), .16, 0, .25, 9, .3); oreh = derevo('oreh', (120, 62, 32), (50, 24, 14)); bh = mat('bahz', (214, 158, 70), .5, .3, 0, 1, .2)
    if 'bone' not in D.materials: mat('bone', (236, 222, 190), .5, 0, 0, 1, 0, None, .3)
    zs_ = imat('shelk', 'meherrem/znamya.png', .48, .12, 1.25); sk = imat('skat', 'meherrem/skatert.png', .55, .12, 1.2)
    for m in (zs_, sk): m.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = .35
    quad([(-7, -6, -.004), (8, -6, -.004), (8, 9, -.004), (-7, 9, -.004)], kirpich('most', (176, 112, 76), (142, 86, 62), (84, 58, 46), 1, .5, .30, .22, 'XY', .9))
    X0, w, zs, k, st = -2.52, 1.72, 1.62, .46, .60; xm = X0 + w / 2; pl = imat('plitka', 'sirvan/plitka.png', .16, .2, 1.05); ot = imat('otkos', 'sirvan/plitka.png', .2, .15, .9); prolyot(Y - .10, X0, w, zs, 2.66, pl, .55, ot, bir, st, st, k)
    a, b = X0 - st, X0 + w + st; iz = imat('dado', 'baku/dado.png', .18, .35, 1.1); quad([(a, Y - .10, 2.66), (b, Y - .10, 2.66), (b, Y - .10, 3.14), (a, Y - .10, 3.14)], iz, ((0, 0), (1.08, 0), (1.08, 1), (0, 1))); [box(a - .05, Y - .16, z, b + .05, Y, z + .045, bir, .01) for z in (2.635, 3.13)]; [box(x - .04, Y - .16, 0, x + .04, Y + .02, 3.6, bir, .012) for x in (a, b)]; [curve([(x, Y - .166, 0), (x, Y - .166, 3.6)], .006, zol) for x in (a, b)]
    fr = imat('friz', 'baku/frieze.png', .2, .3, 1.1); [quad([(p, Y - .115, 0), (q, Y - .115, 0), (q, Y - .115, .20), (p, Y - .115, .20)], fr, ((0, 0), (.32, 0), (.32, 1), (0, 1))) for p, q in ((a, X0), (X0 + w, b))]; quad([(a, Y - .105, 3.17), (b, Y - .105, 3.17), (b, Y - .105, 3.9), (a, Y - .105, 3.9)], pl, ((0, 0), (2.6, 0), (2.6, .66), (0, .66)))
    sten = kirpich('nst', (206, 142, 88), (176, 108, 66), (116, 82, 58), 1, .5, .24, .070); arkada(Y, b + .26, 3, 1.06, .32, 1.62, 5, sten, .24, None, bir, .50); arkada(Y, a - 1.28, 1, 1.0, .22, 1.62, 5, sten, .24, None, bir, .50)
    for i in range(3): x = b + .26 + 1.38 * i; quad([(x, Y + .22, .04), (x + 1.06, Y + .22, .04), (x + 1.06, Y + .22, 2.20), (x, Y + .22, 2.20)], imat('pan%d' % i, 'baku/' + ('panel.png', 'panel2.png')[i % 2], .45, .25, 1.))
    n_ = D.materials.new('dvor'); n_.use_nodes = True; t = n_.node_tree; im = t.nodes.new('ShaderNodeTexImage'); im.image = D.images.load(H0 + 'meherrem/dvor.png'); e = t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = 1.05; t.links.new(im.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], t.nodes['Material Output'].inputs[0]); s = 1.58; yn = 4.5; xn = CAM[0] + (xm - CAM[0]) * (yn - CAM[1]) / (Y - CAM[1]); quad([(xn - s, yn, -.12), (xn + s, yn, -.12), (xn + s, yn, 2 * s - .12), (xn - s, yn, 2 * s - .12)], n_)
    # чёрное полотнище провисает под поясом портала
    quad([(b + .05, Y - .03, 2.40), (4.6, Y - .03, 2.40), (4.6, Y - .03, 2.84), (b + .05, Y - .03, 2.84)], iz, ((0, 0), (1.75, 0), (1.75, 1), (0, 1))); [box(b, Y - .07, z, 4.6, Y, z + .04, bir, .01) for z in (2.37, 2.84)]
    N = 3
    for x0, W_, yf in [(X0 - .42 + i * (w + .84) / N, (w + .84) / N, Y - .16) for i in range(N)] + [(b + .10 + i * 1.38, 1.38, Y - .05) for i in range(3)]:
        u, v = np.meshgrid(np.linspace(0, 1, 50), np.linspace(0, 1, 30), indexing='ij'); d_ = np.sin(u * math.pi); P = np.stack([x0 + u * W_, yf - .035 * np.sin(v * 19) * (.3 + d_) - .04 * d_, (2.64 if yf < Y - .1 else 2.40) - .05 * v - d_ * (.05 + .25 * v)], -1); o = setka('fest', P, zs_, None, False); l = np.zeros(len(o.data.loops), int); o.data.loops.foreach_get('vertex_index', l); (o.data.uv_layers.active or o.data.uv_layers.new()).data.foreach_set('uv', np.stack([.16 + .68 * u.ravel()[l], .30 - .295 * v.ravel()[l]], -1).ravel()); curve([tuple(p + np.array((0, -.006, -.004))) for p in P[:, -1]], .009, zol)
    for i in range(N + 1): x = X0 - .42 + i * (w + .84) / N; sph(x, Y - .20, 2.62, .045, med); lathe([(0, -.26), (.030, -.25), (.030, -.09), (.014, -.07), (.022, -.045), (0, -.02)], x, Y - .20, 2.60, bh, 1, 24)
    # знамёна по сторонам портала, пятерня над каждым поменьше; главный алам в проёме на фоне неба
    for i, x in enumerate((X0 - .27, X0 + w + .30)): drevko(x, 1.20, 2.32, oreh, med, zol); stag(x, 1.17, 2.16, .62, 1.62, zs_, med, zol, bh, 1.3 + i * 2); pyaternya(x, 1.20, 2.35, .42, med, zol); lathe([(0, 0), (.15, 0), (.16, .03), (.09, .07), (.05, .16), (.06, .20), (.03, .22), (0, .22)], x, 1.20, 0, med, 1, 56)
    x = xm; drevko(x, 1.02, 1.42, oreh, med, zol, .024); pyaternya(x, 1.02, 1.45, .78, med, zol); q = random.Random(4)
    for i in range(9):   # ленты на аламе: чёрные, зелёная, багряная
        a_ = i * .70; c_ = [mat('len%d' % i, c, .55, 0, .1, 30, .15) for c in ((20, 19, 26), (24, 92, 62), (20, 19, 26), (136, 22, 32))[i % 4:i % 4 + 1]][0]; h_ = q.uniform(.45, .66); r = np.linspace(0, 1, 26); R_ = .045 + .13 * r ** .8; X = x + R_ * math.cos(a_) * 1.2; Yy = 1.02 + R_ * math.sin(a_) * .7 + .012 * np.sin(r * 9 + i); Zz = 1.30 - h_ * r; P = np.stack([np.stack([X + s * .020 * (-math.sin(a_) + .5), Yy + s * .02 * math.cos(a_), Zz], -1) for s in (-1, 0, 1)], 1); setka('lenta', P, c_, None, False)
    # низкий стол под чёрной узорной скатертью: чаша воды, свечи, розовая вода
    xa, xb, ya, yb, zt = x - .74, x + .74, .30, .90, .44; nu, nv = 150, 70; u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); L_ = .42; s_ = v * (L_ + yb - ya); vis = np.clip((L_ - s_) / L_, 0, 1); X = xa + u * (xb - xa) + (u - .5) * .10 * vis; Yy = np.where(s_ < L_, ya - .02 - .045 * vis * (1 + np.sin(u * 46 + np.sin(u * 9))) * .8, ya + s_ - L_); Zz = np.where(s_ < L_, zt - L_ + s_, zt); o = setka('skatert', np.stack([X, Yy, Zz], -1), sk, None, False); l = np.zeros(len(o.data.loops), int); o.data.loops.foreach_get('vertex_index', l); (o.data.uv_layers.active or o.data.uv_layers.new()).data.foreach_set('uv', np.stack([u.ravel()[l], .68 * v.ravel()[l]], -1).ravel())
    box(xa + .01, ya + .01, .0, xb - .01, yb, zt - .012, oreh)
    for i in range(nu): p = (X[i, 0], Yy[i, 0], Zz[i, 0]); curve([p, (p[0], p[1] - .004, max(.006, p[2] - .03))], .003, bh, res=1)
    lathe([(0, 0), (.10, 0), (.105, .012), (.05, .035), (.045, .055), (.13, .085), (.215, .15), (.235, .205), (.245, .21), (.228, .212), (.20, .15), (.12, .10), (0, .09)], x, .55, zt, med, 1, 72); va = mat('voda', (26, 74, 84), .03, 0, .12, 14, .1); n = 48; ob('vod', [(x, .55, zt + .188)] + [(x + .217 * math.cos(2 * math.pi * i / n), .55 + .217 * math.sin(2 * math.pi * i / n), zt + .188) for i in range(n)], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], va)
    for dx, dy, h in ((-.56, .22, .15), (-.40, .38, .24), (-.38, .12, .10), (.40, .36, .22), (.56, .20, .16), (.37, .10, .11)): lathe([(0, 0), (.060, 0), (.066, .012), (.046, .012), (.022, .020), (.022, .032), (0, .032)], x + dx, dy + .30, zt, med, 1, 40); candle(x + dx, dy + .30, zt + .022, h, .0165, 3.2)
    # перед столом: два ковра, высокие подсвечники, кувшин
    kover(xm + .10, -.16, 0, 2.60, 1.10, imat('kv1', 'sirvan/carpet1.png', .95, .5, 1.3), .02, 0, .003); kover(1.55, .45, 0, 2.5, 1.25, imat('kv2', 'baku/gel2.png', .95, .5, 1.1), -.03, 0, .003, 1, 5)
    for sx, h in ((-.93, .74), (.98, .74)): shamdan(xm + sx, .16, 0, h, med, 1.35, 9, .20)
    KV = [(0, 0), (.062, 0), (.066, .010), (.040, .030), (.034, .045), (.072, .085), (.098, .140), (.092, .195), (.052, .245), (.028, .285), (.024, .340), (.034, .352), (.026, .362), (.030, .392), (.040, .405), (.034, .404), (.022, .380)]; do = set(D.objects); lathe(KV, 0, 0, 0, cop, 1, 72); curve([(.072, -.035, .13), (.13, -.062, .17), (.145, -.07, .26), (.175, -.085, .315), (.2, -.097, .325)], .0105, cop, taper=lambda t: 1.5 - .8 * t); curve([(-.025, .013, .375), (-.075, .035, .365), (-.095, .044, .28), (-.075, .035, .19)], .0070, cop); vmeste(do, (xm + .62, .02, .014), (0, 0, .1), 1.05)
    lathe(BOWL, xm + .24, -.10, .014, cer, .55, 64); ob('vod2', [(xm + .24, -.10, .085)] + [(xm + .24 + .083 * math.cos(2 * math.pi * i / n), -.10 + .083 * math.sin(2 * math.pi * i / n), .085) for i in range(n)], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], va)
    # лампы в проёме и справа у ниш
    for dx in (-.50, .50): svetilnik(xm + dx, Y - .02, 1.66, .075, med, zol, 2.4, 6)
    svetilnik(b + .10, Y - .40, 1.72, .09, med, zol, 3.6, 9); svetilnik(b + 1.48, Y - .40, 1.72, .09, med, zol, 3.6, 6)
    # сумерки: тёплый свет спереди слева, холодное небо, отблеск двора
    solnce((.55, .74, -.36), 1.5, (1, .66, .42), .05); myagko(-2.6, -2.5, 2.3, 110, .5, (1, .76, .50)); myagko(-.9, -2.0, 1.2, 22, .4, (1, .74, .48)); prozhektor((xm + 1.1, -1.6, 2.5), (xm, 1.02, 1.75), 85, .5, (1, .78, .52), .2, .7); myagko(xm, 2.9, 1.7, 26, .5, (1, .56, .34))
    myagko(-1.2, -2.6, .9, 30, .5, (1, .76, .52)); myagko(1.5, -1.4, 1.6, 22, .5, (1, .74, .50))
    nebo(((0, (226, 140, 110)), (.25, (150, 104, 140)), (.6, (72, 74, 130)), (1, (44, 52, 100))), (190, 130, 150), .42); return dict(exp=.35, f=9, ten=.70, verh=.06)
_i = _p.index("E_ = globals()[NAME]()"); _src = _m + 'meherrem.py'
if 'NAME' not in globals(): exec(compile(_p[:_i] + "exec(open(H0 + 'mugam.py').read()); _d = open(_src).read(); exec(_d[_d.index('def pyaternya'):_d.index('_i = _p.index')])\n" + _p[_i:], 'pole', 'exec'))
