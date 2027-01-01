"""Люди двора Баку: кто есть кто, шапка и мех хана, черты лица с его портрета. Тело, поза и ткань — court.py.
python3 lyudi_baku.py sim khan                              # посчитать ткань одного
python3 lyudi_baku.py show khan,ulema 1400 900 24 75 -1.4   # посмотреть -> c.png"""
import sys; ARGV = sys.argv[:]; sys.argv = ['x']
import court
from court import *
court.CACHE = CACHE = HERE + 'cache/baku_'
# ---- черты лица: асимметрия и прищур хана добавлены в mh/targets из того же набора MakeHuman, на котором сделаны портреты
def target(V, name, w):
    if name.startswith('X:'): name = 'expression/units/caucasian/' + name[2:]
    p = PS.D + 'targets/' + name + '.target'
    for l in open(p):
        t = l.split()
        if len(t) == 4 and t[0][0] != '#': V[int(t[0])] += w * np.array([float(x) for x in t[1:]])
import base; base.target = PS.target = target
# ---- шапки: чалма вокруг островерхой шапки и перо правителя
_hat = P2['hat']
def hat(h, ez):
    if h.get('k') != 'khan': return _hat(h, ez)
    _hat(dict(h, k='kulah'), ez); tilt = math.radians(-7); hz = ez + h.get('z', .36); z = h.get('jz', .74); y = -(.985 + .30); c = np.array([.0, -.52 + y * math.cos(tilt) - z * math.sin(tilt), hz + y * math.sin(tilt) + z * math.cos(tilt)])
    def ball(p, r, m, s=(1, .6, 1.2)): bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=r, location=p); o = bpy.context.object; o.scale = s; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    gold = PS.mat('jg', lin('d0a040'), .3, Metallic=1.); ball(c, .13, gold); ball(c + [0, -.06, 0], .085, PS.mat('gem', lin('a01018'), .06, Coat_Weight=1.))
    for k in (-1, 1): ball(c + [k * .16, -.01, -.03], .042, PS.mat('pearl', (.85, .82, .75), .25), (1, 1, 1))
    n = 700; r = PS.rng; d = np.stack([r.normal(0, .24, n), -.12 + r.normal(0, .08, n), np.ones(n)], 1); P2['hairs']('plume', c + np.array([0, .02, .1]) + r.normal(0, .015, (n, 3)), d, r.uniform(.5, 1.05, n), 9, .0035, PS.hairmat('pl', lin('efe9da'), .5, .1), grav=-.02, jit=.05, tip=.25)
P2['hat'] = hat
AG = lambda **e: {'macrodetails/' + k.replace('_', '-'): v for k, v in e.items()}
# лицо хана: те же числа, из которых собран портрет r_bak
KHAN = {'LR:cheek/cheek-bones-incr': .408, 'LR:cheek/cheek-trans-up': .459, 'LR:eyes/eye-scale-incr': .194, 'X:eye-left-slit': .18, 'X:eye-right-slit': .155, 'asym/asym-cheek-1-l': .67, 'asym/asym-eye-7-r': .31, 'asym/asym-nose-4-r': .41, 'chin/chin-height-incr': .26, 'chin/chin-jaw-drop-incr': .23, 'chin/chin-prominent-incr': .47, 'forehead/forehead-scale-vert-incr': .33,
        'head/head-invertedtriangular': .388, 'head/head-oval': .458, 'macrodetails/caucasian-male-young': 1., 'macrodetails/universal-male-young-averagemuscle-averageweight': .6, 'macrodetails/universal-male-young-averagemuscle-minweight': .4, 'nose/nose-point-down': .308, 'nose/nose-scale-horiz-decr': .324, 'nose/nose-scale-vert-decr': .198, 'mouth/mouth-angles-up': .3}
