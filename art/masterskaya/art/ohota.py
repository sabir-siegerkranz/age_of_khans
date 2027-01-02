"""Большая охота: сокол, тазы, фазаны, сайгаки, конь гладкой масти, сцена. Читает pole.py (имя ov); ov_proba — звери и птица отдельно.
Узоры рисует tex_ohota.py, людей считает lyudi/dvor/lyudi_ohota.py."""
sys.path.insert(0, H0 + '../lyudi/')
SH['narinc'] = ((204, 128, 58), (84, 42, 20), (62, 32, 18)); MAST['narinc'] = (.40, .17, .05)
def perya(n, V, F, C, m):   # пучок перьев одной сеткой, цвет по точкам
    me = D.meshes.new(n); V = np.concatenate(V); me.from_pydata(V.tolist(), [], np.concatenate(F).tolist()); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.c_[_lin(np.concatenate(C)), np.ones(len(V))].ravel().astype(np.float32)); me.materials.append(m); o = D.objects.new(n, me); sc.collection.objects.link(o); return o
class Pero:   # складывает перья: корень, куда смотрит, нормаль, длина, ширина, cv(t, s) -> цвет; t вдоль, s поперёк -1..1
    def __init__(s): s.V, s.F, s.C, s.n = [], [], [], 0
    def put(s, p, d, nr, L, w, cv, k=7, izg=.0, ost=.55):
        d = np.asarray(d, float); d = d / (np.linalg.norm(d) + 1e-9); nr = np.asarray(nr, float); nr = nr - d * (nr @ d); nr /= np.linalg.norm(nr) + 1e-9; b = np.cross(d, nr); t = np.linspace(0, 1, k)[:, None]; a = np.linspace(-1, 1, 5)[None]; W = w * (np.sin(np.pi * np.clip(t, 0, 1) ** ost * .97) ** .55 * .92 + .08)
        P = np.asarray(p, float) + d * (t * L)[..., None] + b * (a * W / 2)[..., None] + nr * ((1 - a ** 2) * w * .13 + izg * L * t ** 2)[..., None]; T, S_ = np.broadcast_arrays(t, a); i = np.arange(k * 5).reshape(k, 5); s.V.append(P.reshape(-1, 3)); s.C.append(np.clip(cv(T.ravel(), S_.ravel()), 0, 255)); s.F.append(np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4) + s.n); s.n += k * 5
def telo_per(K, os_, ra, n, cvet, L, w, q, a0=0., naklon=.16):   # перья рядами по телу: os_(s) ось, ra(s) -> (вбок, вперёд-назад); s от шеи к хвосту
    for s in np.linspace(0, 1, n):
        c = os_(s); d = os_(min(1, s + .02)) - os_(max(0, s - .02)); d /= np.linalg.norm(d); rx, ry = ra(s); x = np.array((1., 0, 0)); y = np.cross(d, x); m = max(7, int(6.28 * (rx + ry) / 2 / (w(s) * .52)))
        for j in range(m):
            a = 6.2832 * (j + .5 * (int(s * (n - 1) + .5) % 2)) / m + q.normal(0, .03); nr = x * math.cos(a) / rx + y * math.sin(a) / ry; nr /= np.linalg.norm(nr); p = c + x * rx * math.cos(a) + y * ry * math.sin(a); e = .02; c2 = ra(min(1, s + e)); dr = ((c2[0] - rx) + (c2[1] - ry)) / 2 / e; K.put(p, d * 1. + nr * (naklon + np.clip(dr * .5, -.5, .5)) + q.normal(0, .03, 3), nr, L(s) * q.uniform(.9, 1.1), w(s), cvet(s, a, q), 6)
