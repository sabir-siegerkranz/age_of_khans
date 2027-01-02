"""ART-56. Шлем воина: плоский наносник по оси носа в скобе у обода и бармица из настоящих колец, которая ложится на щёки, шею и плечи.
Ставится после головы и платья: shlem(M). Шапка в рецепте: dict(k='helmet', v4=1). Образец: кулахуд, стальная чаша, скользящий наносник с листом на конце."""
import math
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mh import lin, mesh
from hats import tube, ball


def kolca(M, name, P, N, T, mt, r=.045, w=.0095, tilt=28, zhiv=1.):
    """Кольца одной сеткой: P середины, N наружу, T вдоль ряда; соседние ряды наклонены навстречу, как в плетении."""
    a = np.linspace(0, 2 * np.pi, 11)[:-1]; b = np.linspace(0, 2 * np.pi, 5)[:-1]; A, B_ = np.meshgrid(a, b, indexing='ij'); R = r + w * np.cos(B_)
    L = np.stack([R * np.cos(A), R * np.sin(A), w * np.sin(B_)], -1).reshape(-1, 3); na, nb = len(a), len(b)
    T = T - (T * N).sum(1, keepdims=True) * N; T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; U = np.cross(N, T); g_ = np.random.default_rng(len(P)); tl = np.radians(tilt + g_.normal(0, 13 * zhiv, (len(P), 1))); s = np.sin(tl); c = np.cos(tl); P = P + T * g_.normal(0, r * .13 * zhiv, (len(P), 1)) + U * g_.normal(0, r * .10 * zhiv, (len(P), 1))   # кольца живые: ряд не сливается в валик
    N2 = N * c + U * s; U2 = U * c - N * s   # кольцо наклонено вокруг своего ряда
    V = (P[:, None] + L[None, :, :1] * T[:, None] + L[None, :, 1:2] * U2[:, None] + L[None, :, 2:] * N2[:, None]).reshape(-1, 3); k = na * nb
    q = np.array([[i * nb + j, ((i + 1) % na) * nb + j, ((i + 1) % na) * nb + (j + 1) % nb, i * nb + (j + 1) % nb] for i in range(na) for j in range(nb)]); F = (q[None] + np.arange(len(P))[:, None, None] * k).reshape(-1, 4)
    me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(len(F) * 4); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(len(F)) * 4)
    me.update(calc_edges=True); me.polygons.foreach_set('use_smooth', [True] * len(F)); me.materials.append(mt); o = bpy.data.objects.new(name, me); M.sc.collection.objects.link(o); return o


