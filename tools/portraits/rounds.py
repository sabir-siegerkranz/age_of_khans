# Quality rounds on three very different men. Usage: python rounds.py <round-tag> [lo|hi] [a|b|c ...]
import sys, os, time
import numpy as np
from PIL import Image
from khan import *
import post


def macro(eth, age, weight=.5, muscle=.5):
    """MakeHuman macro targets. eth: {'caucasian': .8, 'asian': .2}; age 0 (25 y) .. 1 (90 y); weight, muscle 0..1."""
    P = {}
    for e, w in eth.items():
        P[f'macrodetails/{e}-male-young'] = w * (1 - age); P[f'macrodetails/{e}-male-old'] = w * age
    def tri(v): return {'min': max(0, 1 - v * 2), 'average': 1 - abs(v - .5) * 2, 'max': max(0, v * 2 - 1)}
    for an, aw in (('young', 1 - age), ('old', age)):
        for mn, mw in tri(muscle).items():
            for wn, ww in tri(weight).items():
                if aw * mw * ww: P[f'macrodetails/universal-male-{an}-{mn}muscle-{wn}weight'] = aw * mw * ww
    return P


EXPR = {
    'firm': {'X:eyebrows-left-down': .45, 'X:eyebrows-right-down': .45, 'X:mouth-compression': .35, 'mouth/mouth-angles-down': .3},
    'sly': {'X:eyebrows-left-extern-up': .7, 'X:eye-right-slit': .25, 'X:eye-left-slit': .12, 'mouth/mouth-angles-up': .5, 'asym/asym-mouth-1-r': .6, 'X:mouth-compression': .2},
    'merry': {'mouth/mouth-angles-up': .9, 'LR:cheek/cheek-trans-up': .5, 'mouth/mouth-dimples-in': .4, 'X:mouth-corner-puller': .22, 'X:eye-left-slit': .18, 'X:eye-right-slit': .18, 'X:mouth-compression': .25},
    'tired': {'X:eye-left-closure': .14, 'X:eye-right-closure': .14, 'X:eyebrows-left-inner-up': .5, 'X:eyebrows-right-inner-up': .5, 'mouth/mouth-angles-down': .55, 'LR:eyes/eye-bag-incr': .5, 'X:mouth-compression': .15},
    'proud': {'X:eyebrows-left-extern-up': .35, 'X:eyebrows-right-extern-up': .35, 'X:eye-left-closure': .07, 'X:eye-right-closure': .07, 'mouth/mouth-angles-down': .25, 'X:mouth-compression': .3},
    'pious': {'X:eyebrows-left-inner-up': .6, 'X:eyebrows-right-inner-up': .6, 'X:eye-left-closure': .08, 'X:eye-right-closure': .08, 'X:mouth-compression': .2},
    'fierce': {'X:eyebrows-left-down': .9, 'X:eyebrows-right-down': .9, 'X:nose-left-elevation': .35, 'X:nose-right-elevation': .35, 'X:mouth-compression': .5, 'mouth/mouth-angles-down': .4},
}

