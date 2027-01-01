# Зал грузинского царя: открыт наружу, тонкие расписные колонны, плоский наборный потолок, за колоннами долина и церковь с гранёным барабаном и острым конусом. Знание: znaniya/gurcustan.md. Запуск: HALL=hall_gurcu.py python3 ../lyudi/dvor/divan.py 720 405 6 proba.png
import os
_h = open(HERE + 'hall_baku.py').read(); _a = open(HERE + 'hall.py').read(); _s = open(HERE + 'hall_seki.py').read(); exec(compile(_a[_a.index('\n') + 1:_a.index("if mode=='hall'")], 'hall', 'exec')); H0 = HERE; HERE = HERE + 'gurcu/'
R, B, Z = 3.9, 6.75, 4.5   # B - линия колонн, дальше воздух
st = mat('izv', (226, 216, 196), .93, 0, .35, 5, .07); st2 = mat('izv2', (214, 202, 178), .9, 0, .4, 9, .08); wine = mat('vin', (112, 24, 38), .9, 0, .4, 60, .25); gold = mat('zol', (190, 142, 62), .9, 0, .4, 60, .25); grn = mat('zel', (46, 78, 58), .9, 0, .4, 60, .25); blu = mat('sinv', (44, 62, 96), .9, 0, .4, 60, .25); sil = mat('serebro', (196, 194, 186), .28, 1, .15, 40, .12); crn = mat('chern', (24, 20, 20), .8, 0, .3, 40, .2)
exec(compile(_h[_h.index('def ARC('):_h.index('BK = lambda')], 'baku', 'exec')); exec(compile(_s[_s.index('def row('):_s.index('def polka(')], 'seki', 'exec'))
LF = lambda u, d, z: (-R - d, u, z); RT = lambda u, d, z: (R + d, u, z)
def kub(T, u0, u1, d0, d1, z0, z1, m, bev=.012): (lambda a, b: box(*[min(p, q) for p, q in zip(a, b)], *[max(p, q) for p, q in zip(a, b)], m, bev))(T(u0, d0, z0), T(u1, d1, z1))
blk, blk2 = imat('blk', 'balka.png', .8, .2), imat('blk2', 'balka2.png', .8, .2)
def stena(T, u0, u1, n, doors):   # белая, гладкая: внизу проёмы, вверху стрельчатые ниши, между ними узкая расписная рейка
    w = (u1 - u0) / n
    for i in range(n):
        a = u0 + i * w; m = a + w / 2; r = min(.56, w * .36)
        if i in doors:
            row(T, a, a + w, (m - r, m + r, 0, 1.70, 2.14), .22, 0, 2.45); kub(T, m - r - .05, m + r + .05, .15, .2, 0, 2.2, wood)
            for s in (-1, 1): [kub(T, m + s * r * .5 - r * .4, m + s * r * .5 + r * .4, .125, .16, z, z + .55, woodl) for z in (.12, .78, 1.44)]; sph(*T(m + s * .05, .11, 1.05), .022, bra)
        else: row(T, a, a + w, None, .2, 0, 2.45)
        r2 = r * .86; row(T, a, a + w, (m - r2, m + r2, 2.72, 3.30, 3.86), .24, 2.45, Z); plosk(T, m - r2 - .03, m + r2 + .03, 2.68, 3.9, st2, d=.235)
    kub(T, u0, u1, -.05, 0, 2.42, 2.50, woodl); plosk(T, u0, u1, Z - .34, Z - .06, blk2, ((0, 0), ((u1 - u0) / 3.2, 0), ((u1 - u0) / 3.2, 1), (0, 1)), -.03); kub(T, u0, u1, -.028, 0, Z - .36, Z, wood)
