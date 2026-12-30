# The three layers: FACES (about 45 base faces by people) -> person (age, build, hair, expression)
# -> role (hat, dress). spec() turns one line of data into the full dict that khan.Man builds.
import hashlib, math, copy
import numpy as np

ALIAS = {
    'hump': 'nose/nose-hump-incr', 'nlong': 'nose/nose-scale-vert-incr', 'nshort': 'nose/nose-scale-vert-decr', 'ndepth': 'nose/nose-scale-depth-incr', 'nflat': 'nose/nose-scale-depth-decr',
    'ndown': 'nose/nose-point-down', 'nup': 'nose/nose-point-up', 'nwide': 'nose/nose-scale-horiz-incr', 'nnarrow': 'nose/nose-scale-horiz-decr', 'nvol': 'nose/nose-volume-incr', 'nvol-': 'nose/nose-volume-decr',
    'nconc': 'nose/nose-curve-concave', 'nconv': 'nose/nose-curve-convex', 'ngreek': 'nose/nose-greek-incr', 'nflare': 'nose/nose-flaring-incr', 'ntipw': 'nose/nose-point-width-incr', 'nbase': 'nose/nose-width3-incr', 'nbase-': 'nose/nose-width3-decr',
    'hround': 'head/head-round', 'hsquare': 'head/head-square', 'hoval': 'head/head-oval', 'hrect': 'head/head-rectangular', 'htri': 'head/head-triangular', 'hinv': 'head/head-invertedtriangular', 'hdiam': 'head/head-diamond',
    'hwide': 'head/head-scale-horiz-incr', 'hnarrow': 'head/head-scale-horiz-decr', 'hlong': 'head/head-scale-vert-incr', 'hshort': 'head/head-scale-vert-decr', 'hfat': 'head/head-fat-incr', 'hthin': 'head/head-fat-decr', 'hold': 'head/head-age-incr',
    'cbone': 'LR:cheek/cheek-bones-incr', 'cbone-': 'LR:cheek/cheek-bones-decr', 'cvol': 'LR:cheek/cheek-volume-incr', 'cvol-': 'LR:cheek/cheek-volume-decr', 'cin': 'LR:cheek/cheek-inner-incr',
    'chprom': 'chin/chin-prominent-incr', 'chprom-': 'chin/chin-prominent-decr', 'chw': 'chin/chin-width-incr', 'chw-': 'chin/chin-width-decr', 'jaw': 'chin/chin-jaw-drop-incr', 'jaw-': 'chin/chin-jaw-drop-decr',
    'chbone': 'chin/chin-bones-incr', 'chcleft': 'chin/chin-cleft-incr', 'chtri': 'chin/chin-triangle', 'chh': 'chin/chin-height-incr', 'chh-': 'chin/chin-height-decr', 'prog': 'chin/chin-prognathism-incr',
    'esc': 'LR:eyes/eye-scale-incr', 'esc-': 'LR:eyes/eye-scale-decr', 'eepi': 'LR:eyes/eye-epicanthus-in', 'efold': 'LR:eyes/eye-eyefold-down', 'eup': 'LR:eyes/eye-corner1-up', 'edown': 'LR:eyes/eye-corner1-down',
    'ebag': 'LR:eyes/eye-bag-incr', 'eh2': 'LR:eyes/eye-height2-incr', 'eh2-': 'LR:eyes/eye-height2-decr', 'ein': 'LR:eyes/eye-trans-in', 'eout': 'LR:eyes/eye-trans-out',
    'bfwd': 'eyebrows/eyebrows-trans-forward', 'bdown': 'eyebrows/eyebrows-trans-down', 'bup': 'eyebrows/eyebrows-trans-up', 'bangd': 'eyebrows/eyebrows-angle-down', 'bangu': 'eyebrows/eyebrows-angle-up',
    'mw': 'mouth/mouth-scale-horiz-incr', 'mw-': 'mouth/mouth-scale-horiz-decr', 'lipu': 'mouth/mouth-upperlip-volume-incr', 'lipl': 'mouth/mouth-lowerlip-volume-incr', 'lipu-': 'mouth/mouth-upperlip-volume-decr', 'lipl-': 'mouth/mouth-lowerlip-volume-decr',
    'fhh': 'forehead/forehead-scale-vert-incr', 'fhh-': 'forehead/forehead-scale-vert-decr', 'ftemp-': 'forehead/forehead-temple-decr', 'ftemp': 'forehead/forehead-temple-incr', 'fback': 'forehead/forehead-trans-backward', 'ffwd': 'forehead/forehead-trans-forward',
    'ndbl': 'neck/neck-double-incr', 'nkw': 'neck/neck-scale-horiz-incr', 'nkw-': 'neck/neck-scale-horiz-decr', 'earw': 'LR:ears/ear-wing-incr', 'ears-': 'LR:ears/ear-scale-decr',
}
IDPOOL = ['hump', 'nlong', 'nshort', 'ndown', 'nup', 'nwide', 'nnarrow', 'nvol', 'ntipw', 'hround', 'hsquare', 'hoval', 'hrect', 'hinv', 'hdiam', 'hwide', 'hnarrow', 'hlong', 'cbone', 'cvol', 'cvol-', 'chprom', 'chw', 'chw-', 'jaw', 'chcleft',
          'chtri', 'chh', 'esc', 'esc-', 'eup', 'edown', 'eh2', 'eh2-', 'ein', 'eout', 'bfwd', 'bdown', 'bangd', 'bangu', 'mw', 'mw-', 'lipu', 'lipl', 'lipl-', 'fhh', 'fhh-', 'earw', 'prog']
