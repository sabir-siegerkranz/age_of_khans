"""Вторая библиотека вещей: плоские полосы (ремни, ленты, железо), бревно с корой и трещинами, обвязка, мягкий кошель, подкова. Подключает veshi.py."""
import numpy as np
from mathutils import Matrix
ss_ = lambda a, b, t: (lambda k: k * k * (3 - 2 * k))(np.clip((np.asarray(t, float) - a) / (b - a), 0, 1))
def luch(p, d, far=3.):   # куда попал луч: точка на уже собранной сцене или None
    bpy.context.view_layer.update(); ok, q, *_ = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector(p), Vector(d), distance=far); return q if ok else None
def pol(x, y, top=.5): q = luch((x, y, top), (0, 0, -1)); return q.z if q else 0.   # высота того, что лежит в этой точке
def cmat(n, rough=.9, bump=.4, scale=60, metal=0):   # цвет из вершин (Col), мелкая фактура сверху
    m = D.materials.get(n)
    if m: return m
    m = D.materials.new(n); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Specular IOR Level'].default_value = .25; a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; t.links.new(a.outputs[0], b.inputs['Base Color'])
    ns = t.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = scale; ns.inputs['Detail'].default_value = 8; co = t.nodes.new('ShaderNodeTexCoord'); t.links.new(co.outputs['Object'], ns.inputs['Vector']); bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .004; t.links.new(ns.outputs[0], bp.inputs['Height']); t.links.new(bp.outputs[0], b.inputs['Normal']); return m
def setka(n, V, m, C=None, cyc=True):   # сетка точек V (ряды, столбцы, 3); C — цвета sRGB той же формы
    a, b = V.shape[:2]; i = np.arange(a * b).reshape(a, b); j = np.roll(i, -1, 1); e = b if cyc else b - 1; F = np.stack([i[:-1, :e], j[:-1, :e], j[1:, :e], i[1:, :e]], -1).reshape(-1, 4); o = ob(n, V.reshape(-1, 3).tolist(), [], m); me = o.data; me.clear_geometry(); me.from_pydata(V.reshape(-1, 3).tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(F))
    if C is not None: c = np.clip(C, 0, 255).reshape(-1, 3) / 255; c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.c_[c, np.ones(len(c))].ravel().astype(np.float32))
    return o
def polosa(P, side, w, th, m, bev=.0012):   # плоская полоса вдоль точек P: side — куда её ширина, w — ширина (число или по точкам)
    P = [Vector(p) for p in P]; n = len(P); side = Vector(side).normalized(); W = list(w) if hasattr(w, '__len__') else [w] * n; V = []
    for i, p in enumerate(P):
        t = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); q = t.cross(side).normalized() * th / 2; s = side * W[i] / 2; V += [p - s - q, p + s - q, p + s + q, p - s + q]
    F = [(4 * i + k, 4 * i + (k + 1) % 4, 4 * i + 4 + (k + 1) % 4, 4 * i + 4 + k) for i in range(n - 1) for k in range(4)] + [(3, 2, 1, 0), (4 * n - 4, 4 * n - 3, 4 * n - 2, 4 * n - 1)]; o = ob('polosa', [tuple(v) for v in V], F, m, None, True); b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 2; b.limit_method = 'ANGLE'; o.modifiers.new('wn', 'WEIGHTED_NORMAL'); return o