stena(LF, -3.0, B, 6, (1, 3, 5)); stena(RT, -3.0, B, 6, (1, 5))
# ---- пол, ковры внахлёст, потолок
quad([(-R, -3.2, 0), (R, -3.2, 0), (R, B + .5, 0), (-R, B + .5, 0)], mat('pol', (128, 92, 62), .7, 0, .2, 5, .15)); c1, c2, c3 = imat('c1', 'carpet1.png'), imat('c2', 'carpet2.png'), imat('c3', 'carpet3.png')
quad([(-1.75, -.9, .022), (1.75, -.9, .022), (1.75, 4.75, .022), (-1.75, 4.75, .022)], c1)
for s in (-1, 1): quad([(s * 2.62 - 1.05, .0, .014), (s * 2.62 + 1.05, .0, .014), (s * 2.62 + 1.05, 6.2, .014), (s * 2.62 - 1.05, 6.2, .014)], c2)
po = imat('po', 'potolok.png', .6, .1, 1.05); quad([(-R, B + .35, Z), (R, B + .35, Z), (R, -3.2, Z), (-R, -3.2, Z)], po, ((0, 0), (1.0, 0), (1.0, 1.32), (0, 1.32)))
# ---- колонны: тонкие, во всю высоту, роспись винная с лозой; база и капитель резные
def cylu(x, y, z0, z1, r0, r1, m, n=32, rep=1.):
    V = [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n), z) for r, z in ((r0, z0), (r1, z1)) for k in range(n + 1)]; U = [(k / n, v) for v in (0, rep) for k in range(n + 1)]; return ob('kol', V, [(k, k + 1, n + 2 + k, n + 1 + k) for k in range(n)], m, U, True)
km = imat('km', 'kolonna.png', .55, .15, 1.1); KX = (-3.55, -1.42, 1.22, 3.45)
def kolonna(x, y):
    box(x - .17, y - .17, 0, x + .17, y + .17, .16, woodl, .02); lathe([(.10, 0), (.165, .02), (.175, .07), (.14, .12), (.12, .16), (.145, .20), (.115, .25)], x, y, .15, woodl); cylu(x, y, .36, 3.36, .105, .085, km)
    lathe([(.085, 0), (.12, .02), (.125, .06), (.095, .09), (.10, .14), (.17, .27), (.21, .33), (.20, .36)], x, y, 3.33, gk); box(x - .20, y - .20, 3.66, x + .20, y + .20, 3.74, wood, .015)
    for k, (w, z) in enumerate(((.34, 3.74), (.52, 3.83))): box(x - w, y - .10, z, x + w, y + .10, z + .09, (woodl, wood)[k], .03)
gk = mat('gk', (176, 128, 60), .5, .2, .3, 30, .2)
for x in KX: kolonna(x, B)
box(-R, B - .14, 3.92, R, B + .14, Z, wood, .01); quad([(-R, B - .147, 3.97), (R, B - .147, 3.97), (R, B - .147, Z - .05), (-R, B - .147, Z - .05)], blk, ((0, 0), (2.2, 0), (2.2, 1), (0, 1)))
for i in range(3):   # низкие перила из точёных балясин: пол кончается, дальше склон
    a, b = KX[i] + .12, KX[i + 1] - .12; box(a, B - .05, .62, b, B + .05, .70, woodl, .015); box(a, B - .05, .08, b, B + .05, .14, woodl, .01); k = int((b - a) / .17)
    for j in range(k): lathe([(.022, 0), (.034, .05), (.018, .12), (.036, .24), (.018, .36), (.034, .43), (.022, .48)], a + (j + .5) * (b - a) / k, B, .14, wood, 1, 12)
# ---- даль: картина неба и гор, ближе настоящий склон, деревья и церковь
def svet(n, f, e):
    a = D.materials.new(n); a.use_nodes = True; t = a.node_tree; t.nodes.clear(); o = t.nodes.new('ShaderNodeOutputMaterial'); m = t.nodes.new('ShaderNodeEmission'); i = t.nodes.new('ShaderNodeTexImage'); i.image = D.images.load(HERE + f); m.inputs[1].default_value = e; x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.inputs[7].default_value = (1, .80, .58, 1); t.links.new(i.outputs[0], x.inputs[6]); t.links.new(x.outputs[2], m.inputs[0]); t.links.new(m.outputs[0], o.inputs[0]); return a   # вечер: даль теплее
