"""Люди боя: всадник с поднятой саблей на вздыбленном коне и стрелок с кремнёвым ружьём у плеча.
python3 lyudi_doyus.py sim suvari,tufengci; картину собирает art/doyus.py"""
import lyudi_ohota as LO
from lyudi_ohota import *
import dvor
def _sablya(at, rest, cp):   # правая рука с саблей над головой, левая держит повод у гривы
    at('R', -1, cp(-3.5, -1.5, 6.5), (.05, -.72, .68), (.95, .25, .10), (.86, .90, .92, .94), pole=(1, .55, -.25), thumb=(30, 34, 28))
    at('L', 1, cp(.75, -3.35, 1.45), (-.55, -.80, .10), (-.62, .55, -.35), (.78, .82, .86, .90), pole=(.95, .5, -.6), thumb=(18, 22, 20))
def _pricel(at, rest, cp):   # целится: правая у замка, левая под цевьём, приклад в правом плече
    at('R', -1, cp(-1.55, -2.45, 4.0), (.80, -.50, .20), (.45, .55, .70), (.70, .78, .84, .88), pole=(1.2, .25, -.12), thumb=(22, 26, 20))
    at('L', 1, cp(.55, -5.10, 4.1), (-.72, -.62, .30), (-.15, .10, .98), (.50, .55, .60, .66), pole=(.9, .2, -1.), thumb=(10, 14, 14))
dvor.POZY.update(sablya=_sablya, pricel=_pricel)
LM.LYUDI.update({
    'suvari': dict(P={**AGE(CA, .34), 'head/head-rectangular': .35, 'head/head-square': .3, 'nose/nose-hump-incr': .9, 'nose/nose-scale-vert-incr': .3, 'nose/nose-point-down': .3, 'LR:cheek/cheek-bones-incr': .9, 'chin/chin-prominent-incr': .6, 'chin/chin-width-incr': .35, 'mouth/mouth-angles-up': -.3, **LR(height2_incr=.5, scale_incr=.25, bag_decr=.6, corner2_up=.5)}, age=.32, **TAN, hair=dict(c='140c08', b='120a07', len=.34, side=.12, mo=.50, var=.4, grey=.05, curl=.012, moup=.55), brow=(.18, .06, .05), nbrow=1100, hat=dict(k='papaq', h=1.35, c='14100e', fl=.05, n=22000, z=.35), coat='1f5a44', robe='b8281e', trim='e2b654', sash='d8a83a', kushak=.12, leg='sedlo', podol=6.0, flare=1.45, sapog=1, boot='6a2414', hands='sablya', lean=13, nod=-8, turn=-14, look=(8, -16, 6.)),
    'tufengci': dict(P={**AGE(CA, .62), 'head/head-oval': .3, 'head/head-rectangular': .4, 'nose/nose-hump-incr': .6, 'nose/nose-scale-horiz-incr': .3, 'LR:cheek/cheek-bones-incr': .6, 'LR:cheek/cheek-volume-decr': .5, 'chin/chin-prominent-incr': .3, 'mouth/mouth-angles-up': -.5, **LR(height2_incr=.2, scale_incr=.1, bag_decr=.2, corner2_up=.2)}, age=.60, **TAN, hair=dict(c='6a6258', b='4a4038', len=.55, side=.14, mo=.36, var=.35, grey=.4, curl=.02), brow=(.17, .06, .04), nbrow=900, hat=dict(k='papaq', h=1.05, c='8a7c68', fl=.14, n=22000, z=.35), coat='3a3f6e', robe='e0cfa2', trim='c8ccd0', sash='a83a22', kushak=.12, leg='stand', podol=3.7, flare=1.25, boot='3a2014', hands='pricel', lean=6, nod=9, turn=12, look=(6, -14, 0.)),
})
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