mix_ = lambda a, b, k: np.asarray(a, float) * (1 - np.asarray(k)[..., None]) + np.asarray(b, float) * np.asarray(k)[..., None]
def sokol(s=1.):
    """балобан на рукавице: белёсая грудь в каплях, сизо-бурая спина со светлой каймой, тёмный ус, жёлтые лапы, красные опутенки с бубенцами. Дециметры: лапы в нуле, клюв к -y"""
    q = np.random.RandomState(4); K = Pero(); vol = _volos('pero', .58, .15); os_ = lambda t: np.array((0, .10 + .95 * t - .28 * t * t - .22 * (1 - t) ** 3, 3.42 - 2.72 * t)); ra = lambda t: (float(np.interp(t, (0, .12, .35, .6, .85, 1), (.43, .58, .80, .74, .50, .26))), float(np.interp(t, (0, .12, .35, .6, .85, 1), (.46, .60, .78, .70, .46, .22))))
    SP, SV, GR, KA = (78, 66, 62), (206, 176, 138), (244, 232, 208), (70, 46, 34)
    def cv(t, a, r):
        f = max(0, -math.cos(a - math.pi / 2)) if 0 else None; fr = math.sin(a)   # y = d×x: +1 спина или грудь, знак ниже
        grud = sm_(.05, -.25, ZN * fr); j = r.uniform(.88, 1.1)
        def g(u, v): sp = mix_(SP, SV, (sm_(.66, .9, np.abs(v)) + sm_(.80, .95, u)).clip(0, 1) * .75); gr = mix_(GR, KA, sm_(.42, .16, np.hypot((u - .66) * 1.3, v * .70)) * (.95 if t > .14 else .3)); return (sp * (1 - grud) + gr * grud) * j
        return g
    d0 = os_(.5) - os_(.4); ZN = np.sign(np.cross(d0, (1., 0, 0))[1])   # где спина
    telo_per(K, os_, ra, 36, cv, lambda t: .24 + .14 * t, lambda t: .15 + .06 * t, q, naklon=.05); hc = np.array((0, -.20, 3.50))
    # голова: мелкое перо вокруг шара, темя тёмное, ус под глазом, щёки светлые
    for i in range(760):
        z = 1 - 2 * (i + .5) / 760; f = i * 2.39996; n_ = np.array((math.sqrt(1 - z * z) * math.cos(f), math.sqrt(1 - z * z) * math.sin(f), z)); e = n_ * (.43, .52, .42); p = hc + e
        if n_[1] < -.93: continue
        us = math.exp(-((abs(n_[0]) - .68) / .16) ** 2) * sm_(.05, -.25, n_[2]) * sm_(.25, -.25, n_[1]); tem = sm_(.28, .50, n_[2] + .10 * n_[1]); c = mix_(mix_(GR, SP, np.array(tem)), KA, np.array(us * .9)); d = np.array((n_[0] * .35, .9, -.55 - .2 * n_[2])); K.put(p, d - n_ * (d @ n_) + n_ * .10, n_, .17, .10, (lambda c: lambda u, v: np.tile(c, (len(u), 1)) * (1.06 - .22 * (np.abs(v) > .9))[:, None])(c * q.uniform(.9, 1.1)), 4)
    # крылья сложены: кроющие рядами, маховые длинные до конца хвоста
    for sd in (1, -1):
        for r_, (m, L0, w0, z0, dz) in enumerate(((7, .55, .26, 3.0, 1.0), (8, .72, .28, 2.72, 1.15), (9, 1.05, .28, 2.45, 1.25))):
            for i in range(m): f = i / (m - 1); p = np.array((sd * (.50 + .30 * math.sin(math.pi * min(1, f * .8 + .25)) + .05 * r_), -.34 + .30 * f + .48 * f + .16 * r_, z0 - dz * f * .9)); K.put(p, (-sd * .10, .34, -1), (sd, .25 + .5 * f, .15), L0, w0, lambda u, v: mix_(SP, SV, (sm_(.62, .9, np.abs(v)) + sm_(.86, .97, u)).clip(0, 1) * .85), 7)
        for i in range(10): f = i / 9; p = np.array((sd * (.74 - .30 * f), .12 + .62 * f, 1.95 - .05 * f)); K.put(p, (-sd * (.18 + .10 * f), .34 + .06 * f, -1), (sd, .9 * f + .2, .2), 2.15 - .10 * i * (1 - f * .3), .27, lambda u, v: mix_((58, 48, 46), (196, 168, 132), (np.sin(u * 30) > .55) * (v < .2) * .8 + sm_(.8, .95, np.abs(v)) * .3), 14, -.03)
    for i in range(9): a = (i - 4) * .05; K.put((a * 1.2, .80 + .02 * abs(i - 4), .95), (a * .22, .40, -1), (0, 1, .3), 2.35, .27, lambda u, v: mix_((112, 90, 76), (228, 204, 166), (np.sin(u * 26) > .35) * .8 + (u > .95) * .5), 20)
    for sd in (1, -1):   # штаны
        for i in range(70): a = q.uniform(0, 6.28); z = q.uniform(.35, 1.0); r_ = .10 + .16 * z; n_ = np.array((math.cos(a), math.sin(a), 0)); K.put((sd * .30 + n_[0] * r_, .18 + n_[1] * r_, z), n_ * .12 + (0, .05, -1), n_, .30, .15, lambda u, v: mix_(GR, KA, sm_(.16, .05, np.abs(v)) * sm_(.3, .6, u) * .9), 5)
    do = set(D.objects); perya('perya', K.V, K.F, K.C, vol); pillow_ = mat('pod_pero', (150, 120, 96), .9); setka('vnutri', np.stack([os_(t)[None] + np.stack([.93 * ra(t)[0] * np.cos(np.linspace(0, 6.283, 25)[:-1]), .93 * ra(t)[1] * np.sin(np.linspace(0, 6.283, 25)[:-1]), np.zeros(24)], 1) for t in np.linspace(0, 1, 16)]), pillow_); o = sph(*hc, .40, pillow_, .98)
    zh = mat('vosk', (232, 176, 44), .42, 0, .5, 60, .15, None, .2); kl = mat('klyuv', (62, 66, 78), .25, 0, .1, 40, .2); kog = mat('kogot', (24, 20, 20), .25); gl = mat('glaz_s', (26, 12, 6), .04, 0, 0, 3, 0)
    curve([(0, -.58, 3.56), (0, -.74, 3.57), (0, -.86, 3.49), (0, -.93, 3.33), (0, -.89, 3.20)], .150, kl, taper=lambda t: 1 - .88 * t ** 1.1); curve([(0, -.56, 3.43), (0, -.70, 3.40), (0, -.79, 3.37)], .085, kl, taper=lambda t: 1 - .6 * t); curve([(0, -.56, 3.56), (0, -.66, 3.575), (0, -.72, 3.56)], .155, zh, taper=lambda t: 1.05 - .1 * t)
    for sd in (1, -1):
        e = (sd * .315, -.50, 3.60); sph(*e, .112, gl); n_ = Vector((sd * .80, -.58, .05)).normalized(); ring(*(Vector(e) + n_ * .045), .108, .022, zh, n_.to_track_quat('Z', 'Y').to_euler()); sph(*(Vector(e) + n_ * .095 + Vector((-.02, -.02, .05))), .020, mat('blik', (255, 244, 226), .3, 0, 0, 3, 0, ((255, 244, 226), 1.2)) if not D.materials.get('blik') else D.materials['blik']); curve([(sd * .16, -.66, 3.70), (sd * .30, -.62, 3.735), (sd * .42, -.44, 3.72)], .040, mat('brov_s', (92, 74, 64), .8) if not D.materials.get('brov_s') else D.materials['brov_s'])
        rod((sd * .30, .16, .50), (sd * .28, .02, .06), .085, zh, .075)
        for a, L_ in ((-.35, .42), (.05, .50), (.45, .42), (2.9, .30)): dx, dy = math.sin(a) * sd, -math.cos(a); curve([(sd * .28, .02, .08), (sd * .28 + dx * L_ * .5, .02 + dy * L_ * .5, .12), (sd * .28 + dx * L_, .02 + dy * L_, -.02)], .062, zh, taper=lambda t: 1.1 - .3 * t); curve([(sd * .28 + dx * L_, .02 + dy * L_, .0), (sd * .28 + dx * (L_ + .11), .02 + dy * (L_ + .11), -.03), (sd * .28 + dx * (L_ + .13), .02 + dy * (L_ + .13), -.16)], .042, kog, taper=lambda t: 1 - .85 * t)
        ring(sd * .29, .08, .30, .105, .038, velv, (.2, 0, 0)); sph(sd * .40, -.02, .20, .085, gold_ if 'gold_' in globals() else silver); curve([(sd * .29, -.02, .28), (sd * .34, -.22, .02), (sd * .20, -.30, -.55), (sd * .26, -.22, -1.15)], .028, velv)
    return vmeste(do, (0, 0, 0), (0, 0, 0), s * .1)
