"""Картины событий под открытым небом: у каждой своё место, солнце и план. Вещи из veshi.py и sobytie.py, лошади и горы из lyudi/.
GAME=папка_игры python3 pole.py qarabagat 720 405 8 [экспозиция или -] [проход/всего]  -> ev_qarabagat.png"""
import sys, os
H0 = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H0); import pamyat; ARGV = sys.argv[:]; NAME = ARGV[1]; os.environ.setdefault('GAME', H0 + '../../..')
_s = open(H0 + 'sobytie.py').read(); sys.argv = ['sobytie.py', NAME] + (ARGV[2:] or ['720', '405', '8']); exec(compile(_s[:_s.index("if NAME == 'kover'")], 'sobytie', 'exec'))
import numpy as np
from scipy.ndimage import gaussian_filter as gf
sm_ = lambda a, b, t: (lambda k: k * k * (3 - 2 * k))(np.clip((np.asarray(t, float) - a) / (b - a), 0, 1))
def shum(x, y, s, seed=0):   # гладкий шум по точкам: сумма синусов со случайными направлениями
    q = np.random.RandomState(seed); return sum(np.sin((x * math.cos(a) + y * math.sin(a)) * s * f + p) / f ** .7 for a, f, p in zip(q.uniform(0, 6.28, 12), q.uniform(.5, 3.2, 12), q.uniform(0, 6.28, 12))) / 3.2
def teren(hf, cf, far=75, n=460, bump=.6, rough=1.):
    """земля одним листом, у камеры мелкая сетка: hf(x, y) высота, cf(x, y, z) цвет sRGB 0..255"""
    t = np.linspace(0, 1, n); Y = -3.4 + 7.5 * t + (far - 4.1) * t ** 3.4; u = np.linspace(-1, 1, n); X = .5 + u[:, None] * (3.2 + .92 * (Y[None] + 3.4)); Y = np.broadcast_to(Y[None], X.shape); Z = hf(X, Y); V = np.stack([X, Y, Z], -1).reshape(-1, 3); i = np.arange(n * n).reshape(n, n); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
    me = D.meshes.new('zem'); me.from_pydata(V.tolist(), [], F.tolist()); o = D.objects.new('zem', me); sc.collection.objects.link(o); me.polygons.foreach_set('use_smooth', [True] * len(F)); c = np.clip(cf(X, Y, Z), 0, 255) / 255; c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.c_[c.reshape(-1, 3), np.ones(n * n)].ravel().astype(np.float32)); m = D.materials.new('zem'); m.use_nodes = True; t = m.node_tree; N, L = t.nodes.new, t.links.new; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .2
    a = N('ShaderNodeVertexColor'); a.layer_name = 'Col'; g = N('ShaderNodeNewGeometry'); no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 9; no.inputs['Detail'].default_value = 12; L(g.outputs['Position'], no.inputs['Vector']); h = N('ShaderNodeHueSaturation'); r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .3; r.inputs['From Max'].default_value = .7; r.inputs['To Min'].default_value = .78; r.inputs['To Max'].default_value = 1.2
    L(no.outputs[0], r.inputs['Value']); L(r.outputs[0], h.inputs['Value']); L(a.outputs[0], h.inputs['Color']); L(h.outputs[0], b.inputs['Base Color']); bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .03; L(no.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal']); me.materials.append(m); return o
def kusty(n, hf, ok, cols, s=(.5, 1.3), y1=26, seed=5):   # трава пучками; ok(x, y) — можно ли здесь расти
    q = random.Random(seed); T = []
    for k, c in enumerate(cols):
        v = []; f = []
        for i in range(64):   # тонкий стебель в три колена, к концу клонится
            a = q.uniform(0, 6.28); r = .10 * q.random() ** .7; x, y = r * math.cos(a), r * math.sin(a); h = q.uniform(.06, .25); b = a + q.gauss(0, .9); l = q.uniform(.02, .11); w = q.uniform(.0014, .0026); e = q.uniform(0, 3.1); j = len(v); P = [(0, -.01), (.25, h * .5), (.6, h * .85), (1, h)]
            for g, z in P[:3]: k_ = w * (1 - g * .5); v += [(x + l * g * math.cos(b) - k_ * math.sin(e), y + l * g * math.sin(b) + k_ * math.cos(e), z), (x + l * g * math.cos(b) + k_ * math.sin(e), y + l * g * math.sin(b) - k_ * math.cos(e), z)]
            v.append((x + l * math.cos(b), y + l * math.sin(b), h)); f += [(j, j + 1, j + 3, j + 2), (j + 2, j + 3, j + 5, j + 4), (j + 4, j + 5, j + 6)]
        me = D.meshes.new('tr'); me.from_pydata(v, [], f); me.materials.append(mat('trava%d' % k, c, .9, 0, 0, 3, .3, None, .0)); T.append(me)
    for _ in range(n):
        y = -2.6 + (y1 + 2.6) * q.random() ** 1.9; x = .5 + q.uniform(-1, 1) * (2.4 + .72 * (y + 3))
        if not ok(x, y): continue
        o = D.objects.new('tr', q.choice(T)); sc.collection.objects.link(o); o.location = (x, y, float(hf(np.array(x), np.array(y)))); o.rotation_euler = (0, 0, q.uniform(0, 6.3)); k = q.uniform(*s); o.scale = (k, k, k)
def kamni(n, hf, ok, cols, r=(.008, .035), y1=9, big=.04, seed=6):
    q = random.Random(seed); S = []
    for k in range(5):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1, location=(0, 0, -50)); o = bpy.context.object; tx = D.textures.new('kam%d' % k, 'VORONOI'); tx.noise_scale = .8 + .2 * k; w = o.modifiers.new('d', 'DISPLACE'); w.texture = tx; w.strength = .5; w.texture_coords = 'LOCAL'; bpy.ops.object.modifier_apply(modifier='d'); o.data.materials.append(mat('kamen%d' % k, cols[k % len(cols)], .95, 0, .5, 3, .35)); bpy.ops.object.shade_smooth(); S.append(o.data)
    for _ in range(n):
        y = -2.6 + (y1 + 2.6) * q.random() ** 1.7; x = .5 + q.uniform(-1, 1) * (2.2 + .7 * (y + 3))
        if not ok(x, y): continue
        k = q.uniform(*r) * (1 if q.random() > big else 3.2); o = D.objects.new('k', q.choice(S)); sc.collection.objects.link(o); o.location = (x, y, float(hf(np.array(x), np.array(y))) + k * .15); o.rotation_euler = (q.uniform(-.4, .4), q.uniform(-.4, .4), q.uniform(0, 6.3)); o.scale = (k * q.uniform(1, 1.5), k, k * q.uniform(.45, .75))