q_ = quad([(-40, 64, -6.4), (40, 64, -6.4), (40, 64, 22.5), (-40, 64, 22.5)], svet('dal', 'dal.png', 1.55)); q_.visible_shadow = False; q_.visible_diffuse = False
rg = random.Random(7); gr = mat('trava', (112, 126, 62), 1, 0, .6, .6, .35); gz = lambda x, y: -2.2 - 3.6 * min(1, (y - 8) / 30) + .5 * math.sin(x * .21 + 1) + .4 * math.sin(y * .33) + 1.5 * math.exp(-((x - 7) / 7) ** 2 - ((y - 36) / 7) ** 2)
nx, ny = 70, 56; V = [(-34 + 68 * i / nx, 7.6 + 56 * (j / ny) ** 1.3, 0) for j in range(ny + 1) for i in range(nx + 1)]; ob('sklon', [(x, y, gz(x, y)) for x, y, _ in V], [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)], gr, None, True)
# листва: тёмное ядро и тысячи листьев на бугристой оболочке, у каждого дерева свой оттенок, свет просвечивает
def listm(n, c, tr=.35):
    a = D.materials.new(n); a.use_nodes = True; t = a.node_tree; b = t.nodes['Principled BSDF']; o = next(q for q in t.nodes if q.type == 'OUTPUT_MATERIAL'); L = t.links.new; h = t.nodes.new('ShaderNodeHueSaturation'); i = t.nodes.new('ShaderNodeObjectInfo'); g = t.nodes.new('ShaderNodeNewGeometry'); m1 = t.nodes.new('ShaderNodeMapRange'); m2 = t.nodes.new('ShaderNodeMapRange')
    m1.inputs[3].default_value = .47; m1.inputs[4].default_value = .525; m2.inputs[3].default_value = .6; m2.inputs[4].default_value = 1.45; L(i.outputs['Random'], m1.inputs[0]); L(g.outputs['Random Per Island'], m2.inputs[0]); L(m1.outputs[0], h.inputs['Hue']); L(m2.outputs[0], h.inputs['Value']); h.inputs['Color'].default_value = lin(c)
    b.inputs['Roughness'].default_value = .75; b.inputs['Specular IOR Level'].default_value = .15; L(h.outputs[0], b.inputs['Base Color']); x = t.nodes.new('ShaderNodeBsdfTranslucent'); L(h.outputs[0], x.inputs[0]); mx = t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = tr; L(b.outputs[0], mx.inputs[1]); L(x.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); return a
import numpy as np
from mathutils import noise as nz_, Matrix
yadro = mat('yadro', (26, 36, 18), 1, 0, 0, 1, .2); stv = mat('stvol', (70, 52, 38), 1); ng_ = np.random.default_rng(11)
def krona(m, n, sz, up):   # единичный шар: n листьев размером sz; up=1 - кипарис, листья вверх вдоль ствола
    bm = __import__('bmesh').new(); __import__('bmesh').ops.create_icosphere(bm, subdivisions=3, radius=.80); V = [v.co.copy() for v in bm.verts]; F = [tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); bug = lambda q: 1 + (.10 if up else .30) * nz_.noise(q * 2.3) + (.06 if up else .16) * nz_.noise(q * 5.7)
    V = [tuple(v * bug(v.normalized())) for v in V]; nf = len(F)
    for _ in range(n):
        d = Vector(ng_.normal(size=3)).normalized(); r = bug(d) * ng_.uniform(.80, 1.06); c = d * r; a = (d * .5 + Vector(ng_.normal(size=3)) * .6 + Vector((0, 0, 2.2 if up else -.1))).normalized(); w = a.cross(d + Vector(ng_.normal(size=3)) * .5).normalized(); l = sz * ng_.uniform(.7, 1.4); h_ = w * l * .34; k = len(V)
        V += [tuple(c - a * l * .5), tuple(c + h_), tuple(c + a * l * .6), tuple(c - h_)]; F.append((k, k + 1, k + 2, k + 3))
    me = D.meshes.new('krona'); me.from_pydata(V, [], F); me.materials.append(yadro); me.materials.append(m); me.polygons.foreach_set('material_index', np.r_[np.zeros(nf, int), np.ones(n, int)]); me.update(); return me
