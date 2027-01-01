"""Люди грузинского двора: знание — znaniya/gurcustan.md. Издали персидский двор, вблизи христианский. Царь — Теймураз II, лицо и одежда с портрета r_geo; справа от него Ираклий, слева католикос Антоний (28 лет); тавады стоят у стены.
python3 lyudi_gurcu.py sim khan ; python3 lyudi_gurcu.py show khan,ulema 1400 900 24 75 -1.4"""
import lyudi_baku as LB
from lyudi_baku import *
LB.CACHE = CACHE = court.CACHE = HERE + 'cache/gurcu_'
LB.LIKE = {'ulema': 'ulema', 'poet': 'petitioner', 'bek': 'petitioner', 'general': 'petitioner', 'guard2': 'petitioner', 'petitioner': 'bek', 'khan': 'khan'}
# ---- клобук: чёрный цилиндр, покрывало по плечам, крест из камней
_hat2 = P2['hat']
def hat(h, ez):
    if h.get('k') != 'klobuk': return _hat2(h, ez)
    tilt = math.radians(-6); hz = ez + .34; cy = -.52; bm = PS.mat('klob', lin('121012'), .75, Sheen_Weight=.4); o, hp = P2['lathe']('klob', [(-.02, 0), (.0, .05), (.02, .5), (.06, 1.0), (.03, 1.08), (-.3, 1.12), (-.79, 1.13)], cy, hz, tilt); o.data.materials.append(bm); o.modifiers.new('s', 'SUBSURF').levels = 1
    n, rows = 60, [(.07, 1.10), (.10, .6), (.11, .1), (.14, -.4), (.24, -.9), (.50, -1.4), (.82, -1.9), (.98, -2.6)]; V = []
    for j, (r, z) in enumerate(rows):
        for i in range(n + 1): a = math.radians(-14 + 208 * i / n); V.append(hp(a, r + .035 * (j / 3) * math.sin(i * .9 + j * .3), z))
    v, _ = PS.mesh('pokr', np.array(V), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(len(rows) - 1) for i in range(n)]) if hasattr(PS, 'mesh') else P2['mesh']('pokr', np.array(V), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(len(rows) - 1) for i in range(n)])
    v.data.materials.append(bm); q = v.modifiers.new('w', 'SOLIDIFY'); q.thickness = .03; q = v.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 2
    gm = PS.mat('kamk', lin('e8dcc0'), .15, Coat_Weight=1.); rm = PS.mat('kamr', lin('a01018'), .08, Coat_Weight=1.)
    for x, z, m in [(0, .36, gm), (0, .47, gm), (0, .58, rm), (0, .69, gm), (0, .80, gm), (-.11, .58, gm), (.11, .58, gm), (-.21, .58, gm), (.21, .58, gm)]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=.055, location=hp(-math.pi / 2 + x / .9, .05, z)); b_ = bpy.context.object; b_.data.materials.append(m); bpy.ops.object.shade_smooth()