def gora(y, h, seed, c, haze, hz, w=320, rough=1., sg=1, z0=-4):   # хребет в дымке, из karavan.py
    r = np.random.RandomState(seed); a, b = 900, 120; u = np.linspace(0, 1, a); p = np.zeros(a)
    for k in range(1, 9): p += np.abs(np.interp(u * 3 * 2 ** k * .6, np.arange(1000), r.randn(1000))) * rough ** k * .62 ** k * 2
    p = gf(p, sg); p /= p.max(); X = np.linspace(-w, w, a); N1 = lambda q: (lambda g: g / g.std())(gf(r.randn(a, b), q)); e = h * sum(k * (.8 - np.abs(N1(q))) for q, k in (((9, 26), .085), ((4, 13), .045), ((1.8, 6), .020), ((.8, 2), .007)));   # гребни и промоины вниз по склону
    V = np.concatenate([np.stack([X, np.full(a, float(y)) - (1 - k) * h * 2.2, h * p * k ** 1.25 + e[:, j] * min(1, 3.2 * k * (1 - k) + .25 * k) + z0 * (1 - k)], 1) for j, k in enumerate(np.linspace(0, 1, b))]); i = np.arange(a * b).reshape(b, a); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
    me = D.meshes.new('gora'); me.from_pydata(V.tolist(), [], F.tolist()); o = D.objects.new('gora', me); sc.collection.objects.link(o); me.polygons.foreach_set('use_smooth', [True] * len(F)); m = D.materials.new('gora'); m.use_nodes = True; t = m.node_tree; L = t.links.new; d = t.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = lin(c); q = t.nodes.new('ShaderNodeEmission'); q.inputs[0].default_value = lin(haze); q.inputs[1].default_value = .8; x = t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value = hz; L(d.outputs[0], x.inputs[1]); L(q.outputs[0], x.inputs[2]); L(x.outputs[0], t.nodes['Material Output'].inputs[0]); me.materials.append(m)