MS = [krona(listm('list%d' % i, c), 7000, .115, False) for i, c in enumerate(((92, 116, 44), (126, 136, 54), (74, 104, 52)))]; KP = krona(listm('kiparis', (46, 70, 38), .2), 9000, .10, True)
def derevo(x, y, h, kip=False):
    z = gz(x, y); k_ = rg.randrange(3); parts = [(0, 0, .52, .115, .52)] if kip else [(rg.uniform(-.24, .24), rg.uniform(-.24, .24), .42 + .12 * k + rg.uniform(-.04, .04), .25 - .03 * k, .19) for k in range(6)]
    for a, b, c, r, s in parts: o = D.objects.new('krona', KP if kip else MS[k_]); sc.collection.objects.link(o); o.location = (x + a * h, y + b * h, z + c * h); o.scale = (r * h, r * h, s * h); o.rotation_euler = (0, 0, rg.uniform(0, 6))
    if not kip: cylu(x, y, z - .2, z + .5 * h, .035 * h, .02 * h, stv, 8)
for _ in range(150):
    x, y = rg.uniform(-26, 28), 13 + 46 * rg.random() ** .8
    if abs(x - 7) < 6.6 and y < 44: continue   # церковь открыта
    h = rg.uniform(1.8, 3.4); [(y := c + math.copysign(.56 * h, y - c)) for c in (20, 25, 45, 58) if abs(y - c) < .55 * h]; derevo(x, y, h)   # крона не пересекает слой дымки
for x, y, h in ((-4.3, 29, 8.2), (-5.2, 28, 8.8), (-3.5, 30, 7.6), (.9, 33, 5.6), (13.2, 35, 6.2), (12.0, 31, 4.6), (-5.5, 30, 6.0), (-6.4, 31.5, 5.0)): derevo(x, y, h, True)
def dymka(y, a):   # светлая утренняя дымка слоями
    m = D.materials.new('dym'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); o = t.nodes.new('ShaderNodeOutputMaterial'); x = t.nodes.new('ShaderNodeMixShader'); p = t.nodes.new('ShaderNodeBsdfTransparent'); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (1, .90, .74, 1); e.inputs[1].default_value = .85; g = t.nodes.new('ShaderNodeTexCoord'); s_ = t.nodes.new('ShaderNodeSeparateXYZ'); c = t.nodes.new('ShaderNodeMapRange'); c.inputs[1].default_value = -6; c.inputs[2].default_value = 5; c.inputs[3].default_value = a; c.inputs[4].default_value = 0
    for f, k in ((g.outputs['Object'], s_.inputs[0]), (s_.outputs[2], c.inputs[0]), (c.outputs[0], x.inputs[0]), (p.outputs[0], x.inputs[1]), (e.outputs[0], x.inputs[2]), (x.outputs[0], o.inputs[0])): t.links.new(f, k)
    q = quad([(-45, y, -8), (45, y, -8), (45, y, 6), (-45, y, 6)], m); q.visible_shadow = False; q.visible_diffuse = False
