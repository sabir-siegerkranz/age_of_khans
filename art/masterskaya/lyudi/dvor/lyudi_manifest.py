"""Люди картины «манифест о Грузии», Тифлис, у Сионского собора, 1801: русский чиновник в тёмно-зелёном мундире и двууголке читает свиток; три тавада — седой старик в парче, молодой в чёрной чохе с рукой на кинжале, плечистый в синей чохе со сжатыми кулаками.
python3 lyudi_manifest.py sim chinovnik ; картину собирает art/manifest.py"""
import lyudi_mugam as LM
from lyudi_mugam import *
import dvor
_hm = P2['hat']
def hat(h, ez):   # двууголка поперёк головы: низкая тулья, два поля стоят спереди и сзади, концы в стороны; кокарда-пуговица
    if h.get('k') != 'bikorn': return _hm(h, ez)
    hz, cy, t = ez + h.get('z', .40), -.52, math.radians(-4); fe = PS.mat('bikorn', lin('121114'), .8, Sheen_Weight=.5); o, hp = P2['lathe']('tulya', [(.03, 0), (.04, .30), (-.08, .66), (-.40, .88), (-.79, .94)], cy, hz, t); o.data.materials.append(fe); q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 2
    f = -math.pi / 2; n, m = 56, 10
    for s, top in ((0, 1.40), (math.pi, 1.58)):
        V = []
        for j in range(m + 1):
            for i in range(n + 1):
                u = -1 + 2 * i / n; a = f + s + u * 1.62; k = math.cos(u * math.pi / 2) ** .7; z = -.04 + (j / m) * (.34 + (top - .34) * k); r = .07 + .95 * abs(u) ** 3.0 + .10 * (j / m) * k + .05 * (j / m) ** 2
                V.append(tuple(float(x) for x in hp(a, r, z)))
        F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]; me = D.meshes.new('pole'); me.from_pydata(V, [], F); x = D.objects.new('pole', me); bpy.context.scene.collection.objects.link(x); [setattr(p, 'use_smooth', True) for p in me.polygons]
        q = x.modifiers.new('t', 'SOLIDIFY'); q.thickness = .05; q.offset = 0; q = x.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 1; me.materials.append(fe)
    gm = PS.mat('bik_z', lin('d8b25a'), .3, Metallic=1.)
    for a, z, r_ in ((f + .55, .62, .075), (f + .55, .95, .04), (f + .55, 1.12, .04)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=r_, location=[float(c) for c in hp(a, .20, z)]); b_ = bpy.context.object; b_.data.materials.append(gm); bpy.ops.object.shade_smooth()
P2['hat'] = hat
def _oxu(at, rest, cp):   # свиток перед грудью: правая держит верхний валик, левая нижний
    at('R', -1, cp(-.95, -2.85, 4.55), (.50, -.60, .62), (.9, .2, -.2), (.70, .74, .78, .82), pole=(1, .5, -.6), thumb=(16, 22, 20))
    at('L', 1, cp(.95, -2.75, 2.75), (-.50, -.78, .30), (-.9, .2, -.2), (.70, .74, .78, .82), pole=(1, .5, -.7), thumb=(16, 22, 20))
def _kinjal(at, rest, cp): at('L', 1, cp(1.50, -.95, 2.05), (-.80, -.55, -.20), (-.25, .85, -.3), .35, pole=(1., .45, -.1)); at('R', -1, cp(-.55, -1.85, 2.15), (.9, -.25, -.25), (.1, .9, -.35), (.5, .55, .6, .65))
def _boroda(at, rest, cp): at('R', -1, cp(-.42, -2.05, 5.0), (.45, .25, .85), (.35, .9, -.1), (.5, .55, .62, .7), pole=(.5, .2, -.9)); at('L', 1, cp(-.20, -1.85, 2.75), (-.95, -.2, .08), (0, 1, -.1), .25)
def _yumruq(at, rest, cp):   # руки вдоль тела, кулаки сжаты
    at('L', 1, cp(1.95, -.55, .40), (-.05, -.20, -1), (-.9, .1, 0), (.88, .92, .95, 1.), pole=(.9, .8, 0), thumb=(22, 30, 26)); at('R', -1, cp(-1.95, -.55, .40), (.05, -.20, -1), (.9, .1, 0), (.88, .92, .95, 1.), pole=(.9, .8, 0), thumb=(22, 30, 26))
