# Зал ширванского хана, divanxana: белый резной гипс, свод-звезда с фонарём, глухая стена за ханом, шебеке слева, камин с острым колпаком справа от хана. Знание: znaniya/sirvan.md. Запуск: python3 tex_sirvan.py; HALL=hall_sirvan.py python3 ../lyudi/dvor/divan.py 720 405 6 proba.png
# MESTNOE=0 — без местных вещей (шёлк, лахичская медь, кольчуга, ширванский ковёр): зал для дворов, у которых своего ещё нет
import os, sys
import numpy as np
_h = open(HERE + 'hall_baku.py').read(); _a = open(HERE + 'hall.py').read(); exec(compile(_a[_a.index('\n') + 1:_a.index("if mode=='hall'")], 'hall', 'exec')); H0 = HERE; HERE = HERE + 'sirvan/'; SVOE = os.environ.get('MESTNOE', '1') != '0'
R, B, Z = 4.1, 6.3, 2.45; Y0_ = 1.9; YC, LY = (B + Y0_) / 2 + .0, (B - Y0_) / 2   # свод над квадратом 8,2 × 8,2
gs = mat('gips', (226, 218, 200), .88, 0, .25, 5, .07); gs2 = mat('gips2', (236, 229, 212), .85, 0, .2, 9, .06); st, st2 = gs, gs2; wine = mat('vwine', (132, 24, 52), .55, 0, .4, 60, .22); ind = mat('vind', (30, 46, 98), .85, 0, .4, 60, .22); gold = mat('vgold', (196, 150, 66), .6, 0, .4, 60, .22); krem = mat('vkrem', (222, 206, 170), .8, 0, .4, 60, .15); far = mat('farf', (226, 230, 230), .18, 0, .1, 9, .06); sin_ = mat('sin', (40, 72, 138), .22, 0, .2, 14, .25); ser = mat('serb', (196, 196, 190), .25, 1, .2, 40, .1)
exec(compile(_h[_h.index('def ARC('):_h.index('def arched(')], 'baku', 'exec'))
BK = lambda u, d, z: (u, B + d, z); LF = lambda u, d, z: (-R - d, u, z); RT = lambda u, d, z: (R + d, u, z)
def rezba(n, f, k=1., rep=None):   # резьба: рисунок рельефом, в глубине тень теплее
    a = imat(n, f, .9, 0); t = a.node_tree; b = t.nodes['Principled BSDF']; im = [q for q in t.nodes if q.type == 'TEX_IMAGE'][0]; im.image.colorspace_settings.name = 'Non-Color'; bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .9; bp.inputs['Distance'].default_value = .022 * k; rp = t.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .28; rp.color_ramp.elements[0].color = lin((172, 156, 132)); rp.color_ramp.elements[1].position = .85; rp.color_ramp.elements[1].color = lin((238, 231, 214))
    t.links.new(im.outputs[0], bp.inputs['Height']); t.links.new(im.outputs[0], rp.inputs[0]); t.links.new(rp.outputs[0], b.inputs['Base Color']); t.links.new(bp.outputs[0], b.inputs['Normal'])
    if rep: uv = t.nodes.new('ShaderNodeTexCoord'); mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (rep, rep, 1); t.links.new(uv.outputs['Object'], mp.inputs[0]); t.links.new(mp.outputs[0], im.inputs[0])
    return a