for y, a in ((20, .10), (25, .14), (45, .28), (58, .30)): dymka(y, a)   # кипарисы y 27..36 и церковь целиком между слоями: слой на 28 колол дерево пополам
# ---- церковь: крест в плане, двускатные крыши, гранёный барабан с узкими окнами, острый конус
kam = mat('kam', (206, 178, 132), .95, 0, .5, 1.6, .16); kry = mat('kry', (128, 92, 74), .9, 0, .5, 3, .2); tem = mat('tem', (34, 28, 26), 1); kre = mat('kre', (214, 164, 70), .3, 1)
def cerkov(X, Y, Z0, s, yaw):
    O_ = []; P = lambda v: [(a * s, b * s, c * s) for a, b, c in v]
    def dom(hx, hy, h, rf, ov=.12):   # короб с двускатной крышей вдоль x
        O_.append(ob('dom', P([(-hx, -hy, -2), (hx, -hy, -2), (hx, hy, -2), (-hx, hy, -2), (-hx, -hy, h), (hx, -hy, h), (hx, hy, h), (-hx, hy, h), (-hx, 0, h + rf), (hx, 0, h + rf)]), [(0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 9, 5), (3, 0, 4, 8, 7)], kam))
        a, b = hx + ov, hy + ov; dz = rf * ov / hy; O_.append(ob('kr', P([(-a, -b, h - dz + .05), (a, -b, h - dz + .05), (a, 0, h + rf + .05), (-a, 0, h + rf + .05), (-a, b, h - dz + .05), (a, b, h - dz + .05), (-a, -b, h - dz - .07), (a, -b, h - dz - .07), (-a, b, h - dz - .07), (a, b, h - dz - .07), (-a, 0, h + rf - .07), (a, 0, h + rf - .07)]), [(0, 1, 2, 3), (3, 2, 5, 4), (6, 7, 1, 0), (8, 4, 5, 9), (0, 3, 10, 6), (3, 4, 8, 10), (1, 7, 11, 2), (2, 11, 9, 5)], kry))
    dom(3.7, 1.35, 3.5, 1.15); n0 = len(O_); dom(2.6, 1.3, 3.5, 1.1); [setattr(o, 'rotation_euler', (0, 0, math.pi / 2)) for o in O_[n0:]]; dom(3.55, 2.35, 1.9, .55)
    def okno(x, y, z, a, w, h, r=0):   # узкое окно в наличнике на грани с нормалью под углом a
        t = (-math.sin(a), math.cos(a)); nrm = (math.cos(a), math.sin(a))
        for m, ww, hh, d in ((kam, w * 1.9, h * 1.12, .05), (tem, w, h, .075)):
            L = [(-ww, 0), (ww, 0), (ww, hh)] + [(ww * math.cos(q), hh + ww * math.sin(q)) for q in (.5, 1, 1.57, 2.1, 2.6)] + [(-ww, hh)]; zz = z if m is tem else z - h * .05; O_.append(ob('ok', P([(x + t[0] * u + nrm[0] * d, y + t[1] * u + nrm[1] * d, zz + v) for u, v in L]), [tuple(range(len(L)))], m))
    N = 12; rp = lambda r, z, k: (r * math.cos((k + .5) * 2 * math.pi / N), r * math.sin((k + .5) * 2 * math.pi / N), z); pr = lambda q, m: O_.append(ob('bar', P([rp(r, z, k) for r, z in q for k in range(N)]), [(j * N + k, j * N + (k + 1) % N, (j + 1) * N + (k + 1) % N, (j + 1) * N + k) for j in range(len(q) - 1) for k in range(N)], m))
    pr([(1.48, 3.6), (1.48, 4.75), (1.40, 4.78), (1.40, 7.35), (1.52, 7.42), (1.58, 7.6)], kam); pr([(1.66, 7.56), (1.66, 7.66), (.02, 11.2)], kry)
    for k in range(N): a = k * 2 * math.pi / N; ap = 1.40 * math.cos(math.pi / N); okno(ap * math.cos(a), ap * math.sin(a), 5.1, a, .10, 1.65)
    for a, d in ((-math.pi / 2, 2.6), (math.pi, 3.7), (0, 3.7)): okno(d * math.cos(a), d * math.sin(a), 2.2, a, .14, 1.2)
    for x in (-2.6, 2.6): okno(x, -2.35, .5, -math.pi / 2, .12, .8)
    for v in (((-.035, -.035, 11.1), (.035, .035, 11.95)), ((-.22, -.035, 11.55), (.22, .035, 11.63))): a, b = v; o = box(*[q * s for q in a], *[q * s for q in b], kre); O_.append(o)
    for o in O_: o.location = (X, Y, Z0); o.rotation_euler[2] += yaw
