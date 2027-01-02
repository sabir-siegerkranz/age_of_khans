"""Люди картины «дервиш у ворот»: старый дервиш сидит на тахте, босой, и молодой слуга с подносом. Посадка на тахте — своя: ткань считается над краем сиденья.
python3 lyudi_dervish.py sim dervis"""
import lyudi_mugam as LM
from lyudi_mugam import *
import dvor, garment
dvor.LEGS['taxt'] = dict(t=(.13, -.97, -.04), s=(.06, -.12, -1), f=(.28, -.95, -.12), z=-4.30)
SID = 1.05   # сиденье ниже тазобедренного сустава
def _posoh(at, rest, cp):   # правая сжимает древко тебера, левая держит снизу кяшкуль
    at('R', -1, cp(-2.55, -2.75, 3.35), (.30, -.94, .10), (.93, .30, -.05), (.72, .76, .80, .84), pole=(1, .45, -.6), thumb=(18, 22, 20))
    at('L', 1, cp(1.55, -2.95, 1.95), (-.80, -.58, .05), (-.05, -.15, .98), (.20, .24, .30, .36), pole=(1, .5, -.5), thumb=(4, 8, 8), spread=3)
def _podnos(at, rest, cp):   # поднос на двух ладонях
    for L, s in (('L', 1), ('R', -1)): at(L, s, cp(s * 1.62, -2.60, 1.75), (-s * .42, -.90, .0), (-s * .12, .05, .98), (.12, .14, .18, .24), pole=(1, .7, -.6), thumb=(0, 6, 8), spread=4)
dvor.POZY.update(posoh=_posoh, podnos=_podnos)
LM.LYUDI.update({
    'dervis': dict(P={**AGE(CA, .88, 'minweight'), 'head/head-rectangular': .45, 'nose/nose-hump-incr': .75, 'nose/nose-scale-vert-incr': .35, 'nose/nose-point-down': .3, 'LR:cheek/cheek-bones-incr': .85, 'LR:cheek/cheek-volume-decr': .55, 'forehead/forehead-scale-vert-incr': .3, 'mouth/mouth-angles-up': .9, 'mouth/mouth-laugh-lines-in': .5, 'eyebrows/eyebrows-trans-up': .3, **LR(height2_incr=.95, scale_incr=.45, bag_decr=.5, corner2_up=.4)}, age=.9, **{**TAN, 'skin': 'b98560'}, hair=dict(c='cfc8ba', b='a79d90', len=1.25, side=.24, mo=.42, var=.28, grey=.1, curl=.030, moup=.1), dlin=(.95, 1.75), brow=(.165, .075, .03), nbrow=1150, hat=dict(k='kulah', c='2f7f66', top='ead9b0', t=4, bulk=.9, z=.40), coat='8a5a34', robe='ead9ae', trim='c98a3a', sash='a8301f', kushak=.10, leg='taxt', podol=7.6, flare=1.6, boot='9a6a4a', hands='posoh', lean=7, nod=-2, turn=4, look=(.5, -20, 8.3)),
    'nokar': dict(P={**AGE(CA, .03), 'head/head-oval': .4, 'head/head-round': .3, 'nose/nose-scale-vert-decr': .15, 'nose/nose-hump-incr': .25, 'LR:cheek/cheek-volume-incr': .25, 'chin/chin-cleft-incr': .3, 'eyebrows/eyebrows-trans-up': .7, 'mouth/mouth-angles-up': .8, 'mouth/mouth-upperlip-volume-incr': .25, **LR(height2_incr=1.25, scale_incr=.5, bag_decr=.9, corner2_up=.2)}, age=.0, **TAN, hair=dict(c='1d120c', b='1d120c', len=0, side=.05, beard=0, mo=0, var=.4, curl=.008, moup=.2), brow=(.175, .065, .03), nbrow=820, hat=dict(k='papaq', h=1.0, c='1c1512', fl=.08, n=22000, z=.35), coat='8c1c2c', robe='f0e2c0', trim='deb35a', sash='1f6f74', kushak=.12, leg='stand', podol=5.2, flare=1.35, boot='6a2416', hands='podnos', lean=1, nod=7, turn=-8, look=(-5, -14, 7.)),
})
_mo = garment.mobj
def simulate(b, leg, kw, off, L, floor, **k):
    """на тахте: край сиденья поднимается под бёдра, пока человек садится; пола падает с края до голени"""
    if leg != 'taxt': return _sim(b, leg, kw, off, L, floor, **k)
    h = b.H('upperleg01.L'); z = h[2] - 4.30 - SID; y = h[1] - 2.75; pr = [(30, z), (y + .25, z), (y + .07, z - .07), (y, z - .25), (y, floor), (-30, floor)]; V = np.array([(x, a, c) for a, c in pr for x in (-30., 30.)]); F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pr) - 1)]; print('ТАХТА', round(z - floor, 2), 'край', round(y, 2), 'пол', round(floor, 2))
    def mobj(nm, v, f, smooth=True):
        if nm != 'fl': return _mo(nm, v, f, smooth)
        o = _mo(nm, V, F, False); T = np.linspace(0, 1, 9); garment.keys(o, [V - [0, 0, 9 * max(0, 1 - t * 1.04)] for t in T], [1 + int(i * 44 / 8) for i in range(9)]); return o
    garment.mobj = mobj
    try: return _sim(b, leg, kw, off, L, floor, **k)
    finally: garment.mobj = _mo
_sim = court.simulate; court.simulate = simulate
_bl = LM.LS.build
def build(n):   # длинные волосы из-под колпака: те же корни, пряди до плеч
    dl = LM.spec(n).get('dlin')
    if not dl: return _bl(n)
    h0 = P2['hairs']
    def hairs(nm, roots, dirs, length, npts, *a, **k):
        if nm == 'scalp': r = PS.rng; x = np.sign(roots[:, 0]); cl = np.round(np.arctan2(roots[:, 0], -roots[:, 1]) * 9); dirs = dirs + np.stack([x * .34 + .22 * np.sin(cl * 12.9), .05 + .10 * np.cos(cl * 7.7), 0 * x - .2], 1); length = r.uniform(*dl, len(roots)); npts = 16; k.update(curl=.045 * np.ones(len(roots)), freq=1.6, jit=.10, tip=.12)
        return h0(nm, roots, dirs, length, npts, *a, **k)
    P2['hairs'] = hairs
    try: return _bl(n)
    finally: P2['hairs'] = h0
LM.LS.build = build
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