pn = rezba('pn', 'panel.png', 1.1); fz = rezba('fz', 'friz.png'); 
def raspisnoy():   # поле свода: белый гипс с росписью, вдоль рёбер полоса плитки; граница — по расстоянию до ребра (атрибут d)
    a = D.materials.new('rs'); a.use_nodes = True; t = a.node_tree; N, L = t.nodes.new, t.links.new; b = t.nodes['Principled BSDF']; uv = N('ShaderNodeTexCoord'); IM = []
    for f, k in (('rospis.png', .95), ('plitka.png', 1.9), ('setka.png', .95)):
        mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (k, k, 1); L(uv.outputs['Object'], mp.inputs[0]); i = N('ShaderNodeTexImage'); i.image = D.images.load(HERE + f); L(mp.outputs[0], i.inputs[0]); IM.append(i)
    IM[2].image.colorspace_settings.name = 'Non-Color'; at = N('ShaderNodeAttribute'); at.attribute_name = 'd'; r = N('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; E = r.color_ramp.elements; E[0].position = 0; E[0].color = (1, 1, 1, 1); E[1].position = PL1; E[1].color = (0, 0, 0, 1); L(at.outputs['Fac'], r.inputs[0])
    x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L(r.outputs[0], x.inputs[0]); L(IM[0].outputs[0], x.inputs[6]); L(IM[1].outputs[0], x.inputs[7]); L(x.outputs[2], b.inputs['Base Color']); g = N('ShaderNodeMapRange'); g.inputs['To Min'].default_value = .88; g.inputs['To Max'].default_value = .25; L(r.outputs[0], g.inputs['Value']); L(g.outputs[0], b.inputs['Roughness']); p = N('ShaderNodeBump'); p.inputs['Strength'].default_value = .25; p.inputs['Distance'].default_value = .010; L(IM[2].outputs[0], p.inputs['Height']); L(p.outputs[0], b.inputs['Normal']); return a
PL0, PL1 = .30, .50; rs = raspisnoy()
def bx(T, u0, u1, d0, d1, z0, z1, m, b=.01): p, q = T(u0, d0, z0), T(u1, d1, z1); return box(*[min(x, y) for x, y in zip(p, q)], *[max(x, y) for x, y in zip(p, q)], m, b)
def plosk(T, u0, u1, z0, z1, m, uv=((0, 0), (1, 0), (1, 1), (0, 1)), d=-.012): return quad([T(u0, d, z0), T(u1, d, z0), T(u1, d, z1), T(u0, d, z1)], m, uv)
def ZUB(ul, ur, zs, zt, n=70): m, w = (ul + ur) / 2, (ur - ul) / 2; return [(m - w * r * math.cos(t), zs + (zt - zs) * r * math.sin(t) ** .8) for t in [i / n * math.pi for i in range(n + 1)] for r in (.90 + .10 * abs(math.sin(5 * t)) ** .6,)]   # зубчатая арка
def truba(P, r, m, cyc=False):
    cu = D.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; s = cu.splines.new('POLY'); s.points.add(len(P) - 1); s.use_cyclic_u = cyc
    for i, p in enumerate(P): s.points[i].co = (*p, 1)
    cu.materials.append(m); o = D.objects.new('t', cu); sc.collection.objects.link(o); return o
def nisha(T, a0, a1, z0, z1, ul, ur, zb, zs, zt, dep):   # кусок стены с нишей под зубчатой аркой
    P = ZUB(ul, ur, zs, zt); ul, ur = P[0][0], P[-1][0]; Q = [(ul, zb)] + P + [(ur, zb)]; n = len(P); f = lambda *p: quad([T(u, 0, z) for u, z in p], gs); f((a0, z0), (ul, z0), (ul, z1), (a0, z1)); f((ur, z0), (a1, z0), (a1, z1), (ur, z1)); f((ul, z0), (ur, z0), (ur, zb), (ul, zb)); g_ = np.linspace(ul, ur, 90); pu, pz = np.array(P).T; zu = [max([pz[i] + (pz[i + 1] - pz[i]) * (x - pu[i]) / (pu[i + 1] - pu[i]) for i in range(n - 1) if pu[i + 1] != pu[i] and min(pu[i], pu[i + 1]) <= x <= max(pu[i], pu[i + 1])] or [zs]) for x in g_]; ob('nad', [T(float(u), 0, float(z)) for u, z in zip(g_, zu)] + [T(float(u), 0, z1) for u in g_], [(i, i + 1, 91 + i, 90 + i) for i in range(89)], gs); k = len(Q)
    ob('otk', [T(u, 0, z) for u, z in Q] + [T(u, dep, z) for u, z in Q], [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], gs2); plosk(T, ul - .1, ur + .1, zb - .05, zt + .05, mat('dno', (52, 92, 124), .9, 0, .3, 7, .25), d=dep); truba([T(u, -.012, z) for u, z in Q], .020, gs2); m = (ul + ur) / 2; truba([T(m + (u - m) * 1.14, -.008, zs + (z - zs) * 1.16 if z > zs else z) for u, z in Q], .011, gs2)
def stena(T, u0, u1, n, posuda=1, pust=()):   # гладкий низ, резные панели, полка rəf, ниши с зубчатой аркой, пояс
    w = (u1 - u0) / n; plosk(T, u0, u1, 0, 1.72, gs, d=0)
    for i in range(n):
        a = u0 + i * w; m = a + w / 2
        if i not in pust: h = min(w * .44, .46); plosk(T, m - h, m + h, .40, 1.57, pn); bx(T, m - h - .03, m + h + .03, -.03, .0, .36, .40, gs2, .006)
        nisha(T, a, a + w, 1.72, Z, m - w * .36, m + w * .36, 1.79, 2.02, 2.32, .26)
        if posuda and i not in pust: (lathe((JUG, POT, BOWL, JUG)[(i * 3 + posuda) % 4], *T(m, .06, 0)[:2], 1.80, (bra, far, cop, krem)[(i + posuda) % 4], (.56, .80, 1.0, .56)[(i * 3 + posuda) % 4]))
    bx(T, u0, u1, -.15, 0, 1.72, 1.77, gs2, .012); plosk(T, u0, u1, 1.60, 1.71, fz, ((0, 0), ((u1 - u0) / .88, 0), ((u1 - u0) / .88, 1), (0, 1))); plosk(T, u0, u1, Z - .10, Z, fz, ((0, 0), ((u1 - u0) / 1.04, 0), ((u1 - u0) / 1.04, 1), (0, 1))); bx(T, u0, u1, -.05, 0, .24, .28, gs2, .008)
# ---- свод: поверхность, восьмиконечная звезда рёбрами {8/3}, меньшая звезда внутри, фонарь
ZV, RF = .58, .46   # подъём свода и радиус фонаря
_g = np.linspace(-1, 1, 801); WV = lambda u: np.asarray(u) * (1 + 1.7 * np.clip(-np.asarray(u), 0, 1) ** 2); UW = lambda y: np.interp((np.asarray(y) - YC) / LY, WV(_g), _g)   # ближняя половина плавно вытянута за камеру: в свод смотрим изнутри
def hv(x, y): r = (np.abs(x / R) ** 3.2 + np.abs(UW(y)) ** 3.2) ** (1 / 3.2); return Z + ZV * np.clip(1 - r ** 2.1, 0, 1) ** .72
def kv(a, k=1.): c, s = math.cos(a), math.sin(a); q = k / (abs(c) ** 7 + abs(s) ** 7) ** (1 / 7); return (R * q * c, YC + LY * float(WV(q * s)))   # точка на почти квадрате
V8 = [kv(math.pi / 8 + k * math.pi / 4, .995) for k in range(8)]; RB = [(V8[k], V8[(k + 3) % 8], .060) for k in range(8)]; oc = [((V8[k][0] + V8[(k + 3) % 8][0]) / 2, (V8[k][1] + V8[(k + 3) % 8][1]) / 2) for k in range(8)]
def per(a, b, c, d): r = (b[0] - a[0], b[1] - a[1]); s = (d[0] - c[0], d[1] - c[1]); q = r[0] * s[1] - r[1] * s[0]; t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / q; return (a[0] + t * r[0], a[1] + t * r[1])
IN = [per(*RB[k][:2], *RB[(k + 1) % 8][:2]) for k in range(8)]
g = np.linspace(-1, 1, 321); X, Y = np.meshgrid(g * R, YC + WV(g) * LY); dmin = np.full(X.shape, 9.)
for (x0, y0), (x1, y1), w in RB: L2 = (x1 - x0) ** 2 + (y1 - y0) ** 2; t = np.clip(((X - x0) * (x1 - x0) + (Y - y0) * (y1 - y0)) / L2, 0, 1); dmin = np.minimum(dmin, np.hypot(X - x0 - t * (x1 - x0), Y - y0 - t * (y1 - y0)))
ro = np.hypot(X, Y - YC); edge = np.clip((1 - np.maximum(np.abs(X / R), np.abs(UW(Y)))) / .06, 0, 1); ZZ = hv(X, Y) + .07 * (1 - np.exp(-(dmin / .42) ** 2)) * edge; n = len(g); I = np.arange(n * n).reshape(n, n); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); keep = ro[:-1, :-1].ravel() > RF - .02; ob('svod', np.stack([X, Y, ZZ], -1).reshape(-1, 3).tolist(), F[keep].tolist(), rs, None, True); _sv = D.objects['svod'].data.attributes.new('d', 'FLOAT', 'POINT'); _sv.data.foreach_set('value', dmin.ravel().astype(np.float32))
rbk = rezba('rbk', 'friz.png', .8); [(setattr(q.color_ramp.elements[0], 'color', lin((206, 196, 178))), setattr(q.color_ramp.elements[1], 'color', lin((236, 229, 212)))) for q in rbk.node_tree.nodes if q.type == 'VALTORGB']
def polosa(S, W0):   # ребро: плоская полоса с гранями и резьбой; бока уходят в поле свода, у стены шире
    n = len(S); V = []; UV = []; L = 0
    for i, (x, y, z) in enumerate(S):
        a, b = S[max(i - 1, 0)], S[min(i + 1, n - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; q = math.hypot(dx, dy); nx, ny = -dy / q, dx / q
        if i: L += math.dist(S[i - 1], S[i])
        k = W0 * (1 + .75 * max(0, 1 - (z - Z) / (ZV * .55)) ** 1.5); d = W0 * .20
        for o, h in ((-2.15, .05), (-1, -d), (-.80, -d - .010), (.80, -d - .010), (1, -d), (2.15, .05)): V.append((x + nx * k * o, y + ny * k * o, z + h)); UV.append((L / (W0 * 9), (o + .8) / 1.6))
    for m, cols in ((gs2, (0, 1, 3, 4)), (rbk, (2,))): lenta(V, [(6 * i + c, 6 * i + c + 1, 6 * i + c + 7, 6 * i + c + 6) for i in range(n - 1) for c in cols], m, UV)
def lenta(V, F, m, UV):
    me = D.meshes.new('rebro'); me.from_pydata(V, [], F); u = me.uv_layers.new()
    for l in me.loops: u.data[l.index].uv = UV[l.vertex_index]
    me.materials.append(m); o = D.objects.new('rebro', me); sc.collection.objects.link(o); return o
for a, b, w in RB:
    S = []
    for i in range(91):
        x, y = a[0] + (b[0] - a[0]) * i / 90, a[1] + (b[1] - a[1]) * i / 90
        if math.hypot(x, y - YC) > RF: S.append((x, y, float(hv(np.array(x), np.array(y)))))
        else:
            if len(S) > 1: polosa(S, w * 2.3)
            S = []
    if len(S) > 1: polosa(S, w * 2.3)
for x, y in IN + oc: lathe([(0, -.10), (.05, -.09), (.085, -.05), (.10, .0), (.10, .03)], x, y, float(hv(np.array(x), np.array(y))) - .02, gs2, 1, 20)   # розетки на перекрестьях
zf = float(hv(np.array(RF), np.array(YC))); N8 = lambda r, z: [(r * math.cos(k * math.pi / 4 + math.pi / 8), YC + r * math.sin(k * math.pi / 4 + math.pi / 8), z) for k in range(8)]; rf = RF * 1.06; truba(N8(rf, zf + .02), .07, gs2, True); truba(N8(rf, zf + .40), .05, gs2, True)   # гранёный фонарь: столбики, стекло, шатёр
[truba([a, b], .035, gs2) for a, b in zip(N8(rf, zf), N8(rf, zf + .40))]; nb = mat('svet', (255, 246, 226), 1, 0, 0, 1, 0, ((255, 246, 226), 5.0)); q = N8(rf + .05, zf + .05) + N8(rf + .05, zf + .38); f_ = ob('fon', q, [(k, (k + 1) % 8, 8 + (k + 1) % 8, 8 + k) for k in range(8)], nb); ob('sha', N8(rf + .08, zf + .40) + [(0, YC, zf + .7)], [(k, (k + 1) % 8, 8) for k in range(8)], gs)
quad([(-R, -3, Z), (R, -3, Z), (R, YC - 2.7 * LY, Z), (-R, YC - 2.7 * LY, Z)], gs)   # над зрителем, в кадр не входит
# ---- пол и ковры
quad([(-R, -3, 0), (R, -3, 0), (R, B, 0), (-R, B, 0)], mat('fl', (168, 148, 120), .7, 0, .2, 5, .15)); c1 = imat('c1', 'carpet1.png') if SVOE else imat('c1', '../baku/carpet1.png'); c2 = imat('c2', 'carpet2.png')
for s in (-1, 1): quad([(s * 2.85 - 1.05, -.6, .010), (s * 2.85 + 1.05, -.6, .010), (s * 2.85 + 1.05, 6.0, .010), (s * 2.85 - 1.05, 6.0, .010)], c2)
box(-1.85, -.55, 0, 1.85, 5.15, .018, ind); quad([(-1.85, -.55, .022), (1.85, -.55, .022), (1.85, 5.15, .022), (-1.85, 5.15, .022)], c1)
# ---- стены: глухая за ханом, справа от него камин, слева окно
BX = 2.80; stena(BK, -R, 1.55, 5, 1); stena(BK, 1.55, R - .0, 2, 0, (0, 1)); stena(RT, -3, B, 7, 2, (3,))
bd = mat('sazha', (30, 24, 20), 1, 0, .3, 9, .2); xk = BX + .25   # камин buxarı: белый, колпак острый, гранёный
for s in (-1, 1): box(xk + s * .58 - .13, B - .46, 0, xk + s * .58 + .13, B, 1.02, gs2, .02)
Pk = [(u, z) for u, z in ZUB(xk - .47, xk + .47, .58, .96)]; m_ = len(Pk); ob('ust', [(u, B - .44, z) for u, z in Pk] + [(u, B - .44, 1.03) for u, z in Pk], [(i, i + 1, m_ + i + 1, m_ + i) for i in range(m_ - 1)], gs2); box(xk - .46, B - .06, 0, xk + .46, B - .01, 1.0, bd); box(xk - .78, B - .52, 1.0, xk + .78, B, 1.09, gs2, .018)
K6 = lambda w, d, z: [(xk - w, B, z), (xk - w, B - d * .55, z), (xk - w * .5, B - d, z), (xk + w * .5, B - d, z), (xk + w, B - d * .55, z), (xk + w, B, z)]; kl = K6(.70, .48, 1.09) + K6(.52, .36, 1.45) + K6(.09, .08, 2.20) + K6(.0, .01, 2.36); ob('kolpak', kl, [(6 * j + i, 6 * j + i + 1, 6 * j + i + 7, 6 * j + i + 6) for j in range(3) for i in range(5)], gs2); [truba([kl[6 * j + i] for j in range(4)], .016, gs2) for i in range(1, 5)]
_n = dict(globals()); _p = open(H0 + 'pole.py').read(); _k = _p.index('def shum('); exec(compile(_p[_k:_p.index('def teren(', _k)], 'shum', 'exec'), _n); exec(compile(open(H0 + 'veshi2.py').read(), 'veshi2', 'exec'), _n)   # свои имена отдельно: здесь уже есть polosa и truba
_n['ochag'](xk, B - .25, .004, .26, 3, 40, 70., .26, .045)   # прогоревший очаг, как в картинах событий: поленья в раскалённых трещинах, угли в золе, низкое пламя
# окно слева: решётка в два ряда, прямой верх
ya, yb, n_ = -2.6, 5.35, 6; w = (yb - ya) / n_; G = glass(); G.node_tree.nodes['Gamma'].inputs[1].default_value = 1.1; [setattr(q.inputs[7], 'default_value', (1, .98, .94, 1)) for q in G.node_tree.nodes if q.type == 'MIX']
plosk(LF, yb, B, 0, Z, gs, d=0); plosk(LF, -3, yb, 0, .50, gs, d=0); plosk(LF, -3, yb, 2.24, Z, gs, d=0); plosk(LF, yb, B, .40, 1.57, pn, d=-.012); plosk(LF, -3, B, Z - .13, Z, fz, ((0, 0), (8.9, 0), (8.9, 1), (0, 1)))
for i in range(n_ + 1): bx(LF, ya + i * w - .05, ya + i * w + .05, -.05, .14, .48, 2.26, woodl, .01)
for z in (.50, 1.36, 2.24): bx(LF, ya, yb, -.05, .14, z - .045, z + .045, woodl, .01)
for i in range(n_):
    for z0, z1 in ((.50, 1.60), (1.36, 2.24)): plosk(LF, ya + i * w, ya + i * w + w, z0, z1, G, ((i % 2 * .3, 0), (i % 2 * .3 + .7, 0), (i % 2 * .3 + .7, .42), (i % 2 * .3, .42)), d=.04)
# ---- место хана: низкий помост с тюфяком и подушками, без трона
box(-1.16, 4.72, 0, 1.16, B - .02, .17, mat('pomost', (120, 76, 44), .6, 0, .6, 9, .3), .015); quad([(-1.14, 4.705, .01), (1.14, 4.705, .01), (1.14, 4.705, .165), (-1.14, 4.705, .165)], fz, ((0, 0), (2.6, 0), (2.6, 1), (0, 1))); pillow(0, 5.42, 0.28, 2.2, 1.35, .22, wine); pillow(0, 5.40, 0.44, 1.35, 1.0, .14, ind); pillow(0, 5.98, 0.79, 1.05, .28, .74, gold, (-.16, 0, 0)); [pillow(s * .86, 5.92, 0.67, .62, .26, .52, (krem, ind)[s > 0], (-.2, 0, s * -.18)) for s in (-1, 1)]; [cyl(s * .88, 5.42, 0.53, .13, .72, ind, 'Y') for s in (-1, 1)]
for s in (-1, 1):
    for y, m, b in ((.9, ind, krem), (2.5, wine, ind), (4.1, ind, gold)): pillow(s * 3.62, y, .11, .92, 1.45, .20, m); cyl(s * 3.94, y, .36, .15, 1.15, b, 'Y')
truba([(R - .04, .98, 2.0), (R - .04, 2.30, 2.0)], .018, bra); za = [(R - .07 - .035 * math.sin(i * 1.15), 1.02 + i * .0250, z) for z in (.03, 2.0) for i in range(51)]; ob('zan', za, [(i, i + 1, 52 + i, 51 + i) for i in range(50)], wine, None, True)   # малиновая завеса у двери
# ---- местное: мотки шёлка, свёртки ткани, лахичская медь, кольчужная стража отдельно в людях
if SVOE:
    lathe([(0, 0), (.38, 0), (.45, .03), (.46, .05), (.43, .04), (.36, .02), (0, .02)], -1.15, 2.05, .025, cop, 1.); sh = [mat('sh%d' % i, c, .32, 0, .6, 90, .2, None, .1) for i, c in enumerate(((236, 222, 184), (206, 168, 84), (150, 30, 62), (52, 88, 150)))]
    for i, (x, y, a) in enumerate(((-1.29, 2.00, .3), (-1.09, 2.16, 1.1), (-1.01, 1.94, -.5), (-1.17, 1.88, .1))): o = cyl(x, y, .10 + .02 * (i == 1), .055, .32, sh[i], 'X'); o.rotation_euler = (0, math.pi / 2, a)
    for i, (y, z) in enumerate(((5.35, .09), (5.53, .09), (5.44, .24))): cyl(3.35, y, z, .085, .85, sh[(i + 1) % 4], 'X')
    lathe(JUG, 1.85, 3.0, .025, ser, .85, 56); lathe([(0, 0), (.10, 0), (.13, .05), (.25, .10), (.26, .11), (.20, .10), (0, .06)], 2.05, 2.62, .025, ser, 1., 48)
lathe(JUG, 2.19, B + .06, 1.80, cop, .62); lathe(BOWL, 3.46, B + .06, 1.80, far, 1.0)
# ---- подставка и книга писца
_b = _h[_h.index('for r in (.5, -.5): o = box('):_h.index('# ---- кто где сидит')].replace('HERE', 'H1').replace('.80, 2.22', '0.50, 1.69'); H1 = H0 + 'baku/'; exec(compile(_b, 'kniga', 'exec'))
PLACES = {'khan': (0, 5.40, .515, -.06), 'general': (-2.0, 4.75, 0.03, 0.62), 'bazaar': (-2.44, 3.5, 0.03, .95), 'bek': (-2.28, 2.1, 0.03, 1.15), 'scribe': (1.0, 2.2, 0.03, -1.45), 'heir': (1.98, 4.8, 0.03, -0.45), 'ulema': (2.5, 3.8, 0.03, -.85), 'poet': (2.22, 1.75, 0.03, -1.05), 'petitioner': (-.80, 3.75, 0.03, math.pi - .22), 'guard1': (-1.44, 5.9, 0, 0.12), 'guard2': (1.36, 5.9, 0, -0.15)}
PEOPLE = 'lyudi_sirvan'; CAM = ((.12, -1.9, 1.72), (.0, 5.4, 1.36), 27); FOG = .030; EXP = -.14; SKY = .6; BACK = B - .02
LIGHTS = [((-1.3, 3.0, 2.25), (.05, 5.4, 1.25), 11, .35, (1, .84, .62)), ((-.6, -.9, 2.4), (0, 5, 1.1), 22, 1.4, (1, .80, .56)), ((0, 3.6, .9), (0, 4.0, 3.0), 12, 2.2, (1, .86, .66)), ((-.4, .6, 2.2), (2.6, 3.4, .8), 24, 1.0, (1, .84, .62)), ((xk, B - .5, .35), (xk - .6, 3, .6), 26, .3, (1, .50, .20))]
# ---- свет: небо за окном, луч из фонаря на ковёр перед ханом
sk = mat('sky', (236, 242, 255), 1, 0, 0, 1, 0, ((226, 236, 255), 2.6)); q_ = quad([(-R - 1.6, -3.5, -.5), (-R - 1.6, B + 1, -.5), (-R - 1.6, B + 1, 4), (-R - 1.6, -3.5, 4)], sk); q_.visible_shadow = False
sp = D.lights.new('luch', 'SPOT'); sp.energy = 11000; sp.color = (1, .88, .66); sp.spot_size = .34; sp.spot_blend = .35; sp.shadow_soft_size = .12; o = D.objects.new('luch', sp); sc.collection.objects.link(o); o.location = (.10, YC - .1, zf + .36); o.rotation_euler = (Vector((-.55, 3.95, 0)) - o.location).to_track_quat('-Z', 'Y').to_euler()
su = D.lights.new('s', 'SUN'); su.energy = 34; su.angle = .012; su.color = (1, .84, .62); o = D.objects.new('s', su); sc.collection.objects.link(o); o.rotation_euler = Vector((1, .30, -.52)).to_track_quat('-Z', 'Y').to_euler()
sys.path.insert(0, H0 + '../../../../khanates-team/tools'); import metal; metal.vklyuchi(sc)
wd=D.worlds.new
