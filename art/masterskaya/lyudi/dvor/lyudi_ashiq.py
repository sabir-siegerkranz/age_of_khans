"""Люди картины «состязание ашугов»: ашуг поёт стоя, саз высоко у груди; старый мастер сидит, саз стоит на бедре, рука у бороды — готовит ответ.
python3 lyudi_ashiq.py sim ozan"""
import lyudi_dervish as LD_
from lyudi_dervish import *
SAZ = dict(ozan=((-.95, -2.95, 2.55), *LM._ort((.84, -.14, .50), (-.06, -1, .16))), usta=((.95, -3.75, 2.15), *LM._ort((.44, -.02, .90), (-.28, -1, .10))))   # место саза в системе груди: середина деки, ось грифа, лицо
LM.MESTO.update(SAZ)
def _igraet(at, rest, cp):
    c, a, n = SAZ['ozan']; u = np.cross(n, a); u = u if u[2] > 0 else -u; p = c + a * 4.9
    at('L', 1, cp(*(p + n * .55 - u * 1.00)), u * .95 + a * .22 - n * .22, -n + u * .1, (.52, .56, .60, .66), pole=(.75, .55, -.9), thumb=(18, 10, 8), spread=3)
    at('R', -1, cp(*(c - a * 1.15 + n * .58 + u * .55)), a * .90 - u * .38 - n * .15, -n, (.34, .44, .54, .62), pole=(1, .35, -.2), thumb=(10, 16, 14))
def _slushaet(at, rest, cp):   # левая держит гриф, правая гладит бороду
    c, a, n = SAZ['usta']; u = np.cross(n, a); u = u if u[0] > 0 else -u; p = c + a * 3.2
    at('L', 1, cp(*(p + n * .30 + u * 1.00)), -u * .80 - n * .55 + a * .15, -u * .55 + n * .80, (.56, .60, .64, .68), pole=(.9, .5, -.8), thumb=(16, 12, 10), spread=2)
    at('R', -1, cp(-.55, -2.10, 5.62), (.42, .22, .88), (.45, .88, .0), (.30, .42, .56, .66), pole=(.6, .1, -.9), thumb=(6, 10, 10), spread=3)
dvor.POZY.update(igraet=_igraet, slushaet=_slushaet)
LM.LYUDI.update({
    'ozan': dict(P={**AGE(CA, .38, 'maxweight'), 'ROT': 15., 'head/head-square': .35, 'head/head-fat-incr': .15, 'nose/nose-hump-incr': .7, 'nose/nose-scale-vert-incr': .3, 'nose/nose-volume-incr': .25, 'LR:cheek/cheek-bones-incr': .5, 'LR:cheek/cheek-volume-incr': .3, 'chin/chin-width-incr': .35, 'chin/chin-cleft-incr': .5, 'neck/neck-scale-horiz-incr': .3, 'mouth/mouth-angles-up': .8, 'eyebrows/eyebrows-trans-up': .9, **LR(height2_incr=1.1, scale_incr=.45, bag_decr=.7, corner2_up=.3)}, age=.28, **TAN, hair=dict(c='1a110c', b='1a110c', len=0, side=.12, beard=0, mo=.40, var=.35, curl=.010, moup=.75), brow=(.195, .075, .060), nbrow=950, hat=dict(k='papaq', h=1.25, c='5a3a24', fl=.16, n=24000, z=.35), coat='a81c20', robe='1f5a50', trim='deb35a', sash='d9a640', kushak=.14, leg='stand', podol=5.0, flare=1.4, boot='8a2a1e', hands='igraet', lean=-2, nod=-4, turn=12, look=(10, -14, 9.)),
    'usta': dict(P={**AGE(CA, .80), 'head/head-oval': .4, 'head/head-rectangular': .2, 'nose/nose-hump-incr': .35, 'nose/nose-point-down': .45, 'nose/nose-scale-vert-incr': .2, 'LR:cheek/cheek-bones-incr': .7, 'LR:cheek/cheek-volume-decr': .2, 'mouth/mouth-angles-up': 1.2, 'mouth/mouth-laugh-lines-in': .6, 'LR:cheek/cheek-trans-up': .5, 'eyebrows/eyebrows-trans-up': .4, **LR(height2_incr=.75, scale_incr=.35, bag_decr=.6, corner2_up=.5)}, age=.70, **TAN, hair=dict(c='c9c0b2', b='4a4038', len=.52, side=.15, mo=.50, var=.35, grey=.2, curl=.020, moup=.5), brow=(.19, .075, .045), nbrow=1050, hat=dict(k='papaq', h=1.15, c='e4dac4', fl=.18, n=24000, z=.35), coat='1d3f86', robe='ead9ae', trim='e0b45c', sash='a8281f', kushak=.12, leg='taxt', podol=7.0, flare=1.5, boot='d8c49a', hands='slushaet', lean=6, nod=0, turn=-10, look=(-10, -14, 10.5)),
})
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
