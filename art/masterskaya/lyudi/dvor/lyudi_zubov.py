"""Люди похода Зубова, 1796: молодой генерал в седле (зелёный мундир, красный воротник, золотое шитьё), старый пушкарь с банником (красная куртка артиллерии), гренадер с ружьём. Посадка и счёт ткани — из lyudi_ohota.
python3 lyudi_zubov.py sim zubov,pushkar,grenader"""
import lyudi_aras as LA
from lyudi_aras import *
import dvor, court
def _bannik(at, rest, cp):   # правая сжимает древко банника, левая на поясе
    at('R', -1, cp(-2.55, -2.75, 3.35), (.30, -.94, .10), (.93, .30, -.05), (.72, .76, .80, .84), pole=(1, .45, -.6), thumb=(18, 22, 20))
    at('L', 1, cp(1.9, -.75, .35), (-.1, -.35, -1), (-.9, .1, 0), .3, pole=(.9, .8, 0))
def _ruzhyo(at, rest, cp):   # правая держит ружьё за ствол у груди, левая на ремне сумки
    at('R', -1, cp(-2.35, -2.55, 3.05), (.30, -.94, .10), (.93, .30, -.05), (.72, .76, .80, .84), pole=(1, .45, -.6), thumb=(18, 22, 20))
    at('L', 1, cp(1.75, -2.55, 1.9), (-.35, -.90, -.10), (-.85, .20, -.40), (.74, .78, .82, .86), pole=(1, .7, -.5), thumb=(18, 22, 20))
dvor.POZY.update(bannik=_bannik, ruzhyo=_ruzhyo)
_K = dict(k='papaq', c='0f0e0d', n=400, z=.35)
LM.LYUDI.update({
    'zubov': dict(P={**AGE(CA, .12), 'head/head-oval': .6, 'nose/nose-greek-incr': .5, 'chin/chin-cleft-incr': .3, 'mouth/mouth-angles-up': .6, 'LR:cheek/cheek-volume-incr': .2, **LR(height2_incr=.9, scale_incr=.35, bag_decr=.8)}, age=.08, **court.FAIR, stubble=0, hair=dict(c='6a4a2c', b='5a3e24', len=0, side=.10, beard=0, mo=0, var=.4, curl=.01), brow=(.15, .05, .03), nbrow=800, hat=dict(_K, h=.55, fl=0.), coat='1f4a2e', robe='b0221c', trim='e6c06a', sash='d9d4c4', kushak=.10, galun=(5, 'e0b858'), leg='sedlo', podol=5.2, flare=1.4, sapog=1, boot='12100e', hands='emr', lean=-4, nod=-3, turn=14, look=(-6, -16, 10.)),
    'pushkar': dict(P={**AGE(CA, .55, 'maxweight'), 'head/head-square': .55, 'nose/nose-volume-incr': .55, 'nose/nose-hump-incr': .2, 'chin/chin-width-incr': .45, 'neck/neck-scale-horiz-incr': .35, 'mouth/mouth-angles-down': .3, **LR(height2_incr=.5, scale_incr=.2, bag_incr=.3)}, age=.5, **TAN, hair=dict(c='3a2a1c', b='2e2016', len=0, side=.18, beard=0, mo=.52, var=.4, grey=.25, curl=.015, moup=.1), brow=(.18, .07, .05), nbrow=1050, hat=dict(_K, h=.80, fl=-.03), coat='a3261e', robe='161412', trim='161412', sash='e6dfcc', kushak=.07, leg='stand', podol=4.0, flare=1.12, sapog=1, boot='12100e', hands='bannik', lean=2, nod=-2, turn=-12, look=(-8, -14, 12.)),
    'grenader': dict(P={**AGE(CA, .2, 'minweight'), 'head/head-rectangular': .45, 'nose/nose-point-up': .3, 'nose/nose-scale-vert-decr': .1, 'LR:cheek/cheek-bones-incr': .5, 'chin/chin-prominent-incr': .3, 'eyebrows/eyebrows-trans-up': .4, **LR(height2_incr=1., scale_incr=.4, bag_decr=.7)}, age=.18, **court.FAIR, hair=dict(c='8a5a2c', b='7a4e26', len=0, side=.08, beard=0, mo=.28, var=.4, curl=.012, moup=.3), brow=(.15, .05, .03), nbrow=820, hat=dict(_K, h=.80, fl=-.03), coat='1f4a2e', robe='b0221c', trim='b0221c', sash='e6dfcc', kushak=.07, leg='stand', podol=4.0, flare=1.12, sapog=1, boot='12100e', hands='ruzhyo', lean=0, nod=0, turn=10, scale=1.03, look=(8, -14, 10.)),
})
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
