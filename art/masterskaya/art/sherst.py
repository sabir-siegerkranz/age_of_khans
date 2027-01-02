"""Шерсть, грива и хвост коню из kon() (pole.py): короткий волос по ходу шерсти, пряди по гребню шеи на одну сторону, чёлка, хвост.
Цвет не ровный: у морды, ног и хребта темнее, на брюхе светлее, клочки разного тона. Единица модели 10 см, голова к -y"""
from scipy.spatial import cKDTree
SH = dict(qizil=((146, 92, 50), (92, 52, 30), (82, 46, 26)), sari=((164, 118, 74), (118, 80, 50), (132, 94, 58)), kumral=((118, 68, 40), (46, 30, 24), (38, 24, 18)), tund=((74, 48, 34), (26, 20, 18), (20, 16, 14)), boz=((186, 182, 174), (104, 100, 98), (122, 118, 114)))   # корпус, тёмные места, грива
GRIVA = 1.   # во сколько раз гуще и тоньше пряди гривы
VOL_W = 1.; PESTR = 1.   # ширина волоса и пестрота клочков
def _lin(c): c = np.clip(np.asarray(c, float), 0, 255) / 255; return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def _lenty(name, P, N_, C, w, m, o):   # пряди лентами: P (n, k, 3) точки, N_ (n, 3) нормаль кожи, C (n, 3) цвет, w (n,) ширина; нормали волоса — от кожи, иначе рябит
    n, k = P.shape[:2]; d = P[:, -1] - P[:, 0]; s = np.cross(d, N_); s /= np.linalg.norm(s, axis=1)[:, None] + 1e-9; t = np.linspace(0, 1, k); W = (w[:, None] * (1 - .8 * t ** 1.6))[..., None] * s[:, None] / 2; V = np.stack([P - W, P + W], 2).reshape(-1, 3); i = np.arange(n)[:, None] * 2 * k + np.arange(k - 1)[None] * 2; F = np.stack([i, i + 1, i + 3, i + 2], -1).reshape(-1, 4)
    if name == 'runo': g = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 0]]); b = np.sum(g * np.repeat(N_, k - 1, 0), 1) < 0; F[b] = F[b][:, ::-1]   # лицом наружу: изнанка завитка чернела
    me = D.meshes.new(name); me.from_pydata(V.tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(F)); R_ = np.repeat(C[:, None] * (.72 + .5 * t[None, :, None]), 2, 1).reshape(-1, 3); me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.c_[R_, np.ones(len(V))].ravel().astype(np.float32)); me.normals_split_custom_set_from_vertices(np.repeat(N_, 2 * k, 0).tolist()); me.materials.append(m); h = D.objects.new(name, me); sc.collection.objects.link(h); h.parent = o; return h
def _volos(name, r, sheen):
    m = D.materials.get(name)
    if m: return m
    m = D.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = r; b.inputs['Specular IOR Level'].default_value = .22; b.inputs['Sheen Weight'].default_value = sheen; a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; t.links.new(a.outputs[0], b.inputs['Base Color']); return m