ASYM = ['asym-brown-1-l', 'asym-brown-2-r', 'asym-cheek-1-l', 'asym-cheek-2-r', 'asym-eye-1-l', 'asym-eye-3-r', 'asym-eye-5-l', 'asym-eye-7-r', 'asym-jaw-1-l', 'asym-jaw-2-r', 'asym-jaw-3-l', 'asym-mouth-1-l', 'asym-mouth-2-r', 'asym-nose-1-l', 'asym-nose-2-r', 'asym-nose-3-l', 'asym-nose-4-r']

BLACK, DBROWN, BROWN, LBROWN, RED, FAIR = '0e0b0a', '1c130e', '3a2616', '6b4526', '3c2014', '9a7444'
CAU = {'caucasian': 1}
# name, ethnic mix, morphs, skins, eyes, hair colours, beard density
FACES = {
    'az': [
        ('arab-like', {'caucasian': .85, 'african': .15}, dict(hump=.8, ndepth=.5, ndown=.4, cbone=.5, **{'cvol-': .5}, hnarrow=.3, bfwd=.6, lipl=.3), ['966e54', 'a87a5c'], ['brown'], [BLACK], 1.),
        ('lighter', CAU, dict(nshort=.2, nnarrow=.3, chprom=.4, jaw=.2, cbone=.35, hoval=.4, esc=.2), ['dcb096', 'd4a88c'], ['green', 'grey', 'brownlight'], [LBROWN, BROWN, RED], .9),
        ('steppe', {'asian': .6, 'caucasian': .4}, dict(eepi=.4, cbone=.8, hsquare=.35, hwide=.3, hump=.2, nflat=.3), ['bd8f6c', 'b08458'], ['brown'], [BLACK], .3),
        ('persian', CAU, dict(nlong=.35, hump=.45, **{'nbase-': .4, 'cvol-': .3}, hlong=.35, hoval=.6, esc=.45, eh2=.3), ['c89d7f', 'c09272'], ['brown'], [BLACK, DBROWN], 1.),
        ('oghuz', {'caucasian': .85, 'asian': .15}, dict(hsquare=.5, chw=.5, nvol=.5, nwide=.35, ebag=.3, hwide=.3), ['c69377', 'ba8868'], ['brown', 'brownlight'], [DBROWN, BLACK], 1.),
        ('talysh', CAU, dict(hround=.3, hoval=.3, nlong=.3, hump=.3, esc=.3, lipl=.3, fhh=.3), ['c8a080', 'b88a68'], ['brownlight', 'green', 'brown'], [DBROWN, BROWN], 1.),
    ],
    'ir': [
        ('fars', CAU, dict(hlong=.5, hoval=.5, nlong=.5, hump=.6, esc=.5, lipl=.4, eh2=.2), ['c89d7f', 'c09474'], ['brown'], [BLACK], 1.),
        ('lur', CAU, dict(hsquare=.45, hwide=.2, nvol=.4, chw=.4, cbone=.4, bdown=.3), ['b88a68', 'c0906c'], ['brown', 'brownlight'], [BLACK], 1.),
        ('gilak', CAU, dict(hround=.45, cvol=.4, nshort=.2, nup=.2, lipu=.3), ['d8b094', 'd0a688'], ['brownlight', 'green'], [DBROWN, BROWN], .9),
        ('turkoman', {'caucasian': .75, 'asian': .25}, dict(cbone=.6, hlong=.3, eepi=.15, hump=.3, **{'cvol-': .4}, hnarrow=.2), ['c09068', 'b88860'], ['brown'], [BLACK], .45),
        ('khorasani', CAU, dict(hump=1., ndown=.5, hrect=.4, **{'cvol-': .5}, chprom=.3, bfwd=.5), ['a87a5c', 'b08060'], ['brown'], [BLACK], 1.),
    ],
    'ku': [
        ('zagros', CAU, dict(hrect=.4, hump=.7, ndepth=.5, chprom=.5, cbone=.5, bfwd=.7, bdown=.3), ['b88a68', 'b08060'], ['brown'], [BLACK], 1.),
        ('broad', CAU, dict(hround=.3, hwide=.3, nvol=.5, cvol=.3, mw=.3), ['c69377'], ['brownlight', 'green'], [DBROWN], 1.),
        ('long', CAU, dict(hlong=.4, htri=.3, hump=.5, nlong=.4, **{'cvol-': .5}), ['a87a5c', 'b48664'], ['brown'], [BLACK], 1.),
        ('fair', CAU, dict(hsquare=.3, chw=.3, nnarrow=.2, eh2=.2, chcleft=.4), ['d2a688'], ['green', 'blue', 'grey'], [BROWN, LBROWN], .9),
    ],
    'ge': [
        ('kartli', CAU, dict(hoval=.4, nlong=.5, hump=.5, ngreek=.3, esc=.4, bfwd=.3), ['d2a688', 'caa07e'], ['brown', 'brownlight'], [BLACK, DBROWN], 1.),
        ('kakheti', CAU, dict(hsquare=.4, chw=.4, jaw=.3, nvol=.3, cbone=.3, hwide=.15), ['c89a78', 'd0a280'], ['brown', 'brownlight'], [DBROWN, BLACK], 1.),
        ('imereti', CAU, dict(hinv=.4, chtri=.3, nnarrow=.4, nlong=.3, eup=.2, fhh=.2), ['dcb49a', 'd8ae92'], ['green', 'grey', 'brownlight'], [BROWN, DBROWN], .9),
        ('mingrelian', CAU, dict(hlong=.3, hump=.8, ndown=.4, **{'cvol-': .4}, eh2=.3), ['c89a78', 'c4987a'], ['brown'], [BLACK], 1.),
        ('abkhaz', CAU, dict(hrect=.3, cbone=.6, hump=.3, chprom=.5, hnarrow=.2), ['c8a080'], ['grey', 'brownlight'], [DBROWN, BROWN], .9),
    ],
    'dg': [
        ('avar', CAU, dict(hrect=.5, hump=1., ndepth=.6, ndown=.5, cbone=.8, **{'cvol-': .55}, chprom=.5, bfwd=.8, hnarrow=.3), ['a87a5c', 'b08060'], ['brown', 'brownlight'], [BLACK, DBROWN], 1.),
        ('lak', CAU, dict(hround=.2, hwide=.3, hump=.5, nvol=.4, chw=.4, bdown=.4), ['b88a68', 'c0906c'], ['brown', 'brownlight'], [DBROWN, BROWN, RED], 1.),
        ('kumyk', {'caucasian': .8, 'asian': .2}, dict(cbone=.6, hsquare=.3, hump=.3, hwide=.2), ['c09068', 'b88a62'], ['brown'], [BLACK], .8),
        ('dargin', CAU, dict(hlong=.4, hinv=.3, hump=.7, nnarrow=.3, chtri=.3, **{'eh2-': .2}), ['b08060', 'b88a68'], ['brown'], [BLACK, DBROWN], 1.),
        ('lezgin', CAU, dict(hoval=.3, nlong=.4, hump=.4, esc=.2, chprom=.2), ['d2a688', 'c89a78'], ['grey', 'green', 'blue'], [BROWN, RED, LBROWN], 1.),
    ],
    'nc': [
        ('adyghe', CAU, dict(hoval=.5, nnarrow=.4, nlong=.3, ngreek=.4, chprom=.3, cbone=.4), ['dcb49a', 'd4aa8e'], ['grey', 'blue', 'brownlight'], [BROWN, DBROWN], .8),
        ('kabardian', CAU, dict(hrect=.4, jaw=.4, chw=.3, hump=.4, bfwd=.5), ['d2a688', 'c89e80'], ['brown', 'brownlight'], [DBROWN, BLACK], .9),
        ('aquiline', CAU, dict(hlong=.4, hump=.9, ndown=.3, **{'cvol-': .5}, hnarrow=.3), ['c8a080'], ['brownlight', 'grey'], [DBROWN, BLACK], .9),
        ('vainakh', CAU, dict(hrect=.3, hlong=.3, hump=.6, ndepth=.5, cbone=.5, chprom=.6), ['d2a688', 'd8ae92'], ['green', 'grey'], [BROWN, RED, LBROWN], 1.),
        ('vainakh-broad', CAU, dict(hsquare=.5, hwide=.2, nvol=.3, chw=.5, bdown=.5), ['c89a78'], ['brown', 'brownlight'], [DBROWN, BLACK], 1.),
    ],
    'st': [
        ('nogai', {'asian': .65, 'caucasian': .35}, dict(cbone=.8, hwide=.4, hsquare=.3, eepi=.4, nflat=.2), ['b88a62', 'b08458'], ['brown'], [BLACK], .22),
        ('nogai-lean', {'asian': .55, 'caucasian': .45}, dict(hlong=.3, cbone=.9, **{'cvol-': .5}, eepi=.3, hump=.3), ['a87a5c', 'b08458'], ['brown'], [BLACK], .3),
        ('kalmyk-round', {'asian': 1}, dict(hround=.7, hwide=.4, cvol=.5, eepi=.7, nflat=.5, nwide=.4), ['c09068', 'c8986e'], ['brown'], [BLACK], .12),
        ('kalmyk-strong', {'asian': .9, 'caucasian': .1}, dict(hsquare=.6, chw=.5, cbone=.7, eepi=.6, efold=.4), ['b08458', 'b88a62'], ['brown'], [BLACK], .15),
        ('kalmyk-lean', {'asian': .9, 'caucasian': .1}, dict(hdiam=.5, cbone=1., **{'cvol-': .6}, eepi=.5), ['a87850', 'b08458'], ['brown'], [BLACK], .12),
    ],
    'ru': [
        ('russian-round', CAU, dict(hround=.5, nup=.4, nshort=.3, nvol=.3, cvol=.4), ['e0bca4', 'dcb49c'], ['blue', 'grey', 'lightblue'], [LBROWN, FAIR], .9),
        ('baltic', CAU, dict(hlong=.5, hrect=.3, nlong=.4, nnarrow=.4, chprom=.4, **{'lipu-': .4, 'lipl-': .3}), ['dcb49a', 'e0bca4'], ['ice', 'blue', 'grey'], [FAIR, LBROWN], .9),
        ('russian-square', CAU, dict(hsquare=.5, chw=.5, jaw=.3, nwide=.2, bdown=.3), ['d8a890', 'd4a488'], ['grey', 'bluegreen', 'brownlight'], [BROWN, LBROWN], 1.),
        ('southern', CAU, dict(hump=.6, esc=.3, hoval=.3, bfwd=.3), ['c89a78', 'd0a280'], ['brown'], [BLACK, DBROWN], 1.),
    ],
    'ot': [
        ('anatolian', CAU, dict(hoval=.3, hump=.5, nvol=.3, cvol=.3), ['c89a78', 'd0a484'], ['brown', 'brownlight'], [DBROWN, BROWN], 1.),
        ('rumelian', CAU, dict(hrect=.4, nlong=.4, chprom=.5), ['dcb49a'], ['blue', 'grey', 'green'], [BROWN, LBROWN], 1.),
        ('caucasian-born', CAU, dict(hinv=.3, nnarrow=.3, ngreek=.3, cbone=.4, esc=.2), ['d8b094'], ['brownlight', 'grey'], [DBROWN], .9),
        ('eastern', CAU, dict(hsquare=.4, hump=.8, bfwd=.6, ndepth=.3), ['b08060', 'b88a68'], ['brown'], [BLACK], 1.),
    ],
}