def brevno(a, b, r0, r1, seed=1, kora=.5):   # жердь: кора клочьями, продольные трещины, сучки; kora — сколько коры осталось
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; u = np.cross(d, [0, 0, 1.]) if abs(d[2]) < .9 else np.cross(d, [1., 0, 0]); u /= np.linalg.norm(u); v = np.cross(d, u); q = np.random.RandomState(seed); n = int(L / .005) + 2; m = 160; s = np.linspace(0, L, n)[:, None]; t = np.linspace(0, 2 * np.pi, m, endpoint=False)[None]
    sh = lambda N, kt, ks: sum(np.sin(q.randint(1, kt + 1) * t * q.choice((-1, 1)) + q.uniform(.3, 1) * ks * s + q.uniform(0, 6.28)) for _ in range(N)) / N ** .5
    R_ = (r0 + (r1 - r0) * s / L) * (1 + .035 * np.sin(2 * t + 2 * s + seed) + .025 * np.sin(3 * t - 5 * s)); vol = sh(8, 40, 9); rub = sh(14, 26, 120) * .6 + sh(10, 14, 60) * .5; M = ss_(.30, .55, sh(7, 4, 14) * .5 + kora); tr = np.zeros((n, m)); suk = np.zeros((n, m))
    for i in range(11):
        c = q.uniform(0, 6.28) + .10 * np.sin(s * q.uniform(4, 9) + i) + .03 * np.sin(s * 41 + i); k = q.uniform(-.2, .8) * L; l = q.uniform(.2, .6) * L; g = np.angle(np.exp(1j * (t - c))); z = ss_(k, k + .08, s) * ss_(k + l, k + l - .10, s); tr = np.maximum(tr, z * np.exp(-(g / ((.075 if i < 4 else .035) * (.4 + .6 * z))) ** 2) * (1 if i < 4 else .6))
    for i in range(max(2, int(L * 4))): g = np.angle(np.exp(1j * (t - q.uniform(0, 6.28)))) * r0; e = s - q.uniform(.08, .92) * L; suk = np.maximum(suk, np.exp(-(g ** 2 + (e * .7) ** 2) / q.uniform(.008, .014) ** 2))
    R_ = R_ + M * (.0035 + .0016 * rub) + .0006 * vol + .006 * suk * (1 - .8 * (suk > .75)) - .0085 * tr; cen = a + d * s + u * .010 * np.sin(s / L * 4.2 + seed) * np.sin(np.pi * s / L) + v * .008 * np.sin(s / L * 5 + 2 * seed) * np.sin(np.pi * s / L)
    V = cen[:, None] + R_[..., None] * (np.cos(t)[..., None] * u + np.sin(t)[..., None] * v); w = np.array((158, 128, 94.)) * (1 + .13 * vol + .08 * sh(6, 6, 8))[..., None]; k = np.array((92, 70, 52.)) * (1 + .22 * rub)[..., None]; C = w * (1 - M[..., None]) + k * M[..., None]; C = C * (1 - .45 * suk[..., None]); C = C * (1 - .85 * tr[..., None]) + np.array((26, 18, 13.)) * .85 * tr[..., None]
    for e, c0 in ((0, cen[0]), (-1, cen[-1])):   # торцы: бледные, с кольцами
        K = [c0 + (V[e] - c0) * f for f in (.94, .6, .3, .02)]; T = [np.tile(np.array((172, 142, 104.)) * f, (m, 1)) for f in (.8, 1., .86, .7)]
        if e: V = np.concatenate([V, np.stack(K)]); C = np.concatenate([C, np.stack(T)])
        else: V = np.concatenate([np.stack(K[::-1]), V]); C = np.concatenate([np.stack(T[::-1]), C])
    return setka('brevno', V, cmat('brevno', .92, .5, 90), C)
def obvyazka(x, y, z, yc, ry, rz, m, r=.0075, n=3, h=.72):   # верёвка крест-накрест: жердь вдоль x лежит перед столбом; yc — середина петли по y, ry и rz — её полуоси
    for k in (1, -1):
        for i in range(n):
            e = (i - (n - 1) / 2) * r * 2.15; P = []
            for j in range(20): a = 2 * math.pi * j / 20; c, s = math.cos(a), math.sin(a); f = (abs(c) ** 3 + abs(s) ** 3) ** (-1 / 3); P.append((x + k * rz * s * f * h + e, yc - ry * c * f - (.004 if k < 0 else 0), z + rz * s * f - k * e * h * .8))
            curve(P, r, m, True)
    curve([(x + .02, yc - ry - .006, z - .01), (x + .035, yc - ry - .016, z - .05), (x + .028, yc - ry - .004, z - .10), (x + .04, yc - ry + .004, z - .15)], r * .8, m); curve([(x + .01, yc - ry - .006, z), (x - .01, yc - ry - .018, z - .04), (x + .005, yc - ry - .004, z - .12)], r * .8, m)