cerkov(7.0, 37, gz(7, 37) + .2, 1.02, .42)
# ---- помост царя, тюфяк и подушки
box(-1.3, 3.3, 0, 1.3, 5.15, .20, woodl, .02); box(-1.1, 3.6, .20, 1.1, 5.1, .42, woodl, .02)   # ступень и помост ближе к зрителю: царь крупнее стоящих у стены
quad([(-1.03, 3.62, .432), (1.03, 3.62, .432), (1.03, 5.06, .432), (-1.03, 5.06, .432)], c3, ((0, 0), (0, 1), (1, 1), (1, 0)))
for y_, a, b, w in ((3.585, .23, .432, 1.03), (3.285, .02, .20, 1.24)): quad([(-w, y_, a), (w, y_, a), (w, y_, b), (-w, y_, b)], blk, ((0, 0), (1.2, 0), (1.2, 1), (0, 1)))
vin2 = mat('vin_b', (96, 20, 34), .78, 0, .35, 70, .2); zg = mat('galun', (206, 160, 78), .42, .35, .5, 90, .2)
def valik(x, y, z, r, L):   # мутака: винное сукно, золотой галун у концов, торец собран складками к пуговице, кисть
    O_ = []; n = 96; V = []; pr = [(-L / 2 - .004, .020, 1.), (-L / 2 - .010, .050, 1.), (-L / 2 - .006, .095, .8), (-L / 2 + .012, .130, .35), (-L / 2 + .040, .147, .08)] + [(-L / 2 + .07 + (L - .14) * i / 10, .150 + .004 * math.sin(math.pi * i / 10), 0) for i in range(11)]; pr += [(-a, b, c) for a, b, c in pr[4::-1]]
    for a, q, f in pr:
        for k in range(n): t = 2 * math.pi * k / n; w = 1 + .055 * f * math.cos(16 * t); V.append((r / .15 * q * w * math.cos(t), a + .008 * f * math.cos(16 * t) * (1 if a < 0 else -1), r / .15 * q * w * math.sin(t) * (.94 if math.sin(t) < 0 else 1)))
    O_.append(ob('val', V, [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(pr) - 1) for k in range(n)], vin2, None, True))
    for a, w in ((-L / 2 + .085, .030), (-L / 2 + .135, .009), (L / 2 - .085, .030), (L / 2 - .135, .009), (-.035, .009), (.035, .009)):   # полосы галуна
        R_ = r * 1.032; O_.append(ob('gal', [(R_ * math.cos(2 * math.pi * k / n), a + e * w / 2, R_ * math.sin(2 * math.pi * k / n) * (.94 if math.sin(2 * math.pi * k / n) < 0 else 1)) for e in (-1, 1) for k in range(n)], [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)], zg, None, True))
    e = -L / 2 - .012; O_.append(sph(0, e, 0, .024, zg, 1)); O_.append(ob('kist', [(w * math.cos(2 * math.pi * k / 20) * (1 + .12 * (k % 2)), e - .020 + .6 * w * math.sin(2 * math.pi * k / 20), h) for h, w in ((-.012, .007), (-.036, .010), (-.046, .016), (-.085, .019), (-.125, .024)) for k in range(20)], [(i * 20 + k, i * 20 + (k + 1) % 20, (i + 1) * 20 + (k + 1) % 20, (i + 1) * 20 + k) for i in range(4) for k in range(20)], zg, None, True))
    for o in O_: M_ = o.matrix_basis.copy(); o.matrix_basis = Matrix.Translation((x, y, z)) @ M_