def shlem(M):
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); hp = M.obod; front = -math.pi / 2
    steel = M.mat('stal2', lin('9a9a94'), .30, Metallic=1.); zh = M.mat('kolco', lin('8e8e88'), .34, Metallic=1.); latun = M.mat('latun', lin('b88a3a'), .34, Metallic=.95); dark = M.mat('podbarm', lin('1a1816'), .9)
    # ---- наносник: полоса стоит перед спинкой носа, лист чуть выше кончика
    nx = 0.; zt = M.nz + .20; y0 = float(hp(front, .10, .30)[1]); z0 = float(hp(front, .10, .30)[2])
    def nos(z):   # насколько выступает лицо по оси
        q = [M.bvh.ray_cast(Vector((x, -6, z)), Vector((0, 1, 0)))[0] for x in (-.05, 0, .05)]; q = [h.y for h in q if h]; return min(q) if q else -.6
    zs = np.linspace(z0, zt, 40); yr = float(hp(front, .10, .02)[1]); zr = float(hp(front, .10, .02)[2])
    ye = nos(zt) - .07
    for _ in range(40):   # прямая от обода до листа нигде не режет нос
        y = np.where(zs > zr, y0 + (yr - y0) * (z0 - zs) / max(1e-6, z0 - zr), yr + (ye - yr) * (zr - zs) / (zr - zt)); g = max(yy - nos(z) + .045 for z, yy in zip(zs, y) if z < zr - .1)
        if g < 1e-3: break
        ye -= g
    u = (z0 - zs) / (z0 - zt); wd = np.interp(u, [0, .70, .80, .86, 1.], [.060, .054, .078, .082, .004])   # плоская пластина, на конце узкий лист с остриём: не ложка
    V = []; F = []
    for (z, yy, w) in zip(zs, y, wd): V += [(nx - w, yy, z), (nx - w * .12, yy - .011, z), (nx + w * .12, yy - .011, z), (nx + w, yy, z)]
    for j in range(len(zs) - 1):
        for i in range(3): F.append([j * 4 + i, j * 4 + i + 1, (j + 1) * 4 + i + 1, (j + 1) * 4 + i])
    o, _ = mesh('nanosnik', M.pose(np.array(V, float), True), F); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = .014; q.offset = 0; q = o.modifiers.new('b', 'BEVEL'); q.width = .003; q.segments = 2; o.data.materials.append(steel)
    for z_ in (.20, .05):   # скоба: две латунные петли поперёк полосы и винт
        c = hp(front, .10, z_); tube(M, [c + np.array(d) for d in ((-.105, .10, 0), (-.085, -.045, 0), (.085, -.045, 0), (.105, .10, 0))], .020, latun)
    ball(M, hp(front, .10, .125) + np.array([0, -.035, 0]), .034, latun, (1, .6, 1))
    # ---- бармица: столбцы падают от обода и ложатся на то, что под ними
    def dr(o): e = o.evaluated_get(dg); m = e.to_mesh(); W = np.array(o.matrix_world); v = np.array([x.co[:] for x in m.vertices]) @ W[:3, :3].T + W[:3, 3]; return BVHTree.FromPolygons([tuple(x) for x in v], [tuple(p.vertices) for p in m.polygons])
    odezhda = [dr(o) for o in M.sc.objects if o.type == 'MESH' and o.name.split('.')[0] in ('coat', 'robe', 'shirt')]
    st = .058; E = np.eye(3); org = M.pose(np.zeros((1, 3)) + [0, 0, 8.], True)[0]; Rm = np.stack([M.pose(np.array([[0, 0, 8.]]) + E[i], True)[0] - org for i in range(3)], 1); back = lambda p: Rm.T @ (p - org) + [0, 0, 8.]
    per = 2 * math.pi * (M.hrx + M.hry) / 2; op = math.radians(50); n = int((2 * math.pi - 2 * op) / (2 * math.pi) * per * .98 / st); rows = 46; A = front + op + (2 * math.pi - 2 * op) * np.arange(n) / (n - 1)
    cen = np.array([0, M.hcy, 0]); G = np.zeros((rows, n, 3)); leg = np.zeros(n); G[0] = [hp(a, .035, .04) for a in A]
    gub = M.mz   # ниже скул край сходится к подбородку и закрывает щёки
    for j in range(1, rows):
        for i in range(n):
            p = G[j - 1, i]; d = p - cen; d[2] = 0; rr = np.linalg.norm(d); d /= rr; q = p + np.array([0, 0, -st]) + d * (-.010 if p[2] > gub - .25 else .022) + d * st * .75 * leg[i]   # у скул прилегает, ниже подбородка расходится, на плече скользит наружу
            e = min(i, n - 1 - i) / (n * .22)
            if e < 1 and q[2] < M.ez - .05 and q[2] > gub - .9: t = np.array([-d[1], d[0], 0]) * (1 if i < n / 2 else -1); q = q - t * .012 * (1 - e)   # передние столбцы тянутся вперёд
            h = M.bvh.find_nearest(Vector(q), .5)
            if h[0]:
                nn = np.array(h[1]); g = (q - np.array(h[0])) @ nn
                if g < .075: q = q + nn * (.075 - g)
            w = M.pose(q[None], True)[0]
            for T_ in odezhda:
                h = T_.find_nearest(Vector(w), .6)
                if h[0]:
                    nn = np.array(h[1]); nn = nn if nn[2] > -.2 else -nn; g = (w - np.array(h[0])) @ nn
                    if g < .07: w = w + nn * (.07 - g); leg[i] = 1
            G[j, i] = back(w)
        for _ in range(2): G[j, 1:-1] = G[j, 1:-1] * .5 + .25 * (G[j, :-2] + G[j, 2:])
        v = G[j] - G[j - 1]; L = np.linalg.norm(v, axis=1, keepdims=True); G[j] = G[j - 1] + v / L * np.clip(L, st * .8, st * 1.25)   # кольца не растягиваются
    W = M.pose(G.reshape(-1, 3), True).reshape(rows, n, 3); Tt = np.gradient(W, axis=1); Td = np.gradient(W, axis=0); N = np.cross(Td, Tt); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9
    c0 = M.pose(cen[None] + [0, 0, 7.5], True)[0]; out = (W - c0); out[..., 2] *= .2; N *= np.where((N * out).sum(2, keepdims=True) < 0, -1, 1)
    X = W.copy(); X[1::2, :-1] = (W[1::2, :-1] + W[1::2, 1:]) / 2   # ряды вразбежку
    jj, ii = np.mgrid[0:rows, 0:n]; tesno = np.linalg.norm(Tt, axis=2) < .080   # на щеке столбцы тесные: кольцо через одно, вразбежку и почти плашмя, иначе ряд сливается в валик
    X = np.where(tesno[..., None], W, X)
    for s in (0, 1):
        for g, tl in ((tesno & ((ii + jj) % 2 == 0), 13), (~tesno & ((s == 0) | (ii < n - 1)), 30)):
            k = g & (jj % 2 == s)
            if k.any(): kolca(M, 'barmica', X[k], N[k], Tt[k], zh, r=.047 if tl == 13 else .045, w=.0100 if tl == 13 else .0095, tilt=tl if s else -tl, zhiv=.45 if tl == 13 else 1.)
    kolca(M, 'kaima', W[-1], N[-1], Tt[-1], latun, r=.050, w=.012, tilt=12); kolca(M, 'kaima2', np.concatenate([W[::1, 0], W[::1, -1]]), np.concatenate([N[:, 0], N[:, -1]]), np.concatenate([Td[:, 0], Td[:, -1]]), latun, r=.045, w=.011, tilt=12)
    Wi = W - N * .030; f = [[j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i] for j in range(rows - 1) for i in range(n - 1)]; o, _ = mesh('podbarm', Wi.reshape(-1, 3), f); o.data.materials.append(dark)
    # ---- кольчуга на плечах: те же кольца вместо крапчатой ткани
    co = [o for o in M.sc.objects if o.type == 'MESH' and o.name.split('.')[0] == 'coat']
    if co and M.C['dress'].get('k') == 'mail':
        T_ = dr(co[0]); P = []; Nn = []; par = []
        for j, z in enumerate(np.arange(4.55, 6.75, st * .92)):
            for x in np.arange(-2.6, 2.6, st * 1.05) + (j % 2) * st * .52:
                h = T_.ray_cast(Vector((x, -7, z)), Vector((0, 1, 0)))
                if h[0] and h[1].y < -.12: P.append(h[0]); Nn.append(h[1]); par.append(j % 2)
        P = np.array(P); Nn = np.array(Nn); par = np.array(par); P = P + Nn * .012
        vy = np.array([[1., 0, 0]])
        for s in (0, 1): m = par == s; kolca(M, 'kolchuga', P[m], Nn[m], np.repeat(vy, m.sum(), 0), zh, tilt=30 if s else -30)
    z_ = W[..., 2]; print('нос-рот %.3f' % (M.nz - M.mz)); print('шлем: столбцов %d, рядов %d, низ бармицы %.2f..%.2f, край у рта x %.2f / %.2f, наносник %.2f..%.2f, нос %.2f, глаза %.2f' % (n, rows, z_[-1].min(), z_[-1].max(), G[np.abs(G[:, 0, 2] - M.mz).argmin(), 0, 0], G[np.abs(G[:, -1, 2] - M.mz).argmin(), -1, 0], zt, z0, M.nz, M.ez), flush=True)
