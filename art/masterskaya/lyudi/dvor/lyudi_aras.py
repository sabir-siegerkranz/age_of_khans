"""Люди перехода через Аракс: Ага Мухаммед-хан в седле (безбородый, худой, золотая парча, высокая каджарская шапка) и знаменосец. Посадка и счёт ткани — из lyudi_ohota.
python3 lyudi_aras.py sim agha"""
import lyudi_ohota as LO
from lyudi_ohota import *
import dvor
def _emr(at, rest, cp):   # правая рука вытянута вперёд открытой ладонью вниз — «туда»; левая — повод
    at('R', -1, cp(-2.55, -4.55, 4.05), (.16, -.96, .20), (.10, -.25, -.96), (.10, .14, .20, .28), pole=(1, .45, -.75), thumb=(6, 8, 8), spread=3)
    at('L', 1, cp(.55, -2.95, 1.75), (-.62, -.72, .18), (-.62, .55, -.35), (.74, .78, .82, .86), pole=(.95, .5, -.6), thumb=(18, 22, 20))
def _alem(at, rest, cp):   # правая держит древко знамени у бедра, левая — повод
    at('R', -1, cp(-2.55, -3.05, 3.05), (.30, -.90, .30), (.95, .28, -.05), (.76, .80, .84, .88), pole=(1, .45, -.75), thumb=(18, 22, 20))
    at('L', 1, cp(.55, -2.95, 1.75), (-.62, -.72, .18), (-.62, .55, -.35), (.74, .78, .82, .86), pole=(.95, .5, -.6), thumb=(18, 22, 20))
dvor.POZY.update(emr=_emr, alem=_alem)
LM.LYUDI.update({
    'agha': dict(P={**AGE(CA, .82, 'minweight'), 'head/head-oval': .35, 'head/head-triangular': .45, 'nose/nose-hump-incr': .55, 'nose/nose-scale-vert-incr': .3, 'nose/nose-point-down': .35, 'LR:cheek/cheek-bones-incr': .9, 'LR:cheek/cheek-volume-decr': .9, 'LR:cheek/cheek-inner-decr': .5, 'chin/chin-triangle': .5, 'chin/chin-height-incr': .3, 'mouth/mouth-angles-down': .7, 'mouth/mouth-scale-horiz-decr': .3, 'mouth/mouth-lowerlip-volume-decr': .5, **LR(height2_incr=.35, scale_incr=.15, bag_incr=.8, corner2_down=.3)}, age=.80, skin='c79e7a', skinred='a65e48', skindark='76523e', lip='8a4e46', stubble=0, hair=dict(c='6e665c', b='6e665c', len=0, side=0, beard=0, mo=0, var=.3, grey=.5, curl=.01), brow=(.13, .045, .03), nbrow=620, hat=dict(k='papaq', h=1.80, c='100d0c', fl=-.02, n=18000, z=.35), coat='c8942e', robe='7a1420', trim='f2d688', sash='ece2c8', kushak=.13, leg='sedlo', podol=6.4, flare=1.45, sapog=1, boot='8a1e1a', hands='emr', lean=-5, nod=-4, turn=14, look=(-6, -16, 10.)),
    'elemdar': dict(P={**AGE(CA, .30, 'maxweight'), 'head/head-square': .55, 'nose/nose-volume-incr': .5, 'nose/nose-hump-incr': .3, 'LR:cheek/cheek-volume-incr': .3, 'chin/chin-width-incr': .5, 'neck/neck-scale-horiz-incr': .4, **LR(height2_incr=.5, scale_incr=.2, bag_decr=.6)}, age=.25, **TAN, hair=dict(c='120c09', b='0e0907', len=.62, side=.30, mo=.42, var=.35, grey=.02, curl=.02, moup=.2), brow=(.19, .065, .05), nbrow=1050, hat=dict(k='papaq', h=1.15, c='2a1c14', fl=.10, n=14000, z=.35), coat='1c3f6e', robe='e6d6ac', trim='d8a850', sash='b02a22', kushak=.12, leg='sedlo', podol=6.0, flare=1.45, sapog=1, boot='3a2014', hands='alem', lean=-2, nod=-2, turn=-8, look=(6, -16, 10.)),
})
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