pillow(0, 4.38, .51, 1.25, 1.0, .17, wine); [valik(s * .78, 4.55, .575, .150, .62) for s in (-1, 1)]; pillow(0, 4.92, .80, .96, .24, .56, grn, (-.16, 0, 0))
# ---- очаг справа: гладкий белый колпак, малый огонь
FY = 3.35; kub(RT, FY - .62, FY - .42, -.34, 0, 0, 1.15, st2, .03); kub(RT, FY + .42, FY + .62, -.34, 0, 0, 1.15, st2, .03); kub(RT, FY - .68, FY + .68, -.40, 0, 1.12, 1.26, st2, .03); plosk(RT, FY - .42, FY + .42, 0, 1.14, mat('sazha', (28, 22, 19), 1, 0, .3, 9, .2), d=-.01)
ob('kolp', [(R - .34, FY - .6, 1.26), (R - .34, FY + .6, 1.26), (R, FY + .6, 1.26), (R, FY - .6, 1.26), (R - .10, FY - .2, 3.0), (R - .10, FY + .2, 3.0), (R, FY + .2, 3.0), (R, FY - .2, 3.0)], [(0, 1, 5, 4), (1, 2, 6, 5), (3, 0, 4, 7)], st)
for i in range(4): cyl(R - .2, FY - .15 + .1 * i, .08 + .05 * (i % 2), .04, .5, wood, 'X').rotation_euler[2] = .5 * (-1) ** i
og = mat('ogon', (255, 150, 50), 1, 0, 0, 1, 0, ((255, 140, 44), 9)); [lathe([(0, 0), (.05, .03), (.06, .09), (.03, .2), (0, .3)], R - .2, FY - .16 + .11 * i, .12, og, .8 + .3 * (i % 2), 10) for i in range(4)]
# ---- вещи: блюдо с подарком, кувшины вина, светильник, посох католикоса с красным платом
lathe([(0, 0), (.30, 0), (.36, .03), (.37, .045), (.34, .035), (.28, .02), (0, .02)], -.45, 2.85, .03, sil)
# гранаты: пять граней, кожа пятнами от жёлтого до красного, венчик зубцами; один разломлен, видны зёрна
def granat(x, y, z, r, tip, az, seed, lom=0):
    q = Matrix.Rotation(az, 4, 'Z') @ Matrix.Rotation(tip, 4, 'Y'); O = Vector((x, y, z)); m = D.materials.new('granat%d' % seed); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .38; b.inputs['Specular IOR Level'].default_value = .35
    tc = t.nodes.new('ShaderNodeTexCoord'); ns = t.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 16; ns.inputs['Detail'].default_value = 7; ns.inputs['Roughness'].default_value = .68; mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (seed * 3.1, seed, 0); rp = t.nodes.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements; c3 = lambda c: tuple((v / 255) ** 2.2 for v in c) + (1,)
    e[0].position = .30; e[0].color = c3((84, 16, 18)); e[1].position = .72; e[1].color = c3((206, 150, 74)); w = e.new(.46); w.color = c3((146, 30, 28)); w = e.new(.60); w.color = c3((176, 66, 40)); t.links.new(tc.outputs['Object'], mp.inputs[0]); t.links.new(mp.outputs[0], ns.inputs['Vector']); t.links.new(ns.outputs[0], rp.inputs[0]); t.links.new(rp.outputs[0], b.inputs['Base Color'])
    n, k = 48, 20; V = []; top = .60 if lom else 1.
    for j in range(k + 1):
        f = math.pi * (1 - top * j / k)
        for i in range(n): a = 2 * math.pi * i / n; R_ = r * (1 + .035 * math.cos(5 * a + seed) * math.sin(f)) * (1.04 + (.05 * math.sin(a * 7 + seed) if lom and j == k else 0)); V.append(O + q @ Vector((R_ * math.sin(f) * math.cos(a), R_ * math.sin(f) * math.sin(a), R_ * .93 * math.cos(f))))
    o = ob('granat', V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k) for i in range(n)], m); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    if lom:
        s_ = o.modifiers.new('w', 'SOLIDIFY'); s_.thickness = .007; f = math.pi * (1 - top); zk = r * .93 * math.cos(f); rk = r * math.sin(f); cr = mat('myakot', (232, 206, 160), .6, 0, .2, 30, .1); z_ = mat('zerno', (150, 10, 26), .12, 0, 0, 1, .25); rg = np.random.default_rng(seed); disk = [O + q @ Vector((rk * .97 * math.cos(2 * math.pi * i / n), rk * .97 * math.sin(2 * math.pi * i / n), zk - .006)) for i in range(n)]; ob('myak', disk, [tuple(range(n))], cr)
        for i in range(95):
            d_ = rk * .90 * math.sqrt((i + .5) / 95); a = i * 2.39996
            if abs((a * 5 / (2 * math.pi)) % 1 - .5) > .43: continue   # перегородки
            p_ = O + q @ Vector((d_ * math.cos(a), d_ * math.sin(a), zk - .002 + .004 * rg.random())); sph(*p_, .0068, z_)
    else:
        W = []; F_ = []; zt = r * .93   # венчик: трубка и шесть отогнутых зубцов
        for i in range(12): a = 2 * math.pi * i / 12; W += [(r * .20 * math.cos(a), r * .20 * math.sin(a), zt - .05 * r), (r * .21 * math.cos(a), r * .21 * math.sin(a), zt + .17 * r)]
        for i in range(12): j = (i + 1) % 12; F_.append((2 * i, 2 * j, 2 * j + 1, 2 * i + 1))
        for i in range(6): a = 2 * math.pi * (2 * i + 1) / 12; W.append((r * .36 * math.cos(a), r * .36 * math.sin(a), zt + .46 * r)); F_.append((4 * i + 1, 4 * i + 3, 24 + i)); F_.append((4 * i + 3, (4 * i + 5) % 24, 24 + i))
        v_ = ob('venchik', [O + q @ Vector(w_) for w_ in W], F_, m); v_.modifiers.new('w', 'SOLIDIFY').thickness = .004