def nebo(st, oblako, k=.8, cl=(.50, .72), e=1.):   # небо: полосы цвета от горизонта вверх и перистые облака
    w = D.worlds.new('w'); sc.world = w; w.use_nodes = True; t = w.node_tree; N, L = t.nodes.new, t.links.new; b = t.nodes['Background']; c = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); L(c.outputs['Generated'], s.inputs[0]); r = N('ShaderNodeValToRGB'); E = r.color_ramp.elements; E[0].position = st[0][0]; E[0].color = lin(st[0][1]); E[1].position = st[-1][0]; E[1].color = lin(st[-1][1])
    for p, q in st[1:-1]: E.new(p).color = lin(q)
    L(s.outputs[2], r.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 8; m = N('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1, 1, 5.5); L(c.outputs['Generated'], m.inputs[0]); L(m.outputs[0], n.inputs['Vector']); g = N('ShaderNodeMapRange'); g.inputs['From Min'].default_value, g.inputs['From Max'].default_value = cl; g.inputs['To Max'].default_value = e; L(n.outputs[0], g.inputs['Value']); x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L(g.outputs[0], x.inputs[0]); L(r.outputs[0], x.inputs[6]); x.inputs[7].default_value = lin(oblako); L(x.outputs[2], b.inputs[0]); b.inputs[1].default_value = k
def solnce(d, e, c, a=.012): l = D.lights.new('s', 'SUN'); l.energy = e; l.color = c; l.angle = a; o = D.objects.new('s', l); sc.collection.objects.link(o); o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler()
def dymka(y0, y1, z1, d, c=(1, .84, .64), an=.5):   # дымка в низине: рассеяние в ящике
    m = D.materials.new('dymka'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); v = t.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Color'].default_value = (*c, 1); v.inputs['Density'].default_value = d; v.inputs['Anisotropy'].default_value = an; t.links.new(v.outputs[0], t.nodes.new('ShaderNodeOutputMaterial').inputs['Volume']); box(-60, y0, -2, 60, y1, z1, m)
_L = []; exec(open(H0 + 'sherst.py').read())
MAST = dict(qizil=(.27, .085, .020), sari=(.36, .165, .050), kumral=(.17, .058, .024), tund=(.065, .030, .019), boz=(.34, .325, .30))   # золотисто-рыжая, светлая, тёмно-рыжая, тёмно-гнедая, серая
MEH = 1.   # длина шерсти коней сцены
def kon(x, y, z, a, t=0., pose='stoit', mast='qizil', s=.1, nod=0, pov=0, sz=1.):   # конь карабахской породы из модели карты, в позе: stoit, paset (голова к траве), idet
    if not _L: sys.path.insert(0, H0 + '../lyudi/'); cw = os.getcwd(); import lib; os.chdir(cw); _L.append(lib)
    L = _L[0]; M = np.array((L.R_walk if pose == 'idet' else L.hidle)[int(t * 24) % 24]); M = np.array([np.asarray(q) for q in M]); J = [(4, 0, -2.6, 13.6), (5, 0, -4.6, 15.6), (6, 0, -6.6, 17.2), (7, 0, -9.9, 18.2)]; A = {'paset': (44, 36, 24, -66)}.get(pose, (nod, nod * .6, 0, -nod)); G = np.eye(4)
    for (b, *p), g in zip(J, A):
        R_ = np.eye(4); R_[:3, :3] = L.Rax((1, 0, 0), g) @ L.Rax((0, 0, 1), pov / 4); p0 = (M[b] @ np.r_[p, 1])[:3]; R_[:3, 3] = p0 - R_[:3, :3] @ p0; G = G @ R_ ; M[b] = G @ M[b]
        if b == 7: M[8:11] = [G @ M[j] for j in (8, 9, 10)]
    o = L.horse(M, grey=MAST[mast], gear='none', name='kon')
    for m in o.data.materials:   # шерсть, а не лак
        b = m.node_tree.nodes['Principled BSDF']; i = b.inputs['Roughness']
        if i.links: m.node_tree.links.remove(i.links[0])
        i.default_value = .92; b.inputs['Specular IOR Level'].default_value = .08; b.inputs['Sheen Weight'].default_value = .15; [setattr(k.inputs[0], 'default_value', .15 if mast in ('qizil', 'sari') else .8) for k in m.node_tree.nodes if k.type == 'NORMAL_MAP']
    I = L.HRS; bad = [i for i, n in enumerate(I['names']) if n in ('tack', 'rein', 'stir', 'saddle')]; me = o.data; V = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', V); import bmesh; pt = I['part']
    if pose == 'paset':   # грива ложится к шее, а не торчит гребнем
        from scipy.spatial import cKDTree; V = V.reshape(-1, 3); w = I['W'][:, 3:11].sum(1); g = (pt == I['names'].index('hair')) & (w > .5); B = V[pt == I['names'].index('hbody')]; q = B[cKDTree(B).query(V[g])[1]]; V[g] = q + (V[g] - q) * .35 - [0, 0, .12]; me.vertices.foreach_set('co', V.ravel()); me.update()
    V = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3)
    if mast in ('qizil', 'sari'): hb = I['names'].index('hbody'); V = sgladit(V, I['I'][pt[I['I'][:, 0]] == hb], (pt == hb) * sm_(5.5, 8.5, I['P'][:, 2]) * np.clip(1 - I['W'][:, 7:11].sum(1), 0, 1), .55); me.vertices.foreach_set('co', V.ravel()); me.update()   # рыжий и жеребёнок: без бугров
    sherst(o, V, I, mast, int(abs(x) * 100) % 997, 70000 if s > .08 else 40000, (1. if s > .08 else 1.5) * MEH, 1 if math.cos(a) * (CAM[0] - x) + math.sin(a) * (CAM[1] - y) > 0 else -1)   # грива на сторону зрителя
    b = bmesh.new(); b.from_mesh(me); b.verts.ensure_lookup_table(); pt = I['part']; bmesh.ops.delete(b, geom=[v for v in b.verts if pt[v.index] in bad], context='VERTS'); b.to_mesh(me); b.free(); o.location = (x, y, z); o.rotation_euler = (0, 0, a); o.scale = (s, s, s * sz); return o
exec(open(H0 + 'pole_sceny.py').read())
exec(open(H0 + 'pole_sceny3.py').read())
if NAME.startswith(('mugham', 'ov', 'dervish', 'ashiq')): exec(open(H0 + 'mugam.py').read())
if NAME.startswith('ov'): exec(open(H0 + 'ohota.py').read())
if NAME.startswith(('dervish', 'ashiq')): exec(open(H0 + 'dervish.py').read())
if NAME.startswith('ashiq'): exec(open(H0 + 'ashiq.py').read())
E_ = globals()[NAME]() or {}
c = D.cameras.new('c'); c.lens = LN; o = D.objects.new('c', c); sc.collection.objects.link(o); o.location = CAM; o.rotation_euler = (Vector(TGT) - Vector(CAM)).to_track_quat('-Z', 'Y').to_euler(); sc.camera = o; c.dof.use_dof = True; c.dof.focus_distance = FOC; c.dof.aperture_fstop = E_.get('f', 6)
if os.environ.get('OPORA'): exec(compile(open(H0 + 'opora.py').read(), 'opora', 'exec')); sys.exit()   # OPORA=1: проверить опоры числом, без рендера
if os.environ.get('SUHO'): print('СОБРАНО', NAME, len(D.objects), 'вещей'); sys.exit()   # SUHO=1: только собрать сцену, без рендера
if int(W) >= 1600 and os.path.isdir(H0 + '../../../../khanates-team/tools'): sys.path.insert(0, H0 + '../../../../khanates-team/tools'); import metal; sc.render.engine = 'CYCLES'; metal.vklyuchi()   # чистовые и крупные куски считает видеокарта; METAL=0 — процессор
if os.environ.get('KRUPNO'):   # KRUPNO=x0,x1,y0,y1 в долях кадра сверху слева: кусок чистовой картины в её настоящем размере -> kr_имя.png
    k = [float(v) for v in os.environ['KRUPNO'].split(',')]; r = sc.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = k[0], k[1], 1 - k[3], 1 - k[2]; _q = _s[_s.index("sc.render.engine = 'CYCLES'"):_s.index('sc.cycles.seed = PR')]; exec(_q); sc.cycles.seed = PR[0] * 977; sc.view_settings.exposure = E_.get('exp', 0.); r.filepath = H0 + f'kr_{NAME}.png'; bpy.ops.render.render(write_still=True); print('КУСОК', NAME); sys.exit()
_t = _s[_s.index("sc.render.engine = 'CYCLES'"):].replace('.80 * st(.46, .80, xx)', '%s * st(.34, 1.02, xx)' % E_.get('ten', .80)).replace('.35 * st(.16, 0, yy)', '%s * st(.16, 0, yy)' % E_.get('verh', .12)).replace('float(sys.argv[5]) if len(sys.argv) > 5 else .2', "float(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] != '-' else E_.get('exp', 0.)"); exec(compile(_t, 'rend', 'exec'))