EXPR = {
    'firm': {'X:eyebrows-left-down': .45, 'X:eyebrows-right-down': .45, 'X:mouth-compression': .35, 'mouth/mouth-angles-down': .3},
    'sly': {'X:eyebrows-left-extern-up': .7, 'X:eye-right-slit': .25, 'X:eye-left-slit': .12, 'mouth/mouth-angles-up': .5, 'asym/asym-mouth-1-r': .6, 'X:mouth-compression': .2},
    'merry': {'mouth/mouth-angles-up': .9, 'LR:cheek/cheek-trans-up': .5, 'mouth/mouth-dimples-in': .4, 'X:mouth-corner-puller': .22, 'X:eye-left-slit': .18, 'X:eye-right-slit': .18, 'X:mouth-compression': .25},
    'tired': {'X:eye-left-closure': .14, 'X:eye-right-closure': .14, 'X:eyebrows-left-inner-up': .5, 'X:eyebrows-right-inner-up': .5, 'mouth/mouth-angles-down': .55, 'LR:eyes/eye-bag-incr': .5, 'X:mouth-compression': .15},
    'proud': {'X:eyebrows-left-extern-up': .35, 'X:eyebrows-right-extern-up': .35, 'X:eye-left-closure': .07, 'X:eye-right-closure': .07, 'mouth/mouth-angles-down': .25, 'X:mouth-compression': .3},
    'pious': {'X:eyebrows-left-inner-up': .6, 'X:eyebrows-right-inner-up': .6, 'X:eye-left-closure': .08, 'X:eye-right-closure': .08, 'X:mouth-compression': .2},
    'fierce': {'X:eyebrows-left-down': .9, 'X:eyebrows-right-down': .9, 'X:nose-left-elevation': .35, 'X:nose-right-elevation': .35, 'X:mouth-compression': .5, 'mouth/mouth-angles-down': .4},
}
MANIFEST_EXPR = {'fierce': 'firm'}   # the game knows six expressions


