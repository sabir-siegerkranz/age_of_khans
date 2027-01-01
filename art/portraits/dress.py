# Clothes: shells grown from the body, with sculpted folds, fur, trims.
import math, os
from collections import Counter
import numpy as np
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mh import *
from hats import clothmat, tube, ball


def brocade(bg, fg, ac, S=512):
    """Ogee-and-flower silk pattern, cached in the workspace."""
    from PIL import Image, ImageDraw
    path = os.path.join(CACHE, 'broc_%s_%s_%s.png' % (bg, fg, ac))
    if os.path.exists(path): return path
    hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)); bgc, fgc, acc = hx(bg), hx(fg), hx(ac)
    k = 3; n = S * k; im = Image.new('RGB', (n, n), bgc); d = ImageDraw.Draw(im)

    def flower(cx, cy, r, c1, c2, p=8):
        for i in range(p):
            a = i * 2 * math.pi / p; x = cx + r * .6 * math.cos(a); y = cy + r * .6 * math.sin(a); d.ellipse([x - r * .33, y - r * .33, x + r * .33, y + r * .33], fill=c1)
        d.ellipse([cx - r * .38, cy - r * .38, cx + r * .38, cy + r * .38], fill=c2)

    def ogee(cx, cy, w, h, c, t):
        pts = []
        for i in range(201):
            u = i / 200 * 2 * math.pi; x = math.sin(u); y = -math.cos(u); pts.append((cx + w * x * abs(x) ** .25, cy + h * (y * (.75 + .25 * abs(y) ** 3))))
        d.line(pts, fill=c, width=t, joint='curve')
    for ox in (-1, 0, 1, 2):
        for oy in (-1, 0, 1, 2):
            for (dx, dy) in ((0, 0), (.5, .5)):
                cx = (ox + dx) * n; cy = (oy + dy) * n
                ogee(cx, cy, n * .245, n * .47, fgc, 14); ogee(cx, cy, n * .2, n * .38, fgc, 5)
                flower(cx, cy, n * .1, fgc, acc); flower(cx, cy - n * .22, n * .045, acc, fgc, 6); flower(cx, cy + n * .22, n * .045, acc, fgc, 6)
    im.resize((S, S), Image.LANCZOS).save(path); return path


_cm = clothmat


def _wool(M, name, c, rough, scale, st, dist, sheen, silk=None):
    m = _cm(M, name, c, .66 if silk else rough, scale, st, dist, sheen); nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Specular IOR Level'].default_value = .14 if silk else .08; b.inputs['Sheen Roughness'].default_value = .6
    tc = nt.nodes.new('ShaderNodeTexCoord'); v = nt.nodes.new('ShaderNodeTexNoise'); v.inputs['Scale'].default_value = 2.2; v.inputs['Detail'].default_value = 8; mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .72; mr.inputs[4].default_value = 1.25
    h = nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value = (*c, 1); nt.links.new(tc.outputs['Object'], v.inputs['Vector']); nt.links.new(v.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], h.inputs['Value']); nt.links.new(h.outputs[0], b.inputs['Base Color'])
    b.inputs['Sheen Weight'].default_value = .12
    w = nt.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 26 if silk else 19; w.inputs['Detail'].default_value = 3; w.inputs['Roughness'].default_value = .7; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .30 if silk else .55; bp.inputs['Distance'].default_value = .018; nt.links.new(tc.outputs['Object'], w.inputs['Vector']); nt.links.new(w.outputs[0], bp.inputs['Height'])   # плетение: без него ткань как резина
    if b.inputs['Normal'].links: nt.links.new(b.inputs['Normal'].links[0].from_socket, bp.inputs['Normal'])
    nt.links.new(bp.outputs[0], b.inputs['Normal']); return m