for i, (gx, gy, gz, gr, gt, ga, gl) in enumerate(((-.60, 2.93, .095, .062, .5, 2.4, 0), (-.47, 2.99, .098, .066, .35, 1.2, 0), (-.33, 2.93, .094, .060, .9, .2, 0), (-.56, 2.79, .096, .064, .8, -2.0, 0), (-.41, 2.78, .090, .066, .75, -1.35, 1), (-.45, 2.89, .185, .058, .45, -1.0, 0))): granat(gx, gy, gz, gr, gt, ga, i + 2, gl)
for x, y, s, m in ((2.30, 3.86, 1.2, cer), (2.58, 3.76, .95, gk), (2.38, 3.58, .7, cop)): lathe(JUG, x, y, 0, m, s)
lathe([(0, 0), (.15, 0), (.16, .03), (.05, .08), (.025, .15), (.035, .5), (.022, .6), (.03, .95), (.05, 1.02), (.15, 1.08), (.16, 1.12), (.13, 1.10), (0, 1.08)], -1.16, 6.56, .0, bra); [lathe([(0, 0), (.012, .02), (.01, .05), (0, .09)], -1.16 + s * .07, 6.56, 1.10, og, 1, 8) for s in (-1, 1)]
for y, m in ((1.3, grn), (2.3, wine)): pillow(3.35, y, .12, .85, .9, .22, m)
# ---- книга писца: как в Баку
_b = _h[_h.index('for r in (.5, -.5): o = box('):_h.index('# ---- кто где сидит')].replace('HERE', 'H1'); H1 = H0 + 'baku/'; exec(compile(_b.replace('.80, 2.22', '2.20, 2.43'), 'kniga', 'exec'))
# ---- кто где: царь спиной к колоннам и кипарисам, наследник справа от него, католикос слева; тавады стоят у белой стены, двое из них говорят; купец слева впереди, писец справа
PLACES = {'khan': (0, 4.30, .585, .06), 'heir': (-1.55, 5.65, .03, .5), 'ulema': (1.86, 4.45, .03, -.55), 'general': (-3.10, 5.45, 0, .30), 'bek': (-3.28, 4.35, 0, .40), 'poet': (-3.00, 3.42, 0, 1.25), 'petitioner': (-1.70, 3.70, 0, math.pi + .42), 'guard1': (-2.50, 6.30, 0, .25), 'guard2': (2.50, 4.75, 0, -.75), 'bazaar': (-1.95, 2.72, .03, 1.2), 'scribe': (2.50, 2.80, .03, -1.35)}
PEOPLE = 'lyudi_gurcu'; CAM = ((1.15, -1.55, 1.68), (-.10, 5, 1.42), 26.5); FOG = .0015; EXP = .0; SKY = 1.0; BACK = B - .2
LIGHTS = [((1.5, -.2, 3.3), (0, 4.3, 1.35), 66, 1.1, (1, .84, .62), 55), ((2.7, .0, 3.0), (-2.9, 4.6, 1.0), 34, 1.5, (1, .92, .80)), ((-2.6, .0, 3.0), (2.5, 4.4, .8), 30, 1.5, (1, .90, .78)),
          ((-3.5, .9, 1.9), (-2.7, 3.6, 1.0), 16, 2.0, (1, .80, .56)), ((.3, 1.5, 1.5), (-2.0, 2.75, 1.05), 7, .9, (1, .82, .60), 60)]   # отражённый свет от белёной стены: лицо купца и тавадов слева
# ---- солнце спереди справа: сквозь невидимые зрителю столбы ложится полосами на ковёр и стену, снаружи освещает церковь
for i in range(7): o = box(-4.3 + i * 1.35, -3.1, 0, -4.3 + i * 1.35 + .42, -2.9, Z, wood); o.visible_camera = False
su = D.lights.new('s', 'SUN'); su.energy = 6.2; su.angle = .010; su.color = (1, .70, .40); o = D.objects.new('s', su); sc.collection.objects.link(o); o.rotation_euler = Vector((.78, -.52, -.37)).to_track_quat('-Z', 'Y').to_euler()   # вечернее солнце слева из долины: тени колонн по ковру, царь освещён сбоку, лицо держит свет из LIGHTS
wd=D.worlds.new