def macro(eth, age, weight=.5, muscle=.5):
    """MakeHuman macro targets. age 0 (25 y) .. 1 (90 y); weight, muscle 0..1."""
    P = {}
    for e, w in eth.items():
        P[f'macrodetails/{e}-male-young'] = w * (1 - age); P[f'macrodetails/{e}-male-old'] = w * age
    tri = lambda v: {'min': max(0, 1 - v * 2), 'average': 1 - abs(v - .5) * 2, 'max': max(0, v * 2 - 1)}
    for an, aw in (('young', 1 - age), ('old', age)):
        for mn, mw in tri(muscle).items():
            for wn, ww in tri(weight).items():
                if aw * mw * ww: P[f'macrodetails/universal-male-{an}-{mn}muscle-{wn}weight'] = aw * mw * ww
    return P


def rng_of(key):
    return np.random.default_rng(int(hashlib.md5(key.encode()).hexdigest()[:8], 16))


def mix(a, b, t):
    """Blend two 'rrggbb' colours."""
    A = [int(a[i:i + 2], 16) for i in (0, 2, 4)]; Bc = [int(b[i:i + 2], 16) for i in (0, 2, 4)]; return '%02x%02x%02x' % tuple(int(round(x * (1 - t) + y * t)) for x, y in zip(A, Bc))


DARKS = ['5b1f24', '7a2028', '1f3f3a', '243a4d', '38402a', '5a3820', '4a1a34', '2f4a35', '2a4468', '3c2c4c', '4c3a1e', '1c1917', '50301c', '2c3a3c']
RICH = ['8a6a30', '7a2028', '2f5a4a', '2a4a78', '8a4a50', '6a4a8a', 'b07a28', '94442a', '3c6a3a', 'd8cdb5', '5a7a8a']
FURS = ['2a1c14', '3a2a1e', '5a3a22', '7a4a24', '1a1512', 'c9b594', '8a8078']
BROC = [('96702c', '60201e', '1e4854'), ('5c0a16', 'cd963c', 'f0d796'), ('1e3a5a', 'c9a24a', 'e8d8a0'), ('2a4a34', 'c9a24a', '7a1c24'), ('6a2a4a', 'd8b050', '2a4a5a'), ('c8b890', '7a2028', '2a4a34')]
TINTS = [(74, 58, 42), (52, 62, 52), (58, 66, 70), (84, 52, 36), (60, 62, 60), (70, 54, 40), (48, 56, 66), (78, 62, 44), (66, 46, 44), (56, 60, 48), (40, 52, 58), (88, 70, 46), (62, 50, 62), (44, 60, 56), (92, 60, 50), (70, 72, 60)]


