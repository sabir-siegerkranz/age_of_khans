"""Люди плетёного аула (Кабарда, Черкесия, Чечня, Абхазия), весна 1748: знание — znaniya/gorcy.md. Шапка низкая, стёганая дольками, с галуном; головы бриты, усы длинные, князь без бороды; газырей рядами нет, кольчуга висит на стене.
python3 lyudi_pleten.py sim khan ; python3 lyudi_pleten.py show khan,general 1400 900 24 75 -1.4"""
import lyudi_aul as LA   # сиденья, разрезные полы, сапоги, пояс с кинжалом — оттуда
from lyudi_aul import *
LB = LA.LB; LB.CACHE = CACHE = court.CACHE = HERE + 'cache/pleten_'; LB.LIKE = {}
import dvor
dvor.POZY['kinjal_l'] = lambda at, rest, cp: (at('R', -1, cp(-1.9, -.75, .35), (.1, -.35, -1), (.9, .1, 0), .3, pole=(.9, .8, 0)), at('L', 1, cp(.60, -1.85, 2.15), (-.9, -.25, -.25), (-.1, .9, -.35), (.5, .55, .6, .65)))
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
LICO = {   # взгляд, веки, нос и рот у каждого свои; усталый один — писец
    'khan': dict(P={'LR:eyes/eye-height2-incr': .3, 'LR:eyes/eye-corner2-up': .3, 'mouth/mouth-angles-up': .15, 'eyebrows/eyebrows-angle-down': .45}, eye=(.44, .55, .35), look=(-4, -20, 6.7), galun=(4, 'd8b45a')),
    'general': dict(P={'LR:eyes/eye-scale-decr': .35, 'nose/nose-width2-incr': .5, 'mouth/mouth-angles-down': .4, 'eyebrows/eyebrows-angle-down': .7}, eye=(.42, .5, .9), look=(-7, -19, 6.8), galun=(3, 'c8c4b8')),
    'bek': dict(P={'LR:eyes/eye-eyefold-angle-down': .5, 'nose/nose-point-down': .5, 'nose/nose-flaring-incr': .3, 'mouth/mouth-scale-horiz-incr': .3}, eye=(.55, .45, .65), look=(-9, -18, 6.3)),
    'scribe': dict(P={'LR:eyes/eye-eyefold-down': .4, 'nose/nose-point-width-decr': .5}),
    'heir': dict(P={'LR:eyes/eye-height2-incr': .5, 'nose/nose-width1-decr': .4, 'nose/nose-point-up': .25, 'mouth/mouth-lowerlip-volume-incr': .4}, eye=(.40, .55, .9), look=(-5, -19, 6.9), galun=(3, 'd8b45a')),
    'bazaar': dict(P={'X:eye-left-slit': .16, 'X:eye-right-slit': .20, 'nose/nose-point-up': .35, 'nose/nose-flaring-incr': .4, 'mouth/mouth-angles-up': .6, 'eyebrows/eyebrows-trans-up': .4}, eye=(.48, .6, .7), look=(5, -20, 6.6), uzor=('gvozdika', 1.1, ['e0b860', '6a2c14', 'e0c890', 'f0dca0', 'd0a84e'], .15, .5)),
    'ulema': dict(P={'LR:eyes/eye-eyefold-concave': .5, 'LR:eyes/eye-corner2-down': .4, 'nose/nose-width2-decr': .5, 'nose/nose-hump-incr': .6, 'mouth/mouth-scale-horiz-decr': .4}, eye=(.52, .45, .75), look=(-6, -19, 6.9)),
    'poet': dict(P={'LR:eyes/eye-scale-incr': .4, 'nose/nose-point-width-decr': .5, 'mouth/mouth-upperlip-volume-incr': .3, 'eyebrows/eyebrows-trans-up': .5}, eye=(.38, .75, .45), look=(-8, -17, 7.4), uzor=('gvozdika', 1.3, ['e8c888', '1e2a44', 'c05a3a', 'f0dca0', 'd8b45a'], .15, .5)),
    'petitioner': dict(P={'LR:eyes/eye-height3-incr': .4, 'nose/nose-scale-vert-incr': .3}, eye=(.44, .5, .6), look=(3, -20, 6.4)),
}
dvor.POZY['usy'] = lambda at, rest, cp: (at('L', 1, cp(1.9, -.75, .35), (-.1, -.35, -1), (-.9, .1, 0), .3, pole=(.9, .8, 0)), at('R', -1, cp(-.42, -2.05, 5.0), (.45, .25, .85), (.35, .9, -.1), (.5, .55, .62, .7), pole=(.5, .2, -.9)))
dvor.POZY['remen'] = lambda at, rest, cp: (at('L', 1, cp(1.15, -1.62, 2.1), (-.85, -.35, -.35), (-.1, .95, -.2), (.45, .5, .55, .6), pole=(1.2, .5, .1)), at('R', -1, cp(-1.15, -1.62, 2.1), (.85, -.35, -.35), (.1, .95, -.2), (.45, .5, .55, .6), pole=(1.2, .5, .1)))
def spec(n):
    dol = lambda c, g='c9a24a': dict(k='dolka', c=c, g=g); turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k); A = lambda a, w='averageweight': AGE(CA, a, w)
    us = lambda c, mo=.50, l=0, g=0., **k: dict(c=c, len=l, side=0, beard=1 if l else 0, mo=mo, moup=.06, var=.3, grey=g, curl=.010, **k)   # усы длинные, голова брита
    sid = dict(leg='stand', sid=3.0, podol=6.5); st = dict(leg='stand', podol=6.6, nod=0, lean=0, poyas=1)
    S = {
    'khan': dict(shar='5a1a22', P={**A(.35), 'head/head-rectangular': .4, 'nose/nose-greek-incr': .5, 'nose/nose-scale-vert-incr': .3, 'LR:cheek/cheek-bones-incr': .5, 'chin/chin-prominent-incr': .5}, age=.4, **FAIR, hair=us('3a2416', .56), brow=(.14, .05, .02), nbrow=850, hat=dol('8a1c2a', 'e0b85a'), coat='e6dfcc', robe='9a1f2a', trim='d8b45a', sash='c8a04a', boot='8a2a24', leg='cross', hands='khan', nod=2, lean=3, flare=1.2, scale=1.10),
    'general': dict(shar='26282e', P={**A(.3), 'head/head-square': .5, 'nose/nose-hump-incr': .5, 'neck/neck-scale-horiz-incr': .3}, age=.3, stubble=0, **TAN, hair=us('1c120c', .52), brow=(.12, .04, .04), nbrow=900, hat=dol('26466a', 'd4d2c8'), coat='2a4a6e', robe='c8a860', trim='c8c4b8', sash='2a1e18', boot='8a2a20', hands='kinjal', **st),
    'bek': dict(shar='3a2c22', P={**A(.7), 'nose/nose-hump-incr': .6, 'LR:cheek/cheek-bones-incr': .6}, age=.75, **DARK, hair=us('9a9286', .54, .30, .5), brow=(.14, .05, .0), nbrow=800, hat=dol('5a6a3a', 'd0a84e'), coat='7a4a2a', robe='d2c090', trim='c2a05a', sash='2a1e18', boot='3a2418', hands='kinjal_l', **st),
    'scribe': dict(P={**A(.6, 'minweight'), 'nose/nose-point-down': .4, 'head/head-oval': .4}, age=.65, **TAN, hair=dict(c='6a5c50', len=.5, side=.10, mo=.26, var=.35, grey=.3, curl=.018), brow=(.15, .05, .0), hat=turb('e6dfcc', '2f5a48', 8), coat='8c6a3c', robe='d2c6a4', trim='c0a05a', sash='2f5a48', hands='write', lean=14, nod=22),
    'heir': dict(shar='26303c', P={**A(.05), 'head/head-oval': .5, 'nose/nose-greek-incr': .4, 'LR:eyes/eye-scale-incr': .3}, age=.05, stubble=0, **FAIR, hair=dict(c='4a2e1c', len=0, side=0, beard=0, mo=.14, var=.4, curl=.01, moup=.06), brow=(.15, .05, .02), nbrow=720, hat=dol('e0d6bc', 'd8b45a'), coat='a8302a', robe='ece2c8', trim='d8b45a', sash='2a1e18', boot='c08a2a', hands='guard', scale=.97, **st),
    'bazaar': dict(shar='4a2a1e', P={**A(.6, 'maxweight'), 'head/head-round': .6, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .5}, age=.6, **FAIR, hair=dict(c='7a4a28', len=.4, side=.12, mo=.34, var=.35, grey=.2, curl=.02), brow=(.16, .06, .0), hat=dol('a8642a', 'd8c48a'), coat='9a4a22', robe='d8a050', trim='d0a84e', sash='2f5a56', boot='5a2a1c', hands='ogon', lean=7, **sid),
    'ulema': dict(shar='3c3830', P={**A(.85, 'minweight'), 'head/head-triangular': .5, 'LR:cheek/cheek-volume-decr': .6}, age=.9, **TAN, hair=dict(c='c4bcae', b='8a8074', len=.95, side=.15, mo=.28, var=.25, curl=.016), brow=(.15, .05, .0), hat=turb('f0ebdd', 'd8d0bc', 12, bulk=1.25), coat='5e3a5c', robe='e2dac2', trim='a89058', sash='d8ccb0', boot='3a2a1c', hands='beads', **sid),
    'poet': dict(P={**A(.45, 'minweight'), 'head/head-diamond': .5, 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-bones-incr': .5}, age=.45, **FAIR, hair=us('7a4a28', .46, .3, .1), brow=(.17, .06, -.01), hat=dol('3a2a5a', 'd4d2c8'), coat='2e4a78', robe='dccfa8', trim='d0a84e', sash='c05a2a', leg='cross', hands='talk', flare=1.25),
    'petitioner': dict(shar='3a3026', P={**A(.5), 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-volume-decr': .5}, age=.5, **DARK, hair=us('2a1d14', .44, .15), brow=(.15, .05, .02), hat=dol('7a5a36', 'b8a070'), coat='3c5c34', robe='d8b870', trim='5a3a24', sash='5a1f1a', boot='5a3a24', leg='stand', hands='bow', bow=8, lean=9, nod=6),
    }
    c = S[n]
    for k, v in LICO.get(n, {}).items(): c[k] = {**c['P'], **v} if k == 'P' else v
    c['scale'] = c.get('scale', 1) * 1.06; c.setdefault('look', (0, -20, 6.5)); c['chisto'] = 1; c.setdefault('eye', (.50, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); return c
LA.spec = LB.spec = court.spec = spec
_bp = LA.build
def build(n):
    r, b, M, o = _bp(n)
    if n == 'heir':   # лук в руке: рукоять в кулаке, плечи отогнуты, тетива к телу
        import chisto; g, ax = chisto.kulak(b, M, 'R'); g = np.array(g); up = np.array([-.20, -.10, 1.]); up /= np.linalg.norm(up); fw = np.array([-.55, -.83, 0]); T_ = np.linspace(-1, 1, 41); P = [g + up * 6.2 * t + fw * (.25 * (1 - math.cos(3.0 * t)) * -3.2 + 2.3 * abs(t) ** 4) for t in T_]
        def rod(P, R_, m):
            cu = D.curves.new('luk', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = 4; cu.use_fill_caps = True; c = cu.splines.new('POLY'); c.points.add(len(P) - 1)
            for i, (p, q) in enumerate(zip(P, R_)): c.points[i].co = (*[float(x) for x in p], 1); c.points[i].radius = q
            cu.materials.append(m); x = D.objects.new('luk', cu); bpy.context.scene.collection.objects.link(x); x.parent = r
        rod(P, [.09 + .09 * (1 - abs(2 * (abs(t)) - 1)) for t in T_], PS.mat('luk', lin('7a2e1a'), .3)); rod([P[1], P[-2]], [.022] * 2, PS.mat('tet', lin('d8ccA0'.lower()), .7)); rod(P[17:24], [.16] * 7, PS.mat('lukr', lin('c9a24a'), .35, Metallic=.8))
    return r, b, M, o
LB.build = build
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
