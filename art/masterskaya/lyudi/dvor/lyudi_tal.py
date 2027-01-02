"""Люди галереи в лесу (Талыш и Гилян), весна 1748: знание — znaniya/kaspij.md, «Одежда». Шапка высокая лохматая овчинная; войлочная куртка до колен, широкие тёмные штаны; у Гиляна малиновая суконная шапка в шали. Ружьё кремнёвое длинное, кинжал широкий. STENA=gil — люди Гиляна: та же ткань, другие лица и цвета.
python3 lyudi_tal.py sim khan ; python3 lyudi_tal.py show khan,bek 1400 900 24 75 -1.4"""
import lyudi_aul as LA   # разрезные полы, штаны, сапоги, пояс с кинжалом
from lyudi_aul import *
GIL = os.environ.get('STENA') == 'gil'; LB = LA.LB; LB.CACHE = CACHE = court.CACHE = HERE + 'cache/tal_'; LB.LIKE = {}
import dvor
dvor.POZY['remen'] = lambda at, rest, cp: (at('L', 1, cp(1.15, -1.62, 2.1), (-.85, -.35, -.35), (-.1, .95, -.2), (.45, .5, .55, .6), pole=(1.2, .5, .1)), at('R', -1, cp(-1.15, -1.62, 2.1), (.85, -.35, -.35), (.1, .95, -.2), (.45, .5, .55, .6), pole=(1.2, .5, .1)))
dvor.POZY['usy'] = lambda at, rest, cp: (at('L', 1, cp(1.55, -.95, 2.05), (-.55, -.55, -.55), (-.25, .85, -.3), .35, pole=(1., .45, -.1)), at('R', -1, cp(-.42, -2.05, 5.0), (.45, .25, .85), (.35, .9, -.1), (.5, .55, .62, .7), pole=(.5, .2, -.9)))
_bh = P2['hat']
def hat(h, ez):   # лохматая овчина: длинные пряди поверх высокой шапки, свисают на лоб
    if not h.get('loh'): return _bh(h, ez)
    _bh(h, ez); H = h['h']; hz, cy, t = ez + h['z'], -.52, math.radians(-7); rg = PS.rng; n = 15000; a = rg.uniform(0, 2 * math.pi, n); z = np.r_[rg.uniform(-.02, H, n * 3 // 4), np.full(n - n * 3 // 4, H + .02)]; k = np.where(np.arange(n) < n * 3 // 4, 1., np.sqrt(rg.uniform(.02, 1, n))); r = .05
    x, y = (.80 + r) * np.cos(a) * k, (.985 + r) * np.sin(a) * k; R = np.stack([x, cy + y * math.cos(t) - z * math.sin(t), hz + y * math.sin(t) + z * math.cos(t)], 1); cl = np.round(a * 9) + 31 * np.round(z * 5); j = np.sin(cl * 91.7); d = np.stack([np.cos(a) * .9 * k + .5 * j * np.sin(a), np.sin(a) * .9 * k - .5 * j * np.cos(a), np.where(k < 1, .7, -.35) + .2 * j], 1)
    P2['hairs']('loh', R, d, rg.uniform(.26, .50, n) * h['loh'], 10, .0055, PS.hairmat('loh', lin(h['c']), .5, .5), curl=.045 * np.ones(n), grav=.16, jit=.16, freq=1.3, tip=.4)
P2['hat'] = hat
LICO = {   # взгляд, веки, нос и рот у каждого свои
    'khan': dict(P={'LR:eyes/eye-height2-decr': .3, 'LR:eyes/eye-corner2-down': .3, 'nose/nose-hump-incr': .4, 'nose/nose-scale-vert-incr': .3, 'mouth/mouth-angles-up': .15, 'eyebrows/eyebrows-angle-down': .4}, eye=(.34, .42, .30), look=(-5, -20, 6.5), uzor=('gvozdika', 1.2, ['d8b860', '123222', 'c87a34', 'f0dca0', 'd8b45a'], .15, .5), galun=(3, 'dcb85e')),
    'general': dict(P={'LR:eyes/eye-scale-decr': .35, 'LR:eyes/eye-corner2-up': .4, 'nose/nose-width2-incr': .5, 'mouth/mouth-angles-down': .4, 'eyebrows/eyebrows-angle-down': .7}, eye=(.42, .5, .9), look=(8, -18, 6.8)),
    'bek': dict(P={'LR:eyes/eye-eyefold-angle-down': .5, 'nose/nose-point-down': .5, 'nose/nose-flaring-incr': .3, 'nose/nose-scale-vert-incr': .4}, eye=(.55, .45, .65), look=(9, -18, 6.3)),
    'scribe': dict(P={'LR:eyes/eye-eyefold-down': .4, 'nose/nose-point-width-decr': .5}),
    'heir': dict(P={'LR:eyes/eye-height2-incr': .5, 'nose/nose-width1-decr': .4, 'nose/nose-point-up': .25, 'mouth/mouth-lowerlip-volume-incr': .4}, eye=(.40, .55, .9), look=(-8, -19, 6.6), uzor=('gvozdika', 1.35, ['ecd8a8', '4a1016', '2f5a52', 'f0dca0', 'd8b45a'], .15, .5)),
    'bazaar': dict(P={'X:eye-left-slit': .16, 'X:eye-right-slit': .20, 'nose/nose-point-up': .35, 'nose/nose-flaring-incr': .4, 'mouth/mouth-angles-up': .6, 'eyebrows/eyebrows-trans-up': .4}, eye=(.48, .6, .7), look=(7, -19, 6.9), uzor=('gvozdika', 1.15, ['7a2420', '8a5418', '2f5a52', 'f4e6b8', '9a5a1c'], .15, .5)),
    'ulema': dict(P={'LR:eyes/eye-eyefold-concave': .5, 'LR:eyes/eye-corner2-down': .4, 'nose/nose-width2-decr': .5, 'nose/nose-hump-incr': .6, 'mouth/mouth-scale-horiz-decr': .4}, eye=(.52, .45, .75), look=(-6, -19, 6.9)),
    'poet': dict(P={'LR:eyes/eye-scale-incr': .4, 'nose/nose-point-width-decr': .5, 'mouth/mouth-upperlip-volume-incr': .3, 'eyebrows/eyebrows-trans-up': .5}, eye=(.38, .75, .45), look=(8, -17, 7.4), uzor=('vetka', 1.2, ['e0b868', '2a1430'])),
    'petitioner': dict(P={'LR:eyes/eye-height3-incr': .4, 'nose/nose-scale-vert-incr': .3}, eye=(.44, .5, .6), look=(5, -20, 6.4)),
}
def spec(n):
    loh = lambda c, h=1.35, l=1., **k: dict(k='papaq', h=h, c=c, fl=.02, n=9000, z=.33, loh=l, **k); turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k); kul = lambda c, top='8a1a34', h=1.1, t=5: dict(k='kulah', c=c, top=top, h=h, t=t); A = lambda a, w='averageweight': AGE(CA, a, w)
    H = lambda c, l, s=.12, mo=.34, g=0., **k: dict(c=c, len=l, side=s, mo=mo, var=.35, grey=g, curl=.018, **k); st = dict(leg='stand', nod=0, lean=0, poyas=1)
    S = {
    'khan': dict(P={**A(.45), 'head/head-rectangular': .4, 'LR:cheek/cheek-bones-incr': .5, 'chin/chin-prominent-incr': .4}, age=.45, **{**TAN, 'skin': 'b07c56'}, hair=H('2a1a10', .46, .20, .40, b='21140c'), brow=(.15, .06, .03), nbrow=1000, hat=dict(k='kulah', c='d8a040', top='6a6458', t=6, z=.36), coat='1f5a3a', robe='b0702a', trim='d8b45a', sash='b0702a', fur='3a2417', boot='7a2a1c', leg='cross', hands='khan', nod=0, lean=3, flare=1.25, scale=1.08),
    'bek': dict(shar='231f22', P={**A(.5), 'head/head-rectangular': .5, 'nose/nose-hump-incr': .6, 'LR:cheek/cheek-bones-incr': .6}, age=.55, **DARK, hair=H('17100c', .42, .14, .42), brow=(.13, .05, .03), nbrow=900, hat=loh('2a1e17', 1.45, 1.1), coat='b8925a', robe='8a2a22', trim='5a2a1c', sash='8a2a22', boot='6a4426', hands='guard', podol=5.0, scale=1.02, **st),
    'general': dict(shar='2a2a34', P={**A(.35), 'head/head-square': .6, 'nose/nose-hump-incr': .4, 'neck/neck-scale-horiz-incr': .4, 'chin/chin-width-incr': .4}, age=.35, **TAN, hair=H('1c120c', .16, .08, .50), brow=(.12, .04, .05), nbrow=950, hat=loh('8a7556', 1.2, 1.15), coat='7e2a24', robe='d8c69a', trim='d0a84e', sash='2a1e18', boot='4a2a1a', hands='usy', podol=5.6, **st),
    'scribe': dict(P={**A(.65, 'minweight'), 'nose/nose-point-down': .4, 'head/head-oval': .4}, age=.65, **TAN, hair=H('6a5c50', .5, .10, .26, .3), brow=(.15, .05, .0), hat=turb('e2d6b8', '3a4a6a', 8), coat='34548a', robe='e2d6b0', trim='c0a05a', sash='b0602a', hands='write', lean=14, nod=22),
    'heir': dict(P={**A(.05), 'head/head-oval': .5, 'nose/nose-greek-incr': .4, 'LR:eyes/eye-scale-incr': .3}, age=.05, stubble=0, **{**FAIR, 'skin': 'cc9c78'}, hair=dict(c='241610', len=0, side=0, beard=0, mo=.16, var=.4, curl=.01, moup=.06), brow=(.15, .05, .02), nbrow=760, hat=loh('1a1411', 1.15, .8), coat='8e2230', robe='e6d8b0', trim='d8b45a', sash='2f6a5a', hands='knees', turn=-8, scale=.97),
    'bazaar': dict(P={**A(.6, 'maxweight'), 'head/head-round': .7, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .6, 'head/head-fat-incr': .5}, age=.6, **FAIR, hair=H('6a3418', .46, .15, .32, .15, b='4a2410'), brow=(.16, .06, .0), hat=kul('ead9a8', '9a1c38', 1.1, 6), coat='c8903a', robe='2f6460', trim='7a2420', sash='8a2438', hands='talk', turn=8, lean=6),
    'ulema': dict(P={**A(.85, 'minweight'), 'head/head-triangular': .5, 'LR:cheek/cheek-volume-decr': .6}, age=.9, **TAN, hair=H('c4bcae', .95, .15, .28, b='8a8074'), brow=(.15, .05, .0), hat=turb('f0ebdd', 'd8d0bc', 12, bulk=1.35), coat='5a3a62', robe='e2dac2', trim='a89058', sash='d8ccb0', hands='beads', turn=-10),
    'poet': dict(P={**A(.3, 'minweight'), 'head/head-diamond': .5, 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-bones-incr': .5}, age=.3, **FAIR, hair=H('4a2c1a', .28, .06, .30), brow=(.17, .06, -.01), hat=dict(k='furhat', c='231a15', top='9a1c38', n=20000, z=.36), coat='6a2c5a', robe='e0c888', trim='d0a84e', sash='d89a3a', leg='cross', hands='chest', turn=8, flare=1.25),
    'petitioner': dict(shar='3a3026', P={**A(.55), 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-volume-decr': .5}, age=.6, **DARK, hair=H('3a2c22', .34, .1, .3, .2), brow=(.15, .05, .02), hat=loh('6a5238', .95, .9), coat='d2c2a0', robe='a08458', trim='6a4a2c', sash='2f5a6a', boot='6a4426', leg='stand', hands='bow', bow=8, lean=9, nod=6, podol=5.4),
    }
    c = S[n]
    for k, v in LICO.get(n, {}).items(): c[k] = {**c['P'], **v} if k == 'P' else v
    if GIL: c = gil(n, c, dict(loh=loh, turb=turb, kul=kul, H=H, A=A))
    c['scale'] = c.get('scale', 1) * 1.05; c.setdefault('look', (0, -20, 6.5)); c['chisto'] = 1; c.setdefault('eye', (.50, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); return c
def gil(n, c, F):   # Гилян: суконные малиновые шапки в шалях, шёлк; хан — купец лет пятидесяти, с портрета r_gil
    H, kul, turb, loh = F['H'], F['kul'], F['turb'], F['loh']
    G = {
    'khan': dict(P={'head/head-square': .5, 'head/head-rectangular': 0, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .4, 'LR:eyes/eye-eyefold-down': .4}, skin='cc9a78', skinred='b0644c', age=.65, hair=H('4a443e', .62, .2, .42, .35, b='2c2724'), eye=(.30, .55, .45), hat=turb('efe8d6', 'e6dcc4', 11, bulk=1.35), coat='2a6a3c', robe='dccaa0', sash='c8903a', uzor=('vetka', 1.25, ['d8b860', '123a20'])),
    'bek': dict(P={'head/head-oval': .6, 'head/head-rectangular': 0, 'nose/nose-width2-incr': .4}, skin='b88660', hair=H('2c1c12', .2, .08, .40), hat=kul('d8ccb0', '8a1a34', 1.15, 4), coat='3a5a7a', robe='d8b870', trim='d0a84e', sash='a8342c', uzor=('vetka', 1.3, ['c8d0c8', '16283c'])),
    'general': dict(P={'head/head-diamond': .5, 'head/head-square': .1, 'nose/nose-scale-vert-incr': .5}, skin='b07c56', hair=H('120c09', .5, .14, .44), hat=kul('2f5a52', '9a1c38', 1.25, 5), coat='a8642a', robe='2f4a6a', sash='2a1e18'),
    'scribe': dict(P={'head/head-triangular': .5}, hair=H('2a1e16', .34, .1, .26), age=.3, hat=kul('c8b88a', '5a2a3a', 1., 5), coat='4a6a4a', robe='e6dcc0', sash='8a2438'),
    'heir': dict(P={'head/head-round': .5, 'nose/nose-volume-incr': .3}, hat=kul('e6c060', 'a01c38', 1.05, 4), coat='2f6a8a', robe='ecdcb0', sash='c8602e', uzor=('gvozdika', 1.35, ['f0dca8', '12384c', 'c8602e', 'f0dca0', 'd8b45a'], .15, .5)),
    'bazaar': dict(P={'head/head-oval': .5, 'head/head-round': 0, 'nose/nose-hump-incr': .7}, skin='b88660', hair=H('8a8278', .55, .15, .34, .3, b='5a534a'), hat=turb('b8442e', '2a2a3a', 9), coat='e0cfa0', robe='7a2438', sash='2f5a6a', uzor=('gvozdika', 1.2, ['a83a3a', '7a6a3a', '3a6a5a', 'd8a040', 'a8783a'], .15, .5)),
    'ulema': dict(P={'head/head-rectangular': .5, 'head/head-triangular': 0}, hair=H('3a322c', .85, .15, .3, .2, b='221c18'), age=.6, hat=turb('26382f', '1c2822', 11, bulk=1.25), coat='c8b88e', robe='3a4a40', sash='3a4a40'),
    'poet': dict(P={'head/head-round': .4, 'nose/nose-volume-incr': .4}, hair=dict(c='1a110c', len=0, side=0, beard=0, mo=.40, var=.4, curl=.012, moup=.25), hat=kul('7a9a9a', '8a1a34', 1.1, 4), coat='9a3a2a', robe='e6d8a8', sash='2f6a5a', uzor=('vetka', 1.2, ['ecc878', '3a100c'])),
    'petitioner': dict(P={'head/head-round': .5, 'nose/nose-point-up': .3}, hair=H('7a6a5a', .4, .1, .3, .3), coat='8a9a86', robe='d8c8a0', sash='a8642a', hat=turb('d8ccb0', '6a5a46', 6, bulk=.8)),
    }[n]
    c = dict(c)
    for k, v in G.items(): c[k] = {**c['P'], **v} if k == 'P' else v
    return c
LA.spec = LB.spec = court.spec = spec
_bp = LA.build
def build(n):
    r, b, M, o = _bp(n)
    if n == 'bek':   # длинное кремнёвое ружьё: приклад на полу, ствол в кулаке, выше шапки
        import chisto; g, ax = chisto.kulak(b, M, 'R'); g = np.array(g); fz = r['floor']; e = np.array([g[0] - .10, g[1] - .10, fz + .05]); u = np.array([.02, .02, 1.]); u /= np.linalg.norm(u); L = 17.2; pt = lambda t, d=0: e + u * (L * t) + np.array([0, -d, 0]); Wd = PS.mat('lozh', lin('5a2e18'), .4); St = PS.mat('stvol', (.16, .16, .18), .38, Metallic=1.); Se = PS.mat('kolc', (.72, .68, .58), .28, Metallic=1.)
        def rod(P, R_, m):
            cu = D.curves.new('ruzh', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = 5; cu.use_fill_caps = True; c = cu.splines.new('POLY'); c.points.add(len(P) - 1)
            for i, (p, q) in enumerate(zip(P, R_)): c.points[i].co = (*[float(x) for x in p], 1); c.points[i].radius = q
            cu.materials.append(m); x = D.objects.new('ruzh', cu); bpy.context.scene.collection.objects.link(x); x.parent = r
        T = np.linspace(0, .86, 30); rod([pt(t, .0) for t in T], [float(np.interp(t, [0, .01, .10, .22, .30, .86], [.40, .46, .32,   .20, .23, .18])) for t in T], Wd); rod([pt(t, .16) for t in np.linspace(.24, 1, 12)], [.125] * 11 + [.15], St)
        for t in (.38, .50, .62, .74, .84): rod([pt(t - .006, .08), pt(t + .006, .08)], [.27, .27], Se)
        for t in (.04, .07): rod([pt(t, 0), pt(t + .006, 0)], [.45, .44], Se)
        q = pt(.25, .1) + np.array([-.24, 0, 0]); rod([q + [0, 0, -.45], q + [-.03, 0, .1], q + [-.05, -.02, .5]], [.10, .16, .09], St); rod([q + [-.05, 0, .1], q + [-.34, -.02, .42], q + [-.16, -.02, .70]], [.07, .06, .08], St)   # замок и курок
        rod([pt(.80, -.2), pt(.66, -1.1), pt(.45, -1.5), pt(.28, -1.0), pt(.20, -.2)], [.06] * 5, PS.mat('rem', lin('7a2a1c'), .6))
    return r, b, M, o
LB.build = build
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
