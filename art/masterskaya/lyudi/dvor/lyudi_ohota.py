"""Люди большой охоты: бек-сокольник в седле и псарь с тазы. Посадка в седле — своя, ткань считается над боками коня.
python3 lyudi_ohota.py sim ovcu"""
import lyudi_mugam as LM
from lyudi_mugam import *
import dvor, garment
dvor.LEGS['sedlo'] = dict(t=(.66, -.66, -.40), s=(.02, .30, -.95), f=(.22, -.95, -.10), z=0.)
def _ovc(at, rest, cp):   # правая рука в рукавице держит сокола, левая — повод
    at('R', -1, cp(-2.35, -3.15, 4.55), (.30, -.90, .30), (.95, .28, -.05), (.72, .76, .80, .84), pole=(1, .35, -.75), thumb=(18, 22, 20))
    at('L', 1, cp(.55, -2.95, 1.75), (-.62, -.72, .18), (-.62, .55, -.35), (.74, .78, .82, .86), pole=(.95, .5, -.6), thumb=(18, 22, 20))
def _psar(at, rest, cp):   # правая держит сворку у пояса, левая — связку фазанов
    at('R', -1, cp(-1.75, -2.55, 1.9), (.35, -.90, -.10), (.85, .20, -.40), (.74, .78, .82, .86), pole=(1, .7, -.5), thumb=(18, 22, 20))
    at('L', 1, cp(2.25, -1.75, 1.55), (.05, -.85, -.45), (-.90, .10, -.20), (.78, .80, .84, .88), pole=(1, .8, -.5), thumb=(18, 24, 22))
dvor.POZY.update(sokol=_ovc, psar=_psar)
LM.LYUDI.update({
    'ovcu': dict(P={**AGE(CA, .38), 'head/head-rectangular': .45, 'nose/nose-hump-incr': .75, 'nose/nose-scale-vert-incr': .2, 'nose/nose-point-down': .2, 'LR:cheek/cheek-bones-incr': .75, 'chin/chin-prominent-incr': .45, 'chin/chin-width-incr': .25, 'mouth/mouth-angles-up': .8, **LR(height2_incr=.7, scale_incr=.3, bag_decr=.8, corner2_up=.35)}, age=.30, **TAN, hair=dict(c='1a100b', b='150d09', len=.30, side=.10, mo=.40, var=.4, grey=.03, curl=.012, moup=.45), brow=(.16, .055, .045), nbrow=980, hat=dict(k='papaq', h=1.25, c='17110f', fl=.06, n=22000, z=.35), coat='8c1c26', robe='e6cf98', trim='deb35a', sash='1f6a70', kushak=.12, leg='sedlo', podol=6.2, flare=1.45, sapog=1, boot='5a2214', hands='sokol', lean=-3, nod=-2, turn=10, look=(-4, -16, 10.)),
    'psar': dict(P={**AGE(CA, .06), 'head/head-oval': .5, 'head/head-round': .25, 'nose/nose-scale-vert-decr': .2, 'nose/nose-point-up': .2, 'LR:cheek/cheek-volume-incr': .35, 'mouth/mouth-angles-up': 1., 'mouth/mouth-laugh-lines-in': .4, 'mouth/mouth-lowerlip-volume-incr': .3, **LR(height2_incr=1.2, scale_incr=.45, bag_decr=.9, corner2_up=.25)}, age=.0, **TAN, hair=dict(c='3a2013', b='3a2013', len=0, side=.06, beard=0, mo=.16, var=.4, curl=.01, moup=.1), brow=(.155, .055, .03), nbrow=760, hat=dict(k='papaq', h=.95, c='5a3a24', fl=.12, n=22000, z=.35), coat='24507c', robe='ecd9ae', trim='d8a850', sash='c8452a', kushak=.12, leg='stand', podol=4.7, flare=1.35, boot='4a2415', hands='psar', lean=-2, nod=-6, turn=-10, look=(-10, -14, 14.)),
})
_mo = garment.mobj
def simulate(b, leg, kw, off, L, floor, **k):
    """в седле: под полами бочка коня, она поднимается, пока всадник разводит ноги"""
    if leg != 'sedlo': return _sim(b, leg, kw, off, L, floor, **k)
    h = b.H('upperleg01.L'); zc = h[2] - .95; u = np.linspace(0, 2 * math.pi, 37)[:-1]; n = 23; ys = np.linspace(-9, 9, n) + h[1]; rx = np.interp(ys - h[1], (-9, -6, -3, 3, 9), (1.3, 1.9, 2.9, 3.3, 3.4)); top = np.interp(ys - h[1], (-9, -3.5, -2.6, -1, 1.2, 2.6, 3.4, 9), (1.1, .9, .75, 0, 0, .7, -.2, -.1))
    V = np.concatenate([np.stack([rx[i] * np.sign(np.sin(u)) * np.abs(np.sin(u)) ** .8, np.full(36, ys[i]), zc + top[i] - 4.2 + 4.2 * np.cos(u)], 1) for i in range(n)]); F = [(i * 36 + j, i * 36 + (j + 1) % 36, i * 36 + 36 + (j + 1) % 36, i * 36 + 36 + j) for i in range(n - 1) for j in range(36)]
    def mobj(nm, v, f, smooth=True):
        if nm != 'fl': return _mo(nm, v, f, smooth)
        o = _mo(nm, V, F); T = np.linspace(0, 1, 9); garment.keys(o, [V - [0, 0, 9 * max(0, 1 - t * 1.25)] for t in T], [1 + int(i * 44 / 8) for i in range(9)]); return o
    garment.mobj = mobj
    try: return _sim(b, leg, kw, off, L, floor, **k)
    finally: garment.mobj = _mo
_sim = court.simulate; court.simulate = simulate
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