def spec(n):
    papaq = lambda c, h=.95, fl=.10, **k: dict(k='papaq', h=h, c=c, fl=fl, n=20000, z=.33, **k); turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k)
    S = {
    'khan': dict(P=KHAN, age=.0, skin='d6aa8c', skinred='bf6e58', skindark='94674f', lip='a8605a', stubble=.4, hair=dict(c='0e0b0a', b='0e0b0a', len=.2, side=.09, mo=.2, var=.3, curl=.01), brow=(.165, .055, .01), nbrow=900, eye=(.51, .85, .62), hat=dict(k='khan', c='c09a4c', top='1c2430', t=6, z=.36), coat='26426a', robe='94803a', trim='d8b45a', sash='8a2430', fur='3a2417', leg='cross', boot='6e2a1c', hands='khan', nod=-3, lean=2, flare=1.3, prop='scroll'),
    'general': dict(P={**AGE(CA, .5, 'maxweight'), 'head/head-square': .7, 'nose/nose-scale-horiz-incr': .5, 'nose/nose-hump-incr': .5, 'chin/chin-width-incr': .6, 'neck/neck-scale-horiz-incr': .4}, age=.55, **DARK, hair=dict(c='1a1310', len=0, side=0, beard=0, mo=.52, var=.4, grey=.12, curl=.012, moup=-.1), brow=(.12, .04, .05), nbrow=950, hat=papaq('4a3a2c', .8, .2), coat='3a3a3e', robe='6b1f1c', trim='b9b4a4', sash='6b2a20', gaz=1, hands='knees', turn=16),
    'bazaar': dict(P={**AGE(CA, .4, 'maxweight'), 'head/head-round': .8, 'head/head-fat-incr': .7, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .6, 'nose/nose-scale-vert-decr': .3}, age=.4, **FAIR, hair=dict(c='6e2f16', b='4a2414', len=.5, side=.16, mo=.24, var=.35, curl=.024), brow=(.16, .06, .0), hat=turb('f0e8d4', 'a5742c', 11, bulk=1.45), coat='7d3f1c', robe='2d6a66', trim='d8b45a', sash='d0b98a', hands='talk', turn=-8),
    'bek': dict(P={**AGE(CA, 1.), 'head/head-rectangular': .6, 'nose/nose-hump-incr': .7, 'nose/nose-scale-vert-incr': .4, 'LR:cheek/cheek-volume-decr': .8, 'LR:cheek/cheek-bones-incr': .7, 'LR:eyes/eye-bag-incr': .5}, age=1., **TAN, hair=dict(c='cfc8bc', b='a39b90', len=.62, side=.12, mo=.42, var=.2, curl=.018), brow=(.13, .05, .03), hat=papaq('17120f', 1.3, .04), coat='28402f', robe='b08a3e', trim='c8a24e', sash='8a6a2a', gaz=1, hands='beads', turn=18),
    'heir': dict(P={**AGE(CA, .0, 'minweight'), 'head/head-round': .5, 'LR:eyes/eye-scale-incr': .45, 'nose/nose-volume-decr': .5, 'nose/nose-scale-vert-decr': .4, 'chin/chin-prominent-decr': .4, 'chin/chin-height-decr': .4, 'LR:cheek/cheek-volume-incr': .4}, age=.0, **FAIR, stubble=0, hair=dict(c='20140d', len=0, side=0, mo=0, var=.4, beard=0, curl=.01), brow=(.16, .05, .0), nbrow=560, hat=dict(k='furhat', c='6a4426', top='1f7f8a', n=20000, z=.36), coat='6a1f2e', robe='e0cfa0', trim='d8b45a', sash='1f6f7a', hands='lap', turn=-14, scale=.88),
    'ulema': dict(P={**AGE(CA, .55, 'minweight'), 'head/head-triangular': .5, 'nose/nose-scale-depth-incr': .5, 'nose/nose-point-down': .5, 'nose/nose-width3-decr': .4, 'forehead/forehead-scale-vert-incr': .5, 'LR:cheek/cheek-volume-decr': .5}, age=.5, **TAN, hair=dict(c='17110d', b='17110d', len=.85, side=.14, mo=.3, var=.35, grey=.08, curl=.016), brow=(.15, .05, .0), hat=turb('26402f', '1a1a18', 12, bulk=1.2), coat='d6cbb0', robe='3c3a36', trim='8d7f5e', sash='2f4a35', hands='chest', turn=12),
    'poet': dict(P={**AGE(CA, .15, 'minweight'), 'head/head-diamond': .5, 'nose/nose-greek-incr': .5, 'LR:cheek/cheek-bones-incr': .6, 'LR:cheek/cheek-volume-decr': .4, 'chin/chin-triangle': .4, 'mouth/mouth-lowerlip-volume-incr': .3}, age=.2, **FAIR, hair=dict(c='3a2416', b='2a1a10', len=.34, side=.05, mo=.24, var=.4, curl=.02, dens=.45, moup=.35), brow=(.18, .07, -.01), hat=turb('c98f86', '2f2a4a', 8, bulk=.95), coat='43304f', robe='d9c79a', trim='c0a060', sash='b06a3a', hands='beard', turn=-16),
    'petitioner': dict(P={**AGE(CA, .5, 'minweight'), 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-volume-decr': .5}, age=.6, **DARK, hair=dict(c='2a211b', len=.3, side=.1, mo=.25, var=.4, grey=.15, curl=.02), brow=(.15, .05, .02), hat=dict(k='furhat', c='5a4836', top='6a5a44', n=20000, z=.36), coat='4a5560', robe='8f8468', trim='3b434b', sash='7a3a22', boot='6b3a20', leg='stand', hands='bow', bow=10, lean=12, nod=12),
    'guard1': dict(P={**AGE(CA, .1), 'nose/nose-scale-vert-incr': .5, 'head/head-oval': .5}, age=.15, **TAN, hair=dict(c='1a110c', len=0, side=0, beard=0, mo=.32, var=.4, curl=.012, moup=.2), brow=(.14, .04, .03), hat=papaq('1b1613', 1.0, .12), coat='1f4f55', robe='b04a2a', trim='c9a24a', sash='5a2420', gaz=1, leg='stand', hands='guard', nod=0, lean=0),
    'guard2': dict(P={**AGE(CZ, .5, 'maxweight'), 'head/head-square': .5, 'nose/nose-volume-incr': .4}, age=.55, **DARK, hair=dict(c='241812', len=.45, side=.13, mo=.36, var=.4, grey=.15, curl=.02), brow=(.13, .04, .035), hat=papaq('2a1d14', .95, .16), coat='1f4f55', robe='b04a2a', trim='c9a24a', sash='5a2420', gaz=1, leg='stand', hands='guard', nod=0, lean=0),
    'scribe': dict(P={**AGE(CA, .8), 'nose/nose-hump-incr': .6, 'head/head-scale-vert-incr': .3, 'head/head-oval': .4, 'LR:eyes/eye-bag-incr': .5}, age=.85, **TAN, hair=dict(c='8d8579', b='4a4038', len=.7, side=.1, mo=.24, var=.3, grey=.3, curl=.02), brow=(.16, .05, .0), hat=turb('a9b8b4', '5a2438', 8, bulk=1.), coat='5d3a2a', robe='b6a67c', trim='a08040', sash='38586a', hands='write', lean=15, nod=26),
    }
    c = S[n]; c.setdefault('eye', (.52, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); c['look'] = (0, -20, 6.5); return c
court.spec = spec
_build = court.build
LIKE = {'poet': 'bek', 'bek': 'ulema', 'khan': 'khan', 'ulema': 'poet'}   # DRAFT=1: пока своя ткань не посчитана, взять карабахскую с той же позой (только для пробы)
def build(n):
    if os.environ.get('DRAFT') and not os.path.exists(CACHE + n + '.npz'):
        import shutil; court.CACHE = HERE + 'cache/draft_'; shutil.copy(HERE + 'cache/' + LIKE.get(n, n) + '.npz', court.CACHE + n + '.npz')
    else: court.CACHE = CACHE
    r, b, M, o = _build(n); C = spec(n)
    if C.get('fur'):   # мех по краю кафтана, как на портрете
        A = o['topA']; P = o['top']; R = A[:, :3]; F = np.array([f for f in o['topF'] if len(f) == 4]); zv = o['zw'] + 2.05; e = np.abs(R[:, 0]) - .42 * np.maximum(-.05, R[:, 2] - zv); w = np.where((R[:, 1] < -.1) & (A[:, 3] < .35) & (R[:, 2] > zv - 1.75) & (e > -.02) & (e < .30), 1., 0.)
        rad = np.hypot(R[:, 0], R[:, 1] + .35); w = np.maximum(w, np.where((R[:, 2] > 5.75) & (rad < .98) & (R[:, 1] > -.75), 1., 0.)); w = w[F].min(1); F = F[w > .5]; v = P[F]; nr = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]); ar = np.linalg.norm(nr, axis=1) + 1e-9; nr /= ar[:, None]; rg = PS.rng; N = 26000; k = rg.choice(len(F), N, p=ar / ar.sum()); u, t = rg.random(N)[:, None], rg.random(N)[:, None]; q = v[k]; pt = (q[:, 0] * (1 - u) + q[:, 1] * u) * (1 - t) + (q[:, 3] * (1 - u) + q[:, 2] * u) * t; nn = nr[k]; c = P.mean(0); nn *= np.sign(((pt - c) * nn).sum(1))[:, None]
        h = P2['hairs']('fur', pt, nn * .8 + np.stack([np.sign(R[F[k, 0], 0]) * .35, 0 * nn[:, 0], -.45 + 0 * nn[:, 0]], 1), rg.uniform(.16, .34, N), 9, .0034, PS.hairmat('fur', lin(C['fur']), .5, .5), grav=.1, jit=.22, tip=.12); h.parent = r
    return r, b, M, o
if __name__ == '__main__':
    import time; t0 = time.time(); names = ARGV[2].split(','); bpy.ops.wm.read_factory_settings(use_empty=True)
    if ARGV[1] == 'sim': build(names[0]); print('SIM', names[0], round(time.time() - t0)); sys.exit()
    src = open(court.__file__).read(); src = src[src.index("        sc=bpy.context.scene;g=mobj('g'"):]; src = '\n'.join(l[8:] for l in src.split('\n'))
    for i, n in enumerate(names): r, b, M, o = build(n); r.location = ((i - (len(names) - 1) / 2) * 9.2, 0, 0); r.rotation_euler = (0, 0, .35 if len(ARGV) < 9 else float(ARGV[8])); fz = r['floor']
    sys.argv = ARGV; exec(src); print('ГОТОВО', round(time.time() - t0))
