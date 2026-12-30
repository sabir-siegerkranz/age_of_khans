# One court scene per realm: the style of its court (COURT_STYLE in src/theme.js), its own ruler with the face of his
# portrait, men of his people in an arrangement of its own, a hanging in the colour of the realm, and for the ten
# campaign realms one detail that belongs to the place.
import math
import numpy as np
import cast
from people import rng_of, mix
from mh import lin

STYLE = {'kar': 'nomad', 'jav': 'nomad', 'ard': 'nomad', 'sar': 'nomad', 'qdg': 'nomad', 'shk': 'palace', 'gan': 'palace', 'qub': 'palace', 'bak': 'palace', 'der': 'palace', 'tal': 'palace', 'nax': 'palace', 'eri': 'palace',
         'mak': 'palace', 'shr': 'persian', 'tab': 'persian', 'urm': 'persian', 'khy': 'persian', 'mar': 'persian', 'zan': 'persian', 'gil': 'persian', 'znd': 'persian', 'qaj': 'nomad', 'afs': 'persian', 'ava': 'highland',
         'gaz': 'highland', 'kai': 'highland', 'sha': 'highland', 'ili': 'highland', 'jar': 'highland', 'kab': 'circassian', 'cir': 'circassian', 'che': 'circassian', 'nog': 'steppe', 'kal': 'steppe', 'adl': 'kurd',
         'geo': 'georgian', 'ime': 'georgian', 'min': 'georgian', 'abk': 'georgian'}
CAMPAIGNS = ['kar', 'qub', 'shk', 'shr', 'gan', 'geo', 'qaj', 'eri', 'tal', 'urm']
REALMS = CAMPAIGNS + [f for f in STYLE if f not in CAMPAIGNS]


# ---------------------------------------------------------------- details of the campaign realms
def _saddle(S, gx):   # Karabakh horse tack: a saddle on a trestle with a bridle hung over it
    wood = S.wood(lin('4a3020')); x, y = gx + 9.4, 2.4; lea = S.mat('leather', lin('5a2a1a'), .5); brass = S.mat('brass', lin('b88a3a'), .35, Metallic=.9)
    for dx in (-1., 1.): S.box((x + dx, y, 1.2), (.25, 1.6, 2.4), wood)
    S.box((x, y, 2.4), (2.6, .3, .3), wood); S.ball((x, y, 3.), 1., lea, (1.25, .8, .55)); S.ball((x - .9, y, 3.5), .4, lea, (.6, .8, 1.1)); S.ball((x + 1., y, 3.4), .35, lea, (.5, .9, .9))
    S.ball((x, y - .75, 2.2), .32, brass, (1, .3, 1)); S.box((x, y - .8, 2.7), (.08, .05, 1.1), lea); S.box((x - .5, y - .8, 1.6), (.06, .05, 2.), brass, rot=0); S.box((x + .5, y - .8, 1.6), (.06, .05, 2.), lea)


def _bales(S, gx):    # bales and bolts of silk
    cols = ['d8c8a0', '8a2a2a', '2a5a4a', 'c89a30', '3a4a7a', 'e0d8c8']
    from hats import clothmat
    for i, (dx, dy, z, r) in enumerate(((-11.6, -1.6, .55, 0), (-10.6, -1.2, .55, 20), (-11.2, -1.4, 1.5, 8), (-12.2, -3.2, .55, -30), (-10.8, -3.6, .45, 80))):
        o = S.cyl((gx + dx, dy, z), .52, 2.4, clothmat(S, 'silk%d' % i, lin(cols[i % len(cols)]), .35, 20, .2, .02, .8), 'x'); o.rotation_euler[2] = math.radians(r)
    S.box((gx - 9.6, -5.2, .12), (2.6, 1.5, .08), clothmat(S, 'silkc', lin('c89a30'), .3, 20, .3, .03, .9), rot=25)


def _sword(S, gx):    # a sword of honour on a cushion before the khan
    S.cushion((gx - .2, -2.4, .45), (1.9, .8, .4), '5a1420'); gold = S.mat('gold', lin('c8973a'), .25, Metallic=1.); steel = S.mat('steel', lin('a8a8a4'), .2, Metallic=1.)
    S.box((gx + .2, -2.4, .9), (2.8, .14, .05), steel, rot=4); S.box((gx - 1.45, -2.5, .92), (.7, .16, .1), gold, rot=4); S.box((gx - 1.05, -2.48, .92), (.1, .6, .1), gold, rot=4); S.ball((gx - 1.85, -2.53, .92), .12, gold)


def _helmet(S, gx):   # Afshar helmet on a stand, weapons on the wall
    import scenes
    steel = S.mat('steel', lin('8a8a86'), .28, Metallic=1.); gold = S.mat('gold', lin('c8973a'), .3, Metallic=.95); wood = S.wood(lin('4a2a1a')); x, y = gx - 8.4, 4.4
    S.cyl((x, y, 2.), .16, 4., wood); S.cyl((x, y, .15), .8, .3, wood); S.ball((x, y, 4.6), .95, steel, (1, 1, 1.1)); S.cyl((x, y, 4.15), .98, .22, gold); S.cyl((x, y, 6.), .1, 1.1, steel, r2=.02)
    for i in range(4): S.ball((x + math.cos(i * 1.57) * .9, y + math.sin(i * 1.57) * .9, 4.6), .12, gold)
    scenes.weapons(S, gx + 12.5, 11, 13, 1.8)


