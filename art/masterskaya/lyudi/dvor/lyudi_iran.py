"""Люди двора Ирана, 1748: знание — znaniya/iran.md. Все стоят, кроме правителя. Красный колпак о четырёх углах, низ обмотан шалью. DERJ=afs: Эбрахим, около 23 лет; znd: Керим-хан; qaj: Мохаммад-Хасан.
python3 lyudi_iran.py sim khan ; python3 lyudi_iran.py show khan,ulema 1400 900 24 75 -1.4"""
import lyudi_baku as LB
from lyudi_baku import *
DERJ = os.environ.get('DERJ', 'afs')
LB.CACHE = CACHE = court.CACHE = HERE + 'cache/iran_' + ('' if DERJ == 'afs' else DERJ + '_')
def tkan_dvora():   # Зенды и Каджары: ткань двора та же, что у Афшаридов, своя только у правителя
    import shutil
    for n in ('heir', 'oruj', 'general', 'bek', 'poet', 'ulema', 'bazaar', 'scribe', 'petitioner'):
        a, z = HERE + 'cache/iran_' + n + '.npz', CACHE + n + '.npz'
        if DERJ != 'afs' and os.path.exists(a) and not os.path.exists(z): shutil.copy(a, z)
tkan_dvora()
LB.LIKE = {n: 'seki_petitioner' for n in ('heir', 'general', 'bek', 'poet', 'ulema', 'bazaar', 'scribe', 'guard1', 'guard2', 'oruj', 'petitioner')}; LB.LIKE.update(khan='seki_khan')
# ---- руки стоящих: одна на кинжале; чаша и рог у виночерпия; сложены на груди
import dvor
_src = open(dvor.__file__).read(); _i = _src.index('def pose('); _j = _src.index('    return b.fk(rot,root),rot,root', _src.index("if hands=='lap'"))
_src = _src[_i:_j] + """    if hands=='kinjal':at('L',1,cp(1.9,-.75,.35),(-.1,-.35,-1),(-.9,.1,0),.3,pole=(.9,.8,0));at('R',-1,cp(-.55,-1.85,2.15),(.9,-.25,-.25),(.1,.9,-.35),(.5,.55,.6,.65))
    if hands=='kubok':at('R',-1,cp(-1.0,-2.55,3.1),(.30,-.9,.15),(.2,.1,.95),(.18,.22,.28,.32),thumb=(0,4,6),spread=5);at('L',1,cp(1.15,-2.15,2.9),(-.55,-.7,.25),(-.5,.5,-.3),(.6,.65,.7,.75))
""" + _src[_j:].split('\n')[0] + '\n'; exec(compile(_src, 'pose_iran', 'exec'), dvor.__dict__)
for _m in (court, LB): _m.pose = dvor.pose
import garment; garment.pose = dvor.pose
pose = dvor.pose
FARS = lambda a, w='averageweight', **k: {**AGE(CA, a, w), 'nose/nose-hump-incr': .5, **k}
# ---- тадж-и надири: высокий войлочный колпак, сверху четыре угла, низ обмотан шалью; у шаха золотой венец, жемчуг и перо
_bh = P2['hat']
def hat(h, ez):
    if not h.get('sq'): return _bh(h, ez)
    _bh(dict(h, k='khan', jz=.80) if h.get('jiqqa') else h, ez); t = math.radians(-7); ct, st = math.cos(t), math.sin(t); hz = ez + h.get('z', .36); H = 2.15 * h.get('h', 1.); n, m = 96, 26; V = []
    def pt(a, r, z): x, y = (.80 + r) * math.cos(a), (.985 + r) * math.sin(a); return (x, -.52 + y * ct - z * st, hz + y * st + z * ct)
    for j in range(m + 1):
        u = j / m
        for i in range(n): a = 2 * math.pi * i / n; c = abs(math.cos(2 * a)) ** 1.5; V.append(pt(a, .05 + .05 * u - (1 - c) * .46 * max(0, u - .28) ** .8 - c * .10 * u ** 3, u * H * (.80 + .20 * c * u + .20 * (1 - u))))
    for q, dz in ((.55, .25), (.15, .5)):   # верх проваливается внутрь
        for i in range(n): x, y, z = V[m * n + i]; cx, cy_, cz = pt(0, -.80, H * .80 - dz); cy_ = -.52 - (H * .80) * st; V.append((cx + (x - cx) * q, cy_ + (y - cy_) * q, z * q + (hz + H * .80 - dz) * (1 - q)))
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m + 2) for i in range(n)] + [tuple((m + 2) * n + i for i in range(n))]; o = mobj('nadir', V, F); o.data.materials.append(PS.mat('voilok', [q * .62 for q in lin(h['top'])], .9, Sheen_Weight=.10)); smooth_mod(o, 1)
    if h.get('jiqqa'):
        G = PS.mat('venec', lin('d8a848'), .25, Metallic=1.); pm = PS.mat('zhemc', (.9, .86, .78), .2); cu = D.curves.new('ven', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .055; c = cu.splines.new('POLY'); c.points.add(95); c.use_cyclic_u = True
        for i in range(96): c.points[i].co = (*pt(2 * math.pi * i / 96, .115, .93), 1)
        cu.materials.append(G); bpy.context.scene.collection.objects.link(D.objects.new('ven', cu))
        for i in range(28): a = 2 * math.pi * i / 28; bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=.055, location=pt(a, .11, 1.05)); q = bpy.context.object; q.data.materials.append(pm); bpy.ops.object.shade_smooth()
