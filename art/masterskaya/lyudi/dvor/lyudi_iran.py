"""Люди двора Ирана, 1748: знание — znaniya/iran.md. Все стоят, кроме правителя. Красный колпак о четырёх углах, низ обмотан шалью. DERJ=afs: Эбрахим, около 23 лет; znd: Керим-хан; qaj: Мохаммад-Хасан.
python3 lyudi_iran.py sim khan ; python3 lyudi_iran.py show khan,ulema 1400 900 24 75 -1.4"""
import lyudi_baku as LB
from lyudi_baku import *
DERJ = os.environ.get('DERJ', 'afs')
LB.CACHE = CACHE = court.CACHE = HERE + 'cache/iran_' + ('' if DERJ == 'afs' else DERJ + '_')
LB.LIKE = {n: 'petitioner' for n in ('heir', 'general', 'bek', 'poet', 'ulema', 'bazaar', 'scribe', 'guard1', 'guard2')}; LB.LIKE.update(petitioner='bek', khan='khan')
# ---- руки стоящих: одна на кинжале; чаша и рог у виночерпия; сложены на груди
import dvor
_src = open(dvor.__file__).read(); _i = _src.index('def pose('); _j = _src.index('    return b.fk(rot,root),rot,root', _src.index("if hands=='lap'"))
_src = _src[_i:_j] + """    if hands=='kinjal':at('L',1,cp(1.9,-.75,.35),(-.1,-.35,-1),(-.9,.1,0),.3,pole=(.9,.8,0));at('R',-1,cp(-.55,-1.85,2.15),(.9,-.25,-.25),(.1,.9,-.35),(.5,.55,.6,.65))
    if hands=='kubok':at('R',-1,cp(-1.0,-2.55,3.1),(.30,-.9,.15),(.2,.1,.95),(.18,.22,.28,.32),thumb=(0,4,6),spread=5);at('L',1,cp(1.15,-2.15,2.9),(-.55,-.7,.25),(-.5,.5,-.3),(.6,.65,.7,.75))
""" + _src[_j:].split('\n')[0] + '\n'; exec(compile(_src, 'pose_iran', 'exec'), dvor.__dict__)
for _m in (court, LB): _m.pose = dvor.pose
import garment; garment.pose = dvor.pose
pose = dvor.pose
FARS = lambda a, w='averageweight', **k: {**AGE(CA, a, w), 'nose/nose-hump-incr': .5, **k}
def spec(n):
    turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k); nadir = lambda c='e0d8c4', top='9a1e22', h=1.15, t=4, **k: dict(k='kulah', c=c, top=top, h=h, t=t, sq=.5, **k)   # колпак Надира
    st_ = dict(leg='stand', nod=0, lean=0)
    KH = {'afs': dict(P=FARS(.03, **{'head/head-oval': .4, 'LR:cheek/cheek-bones-incr': .4, 'LR:eyes/eye-scale-incr': .3, 'chin/chin-prominent-incr': .3}), age=.05, **FAIR, stubble=0, hair=dict(c='17100c', len=0, side=0, beard=0, mo=.26, var=.3, curl=.01, moup=.1), brow=(.14, .06, .03), hat=nadir('e6dfcc', 'a01a20', 1.3, 5, jiqqa=dict(z=.75, gem='1d5a3a', plume='1a1512')), coat='2c6a48', robe='a82a26', trim='e0bc62', sash='d8c69a', fur='3c2618'),
          'znd': dict(P=FARS(.45, 'maxweight', **{'head/head-square': .4, 'nose/nose-volume-incr': .4, 'chin/chin-width-incr': .4}), age=.45, **TAN, hair=dict(c='17100c', b='120c09', len=.42, side=.2, mo=.34, var=.3, curl=.018), brow=(.18, .06, .03), hat=turb('7a8a9a', 'd8ccb2', 9, bulk=1.05), coat='5a4a38', robe='c8bca0', trim='8a6a3a', sash='6a7a8c', fur='3a2a1e'),
          'qaj': dict(P=FARS(.2, **{'head/head-diamond': .5, 'LR:cheek/cheek-bones-incr': .8, 'nose/nose-scale-vert-incr': .3}), age=.25, **TAN, hair=dict(c='120c09', b='0e0a08', len=.95, side=.18, mo=.34, var=.3, curl=.014), brow=(.16, .06, .05), hat=nadir('e0d8c4', 'a83a30', 1.15, 6), coat='2c4470', robe='8a6a34', trim='d8b45a', sash='a83a30', fur='2a1c14')}[DERJ]
    S = {
    'khan': dict(**KH, nbrow=1000, leg='cross', boot='6b2a20', hands='khan', nod=0, lean=2, flare=1.25),
    'heir': dict(P=FARS(0, 'minweight', **{'head/head-round': .4, 'LR:eyes/eye-scale-incr': .4}), age=0, **FAIR, stubble=0, scale=.94, hair=dict(c='1a110c', len=0, side=0, beard=0, mo=0, var=.3, curl=.01), brow=(.16, .05, .0), hat=nadir('c8b070', '9a1e22', 1.05, 4), coat='b0803a', robe='2f4a78', trim='d8b45a', sash='8e2a26', hands='bow', boot='4a2a1c', **{**st_, 'nod': 2}),
    'guard1': dict(P=FARS(.15, **{'head/head-rectangular': .5, 'chin/chin-prominent-incr': .4}), age=.2, **DARK, hair=dict(c='140e0a', len=.2, side=.1, mo=.34, var=.4, curl=.012), brow=(.14, .05, .03), hat=turb('e4decc', 'd8d0bc', 6, bulk=.8), coat='7a2426', robe='c8a860', trim='c9a24a', sash='2c4a5a', hands='guard', boot='3a2418', **st_),
    'general': dict(P=FARS(.5, 'maxweight', **{'head/head-square': .6, 'chin/chin-width-incr': .5, 'neck/neck-scale-horiz-incr': .4}), age=.5, **DARK, hair=dict(c='17100c', len=.26, side=.12, mo=.46, var=.4, grey=.1, curl=.014), brow=(.12, .04, .05), nbrow=950, hat=nadir('3a5a6a', '9a1e22', 1.38, 4), coat='2a3f66', robe='b04a2a', trim='d0a040', sash='c8a24e', hands='kinjal', boot='7a2a1c', turn=10, **st_),
    'bek': dict(P=FARS(.9, 'minweight', **{'head/head-rectangular': .5, 'LR:cheek/cheek-volume-decr': .6, 'LR:eyes/eye-bag-incr': .5}), age=.9, **TAN, hair=dict(c='cfc7ba', b='a0978b', len=.55, side=.15, mo=.36, var=.2, curl=.018), brow=(.13, .05, .02), hat=turb('b04a3a', 'd8ccb2', 10, bulk=1.15), coat='6a5a7a', robe='d6c090', trim='b08a4a', sash='8a3a2a', hands='bow', boot='4a2a1c', turn=10, **{**st_, 'nod': 2}),
    'poet': dict(P=FARS(.3, **{'head/head-oval': .6, 'LR:cheek/cheek-bones-incr': .5}), age=.3, **FAIR, hair=dict(c='2a1a10', len=.34, side=.12, mo=.28, var=.35, curl=.02), brow=(.16, .06, .0), hat=turb('8a9ab0', '9a2a26', 8, bulk=.9), coat='a86a34', robe='2f5a52', trim='d8b45a', sash='e0d2aa', hands='bow', boot='6b2a20', turn=-4, **st_),
    'ulema': dict(P=FARS(.8, **{'head/head-triangular': .4, 'forehead/forehead-scale-vert-incr': .5, 'nose/nose-point-down': .5}), age=.8, **TAN, hair=dict(c='8a8278', b='5a534b', len=.72, side=.16, mo=.3, var=.3, grey=.5, curl=.018), brow=(.14, .05, .0), hat=turb('ece6d8', 'ece6d8', 11, bulk=1.45), coat='4a4034', robe='d8ccb0', trim='6a5a44', sash='d8ccb0', hands='bow', boot='8a6a2a', turn=-10, **{**st_, 'nod': 3}),
    'bazaar': dict(P=FARS(.45, 'averageweight', **{'head/head-round': .5, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .4}), age=.45, **DARK, hair=dict(c='1c130e', len=.3, side=.14, mo=.32, var=.35, curl=.02), brow=(.15, .05, .03), hat=nadir('c87a3a', '8a1a1e', 1.15, 6), coat='3c6a62', robe='8e2a26', trim='c8a24e', sash='d6c090', hands='kinjal', boot='5a2a1c', turn=-10, **st_),
    'scribe': dict(P=FARS(.6, 'minweight', **{'head/head-scale-vert-incr': .3, 'head/head-oval': .4}), age=.6, **TAN, hair=dict(c='4a3a2c', b='2e231b', len=.44, side=.1, mo=.26, var=.3, grey=.25, curl=.02), brow=(.16, .05, .0), hat=turb('c08a4a', '6a1e22', 10, bulk=1.2), coat='8a8a72', robe='5a2a3a', trim='a8843a', sash='c87a3a', prop='scroll', hands='bow', boot='3a2418', turn=4, **{**st_, 'nod': 4}),
    'guard2': dict(P=FARS(.2, **{'head/head-square': .5}), age=.25, **DARK, hair=dict(c='140e0a', len=.28, side=.12, mo=.36, var=.4, curl=.016), brow=(.13, .05, .04), hat=nadir('d6ccb4', '8a1a1e', 1.05, 3), coat='5a6a3a', robe='b08a4a', trim='8a6a3a', sash='7a2420', hands='guard', boot='3a2418', **st_),
    'petitioner': dict(P=FARS(.4, 'minweight'), age=.4, **DARK, hair=dict(c='2a1d14', len=.3, side=.1, mo=.25, var=.4, curl=.02), brow=(.15, .05, .02), hat=dict(k='kulah', c='8a7a62', top='6a5a46', h=.8, t=3), coat='543446', robe='b8a884', trim='2c1a24', sash='b8a060', hands='bow', bow=8, lean=10, nod=12),
    }
    c = S[n]; c.setdefault('eye', (.52, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); c['look'] = (0, -20, 6.5); return c
LB.spec = court.spec = spec
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
