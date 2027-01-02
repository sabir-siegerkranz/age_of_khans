"""Музыканты ночи мугама: ханенде с гавалом, кяманчист, тарист. Позы рук — по месту инструмента: он стоит в той же системе груди, что и кисти.
python3 lyudi_mugam.py sim xanende; картину собирает art/mugam.py"""
import lyudi_sirvan as LS
from lyudi_sirvan import *
import dvor
# место инструмента в координатах груди (единица — 10 см): начало, ось вдоль, лицо
def _ort(a, n): a = unit(a); n = np.asarray(n, float); n = unit(n - a * (n @ a)); return a, n
MESTO = dict(tar=((-.55, -2.75, 2.75), *_ort((.76, -.16, .62), (-.10, -1, .22))), kamanca=((1.02, -3.30, 1.95), *_ort((.20, .09, 1), (-.10, -1, .05))), qaval=((.42, -2.75, 4.35), *_ort((0, .30, 1), (-.10, -1, .30))))
RUKA_SM = (-1.50, -3.78, 3.30)   # где кисть держит смычок
V3 = lambda *v: np.array(v, float)
def _tar(at, rest, cp):
    c, a, n = MESTO['tar']; u = np.cross(n, a); u = u if u[2] > 0 else -u; p = c + a * 3.7; at('L', 1, cp(*(p + n * .62 - u * 1.02)), u * .95 + a * .22 - n * .22, -n + u * .1, (.52, .56, .60, .66), pole=(.75, .55, -.9), thumb=(18, 10, 8), spread=3)
    at('R', -1, cp(*(c - a * 1.45 + n * .55 + u * .15)), a * .93 - u * .22 - n * .15, -n, (.38, .46, .55, .62), pole=(1, .35, -.45), thumb=(10, 16, 14))
def _kam(at, rest, cp):
    c, a, n = MESTO['kamanca']; p = c + a * 4.05; at('L', 1, cp(*(p + V3(.62, .25, -.55))), (-.42, -.62, .66), (-.86, .20, -.15), (.40, .46, .52, .58), pole=(.9, .5, -.8), thumb=(14, 14, 10), spread=3)
    at('R', -1, cp(-1.95, -3.25, 3.12), (.86, -.46, -.08), (.05, -.25, .95), (.42, .48, .55, .60), pole=(1, .5, -.5), thumb=(14, 14, 10))
def _qav(at, rest, cp):
    c, a, n = MESTO['qaval']; x = np.cross(a, n); x = x if x[0] > 0 else -x
    at('L', 1, cp(*(c + x * 1.95 - a * 1.15 + n * .22)), -x * .55 + a * .80 - n * .12, -n + x * -.25, (.10, .16, .22, .30), pole=(.9, .4, -.8), thumb=(4, 6, 8), spread=5)
    at('R', -1, cp(*(c - x * 1.95 - a * 1.05 + n * .30)), x * .72 + a * .62 - n * .10, -n + x * .2, (.06, .12, .18, .24), pole=(1, .5, -.6), thumb=(2, 6, 8), spread=6)
dvor.POZY.update(tar=_tar, kamanca=_kam, qaval=_qav)
LR = lambda **k: {'LR:eyes/eye-' + a.replace('_', '-'): v for a, v in k.items()}
LYUDI = {
    'xanende': dict(P={**AGE(CA, .45), 'ROT': 13., 'head/head-rectangular': .35, 'nose/nose-hump-incr': .55, 'nose/nose-scale-vert-incr': .25, 'nose/nose-flaring-incr': .4, 'LR:cheek/cheek-bones-incr': .6, 'chin/chin-jaw-drop-incr': .2, 'neck/neck-scale-horiz-incr': .2, 'eyebrows/eyebrows-trans-up': .6, **LR(height2_incr=.9, scale_incr=.3, bag_decr=.6)}, rot=.30, age=.30, **TAN, hair=dict(c='1b120d', b='150e0a', len=.34, side=.10, mo=.34, var=.4, grey=.05, curl=.014, moup=.25), brow=(.185, .065, .060), nbrow=900, hat=dict(k='papaq', h=1.35, c='191210', fl=.05, n=22000, z=.35), coat='ead9b2', robe='9c2230', trim='c8963c', sash='a8202c', kushak=.12, hands='qaval', lean=2, nod=-4, turn=4, look=(3, -16, 11.)),
    'kamancaci': dict(P={**AGE(CA, .85, 'maxweight'), 'head/head-round': .6, 'head/head-fat-incr': .35, 'nose/nose-volume-incr': .55, 'nose/nose-point-down': .25, 'LR:cheek/cheek-volume-incr': .6, 'mouth/mouth-angles-up': 1., 'mouth/mouth-laugh-lines-in': .6, 'LR:cheek/cheek-trans-up': .6, **LR(height2_incr=1.1, scale_incr=.35, bag_decr=.8, corner2_up=.3)}, age=.62, **FAIR, hair=dict(c='d9d2c5', b='6f665c', len=.85, side=.20, mo=.34, var=.18, curl=.022, moup=.45), brow=(.175, .060, .065), nbrow=950, hat=dict(k='turban', c='f0e6cf', top='2c6a70', t=12, bulk=1.25), coat='5c1f48', robe='d9a640', trim='dcb65a', sash='2e7f86', kushak=.12, hands='kamanca', lean=5, nod=4, turn=6, look=(6, -16, 11.)),
    'tarzen': dict(P={**AGE(CA, .12), 'head/head-oval': .55, 'nose/nose-greek-incr': .5, 'nose/nose-scale-vert-incr': .15, 'chin/chin-triangle': .35, 'chin/chin-cleft-incr': .4, 'mouth/mouth-angles-up': 1., 'mouth/mouth-lowerlip-volume-incr': .4, **LR(height2_incr=1., scale_incr=.4, bag_decr=.8, corner2_up=.3)}, age=.02, **FAIR, hair=dict(c='23150d', len=0, side=0, beard=0, mo=.34, var=.4, curl=.008, moup=.55), brow=(.16, .055, .03), nbrow=820, hat=dict(k='papaq', h=1.0, c='6a5444', fl=.10, n=22000, z=.35), coat='17636e', robe='e9d3a0', trim='dfb85c', sash='d08a2c', kushak=.12, hands='tar', lean=4, nod=6, turn=-8, look=(-8, -14, 10.5)),
}
_sp = LS.spec
def spec(n):
    if n not in LYUDI: return _sp(n)
    c = dict(LYUDI[n]); c['eye'] = (.52, .85, .55); c['nbeard'] = 15000; c.setdefault('nbrow', 620); return c
LS.spec = LB.spec = court.spec = spec
def build(n): return LS.build(n)
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