def fazan(seed=0, s=1.):   # петух-фазан головой вниз, лапы связаны вверху: медная грудь в тёмных чешуйках, зелёная шея, белое кольцо, длинный полосатый хвост. Дециметры, лапы в нуле
    q = np.random.RandomState(seed + 20); K = Pero(); os_ = lambda t: np.array((.05 * math.sin(3 * t), -.10 - .55 * math.sin(math.pi * t) * .6, -4.3 + 3.35 * t)); R_ = lambda t: float(np.interp(t, (0, .10, .26, .48, .75, 1), (.20, .22, .36, .74, .66, .22))); ra = lambda t: (R_(t), R_(t) * .95)
    def cv(t, a, r):
        j = r.uniform(.88, 1.12); z = (26, 92, 74) if t < .17 else (240, 232, 214) if t < .225 else (190, 78, 32) if t < .62 else (208, 142, 66) if a % 6.28 < 3.14 else (150, 84, 40); kr = (16, 50, 60) if t < .17 else (230, 220, 200) if t < .225 else (44, 20, 30)
        return lambda u, v: mix_(z, kr, sm_(.72, .92, np.maximum(u, np.abs(v) * .96)) * .9) * j
    telo_per(K, os_, ra, 30, cv, lambda t: .26 + .30 * t, lambda t: .13 + .13 * min(1, t * 1.6), q)
    for sd in (1, -1):
        for i in range(8): f = i / 7; K.put((sd * (.52 + .12 * f), -.30 + .35 * f, -2.75 + .1 * f), (sd * (.30 + .1 * f), .12, 1 - .2 * f), (sd, -.5 + f, 0), 1.5 - .5 * f, .27, lambda u, v: mix_((150, 104, 62), (236, 206, 150), (np.sin(u * 34) > .3) * .7), 12)
    for i in range(7): a = (i - 3) * .05; K.put((a, .12, -1.20), (a * .5, .85, -.05 + .05 * abs(i - 3)), (1, 0, .25), 4.6 - .55 * abs(i - 3), .24, lambda u, v: mix_((176, 124, 70), (40, 26, 22), (np.sin(u * 62) > .45) * .9 * (np.abs(v) < .92)), 44, 0)
    do = set(D.objects); perya('faz', K.V, K.F, K.C, _volos('pero_f', .36, .1)); m = mat('pod_f', (120, 60, 30), .9) if not D.materials.get('pod_f') else D.materials['pod_f']; setka('vn', np.stack([os_(t)[None] + .9 * R_(t) * np.stack([np.cos(np.linspace(0, 6.283, 17)[:-1]), np.sin(np.linspace(0, 6.283, 17)[:-1]), np.zeros(16)], 1) for t in np.linspace(0, 1, 20)]), m); h = os_(0); g = mat('faz_g', (20, 84, 76), .22, .5, .4, 60, .3) if not D.materials.get('faz_g') else D.materials['faz_g']; sph(h[0], h[1] - .02, h[2] - .12, .24, g, 1.1); rd = D.materials.get('faz_k') or mat('faz_k', (196, 30, 30), .6, 0, .6, 60, .2)
    for sd in (1, -1): o = sph(h[0] + sd * .15, h[1] - .08, h[2] - .14, .13, rd); sph(h[0] + sd * .265, h[1] - .12, h[2] - .12, .035, D.materials.get('glaz_s') or mat('glaz_s', (26, 12, 6), .04, 0, 0, 3, 0)); rod((sd * .12, 0, -.95), (sd * .05, 0, .12), .045, D.materials.get('lapa') or mat('lapa', (150, 128, 104), .6))
    curve([(h[0], h[1] - .18, h[2] - .22), (h[0], h[1] - .32, h[2] - .34), (h[0], h[1] - .34, h[2] - .46)], .07, D.materials.get('klyuv_f') or mat('klyuv_f', (206, 190, 150), .4), taper=lambda t: 1 - .8 * t); return vmeste(do, (0, 0, 0), (0, 0, 0), s * .1)
def zver(P, res, cf, n, kosm=None, sh=(.10, .030), s=.1, seed=5, raz=.6, blesk=.15):
    """зверь одной кожей из капсул (lyudi/sdf.py), короткая гладкая шерсть по ходу тела; cf(V, N) — цвет; kosm — (точки, направление, длина, ширина, цвет) длинные пряди"""
    import sdf; do = set(D.objects); V, F = sdf.solid(P, res, raz); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N_ = np.zeros_like(V); [np.add.at(N_, F[:, k], fn) for k in range(3)]; N_ /= np.linalg.norm(N_, axis=1)[:, None] + 1e-9
    if ((V - V.mean(0)) * N_).sum(1).mean() < 0: F = F[:, ::-1]; N_ = -N_
    C = cf(V, N_); me = D.meshes.new('zver'); me.from_pydata(V.tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(F)); me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.c_[_lin(C), np.ones(len(V))].ravel().astype(np.float32)); o = D.objects.new('zver', me); sc.collection.objects.link(o); m = _volos('shkura', .55, .3); me.materials.append(m); q = np.random.RandomState(seed)
    if n:
        ar = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); J = q.choice(len(F), n, p=ar / ar.sum()); B = q.dirichlet((1, 1, 1), n); mx = lambda A: (A[F[J]] * B[..., None]).sum(1); p, nn, c = mx(V), mx(N_), mx(C); d = np.tile((0, .9, -.45), (n, 1)) + q.normal(0, .14, (n, 3)); d[V.shape[0] * 0 + np.arange(n)[p[:, 2] < 3.0]] = (0, .12, -1); d -= nn * np.sum(d * nn, 1)[:, None]; d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; l = sh[0] * q.uniform(.6, 1.3, n)[:, None]; _lenty('sherst', np.stack([p, p + (d + nn * .16) * l * .5, p + (d + nn * .10) * l], 1), nn, _lin(c * q.uniform(.86, 1.12, n)[:, None]), np.full(n, sh[1]), _volos('shkura_v', .5, .35), o)
    if kosm:
        p, d, l, w, c = kosm; k = 9; A = np.zeros((len(p), k, 3)); A[:, 0] = p; d = d / np.linalg.norm(d, axis=1)[:, None]
        for i in range(1, k): d = d + np.array((0, 0, -.16)) + q.normal(0, .05, d.shape); d /= np.linalg.norm(d, axis=1)[:, None]; A[:, i] = A[:, i - 1] + d * (l / (k - 1))[:, None]
        nn = np.tile((0., -.5, .8), (len(p), 1)) + np.sign(p[:, :1]) * (.5, 0, 0); _lenty('kosmy', A, nn / np.linalg.norm(nn, axis=1)[:, None], _lin(c * q.uniform(.85, 1.12, len(p))[:, None]), w, _volos('kosmy', .42, .2), o)
    return do
