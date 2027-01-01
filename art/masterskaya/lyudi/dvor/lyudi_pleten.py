"""Люди плетёного аула (Кабарда, Черкесия, Чечня, Абхазия), весна 1748: знание — znaniya/gorcy.md. Шапка низкая, стёганая дольками, с галуном; головы бриты, усы длинные, князь без бороды; газырей рядами нет, кольчуга висит на стене.
python3 lyudi_pleten.py sim khan ; python3 lyudi_pleten.py show khan,general 1400 900 24 75 -1.4"""
import lyudi_baku as LB
from lyudi_baku import *
LB.CACHE = CACHE = court.CACHE = HERE + 'cache/pleten_'; DV = os.environ.get('DVOR', '')
LB.LIKE = {}
_bh = P2['hat']
def hat(h, ez):   # долька дыни: низкий купол из стёганых клиньев, галун по швам и по краю
    if h['k'] != 'dolka': return _bh(h, ez)
    hz, cy, t, n = ez + .30, -.52, math.radians(-7), 12; pr = [(-.03, .0), (.03, .05), (.04, .24), (.02, .44), (-.07, .66), (-.24, .86), (-.46, 1.00), (-.64, 1.06), (-.765, 1.08), (-.79, 1.08)]; o, hp = P2['lathe']('dolka', pr, cy, hz, t); R_, Z_ = zip(*pr[:-1]); rr = lambda z: float(np.interp(z, Z_, R_))
    me = o.data; C = np.array([hp(0, -.79, z) for z in (0., 1.)], float)
    for v in me.vertices:   # клинья выпуклые, шов утоплен
        d = np.array(v.co) - C[0]; a = math.atan2(d[1], d[0]); k = 1 + .045 * (abs(math.sin(a * n / 2)) ** .6 - .6); v.co = (C[0][0] + d[0] * k, C[0][1] + d[1] * k, v.co[2])
    q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 2; me.materials.append(PS.mat('dol', lin(h['c']), .8, Sheen_Weight=.3)); ga = PS.mat('dolg', lin(h['g']), .35, Metallic=.8)
    def tube(P, r, cyc=False):
        cu = D.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; s = cu.splines.new('POLY'); s.points.add(len(P) - 1); s.use_cyclic_u = cyc
        for i, p in enumerate(P): s.points[i].co = (*[float(x) for x in p], 1)
        cu.materials.append(ga); x = D.objects.new('t', cu); bpy.context.scene.collection.objects.link(x)
    for z, w in ((.03, .030), (.13, .018)): tube([hp(a, rr(z) + .025, z) for a in np.linspace(0, 2 * math.pi, 97)[:-1]], w, True)
    for k in range(n): a = k * 2 * math.pi / n; tube([hp(a, rr(z) - .004, z) for z in np.linspace(.13, 1.07, 18)], .014)
    tube([hp(a, -.70, 1.10) for a in np.linspace(0, 6.283, 13)[:-1]], .035, True)