def sherst(o, V, I, mast, seed=1, n=70000, pushok=1., storona=1):
    """o — конь, V — точки уже в позе, I — L.HRS, mast — масть, pushok — длина волоса (жеребёнок 1.5), storona — куда лежит грива"""
    q = np.random.RandomState(seed); nm = list(I['names']); pt = I['part']; hb = nm.index('hbody'); ha = nm.index('hair'); T = I['I'][pt[I['I'][:, 0]] == hb]; W = I['W']; kor, tem, gr = (_lin(c) for c in SH[mast])
    e1, e2 = V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]; fn = np.cross(e1, e2); ar = np.linalg.norm(fn, axis=1); fn /= ar[:, None] + 1e-12; cb = V[T].mean(1); vn = np.zeros_like(V); [np.add.at(vn, T[:, k], fn * ar[:, None]) for k in range(3)]; vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-12
    if np.median(np.sum(vn[T[:, 0]] * (V[T[:, 0]] - np.array([0, 0, 0]) - np.median(cb, 0)), 1)) < 0: vn = -vn
    sh = W[:, 3:8].sum(1); gol = W[:, 8:11].sum(1) + W[:, 7]   # шея и голова
    J = q.choice(len(T), n, p=ar / ar.sum()); f, h = q.rand(n), q.rand(n); w = f + h > 1; f[w], h[w] = 1 - f[w], 1 - h[w]; B = np.stack([1 - f - h, f, h], 1); mix = lambda A: (A[T[J]] * (B[..., None] if A.ndim == 2 else B)).sum(1)
    P, N_, g, s = mix(V), mix(vn), mix(gol), mix(sh); N_ /= np.linalg.norm(N_, axis=1)[:, None] + 1e-9; z = P[:, 2]
    def cvet(P, N_, g, s):   # цвет места
        z = P[:, 2]; nog = sm_(8.2, 3.4, z); mor = np.clip(g, 0, 1) * .45; hre = sm_(.80, .98, N_[:, 2]) * sm_(11, 13, z) * .45; br = sm_(-.35, -.9, N_[:, 2]) * sm_(7, 9, z); k = np.clip(np.maximum(np.maximum(nog * .95, mor), hre), 0, 1)[:, None]; c = kor * (1 - k) + tem * k; c = c * (1 + .35 * br[:, None])
        u = np.stack([P[:, 0] * 1.3 + P[:, 2] * .9, P[:, 1] * .9 - P[:, 0] * .6], 1); v = shum(u[:, 0], u[:, 1], .8, 3); c = c * (1 + .16 * v[:, None])
        if mast == 'boz': j = shum(u[:, 0], u[:, 1], 2.6, 8); c = c * (1 - .30 * sm_(.1, .8, j) * sm_(.8, .2, nog))[:, None]   # яблоки
        return c
    d = np.tile([0., .75, -.55], (n, 1)); nog = sm_(9.5, 7, z); d = d * (1 - nog[:, None]) + np.array([0, .12, -1.]) * nog[:, None]; d += q.normal(0, .17, (n, 3)) + .30 * np.stack([shum(P[:, 1], z, .9, k) for k in (11, 12, 13)], 1); d -= N_ * np.sum(d * N_, 1)[:, None]; d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9
    l = pushok * q.uniform(.32, .72, n) * (1 - .55 * np.clip(g, 0, 1)) * (1 - .45 * nog); ok = (z > .75) & (q.rand(n) > .0); tuft = 1 + .30 * PESTR * shum(P[:, 0] * 2 + z * 2.1, P[:, 1] * 2.2 - z, 1.7, 21) + q.normal(0, .20, n) * PESTR; C = cvet(P, N_, g, s) * np.clip(tuft, .5, 1.6)[:, None]
    li = q.uniform(.10, .30, n)[:, None]; Q = np.stack([P - N_ * .02, P + (d + N_ * li * 1.3) * l[:, None] * .5, P + (d + N_ * li * .8) * l[:, None]], 1); _lenty('sherst', Q[ok], N_[ok], C[ok], np.full(n, .085 * VOL_W)[ok], _volos('sherst', .78, .25), o)
    # сама кожа того же цвета, чтобы между волосом не светил лак
    me = o.data; cv = np.tile(kor, (len(V), 1)); cv[pt == hb] = cvet(V, vn, gol, sh)[pt == hb]; cv[pt == ha] = gr; a = me.color_attributes.new('Mast', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[cv, np.ones(len(V))].ravel().astype(np.float32))
    for i, m in enumerate(list(me.materials)):
        if i == 0: continue
        m2 = D.materials.get(f'kozha_{i}_{mast}')
        if not m2: m2 = m.copy(); m2.name = f'kozha_{i}_{mast}'; t = m2.node_tree; b = t.nodes['Principled BSDF']; k = t.nodes.new('ShaderNodeVertexColor'); k.layer_name = 'Mast'; [t.links.remove(x) for x in list(b.inputs['Base Color'].links)]; t.links.new(k.outputs[0], b.inputs['Base Color'])
        me.materials[i] = m2
    # грива: корни по гребню шеи, пряди ложатся на одну сторону и не тонут в шее
    tr = cKDTree(V[pt == hb]); Vb, Nb = V[pt == hb], vn[pt == hb]; hv = V[(pt == ha) & (sh > .5)]; vol = _volos('griva', .48, .1); cen = V[(pt == hb) & (sh > .5)]
    def pryadi(R0, D0, L, k, w, col, tyaz, otkl):
        m_ = len(R0); A = np.zeros((m_, k, 3)); A[:, 0] = R0; c = D0 / np.linalg.norm(D0, axis=1)[:, None]; st = (L / (k - 1))[:, None]
        for i in range(1, k):
            c = c + np.array([0, 0, -tyaz]) + q.normal(0, .07, (m_, 3)); c /= np.linalg.norm(c, axis=1)[:, None]; p = A[:, i - 1] + c * st; j = tr.query(p)[1]; e = np.sum((p - Vb[j]) * Nb[j], 1); bl = np.linalg.norm(p - Vb[j], axis=1) < 1.2; p = p + Nb[j] * (np.clip(otkl - e, 0, .6) * bl)[:, None]; p[:, 2] = np.maximum(p[:, 2], .6); A[:, i] = p
        nn_ = Nb[tr.query(A[:, k // 2])[1]]; _lenty('griva', A, nn_, col * np.clip(1 + q.normal(0, .22, m_), .5, 1.7)[:, None], w, vol, o)
    m_ = int(2400 * GRIVA); R0 = hv[q.randint(len(hv), size=m_)]; near = cKDTree(hv).query(R0, 24)[1]; R0 = R0 + (hv[near[np.arange(m_), q.randint(24, size=m_)]] - R0) * q.rand(m_)[:, None] + q.normal(0, .12, (m_, 3)) * [.2, 1, 1]; j = tr.query(R0)[1]; R0 = Vb[j] + Nb[j] * .05 + (R0 - Vb[j]) * q.uniform(.1, .55, m_)[:, None]; klok = shum(R0[:, 1], R0[:, 2], 2.2, 31)   # ложится прядями, не простынёй
    pryadi(R0, np.stack([storona * q.uniform(.5, 1.1, m_), .35 + .25 * klok, q.uniform(-.1, .5, m_)], 1), max(1., pushok) ** -2 * q.uniform(1.5, 3.1, m_) * (1 + .15 * klok), 8, q.uniform(.06, .13, m_) / GRIVA ** .7, np.tile(gr, (m_, 1)), .55, .10)
    hx = V[(pt == ha) & (sh <= .5)]; top = hx[hx[:, 2] > np.quantile(hx[:, 2], .72)]; m_ = 900; R0 = top[q.randint(len(top), size=m_)] + q.normal(0, .05, (m_, 3)); hh = hx[:, 2].max() - hx[:, 2].min(); pryadi(R0, np.stack([q.normal(0, .16, m_), q.uniform(.05, .5, m_), np.full(m_, -.6)], 1), hh * q.uniform(.55, 1.02, m_), 10, q.uniform(.07, .14, m_), np.tile(gr, (m_, 1)), .32, .02)