P2['hat'] = hat
# у каждого свои взгляд, веки, нос и рот; усталых двое: старый министр и писец
LICO = {
    'khan': dict(P={'LR:eyes/eye-height2-incr': .4, 'nose/nose-scale-vert-incr': .2, 'mouth/mouth-lowerlip-volume-incr': .3, 'eyebrows/eyebrows-angle-down': .4}, eye=(.42, .6, .4), look=(3, -20, 5.2)),
    'heir': dict(P={'LR:eyes/eye-height2-incr': .5, 'nose/nose-point-up': .35, 'nose/nose-width1-decr': .4, 'mouth/mouth-upperlip-volume-incr': .3}, eye=(.42, .5, .9), look=(8, -18, 5.0), uzor=('gvozdika', 1.4, ['f2dca0', '6a3c14', '8e2a26', 'f0dca0', 'e8c878'], .15, .5)),
    'oruj': dict(P={'LR:eyes/eye-height3-incr': .3, 'nose/nose-flaring-incr': .5, 'mouth/mouth-angles-down': .2}, eye=(.5, .7, .5), look=(-7, -19, 5.4)),
    'general': dict(P={'LR:eyes/eye-scale-decr': .3, 'LR:eyes/eye-corner2-up': .5, 'nose/nose-width2-incr': .5, 'nose/nose-scale-depth-incr': .4, 'mouth/mouth-angles-down': .45, 'eyebrows/eyebrows-angle-down': .7}, eye=(.5, .9, .35), look=(5, -20, 6.9), uzor=('vetka', 1.3, ['d8ac50', '16233c'])),
    'bek': dict(P={'LR:eyes/eye-eyefold-angle-down': .5, 'nose/nose-point-down': .5, 'nose/nose-scale-vert-incr': .3, 'mouth/mouth-scale-horiz-decr': .3}, eye=(.58, .5, .5), look=(8, -19, 6.6), uzor=('vetka', 1.2, ['cfc4d4', '3c3050'])),
    'poet': dict(P={'LR:eyes/eye-scale-incr': .4, 'LR:eyes/eye-corner2-up': .3, 'nose/nose-point-width-decr': .5, 'nose/nose-hump-incr': .1, 'eyebrows/eyebrows-trans-up': .4}, eye=(.42, .5, .9), look=(9, -18, 7.6), uzor=('gvozdika', 1.3, ['f0d8a0', '5a2410', '2f5a52', 'f0dca0', 'd8b45a'], .15, .55)),
    'ulema': dict(P={'LR:eyes/eye-eyefold-concave': .5, 'LR:eyes/eye-corner2-down': .4, 'nose/nose-width2-decr': .4, 'mouth/mouth-scale-horiz-decr': .4}, eye=(.50, .4, .75), look=(-6, -20, 7.4)),
    'bazaar': dict(P={'X:eye-left-slit': .12, 'X:eye-right-slit': .18, 'nose/nose-point-up': .4, 'nose/nose-hump-incr': .1, 'mouth/mouth-angles-up': .6, 'eyebrows/eyebrows-trans-up': .5}, eye=(.48, .6, .7), look=(-7, -18, 6.7), uzor=('gvozdika', 1.35, ['e8c070', '173a36', 'c8603a', 'f0dca0', 'd8b45a'], .15, .5)),
    'scribe': dict(P={'LR:eyes/eye-eyefold-down': .4, 'LR:eyes/eye-bag-incr': .4, 'nose/nose-width1-decr': .4, 'nose/nose-scale-depth-incr': .4}, look=(-9, -18, 5.6)),
}
if DERJ == 'afs': LICO['khan'].update(uzor=('gvozdika', 1.5, ['f0d080', '0f3a26', 'b8402a', 'f0dca0', 'd8b45a'], .2, .45), galun=(3, 'e0bc62'))
elif DERJ == 'qaj': LICO['khan'].update(uzor=('gvozdika', 1.5, ['e8c878', '16264a', 'b8402a', 'f0dca0', 'c8a24e'], .15, .5))
# другие люди на тех же местах: платье, борода, шапка и черты
_T = lambda c, top, t=9, **k: dict(k='turban', c=c, top=top, t=t, **k); _N = lambda c, top='9a1e22', h=1.1, t=4: dict(k='kulah', c=c, top=top, h=h, t=t, sq=.5)
_H = lambda c, b, ln, mo=.34, **k: dict(c=c, b=b, len=ln, side=.14, mo=mo, var=.35, curl=.018, **k)
DRUGIE = {
  'znd': {'petitioner': dict(coat='6a6a4c', sash='a0522e', robe='c8b890'),   # южане: бурое, серое, охра, шерсть и шали вместо золота
    'heir': dict(P={'head/head-square': .4, 'LR:eyes/eye-corner2-up': .3, 'nose/nose-hump-incr': .6, 'nose/nose-point-up': 0}, skin='b8865f', hat=_T('a8b0a8', '6a3a2a', 7), coat='7a8a86', robe='8a3a26', sash='c8a860', uzor=('vetka', 1.2, ['dcd8c4', '3a4644'])),
    'oruj': dict(P={'head/head-oval': .6, 'nose/nose-width2-incr': .4}, hair=_H('4a3a2c', '3a2c20', .5, .4, grey=.3), hat=_N('8a7a62', '7a2a22'), coat='4a5a4a', robe='c8b48a', sash='9a4a2a'),
    'general': dict(P={'head/head-oval': .7, 'head/head-square': 0, 'nose/nose-hump-incr': .9, 'LR:cheek/cheek-bones-incr': .6}, hair=_H('17100c', '17100c', .62, .4), hat=_T('b8a888', '7a2a22', 10, bulk=1.1), coat='7a4a2c', robe='d6c8a0', sash='5a7080', fur='2a1a12', uzor=('vetka', 1.3, ['d8b880', '3a2012'])),
    'bek': dict(P={'head/head-round': .6, 'head/head-rectangular': 0, 'nose/nose-volume-incr': .5}, hair=_H('e0dacc', 'b8b0a2', .9, .36), hat=_T('dcd4bc', '4a5a4a', 11, bulk=1.25), coat='5a6e7c', robe='c8b890', sash='b08040', uzor=('vetka', 1.2, ['c8d0cc', '2a3640'])),
    'poet': dict(P={'head/head-round': .6, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .3}, hair=_H('5a3018', '45240f', .22, .3), hat=_N('b88a4a', '8a2a22', 1.1, 5), coat='8a7a50', robe='6a2a3a', sash='d8ccb0', uzor=('gvozdika', 1.3, ['e8d8a8', '3a3218', '8a3a26', 'f0dca0', 'd8b45a'], .1, .6)),
    'ulema': dict(P={'head/head-square': .5, 'nose/nose-volume-incr': .4, 'nose/nose-width2-decr': 0}, hair=_H('2a2018', '1c140e', .8, .3), hat=_T('3c5048', '3c5048', 11, bulk=1.35), coat='c0b08c', robe='5a6a60', sash='5a4a38'),
    'bazaar': dict(P={'head/head-oval': .6, 'head/head-round': 0, 'nose/nose-hump-incr': .6, 'nose/nose-point-up': 0}, hair=_H('8a7a68', '6a5c4c', .5, .34, grey=.3), hat=_T('a0563a', '4a3a2a', 9), coat='40566a', robe='c09a5a', sash='8a3a2a', fur='4a3424', uzor=('vetka', 1.3, ['d8c088', '18222e'])),
    'scribe': dict(P={'head/head-triangular': .4}, hair=_H('120c09', '0e0a08', .3, .3), hat=_T('d8d0bc', '2c4a5a', 8), coat='9a7a5a', robe='3c5a50', sash='d6c8a0')},
  'qaj': {'petitioner': dict(coat='7c4a3a', sash='c0a060', robe='c8b890'),   # тюрки Астрабада: синее, зелёное, вишня; туркмены у колонн
    'heir': dict(P={'head/head-diamond': .5, 'LR:cheek/cheek-bones-incr': .7, 'LR:eyes/eye-scale-incr': .1}, hat=_N('a83a30', 'a83a30', 1.0), coat='7a2430', robe='c8a860', sash='2c4470', uzor=('gvozdika', 1.4, ['f0d8a0', '3a0e16', '2f5a52', 'f0dca0', 'd8b45a'], .15, .5)),
    'oruj': dict(P={'head/head-diamond': .7, 'LR:cheek/cheek-bones-incr': .9, 'X:eye-left-slit': .2, 'X:eye-right-slit': .2}, hair=dict(c='140e0a', len=.3, side=.04, mo=.24, var=.4, curl=.01), hat=dict(k='furhat', c='8a7456', top='6a5a46', n=20000, z=.36), coat='8a4a2a', robe='d0b070', sash='d8ccb0'),
    'general': dict(P={'head/head-diamond': .6, 'LR:cheek/cheek-bones-incr': .8, 'X:eye-left-slit': .12, 'X:eye-right-slit': .12}, hair=_H('17100c', '17100c', .2, .5, moup=.15), hat=_N('d8ccb0', '9a1e22', 1.25, 5), coat='2f5a48', robe='a83a30', sash='d8b45a', fur='1c120c', uzor=('vetka', 1.3, ['d8ac50', '122a20'])),
    'bek': dict(P={'head/head-oval': .6, 'nose/nose-hump-incr': .9}, hair=_H('a89c8c', '857a6c', .75, .3), hat=_T('2f5a6a', 'd8ccb0', 10, bulk=1.15), coat='8a3a30', robe='d6c8a0', sash='3a4a6a', uzor=('vetka', 1.2, ['e0c088', '3a1410'])),
    'poet': dict(P={'head/head-square': .5, 'nose/nose-volume-incr': .3, 'nose/nose-hump-incr': .4}, hair=dict(c='1a110c', len=0, side=0, beard=0, mo=.42, var=.4, curl=.012, moup=.2), hat=_N('7a8aa0', '8a1a22', 1.1, 4), coat='c0a060', robe='2c4470', sash='8a2a2a', uzor=('gvozdika', 1.3, ['8a2a26', '5a4418', '2f5a52', 'f0dca0', 'a06a2a'], .1, .6)),
    'ulema': dict(P={'head/head-oval': .6, 'nose/nose-scale-vert-incr': .5}, hair=_H('dcd6ca', 'bcb4a6', 1.0, .3), hat=_T('e6e0d0', 'e6e0d0', 12, bulk=1.5), coat='3a4a58', robe='d0c4a4', sash='d0c4a4'),
    'bazaar': dict(P={'head/head-diamond': .5, 'head/head-round': 0, 'nose/nose-volume-incr': .7}, hair=_H('6a3a1c', '50290f', .4, .3), hat=_T('c8a050', '7a2430', 9), coat='5a3a5e', robe='d0b070', sash='2f6a5a', fur='3a2418', uzor=('gvozdika', 1.35, ['e8c070', '28162c', 'c8603a', 'f0dca0', 'd8b45a'], .15, .5)),
    'scribe': dict(P={'head/head-round': .5, 'LR:cheek/cheek-volume-incr': .4}, hair=_H('2a1d14', '1c130d', .55, .28), hat=_T('b0b8b4', '8a2a26', 9), coat='4a6a72', robe='b8863a', sash='e0d6bc')}}.get(DERJ, {})