TRIO = {
    # old lean Daghestani nutsal
    'a': dict(age=.85, fam='cau', skin='a87a5c', P={**macro({'caucasian': 1}, .7, .15, .55), 'nose/nose-hump-incr': 1., 'nose/nose-scale-depth-incr': .6, 'nose/nose-point-down': .6, 'nose/nose-scale-vert-incr': .4,
              'LR:cheek/cheek-bones-incr': .9, 'LR:cheek/cheek-volume-decr': .7, 'head/head-scale-horiz-decr': .5, 'head/head-rectangular': .5, 'chin/chin-prominent-incr': .5, 'eyebrows/eyebrows-trans-forward': .8,
              'LR:eyes/eye-height2-decr': .3, 'forehead/forehead-temple-decr': .5, **EXPR['firm']},
              hair=dict(c='3a322c', grey=.75, len=.75, side=.22, mo=.3, curl=.025, cheek=-.02), brow=dict(thick=1.3, arch=.04, tilt=.05, z=.15), eye='brownlight',
              hat=dict(k='shaggy', c='c9c2b2', h=1.0, grey=.2, z=.62), dress=dict(k='burka', coat='1d1a18', robe='2c2824', shirt='b8ae98'),
              pose=dict(yaw=-18, pitch=-3, cam=-30), light=dict(side=1), tint=(60, 62, 60)),
    # heavy middle-aged Persianate khan
    'b': dict(age=.5, fam='cau', skin='c89a78', P={**macro({'caucasian': 1}, .4, 1., .4), 'head/head-round': .8, 'head/head-fat-incr': .7, 'LR:cheek/cheek-volume-incr': .8, 'neck/neck-double-incr': .8, 'nose/nose-volume-incr': .5, 'nose/nose-hump-incr': .4,
              'nose/nose-width2-incr': .4, 'LR:eyes/eye-scale-incr': .4, 'LR:eyes/eye-bag-incr': .5, 'mouth/mouth-lowerlip-volume-incr': .6, 'chin/chin-width-incr': .5, **EXPR['proud']},
              hair=dict(c='0e0b0a', len=.55, side=.2, mo=.3, curl=.02, cheek=.05, grey=.06), brow=dict(thick=1.5, arch=.09, tilt=.0, z=.17, x0=.05), eye='brown',
              hat=dict(k='kulah', c='7a2b2e', top='161210', t=5, jiqqa=dict(z=.95)), dress=dict(k='kaftan', coat='4a1a24', robe='8a6a30', brocade=('96702c', '60201e', '1e4854'), trim='b98c3e', fur='2a1c14'),
              pose=dict(yaw=8, pitch=4, cam=16), light=dict(side=-1, fill=.13), tint=(52, 62, 52)),
    # young Georgian prince
    'c': dict(age=.12, fam='cau', skin='d2a688', P={**macro({'caucasian': 1}, .0, .4, .7), 'head/head-oval': .3, 'head/head-square': .35, 'chin/chin-prominent-incr': .5, 'chin/chin-jaw-drop-incr': .4, 'chin/chin-width-incr': .4, 'nose/nose-scale-vert-incr': .3, 'nose/nose-hump-incr': .35,
              'LR:eyes/eye-scale-incr': .3, 'LR:cheek/cheek-bones-incr': .4, 'mouth/mouth-scale-horiz-incr': .2, 'eyebrows/eyebrows-trans-forward': .5, 'eyebrows/eyebrows-trans-down': .4, **EXPR['merry']},
              hair=dict(c='1c130e', len=0, side=0, mo=.2, moup=.25, mothick=.7, stubble=.5, head='short', hcurl=.02), brow=dict(thick=1.5, arch=.05, tilt=.04, z=.15), eye='brownlight',
              hat=dict(k='furhat', c='2a1c14', top='7a1c24', h=.8, z=.5), dress=dict(k='kaftan', coat='6a1a22', robe='20303c', trim='c9a24a', fur='3a2a1e', v=.2, vz=5.9, shirt='e4dcc8'),
              pose=dict(yaw=22, pitch=2, roll=-3, cam=4), light=dict(side=-1, ka=35), tint=(70, 54, 40)),
}


def render(C, out, q='lo', seed=1):
    t = time.time(); M = Man(C, seed).build(); t1 = time.time()
    fc = M.shoot(out + '.png', *((420, 525, 32) if q == 'lo' else (600, 750, 72))); print('build %.0fs render %.0fs' % (t1 - t, time.time() - t1))
    im = post.oil(out + '.png', C.get('tint', (74, 58, 42)), seed, C.get('light', {}).get('side', -1), fc); return im


if __name__ == '__main__':
    tag = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else 'lo'; who = sys.argv[3:] or list(TRIO)
    od = os.path.join(WS, 'rounds'); os.makedirs(od, exist_ok=True); ims = []
    for i, k in enumerate(who):
        im = render(TRIO[k], os.path.join(od, f'{tag}_{k}'), q, seed=3 + 'abc'.index(k)); im.save(os.path.join(od, f'{tag}_{k}.jpg'), quality=92); ims.append(im)
    w, h = ims[0].size; g = 8; S = Image.new('RGB', (len(ims) * (w + g) + g + 90, h + 2 * g), (24, 19, 16))
    for i, im in enumerate(ims):
        S.paste(im, (g + i * (w + g), g)); S.paste(im.resize((74, 90), Image.LANCZOS), (len(ims) * (w + g) + g + 4, g + i * 100))
    S.save(os.path.join(od, f'{tag}_sheet.jpg'), quality=90); print('sheet', os.path.join(od, f'{tag}_sheet.jpg'))