dvor.POZY.update(oxu=_oxu, kinjal_g=_kinjal, boroda_g=_boroda, yumruq=_yumruq)
FH = lambda c, top, **k: dict(k='furhat', c=c, top=top, n=24000, z=.36, **k)
LM.LYUDI.update({
    'chinovnik': dict(P={**AGE(CA, .52, 'maxweight'), 'ROT': 10., 'head/head-round': .45, 'head/head-fat-incr': .35, 'nose/nose-point-up': .45, 'nose/nose-scale-vert-decr': .25, 'nose/nose-volume-incr': .3, 'LR:cheek/cheek-volume-incr': .5, 'chin/chin-jaw-drop-incr': .3, 'mouth/mouth-scale-horiz-decr': .3, 'eyebrows/eyebrows-trans-up': .4, **LR(height2_incr=.5, scale_decr=.15, bag_incr=.45)}, rot=.22, age=.5, skin='d2a688', skinred='b86a56', skindark='96684f', lip='9a5a50', stubble=0,
                      hair=dict(c='c9c3b8', b='c9c3b8', len=0, side=0, beard=0, mo=0, var=.25, curl=.012), brow=(.15, .05, .02), nbrow=700, hat=dict(k='bikorn', z=.40), zakr=1, coat='14261c', robe='ece6d6', trim='b4221e', sash='dcd6c6', kushak=.10, leg='stand', podol=3.7, flare=1.08, boot='121010', hands='oxu', lean=-1, nod=9, turn=-4, scale=1.03, look=(0, -14, 2.)),
    'agsaqqal': dict(P={**AGE(CA, .96), 'ROT': 12., 'head/head-rectangular': .6, 'nose/nose-hump-incr': .9, 'nose/nose-scale-vert-incr': .3, 'LR:cheek/cheek-volume-decr': .6, 'LR:cheek/cheek-bones-incr': .7, 'eyebrows/eyebrows-angle-down': .7, 'eyebrows/eyebrows-trans-down': .4, 'mouth/mouth-angles-down': .8, **LR(height2_decr=.2, bag_incr=.7, eyefold_angle_down=.5)}, rot=.3, age=.98, **TAN,
                     hair=dict(c='e0dacd', b='b0a89c', len=.92, side=.20, mo=.44, var=.2, curl=.020, moup=-.1), brow=(.18, .08, .04), nbrow=1100, hat=dict(k='papaq', h=1.3, c='2a1e16', fl=.04, n=22000, z=.35), coat='5a1426', robe='c8a860', trim='d8b45a', sash='2c5a46', fur='3c2618', kushak=.13, leg='stand', podol=7.2, flare=1.3, boot='6a2a1c', hands='boroda_g', lean=4, nod=12, turn=6, scale=.98, look=(3, -14, 1.)),
    'igid': dict(P={**AGE(CA, .15), 'ROT': 11., 'head/head-diamond': .5, 'nose/nose-hump-incr': .75, 'nose/nose-scale-vert-incr': .35, 'LR:cheek/cheek-bones-incr': .8, 'LR:cheek/cheek-volume-decr': .3, 'chin/chin-prominent-incr': .6, 'chin/chin-width-incr': .3, 'eyebrows/eyebrows-angle-down': 1., 'eyebrows/eyebrows-trans-down': .5, 'mouth/mouth-angles-down': .5, **LR(height2_decr=.25, scale_incr=.2)}, rot=.28, age=.12, **TAN,
                 hair=dict(c='140e0b', b='140e0b', len=0, side=0, beard=0, mo=.46, var=.4, curl=.012, moup=-.1), brow=(.19, .07, .05), nbrow=1200, hat=dict(k='papaq', h=.85, c='17120f', fl=.10, n=22000, z=.35), coat='1a1a1e', robe='8e2226', trim='c8c2b4', sash='8a8e94', gaz=1, kushak=.09, leg='stand', podol=6.3, flare=1.35, boot='1a1412', hands='kinjal_g', lean=0, nod=7, turn=10, scale=1.04, look=(8, -16, 5.)),
    'tavadi': dict(P={**AGE(CA, .55, 'maxweight'), 'ROT': 12., 'head/head-square': .7, 'head/head-fat-incr': .2, 'nose/nose-volume-incr': .55, 'nose/nose-hump-incr': .35, 'chin/chin-width-incr': .6, 'neck/neck-scale-horiz-incr': .5, 'eyebrows/eyebrows-trans-down': .7, 'eyebrows/eyebrows-angle-down': .4, 'mouth/mouth-angles-down': .7, 'mouth/mouth-scale-horiz-incr': .2, **LR(height2_incr=.2, scale_decr=.2, bag_incr=.5)}, rot=.32, age=.55, **DARK,
                   hair=dict(c='3a322c', b='8a8278', len=.48, side=.16, mo=.40, var=.3, grey=.35, curl=.022), brow=(.17, .085, .05), nbrow=1150, hat=dict(k='papaq', h=1.0, c='6e6258', fl=.12, n=22000, z=.35), coat='223a58', robe='d8c8a0', trim='c8a24e', sash='9a2a24', gaz=1, kushak=.11, leg='stand', podol=6.0, flare=1.3, boot='4a2418', hands='yumruq', lean=1, nod=2, turn=8, scale=1.0, look=(10, -16, 7.)),
})
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