def koshel(x, y, z, m, cord, s=1., a=-1.57, seed=3):   # мягкий осевший мешочек: сборки к горлу, шнурок с узлом и двумя концами
    from scipy.interpolate import PchipInterpolator as PI
    pr = np.array([(.001, .0), (.050, .0), (.074, .005), (.087, .022), (.084, .042), (.064, .064), (.038, .082), (.019, .095), (.016, .101), (.020, .108), (.035, .121), (.049, .130), (.054, .131)]); k = np.linspace(0, 1, len(pr)); u = np.linspace(0, 1, 110); r, h = PI(k, pr[:, 0])(u), PI(k, pr[:, 1])(u); q = np.random.RandomState(seed); n = 240; t = np.linspace(0, 2 * np.pi, n, endpoint=False)[None]; u, r, h = u[:, None], r[:, None], h[:, None]
    f = 11; w = t + .16 * np.sin(2 * t + seed) + .10 * np.sin(3 * t + 1) + .10 * np.sin(u * 7 + 2 * t); g = 1 - np.abs(np.sin(w * f / 2)) ** .55 ; A = ss_(.20, .58, u) * .30 * (1 - ss_(.72, .9, u)) + ss_(.68, .85, u) * .24; dl = .55 + .45 * np.sin(np.floor(w * f / 2 / np.pi) * 2.4 + 1); A = A * (1 - (1 - ss_(.34, .62, u)) * dl)   # складки разной длины
    r = r * (1 - A * g * 1.6 + .07 * np.sin(2 * t + 1.1) * (1 - u) + .045 * np.sin(3 * t + 2.) * (1 - u) + .02 * np.sin(7 * t + 9 * u)); hz = h * (1 + .10 * np.sin(t + 2.) * ss_(.2, .5, u)) + .010 * np.sin(4 * t + 1) * ss_(.8, 1, u) - .004 * np.sin(5 * t) * ss_(.15, .4, u) * (1 - ss_(.5, .6, u)); X = r * np.cos(t) + .026 * (h / .13) ** 1.6; Y = r * np.sin(t) - .010 * (h / .13) ** 1.6
    P = lambda i, j, e=0.: (lambda p, c: tuple(np.array((x, y, z)) + s * (p + (p - c) / (np.linalg.norm(p - c) + 1e-9) * e)))(np.array((X[i, j % n], Y[i, j % n], hz[i, j % n])), np.array((X[i].mean(), Y[i].mean(), hz[i].mean() - .01))); V = np.stack([X * s + x, Y * s + y, hz * s + z], -1); o = setka('koshel', V, m); e = o.modifiers.new('s', 'SOLIDIFY'); e.thickness = .0022 * s; e.offset = -1; e = o.modifiers.new('v', 'SUBSURF'); e.levels = e.render_levels = 1
    i0 = int(np.argmin(np.abs(u[:, 0] - .665))); c = V[i0].mean(0); [ring(c[0], c[1], c[2] + d * s, .0175 * s, .0026 * s, cord, (.06 * e, .05 * e, e)) for e, d in enumerate((-.0045, 0, .0045))]; j = int((a % 6.283) / 6.283 * n); k0 = P(i0, j, .004); kn = sph(*k0, .0062 * s, cord, .8)
    for g, j2, L in ((1, 14, .05), (-1, -11, .03)):   # концы сбегают по боку и ложатся на ковёр
        B = [k0] + [P(i, j + int(j2 * f_), .0045) for i, f_ in ((i0 - 8, .3), (i0 - 20, .6), (i0 - 34, .8), (i0 - 50, 1.), (i0 - 62, 1.1))]; e = B[-1]; dx, dy = math.cos(a + g * .5), math.sin(a + g * .5); B += [(e[0] + dx * .012, e[1] + dy * .012, z + .006), (e[0] + dx * L, e[1] + dy * L, z + .004), (e[0] + dx * L + g * .03, e[1] + dy * L * 1.1, z + .004)]; curve(B, .0023 * s, cord); sph(*B[-1], .0048 * s, cord)
    return o
