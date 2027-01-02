"""Люди двора Ширвана, весна 1748: знание — znaniya/sirvan.md. Хан — Hacı Məhəmmədəli, глубокий старик в винном кафтане; стража в кольчугах и шлемах; газырей нет ни у кого (их нашили позже).
python3 lyudi_sirvan.py sim khan ; python3 lyudi_sirvan.py show khan,guard1 1400 900 24 75 -1.4"""
import lyudi_baku as LB
from lyudi_baku import *
LB.CACHE = CACHE = court.CACHE = HERE + 'cache/sirvan_'; MEST = os.environ.get('MESTNOE', '1') != '0'
LB.LIKE = {}   # DRAFT=1 берёт карабахскую ткань того же имени
# ---- шлем: стальной купол с рёбрами и шипом, наносник, кольчужная бармица
_bh = P2['hat']
def steel(n, c, r=.28): return PS.mat(n, lin(c), r, Metallic=1.)
def hat(h, ez):
    if h['k'] != 'shlem': return _bh(h, ez)
    hz, cy, t = ez + h.get('z', .30), -.52, math.radians(-5); pr = [(-.03, .0), (.02, .06), (.02, .30), (-.03, .62), (-.16, .92), (-.38, 1.16), (-.62, 1.32), (-.735, 1.42), (-.765, 1.75), (-.79, 1.86)]
    o, hp = P2['lathe']('shlem', pr, cy, hz, t); q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 2; o.data.materials.append(steel('shl', '8d8f92')); br = steel('shlb', 'c09a4a', .3)
    def tube(P, r, m, cyc=False):
        cu = D.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; s = cu.splines.new('POLY'); s.points.add(len(P) - 1); s.use_cyclic_u = cyc
        for i, p in enumerate(P): s.points[i].co = (*[float(x) for x in p], 1)
        cu.materials.append(m); x = D.objects.new('t', cu); bpy.context.scene.collection.objects.link(x)
    R_, Z_ = zip(*pr); rr = lambda z: np.interp(z, Z_, R_)
    for z, w in ((.03, .050), (.27, .028)): tube([hp(a, rr(z) + .015, z) for a in np.linspace(0, 2 * math.pi, 73)[:-1]], w, br, True)
    for k in range(8): a = k * math.pi / 4 + .39; tube([hp(a, rr(z) + .010, z) for z in np.linspace(.30, 1.38, 16)], .018, br)
    f = -math.pi / 2; tube([hp(f, .07, z) for z in (.42, .10, -.18, -.42)], .034, steel('nan', '9a9c9e'))   # наносник
    n, m = 90, 26; V = []; F = []   # бармица: сетка колец сзади и с боков
    for j in range(m + 1):
        for i in range(n + 1): a = f + .62 + (2 * math.pi - 1.24) * i / n; z = -.02 - 1.55 * j / m; V.append(tuple(float(x) for x in hp(a, .03 + .16 * (j / m) ** 1.4 + .02 * math.sin(a * 9) * j / m, z)))
    F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]; me = D.meshes.new('barm'); me.from_pydata(V, [], F); o = D.objects.new('barm', me); bpy.context.scene.collection.objects.link(o); [setattr(p, 'use_smooth', True) for p in me.polygons]; q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .03; me.materials.append(kolca(PS.mat('kolb', lin('6f7276'), .42, Metallic=1.)))
P2['hat'] = hat
def kolca(m, k=9.):   # кольчуга: мелкие кольца рельефом
    t = m.node_tree; N, K = t.nodes.new, t.links.new; b = t.nodes['Principled BSDF']; tc = N('ShaderNodeTexCoord'); v = N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = k; v.inputs['Randomness'].default_value = .12; K(tc.outputs['Object'], v.inputs['Vector']); r = N('ShaderNodeMath'); r.operation = 'PINGPONG'; r.inputs[1].default_value = .28; K(v.outputs['Distance'], r.inputs[0]); p = N('ShaderNodeBump'); p.inputs['Strength'].default_value = 1.; p.inputs['Distance'].default_value = .05; K(r.outputs[0], p.inputs['Height']); K(p.outputs[0], b.inputs['Normal']); return m