def _mundir(M, d, shell, tree, vline, clothmat, stand):
    """Русский мундир после 1801 года (znaniya/namestnik.md): двубортный, короткий, тёмно-зелёный, высокий стоячий воротник, эполеты; oak: дубовое шитьё генерала с 1810."""
    rng = M.rng; gold = M.mat('goldm', lin(d.get('gold', 'b98f3c')), .38, Metallic=.9); gth = M.mat('goldt', lin(d.get('gold', 'b98f3c')), .55, Metallic=.7)
    co = shell('coat', .15, 6.66, 0, 22, fold=.022, fseed=M.seed + 2, pad=.08); cm = clothmat(M, 'coat', lin(d.get('coat', '16281e')), .95, 3, .5, .1, .3); co.data.materials.append(cm); tc_ = tree(co)
    cx, cy, an, rt, zt, rb, zb = stand(); hit = lambda x, z: tc_.ray_cast(Vector((x, -7, z)), Vector((0, 1, 0)))
    pipe = M.mat('pipe', lin(d.get('stc', '7a1a1e')), .9); flap = lambda z: .34 + .16 * sm(4.6, 6.2, z)
    vline(tc_, flap, 3.9, 6.42, .016, pipe)   # край борта с выпушкой
    for z in np.arange(4.35, 6.3, .36):
        for s in (1, -1):
            h = hit(s * (flap(z) - .09), z)
            if h[0]: ball(M, np.array(h[0]) + np.array(h[1]) * .02, .058, gold, (1, .55, 1), None)
    if d.get('cravat', 1):   # белый галстук в вырезе воротника
        N = 40; A = np.linspace(-1.1, 1.1, N); V = []; rf = float(np.min(rt)) - .05
        for zc, dr in ((6.62, .00), (6.76, .03), (6.9, .02), (7.0, -.03)): V += [(cx + (rf - .03 + dr) * np.sin(a), cy - (rf - .03 + dr) * np.cos(a), zc + .03 * np.sin(a * 5 + zc * 9)) for a in A]
        o, _ = mesh('cravat', np.array(V), [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(3) for i in range(N - 1)], sub=2); o.data.materials.append(clothmat(M, 'crv', lin('dedacd'), .85, 5, .3, .05, .2))

    def leaf(p, n, t, ln):   # дубовый лист: пять долей вдоль жилки
        t = t / np.linalg.norm(t); b_ = np.cross(n, t)
        for q, w in ((-.4, .32), (-.15, .5), (.1, .55), (.33, .4), (.5, .22)):
            for s in (1, -1): ball(M, p + t * ln * q + b_ * s * ln * w * .35 + n * .012, ln * .17, gth, (1, 1, 1), None)
    if d.get('oak'):
        for i in range(len(an)):   # по воротнику
            f = (an[i] - 1.5 * np.pi + np.pi) % (2 * np.pi) - np.pi
            if i % 6 == 0 and d.get('stgap', .2) + .06 < abs(f) < 1.9:
                k_ = .55; r = rb[i] + (rt[i] - rb[i]) * k_ ** .8 + .03; z = zb[i] + (zt[i] - zb[i]) * k_; n = np.array([np.cos(an[i]), np.sin(an[i]), .1]); leaf(np.array([cx + r * n[0], cy + r * n[1], z]), n, np.array([-n[1], n[0], .55 * (-1) ** (i // 6)]), .17)
    for s in (1, -1):   # эполет: мягкое поле на плече, валик по краю, бахрома вниз с плеча
        C_ = [];
        for a in np.linspace(0, 2 * np.pi, 40, endpoint=False):
            x = 1.24 + .36 * np.cos(a); y = -.02 + .31 * np.sin(a); h = tc_.ray_cast(Vector((s * x, y - .05, 8)), Vector((0, 0, -1)))
            C_.append([s * x, y - .05, h[0].z + .13 if h[0] else 6.2])
        C_ = np.array(C_)
        for _ in range(8): C_[:, 2] = (np.roll(C_[:, 2], 1) + 2 * C_[:, 2] + np.roll(C_[:, 2], -1)) / 4
        m_ = C_.mean(0) + [0, 0, .05]; o, _ = mesh('epol', np.vstack([C_, m_ + (C_ - m_) * .55 + [0, 0, .03], m_[None]]), [(i, (i + 1) % 40, 40 + (i + 1) % 40, 40 + i) for i in range(40)] + [(40 + i, 40 + (i + 1) % 40, 80) for i in range(40)], sub=1); o.data.materials.append(gth)
        for dr, r_ in ((1.0, .045), (.84, .022)): tube(M, [tuple(m_ + (q - m_) * dr + [0, 0, .02]) for q in C_], r_, gold, True, rigid=None)
        P0 = np.array([C_[i % 40] for i in range(-13, 14)]) if s > 0 else np.array([C_[i % 40] for i in range(-13, 14)])
        R_ = []; n_ = 420 if d.get('thick') else 260
        for _ in range(n_):
            t = rng.uniform(0, len(P0) - 1.001); i = int(t); p = P0[i] + (P0[i + 1] - P0[i]) * (t - i); R_.append(p + rng.normal(0, .008, 3) + (p - m_) * .03)
        strap = [(s * x, -.07, None) for x in np.linspace(.72, 1.25, 12)]; Q = []
        for x, y, _ in strap:
            h = tc_.ray_cast(Vector((x, y, 8)), Vector((0, 0, -1)))
            if h[0]: Q.append((x, y, h[0].z + .05))
        for dy in (-.1, -.05, 0, .05, .1): tube(M, [(x, y + dy, z) for x, y, z in Q], .032, gth, rigid=None)
        Dn = np.array([[s * .35, 0, -1.]] * len(R_)); M.hairs('bahr', np.array(R_), Dn, rng.uniform(.30, .36, len(R_)), 6, .021 if d.get('thick') else .011, M.hairmat('bh', [q * 1.3 for q in lin(d.get('gold', 'b98f3c'))], .25, 0, .35), grav=.5, jit=.05, tip=.9, rigid=None)
    for x, z, r_, c in d.get('ordena', ()):   # знаки: серебряная звезда, крест на груди; чьи именно, не называем
        h = hit(x, z)
        if not h[0]: continue
        p = np.array(h[0]) + np.array([0, -.02, 0]); sv = M.mat('sv', lin('b8b8b2'), .35, Metallic=.9)
        for a in np.arange(8) * np.pi / 4: tube(M, [tuple(p), tuple(p + r_ * (1 if int(round(a / np.pi * 4)) % 2 == 0 else .72) * np.array([np.cos(a), 0, np.sin(a)]))], r_ * .16, sv, rigid=None)
        ball(M, p, r_ * .34, M.mat('svc', lin(c), .4), (1, .5, 1), None)


def _make(M, d):
    BV, bf, sc, rng = M.BV, M.bf, M.sc, M.rng; k = d.get('k', 'kaftan'); whole = bool(d.get('body'))
    vn = np.zeros_like(BV)
    for f in bf:
        q = BV[f]; vn[f] += np.cross(q[1] - q[0], q[2] - q[0])
    vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-9
    bulk = d.get('bulk', 1.)

    def shell(name, off, top, neck, it=20, fold=.0, fseed=0, zmin=3.2, pad=0.):
        r = np.hypot(BV[:, 0], (BV[:, 1] + .35) * .95); ok = ((BV[:, 2] > (1.3 if whole else zmin)) | (whole & M.arm)) & (BV[:, 2] < top) & ~(whole & (M.hand if M.nocloth is None else M.hand | M.nocloth)) & ~((r < neck) & (BV[:, 2] > 6.0)); fs = [f for f in bf if all(ok[i] for i in f)]; S = BV + vn * off; nb = {}
        if pad:  # square the shoulders (burka, padded coats)
            w = sm(5.6, 6.3, BV[:, 2]) * sm(.5, 1.5, abs(BV[:, 0])); S[:, 0] += np.sign(BV[:, 0]) * w * pad; S[:, 2] += w * pad * .45
        for f in fs:
            for i in range(len(f)): nb.setdefault(f[i], set()).update((f[i - 1], f[(i + 1) % len(f)]))
        ec = Counter(tuple(sorted((f[i - 1], f[i]))) for f in fs for i in range(len(f))); bd = {v for e, c in ec.items() if c == 1 for v in e}
        for _ in range(it):
            S2 = S.copy()
            for i, z in nb.items(): q = [t for t in z if t in bd] if i in bd else list(z); S2[i] = S[i] * .4 + .6 * S[q].mean(0)
            S = S2
        S = S + vn * np.maximum(0, off * .8 - ((S - BV) * vn).sum(1))[:, None]; o, _ = mesh(name, S, fs, sub=2)
        if fold:
            me = fine(o); p = get_co(me); no = get_no(me); x, y, z = p.T; ph = np.arctan2(x, -(y - .1))
            warp = 1.6 * vnoise(p, .9, fseed) + .8 * vnoise(p, 2.1, fseed + 3)
            u = ph * 7.5 + warp + z * 1.3; drape = (np.sin(u) + .4 * np.sin(2.3 * u + 1.)) * sm(6.55, 6.0, z) * (.35 + .65 * sm(.2, 1., abs(x)))
            t = z * 6.5 + abs(x) * 3 + 1.2 * vnoise(p, 1.3, fseed + 9); arm = (np.sin(t) + .35 * np.sin(2.1 * t)) * sm(1.15, 1.6, abs(x))
            pull = np.sin((abs(x) * 1.2 + z) * 9 + warp) * np.exp(-((abs(x) - 1.05) / .3) ** 2 - ((z - 5.75) / .3) ** 2)  # armpit creases
            f_ = (drape * .55 + arm * .8 + pull * (.8 if not whole else .25)) * fold
            if d.get('folds') and name != 'shirt':   # складки у ворота лучами к плечу и заломы на рукаве
                n1 = vnoise(p, 1.4, fseed + 21); n2 = vnoise(p, .7, fseed + 27); sh = lambda q: (1 - abs(np.sin(q))) ** 1.3
                ray = sh(ph * 9.5 + 3.0 * n1) * sm(6.75, 6.45, z) * sm(5.2, 6.1, z) * sm(.35, .75, abs(x)) * sm(1.75, 1.25, abs(x)); slv = sh(z * 8.5 - abs(x) * 5.0 + 3.0 * n2) * sm(1.05, 1.55, abs(x)); hang = sh(x * 8.5 + 2.4 * n1 + z * 1.2) * sm(6.1, 5.6, z)
                k_ = np.clip(.75 + .45 * vnoise(p, .8, fseed + 31), .2, 1.2) * (.6 if name == 'robe' else 1); g_ = (ray + slv + hang) * k_; f_ = f_ + g_ * (.02 if name == 'robe' else .085) * d['folds'] * sm(1.85, 1.45, abs(x) + .25 * sm(6.0, 6.4, z))
                me.attributes.new('skl', 'FLOAT', 'POINT').data.foreach_set('value', np.ascontiguousarray(np.clip(.90 + .26 * g_ - .16 * np.exp(-((g_ - .10) / .09) ** 2) * k_, .6, 1.2), dtype=np.float32))   # тень в ложбине, свет на гребне
            set_co(me, p + no * f_[:, None])
        return o

    def skl(m):   # складка видна и цветом: ложбина темнее, гребень светлее
        if not d.get('folds'): return
        nt = m.node_tree; b = nt.nodes['Principled BSDF'].inputs['Base Color']; at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'skl'; mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1.
        if b.links: nt.links.new(b.links[0].from_socket, mx.inputs[6])
        else: mx.inputs[6].default_value = b.default_value
        nt.links.new(at.outputs['Fac'], mx.inputs[7]); nt.links.new(mx.outputs[2], b)

    def cut(m, kk, w0, z1, sh=0, lap=0.):
        return _cut(m, kk, w0, z1, sh, lap)

    def _unused(m, kk, w0, z1, sh=0, lap=0.):
        """Make the front transparent in a V: |x-sh| < kk*(z-z1)+w0; lap shifts the V sideways with height (crossover)."""
        nt = m.node_tree; g = nt.nodes.new('ShaderNodeTexCoord'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Object'], s.inputs[0])

        def Mx(op, a, b):
            q = nt.nodes.new('ShaderNodeMath'); q.operation = op
            for i, v in enumerate((a, b)):
                if hasattr(v, 'default_value'): nt.links.new(v, q.inputs[i])
                else: q.inputs[i].default_value = v
            return q.outputs[0]
        zrel = Mx('MAXIMUM', Mx('SUBTRACT', s.outputs[2], z1), 0); X = Mx('ABSOLUTE', Mx('SUBTRACT', Mx('SUBTRACT', s.outputs[0], sh), Mx('MULTIPLY', zrel, lap)), 0)
        W = Mx('ADD', Mx('MULTIPLY', zrel, kk), w0); nt.links.new(Mx('SUBTRACT', 1, Mx('MULTIPLY', Mx('LESS_THAN', X, W), Mx('LESS_THAN', s.outputs[1], -.35))), nt.nodes['Principled BSDF'].inputs['Alpha'])

    dg = bpy.context.evaluated_depsgraph_get()

    def tree(o):
        dg.update(); q = o.evaluated_get(dg).to_mesh(); return BVHTree.FromPolygons([v.co[:] for v in q.vertices], [w.vertices[:] for w in q.polygons])

    def vline(tr, fx, z0, z1, r, m, n=60, lift=.012):
        P = [h[0] + h[1] * lift for h in (tr.ray_cast(Vector((fx(z), -7, z)), Vector((0, 1, 0))) for z in np.linspace(z0, z1, n)) if h[0] and h[0].y < 0]
        if len(P) > 2: tube(M, [tuple(q) for q in P], r, m, rigid=None)

    def furline(tc_, fx, z0, z1, colour, n=15000, width=.075, L=(.12, .25), collar=True, cz=5.9):
        R = []; Dn = []
        for s in (1, -1):
            for _ in range(n):
                z = rng.uniform(z0, z1); x = s * (fx(z) + .06 + rng.normal(0, width)); h = tc_.ray_cast(Vector((x, -7, z)), Vector((0, 1, 0)))
                if h[0] and h[0].y < .1: R.append(h[0]); Dn.append(np.array(h[1]) * .7 + np.array([s * .3, 0, -.5]))
        if collar:
            for _ in range(int(n * 1.5)):
                a = rng.uniform(-.8, math.pi + .8)
                for r0 in np.arange(.5, 1.5, .04):
                    h = tc_.ray_cast(Vector((r0 * math.cos(a), -.3 + r0 * math.sin(a), 8)), Vector((0, 0, -1)))
                    if h[0] and h[0].z > cz: break
                r = r0 + abs(rng.normal(0, .12)); h = tc_.ray_cast(Vector((r * math.cos(a), -.3 + r * math.sin(a), 8)), Vector((0, 0, -1)))
                if h[0]: R.append(h[0]); Dn.append(np.array(h[1]) * .8 + np.array([math.cos(a) * .35, math.sin(a) * .35, -.1]))
        if R: M.hairs('fur', np.array(R), np.array(Dn), rng.uniform(L[0], L[1], len(R)), 7, .0034, M.hairmat('f', lin(colour), .4, 0, .5), grav=.1, jit=.22, tip=.1, rigid=None)

    gm = M.mat('trim', lin(d.get('trim') or 'a87a34'), .42, Metallic=.75)
    # ---- shirt / under-collar
    if d.get('v4'):   # сукно вместо кожи: матовое, с видимым переплетением
        global clothmat
        def clothmat(M, name, c, rough=.8, scale=7, st=.5, dist=.05, sheen=.3, **k): return _wool(M, name, c, d.get('robe_rough', .92) if name == 'robe' else .95, scale, st * .55, dist * .6, .35, silk=name == 'robe' and d.get('silk'))
    st = d.get('shirt_top', 6.78); sh = shell('shirt', .045, st, 0, fold=.012, fseed=M.seed); sh.data.materials.append(clothmat(M, 'linen', lin(d.get('shirt', 'd8ccb2')), .85, 5, .3, .08, .2))
    def stand():   # стоячий воротник архалука или мундира: полоса по шее, закрывает рваный край рубахи
        bt = BVHTree.FromPolygons([tuple(v) for v in BV], [tuple(f) for f in bf]); q = BV[(BV[:, 2] > 6.75) & (BV[:, 2] < 6.95) & (np.hypot(BV[:, 0], BV[:, 1]) < 1.2)]; cx, cy = (q[:, :2].min(0) + q[:, :2].max(0)) / 2; N = 120; an = np.arange(N) * 2 * np.pi / N; zs = [6.60, 6.68, 6.76, 6.84, 6.91]; G = np.zeros((5, N))
        for j, z in enumerate(zs):
            for i, t in enumerate(an):
                h = bt.ray_cast(Vector((cx, cy, z)), Vector((np.cos(t), np.sin(t), 0))); G[j, i] = h[3] if h[0] else np.nan
        me_ = np.nanmedian(G[3]); G = np.where(np.isnan(G), me_, np.minimum(G, me_ * 1.09))
        for _ in range(14): G = (np.roll(G, 1, 1) + 2 * G + np.roll(G, -1, 1)) / 4
        G = np.maximum(G, G[3] * .98); out = [(G[j] + (.125, .11, .09, .07, .06)[j], zs[j]) for j in range(5)] + [(G[4] + .042, zs[4] + .020), (G[4] + .025, zs[4] + .012), (G[4] + .012, zs[4] - .05)]
        zt = d.get('stz', 6.88) + .10 * np.sin(an); rt = G[4] + .06; zb = np.full(N, 6.48); rb = rt + .06   # низ воротника ложится на плечи и грудь, а не торчит лепестком
        for i, t in enumerate(an):
            h = bt.ray_cast(Vector((cx + rb[i] * np.cos(t), cy + rb[i] * np.sin(t), 6.98)), Vector((0, 0, -1))); zb[i] = np.clip(h[0].z - .075 if h[0] else 6.44, 6.44, zt[i] - .13)
        for _ in range(10): zb = (np.roll(zb, 1) + 2 * zb + np.roll(zb, -1)) / 4
        zb = zb - d.get('stn', 0) * np.clip(-np.sin(an), 0, 1) ** 2   # спереди низ воротника уходит под борт архалука: без бороды там видна щель
        for i, t in enumerate(an):
            h = bt.ray_cast(Vector((cx, cy, zb[i])), Vector((np.cos(t), np.sin(t), 0))); rb[i] = min(rb[i], h[3] + .05) if h[0] else rb[i]
        for _ in range(10): rb = (np.roll(rb, 1) + 2 * rb + np.roll(rb, -1)) / 4
        out = [(rb + (rt - rb) * k ** .8, zb + (zt - zb) * k) for k in (0, .25, .5, .75, 1)] + [(rt - .018, zt + .02), (rt - .035, zt + .012), (rt - .048, zt - .05)]
        for j in range(5):   # опущенный подбородок и горло не пробивают воротник: где кожа шире, полоса отходит вместе с ней
            r, z = out[j]; need = np.zeros(N)
            for i, t in enumerate(an):
                h = bt.ray_cast(Vector((cx, cy, z[i])), Vector((np.cos(t), np.sin(t), 0))); need[i] = h[3] + .035 if h[0] and h[3] < me_ * 1.5 else 0
            g = np.maximum(r, need); q = np.maximum.reduce([np.roll(g, k_) for k_ in (-2, -1, 0, 1, 2)])
            for _ in range(6): q = (np.roll(q, 1) + 2 * q + np.roll(q, -1)) / 4
            out[j] = (np.maximum(r, np.maximum(q, need)) if (need > r).any() else r, z)
        k_ = out[4][0] - rt; out[5:] = [(r + k_, z) for r, z in out[5:]]
        V = [(cx + r[i] * np.cos(an[i]), cy + r[i] * np.sin(an[i]), z[i]) for r, z in out for i in range(N)]; F = [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(len(out) - 1) for i in range(N) if not d.get('stgap') or abs((an[i] - 1.5 * np.pi + np.pi) % (2 * np.pi) - np.pi) > d['stgap']]
        cl_, _ = mesh('stoyka', np.array(V), F, sub=1); cl_.data.materials.append(clothmat(M, 'stoyka', [q_ * .8 for q_ in lin(d.get('stc') or d.get('robe', '6e2a26'))], .85, 5, .4, .08, .3))
        return cx, cy, an, rt, zt, rb, zb

    if k == 'mundir': return _mundir(M, d, shell, tree, vline, clothmat, stand)
    if k == 'burka':
        # felt cloak with heavy square shoulders over a dark beshmet
        ro = shell('robe', .11, 6.72, 0, fold=.02, fseed=M.seed + 1); rm = clothmat(M, 'robe', lin(d.get('robe', '2a2622')), .7, 4, .4, .1, .3); cut(rm, .22, 0, 5.6); ro.data.materials.append(rm)
        co = shell('coat', .30, 6.5, .66, 30, fold=.03, fseed=M.seed + 2, pad=d.get('pad', .22)); c = lin(d.get('coat', '1c1917')); cm = clothmat(M, 'coat', [q * .6 for q in c], .95, 3, .6, .12, .5); cut(cm, .12, .25, 4.6); co.data.materials.append(cm)
        tc_ = tree(co); R = []; Dn = []
        for _ in range(42000):
            x = rng.uniform(-2.6, 2.6); y = rng.uniform(-1.6, 1.2); h = tc_.ray_cast(Vector((x, y, 8)), Vector((0, 0, -1)))
            if h[0] and h[0].z > 4.6: R.append(h[0]); Dn.append(np.array(h[1]) * .5 + np.array([np.sign(x) * .15, -.1, -.8]))
        for _ in range(24000):
            x = rng.uniform(-2.6, 2.6); z = rng.uniform(4.2, 6.4); h = tc_.ray_cast(Vector((x, -7, z)), Vector((0, 1, 0)))
            if h[0] and abs(x) > .25 + .12 * max(0, z - 4.6): R.append(h[0]); Dn.append(np.array(h[1]) * .5 + np.array([0, 0, -.9]))
        M.hairs('felt', np.array(R), np.array(Dn), rng.uniform(.18, .4, len(R)), 6, .0055, M.hairmat('fl', c, .3, 0, .6), grav=.25, jit=.2, tip=.2, rigid=None)
        return
    # ---- inner robe
    neck_v = d.get('v', .30); vz = d.get('vz', 5.35); lap = d.get('lap', 0.)
    ro = shell('robe', .11, 7.20 if d.get('odin') else d.get('robe_top', 6.66), 0, fold=d.get('rfold', .02) * bulk, fseed=M.seed + 1); rm = clothmat(M, 'robe', lin(d.get('robe', '7a2028')), d.get('robe_rough', .5), 3, .35, .1, .4); nt = rm.node_tree
    if d.get('brocade'):
        ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(brocade(*d['brocade'])); ti.projection = 'BOX'; ti.projection_blend = .3; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.6, 2.6, 2.1)
        nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], ti.inputs[0]); nt.links.new(ti.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])
    if neck_v or lap: cut(rm, neck_v, 0, vz, -.05, lap)
    skl(rm); ro.data.materials.append(rm); tr = tree(ro)
    if d.get('odin'):   # ворот одним слоем: сама рубаха доходит до шеи, край ровный и подрублен валиком; отдельного кольца нет
        q = BV[(BV[:, 2] > 6.75) & (BV[:, 2] < 6.95) & (np.hypot(BV[:, 0], BV[:, 1]) < 1.2)]; cx, cy = (q[:, :2].min(0) + q[:, :2].max(0)) / 2; z0, zk = d.get('odz', 6.90), .17; E_ = []; N = 96
        for t in np.arange(N) * 2 * np.pi / N:
            z = z0 + zk * .6 * np.sin(t); h = tr.ray_cast(Vector((cx, cy, z)), Vector((np.cos(t), np.sin(t), 0))); E_.append(h[3] if h[0] else np.nan)
        E_ = np.array(E_); E_ = np.where(np.isnan(E_), np.nanmedian(E_), E_); an = np.arange(N) * 2 * np.pi / N
        for _ in range(3): E_ = (np.roll(E_, 1) + 2 * E_ + np.roll(E_, -1)) / 4
        zl = z0 + zk * E_ * np.sin(an); g = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Object'], sx.inputs[0])
        a_ = nt.nodes.new('ShaderNodeMath'); a_.operation = 'MULTIPLY_ADD'; nt.links.new(sx.outputs[1], a_.inputs[0]); a_.inputs[1].default_value = -zk; a_.inputs[2].default_value = zk * cy; b_ = nt.nodes.new('ShaderNodeMath'); b_.operation = 'ADD'; nt.links.new(sx.outputs[2], b_.inputs[0]); nt.links.new(a_.outputs[0], b_.inputs[1])
        c_ = nt.nodes.new('ShaderNodeMath'); c_.operation = 'LESS_THAN'; nt.links.new(b_.outputs[0], c_.inputs[0]); c_.inputs[1].default_value = z0; nt.links.new(c_.outputs[0], nt.nodes['Principled BSDF'].inputs['Alpha'])
        tube(M, [(cx + E_[i] * np.cos(an[i]), cy + E_[i] * np.sin(an[i]), zl[i]) for i in range(N)], .026, clothmat(M, 'podrub', [q_ * .8 for q_ in lin(d.get('robe', '6e2a26'))], .9, 5, .4, .08, .3), True, rigid=None)
    if d.get('trim', 1) and (neck_v or lap):
        for s in (1, -1): vline(tr, lambda z: -.05 + lap * max(0, z - vz) + s * neck_v * (z - vz), vz, 6.50 if d.get('stoyka') else d.get('robe_top', 6.66), d.get('trimw', .02), gm)
    if d.get('buttons'):
        bm_ = M.mat('btn', lin(d['buttons']), .3, Metallic=.9); bx = -.05 if not d.get('v4') else 0.
        for z in np.arange(4.6, d.get('btop', vz), d.get('bstep', .22)):
            h = tr.ray_cast(Vector((bx, -7, z)), Vector((0, 1, 0)))
            if h[0]: ball(M, np.array(h[0]) + np.array([0, -.02, 0]), d.get('bsize', .035), bm_, rigid=None)
    if d.get('placket'):   # борт: тесьма вдоль застёжки и по воротнику
        pm = M.mat('plk', lin(d['placket']), .5, Metallic=.6 if d.get('trim', 1) else 0.)
        for x_ in ((-.11, .11) if d.get('placket2', 1) else (.11,)): vline(tr, lambda z: x_ * min(1, (6.95 - z) * 2 + .3), 4.3, 6.48 if d.get('stoyka') else d.get('robe_top', 6.66) - .03, d.get('trimw', .016), pm)
    if k == 'robe': return
    if d.get('stoyka') and not d.get('odin'): stand()
    # ---- outer coat
    cw0 = d.get('open', .50); ck = d.get('openk', .09); ct = d.get('coat_top', 6.56)
    co = shell('coat', d.get('coat_off', .2), ct, d.get('coat_neck', .6), 26, fold=.035 * bulk, fseed=M.seed + 2, pad=d.get('pad', 0.))
    if k == 'mail':
        cm = M.mat('mailc', lin('6e6e6a'), .4, Metallic=1.); nt = cm.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 60
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 1.; bp.inputs['Distance'].default_value = .03; nt.links.new(tc.outputs['Object'], vo.inputs['Vector']); nt.links.new(vo.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal'])
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[2].default_value = .25; mr.inputs[3].default_value = .06; mr.inputs[4].default_value = .3; nt.links.new(vo.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])
    else:
        cm = clothmat(M, 'coat', lin(d.get('coat', '243a4d')), d.get('coat_rough', .85), 2.2, .5, .12, .45)
    skl(cm); cut(cm, ck, cw0, 4.2); co.data.materials.append(cm); tc_ = tree(co)
    if d.get('obtach'):   # валик по вороту кафтана: закрывает тёмную щель между кафтаном и архалуком за шеей
        me = co.data; p = get_co(me); ec = Counter(tuple(sorted(e)) for f in me.polygons for e in f.edge_keys); ed = {v for e, c_ in ec.items() if c_ == 1 for v in e if p[v, 2] > 5.9 and abs(p[v, 0]) < 1.6}
        Q = sorted(ed, key=lambda v: math.atan2(p[v, 0], p[v, 1] + .1)); Q = p[Q]   # от правого плеча вокруг шеи к левому, спереди разрыв
        Q = Q[~((Q[:, 1] < -.35) & (abs(Q[:, 0]) < cw0 + ck * np.maximum(0, Q[:, 2] - 4.2) + .02))]
        if len(Q) > 12:
            for _ in range(8): Q[1:-1] = Q[1:-1] * .5 + .25 * (Q[:-2] + Q[2:])
            tube(M, [tuple(q - np.array([q[0], q[1] + .1, 0]) / max(.3, math.hypot(q[0], q[1] + .1)) * .035 + np.array([0, 0, -.01])) for q in Q[::3]], .060, clothmat(M, 'obt', [q * .85 for q in lin(d.get('coat'))], .9, 5, .4, .08, .3), rigid=None)
    if d.get('fur'): furline(tc_, lambda z: cw0 + ck * max(0, z - 4.2), 3.4, ct - .05, d['fur'], L=d.get('furlen', (.12, .25)))
    elif d.get('edge', 1):
        for s in (1, -1): vline(tc_, lambda z: s * (cw0 + ck * max(0, z - 4.2) + .03), 4.3, ct - .02, .022, gm if not d.get('edgec') else M.mat('edge', lin(d['edgec']), .6))
    if d.get('gazyr'):   # cartridge rows of the chokha
        gmat = M.mat('gz', lin(d['gazyr']), .35, Metallic=.6 if d.get('gazyr_metal', 1) else 0)
        for s in (1, -1):
            for i in range(7):
                x = s * (cw0 + .2 + i * .12); h = tc_.ray_cast(Vector((x, -7, 5.78)), Vector((0, 1, 0)))
                if h[0]: p0 = np.array(h[0]) + np.array(h[1]) * .05; tube(M, [p0 + np.array([s * .02, 0, .18]), p0 + np.array([-s * .02, .02, -.22])], .045, gmat, rigid=None)
    if d.get('sash'):   # order ribbon across the chest
        sm_ = clothmat(M, 'sash', lin(d['sash']), .5, 20, .1, .01, .6); P = []
        for t in np.linspace(0, 1, 40):
            x = -1.2 + 2.2 * t; z = 6.45 - 1.9 * t; h = tc_.ray_cast(Vector((x, -7, z)), Vector((0, 1, 0)))
            if h[0]: P.append(np.array(h[0]) + np.array(h[1]) * .03)
        if len(P) > 3:
            for off in (-.09, 0, .09): tube(M, [q + np.array([off * .7, 0, off * .7]) for q in P], .06, sm_, rigid=None)
    if d.get('star'):
        h = tc_.ray_cast(Vector((.85, -7, 6.02)), Vector((0, 1, 0)))
        if h[0]: ball(M, np.array(h[0]), .14, M.mat('star', lin('d8d8d0'), .25, Metallic=1.), (1, .25, 1), None); ball(M, np.array(h[0]) + np.array([0, -.03, 0]), .06, M.mat('starc', lin(d['star']), .2), (1, .4, 1), None)


def _cut(m, kk, w0, z1, sh=0, lap=0.):
    """Make the front transparent in a V: |x-sh| < kk*(z-z1)+w0 (object space); lap shifts the V sideways with height (crossover)."""
    nt = m.node_tree; g = nt.nodes.new('ShaderNodeTexCoord'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Object'], s.inputs[0])

    def Mx(op, a, b):
        q = nt.nodes.new('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b)):
            if hasattr(v, 'default_value'): nt.links.new(v, q.inputs[i])
            else: q.inputs[i].default_value = v
        return q.outputs[0]
    zrel = Mx('MAXIMUM', Mx('SUBTRACT', s.outputs[2], z1), 0); X = Mx('ABSOLUTE', Mx('SUBTRACT', Mx('SUBTRACT', s.outputs[0], sh), Mx('MULTIPLY', zrel, lap)), 0)
    W = Mx('ADD', Mx('MULTIPLY', zrel, kk), w0); nt.links.new(Mx('SUBTRACT', 1, Mx('MULTIPLY', Mx('LESS_THAN', X, W), Mx('LESS_THAN', s.outputs[1], -.35))), nt.nodes['Principled BSDF'].inputs['Alpha'])


def make(M, d):
    _make(M, d)
    if d.get('body'): lower(M, d)


def lower(M, d):
    """Whole figures for the court scenes: the robe below the waist. body = 'sit' (cross-legged on the floor, floor at z = 0.3),
    'chair' (the same lap with the skirt falling to the floor in front) or 'stand' (skirt to the feet)."""
    BV = M.BV; kind = d['body']; k = d.get('k', 'kaftan'); body = ~M.arm
    band = BV[body & (BV[:, 2] > 2.2) & (BV[:, 2] < 2.9)]; rx = abs(band[:, 0]).max() + .25; y0 = (band[:, 1].min() + band[:, 1].max()) / 2; ry = (band[:, 1].max() - band[:, 1].min()) / 2 + .25
    floor = BV[:, 2].min(); coatc = d.get('coat', '243a4d'); robec = d.get('robe', '7a2028')
    if k == 'burka': outer = clothmat(M, 'low_o', [q * .6 for q in lin(d.get('coat', '1c1917'))], .95, 3, .6, .12, .5); inner = clothmat(M, 'low_i', lin(d.get('robe', '2a2622')), .7, 4, .4, .1, .3); w0 = .3
    elif k == 'robe': outer = None; inner = clothmat(M, 'low_i', lin(robec), .5, 3, .35, .1, .4); w0 = 0
    else: outer = clothmat(M, 'low_o', lin(coatc if k != 'mail' else '4a4a48'), .85, 2.2, .5, .12, .45); inner = clothmat(M, 'low_i', lin(robec), .5, 3, .35, .1, .4); w0 = d.get('open', .5)
    if outer: _cut(outer, 0, w0, 99)
    n = 72; seed = M.seed

    knees = .45 if kind == 'sit' else .0

    def ring_mesh(name, prof, grow, mat_, cy=y0):
        """prof: [(z, rx, ry, ycentre shift)]"""
        v = []; r_ = np.random.default_rng(seed)
        ph = r_.uniform(0, 6.28, 3)
        for j, (z, a, b, ys) in enumerate(prof):
            t = j / (len(prof) - 1)
            for i in range(n):
                an = i / n * 2 * math.pi; kn = knees * min(1, t * 2.2) * (math.exp(-((an - math.radians(215)) / .5) ** 2) + math.exp(-((an - math.radians(325)) / .5) ** 2)); f = 1 + grow + kn + t * (.05 * math.sin(an * 9 + ph[0]) + .035 * math.sin(an * 14 + ph[1]) + .02 * math.sin(an * 5 + ph[2]))
                v.append((a * f * math.cos(an), cy + ys + b * f * math.sin(an), z))
        f_ = [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(len(prof) - 1) for i in range(n)]
        o, _ = mesh(name, np.array(v), f_); q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 1; o.data.materials.append(mat_); return o
    if kind == 'stand' and d.get('legs'):   # European coat to the knee, breeches, stockings and boots
        H = 2.9 + 2.6; prof = [(2.9 - H * t, rx * (1 + .35 * t ** .8), ry * (1 + .5 * t ** .8), -.1 * t) for t in np.linspace(0, 1, 7)]
        br = clothmat(M, 'breeches', lin(d.get('breeches', 'd8d0b8')), .8, 8, .2, .03, .3); boot = M.mat('boot', (.012, .011, .01), .35); hx_ = rx * .48
        for s_ in (-1, 1):
            tube(M, [(s_ * hx_, y0, -1.5), (s_ * hx_, y0 - .05, -4.4)], .62, br, radii=[1.1, .8], rigid=None); tube(M, [(s_ * hx_, y0 - .05, -4.3), (s_ * hx_, y0 - .05, floor + .35)], .5, boot, radii=[1.05, .85], rigid=None)
            tube(M, [(s_ * hx_, y0 + .3, floor + .22), (s_ * hx_ * 1.15, y0 - 1.3, floor + .2)], .4, boot, radii=[1, .8], rigid=None)
    elif kind == 'stand':
        H = 2.9 - floor; prof = [(2.9 - H * t, rx * (1 + .55 * t ** .8), ry * (1 + .75 * t ** .8), -.15 * t) for t in np.linspace(0, 1, 9)]
    else:
        zf = .3; prof = [(2.9, rx, ry, 0), (2.35, rx * 1.03, ry * 1.08, -.08), (1.95, rx * 1.15, ry * 1.3, -.3), (1.6, rx * 1.6, ry * 1.75, -.7), (1.2, rx * 2.0, ry * 2.1, -.95), (.75, rx * 2.15, ry * 2.2, -1.0), (zf + .1, rx * 2.15, ry * 2.2, -1.0), (zf, rx * 2.0, ry * 2.05, -1.0)]
        if kind == 'chair':
            prof = prof[:5] + [(.4, rx * 1.75, ry * 1.9, -.9), (-1.5, rx * 1.5, ry * 1.5, -1.3), (-4.2, rx * 1.7, ry * 1.55, -1.5)]
    ring_mesh('low_in', prof, 0, inner)
    if outer: ring_mesh('low_out', prof, .035, outer)
    if getattr(M, 'muff', None):   # hands folded into the wide sleeves, or one hand laid in the breast of the robe
        cu = clothmat(M, 'cuff', [q * .92 for q in lin(coatc if k not in ('robe', 'mail') else robec)], .85, 2.2, .5, .1, .45); tr = clothmat(M, 'cufft', lin(d.get('beltc', 'b98c3e') if isinstance(d.get('beltc'), str) else 'a8843a'), .6, 14, .3, .02, .5)
        A, B_ = M.muff[1], M.muff[-1]; both = not A[2] and not B_[2]
        for s_, (el, wr, hang) in M.muff.items():
            if hang: continue
            dv = (wr - el) / np.linalg.norm(wr - el); end = wr + dv * (.2 if both else .3) + np.array([0, -.02, 0])
            L_w = np.linalg.norm(wr - el); tube(M, [tuple(el - dv * .18), tuple(el + dv * L_w * .12), tuple(el + dv * L_w * .45), tuple(el + dv * L_w * .8), tuple(wr), tuple(end)], .36, cu, radii=[1.15, 1.42, 1.3, 1.14, 1.14, 1.16 if both else .8], rigid=None); tube(M, [tuple(wr - dv * .42), tuple(wr - dv * .3)], .385, tr, radii=[1.03, 1.06], rigid=None)
    if d.get('belt', 1) and k != 'burka':   # sash round the waist
        bm = clothmat(M, 'belt', lin(d.get('beltc', 'b98c3e') if isinstance(d.get('beltc'), str) else 'a8843a'), .6, 14, .3, .02, .5)
        tube(M, [((rx - .16) * math.cos(a), y0 + (ry - .16) * math.sin(a), 2.95 + .05 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], .17, bm, cyclic=True, rigid=None)
