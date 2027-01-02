"""Люди картины «Смерть у ворот Баку», 1806: русский генерал в мундире и двуугольной шляпе с султаном, старик с блюдом ключей, человек хана с пистолетом под плащом.
python3 lyudi_qapi.py sim sisianov; картину собирает art/qapi.py"""
import lyudi_telebe as LT
from lyudi_telebe import *
import dvor
def _qebul(at, rest, cp):   # правая раскрыта вперёд, принять ключи; левая на эфесе шпаги у бедра
    at('R', -1, cp(-1.45, -4.05, 2.85), (.18, -.96, .12), (-.25, .05, .96), (.10, .14, .20, .26), pole=(1, .5, -.8), thumb=(0, 4, 6), spread=4)
    at('L', 1, cp(2.25, -1.25, .95), (.10, -.62, -.75), (-.95, .20, -.10), (.70, .76, .80, .84), pole=(1, .7, -.5), thumb=(18, 22, 20))
def _podnos(at, rest, cp):   # обе руки держат блюдо перед собой, ладони вверх
    at('L', 1, cp(1.55, -3.55, 2.55), (-.28, -.95, .08), (0, .10, 1.), (.22, .26, .32, .38), pole=(1, .6, -.7), thumb=(4, 8, 8), spread=3)
    at('R', -1, cp(-1.55, -3.55, 2.55), (.28, -.95, .08), (0, .10, 1.), (.22, .26, .32, .38), pole=(1, .6, -.7), thumb=(4, 8, 8), spread=3)
def _tapanca(at, rest, cp):   # правая поднимает пистолет, левая отводит край плаща
    at('R', -1, cp(-1.30, -4.55, 7.85), (.05, -.99, -.08), (.95, .12, .10), (.45, .86, .90, .92), pole=(1, .45, -.7), thumb=(22, 26, 20))
    at('L', 1, cp(1.25, -1.95, 3.05), (-.85, -.30, .42), (-.25, .96, .1), (.55, .62, .70, .76), pole=(1, .6, -.6), thumb=(14, 18, 16))
dvor.POZY.update(qebul=_qebul, podnos=_podnos, tapanca=_tapanca)
_hat0 = P2['hat']
def hat(h, ez):   # двуугольная шляпа: тулья, два поля кверху, золотой галун, султан из перьев
    if h.get('k') != 'bicorn': return _hat0(h, ez)
    hz = ez + h.get('z', .30); cy = -.52; rot = math.radians(h.get('rot', 14)); c_, s_ = math.cos(rot), math.sin(rot); T = lambda x, y, z: (x * c_ - y * s_, cy + x * s_ + y * c_, hz + z)
    felt = PS.mat('felt', lin(h.get('c', '14110f')), .85); gold = PS.mat('galun', lin('d8a848'), .3, Metallic=1.)
    def tube(P, r, m):
        cu = D.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; s = cu.splines.new('POLY'); s.points.add(len(P) - 1)
        for i, p in enumerate(P): s.points[i].co = (*[float(x) for x in p], 1)
        cu.materials.append(m); x = D.objects.new('t', cu); bpy.context.scene.collection.objects.link(x)
    n = 48; V = []
    for j in range(9):
        t = j / 8; r = math.cos(t * math.pi / 2) ** .6
        for i in range(n): a = 2 * math.pi * i / n; V.append(T(.84 * r * math.cos(a), 1.02 * r * math.sin(a), -.12 + .85 * math.sin(t * math.pi / 2)))
    mobj('hatc', np.array(V), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(8) for i in range(n)]).data.materials.append(felt)
    m, k = 40, 10
    for e, H in ((-1, 1.25), (1, 1.5)):
        V = []
        for i in range(m + 1):
            s = -1 + 2 * i / m; cs = max(0., math.cos(s * math.pi / 2)); x = 2.05 * s; yb = e * (1.07 * cs ** .7 + .03); yt = e * (.30 * cs + .03); zb = -.30 * s * s - .05; zt = zb + H * cs ** .6 + .10
            for j in range(k + 1): t = j / k; V.append(T(x * (1 + .04 * t), yb + (yt - yb) * t + e * .12 * math.sin(t * math.pi) * cs, zb + (zt - zb) * t))
        o = mobj('hatf', np.array(V), [(i * (k + 1) + j, (i + 1) * (k + 1) + j, (i + 1) * (k + 1) + j + 1, i * (k + 1) + j + 1) for i in range(m) for j in range(k)]); o.data.materials.append(felt); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .05; tube([V[i * (k + 1) + k] for i in range(m + 1)], .032, gold)
    r = PS.rng; c = np.array(T(0, -.30, 1.25))
    for nm, col, n_, ln, sp in (('pl', 'f2eee2', 900, (.7, 1.45), .34), ('pl2', 'd86a22', 260, (.3, .6), .2), ('pl3', '16120f', 260, (.25, .5), .24)):
        d = np.stack([r.normal(0, sp, n_), -.10 + r.normal(0, sp * .6, n_), np.ones(n_)], 1); P2['hairs'](nm, c + r.normal(0, .03, (n_, 3)), d, r.uniform(*ln, n_), 9, .0045, PS.hairmat(nm, lin(col), .5, .1), grav=.05, jit=.06, tip=.25)