# у каждого свой взгляд, веки, нос и рот: усталых двое — хан и писец
LICO = {
    'khan': dict(P={'LR:eyes/eye-height2-decr': .35, 'LR:eyes/eye-eyefold-angle-down': .5, 'nose/nose-point-down': .3, 'mouth/mouth-angles-down': .25}, eye=(.52, .7, .42), look=(-5, -18, 5.4), uzor=('vetka', 1.3, ['d8ac50', '3a0a1c']), galun=(3, 'd8b45a')),
    'general': dict(P={'LR:eyes/eye-scale-decr': .3, 'LR:eyes/eye-corner2-up': .5, 'nose/nose-width2-incr': .6, 'nose/nose-scale-depth-incr': .5, 'mouth/mouth-angles-down': .45, 'eyebrows/eyebrows-angle-down': .7}, eye=(.5, .9, .35), look=(9, -18, 7.2), uzor=('gvozdika', 1.5, ['c8a24e', '141f38', '3a5a7a', 'f0dca0', 'd8b45a'], .15, .58)),
    'bek': dict(hat=dict(k='papaq', h=.85, c='5a5048', fl=.12, n=20000, z=.33), P={'LR:eyes/eye-height1-incr': .45, 'LR:eyes/eye-corner1-down': .3, 'nose/nose-point-up': .2, 'mouth/mouth-angles-up': .25, 'eyebrows/eyebrows-angle-up': .5}, eye=(.44, .5, .85), look=(10, -16, 7.2), coat='4f6b74', uzor=('vetka', 1.2, ['d8c88a', '26363c'])),
    'scribe': dict(P={'LR:eyes/eye-eyefold-down': .4, 'nose/nose-point-width-decr': .5}),
    'heir': dict(P={'LR:eyes/eye-height2-incr': .4, 'nose/nose-scale-vert-decr': .2, 'nose/nose-width1-decr': .4, 'mouth/mouth-lowerlip-volume-incr': .4}, eye=(.52, .85, .6), look=(-8, -18, 6.4)),
    'bazaar': dict(P={'X:eye-left-slit': .14, 'X:eye-right-slit': .2, 'LR:eyes/eye-bag-incr': .4, 'nose/nose-flaring-incr': .5, 'nose/nose-point-up': .35, 'mouth/mouth-angles-up': .6, 'eyebrows/eyebrows-trans-up': .5}, eye=(.5, .7, .7), look=(6, -19, 6.8)),
    'ulema': dict(P={'LR:eyes/eye-eyefold-concave': .5, 'LR:eyes/eye-corner2-down': .4, 'nose/nose-hump-incr': .7, 'nose/nose-width2-decr': .4, 'mouth/mouth-scale-horiz-decr': .4}, eye=(.58, .4, .8), look=(-7, -19, 5.6), coat='c8b88e', robe='5f7f78', sash='6a4a7a'),
    'poet': dict(hat=dict(k='papaq', h=1.0, c='3a2014', fl=.03, n=20000, z=.33), P={'LR:eyes/eye-scale-incr': .35, 'LR:eyes/eye-corner2-up': .3, 'nose/nose-point-width-decr': .4, 'mouth/mouth-upperlip-volume-incr': .3, 'eyebrows/eyebrows-trans-up': .4}, eye=(.42, .55, .9), look=(-10, -17, 7.6)),
    'petitioner': dict(boot='3e2014', leg='heels', bow=8, lean=10, coat='8a6f4a', sash='2f5a6a', robe='c0b088'),
    'guard1': dict(P={'LR:eyes/eye-height3-incr': .3, 'nose/nose-hump-incr': .6, 'LR:cheek/cheek-bones-incr': .5}, look=(6, -20, 6.9)),
    'guard2': dict(P={'X:eye-left-slit': .12, 'X:eye-right-slit': .12, 'nose/nose-volume-incr': .5, 'mouth/mouth-angles-down': .3}, look=(-7, -20, 6.2)),
}
def spec(n):
    papaq = lambda c, h=1.2, fl=.02, **k: dict(k='papaq', h=h, c=c, fl=fl, n=20000, z=.33, **k); ostr = lambda c='15110f', top='1c1613', **k: dict(k='furhat', c=c, top=top, n=20000, z=.36, **k); turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k)
    S = {
    'khan': dict(P={**AGE(CA, 1.), 'head/head-rectangular': .5, 'nose/nose-hump-incr': .6, 'nose/nose-scale-vert-incr': .3, 'LR:cheek/cheek-bones-incr': .5, 'LR:cheek/cheek-volume-decr': .5, 'LR:eyes/eye-bag-incr': .6, 'chin/chin-prominent-incr': .4}, age=1., **TAN, hair=dict(c='d6d0c4', b='a8a094', len=.95, side=.17, mo=.40, var=.25, curl=.018), brow=(.14, .05, .01), nbrow=900, hat=papaq('13100f', 1.35, .06), coat='6a1832', robe='e6dcc0', trim='cfa650', sash='d2b070', fur='2c1d14', leg='cross', boot='6a2a1c', hands='khan', nod=2, lean=5, flare=1.3),
    'general': dict(P={**AGE(CA, .55, 'maxweight'), 'head/head-square': .6, 'nose/nose-hump-incr': .5, 'chin/chin-width-incr': .5, 'neck/neck-scale-horiz-incr': .3}, age=.55, **DARK, hair=dict(c='1a120e', len=.42, side=.13, mo=.42, var=.35, grey=.12, curl=.014), brow=(.12, .04, .04), nbrow=950, hat=papaq('191412', 1.25, .03), coat='24355c', robe='d6c08a', trim='c2c2ba', sash='8f2440', hands='knees', turn=14),
    'bek': dict(P={**AGE(CA, .3), 'head/head-oval': .5, 'nose/nose-scale-vert-incr': .4, 'nose/nose-greek-incr': .4, 'LR:cheek/cheek-bones-incr': .6}, age=.3, **TAN, hair=dict(c='20150f', len=.18, side=.08, mo=.34, var=.4, curl=.014, moup=.15), brow=(.14, .045, .03), hat=ostr(), coat='5c5f63', robe='a8842e', trim='c9a24a', sash='c8c8c0', hands='chest', turn=12),
    'scribe': dict(P={**AGE(CA, .7, 'minweight'), 'nose/nose-hump-incr': .5, 'head/head-scale-vert-incr': .3, 'LR:eyes/eye-bag-incr': .4}, age=.75, **TAN, hair=dict(c='7c7266', b='40362e', len=.6, side=.1, mo=.24, var=.3, grey=.35, curl=.02), brow=(.16, .05, .0), hat=turb('e2dccb', '24355c', 8), coat='6b4a3a', robe='cdbb8e', trim='a08040', sash='2f5a6a', hands='write', lean=15, nod=26),
    'heir': dict(P={**AGE(CA, .1), 'head/head-oval': .5, 'nose/nose-hump-incr': .3, 'LR:eyes/eye-scale-incr': .25, 'chin/chin-prominent-incr': .3}, age=.1, **FAIR, hair=dict(c='1c120c', len=0, side=0, beard=0, mo=.26, var=.4, curl=.01, moup=.2), brow=(.15, .05, .02), nbrow=760, hat=papaq('1a1412', 1.1, .05), coat='2f6a78', robe='ead9b0', trim='d8b45a', sash='a0284a', hands='lap', turn=-14, scale=.96),
    'bazaar': dict(P={**AGE(CA, .6, 'maxweight'), 'head/head-round': .7, 'head/head-fat-incr': .6, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .5}, age=.6, **FAIR, hair=dict(c='5a3a22', b='40281a', len=.5, side=.15, mo=.26, var=.35, grey=.2, curl=.024), brow=(.16, .06, .0), hat=turb('e8dfc8', '8a2438', 11, bulk=1.25), coat='8a5a2a', robe='8f2a50', trim='d8b45a', sash='3c6f8a', hands='talk', turn=-8),
    'ulema': dict(P={**AGE(CA, .9, 'minweight'), 'head/head-triangular': .5, 'nose/nose-point-down': .5, 'forehead/forehead-scale-vert-incr': .5, 'LR:cheek/cheek-volume-decr': .6}, age=.95, **TAN, hair=dict(c='c8c0b2', b='8f867a', len=1.0, side=.16, mo=.3, var=.2, curl=.016), brow=(.15, .05, .0), hat=turb('f0ebdd', 'd8d0bc', 12, bulk=1.35), coat='3a4a3c', robe='ddd4bc', trim='7d7558', sash='b8ad92', hands='beads', turn=10),
    'poet': dict(P={**AGE(CA, .35, 'minweight'), 'head/head-diamond': .5, 'nose/nose-greek-incr': .5, 'LR:cheek/cheek-bones-incr': .5, 'chin/chin-triangle': .4}, age=.35, **FAIR, hair=dict(c='2a1a12', len=.4, side=.06, mo=.26, var=.4, curl=.02, dens=.6), brow=(.18, .07, -.01), hat=ostr('2a1c15', '3a2a20'), coat='4a5f86', robe='e0d2a6', trim='b08c48', sash='b8622e', hands='beard', turn=-14),
    'petitioner': dict(P={**AGE(CA, .5), 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-volume-decr': .4}, age=.5, **DARK, hair=dict(c='2a1d14', len=.3, side=.1, mo=.25, var=.4, curl=.02), brow=(.15, .05, .02), hat=ostr('3c2c20', '4a3a2c'), coat='7a6a52', robe='b0a27e', trim='5a4630', sash='7a3a2a', boot='6b3a20', leg='stand', hands='bow', bow=10, lean=12, nod=12),
    'guard1': dict(P={**AGE(CA, .2), 'nose/nose-scale-vert-incr': .5, 'head/head-oval': .5}, age=.2, **TAN, hair=dict(c='1a110c', len=.2, side=.08, mo=.34, var=.4, curl=.012), brow=(.14, .04, .03), leg='stand', hands='guard', nod=0, lean=0),
    'guard2': dict(P={**AGE(CZ, .5), 'head/head-square': .5, 'nose/nose-hump-incr': .4}, age=.5, **DARK, hair=dict(c='241812', len=.4, side=.12, mo=.36, var=.4, grey=.1, curl=.02), brow=(.13, .04, .035), leg='stand', hands='guard', nod=0, lean=0),
    }
    c = S[n]
    if n.startswith('guard'): c.update(dict(hat=dict(k='shlem', c='8d8f92'), coat='5f6266', robe='7d2438', trim='b9a06a', sash='7d2438', boot='5a2a1c', mail=1) if MEST else dict(hat=papaq('1b1613', 1.15), coat='24355c', robe='b98a3a', trim='c9a24a', sash='7d2438', boot='5a2a1c'))
    for k, v in LICO.get(n, {}).items(): c[k] = {**c['P'], **v} if k == 'P' else v
    c['chisto'] = 1; c.setdefault('eye', (.52, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); c.setdefault('look', (0, -20, 6.5)); return c
LB.spec = court.spec = spec
_b2 = LB.build
def build(n):
    r, b, M, o = _b2(n)
    if spec(n).get('mail'):   # верх кафтана — кольчуга
        m = D.materials.get('coat' + n); q = m.node_tree.nodes['Principled BSDF']; q.inputs['Metallic'].default_value = .85; q.inputs['Roughness'].default_value = .42; q.inputs['Sheen Weight'].default_value = 0; [m.node_tree.links.remove(l) for l in list(q.inputs['Normal'].links)]; kolca(m)
    return r, b, M, o
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