def costume(people, role, r, years, ruler=False, accent=None):
    """Hat and dress for a role within a people. r: numpy Generator."""
    ch = lambda L: L[int(r.integers(len(L)))]; u = r.uniform
    dark = ch(DARKS); rich = accent or ch(RICH); fur = ch(FURS)
    jq = dict(z=u(.4, .6), gem=ch(['8a1220', '1d5a3a', '1d3a7a']), plume=ch(['e8e2d2', '1a1512', 'e8e2d2'])) if ruler else None
    D = dict(k='kaftan', coat=dark, robe=rich, trim='b98c3e' if ruler or role in ('courtier', 'heir', 'merchant') else '7d5c2c', shirt=ch(['d8ccb2', 'e4dcc8', 'c8bca0']), v=u(.22, .34), vz=u(5.3, 5.8))
    if ruler or role in ('courtier', 'heir') or (role == 'merchant' and r.random() < .5):
        if r.random() < .6: D['brocade'] = ch(BROC)
        if r.random() < .7: D['fur'] = fur
    papaq = lambda lo=.8, hi=1.5: dict(k='papaq', h=u(lo, hi), c=ch(['17120f', '1a1512', '2a1c14', '3b2415', '17120f']), fl=u(.02, .16), taper=ch([0, 0, .12, .25]), z=u(.4, .48))
    turban = lambda c=None, **k: dict(k='turban', c=c or ch(['e4dcc8', 'd8ccb2', 'cfc3a6']), top=ch(['6d1f1f', '2a4a34', '1c1917', '24364a']), **{'t': int(r.integers(7, 11)), 'bulk': u(.85, 1.25), **k})
    kulah = lambda: dict(k='kulah', c=ch(['7a2b2e', 'b89a5a', '2f4a45', 'd8ccb2', '4a2a5a', '8a5a2a']), top=ch(['161210', '5a1a1e', '1e2a3a']), t=int(r.integers(4, 7)), h=u(.75, 1.05), hh=u(.5, .75), bulk=u(.7, 1.1))
    skull = lambda: dict(k='skull', top=ch(['5a1a1e', '1e3a2a', '1c1917', '2a3a5a', '6a4a1e']), band=ch(['b98c3e', None, 'b98c3e']), h=u(.9, 1.1), z=.45)
    shaggy = lambda: dict(k='shaggy', c=ch(['c9c2b2', '2a221c', '4a3a2a', '8a8074', '1c1815']), h=u(.85, 1.15), z=u(.56, .66), shag=u(.8, 1.2), fl=u(0, .05))
    helmet = lambda: dict(k='helmet', c=ch(['8a8a86', '7a7468']), z=.42)
    furcap = lambda h=.6: dict(k='furhat', c=ch(FURS[:5]), top=ch(['7a1c24', '1e3a5a', '2a4a34', '1c1917', '5a2a5a', 'b89a5a']), h=h * u(.85, 1.15), z=u(.44, .5))
    H = None
    if people in ('az', 'ir', 'ku', 'ot') and role == 'mullah':
        H = {**turban(c=ch(['e8e2d4', 'e8e2d4', '2a5a3a', '1c1917'])), 'top': 'e0d8c8'}; D.update(k='kaftan', coat=ch(['2a2622', '3a3028', '26302c', '4a4034']), robe=ch(['d8cdb5', '8a8068', '5a5a50']), fur=None, brocade=None, trim=0, edge=0, v=.2)
    elif people == 'az':
        H = {'ruler': lambda: ch([papaq(1.1, 1.6), papaq(1.1, 1.6), kulah()]), 'heir': lambda: papaq(.9, 1.3), 'general': lambda: ch([papaq(.9, 1.4), helmet(), papaq(.9, 1.3)]), 'scribe': lambda: ch([skull(), kulah(), turban(bulk=.7)]),
             'merchant': lambda: ch([papaq(.6, .9), skull(), turban(bulk=.8)]), 'agent': lambda: papaq(.6, 1.), 'poet': lambda: ch([kulah(), skull(), papaq(.7, 1.)]), 'chief': lambda: ch([shaggy(), papaq(.8, 1.2)]), 'courtier': lambda: ch([kulah(), papaq(1., 1.4), turban()])}[role]()
        if role == 'chief' and r.random() < .5: D = dict(k='burka', coat=ch(['1d1a18', '3a3028', '4a4238']), robe=dark, shirt=D['shirt'])
        if role == 'general' and r.random() < .45: D.update(k='mail', robe=rich)
    elif people == 'ir':
        H = {'ruler': lambda: ch([kulah(), turban(bulk=1.3)]), 'general': lambda: ch([helmet(), kulah(), papaq(1., 1.4)]), 'scribe': lambda: ch([skull(), turban(bulk=.7)]), 'merchant': lambda: ch([turban(bulk=.9), skull()]), 'agent': lambda: ch([skull(), papaq(.6, .9)]),
             'poet': lambda: ch([kulah(), skull()]), 'chief': lambda: ch([papaq(.8, 1.2), kulah()])}.get(role, kulah)()
        if role == 'general' and r.random() < .5: D.update(k='mail', robe=rich)
    elif people == 'ku':
        kt = lambda: dict(k='turban', c=ch(['7a2028', '2a3a5a', 'c8b890', '4a2a4a', '8a5a2a', '1c1917']), top=ch(['1c1917', '6d1f1f']), t=int(r.integers(9, 12)), bulk=u(1.3, 1.6), hh=1.1)
        H = {'scribe': lambda: ch([skull(), kt()]), 'agent': lambda: ch([skull(), kt()])}.get(role, kt)()
        if role in ('general', 'chief') and r.random() < .4: D.update(k='mail', robe=rich)
    elif people == 'ge':
        H = {'ruler': lambda: dict(k='crown', top=ch(['6a1420', '2a1c4a']), z=.44), 'general': lambda: ch([helmet(), furcap(.6), dict(k='none')]), 'scribe': lambda: ch([skull(), dict(k='none')]),
             'mullah': lambda: dict(k='kavuk', top='141210', c='141210', t=0, h=.62, z=.46), 'merchant': lambda: ch([furcap(.5), skull()]), 'chief': lambda: ch([furcap(.7), papaq(.6, .9)])}.get(role, lambda: ch([dict(k='none'), furcap(.6), dict(k='none')]))()
        D.update(v=u(.16, .24), vz=u(5.7, 6.0), robe=ch(['20303c', 'd8cdb5', '7a2028', '2a4a34', '1c1917']), coat=accent or ch(['6a1a22', '2a4a34', '243a4d', '4a1a34', '1c1917', '5a3820']), gazyr=ch([None, 'c8c8c0', 'b98c3e']))
        if role == 'mullah': D = dict(k='kaftan', coat='161412', robe='22201e', shirt='161412', trim=0, edge=0, v=.14, vz=6.0)
        if role == 'general' and r.random() < .4: D.update(k='mail')
    elif people == 'dg':
        H = {'general': lambda: ch([helmet(), shaggy(), papaq(.8, 1.1)]), 'scribe': lambda: ch([skull(), papaq(.6, .9)]), 'merchant': lambda: ch([papaq(.6, .9), skull()]), 'poet': lambda: ch([skull(), papaq(.6, .9)])}.get(role, lambda: ch([shaggy(), shaggy(), papaq(.8, 1.1)]))()
        D.update(v=u(.14, .22), vz=u(5.6, 5.95), robe=ch(['2a2622', '3a3a44', '4a3a5a', '5a2a22', 'd0c8b0']), coat=ch(['1c1917', '3a3028', '8a8070', '2a3038', 'c0b8a0', '4a2a22']), trim='8a8a86', gazyr=ch(['c8c8c0', None, '8a8a86']), fur=None, brocade=D.get('brocade') if ruler else None)
        if role in ('chief', 'ruler', 'general') and r.random() < .4: D = dict(k='burka', coat=ch(['1d1a18', '2a2420', '3a3430']), robe=ch(['2c2824', '4a2a22', '3a3a44']), shirt=D['shirt'])
        elif role == 'general' and r.random() < .5: D.update(k='mail')
    elif people == 'nc':
        H = {'general': lambda: ch([helmet(), furcap(.45), shaggy()]), 'scribe': skull}.get(role, lambda: ch([furcap(.45), furcap(.5), shaggy(), papaq(.6, .85)]))()
        D.update(v=u(.14, .2), vz=u(5.7, 6.0), robe=ch(['1c1917', '5a1a1e', 'd0c8b0', '2a3038']), coat=ch(['8a8478', 'c8c0a8', '1c1917', '3a3430', '4a3a2a', '2a3038']), trim='c8c8c0', gazyr=ch(['c8c8c0', 'c8c8c0', '1c1917']), fur=None, brocade=None)
        if role in ('chief', 'general') and r.random() < .35: D = dict(k='burka', coat=ch(['1d1a18', '2a2420']), robe='2c2824', shirt=D['shirt'])
        elif role == 'general' and r.random() < .5: D.update(k='mail')
    elif people == 'st':
        kal = lambda: dict(k='kalmyk', c=ch(['2a1c14', '1a1512', '5a3a22']), top=ch(['b3202a', 'c8a030', 'b3202a']), h=u(.9, 1.2), z=.46)
        nog = lambda: dict(k='furhat', c=ch(['7a4a24', '5a3a22', '8a8078', '2a1c14']), top=ch(['7d1c22', '2a4a45', '8a6a30', '3a3a44']), h=u(1.1, 1.5), z=.44)
        H = ch([kal(), nog()]) if role != 'mullah' else dict(k='kalmyk', c='8a2a1a', top='d8a830', h=1.3, z=.46)
        D.update(lap=u(.18, .3), v=.1, vz=u(5.6, 5.9), robe=ch(['c8a030', '2f4a45', '7a2028', '2a3a5a', '8a6a30', '5a3820']), coat=ch(['5a3820', '2a2622', '3a3a44', '4a2a22']), fur=ch(FURS) if r.random() < .6 else None, brocade=None)
        if role == 'mullah': D.update(robe='b3401a', coat='c8a030', fur=None)
    elif people == 'ru':
        H = ch([dict(k='tricorne', c='141210', z=.52, lace=ch(['c9a24a', 'd8d8d0'])), dict(k='none'), dict(k='none')]) if role != 'mullah' else dict(k='kavuk', top='141210', c='141210', t=0, h=.62, z=.46)
        D = dict(k='kaftan', coat=ch(['1e3a2a', '1e3a2a', '24364a', '5a1a1e']), robe=ch(['7a1a1e', 'd8d0b8', '7a1a1e']), shirt='e8e4d8', v=.16, vz=5.9, trim='c9a24a', open=.42, openk=.12, buttons='c9a24a', robe_top=6.7, shirt_top=6.86)
        if role in ('ruler', 'general'): D.update(sash=ch(['2a4a8a', '8a1a1e']), star='2a4a8a')
        if role == 'mullah': D = dict(k='kaftan', coat='161412', robe='22201e', shirt='161412', trim=0, edge=0, v=.14, vz=6.0)
        if role in ('merchant', 'agent', 'scribe', 'poet'): D.update(coat=ch(['3a2a22', '2a2a30', '4a3a2a']), robe=ch(['5a4a3a', '8a7a5a']), buttons=None, sash=None, star=None)
    elif people == 'ot':
        H = {'ruler': lambda: dict(k='kavuk', c='e8e2d4', top='7a1c24', t=8, h=u(.9, 1.1), bulk=1.5, hh=1.), 'general': lambda: ch([turban(bulk=1.3), dict(k='kavuk', c='e8e2d4', top='7a1c24', t=7, h=.85, bulk=1.4, hh=.9)]), 'scribe': lambda: ch([skull(), turban(bulk=.8)]),
             'agent': lambda: ch([skull(), turban(bulk=.8)])}.get(role, lambda: turban(bulk=u(1., 1.4)))()
        D.update(fur=ch(['2a1c14', '3a2a1e']) if role in ('ruler', 'general', 'courtier') else D.get('fur'))
    if jq and H.get('k') in ('papaq', 'kulah', 'turban', 'furhat', 'kavuk', 'kalmyk'): H['jiqqa'] = jq
    return H, D