P2['hat'] = hat
LM.LYUDI.update({
    'sisianov': dict(P={**AGE(CA, .55), 'head/head-oval': .4, 'head/head-rectangular': .3, 'nose/nose-hump-incr': .7, 'nose/nose-scale-vert-incr': .35, 'LR:cheek/cheek-bones-incr': .4, 'chin/chin-prominent-incr': .5, 'chin/chin-cleft-incr': .4, 'mouth/mouth-angles-up': -.4, 'eyebrows/eyebrows-angle-down': .5, **LR(height2_incr=.5, scale_incr=.2, bag_decr=.3)}, age=.5, **FAIR, hair=dict(c='2a2019', b='2a2019', len=0, side=.17, beard=0, mo=0, var=.35, grey=.35, curl=.014), brow=(.16, .06, .04), nbrow=1000, hat=dict(k='bicorn', h=1., z=.30, rot=14, c='15120f', n=0), coat='1d4030', robe='b4221c', trim='e6b654', sash='dcd8cc', kushak=.05, leg='stand', podol=2.3, flare=1.05, sapog=1, boot='161310', hands='qebul', lean=2, nod=2, turn=0, look=(6, -14, 8.6)),
    'acarci': dict(P={**AGE(CA, .85, 'minweight'), 'head/head-rectangular': .45, 'nose/nose-hump-incr': .5, 'nose/nose-point-down': .5, 'nose/nose-scale-vert-incr': .3, 'LR:cheek/cheek-bones-incr': .7, 'LR:cheek/cheek-volume-decr': .5, 'forehead/forehead-scale-vert-incr': .3, 'eyebrows/eyebrows-trans-up': .5, **LR(height2_incr=.7, scale_incr=.3, bag_decr=.2)}, age=.85, **TAN, hair=dict(c='cfc8ba', b='9a9286', len=.85, side=.18, mo=.40, var=.28, grey=.2, curl=.02, moup=.1), brow=(.18, .075, .035), nbrow=1100, hat=dict(k='papaq', h=1.3, c='2a2320', fl=.06, n=22000, z=.35), coat='7a1a2e', robe='e8dcc0', trim='e0b860', sash='2f6a5e', kushak=.12, leg='stand', podol=6.4, flare=1.4, boot='5a2a1c', hands='podnos', lean=24, nod=12, turn=0, look=(0, -14, 8.)),
    'atici': dict(P={**AGE(CA, .28), 'head/head-square': .4, 'head/head-rectangular': .3, 'nose/nose-hump-incr': .85, 'nose/nose-scale-vert-incr': .25, 'LR:cheek/cheek-bones-incr': .85, 'LR:cheek/cheek-volume-decr': .3, 'chin/chin-width-incr': .3, 'mouth/mouth-angles-up': -.6, 'eyebrows/eyebrows-angle-down': 1., 'eyebrows/eyebrows-trans-down': .5, **LR(height2_incr=.3, scale_incr=.2, bag_decr=.5)}, age=.25, **DARK, hair=dict(c='100b08', b='100b08', len=.42, side=.14, mo=.48, var=.4, curl=.018, moup=.3), brow=(.19, .08, .05), nbrow=1200, hat=dict(k='papaq', h=1.15, c='120f0d', fl=.04, n=22000, z=.35), coat='26365a', robe='c9b078', trim='c8ccd0', sash='8a2a22', kushak=.12, leg='stand', podol=5.6, flare=1.35, boot='2a1a12', hands='tapanca', lean=5, nod=2, turn=8, look=(0, -14, 8.6)),
})
LT.ABA['atici'] = dict(u=112, L=11.6, s=7)
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
