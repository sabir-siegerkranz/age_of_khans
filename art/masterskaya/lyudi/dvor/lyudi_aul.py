"""Люди каменного аула (Авария, Казикумух, Кайтаг, Тарки, Илису, Джар), весна 1748: знание — znaniya/gorcy.md. Шапка овчинная, высокая, кверху уже, верх плоский; газырей рядами нет; кольчуга висит на стене, на людях её нет.
python3 lyudi_aul.py sim khan ; python3 lyudi_aul.py show khan,general 1400 900 24 75 -1.4"""
import lyudi_baku as LB
from lyudi_baku import *
LB.CACHE = CACHE = court.CACHE = HERE + 'cache/aul_'
LB.LIKE = {}
def spec(n):
    papaq = lambda c, h=1.4, **k: dict(k='papaq', h=h, c=c, fl=-.07, n=20000, z=.33, **k); turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k); A = lambda a, w='averageweight': AGE(CA, a, w)
    H = lambda c, l, s=.12, mo=.34, g=0., **k: dict(c=c, len=l, side=s, mo=mo, var=.35, grey=g, curl=.016, **k)
    S = {
    'khan': dict(P={**A(.6), 'head/head-rectangular': .5, 'nose/nose-hump-incr': .7, 'nose/nose-scale-vert-incr': .3, 'LR:cheek/cheek-bones-incr': .6, 'chin/chin-prominent-incr': .5}, age=.6, **DARK, hair=H('241812', .5, .14, .40, .30), brow=(.12, .05, .03), nbrow=950, hat=papaq('1a1412', 1.55), coat='54301f', robe='c9b184', trim='c2a05a', sash='8f2430', fur='3a2a1e', leg='cross', boot='4a2a1c', hands='khan', nod=2, lean=5, flare=1.3),
    'general': dict(P={**A(.4), 'head/head-square': .6, 'nose/nose-hump-incr': .5, 'neck/neck-scale-horiz-incr': .3}, age=.4, **DARK, hair=H('17100c', .30, .10, .42), brow=(.12, .04, .04), nbrow=900, hat=papaq('2a211b'), coat='3b4048', robe='8a7a5c', trim='b0aca0', sash='3a2a20', hands='knees', turn=12),
    'bek': dict(P={**A(.9, 'minweight'), 'nose/nose-hump-incr': .6, 'LR:cheek/cheek-bones-incr': .6, 'LR:cheek/cheek-volume-decr': .5}, age=.9, **TAN, hair=H('cfc8ba', .85, .15, .36, 0., b='9a9284'), brow=(.15, .05, .0), nbrow=800, hat=papaq('cbbd9f', 1.3), coat='6a5a44', robe='b5a47e', trim='4a3a28', sash='6a2a22', hands='chest', turn=14),
    'scribe': dict(P={**A(.55, 'minweight'), 'nose/nose-point-down': .4, 'head/head-oval': .4}, age=.6, **TAN, hair=H('5a4c40', .5, .10, .26, .3), brow=(.15, .05, .0), hat=turb('e0d8c4', '5a4a3a', 8), coat='4a5548', robe='c9ba92', trim='7a6a44', sash='8a7a58', hands='write', lean=14, nod=22),
    'heir': dict(P={**A(.1), 'head/head-oval': .5, 'nose/nose-hump-incr': .4, 'LR:eyes/eye-scale-incr': .2}, age=.1, **FAIR, hair=dict(c='20150f', len=0, side=0, beard=0, mo=.22, var=.4, curl=.01, moup=.1), brow=(.15, .05, .02), nbrow=760, hat=papaq('14100e', 1.45), coat='7a2a26', robe='d8c69a', trim='c2a05a', sash='2a3a54', hands='lap', turn=-12, scale=.96),
    'bazaar': dict(P={**A(.6, 'maxweight'), 'head/head-round': .6, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .5}, age=.6, **FAIR, hair=H('6a3c20', .5, .15, .30, .15), brow=(.16, .06, .0), hat=papaq('4a382a', 1.25), coat='8a6a3c', robe='6a3a2c', trim='4a3020', sash='3c5a5a', hands='talk', turn=-8),
    'ulema': dict(P={**A(.85, 'minweight'), 'head/head-triangular': .5, 'forehead/forehead-scale-vert-incr': .5, 'LR:cheek/cheek-volume-decr': .6}, age=.9, **TAN, hair=H('beb6a8', .95, .15, .28, 0., b='857c70'), brow=(.15, .05, .0), hat=turb('ece7da', 'd8d0bc', 12, bulk=1.25), coat='5a5040', robe='ddd4bc', trim='7d7558', sash='b8ad92', hands='beads', turn=10),
    'poet': dict(P={**A(.4, 'minweight'), 'head/head-diamond': .5, 'nose/nose-greek-incr': .4, 'LR:cheek/cheek-bones-incr': .5}, age=.4, **FAIR, hair=H('4a2c1a', .35, .07, .28), brow=(.17, .06, -.01), hat=papaq('6a5440', 1.2), coat='5a3a4a', robe='d0bf94', trim='9a8050', sash='3c5a5a', hands='beard', turn=-14),
    'petitioner': dict(P={**A(.5), 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-volume-decr': .5}, age=.5, **DARK, hair=H('2a1d14', .3, .1, .26), brow=(.15, .05, .02), hat=papaq('5a4632', 1.15), coat='86765a', robe='a8987a', trim='5a4a34', sash='4a3424', boot='5a3a24', leg='stand', hands='bow', bow=8, lean=10, nod=10),
    'guard1': dict(P={**A(.2), 'nose/nose-scale-vert-incr': .5, 'head/head-oval': .5}, age=.2, **TAN, hair=H('1a110c', .2, .08, .34), brow=(.14, .04, .03), hat=papaq('1b1613', 1.5), coat='46382c', robe='7a6a50', trim='8a8478', sash='2a1e18', boot='3a2418', leg='stand', hands='guard', nod=0, lean=0),
    'guard2': dict(P={**A(.45), 'head/head-square': .5, 'nose/nose-hump-incr': .5}, age=.5, **DARK, hair=H('2c1a10', .4, .12, .36, .1), brow=(.13, .04, .035), hat=papaq('332820', 1.4), coat='2f3a44', robe='8a7650', trim='8a8478', sash='5a2420', boot='3a2418', leg='stand', hands='guard', nod=0, lean=0),
    }
    c = S[n]; c.setdefault('eye', (.52, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); c['look'] = (0, -20, 6.5); return c
LB.spec = court.spec = spec
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