def beard(people, role, years, r, dens):
    """Hair on the face by custom of the people, the role and the age."""
    ch = lambda L: L[int(r.integers(len(L)))]; u = r.uniform; y = years
    full = lambda a=.3, b=.7: dict(len=u(a, b), side=u(.12, .22), mo=u(.24, .32), curl=u(.014, .026), cheek=u(-.03, .05))
    trim = lambda: dict(len=u(.14, .26), side=u(.07, .12), mo=u(.2, .28), curl=.012, cheek=u(-.04, .02))
    long_ = lambda: dict(len=u(.8, 1.25), side=u(.18, .26), mo=u(.28, .34), curl=u(.016, .026), cheek=u(-.02, .05))
    mous = lambda big=1.: dict(len=0, side=0, mo=u(.26, .4) * big, moup=ch([0, 0, .3, .6]), mothick=u(.8, 1.2), stubble=u(.3, .6))
    chin = lambda: dict(kind='chin', len=u(.3, .6), side=.05, mo=u(.22, .3), stubble=.3, curl=.01)
    bare = lambda: dict(len=0, side=0, mo=0, stubble=u(.15, .4))
    if role == 'mullah' and people != 'st': H = long_() if y >= 45 else full(.5, .9)
    elif people == 'ru': H = bare() if y < 60 or r.random() < .8 else mous(.8)
    elif people == 'st': H = ch([chin(), mous(.8), chin(), bare()]) if y > 25 and role != 'mullah' else ch([bare(), mous(.6)])
    elif y <= 24: H = ch([mous(.6), mous(.7), trim(), bare()])
    elif people == 'ge': H = ch([mous(1.15), mous(1.2), trim(), full(.3, .5)]) if y < 55 else ch([full(), mous(1.2), long_()])
    elif people == 'nc': H = ch([mous(), trim(), trim(), chin(), full(.25, .45)])
    elif people == 'dg': H = ch([full(), full(.4, .8), trim(), long_()]) if y >= 40 else ch([trim(), full(.25, .5), mous()])
    elif people == 'ot': H = ch([full(.4, .8), full(), mous(1.2)]) if role != 'agent' else mous()
    else: H = ch([full(), full(.4, .85), trim(), long_(), mous()]) if y >= 40 else ch([trim(), full(.25, .5), trim(), mous()])
    H['dens'] = dens * u(.9, 1.1) if dens >= .6 else dens
    if dens < .5:   # sparse steppe beards
        H['mothick'] = .5; H['mow'] = .33
    return H