def podkova2(x, y, z, a, m, s=1., tilt=None):   # подкова: плоская полоса с жёлобом и гвоздевыми дырками; tilt=(куда, насколько поднята)
    T = np.linspace(-2.5, 2.5, 90); c = np.stack([.072 * np.sin(T), -.084 * np.cos(T) + .010 * np.abs(np.sin(T))], 1); d = np.gradient(c, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; nr = np.stack([d[:, 1], -d[:, 0]], 1); w = .0140 * (1 - .32 * (np.abs(T) / 2.5) ** 2); h = .0075
    S = [(-1, .0), (-1, h * .8), (-.86, h), (.10, h), (.20, h - .0032), (.52, h - .0032), (.62, h), (.90, h), (1, h * .8), (1, 0)]; V = np.stack([np.c_[c + nr * (w * e)[:, None], np.full(len(T), g)] for e, g in S], 1); J = ss_(2.15, 1.85, np.abs(T)); V[:, 4:6, 2] = h - .0032 * J[:, None]; b = V.shape[1]; n = len(T)   # жёлоб не доходит до пяток
    F = [(i * b + k, i * b + (k + 1) % b, (i + 1) * b + (k + 1) % b, (i + 1) * b + k) for i in range(n - 1) for k in range(b)] + [tuple(range(b))[::-1], tuple((n - 1) * b + k for k in range(b))]; o = ob('podkova', V.reshape(-1, 3).tolist(), F, m, None, True); e = o.modifiers.new('es', 'EDGE_SPLIT'); e.split_angle = .6; O = [o]; dy = mat('dyra', (8, 6, 5), 1)
    for t in (-1.72, -1.28, -.84, .84, 1.28, 1.72): i = int(np.argmin(np.abs(T - t))); p = c[i] + nr[i] * w[i] * .36; f = math.atan2(d[i, 1], d[i, 0]); q = box(-.0036, -.0020, 0, .0036, .0020, h - .0029, dy); q.matrix_world = Matrix.Translation((*p, 0)) @ Matrix.Rotation(f, 4, 'Z'); O.append(q)
    M = Matrix.Translation((x, y, z)) @ (Matrix.Rotation(tilt[1], 4, Vector((-math.sin(tilt[0]), math.cos(tilt[0]), 0))) if tilt else Matrix()) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Scale(s, 4); bpy.context.view_layer.update()
    for q in O: q.matrix_world = M @ q.matrix_world
    return o
def sgladit(V, T, mask, sig=.45):   # сгладить бугры: размыть точки по соседям на sig, где mask; дубли на швах двигаются вместе
    _, u, inv = np.unique(np.round(V, 4), axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); P = V[u].copy(); E = np.unique(np.sort(np.concatenate([inv[T[:, [0, 1]]], inv[T[:, [1, 2]]], inv[T[:, [2, 0]]]]), 1), axis=0); E = E[E[:, 0] != E[:, 1]]; E = np.concatenate([E, E[:, ::-1]]); n = len(P); k = np.maximum(np.bincount(E[:, 0], minlength=n), 1); M = np.zeros(n); np.maximum.at(M, inv, mask); e = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1).mean(); it = int(min(80, max(2, 4 * sig * sig / e / e)))
    for _ in range(it): A = np.stack([np.bincount(E[:, 0], P[E[:, 1], c], minlength=n) for c in range(3)], 1) / k[:, None]; P += .5 * M[:, None] * (A - P)
    print('сглажено: ребро %.3f, проходов %d' % (e, it)); return P[inv]