def _ararat():
    import scenes
    from PIL import ImageFilter

    def fn(im, d):
        w, h = im.size; a, b = np.array((120, 140, 170)), np.array((232, 200, 160))
        for y in range(h): d.line([(0, y), (w, y)], fill=tuple(int(v) for v in a + (b - a) * min(1, (y / (h * .7)) ** 1.5)))
        for cx, top, ww in ((w * .36, h * .2, w * .34), (w * .68, h * .36, w * .2)):   # the great and the little peak
            d.polygon([(cx - ww, h * .78), (cx - ww * .12, top + 10), (cx, top), (cx + ww * .14, top + 14), (cx + ww, h * .78)], fill=(118, 122, 140))
            d.polygon([(cx - ww * .3, top + (h * .78 - top) * .3), (cx - ww * .12, top + 10), (cx, top), (cx + ww * .14, top + 14), (cx + ww * .32, top + (h * .78 - top) * .32), (cx + ww * .1, top + (h * .78 - top) * .22), (cx - ww * .08, top + (h * .78 - top) * .3)], fill=(236, 232, 226))
        d.rectangle([0, h * .76, w, h], fill=(110, 112, 84)); d.rectangle([0, h * .86, w, h], fill=(86, 92, 62)); im.paste(im.filter(ImageFilter.GaussianBlur(2)))
    return scenes.tex('ararat', fn, (1024, 768))


def _forest():
    import scenes
    from PIL import ImageFilter

    def fn(im, d):
        w, h = im.size; r = np.random.default_rng(4); d.rectangle([0, 0, w, h], fill=(190, 206, 170))
        for band, col in ((.3, (120, 150, 110)), (.45, (84, 120, 80)), (.6, (56, 96, 60)), (.78, (36, 70, 44))):
            for _ in range(60):
                x, y = r.uniform(0, w), h * band + r.uniform(-20, 40); s_ = r.uniform(40, 90); d.ellipse([x - s_, y - s_, x + s_, y + s_ * 1.4], fill=tuple(int(c * r.uniform(.85, 1.15)) for c in col))
        d.rectangle([0, h * .92, w, h], fill=(30, 54, 36)); im.paste(im.filter(ImageFilter.GaussianBlur(3)))
    return scenes.tex('forest', fn, (1024, 768))


def _turkmen():
    import scenes
    return scenes.carpet('7a1418', '1a1a2a', 'd8c8a8', '2a1010', 'geo')


SPECIAL = {
    'kar': dict(men=('p_az_09', 'p_az_22', 'p_az_15', 'p_az_10'), arr=0, detail=_saddle),
    'qub': dict(men=('p_az_04', 'p_az_12', 'p_az_18', 'p_az_21'), arr=2, extra=[('r_qub_2', 3.5, 3.7, -14, 'sit', .9, .8, dict(hair=dict(len=0, side=0, mo=.1, mothick=.4, stubble=.15), age=.08, texage=.1, wr=.2))]),
    'shk': dict(men=('p_az_06', 'p_az_17', 'p_az_19', 'p_az_05'), arr=1, detail=_bales),
    'shr': dict(men=('p_az_06', 'p_az_19', 'p_az_12', 'p_az_04'), arr=1, detail=lambda S, gx: _bales(S, gx + 1.5)),
    'gan': dict(men=('p_az_01', 'p_az_11', 'p_az_24', 'p_az_16', 'p_az_23'), arr=3, detail=_sword, mirror=True),
    'geo': dict(men=('p_ge_05', 'p_ge_12', 'p_ge_03', 'p_ge_10'), arr=1, extra=[('r_geo_2', -5.2, 5.6, 14, 'stand', 0, 1., None)]),
    'qaj': dict(men=('p_ir_10', 'p_ir_01', 'p_ir_09', 'p_ir_12'), arr=4, carpet=_turkmen),
    'eri': dict(men=('p_az_03', 'p_az_13', 'p_az_08', 'p_az_02'), arr=2, view=_ararat),
    'tal': dict(men=('p_az_05', 'p_az_20', 'p_az_07', 'p_az_25'), arr=3, view=_forest, keycol=(.86, .95, .7)),
    'urm': dict(men=('p_az_14', 'p_az_23', 'p_az_01', 'p_az_11', 'p_az_16'), arr=2, detail=_helmet),
}


def config(fac):
    """(style, cfg) for scenes.build()."""
    style = STYLE[fac]; E = cast.everyone(); people = [m for c, m in E if m['id'] == 'r_' + fac][0]['people']; r = rng_of('court' + fac)
    pool = [m['id'] for c, m in E if m['id'].startswith('p_%s_' % people)]; n = int(r.integers(3, 6)) if style not in ('persian', 'georgian') else int(r.integers(4, 7))
    cfg = dict(ruler='r_' + fac, men=tuple(r.choice(pool, min(n, len(pool)), replace=False)), arr=int(r.integers(0, 5)), mirror=bool(r.random() < .35) and style not in ('nomad', 'steppe'), accent=mix(cast.FCOL[fac], '1a1210', .45))
    sp = dict(SPECIAL.get(fac, {}))
    for k in ('carpet', 'view'):
        if callable(sp.get(k)): sp[k] = sp[k]()
    cfg.update(sp); return style, cfg