ZAL = {'flare': .98}
def spec(n):
    turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k); nadir = lambda c='e0d8c4', top='9a1e22', h=1.15, t=4, **k: dict(k='kulah', c=c, top=top, h=h, t=t, sq=.5, **k)   # колпак Надира
    st_ = dict(leg='stand', nod=0, lean=0)
    KH = {'afs': dict(P=FARS(.03, **{'head/head-oval': .4, 'LR:cheek/cheek-bones-incr': .4, 'LR:eyes/eye-scale-incr': .3, 'chin/chin-prominent-incr': .3}), age=.05, **FAIR, stubble=0, hair=dict(c='17100c', len=0, side=0, beard=0, mo=.26, var=.3, curl=.01, moup=.1), brow=(.14, .06, .03), hat=nadir('e6dfcc', 'a01a20', 1.3, 5, jiqqa=dict(z=.75, gem='1d5a3a', plume='1a1512')), coat='1f6a44', robe='a82a26', trim='e0bc62', sash='d8c69a', fur='3c2618'),
          'znd': dict(P=FARS(.45, 'maxweight', **{'head/head-square': .4, 'nose/nose-volume-incr': .4, 'chin/chin-width-incr': .4}), age=.45, **TAN, hair=dict(c='17100c', b='120c09', len=.42, side=.2, mo=.34, var=.3, curl=.018), brow=(.18, .06, .03), hat=turb('7a8a9a', 'd8ccb2', 9, bulk=1.05), coat='8496a4', robe='e0d4b4', trim='b08a4a', sash='8a3a2a', uzor=('vetka', 1.3, ['dfe2d8', '44525e']), fur='3a2a1e'),
          'qaj': dict(P=FARS(.2, **{'head/head-diamond': .5, 'LR:cheek/cheek-bones-incr': .8, 'nose/nose-scale-vert-incr': .3}), age=.25, **TAN, hair=dict(c='120c09', b='0e0a08', len=.95, side=.18, mo=.34, var=.3, curl=.014), brow=(.16, .06, .05), hat=nadir('e0d8c4', 'a83a30', 1.15, 6), coat='2c4470', robe='8a6a34', trim='d8b45a', sash='a83a30', fur='2a1c14')}[DERJ]
    S = {
    'khan': dict(**KH, scale=1.08, nbrow=1000, leg='cross', boot='6b2a20', hands='khan', nod=0, lean=2, flare=1.25),
    'heir': dict(P=FARS(0, 'minweight', **{'head/head-round': .4, 'LR:eyes/eye-scale-incr': .4}), age=0, **FAIR, stubble=0, scale=.94, hair=dict(c='1a110c', len=0, side=0, beard=0, mo=0, var=.3, curl=.01), brow=(.16, .05, .0), hat=nadir('c8b070', '9a1e22', 1.05, 4), coat='b0803a', robe='2f4a78', trim='d8b45a', sash='8e2a26', hands='bow', boot='4a2a1c', **{**st_, 'nod': 2}),
    'oruj': dict(P=FARS(.15, **{'head/head-rectangular': .5, 'chin/chin-prominent-incr': .4}), age=.2, **DARK, hair=dict(c='140e0a', len=.2, side=.1, mo=.34, var=.4, curl=.012), brow=(.14, .05, .03), hat=turb('e4decc', 'd8d0bc', 6, bulk=.8), coat='7a2426', robe='c8a860', trim='c9a24a', sash='2c4a5a', hands='guard', boot='3a2418', **st_),
    'general': dict(P=FARS(.5, 'maxweight', **{'head/head-square': .6, 'chin/chin-width-incr': .5, 'neck/neck-scale-horiz-incr': .4}), age=.5, **DARK, hair=dict(c='17100c', len=.26, side=.12, mo=.46, var=.4, grey=.1, curl=.014), brow=(.12, .04, .05), nbrow=950, hat=nadir('3a5a6a', '9a1e22', 1.38, 4), coat='2a3f66', robe='b04a2a', trim='d0a040', sash='c8a24e', fur='2a1a12', scale=1.05, hands='kinjal', boot='7a2a1c', turn=10, **st_),
    'bek': dict(P=FARS(.9, 'minweight', **{'head/head-rectangular': .5, 'LR:cheek/cheek-volume-decr': .6, 'LR:eyes/eye-bag-incr': .5}), age=.9, **TAN, hair=dict(c='cfc7ba', b='a0978b', len=.55, side=.15, mo=.36, var=.2, curl=.018), brow=(.13, .05, .02), hat=turb('b04a3a', 'd8ccb2', 10, bulk=1.15), coat='6a5a7a', robe='d6c090', trim='b08a4a', sash='8a3a2a', scale=.97, hands='beads', boot='4a2a1c', turn=10, **{**st_, 'nod': 2}),
    'poet': dict(P=FARS(.3, **{'head/head-oval': .6, 'LR:cheek/cheek-bones-incr': .5}), age=.3, **FAIR, hair=dict(c='2a1a10', len=.34, side=.12, mo=.28, var=.35, curl=.02), brow=(.16, .06, .0), hat=turb('8a9ab0', '9a2a26', 8, bulk=.9), coat='a86a34', robe='2f5a52', trim='d8b45a', sash='e0d2aa', scale=1.0, hands='chest', boot='6b2a20', turn=-4, **st_),
    'ulema': dict(P=FARS(.8, **{'head/head-triangular': .4, 'forehead/forehead-scale-vert-incr': .5, 'nose/nose-point-down': .5}), age=.8, **TAN, hair=dict(c='8a8278', b='5a534b', len=.72, side=.16, mo=.3, var=.3, grey=.5, curl=.018), brow=(.14, .05, .0), hat=turb('ece6d8', 'ece6d8', 11, bulk=1.45), coat='4a4034', robe='d8ccb0', trim='6a5a44', sash='d8ccb0', scale=.96, hands='beard', boot='8a6a2a', turn=-10, **{**st_, 'nod': 3}),
    'bazaar': dict(P=FARS(.45, 'averageweight', **{'head/head-round': .5, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .4}), age=.45, **DARK, hair=dict(c='1c130e', len=.3, side=.14, mo=.32, var=.35, curl=.02), brow=(.15, .05, .03), hat=nadir('c87a3a', '8a1a1e', 1.15, 6), coat='3c6a62', robe='8e2a26', trim='c8a24e', sash='d6c090', fur='5a3a22', scale=1.03, hands='talk', boot='5a2a1c', turn=-10, **st_),
    'scribe': dict(P=FARS(.6, 'minweight', **{'head/head-scale-vert-incr': .3, 'head/head-oval': .4}), age=.6, **TAN, hair=dict(c='4a3a2c', b='2e231b', len=.44, side=.1, mo=.26, var=.3, grey=.25, curl=.02), brow=(.16, .05, .0), hat=turb('c08a4a', '6a1e22', 10, bulk=1.2), coat='8a8a72', robe='5a2a3a', trim='a8843a', sash='c87a3a', scale=.94, prop='scroll', hands='bow', boot='3a2418', turn=4, **{**st_, 'nod': 4}),
    'guard2': dict(P=FARS(.2, **{'head/head-square': .5}), age=.25, **DARK, hair=dict(c='140e0a', len=.28, side=.12, mo=.36, var=.4, curl=.016), brow=(.13, .05, .04), hat=nadir('d6ccb4', '8a1a1e', 1.05, 3), coat='5a6a3a', robe='b08a4a', trim='8a6a3a', sash='7a2420', hands='guard', boot='3a2418', **st_),
    'petitioner': dict(P=FARS(.4, 'minweight'), age=.4, **DARK, hair=dict(c='2a1d14', len=.3, side=.1, mo=.25, var=.4, curl=.02), brow=(.15, .05, .02), hat=dict(k='kulah', c='8a7a62', top='6a5a46', h=.8, t=3), coat='8a6a48', robe='b8a884', trim='4a3422', boot='5a3018', leg='stand', sash='3a5a66', hands='bow', bow=8, lean=10, nod=12),
    }
    c = S[n]; c['look'] = (0, -20, 6.5)
    for k, v in LICO.get(n, {}).items(): c[k] = {**c['P'], **v} if k == 'P' else v
    for k, v in DRUGIE.get(n, {}).items(): c[k] = {**c['P'], **v} if k == 'P' else v
    if n in {'znd': ('bazaar', 'poet', 'general', 'ulema'), 'qaj': ('general', 'bazaar', 'bek', 'scribe')}.get(DERJ, ()): c['look'] = (-c['look'][0], *c['look'][1:])   # встал на другую сторону
    if n != 'khan': c.update({k: v for k, v in ZAL.items() if k not in c})
    b_ = c['brow']; c['brow'] = (b_[0], b_[1] * .8, b_[2] + (.03 if n == 'poet' else .075))   # внутренний край брови ниже: с поднятым весь двор смотрел жалобно
    c['chisto'] = 1; c.setdefault('eye', (.52, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); return c
LB.spec = court.spec = spec
_b0 = LB.build
def build(n):
    """ткань ровного тона (общая пятнистость .78-1.18 на свету читалась грязью); оруженосцу сабля шаха в кулак"""
    old = set(D.materials); r, b, M, o = _b0(n)
    for m in set(D.materials) - old:
        for q in (m.node_tree.nodes if m.use_nodes else ()):
            if q.type == 'MAP_RANGE' and abs(q.inputs['To Min'].default_value - .78) < .01: q.inputs['To Min'].default_value = .95; q.inputs['To Max'].default_value = 1.06
    sk = [x for x in r.children_recursive if x.name.startswith('skirt')]
    if sk and n not in ('khan', 'petitioner'):   # кафтан спереди распахнут: видно нижнее платье, по полам галун
        C = spec(n); me = sk[0].data; me.materials.append(court.fabric('podol' + n, C['robe'], C['robe'])); me.materials.append(court.fabric('galun' + n, C['trim'], C['trim'])); w = 9; L = np.array([p.loop_start for p in me.polygons]); k = np.array([f[0] for f in o['skF']]) % 200; k = np.where(k >= 100, 199 - k, k)
        if len(k) == len(me.polygons): me.polygons.foreach_set('material_index', np.where(k < w, 1, np.where(k == w, 2, 0)).astype(np.int32)); me.update()
    if n == 'oruj':
        import chisto; g, ax = chisto.kulak(b, M, 'R'); ax = np.array(ax) * (1 if ax[2] > 0 else -1); ax = PS_unit([-.34, -.22, 1.]); sd = PS_unit(np.cross(ax, [0, -1., 0])); G = PS.mat('sabz', lin('c89a44'), .28, Metallic=1.); W = PS.mat('sabn', lin('6a1a24'), .55); I = PS.mat('sabr', lin('e6dcc4'), .35)
        def tr(P, rr, m):
            cu = D.curves.new('sab', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = 5; cu.use_fill_caps = True; c = cu.splines.new('POLY'); c.points.add(len(P) - 1)
            for i, (p, q) in enumerate(zip(P, rr)): c.points[i].co = (*[float(x) for x in p], 1); c.points[i].radius = q
            cu.materials.append(m); x = D.objects.new('sab', cu); bpy.context.scene.collection.objects.link(x); x.parent = r
        pt = lambda t: np.array(g) + ax * t + sd * .05 * (t - 1) ** 2 * (1 if t < 5 else 0) * .6
        T = np.linspace(-3.2, 4.3, 30); tr([pt(t) for t in T], [.17] * 29 + [.15], W)
        for a, c in ((-3.35, -2.5), (.9, 1.25), (2.5, 2.8), (3.9, 4.35)): tr([pt(t) for t in np.linspace(a, c, 6)], [.195] * 6, G)
        e = pt(4.4); tr([e - sd * .75, e, e + sd * .75], [.08, .13, .08], G); tr([e, e + ax * .6, e + ax * 1.15 + sd * .12, e + ax * 1.4 + sd * .45], [.13, .145, .14, .12], I)
    return r, b, M, o
PS_unit = lambda v: np.asarray(v, float) / (np.linalg.norm(v) + 1e-9)
LB.build = build
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