P2['hat'] = hat
# ---- руки стоящих: одна на кинжале; чаша и рог у виночерпия; сложены на груди
import dvor
_src = open(dvor.__file__).read(); _i = _src.index('def pose('); _j = _src.index('    return b.fk(rot,root),rot,root', _src.index("if hands=='lap'"))
_src = _src[_i:_j] + """    if hands=='kinjal':at('L',1,cp(1.50,-.95,2.05),(-.80,-.55,-.20),(-.25,.85,-.3),.35,pole=(1.,.45,-.1));at('R',-1,cp(-.55,-1.85,2.15),(.9,-.25,-.25),(.1,.9,-.35),(.5,.55,.6,.65))
    if hands=='guard':at('L',1,cp(1.9,-.75,.35),(-.05,-.15,-1),(-.9,.1,0),(.12,.15,.18,.22),pole=(.9,.8,0))
    if hands=='svitok':at('L',1,cp(2.0,-.45,.25),(.05,-.30,-1),(-.9,.1,0),(.25,.32,.4,.46),pole=(.5,.9,0));at('R',-1,cp(-1.25,-2.35,3.55),(.25,-.75,.45),(.9,.2,-.2),.62)
    if hands=='boroda':at('R',-1,cp(-.42,-2.05,5.0),(.45,.25,.85),(.35,.9,-.1),(.5,.55,.62,.7),pole=(.5,.2,-.9));at('L',1,cp(-.20,-1.85,2.75),(-.95,-.2,.08),(0,1,-.1),.25)
    if hands=='chetki':at('L',1,cp(1.9,-.75,.35),(-.1,-.35,-1),(-.9,.1,0),.3,pole=(.9,.8,0));at('R',-1,cp(-.70,-2.15,3.0),(.55,-.75,-.05),(.55,.25,-.75),(.55,.62,.7,.78),thumb=(14,20,20))
    if hands=='kubok':at('R',-1,cp(-1.0,-2.55,3.1),(.30,-.9,.15),(.2,.1,.95),(.18,.22,.28,.32),thumb=(0,4,6),spread=5);at('L',1,cp(1.15,-2.15,2.9),(-.60,-.78,.10),(-.78,.60,0),(.72,.76,.80,.84),thumb=(18,26,26))
""" + _src[_j:].split('\n')[0] + '\n'; exec(compile(_src, 'pose_gurcu', 'exec'), dvor.__dict__)
for _m in (court, LB): _m.pose = dvor.pose
import garment; garment.pose = dvor.pose
pose = dvor.pose
KING = {'macrodetails/caucasian-male-young': .28, 'macrodetails/caucasian-male-old': .72, 'macrodetails/universal-male-young-averagemuscle-maxweight': .16, 'macrodetails/universal-male-young-averagemuscle-averageweight': .12, 'macrodetails/universal-male-old-averagemuscle-averageweight': .32, 'macrodetails/universal-male-old-averagemuscle-maxweight': .40, 'head/head-square': .44, 'chin/chin-width-incr': .45, 'chin/chin-jaw-drop-incr': .28, 'nose/nose-volume-incr': .26, 'LR:cheek/cheek-bones-incr': .32, 'LR:eyes/eye-bag-incr': .5, 'head/head-fat-incr': .26, 'LR:cheek/cheek-volume-incr': .19}
def spec(n):
    papaq = lambda c, h=.95, fl=.10, **k: dict(k='papaq', h=h, c=c, fl=fl, n=20000, z=.33, **k); turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k); fur = lambda c, top: dict(k='furhat', c=c, top=top, n=26000, z=.36, vh=1.55, mh=1.45)
    S = {
    'khan': dict(P=KING, age=.72, skin='c89c7c', skinred='b0644c', skindark='8a5c44', lip='96544a', hair=dict(c='1f1611', b='1a120e', len=.30, side=.18, mo=.40, moup=.10, var=.35, grey=.10, curl=.02), brow=(.14, .06, .05), nbrow=1000, hat=turb('efe7d6', 'a0281e', 11, bulk=1.35, c2='a81e1a'), vyrez=2.75, galun=(4, 'f0dca0'), uzor=('gvozdika', 1.9, ['9a1f1c', '7c5a1c', '3f5a30', 'f2d88c', 'e6c878'], .15, .58), coat='b08430', robe='7a2420', trim='e0bc62', sash='2c5a46', leg='cross', boot='7a2a1c', hands='khan', prop='scroll', nod=0, lean=2, flare=1.3),
    'heir': dict(P={**AGE(CA, .32), 'head/head-rectangular': .8, 'nose/nose-hump-incr': .95, 'nose/nose-scale-vert-incr': .5, 'nose/nose-point-down': .5, 'LR:cheek/cheek-bones-incr': .9, 'LR:cheek/cheek-volume-decr': .4, 'chin/chin-prominent-incr': .7, 'LR:eyes/eye-height2-decr': .4}, age=.35, **{**FAIR, 'skin': 'c49272', 'skinred': 'ae5e48'}, hair=dict(c='17100c', len=.17, side=.07, mo=.40, moup=.16, var=.35, curl=.014), brow=(.13, .05, .05), nbrow=950, hat=turb('d9c48e', '2c4a38', 8, bulk=1.05), coat='2f5f40', robe='8e2a26', trim='d8b45a', sash='d8c69a', fur='3c2618', hands='knees', turn=-10),
    'ulema': dict(P={**AGE(CA, .12, 'minweight'), 'head/head-oval': .9, 'head/head-scale-horiz-decr': .5, 'nose/nose-scale-vert-incr': .6, 'nose/nose-greek-incr': .7, 'nose/nose-volume-decr': .5, 'nose/nose-point-width-decr': .6, 'LR:cheek/cheek-volume-decr': .8, 'chin/chin-triangle': .5, 'forehead/forehead-scale-vert-incr': .3, 'LR:eyes/eye-scale-incr': .35}, age=.15, **{**FAIR, 'skin': 'dab69c'}, hair=dict(c='553621', b='3a2416', len=.74, side=.10, dens=.75, mo=.26, moup=-.15, var=.3, curl=.018), brow=(.15, .05, .01), hat=dict(k='klobuk', c='121012'), coat='17141a', robe='17141a', trim='8e2a26', sash='17141a', hands='lap', turn=10),
    'general': dict(P={**AGE(CA, .5, 'maxweight'), 'head/head-square': .7, 'nose/nose-hump-incr': .5, 'chin/chin-width-incr': .6, 'neck/neck-scale-horiz-incr': .4}, age=.5, **DARK, hair=dict(c='241a14', len=0, side=0, beard=0, mo=.54, var=.4, grey=.2, curl=.012, moup=-.05), brow=(.12, .04, .05), nbrow=950, hat=fur('3a2618', '6a1626'), uzor=('vetka', 1.15, ['d8ac50', '3a0a16']), coat='5e1626', robe='c8a860', trim='d0a040', sash='2c4a5a', gaz=1, boot='7a2a1c', leg='stand', hands='kinjal', scale=1.04, nod=0, lean=0, turn=12),
    'bek': dict(P={**AGE(CA, .95), 'head/head-rectangular': .6, 'nose/nose-scale-vert-incr': .5, 'LR:cheek/cheek-volume-decr': .6, 'LR:eyes/eye-bag-incr': .5}, age=.95, **TAN, hair=dict(c='d2cbbe', b='a39b90', len=.7, side=.15, mo=.42, var=.2, curl=.018), brow=(.13, .05, .03), hat=fur('8a7c6a', '24344f'), fur='6a5846', coat='2a3f66', robe='9a3a2a', trim='c8a24e', sash='a8843a', boot='4a2a1c', leg='stand', hands='boroda', scale=.97, nod=2, lean=0, turn=12),
    'poet': dict(P={**AGE(CA, .25, 'minweight'), 'head/head-diamond': .5, 'nose/nose-greek-incr': .5, 'LR:cheek/cheek-bones-incr': .6, 'chin/chin-triangle': .5}, age=.25, **FAIR, hair=dict(c='5a3018', b='3a2012', len=0, side=0, beard=0, mo=.36, var=.4, curl=.012, moup=.3), brow=(.17, .06, .0), hat=fur('7a4a24', '3c5a48'), zakr=1, galun=(5, 'c8a860'), coat='4a3a5a', robe='d6c090', trim='c0a060', sash='8a2a2a', boot='6b2a20', leg='stand', hands='svitok', prop='scroll', nod=0, lean=0, turn=-6),
    'bazaar': dict(P={**AGE(CA, .6, 'maxweight'), 'head/head-round': .8, 'head/head-fat-incr': .6, 'nose/nose-hump-incr': .5, 'nose/nose-volume-incr': .5}, age=.6, **DARK, hair=dict(c='3a2f27', b='2a201a', len=.36, side=.15, mo=.28, var=.35, grey=.3, curl=.024), brow=(.14, .05, .01), hat=dict(k='papaq', h=.72, c='241c18', fl=.02, n=20000, z=.33), zakr=1, coat='7a5430', robe='4a6a72', trim='8a6a3a', sash='c8a24e', hands='talk', turn=-8),
    'petitioner': dict(P={**AGE(CA, .4), 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-volume-decr': .4}, age=.4, **DARK, hair=dict(c='2a1d14', len=.3, side=.1, mo=.25, var=.4, curl=.02), brow=(.15, .05, .02), hat=dict(k='papaq', h=.42, c='8a7a62', fl=.02, n=20000, z=.33), zaplata='84694c', coat='74685a', robe='b8a884', trim='4a4036', sash='b08a4a', hands='bow', bow=8, lean=10, nod=12),
    'guard1': dict(P={**AGE(CA, .1), 'nose/nose-scale-vert-incr': .5, 'head/head-diamond': .6, 'nose/nose-hump-incr': .7, 'LR:cheek/cheek-bones-incr': .7, 'chin/chin-width-incr': .5}, age=.4, **TAN, hair=dict(c='1a110c', len=0, side=0, beard=0, mo=.38, var=.4, curl=.012, moup=.2), brow=(.14, .04, .03), hat=papaq('1b1613', .8, .12), coat='3a4a3a', robe='8a2a2a', trim='b9a06a', sash='5a2420', gaz=1, leg='stand', hands='guard', nod=0, lean=0),
    'guard2': dict(P={**AGE(CA, .05), 'head/head-round': .7, 'LR:eyes/eye-scale-incr': .4, 'nose/nose-scale-vert-decr': .5, 'nose/nose-point-up': .5, 'LR:cheek/cheek-volume-incr': .6, 'mouth/mouth-lowerlip-volume-incr': .4}, age=.05, **FAIR, stubble=0, hair=dict(c='5e3c22', b='3e2616', len=0, side=0, beard=0, mo=.15, us=.45, var=.4, curl=.01), brow=(.15, .05, .0), hat=fur('2a1c14', 'b08a34'), coat='8e3a2a', robe='e0d2aa', trim='d8b45a', sash='2c5a46', boot='6b2a20', leg='stand', hands='kubok', prop='kubok', nod=4, lean=0),
    'scribe': dict(P={**AGE(CA, .6), 'nose/nose-hump-incr': .5, 'head/head-scale-vert-incr': .3, 'head/head-oval': .4}, age=.6, **TAN, hair=dict(c='5a4636', b='3a2c22', len=.5, side=.1, mo=.24, var=.3, grey=.3, curl=.02), brow=(.16, .05, .0), hat=fur('4a3626', '2c3a44'), coat='3c4a5c', robe='d0bf96', trim='8a7448', sash='7a3a22', hands='write', lean=15, nod=26),
    }
    c = S[n]; c['chisto'] = 1; c.setdefault('eye', (.52, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); c['look'] = (0, -20, 6.5); return c
LB.spec = court.spec = spec
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
