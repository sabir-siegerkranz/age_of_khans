"""Люди открытой галереи Баку, весна 1748, полдень: знание — znaniya/baku.md, одежда [П]. Хан — бывший адмирал: подзорная труба в кулаке, рукой показывает на модель корабля; капитан тычет пальцем в карту; рыбак принёс рыбу.
python3 lyudi_more.py sim khan ; python3 lyudi_more.py show khan,bek 1400 900 24 75 -1.4"""
import lyudi_aul as LA   # разрезные полы, штаны, сапоги, пояс с кинжалом
from lyudi_aul import *
import chisto
LB = LA.LB; LB.CACHE = CACHE = court.CACHE = HERE + 'cache/more_'; LB.LIKE = {}
import dvor
PZ = dvor.POZY
PZ['more_khan'] = lambda at, rest, cp: (at('L', 1, cp(2.75, -2.95, 3.05), (.62, -.76, .12), (-.35, .15, .92), (.10, .14, .20, .28), thumb=(0, 4, 6), spread=5), at('R', -1, cp(-1.25, -2.25, 2.05), (.62, -.75, .05), (.25, .55, -.75), (.55, .6, .65, .7)))
PZ['ukaz'] = lambda at, rest, cp: (rest('L', 1, .62, .25, .2), at('R', -1, cp(-.55, -3.55, 3.05), (.12, -.95, -.26), (.55, .05, -.83), (.04, .66, .74, .80), thumb=(14, 20, 20)))
PZ['svitok'] = lambda at, rest, cp: (at('L', 1, cp(1.10, -2.75, 2.75), (-.25, -.90, .30), (-.90, .15, .25), (.5, .55, .6, .65), thumb=(10, 16, 16)), at('R', -1, cp(-1.10, -2.75, 2.75), (.25, -.90, .30), (.90, .15, .25), (.5, .55, .6, .65), thumb=(10, 16, 16)))
PZ['rybak'] = lambda at, rest, cp: (at('R', -1, cp(-.70, -1.66, 4.35), (.94, -.12, .25), (.05, 1, 0), (.12, .15, .2, .24), spread=3), at('L', 1, cp(2.05, -2.15, 1.75), (.25, -.72, -.45), (-.35, -.25, .9), (.12, .16, .22, .28), thumb=(0, 4, 6), spread=5))
PZ['strazh'] = lambda at, rest, cp: (at('L', 1, cp(1.15, -1.62, 2.1), (-.85, -.35, -.35), (-.1, .95, -.2), (.45, .5, .55, .6), pole=(1.2, .5, .1)), at('R', -1, cp(-1.9, -.75, .35), (.1, -.35, -1), (.9, .1, 0), .3, pole=(.9, .8, 0)))
LICO = {   # взгляд, веки, нос и рот у каждого свои
    'khan': dict(eye=(.42, .62, .50), look=(6, -19, 6.0), uzor=('gvozdika', 1.25, ['d8b45a', '0e1c36', '8a6a34', 'f0dca0', 'c89a48'], .15, .5), galun=(3, 'd8b45a')),
    'general': dict(P={'LR:eyes/eye-scale-decr': .45, 'X:eye-left-slit': .22, 'X:eye-right-slit': .16, 'nose/nose-width2-incr': .4, 'nose/nose-hump-incr': .6, 'mouth/mouth-angles-down': .2, 'eyebrows/eyebrows-angle-down': .6}, eye=(.34, .38, .22), look=(-3, -19, 4.6)),
    'bek': dict(P={'LR:eyes/eye-eyefold-angle-down': .6, 'nose/nose-point-down': .6, 'nose/nose-scale-vert-incr': .5, 'mouth/mouth-angles-down': .3}, eye=(.55, .45, .65), look=(9, -18, 6.1), uzor=('vetka', 1.25, ['d8b060', '3a0c14'])),
    'scribe': dict(P={'LR:eyes/eye-eyefold-down': .4, 'nose/nose-point-width-decr': .5, 'nose/nose-greek-incr': .4}),
    'heir': dict(P={'LR:eyes/eye-height2-incr': .5, 'LR:eyes/eye-corner2-up': .3, 'nose/nose-point-up': .35, 'mouth/mouth-lowerlip-volume-incr': .5, 'eyebrows/eyebrows-trans-up': .3}, eye=(.36, .5, .28), look=(7, -18, 5.4), uzor=('vetka', 1.15, ['f0dca0', '154a50'])),
    'bazaar': dict(P={'X:eye-left-slit': .18, 'X:eye-right-slit': .14, 'nose/nose-volume-incr': .5, 'nose/nose-flaring-incr': .5, 'mouth/mouth-angles-up': .7, 'eyebrows/eyebrows-trans-up': .5}, eye=(.48, .6, .7), look=(-7, -19, 6.9)),
    'ulema': dict(P={'LR:eyes/eye-eyefold-concave': .5, 'LR:eyes/eye-corner2-down': .5, 'LR:eyes/eye-bag-incr': .4, 'nose/nose-width2-decr': .5, 'nose/nose-scale-vert-incr': .5, 'mouth/mouth-scale-horiz-decr': .4}, eye=(.52, .45, .75), look=(-4, -19, 6.3)),
    'poet': dict(P={'LR:eyes/eye-scale-incr': .35, 'nose/nose-hump-decr': .3, 'nose/nose-point-width-decr': .5, 'mouth/mouth-upperlip-volume-incr': .3}, eye=(.38, .75, .45), look=(0, -16, 3.6), uzor=('gvozdika', 1.25, ['e6c888', '24142e', '7a8a4a', 'f0dca0', 'd8b45a'], .15, .5)),
    'petitioner': dict(P={'LR:eyes/eye-height3-incr': .5, 'nose/nose-base-down': .3, 'nose/nose-width3-incr': .5, 'eyebrows/eyebrows-angle-up': .5, 'mouth/mouth-scale-horiz-incr': .3}, eye=(.44, .5, .6), look=(-6, -19, 6.4)),
    'guard1': dict(P={'LR:eyes/eye-height3-incr': .3, 'nose/nose-flaring-incr': .4, 'nose/nose-hump-incr': .5}, look=(8, -20, 6.6)),
    'strazh': dict(P={'X:eye-left-slit': .14, 'X:eye-right-slit': .18, 'nose/nose-width1-incr': .5, 'nose/nose-point-down': .3, 'mouth/mouth-angles-down': .4}, eye=(.5, .45, .6), look=(-8, -19, 6.6)),
}
SMUGL = dict(skin='b47c56', skinred='a65c42', skindark='76492f', lip='8a4a3c')   # загар моряка и рыбака
def spec(n):
    papaq = lambda c, h=1.2, **k: dict(k='papaq', h=h, c=c, fl=-.03, n=20000, z=.33, **k); turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k); kul = lambda c, top='8a1a34', h=1.1, t=5: dict(k='kulah', c=c, top=top, h=h, t=t); A = lambda a, w='averageweight': AGE(CA, a, w)
    H = lambda c, l, s=.12, mo=.34, g=0., **k: dict(c=c, len=l, side=s, mo=mo, var=.35, grey=g, curl=.018, **k); st = dict(leg='stand', nod=0, lean=0, poyas=1)
    S = {
    'khan': dict(P={**LB.KHAN}, age=.0, skin='c08e6a', skinred='b4664e', skindark='7e5038', lip='a05a4c', stubble=.3, hair=dict(c='0e0b0a', b='0e0b0a', len=.24, side=.10, mo=.30, var=.3, curl=.01), brow=(.165, .055, .01), nbrow=900, hat=dict(k='khan', c='e2cf9c', top='16305a', t=6, z=.36), coat='1f3f78', robe='ece2c8', trim='d8b45a', sash='b02c2c', fur=None, leg='cross', boot='6e2a1c', hands='more_khan', nod=2, lean=4, flare=1.3, scale=1.08),
    'general': dict(P={**A(.55, 'maxweight'), 'head/head-square': .7, 'LR:cheek/cheek-bones-incr': .5, 'neck/neck-scale-horiz-incr': .5, 'chin/chin-width-incr': .6}, age=.6, **SMUGL, hair=H('2a1c14', .30, .14, .46, .25), brow=(.12, .05, .03), nbrow=950, hat=turb('b8442e', '2a2a3a', 6, bulk=.75), coat='b8742c', robe='e6dabc', trim='5a2018', sash='24506e', hands='ukaz', lean=9, nod=10, turn=-4),
    'bek': dict(P={**A(.95), 'head/head-rectangular': .6, 'LR:cheek/cheek-volume-decr': .7, 'LR:cheek/cheek-bones-incr': .6}, age=.95, **TAN, hair=H('d8d2c6', .58, .12, .44, 0., b='b0a89c'), brow=(.14, .05, .03), nbrow=800, hat=papaq('1a1411', 1.3), coat='7c1e2c', robe='d8b868', trim='d8b45a', sash='2c4a3a', hands='uper', leg='cross', turn=10, lean=3, flare=1.25),
    'scribe': dict(P={**A(.35, 'minweight'), 'head/head-oval': .5, 'head/head-scale-vert-incr': .3}, age=.4, **FAIR, hair=H('7a5636', .34, .08, .28, .1), brow=(.16, .05, .0), hat=turb('e6dcc0', '2c4a6a', 8), coat='3c5a44', robe='e2d4a8', trim='c09a4a', sash='a8502a', hands='write', lean=13, nod=20),
    'heir': dict(P={**A(.0, 'minweight'), 'head/head-oval': .4, 'LR:eyes/eye-scale-incr': .3, 'LR:cheek/cheek-volume-incr': .3}, age=.0, **FAIR, stubble=0, hair=dict(c='20140d', len=0, side=0, beard=0, mo=0, var=.4, curl=.01), brow=(.16, .05, .0), nbrow=640, hat=kul('e8b84a', '1f5a6a', 1.05, 4), coat='2c868a', robe='f0e0b4', trim='d8b45a', sash='c0502c', hands='lap', lean=8, turn=14, scale=.94),
    'bazaar': dict(P={**A(.5, 'maxweight'), 'head/head-round': .8, 'LR:cheek/cheek-volume-incr': .6, 'head/head-fat-incr': .6}, age=.5, **FAIR, hair=H('7a3a1a', .44, .17, .30, .05, b='5a2a14'), brow=(.16, .06, .0), hat=turb('e8a838', '8a2a2c', 11, bulk=1.35), coat='d8c088', polosa='9a2e24', robe='2d6a66', trim='8a2a20', sash='2a5a5a', hands='beads', turn=12, lean=3),
    'ulema': dict(P={**A(.85, 'minweight'), 'head/head-triangular': .5, 'forehead/forehead-scale-vert-incr': .5, 'LR:cheek/cheek-volume-decr': .6}, age=.85, **TAN, hair=H('a8a094', .9, .15, .28, .2, b='6a6258'), brow=(.15, .05, .0), hat=turb('f2ecde', 'e0d8c4', 12, bulk=1.4), coat='c8b088', robe='3e5c48', trim='6a5630', sash='3e5c48', hands='beard', turn=6),
    'poet': dict(P={**A(.25, 'minweight'), 'head/head-diamond': .5, 'LR:cheek/cheek-bones-incr': .5, 'chin/chin-triangle': .4}, age=.25, **FAIR, hair=H('3a2416', .26, .05, .28), brow=(.18, .07, -.01), hat=turb('7ab0ac', '6a2a4a', 8, bulk=.95), coat='54346c', robe='ecd8a0', trim='d8a84a', sash='d08a34', leg='cross', hands='svitok', lean=7, nod=12, flare=1.25),
    'petitioner': dict(shar='5a5a54', P={**A(.7, 'minweight'), 'head/head-rectangular': .4, 'LR:cheek/cheek-volume-decr': .7, 'LR:cheek/cheek-bones-incr': .5}, age=.75, **SMUGL, hair=H('8a8278', .30, .1, .28, .35, b='5a5048'), brow=(.15, .05, .02), hat=dict(k='kulah', c='a8946c', top='b8a680', h=.95, t=2, z=.36), coat='8e8f88', robe='c8bea0', trim='6c6a60', sash='a8502a', bos=1, kinjal=0, dlina=.74, leg='stand', hands='rybak', bow=5, lean=7, nod=4, podol=5.2),
    'guard1': dict(shar='26303c', P={**A(.2), 'head/head-oval': .5, 'LR:cheek/cheek-bones-incr': .4}, age=.2, **TAN, hair=dict(c='1a110c', len=0, side=0, beard=0, mo=.48, var=.4, curl=.012, moup=.25), brow=(.14, .04, .03), hat=papaq('1b1613', 1.25), coat='a83428', robe='e0cc98', trim='d8b45a', sash='24303c', boot='3a2418', hands='guard', podol=6.2, **st),
    'strazh': dict(shar='4a2a1e', P={**A(.5, 'maxweight'), 'head/head-square': .5, 'LR:cheek/cheek-volume-incr': .3}, age=.5, **DARK, hair=H('4a2a18', .40, .14, .44, .05), brow=(.13, .05, .035), hat=papaq('9a7a50', 1.0), coat='2c6a72', robe='c8642c', trim='d8b45a', sash='8a2a22', boot='5a3420', hands='strazh', podol=6.0, scale=1.02, **st),
    }
    c = S[n]
    for k, v in LICO.get(n, {}).items(): c[k] = {**c['P'], **v} if k == 'P' else v
    c['scale'] = c.get('scale', 1) * 1.05; c.setdefault('look', (0, -20, 6.5)); c['chisto'] = 1; c.setdefault('eye', (.50, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); return c
LA.spec = LB.spec = court.spec = spec
_bp = LA.build
def build(n):
    r, b, M, o = _bp(n); bs = bpy.context.scene.collection.objects.link
    def rod(P, R_, m):
        cu = D.curves.new('veshch', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = 6; cu.use_fill_caps = True; c = cu.splines.new('POLY'); c.points.add(len(P) - 1)
        for i, (p, q) in enumerate(zip(P, R_)): c.points[i].co = (*[float(x) for x in p], 1); c.points[i].radius = q
        cu.materials.append(m); x = D.objects.new('veshch', cu); bs(x); x.parent = r
    if n == 'khan':   # подзорная труба в кулаке: кожа и три латунных колена
        g, ax = chisto.kulak(b, M, 'R'); g, ax = np.array(g), np.array(ax); ax = ax if ax[2] > 0 else -ax; La = PS.mat('latun', lin('d8a848'), .22, Metallic=1.); Ko = PS.mat('kozhat', lin('5a1c18'), .4); p = lambda t: g + ax * t
        rod([p(-1.5), p(1.0)], [.34, .34], Ko); [rod([p(a), p(c)], [q, q], La) for a, c, q in ((-1.66, -1.36, .40), (.9, 1.12, .38), (1.05, 1.75, .275), (1.7, 1.84, .31), (1.8, 2.4, .215), (2.35, 2.56, .28))]
    if n == 'poet':   # лист со стихами между кулаков, низ завернулся
        a, c = [np.array(chisto.kulak(b, M, L)[0]) for L in 'LR']; N, K_ = 24, 10; V = [a + (c - a) * (1.16 * i / K_ - .08) + np.array([0, -.25 - .10 * math.sin(math.pi * i / K_) + .18 * math.sin(j / N * 3.4), .75 - 3.0 * j / N + .0]) for j in range(N + 1) for i in range(K_ + 1)]
        me = D.meshes.new('list'); me.from_pydata([tuple(map(float, v)) for v in V], [], [(j * (K_ + 1) + i, j * (K_ + 1) + i + 1, (j + 1) * (K_ + 1) + i + 1, (j + 1) * (K_ + 1) + i) for j in range(N) for i in range(K_)]); x = D.objects.new('list', me); bs(x); x.parent = r; me.materials.append(PS.mat('bumaga', lin('e8dab0'), .85))
    return r, b, M, o
LB.build = build
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
