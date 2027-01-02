"""Люди картины «штурм Гянджи», январь 1804: Джавад-хан с поднятой саблей, молодой стрелок с кремнёвкой, старый воин в шлеме и кольчуге с копьём.
python3 lyudi_ganja.py sim cavad ; картину собирает art/ganja.py"""
import lyudi_mugam as LM
from lyudi_mugam import *
import dvor
def _qilinc(at, rest, cp):   # правая подняла саблю над головой, левая держит щит перед грудью
    at('R', -1, cp(-3.25, -1.05, 8.55), (-.30, -.15, .94), (.30, -.93, -.05), (.90, .93, .96, 1.), pole=(1, .45, -.8), thumb=(24, 32, 28))
    at('L', 1, cp(2.75, -2.05, 3.55), (-.35, -.90, .25), (-.85, .45, .10), (.88, .92, .95, 1.), pole=(1, .6, -.7), thumb=(22, 30, 26))
def _nisan(at, rest, cp):   # ружьё у плеча: правая у замка, левая под стволом
    at('R', -1, cp(-1.45, -2.05, 5.25), (.32, -.92, .05), (.90, .22, -.25), (.58, .64, .70, .76), pole=(1, .6, -.5), thumb=(12, 18, 16))
    at('L', 1, cp(.25, -4.55, 5.05), (-.55, -.80, .12), (.10, .05, 1), (.42, .48, .54, .60), pole=(1, .5, -.9), thumb=(8, 12, 12))
def _nize(at, rest, cp):   # копьё двумя руками: укол вперёд и вниз, через зубец
    at('R', -1, cp(-1.55, -1.35, 4.95), (.85, -.12, -.48), (.10, .10, -1), (.80, .84, .88, .92), pole=(1, .7, -.3), thumb=(22, 28, 26))
    at('L', 1, cp(.55, -4.25, 3.95), (-.85, .08, -.45), (0, .05, -1), (.78, .82, .86, .90), pole=(1, .5, -.8), thumb=(20, 26, 24))
dvor.POZY.update(qilinc=_qilinc, nisan=_nisan, nize=_nize)
PQ = lambda c, h, fl=.05, **k: dict(k='papaq', h=h, c=c, fl=fl, n=22000, z=.35, **k)
LM.LYUDI.update({
    'cavad': dict(P={**AGE(CA, .78), 'ROT': 12., 'head/head-rectangular': .55, 'nose/nose-hump-incr': .85, 'nose/nose-scale-vert-incr': .12, 'LR:cheek/cheek-bones-incr': .7, 'LR:cheek/cheek-volume-decr': .35, 'chin/chin-prominent-incr': .45, 'forehead/forehead-scale-vert-incr': .25, 'eyebrows/eyebrows-angle-down': .9, 'eyebrows/eyebrows-trans-down': .35, **LR(height2_incr=.45, scale_incr=.25, bag_incr=.35, eyefold_angle_down=.4)}, rot=.30, age=.72, **TAN,
                  hair=dict(c='2a2320', b='8f8880', len=.78, side=.17, mo=.44, var=.35, grey=.38, curl=.018, moup=.05), brow=(.20, .085, .05), nbrow=1200, hat=PQ('120e0c', 1.45, .04), coat='7a1626', robe='c89a3c', trim='e0b65a', sash='2a6a4c', fur='2c1d14', kushak=.14, leg='stand', podol=6.7, flare=1.4, boot='8a1f1c', hands='qilinc', lean=-3, nod=-5, turn=-8, scale=1.05, look=(-6, -16, 9.)),
    'tufeng': dict(P={**AGE(CA, .08, 'minweight'), 'ROT': 9., 'head/head-oval': .55, 'nose/nose-scale-vert-decr': .2, 'nose/nose-point-up': .35, 'nose/nose-width1-decr': .3, 'LR:cheek/cheek-bones-incr': .35, 'chin/chin-triangle': .4, 'mouth/mouth-lowerlip-volume-incr': .35, 'eyebrows/eyebrows-trans-up': .3, **LR(height2_incr=1.1, scale_incr=.45, bag_decr=.8, corner2_up=.35)}, rot=.24, age=.04, **FAIR,
                   hair=dict(c='241610', b='241610', len=0, side=.04, beard=0, mo=.28, var=.4, curl=.010, moup=.3), brow=(.16, .055, .03), nbrow=800, hat=PQ('5a4434', .95, .14), coat='1f5a5e', robe='c8642c', trim='d8b45a', sash='a8242c', kushak=.12, leg='stand', podol=4.6, flare=1.35, boot='3a2418', hands='nisan', lean=7, nod=9, turn=-6, scale=.98, look=(0, -20, 3.)),
    'nizeci': dict(P={**AGE(CA, .62, 'maxweight'), 'head/head-square': .65, 'nose/nose-volume-incr': .6, 'nose/nose-flaring-incr': .4, 'nose/nose-hump-incr': .2, 'chin/chin-width-incr': .5, 'neck/neck-scale-horiz-incr': .4, 'LR:cheek/cheek-volume-incr': .3, 'eyebrows/eyebrows-trans-down': .6, 'mouth/mouth-angles-down': .5, **LR(height2_incr=.3, scale_decr=.25, bag_incr=.5)}, age=.6, **DARK,
                   hair=dict(c='4a4038', b='9a9288', len=.62, side=.18, mo=.46, var=.3, grey=.3, curl=.024, moup=-.05), brow=(.15, .09, .05), nbrow=1150, hat=dict(k='shlem', c='8d8f92'), coat='5f6266', robe='7d2438', trim='b9a06a', sash='c8922c', kushak=.13, mail=1, leg='stand', podol=4.8, flare=1.3, boot='5a2a1c', hands='nize', lean=14, nod=8, turn=4, scale=1.0, look=(2, -16, 2.)),
})
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