def tazi(x, y, z, a, s=1., osh=(168, 34, 34)):
    """тазы — азиатская борзая: глубокая грудь, подтянутый живот, узкая морда вверх, уши в шёлковых очёсах, хвост кольцом; наборный ошейник. Дециметры, морда к -y"""
    P = [((0, -2.0, 4.95), (0, .1, 5.45), 1.22, .92, .5, (.62, 1, 1.08)), ((0, .1, 5.55), (0, 2.2, 5.75), .74, .78, .5, (.80, 1, 1)), ((0, -2.7, 5.0), (0, -2.3, 4.5), .62, .60, .5, (.7, 1, 1)), ((0, -2.35, 5.9), (0, -3.15, 7.55), .72, .44, .45, (.82, 1, 1)), ((0, -3.25, 8.0), (0, -3.85, 8.02), .46, .38, .2, (.92, 1, .9)), ((0, -3.85, 7.96), (0, -5.15, 7.72), .32, .185, .2, (.88, 1, .9)), ((0, -3.7, 7.74), (0, -4.95, 7.55), .22, .12, .12, (.85, 1, .9)), ((0, -5.22, 7.79), (0, -5.27, 7.76), .135, .12, .03)]
    for k in (1, -1): P += [((k * .48, -2.0, 5.0), (k * .55, -1.75, 3.7), .55, .33, .35, (.7, 1, 1)), ((k * .55, -1.75, 3.7), (k * .52, -1.95, 2.0), .30, .19, .12), ((k * .52, -1.95, 2.0), (k * .52, -1.95, .5), .19, .145, .08), ((k * .52, -2.0, .34), (k * .52, -2.35, .20), .19, .17, .08), ((k * .50, 2.0, 5.3), (k * .62, 1.35, 3.6), .85, .40, .4, (.62, 1, 1)), ((k * .62, 1.35, 3.6), (k * .58, 2.55, 2.0), .38, .19, .18), ((k * .58, 2.55, 2.0), (k * .56, 2.35, .5), .19, .145, .08), ((k * .56, 2.25, .34), (k * .56, 1.92, .20), .19, .17, .08), ((k * .36, -3.3, 8.16), (k * .62, -3.15, 7.05), .15, .24, .10, (.45, 1, 1))]
    hv = [(0, 2.9, 5.7), (0, 3.5, 4.8), (0, 4.0, 3.7), (0, 4.7, 3.2), (0, 5.3, 3.6), (0, 5.35, 4.3)]; P += [(hv[i], hv[i + 1], .24 - .03 * i, .21 - .03 * i, .06) for i in range(5)]
    SV, RY, TM = (246, 226, 188), (222, 164, 92), (150, 92, 50)
    def cf(V, N_):
        x, y_, z_ = V.T; k = sm_(4.1, 5.4, z_ + .22 * shum(x + y_, z_, 1.1, 4)) * sm_(-3.0, -1.7, y_ + .2 * shum(x, z_, 1.4, 2)); k = np.maximum(k, sm_(7.9, 8.2, z_) * sm_(-4.4, -3.7, y_)); c = mix_(SV, RY, k); u = (np.abs(x) > .38) & (y_ < -2.9) & (z_ > 6.5); c[u] = TM; c = mix_(c, (92, 62, 46), sm_(-4.5, -5.15, y_) * .55 * (z_ > 7)); c[(y_ < -5.24)] = (18, 14, 14); return c * (1 + .05 * shum(y_ * 2, z_ * 2, 1.3, 9))[:, None]
    q = np.random.RandomState(2); n = 4200; k = np.where(q.rand(n) < .5, 1, -1); u = q.rand(n); p1 = np.stack([k * (.48 + .22 * u), -3.25 + .12 * u + q.normal(0, .12, n), 8.05 - 1.1 * u], 1); d1 = np.stack([k * .22, q.normal(.0, .12, n), np.full(n, -1.)], 1); m = 2600; i = q.randint(1, 5, m); f = q.rand(m)[:, None]; H_ = np.array(hv); p2 = H_[i] * (1 - f) + H_[np.minimum(i + 1, 5)] * f; d2 = np.stack([q.normal(0, .18, m), q.uniform(.1, .7, m), np.full(m, -.9)], 1); g = 500; p3 = np.stack([q.choice((-.5, .5), g) * .9 + q.normal(0, .06, g), 2.55 + q.normal(0, .12, g), q.uniform(3.2, 4.6, g)], 1); d3 = np.stack([q.normal(0, .1, g), np.full(g, .6), np.full(g, -.9)], 1)
    kos = (np.r_[p1, p2, p3], np.r_[d1, d2, d3], np.r_[q.uniform(.7, 1.35, n), q.uniform(.5, 1.1, m), q.uniform(.4, .7, g)], np.r_[np.full(n, .026), np.full(m, .028), np.full(g, .035)], np.r_[np.tile((172, 108, 58), (n, 1)), np.tile((246, 222, 180), (m, 1)), np.tile((236, 196, 140), (g, 1))].astype(float))
    do = zver(P, .065, cf, 60000, kos, (.13, .030)); gl = D.materials.get('glaz_t') or mat('glaz_t', (52, 24, 8), .05, 0, 0, 3, 0); ve = D.materials.get('veko_t') or mat('veko_t', (54, 34, 26), .6)
    for k in (1, -1): sph(k * .285, -4.02, 8.10, .105, gl); [curve([(k * (.33 + .03 * math.sin(3.14 * t)), -4.17 + .30 * t, 8.10 + e * .085 * math.sin(3.14 * t)) for t in np.linspace(0, 1, 7)], .022, ve) for e in (1, -1)]; sph(k * .375, -4.07, 8.14, .018, D.materials.get('blik') or mat('blik', (255, 244, 226), .3, 0, 0, 3, 0, ((255, 244, 226), 1.2))); curve([(k * .165, -5.12, 7.66), (k * .21, -4.6, 7.70), (k * .25, -4.1, 7.74)], .014, ve)
    osh_ = mat('oshejnik', osh, .5, 0, .4, 60, .3); c = Vector((0, -2.86, 6.85)); ax = Vector((0, -.80, 1.65)).normalized(); e1 = Vector((1, 0, 0)); e2 = ax.cross(e1); W_ = [c + e1 * .60 * math.cos(t) + e2 * .68 * math.sin(t) for t in np.linspace(0, 6.283, 41)]; [curve([tuple(p + ax * h) for p in W_[:-1]], .085, osh_, True) for h in (-.10, 0, .10)]; [sph(*(c + e1 * .69 * math.cos(t) + e2 * .77 * math.sin(t)), .085, silver, .9) for t in np.linspace(0, 6.283, 15)[:-1]]; pk = c + e2 * -.72
    E = vmeste(do, (x, y, z), (0, 0, a), s * .1); bpy.context.view_layer.update(); return E, E.matrix_world @ (c + Vector((0, -.70, -.2)))
def ceyran(x, y, z, a, f=0, s=.1):   # сайгак-джейран в скачке, издали: песочный, белое брюхо и зеркало, лирой рога. f — фаза
    A = ((-1.9, 4.9), (-3.6, 4.1), (-4.9, 3.5), (1.9, 4.9), (3.0, 3.9), (4.7, 3.3)) if f == 0 else ((-1.8, 4.9), (-1.9, 3.5), (-.6, 2.7), (1.9, 4.9), (1.0, 3.6), (-.3, 2.5)); P = [((0, -2.0, 6.0), (0, 2.0, 6.1), 1.15, 1.05, .5, (.72, 1, 1)), ((0, -2.5, 6.6), (0, -3.9, 8.8), .68, .42, .4), ((0, -4.0, 9.1), (0, -5.5, 8.5), .46, .22, .2), ((0, 2.9, 6.6), (0, 3.3, 6.0), .2, .12, .1)]
    for k in (1, -1): e = .25 * k; P += [((k * .5, *A[0]), (k * .5 + e * .3, *A[1]), .5, .22, .3), ((k * .5 + e * .3, *A[1]), (k * .5, A[2][0], A[2][1]), .2, .12, .05), ((k * .5, *A[3]), (k * .55, *A[4]), .75, .26, .3), ((k * .55, *A[4]), (k * .5, A[5][0], A[5][1]), .22, .12, .05), ((k * .28, -3.7, 9.4), (k * .9, -3.3, 9.9), .16, .09, .05), ((k * .18, -4.1, 9.4), (k * .45, -3.6, 10.7), .11, .09, .03), ((k * .45, -3.6, 10.7), (k * .25, -3.9, 11.6), .09, .04, .03)]
    def cf(V, N_): c = mix_((214, 158, 92), (250, 238, 214), np.maximum(sm_(5.6, 5.2, V[:, 2]) * (V[:, 2] > 4.2) * (np.abs(V[:, 1]) < 2.6), sm_(2.5, 2.9, V[:, 1]) * (V[:, 2] > 4.6))); c[(V[:, 2] > 9.5) & (V[:, 1] < -3.2) & (np.abs(V[:, 0]) < .62)] = (58, 42, 34); return c
    return vmeste(zver(P, .14, cf, 0, raz=.5), (x, y, z), (0, 0, a), s)