def spec(pid, people, face, years, role='courtier', expr='firm', weight=None, muscle=None, ruler=False, accent=None, base=None, vary=.25, turn=None, idn=4, idw=(.25, .6), **ov):
    """Full build dict for one man. base: another spec's '_m' morphs (father) to resemble; ov: overrides, merged one level deep."""
    r = rng_of(pid); ch = lambda L: L[int(r.integers(len(L)))]; u = r.uniform
    name, eth, fm, skins, eyes_, hairs_, dens = FACES[people][face - 1]
    if base is not None:   # a son: the father's features, each moved by up to +-vary, plus two of his own
        m = {k: v * u(1 - vary, 1 + vary) for k, v in base.items()}
        for k in r.choice(IDPOOL, 2, replace=False): m[k] = m.get(k, 0) + u(.2, .45)
    else:
        m = {k: v * u(.85, 1.2) for k, v in fm.items()}
        for k in r.choice(IDPOOL, idn, replace=False):
            if (k[:-1] if k.endswith('-') else k + '-') not in m: m[k] = m.get(k, 0) + u(*idw)
    weight = float(np.clip(r.normal(.5, .2), .08, .95)) if weight is None else weight; muscle = u(.35, .7) if muscle is None else muscle
    a = float(np.clip((years - 22) / 50, 0, 1)); va = float(np.clip((years - 16) / 54, .03, 1.)); P = macro(eth, a, weight, muscle)
    if years < 16:   # a boy: half-way to the MakeHuman child, rounder and softer
        kid = .55; P = {k: v * (1 - kid) for k, v in P.items()}
        for e, w in eth.items(): P[f'macrodetails/{e}-male-child'] = w * kid
        P['macrodetails/universal-male-child-averagemuscle-averageweight'] = kid
        m = {k: v * .5 for k, v in m.items()}; m.update(hround=m.get('hround', 0) + .35, cvol=m.get('cvol', 0) + .4, nshort=.3, nup=.25, esc=m.get('esc', 0) + .3, **{'chprom-': .3, 'jaw-': .3, 'nvol-': .3})
    extra = {}
    if years >= 42: extra['ebag'] = .3 + (years - 42) / 45; extra['efold'] = min(.5, (years - 42) / 50); extra['hold'] = min(.8, (years - 40) / 35)
    if years >= 48 and weight <= .7: extra['cvol-'] = min(.6, (years - 44) / 40)
    if weight > .7: extra.update(hfat=(weight - .7) * 2.2, ndbl=(weight - .7) * 2.4, cvol=(weight - .7) * 1.6)
    if weight < .3: extra.update({'cvol-': (.3 - weight) * 2, 'hthin': (.3 - weight) * 2})
    for k, v in {**m, **{k: m.get(k, 0) + v for k, v in extra.items()}}.items(): P[ALIAS[k]] = P.get(ALIAS[k], 0) + min(v, 1.3)
    for k, v in EXPR[expr].items(): P[k] = P.get(k, 0) + v * u(.85, 1.1)
    for k in r.choice(ASYM, 3, replace=False): P['asym/' + k] = u(.3, .7)
    hc = ch(hairs_); grey = float(np.clip((years - 38) / 30 + r.normal(0, .1), 0, 1)) if years > 36 else 0.
    H = beard(people, role, years, r, dens); H.update(c=hc, grey=grey, var=u(.25, .4), head='temples')
    if hc in (RED, LBROWN, FAIR, BROWN): H['b'] = mix(hc, '1a120e', .5)
    if people == 'ge' or people == 'ru': H.update(head=ch(['mid', 'mid', 'short']), hcurl=u(.025, .05), recede=max(0, (years - 40) / 250))
    if people == 'ru':
        H['b'] = mix(hc, '2a1c14', .8)
        if role in ('ruler', 'general', 'courtier', 'heir', 'chief'): H.update(head='mid', wig=True, hc=ch(['d8d4c8', 'cfcabc', 'c4beb0']), hgrey=0, hcurl=.012, recede=-.18, hdens=2.2, hlen=(.5, .85))
        elif role == 'mullah': H.update(head='long', hcurl=.03)
    if people in ('nc',) and r.random() < .3: H['head'] = 'short'
    bt = u(.9, 1.5) * (1.15 if people in ('ir', 'az', 'ku', 'ge') else 1.) * (.75 if dens < .5 else 1.)
    bx = {'firm': dict(tilt=.035, z=-.012, lift=.035), 'fierce': dict(tilt=.065, z=-.028, lift=.045), 'proud': dict(tilt=.01, z=.012, lift=.05, arch=.02), 'sly': dict(tilt=.02, z=-.005, lift=.04, asym=.028),
          'merry': dict(tilt=.0, z=.008, lift=.035, arch=.015), 'tired': dict(tilt=-.02, z=.0, lift=.0), 'pious': dict(tilt=-.03, z=.01, lift=.005)}[expr]
    brow = dict(thick=bt, arch=u(.03, .07) + bx.get('arch', 0), tilt=u(.0, .025) + bx['tilt'], z=u(.15, .17) + bx['z'], lift=bx['lift'] + u(-.008, .008), x0=u(.05, .11) if people in ('ir', 'az', 'ku') else u(.08, .12), asym=r.normal(0, .006) + bx.get('asym', 0))
    Hh, D = costume(people, 'heir' if role == 'child' else role, r, years, ruler, accent); tb = u(.7, 1.35)
    if role == 'child':
        H.update(len=0, side=0, mo=0, stubble=0, kind='full'); brow['thick'] = .8
        Hh = {'az': dict(k='skull', top=ch(['5a1a1e', '1e3a2a', '2a3a5a']), band='b98c3e', h=1., z=.46), 'ir': dict(k='skull', top=ch(['6a4a1e', '5a1a1e']), band='b98c3e', h=1.05, z=.46), 'ge': dict(k='none'),
              'dg': dict(k='papaq', h=.6, c=ch(['2a1c14', '8a8078']), fl=.1, z=.5), 'st': dict(k='furhat', c='5a3a22', top=ch(['7d1c22', '2a4a45']), h=.7, z=.46)}.get(people, dict(k='skull', top='5a1a1e', h=1., z=.46))
        if Hh['k'] == 'none': H.update(head='short', hcurl=.03)
        D.update(fur=None, brocade=None, gazyr=None)

    if Hh.get('k') == 'none' and H['head'] == 'temples': H['head'] = 'short'
    sg = turn or ch([-1, 1]); rel = u(7, 20) * sg; yaw = u(-16, 16) + 4 * sg; pose = dict(yaw=yaw, cam=yaw - rel, pitch={'proud': 6, 'pious': -5, 'tired': -4, 'fierce': -3, 'firm': 1}.get(expr, 0) + u(-2, 2), roll=u(-3, 3), el=u(-2, 3))
    if expr == 'pious': gaze = (0, 0, -u(1.5, 3.))
    elif expr == 'sly': gaze = (u(2, 3.5) * np.sign(rel), 0, 0)
    else: gaze = (0, 0, 0)
    light = dict(side=int(np.sign(rel)) if r.random() < .7 else -int(np.sign(rel)), ka=u(30, 46), kel=u(24, 36), fill=u(.13, .24), rim=u(.25, .5))
    C = dict(id=pid, people=people, face=face, years=years, role=role, expr=expr, _m=m, P=P, age=va, texage=float(np.clip((years - 14) / 55, 0, 1)), fam='asi' if eth.get('asian', 0) > .5 else 'cau', skin=ch(skins), eye=ch(eyes_),
             hair=H, brow=brow, hat=Hh, dress=D, pose=pose, gaze=gaze, light=light, tint=tuple(int(c * tb) for c in ch(TINTS)), wr=1.25 if years >= 45 else 1., naso=1 + max(0, years - 40) / 12, skinsat=.74, flush=u(.7, 1.2) * (1.3 if weight > .7 else 1.))
    if 'scar' in ov and ov['scar'] is True: ov['scar'] = dict(side=ch([-1, 1]))
    if 'len' in ov.get('hair', {}): C['hair'] = {k: C['hair'][k] for k in ('c', 'grey', 'var', 'head', 'dens', 'hcurl', 'recede', 'hc', 'hgrey', 'b', 'wig', 'hdens', 'hlen') if k in C['hair']}
    for k, v in ov.items():
        if v is None: continue
        if isinstance(v, dict) and isinstance(C.get(k), dict) and not v.get('_replace'): C[k].update(v)
        else: C[k] = {a: b for a, b in v.items() if a != '_replace'} if isinstance(v, dict) else v
    if C['dress'].get('gazyr'): C['pose']['bot'] = 2.45
    return C
