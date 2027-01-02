"""Люди картины «бунт учеников медресе»: говорящий с раскрытой книгой, ученик с лепёшкой, плечистый ученик с кулаком, старый мюдеррис с посохом. Аба — накидка поверх готового платья, считается тканью отдельно.
python3 lyudi_telebe.py sim natiq"""
import lyudi_mugam as LM
from lyudi_mugam import *
import dvor, garment
def _nitq(at, rest, cp):   # левая держит раскрытую книгу, правая поднята, палец вверх
    at('L', 1, cp(1.50, -2.95, 2.95), (-.62, -.76, .12), (-.10, -.30, .95), (.10, .14, .18, .24), pole=(1, .5, -.7), thumb=(2, 6, 8), spread=4)
    at('R', -1, cp(-3.05, -1.75, 7.05), (.10, -.18, .97), (.70, -.70, .10), (.02, .72, .82, .88), pole=(1, .2, -.9), thumb=(22, 26, 24), spread=1)
def _corek(at, rest, cp):   # правая подняла лепёшку над головой, левая раскрыта к груди
    at('R', -1, cp(-2.75, -1.55, 8.05), (.16, -.16, .97), (.45, -.88, .10), (.30, .34, .38, .44), pole=(1, .3, -.8), thumb=(10, 18, 16), spread=4)
    at('L', 1, cp(1.95, -2.85, 3.55), (-.05, -.92, .40), (-.35, .0, .93), (.14, .20, .28, .34), pole=(1, .6, -.6), thumb=(0, 4, 6), spread=5)
def _yumruq(at, rest, cp):   # правый кулак у плеча, левая держит край абы
    at('R', -1, cp(-1.75, -2.65, 4.35), (.25, -.35, .90), (.90, .35, .10), (.92, .95, .97, 1.), pole=(1, .5, -.7), thumb=(26, 34, 30))
    at('L', 1, cp(1.15, -1.95, 3.25), (-.85, -.30, .42), (-.25, .96, .1), (.55, .62, .70, .76), pole=(1, .6, -.6), thumb=(14, 18, 16))
def _sakit(at, rest, cp):   # старик: правая ладонью вперёд — успокойтесь, левая на посохе
    at('R', -1, cp(-1.70, -3.65, 4.05), (-.05, -.40, .92), (-.10, -.95, -.32), (.06, .10, .14, .20), pole=(1, .5, -.8), thumb=(0, 4, 6), spread=6)
    at('L', 1, cp(2.35, -2.35, 2.75), (-.35, -.90, .15), (-.92, .30, -.10), (.72, .76, .80, .84), pole=(1, .6, -.6), thumb=(18, 22, 20))