P2['hat'] = hat
def spec(n):
    dol = lambda c, g='c9a24a': dict(k='dolka', c=c, g=g); turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k); A = lambda a, w='averageweight': AGE(CA, a, w)
    us = lambda c, mo=.50, l=0, g=0., **k: dict(c=c, len=l, side=0, beard=1 if l else 0, mo=mo, moup=.06, var=.3, grey=g, curl=.010, **k)   # усы длинные, голова брита
    S = {
    'khan': dict(P={**A(.35), 'head/head-rectangular': .4, 'nose/nose-greek-incr': .5, 'nose/nose-scale-vert-incr': .3, 'LR:cheek/cheek-bones-incr': .5, 'chin/chin-prominent-incr': .5}, age=.4, **FAIR, hair=us('3a2416', .56), brow=(.14, .05, .02), nbrow=850, hat=dol('7a2430'), coat='e2dccb', robe='8a2a30', trim='c9a24a', sash='c2b27a', boot='8a2a24', leg='cross', hands='khan', nod=2, lean=4, flare=1.2),
    'general': dict(P={**A(.3), 'head/head-square': .5, 'nose/nose-hump-incr': .5, 'neck/neck-scale-horiz-incr': .3}, age=.3, **TAN, hair=us('1c120c', .52), brow=(.12, .04, .04), nbrow=900, hat=dol('3a4a5c', 'c2c2ba'), coat='56646e', robe='d2c6a4', trim='b8b4a6', sash='3a2a20', boot='5a2a1c', leg='stand', hands='chest', nod=0, lean=0),
    'bek': dict(P={**A(.55), 'nose/nose-hump-incr': .6, 'LR:cheek/cheek-bones-incr': .6}, age=.55, **DARK, hair=us('4a4038', .54, .22, .35), brow=(.14, .05, .0), nbrow=800, hat=dol('6a5a3a'), coat='8a7450', robe='5a3a30', trim='c2a05a', sash='2a1e18', boot='4a2a1c', leg='stand', hands='beard', nod=0, lean=0),
    'scribe': dict(P={**A(.6, 'minweight'), 'nose/nose-point-down': .4, 'head/head-oval': .4}, age=.65, **TAN, hair=dict(c='6a5c50', len=.5, side=.10, mo=.26, var=.35, grey=.3, curl=.018), brow=(.15, .05, .0), hat=turb('e6dfcc', '4a5a48', 8), coat='5a6450', robe='d2c6a4', trim='7a6a44', sash='8a7a58', hands='write', lean=14, nod=22),
    'heir': dict(P={**A(.05), 'head/head-oval': .5, 'nose/nose-greek-incr': .4, 'LR:eyes/eye-scale-incr': .3}, age=.05, **FAIR, hair=dict(c='4a2e1c', len=0, side=0, beard=0, mo=.14, var=.4, curl=.01, moup=.06), brow=(.15, .05, .02), nbrow=720, hat=dol('2f5a6a'), coat='a8392e', robe='e6dcc0', trim='d8b45a', sash='2a3a54', hands='lap', turn=-12, scale=.95),
    'bazaar': dict(P={**A(.6, 'maxweight'), 'head/head-round': .6, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .5}, age=.6, **FAIR, hair=dict(c='6a4226', len=.4, side=.12, mo=.34, var=.35, grey=.2, curl=.02), brow=(.16, .06, .0), hat=dol('8a6a3c', 'b8b4a6'), coat='6a7a5a', robe='c2a878', trim='8a7a50', sash='7a2a2a', hands='talk', turn=-8),
    'ulema': dict(P={**A(.85, 'minweight'), 'head/head-triangular': .5, 'LR:cheek/cheek-volume-decr': .6}, age=.9, **TAN, hair=dict(c='c4bcae', b='8a8074', len=.95, side=.15, mo=.28, var=.25, curl=.016), brow=(.15, .05, .0), hat=turb('f0ebdd', 'd8d0bc', 12, bulk=1.25), coat='46563f', robe='ddd4bc', trim='7d7558', sash='b8ad92', hands='beads', turn=10),
    'poet': dict(P={**A(.5, 'minweight'), 'head/head-diamond': .5, 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-bones-incr': .5}, age=.5, **FAIR, hair=us('5a3a24', .46, .3, .1), brow=(.17, .06, -.01), hat=dol('5a3a5a', 'c2c2ba'), coat='7a5a7a', robe='d8ca9e', trim='9a8050', sash='3c5a5a', hands='beard', turn=-14),
    'petitioner': dict(P={**A(.5), 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-volume-decr': .5}, age=.5, **DARK, hair=us('2a1d14', .44, .15), brow=(.15, .05, .02), hat=dol('8a7a5e', '5a4a34'), coat='9a8a6a', robe='b8a888', trim='5a4a34', sash='4a3424', boot='5a3a24', leg='stand', hands='bow', bow=8, lean=10, nod=10),
    'guard1': dict(P={**A(.2), 'nose/nose-scale-vert-incr': .5, 'head/head-oval': .5}, age=.2, **TAN, hair=us('1a110c', .46), brow=(.14, .04, .03), hat=dol('4a3a2a', 'b8b4a6'), coat='3a4450', robe='a89878', trim='8a8478', sash='2a1e18', boot='3a2418', leg='stand', hands='guard', nod=0, lean=0),
    'guard2': dict(P={**A(.4), 'head/head-square': .5, 'nose/nose-hump-incr': .4}, age=.4, **FAIR, hair=us('6a3c20', .50), brow=(.13, .04, .035), hat=dol('6a2a2a', 'b8b4a6'), coat='6a5a44', robe='c2b28a', trim='8a8478', sash='2a3a44', boot='3a2418', leg='stand', hands='guard', nod=0, lean=0),
    }
    c = S[n]
    if DV == 'che' and n == 'khan': c.update(coat='7a6a52', robe='b8a888', trim='8a7a5a', hair=us('5a5048', .44, .6, .4))   # Алды: свой князь, но без роскоши, борода
    c.setdefault('eye', (.50, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); c['look'] = (0, -20, 6.5); return c
LB.spec = court.spec = spec
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