def kon_gl(x, y, z, a, t, pose, mast, s, nod=0, pov=0):   # конь вблизи: гладкая кожа с атласным отливом карабахской породы, без начёса; грива и хвост прядями
    global sherst, GRIVA, VOL_W, PESTR; GRIVA = 4.; VOL_W = .36; PESTR = .35; st = sherst; I_ = []
    def gl_(o, V, I, mast, seed=1, n=0, pushok=1., storona=1):
        V = sgladit(V, I['I'][np.isin(I['part'][I['I'][:, 0]], [I['names'].index('hbody')])], (I['part'] == I['names'].index('hbody')) * (.35 + .65 * sm_(4.5, 8.5, V[:, 2])) * np.clip(1 - .85 * I['W'][:, 8:11].sum(1), .12, 1), .34); o.data.vertices.foreach_set('co', V.ravel()); o.data.update(); st(o, V, I, mast, seed, 120000, .34, storona); w = (I['part'] == I['names'].index('hair')) & (I['W'][:, 3:11].sum(1) > .5); V = V.copy(); V[w] = V[(I['part'] == I['names'].index('hbody')) & (I['W'][:, 4] > .5)].mean(0); o.data.vertices.foreach_set('co', V.ravel()); o.data.update()   # гребень-заготовка спрятан в шею, видны только пряди
    sherst = gl_
    try: k = kon(x, y, z, a, t, pose, mast, s, nod, pov)
    finally: sherst = st; GRIVA = VOL_W = PESTR = 1.
    me = k.data; n_ = len(me.vertices); V = np.zeros(n_ * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); c = np.zeros(n_ * 4); at = me.color_attributes['Mast'].data; at.foreach_get('color', c); c = c.reshape(-1, 4); y0 = V[:, 1].min(); w = (sm_(y0 + 2.4, y0 + .5, V[:, 1]) * .8)[:, None]; c[:, :3] = c[:, :3] * (1 - w) + _lin((66, 36, 26)) * w; at.foreach_set('color', c.ravel())
    for m in k.data.materials:
        if not m.name.startswith('kozha_'): continue
        b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .46; b.inputs['Specular IOR Level'].default_value = .42; b.inputs['Sheen Weight'].default_value = .25; b.inputs['Coat Weight'].default_value = .12; b.inputs['Coat Roughness'].default_value = .35; [setattr(q.inputs[0], 'default_value', .10) for q in m.node_tree.nodes if q.type == 'NORMAL_MAP']
    return k
def uzdechka(V, B, luka, HM, rem, ser, zol, pov=0):
    """узда по самой голове: налобный, переносный и нащёчные ремни ложатся по лучам на кожу; глаза в веках, ноздри, рот, звезда на лбу и красная кисть под горлом"""
    do = set(D.objects); bo = Vector((math.cos(math.radians(pov)), math.sin(math.radians(pov)), 0)); xc = float(np.median(V[V[:, 1] < V[:, 1].min() + .18, 0])); ve, mr = Vector((xc, -1.170, 1.555)), Vector((xc, -1.420, 1.090)); ax = (mr - ve).normalized(); l = (mr - ve).length; up = bo.cross(ax); up = -up if up.z < 0 else up; C = lambda f: ve + ax * l * f + up * .012 * math.sin(3.14 * min(1, max(0, f)))
    def hit(f, a, e=.0): d = bo * math.cos(a) + up * math.sin(a); c = C(f); q = B.ray_cast(c + d * .24, -d, .24); return (q[0] + d * e, d) if q[0] else (c + d * .07, d)
    def petlya(f, a0, a1, r, m, cyc): P = [hit(f, a, .004)[0] for a in np.linspace(a0, a1, 33)[:-1 if cyc else None]]; o = curve([tuple(p) for p in P], r, m, cyc); return P
    petlya(.60, 0, 6.2832, .0115, rem, True); petlya(.66, .5, 2.64, .0065, zol, False); petlya(.16, .1, 3.04, .0115, rem, False); petlya(.20, .3, 2.84, .0055, zol, False)
    for s in (1, -1):
        an = lambda a: a if s > 0 else math.pi - a
        curve([tuple(hit(f, an(a), .005)[0]) for f, a in ((.02, 1.0), (.09, .55), (.16, .15), (.30, -.05), (.45, -.15), (.60, -.25), (.72, -.35), (.80, -.42))], .0105, rem); curve([tuple(hit(f, an(a), .005)[0]) for f, a in ((.10, .3), (.14, -.2), (.18, -.7), (.22, -1.15), (.25, -1.57))], .0085, rem)
        for f, a, r in ((.16, .12, .021), (.60, -.25, .021), (.34, -.13, .012), (.47, -.22, .012)): p, d = hit(f, an(a), .012); sph(*p, r, ser, .8)
        p, d = hit(.81, an(-.42), .014); ring(*p, .034, .0062, ser, d.to_track_quat('Z', 'Y').to_euler()); e = hit(.5, 0)[0]; kr = Vector((s * .17, luka.y - .35, luka.z + .02)); curve([tuple(p), tuple(p * .7 + kr * .3 + bo * s * .05 - Vector((0, 0, .10))), tuple(p * .25 + kr * .75 + bo * s * .07 - Vector((0, 0, .05))), tuple(kr + bo * s * .05), tuple(luka)], .0095, rem)
        p, d = hit(.30, an(.56), -.007); gl = D.materials.get('glaz_k') or mat('glaz_k', (30, 15, 8), .05, 0, 0, 3, 0); vk = D.materials.get('veko_k') or mat('veko_k', (58, 30, 18), .6); sph(*p, .0235, gl); t1 = ax; t2 = d.cross(ax).normalized(); t2 = t2 if t2.dot(up) > 0 else -t2; [curve([tuple(p + t1 * (-.032 + .064 * t) + t2 * k * .019 * math.sin(math.pi * t) + d * (.006 + .014 * math.sin(math.pi * t))) for t in np.linspace(0, 1, 9)], .0062 if k > 0 else .0048, vk) for k in (1, -1)]; sph(*(p + d * .0205 + t2 * .009 - t1 * .005), .0042, D.materials.get('blik') or mat('blik', (255, 244, 226), .3, 0, 0, 3, 0, ((255, 244, 226), 1.2)))
        nz = D.materials.get('nozdrya') or mat('nozdrya', (26, 14, 12), .7); p, d = hit(.90, an(.50), -.006); o = sph(*p, .019, nz); o.scale = (.75, .42, 1.25); o.rotation_euler = d.to_track_quat('Y', 'Z').to_euler(); kr_ = mat('guba', (70, 40, 28), .6) if not D.materials.get('guba') else D.materials['guba']; u1 = d.cross(ax).normalized(); u2 = ax; curve([tuple(p + (u1 * 1.5 * math.cos(t) + u2 * math.sin(t)) * .017 + d * .008) for t in np.linspace(0, 6.283, 13)[:-1]], .0048, kr_, True); curve([tuple(hit(f, an(a), .0005)[0]) for f, a in ((.80, -.62), (.86, -.60), (.92, -.56), (.97, -.50))], .0042, nz)
    p, d = hit(.16, math.pi / 2, .016); sph(*p, .030, zol, .8); sph(*(p + d * .018), .013, mat('yahont', (170, 16, 26), .1)); p, d = hit(.19, -math.pi / 2, .02); sph(*p, .024, zol); R_ = random.Random(3); [curve([tuple(p), tuple(p + Vector((R_.uniform(-.02, .02), R_.uniform(-.02, .02), -.08))), tuple(p + Vector((R_.uniform(-.035, .035), R_.uniform(-.035, .035), -.24)))], .0035, velv) for _ in range(46)]
    # шейный убор: тканая лента с серебром и кистями, под ней шов заготовки
    c = Vector((.03, -.955, 1.415)); w = Vector((0, -.55, .835)).normalized(); nr = Vector((1, 0, 0)).cross(w).normalized(); sh = []
    for a in np.linspace(0, 6.2832, 61)[:-1]: d = Vector((1, 0, 0)) * math.cos(a) + w * math.sin(a); q = B.ray_cast(c + d * .30, -d, .30)[0]; sh.append((q - c).length if q else np.nan)
    sh = np.array(sh); ok = ~np.isnan(sh); t_ = np.arange(60); sh = np.interp(t_, t_[ok], sh[ok], period=60); sh = np.maximum(sh, gf(sh, 2, mode='wrap')) + .010; P = [c + (Vector((1, 0, 0)) * math.cos(a) + w * math.sin(a)) * float(r_) for a, r_ in zip(np.linspace(0, 6.2832, 61)[:-1], sh)]
    for h, r_, m in ((-.034, .010, zol), (-.018, .0125, rem), (0, .0135, mat('sheya', (24, 92, 104), .6, 0, .4, 90, .2)), (.018, .0125, rem), (.034, .010, zol)): curve([tuple(p + nr * h) for p in P], r_, m, True)
    for i in range(0, 60, 3):
        p = P[i]; d = (p - c).normalized(); sph(*(p + d * .012), .013, ser, .9)
        if 33 <= i <= 57: [curve([tuple(p + d * .01), tuple(p + d * .02 + Vector((R_.uniform(-.008, .008), R_.uniform(-.008, .008), -.05))), tuple(p + d * .01 + Vector((R_.uniform(-.016, .016), R_.uniform(-.016, .016), -.13)))], .003, velv) for _ in range(16)]
    E = vmeste(do, (0, 0, 0)); E.matrix_basis = HM; return E