dvor.POZY.update(nitq=_nitq, corek=_corek, yumruq=_yumruq, sakit=_sakit)
T_ = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, z=.34, **k)
LM.LYUDI.update({
    'natiq': dict(P={**AGE(CA, .10, 'minweight'), 'ROT': 14., 'head/head-oval': .45, 'head/head-rectangular': .25, 'nose/nose-hump-incr': .65, 'nose/nose-scale-vert-incr': .25, 'LR:cheek/cheek-bones-incr': .75, 'LR:cheek/cheek-volume-decr': .35, 'chin/chin-prominent-incr': .3, 'eyebrows/eyebrows-trans-up': .5, 'eyebrows/eyebrows-angle-down': .7, **LR(height2_incr=1.2, scale_incr=.45, bag_decr=.8)}, rot=.34, age=.05, **TAN, hair=dict(c='17100c', b='17100c', len=.42, side=.13, mo=.30, var=.4, curl=.014, moup=.1), brow=(.20, .072, .035), nbrow=950, hat=T_('efe6d2', '9a2a2c', 10, bulk=1.15), coat='2b5c8a', robe='efe2c4', trim='d8ae58', sash='b0302a', kushak=.12, leg='stand', podol=5.6, flare=1.45, boot='e6dabc', hands='nitq', lean=5, nod=-3, turn=12, look=(12, -14, 9.)),
    'corekci': dict(P={**AGE(CA, .0), 'ROT': 10., 'head/head-round': .55, 'nose/nose-scale-vert-decr': .05, 'nose/nose-point-down': .1, 'nose/nose-volume-incr': .25, 'LR:cheek/cheek-volume-incr': .45, 'chin/chin-cleft-incr': .3, 'eyebrows/eyebrows-trans-up': .9, **LR(height2_incr=1.35, scale_incr=.55, bag_decr=.9, corner2_up=.3)}, rot=.22, age=.0, **FAIR, hair=dict(c='3a2214', b='3a2214', len=0, side=.05, beard=0, mo=0, var=.4, curl=.008, moup=.1), brow=(.17, .060, .03), nbrow=780, hat=T_('d9a24a', '1f6a5c', 8, bulk=.95), coat='a8482a', robe='f0e4c8', trim='e0b860', sash='236e66', kushak=.12, leg='stand', podol=5.0, flare=1.4, boot='3c5f78', hands='corek', lean=2, nod=-2, turn=6, scale=.97, look=(8, -14, 8.6)),
    'guclu': dict(P={**AGE(CA, .30, 'maxweight'), 'head/head-square': .6, 'nose/nose-volume-incr': .5, 'nose/nose-hump-incr': .3, 'chin/chin-width-incr': .55, 'neck/neck-scale-horiz-incr': .4, 'LR:cheek/cheek-volume-incr': .25, 'eyebrows/eyebrows-angle-down': 1., 'eyebrows/eyebrows-trans-down': .5, **LR(height2_incr=.55, scale_incr=.3, bag_decr=.5)}, age=.28, **DARK, hair=dict(c='120c09', b='120c09', len=.55, side=.15, mo=.42, var=.35, curl=.026, moup=.2), brow=(.155, .085, .05), nbrow=1150, hat=T_('e6dcc2', '24406e', 12, bulk=1.25), coat='5f7a3a', robe='ead9ae', trim='d2a850', sash='d08a2c', kushak=.14, leg='stand', podol=6.2, flare=1.35, boot='d9c8a0', hands='yumruq', lean=3, nod=3, turn=8, scale=1.03, look=(12, -14, 8.)),
    'muderris': dict(P={**AGE(CA, 1., 'minweight'), 'head/head-rectangular': .5, 'nose/nose-hump-incr': .45, 'nose/nose-point-down': .55, 'nose/nose-scale-vert-incr': .3, 'LR:cheek/cheek-bones-incr': .7, 'LR:cheek/cheek-volume-decr': .55, 'forehead/forehead-scale-vert-incr': .5, 'mouth/mouth-angles-up': .5, 'mouth/mouth-laugh-lines-in': .4, 'eyebrows/eyebrows-trans-up': .8, 'eyebrows/eyebrows-angle-up': .6, **LR(height2_incr=.9, scale_incr=.45, bag_decr=.3)}, age=1., **{**FAIR, 'skin': 'c89c7c'}, hair=dict(c='e2dcd0', b='b8b0a4', len=1.15, side=.20, mo=.42, var=.26, grey=.1, curl=.022, moup=.1), brow=(.185, .080, .035), nbrow=1150, hat=T_('f4efe2', 'dcd2ba', 14, bulk=1.55), coat='d6c698', robe='f2ead6', trim='a8803c', sash='2f7a5e', kushak=.10, leg='stand', podol=7.3, flare=1.35, boot='e6dcc4', hands='sakit', lean=8, nod=0, turn=-8, scale=.98, look=(-10, -14, 8.2)),
})
ABA = dict(guclu=dict(u=118, L=12.6, s=5), muderris=dict(u=122, L=14.2, s=2))
def aba(n, b, M, o):
    """аба на плечах: широкое полотнище от ворота до щиколоток, спереди распахнуто; падает на готовое платье. -> (точки сетки nu×nv×3, в единицах модели)"""
    f = CACHE + 'aba_' + n + '.npy'
    if os.path.exists(f): return np.load(f)
    A = ABA[n]; sc = bpy.context.scene; g0 = tuple(sc.gravity); sc.gravity = (0, 0, -48); nu, nv = 150, 110; Mc = M[IX['spine02']]; C0 = lambda p: p @ Mc[:3, :3].T + Mc[:3, 3]; U = np.radians(np.linspace(-A['u'], A['u'], nu)); S = np.linspace(0, A['L'], nv); rng_ = np.random.RandomState(A['s']); ph = rng_.uniform(0, 6.28, 3)
    R_ = np.interp(S, [0, .5, 1.6, 3.2, 5, 30], [.98, 1.35, 2.5, 3.55, 3.9, 4.5]); d = np.sqrt(np.maximum(1e-6, np.diff(S) ** 2 - np.diff(R_) ** 2)); Z = 6.62 - np.r_[0, np.cumsum(d)]; u, _ = np.meshgrid(U, S, indexing='ij'); w = 1 + .035 * np.sin(u * 13 + ph[0]) * np.clip(S / 6, 0, 1) + .03 * np.sin(u * 7 + ph[1]) * np.clip(S / 6, 0, 1)
    V = np.stack([R_ * w * np.sin(u), -.35 + .86 * R_ * w * np.cos(u), np.broadcast_to(Z, u.shape)], -1); V = C0(V.reshape(-1, 3)).reshape(nu, nv, 3); i = np.arange(nu * nv).reshape(nu, nv); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); c = mobj('aba', V.reshape(-1, 3), F)
    co = D.collections.new('ca'); sc.collection.children.link(co); fl = float(b.V[sorted({v for j in b.bf for v in b.F[j]})][:, 2].min()); K = []
    for nm, v, q in (('t', o['top'], o['topF']), ('s', o['skirt'], o['skF']), ('b', o['body'], o['bodyF']), ('f', [(-30, -30, fl), (30, -30, fl), (30, 30, fl), (-30, 30, fl)], [(0, 1, 2, 3)])):
        k = mobj(nm, v, q); k.modifiers.new('c', 'COLLISION'); k.collision.thickness_outer = .07; k.collision.cloth_friction = 12; k.collision.damping = .6; co.objects.link(k); K.append(k)
    pin = np.zeros((nu, nv)); pin[:, :2] = 1; pin[:3, :12] = .6; pin[-3:, :12] = .6; g = c.vertex_groups.new(name='pin')
    for w_ in np.unique(pin):
        if w_ > 0: g.add(np.where(pin.ravel() == w_)[0].tolist(), float(w_), 'REPLACE')
    m = c.modifiers.new('cl', 'CLOTH'); s = m.settings; s.vertex_group_mass = 'pin'; s.quality = 8; s.mass = .35; s.tension_stiffness = s.compression_stiffness = 14; s.shear_stiffness = 4; s.bending_stiffness = 1.1; s.tension_damping = s.compression_damping = 8; s.bending_damping = .8; s.air_damping = 2.5; q = m.collision_settings; q.collision_quality = 4; q.distance_min = .04; q.use_self_collision = True; q.self_distance_min = .03; q.collection = co; m.point_cache.frame_end = 90
    for t in range(1, 91): sc.frame_set(t)
    me = c.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; P = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', P); P = P.reshape(nu, nv, 3); [D.objects.remove(k, do_unlink=True) for k in K + [c]]; D.collections.remove(co); sc.gravity = g0; sc.frame_set(1); np.save(f, P.astype(np.float32)); print('АБА', n); return P
if __name__ == '__main__':
    if sys.argv[1:2] == ['aba'] or ARGV[1] == 'aba':
        for n in ARGV[2].split(','): bpy.ops.wm.read_factory_settings(use_empty=True); r, b, M, o = LM.build(n); aba(n, b, M, o)
        sys.exit()
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