def rozhok(P, r0, r1, m, sm=0):   # кожаный чехол: сужающаяся труба вдоль точек
    return curve(P, r0, m, taper=lambda t: 1 + (r1 / r0 - 1) * t)
def ov_proba():
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (0, -4.6, .95), (0, 0, .42), float(os.environ.get('PL', 60)), 4.5; quad([(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], mat('p', (96, 110, 70), .9)); E = sokol(1.6); E.location = (-.95, 0, .32); E.rotation_euler = (0, 0, -.5); tazi(.05, 0, 0, -1.0); F = fazan(1, 1.5); F.location = (1.05, 0, .85); ceyran(.1, 1.6, .1, -1.57, 0, .05); ceyran(1.0, 1.6, .1, -1.57, 1, .05)
    solnce((.75, .55, -.45), 4.5, (1, .86, .66), .02); nebo(((0, (230, 210, 190)), (1, (120, 150, 210))), (230, 220, 210), .7); return dict(exp=0., f=16, ten=0, verh=0)
def maki(T, hf, cols, seed=3):   # цветы в траве: чашечка из четырёх лепестков на тонком стебле
    q = random.Random(seed); S = []; st = mat('steb', (86, 118, 50), .8)
    for i, c in enumerate(cols):
        v, f, mi = [], [], []; m = mat('lep%d' % i, c, .6, 0, .3, 30, .2, None, .2)
        for k in range(5): w = .0035; j = len(v); z = k / 5; x = .03 * z * z; v += [(x - w, 0, z), (x + w, 0, z), (x, w, z)]
        for k in range(4): f += [(3 * k + a, 3 * k + (a + 1) % 3, 3 * k + 3 + (a + 1) % 3, 3 * k + 3 + a) for a in range(3)]; mi += [0] * 3
        for a in range(4):
            j = len(v); g = a * 1.571 + .2 * (a % 2)
            for r, h, w in ((.0, .8, .01), (.05, .815, .06), (.095, .87, .085), (.11, .93, .06)):
                for b in (-1, 0, 1): v.append((.02 + r * math.cos(g) - b * w * math.sin(g), r * math.sin(g) + b * w * math.cos(g), h + .02 * abs(b)))
            f += [(j + 3 * r + b, j + 3 * r + b + 1, j + 3 * r + b + 4, j + 3 * r + b + 3) for r in range(3) for b in (0, 1)]; mi += [1] * 6
        me = D.meshes.new('mak'); me.from_pydata(v, [], f); me.materials.append(st); me.materials.append(m); me.polygons.foreach_set('material_index', mi); me.polygons.foreach_set('use_smooth', [True] * len(f)); S.append(me)
    for x, y in T: o = D.objects.new('mak', q.choice(S)); sc.collection.objects.link(o); k = q.uniform(.22, .36); o.location = (x, y, float(hf(np.array(x), np.array(y)))); o.scale = (k, k, k); o.rotation_euler = (q.gauss(0, .12), q.gauss(0, .12), q.uniform(0, 6.28))
def kolchan_(m, zol, L=.60):   # колчан: плоский, тиснёная кожа, стрелы перьями вверх; устье в нуле, дно вниз по -z
    n, k = 20, 32; V = []; U = []
    for i in range(n + 1):
        t = i / n; w, d = .105 * (1 - .28 * t) + .012 * math.sin(3.14 * t), .042 * (1 - .2 * t)
        for j in range(k + 1): a = 6.2832 * j / k; V.append((w * math.copysign(abs(math.cos(a)) ** .7, math.cos(a)), d * math.copysign(abs(math.sin(a)) ** .8, math.sin(a)), -L * t)); U.append((.5 + .5 * math.cos(a), 1 - t))
    ob('kol', V, [(i * (k + 1) + j, i * (k + 1) + j + 1, (i + 1) * (k + 1) + j + 1, (i + 1) * (k + 1) + j) for i in range(n) for j in range(k)] + [tuple(n * (k + 1) + j for j in range(k))], m, U, True)
    for i in (0, 1, n - 1, n): curve([V[i * (k + 1) + j] for j in range(k)], .0065 if i in (0, n) else .004, zol, True)
    q = random.Random(4); dr = mat('strela', (196, 150, 92), .5)
    for i in range(11):
        x, y = q.uniform(-.075, .075), q.uniform(-.02, .02); h = q.uniform(.15, .23); rod((x, y, -.1), (x * 1.15, y, h), .0042, dr); c = D.materials.get('op%d' % (i % 3)) or mat('op%d' % (i % 3), ((236, 226, 206), (184, 40, 36), (214, 156, 64))[i % 3], .8)
        for a in (.3, 2.4, 4.5): dx, dy = math.cos(a + i), math.sin(a + i); ob('op', [(x * 1.12, y, h - .115), (x * 1.12 + dx * .020, y + dy * .020, h - .095), (x * 1.15 + dx * .020, y + dy * .020, h - .030), (x * 1.15, y, h - .012)], [(0, 1, 2, 3)], c)
def ov():
    """большая охота: золотое утро в предгорьях Карабаха. Бек на золотисто-рыжем карабахском коне поднял сокола, псарь держит тазы и фазанов, внизу по равнине уходят джейраны"""
    global MEH, CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (0, -3.6, 1.15), (0, 1.35, 1.25), 34, 4.6; q = random.Random(8); w = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_ohota; sys.argv = w
    hf = lambda x, y: .16 * np.exp(-(((x + .55) / 1.3) ** 2 + ((y - .15) / .55) ** 2) ** 2) + .035 * shum(x, y, 1.1, 1) * sm_(.6, 2.2, np.abs(x + .8) + np.abs(y - 1.1) * .8) + .010 * shum(x, y, 4, 2) - 1.5 * sm_(5, 15, y + .8 * shum(x, y, .2, 5)) + .25 * sm_(1.5, 5, x) * sm_(6, 2, y)
    def cf(x, y, z): g = np.clip(.5 + .5 * shum(x, y, .9, 3), 0, 1); d = sm_(8, 22, y); c = mix_((150, 138, 58), (82, 112, 40), g); p = mix_((214, 176, 86), (150, 150, 66), np.clip(.5 + .6 * shum(x, y * 2.2, .16, 7), 0, 1)); return mix_(c, p, d)
    teren(hf, cf, far=90, n=520, bump=.5); h_ = lambda x, y: float(hf(np.array(x), np.array(y))); gr = ((112, 132, 44), (146, 146, 56), (84, 116, 40), (186, 168, 84))
    kusty(5200, hf, lambda x, y: y > -1.5, gr, (.5, 1.25), 13); kusty(1500, hf, lambda x, y: y > -1.6 and (y < -.35 or x > .25), gr, (.9, 1.8), 3, 9)
    M_ = []
    while len(M_) < 170:
        y = -1.5 + 6.5 * q.random() ** 1.3; x = q.uniform(-1, 1) * (1.0 + .62 * (y + 3.0))
        if math.sin(x * 2.3 + 1) + math.sin(y * 2.9 + x) > -.1: M_.append((x, y))
    maki(M_, hf, ((206, 34, 24), (226, 60, 30), (190, 24, 30), (250, 232, 190), (244, 190, 60)))
    kamni(60, hf, lambda x, y: x > .6 or y < -.6, ((168, 142, 112), (146, 120, 100), (186, 160, 124)), (.02, .06), 8, .10)
    kust([(a, b, h_(a, b), k) for a, b, k in ((1.5, 2.6, .8), (2.3, 3.4, 1.1), (3.4, 4.2, 1.3), (-3.3, 5.2, 1.0), (1.0, 5.0, .8), (4.4, 6.5, 1.7), (.6, 8.2, 1.0), (-4.6, 8, 1.3))], cols=((122, 138, 48), (168, 150, 54), (92, 120, 44)))
    # конь
    hx, hy, ha, hs = -.94, 1.42, -.66, .1; z0 = h_(hx, hy) - .02; KT = float(os.environ.get('KT', .30)); k_ = kon_gl(hx, hy, z0, ha, KT, 'idet', 'narinc', hs, 6, 6); bpy.context.view_layer.update(); lea = kozha('kozhr', (172, 92, 44), (96, 40, 20)); krn = mat('nedouz', (150, 30, 28), .5, 0, .4, 90, .3); zol = mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1); ser = mat('srb', (222, 216, 204), .20, 1, .25, 50, .12)
    VB = sbruya(k_, hx, hy, z0, ha, hs, imat('chepr', 'ohota/chepr.png', .92, .35, 1.1), lea, ser, krn, 0, .66, 1., 0); HM = Matrix.Translation((hx, hy, z0)) @ Matrix.Rotation(ha, 4, 'Z')
    uzdechka(*VB, HM, krn, ser, zol, 6); bpy.context.view_layer.update()
    p = HM @ Vector((0, -.07, 3)); ok, seat, *_ = sc.ray_cast(bpy.context.view_layer.depsgraph, p, Vector((0, 0, -1))); print('СЕДЛО', ok, seat)
    # всадник
    n = 'ovcu'; L_MUG[n] = r = chelovek(n, hx, hy, 0, ha, 4, 24); b, M, o = TELO[n]; IX_ = lyudi_ohota.IX; hp = b.H('upperleg01.L'); R3 = Matrix.Rotation(ha, 3, 'Z'); r.location = seat - R3 @ Vector((0, float(hp[1]), float(hp[2]) - .95)) * .1 - Vector((0, 0, .015)); bpy.context.view_layer.update(); W_ = lambda p: r.matrix_world @ Vector([float(c) for c in p]); uzor(n, '../ohota/parcha_r.png', .80)
    G = lambda nm, p=None: np.asarray(b.pt(M, nm, p), float); kh = kozha('kozh_p', (188, 120, 62), (120, 62, 30), .5); wr, el = G('wrist.R'), G('lowerarm01.R')
    hn = min((c for c in r.children if c.name.startswith('hand')), key=lambda c: min((Vector(v.co) - Vector(wr.tolist())).length for v in c.data.vertices)); me = hn.data; nn = [v.normal.copy() for v in me.vertices]; [setattr(v, 'co', v.co + d * .085) for v, d in zip(me.vertices, nn)]; me.materials.clear(); me.materials.append(kh)
    ax = (el - wr) / np.linalg.norm(el - wr); e1 = np.cross(ax, (0, 0, 1.)); e1 /= np.linalg.norm(e1); e2 = np.cross(ax, e1); rg = lambda t, R_: wr + ax * t; u = np.linspace(0, 6.2832, 41)[:-1]; PR_ = ((-.25, .46), (.1, .48), (.5, .56), (1.0, .68), (1.5, .84), (1.62, .88), (1.60, .80)); Vg = np.stack([wr + ax * t + R_ * (np.cos(u)[:, None] * e1 + np.sin(u)[:, None] * e2) for t, R_ in PR_]); gv = setka('kraga', Vg, kh); gv.parent = r
    for i, rr in ((5, .05), (3, .03)): c = curve([tuple(v) for v in Vg[i]], rr, zol, True); c.parent = r
    for v in Vg[5][::2]: c = curve([tuple(v), tuple(v + ax * .12 + np.array((0, 0, -.30))), tuple(v + ax * .10 + np.array((0, 0, -.62)))], .030, velv); c.parent = r
    f3 = G('finger3-1.R'); f1 = G('finger2-1.R'); pos = W_((f3 + f1) / 2) + Vector((0, 0, .050)); S = sokol(1.25); S.location = pos; S.rotation_euler = (.04, 0, -.95); print('СОКОЛ', pos)
    # ружьё в чехле за спиной и ремень через грудь
    Mc = M[IX_['spine02']]; T_ = lambda p: Mc[:3, :3] @ np.array(p, float) + Mc[:3, 3]; cz = kozha('kozh_ch', (150, 52, 34), (84, 22, 16), .44); A, B_ = T_((-2.3, 1.75, -1.2)), T_((2.35, 1.55, 9.9)); ln = lambda t: A + (B_ - A) * t; u = np.linspace(0, 6.2832, 33)[:-1]; d = Vector((B_ - A).tolist()).normalized(); e1 = d.orthogonal().normalized(); e2 = d.cross(e1); Rt = lambda t: float(np.interp(t, (0, .03, .25, .40, .97, 1.), (.55, .78, .60, .46, .30, .10)))
    gc = setka('chehol', np.stack([ln(t) + Rt(t) * (np.cos(u)[:, None] * np.array(e1) + np.sin(u)[:, None] * np.array(e2)) for t in np.linspace(0, 1, 60)]), cz); gc.parent = r
    for t in (.28, .42, .60, .78, .94): c = curve([tuple(ln(t) + (Rt(t) + .02) * (math.cos(a) * np.array(e1) + math.sin(a) * np.array(e2))) for a in u[::2]], .055, zol if t != .60 else ser, True); c.parent = r
    for i in range(34): a = q.uniform(0, 6.28); p = ln(.985); e = np.array(e1) * math.cos(a) * .22 + np.array(e2) * math.sin(a) * .22; c = curve([tuple(p), tuple(p + e + (0, 0, .05)), tuple(p + e * 1.5 + (0, 0, -.9 * q.uniform(.8, 1.1)))], .030, velv); c.parent = r
    from mathutils.bvhtree import BVHTree; bt = BVHTree.FromPolygons([tuple(map(float, v)) for v in o['top']], [tuple(int(i) for i in f) for f in o['topF'] if o['topA'][f, 3].max() < .35]); fr = Vector((Mc[:3, :3] @ np.array((0, 1., 0))).tolist()); PP = []
    for t in np.linspace(0, 1, 26):
        h = bt.ray_cast(Vector(T_((1.75 - 3.35 * t, -6, 6.35 - 4.6 * t)).tolist()), fr)[0]
        if h: PP.append(h - fr * .09)
    print('РЕМЕНЬ', len(PP)); c = polosa([tuple(p) for p in PP], tuple(Mc[:3, :3] @ np.array((.80, 0, .60))), .42, .07, cz, .01); c.parent = r; [setattr(sph(*(p - fr * .05), .085, zol, .9), 'parent', r) for p in PP[1:-1:3]]
    # нога в стремени, колчан у седла
    for sd, L_ in ((1, 'L'), (-1, 'R')):
        ft = b.t[IX_['foot.' + L_]]; Mf = M[IX_['foot.' + L_]]; p = Mf[:3, :3] @ ft + Mf[:3, 3]; p = W_(p) + Vector((0, 0, -.035)); do = set(D.objects); curve([(-.075, 0, -.005), (-.085, 0, .05), (-.055, 0, .12), (0, 0, .145), (.055, 0, .12), (.085, 0, .05), (.075, 0, -.005)], .0095, ser); box(-.080, -.055, -.022, .080, .055, -.008, ser, .004); ring(0, 0, .160, .018, .005, ser, (math.pi / 2, 0, 0)); vmeste(do, p, (0, 0, ha + sd * .2)); k = HM @ Vector((sd * .36, -.02, seat.z - z0 - .12)); polosa([tuple(p + Vector((0, 0, .17))), tuple(p * .5 + k * .5 + Vector((0, 0, .09))), tuple(k)], tuple(R3 @ Vector((0, 1, 0))), .030, .006, lea)
    do = set(D.objects); kolchan_(imat('kolch', 'ohota/kolchan.png', .45, .35, 1.25), zol); E = vmeste(do, (0, 0, 0)); E.matrix_basis = HM @ Matrix.Translation((.47, .30, seat.z - z0 - .16)) @ Matrix.Rotation(1.30, 4, 'Z') @ Matrix.Rotation(-.10, 4, 'X') @ Matrix.Rotation(-.34, 4, 'Y')
    # псарь, тазы, фазаны
    n = 'psar'; px, py = -.19, .62; L_MUG[n] = r2 = chelovek(n, px, py, h_(px, py) - .01, -.50, 6, -14); uzor(n, '../ohota/parcha_s.png', .92); bpy.context.view_layer.update(); b2, M2, _ = TELO[n]; W2 = lambda nm: r2.matrix_world @ Vector([float(c) for c in b2.pt(M2, nm)])
    TZ, ow = tazi(-.74, .14, h_(-.74, .14) - .02, -1.02, 1.02); h1 = (W2('finger3-2.R') + W2('finger3-1.R')) / 2; m_ = (ow + h1) / 2 - Vector((0, 0, .09)); curve([tuple(ow), tuple(ow * .6 + m_ * .4 - Vector((0, 0, .02))), tuple(m_), tuple(h1 * .6 + m_ * .4), tuple(h1), tuple(h1 + Vector((.01, -.03, -.10))), tuple(h1 + Vector((.02, -.02, -.20)))], .0085, krn)
    h2 = (W2('finger3-2.L') + W2('finger3-1.L')) / 2
    for i, (dx, dy, rz) in enumerate(((-.06, -.05, -1.1), (.07, -.02, 1.3))): F = fazan(i, 1.02); F.location = h2 + Vector((dx, dy, .01)); F.rotation_euler = (.04 * i, (-.08, .10)[i], rz)
    ring(*(h2 + Vector((0, -.03, -.04))), .05, .008, krn, (0, 0, 0))
    # равнина: джейраны уходят, за ними двое верховых
    for i, (x, y, f) in enumerate(((3.6, 20, 0), (4.9, 21.5, 1), (6.0, 19.6, 0), (7.4, 22.5, 1), (9.2, 21, 0), (4.1, 25, 1))): ceyran(x, y, h_(x, y) + (.28 if f == 0 else .10), 1.45 + q.uniform(-.1, .1), f, .125)
    for i, (x, y, kw) in enumerate(((1.7, 17.5, dict(face=2, coatc='#a02a20', acc='#d8b45a', hatc='#1c1512', hs=dict(grey=(.72, .70, .66)))), (-3.9, 19.5, dict(face=1, coatc='#1f4f74', acc='#d8b45a', hatc='#2a1f18')), (-6.4, 21, dict(face=3, coatc='#2f5a3c', acc='#d8b45a', hatc='#2a1f18')))): vsadnik(x, y, h_(x, y), 1.35, .2 + .3 * i, 0, .115, **kw)
    gora(62, 5.5, 12, (118, 112, 58), (232, 180, 110), .26, 150, sg=3, z0=-3); gora(125, 17, 9, (74, 92, 120), (160, 150, 190), .42, 300, rough=.9, sg=2); gora_sneg(250, 50, 21, (104, 100, 150), (226, 186, 190), .40, 620, .58, .74, rough=.86, sg=3)
    nebo(((0, (255, 222, 160)), (.06, (255, 206, 146)), (.14, (236, 196, 170)), (.24, (150, 178, 210)), (.42, (70, 126, 198)), (1, (38, 84, 164))), (255, 234, 204), .66, (.52, .72), .85); solnce((.74, .60, -.44), 9., (1, .74, .42), .012); myagko(-.9, -2.6, 2.1, 46, .7, (1, .80, .56)); return dict(exp=.20, f=6, ten=.70, verh=.06)
