"""Люди каменного аула (Авария, Казикумух, Кайтаг, Тарки, Илису, Джар), весна 1748: знание — znaniya/gorcy.md. Шапка овчинная, высокая, кверху уже, верх плоский; газырей рядами нет. Сидят на скамеечках вокруг огня, ноги в сапогах на полу.
python3 lyudi_aul.py sim khan ; python3 lyudi_aul.py show khan,general 1400 900 24 75 -1.4"""
import lyudi_baku as LB
from lyudi_baku import *
import dvor, garment, chisto
LB.CACHE = CACHE = court.CACHE = HERE + 'cache/aul_'
LB.LIKE = {}
# ---- позы: сидя на скамье (в spec сид — высота сиденья в дециметрах), руки к огню, на сабле, на посохе, упор в бедро
_s = open(dvor.__file__).read(); _i = _s.index('def pose('); _j = _s.index('    return b.fk(rot,root),rot,root', _s.index("if hands=='lap'"))
_s = _s[_i:_j] + """    if hands=='kinjal':at('L',1,cp(1.9,-.75,.35),(-.1,-.35,-1),(-.9,.1,0),.3,pole=(.9,.8,0));at('R',-1,cp(-.55,-1.85,2.15),(.9,-.25,-.25),(.1,.9,-.35),(.5,.55,.6,.65))
    if hands=='ogon':at('R',-1,cp(-.85,-3.5,2.75),(.12,-.9,.32),(.05,-.45,-.9),(.10,.12,.16,.22),thumb=(0,4,6),spread=7);at('L',1,cp(.95,-3.25,2.45),(-.15,-.95,.15),(-.05,-.35,-.9),(.14,.16,.20,.26),thumb=(0,4,6),spread=7)
    if hands=='uper':at('L',1,hp['L']*.52+kn['L']*.48+np.array([.10,.05,1.02]),(-.75,-.55,-.25),(.1,0,-1),(.35,.4,.45,.5),pole=(1.3,.25,.35));rest('R',-1,.74,.10,.2,.95)
    if hands=='sablya':m_=(kn['L']+kn['R'])/2;at('R',-1,m_+np.array([-.16,.15,1.62]),(.45,-.75,-.45),(0,.1,-1),(.42,.46,.5,.55),pole=(1.,.5,-.3));at('L',1,m_+np.array([.20,.30,1.86]),(-.55,-.7,-.4),(0,.1,-1),(.40,.45,.5,.55),pole=(1.,.5,-.3))
    if hands=='posoh':rest('L',1,.66,.3,.2);at('R',-1,cp(-1.35,-2.75,3.0),(.45,-.7,.35),(.85,.35,-.2),.66,pole=(.9,.7,-.3))
""" + _s[_j:].split('\n')[0] + '\n'; exec(compile(_s, 'pose_aul', 'exec'), dvor.__dict__); _pose = dvor.pose; SID = [0]; _ST = dict(dvor.LEGS['stand'])
def pose(b, legs='heels', *a, **k):
    if legs == 'stand' and SID[0]:   # сиденье: таз опущен, голень почти отвесна, подошва на полу
        bv = sorted({v for i in b.bf for v in b.F[i]}); fz = b.V[bv][:, 2].min(); h, kn = b.H('upperleg01.L'), b.H('lowerleg01.L'); z = SID[0] + .95 - (h[2] - fz); tz = float(np.clip((kn[2] - h[2] - z) / np.linalg.norm(kn - h), -.5, .6)); q = math.sqrt(1 - tz * tz); dvor.LEGS['stand'] = dict(t=(.34 * q, -.94 * q, tz), s=(-.06, .10, -1), f=(.35, -1, -.12), z=z)
    else: dvor.LEGS['stand'] = _ST
    return _pose(b, legs, *a, **k)
dvor.pose = pose; court.pose = garment.pose = LB.pose = pose
_c = open(court.__file__).read(); _c = _c[_c.index('def build(n,fast=0):'):_c.index("if __name__=='__main__':")]
for a, z in (('else 7.7,fz', "else C.get('podol',7.7),fz"), ("    if pros:prositel_veshi(", "    if C.get('poyas'):poyas(C,n,M,ang,rr,cy,zw,add)\n    if pros:prositel_veshi(")): assert a in _c, a; _c = _c.replace(a, z)
def poyas(C, n, M, ang, rr, cy, zw, add):
    """широкий кинжал наискось на поясе и серебряные бляхи ремня"""
    s = open(court.__file__).read(); s = s[s.index("    koz=PS.mat('nozhny'+n"):s.index('def build(n,fast=0):')]
    for a, z in (('A0=at(2.15,.40,zw+.42);A1=at(1.72,.52,zw-1.65)', 'A0=at(.42,.34,zw+.30);A1=at(-.62,.46,zw-.34)'), ('math.sin(1.95),-math.cos(1.95)', '0.,-1.'), ("lin('3a2618')", "lin('d8ccb0')")): assert a in s, a; s = s.replace(a, z)
    exec(compile('def f(C,n,M,ang,rr,cy,zw,add):\n    Mb=M[IX["spine05"]];W=lambda p:Mb[:3,:3]@np.asarray(p,float)+Mb[:3,3];at=lambda a_,d,z_:(lambda r_:np.array([r_*math.sin(a_),cy-r_*math.cos(a_),z_]))(np.interp(a_,ang,rr)+d)\n' + s, 'poyas', 'exec'), court.__dict__); court.f(C, n, M, ang, rr, cy, zw, add)
    Mb = M[IX['spine05']]; W = lambda p: Mb[:3, :3] @ np.asarray(p, float) + Mb[:3, 3]; se = PS.mat('blya' + n, (.66, .63, .56), .28, Metallic=1.)
    for a in [-1.9 + i * .27 for i in range(15)]:
        if -.75 < a < .55: continue
        r_ = np.interp(a, ang, rr) + .20; bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=8, radius=.13, location=W([r_ * math.sin(a), cy - r_ * math.cos(a), zw + .02])); o = bpy.context.object; o.scale = (1, 1, .9); bpy.ops.object.shade_smooth(); add(o, se)
court.poyas = poyas; exec(compile(_c, 'build_aul', 'exec'), court.__dict__); LB._build = court.build
# у каждого свои взгляд, веки, нос и рот; усталых двое: старый бек и писец
LICO = {
    'khan': dict(P={'LR:eyes/eye-height2-incr': .35, 'nose/nose-hump-incr': .75, 'nose/nose-scale-vert-incr': .3, 'mouth/mouth-angles-down': .1, 'eyebrows/eyebrows-angle-down': .5}, eye=(.50, .5, .28), look=(-5, -20, 6.6), uzor=('gvozdika', 1.15, ['ecc878', '4a0c10', 'c87a34', 'f0dca0', 'd8b45a'], .2, .45), galun=(3, 'dcb85e')),
    'general': dict(P={'LR:eyes/eye-scale-decr': .3, 'LR:eyes/eye-corner2-up': .5, 'nose/nose-width2-incr': .5, 'mouth/mouth-angles-down': .4, 'eyebrows/eyebrows-angle-down': .7}, eye=(.42, .5, .9), look=(8, -18, 6.8)),
    'bek': dict(P={'LR:eyes/eye-eyefold-angle-down': .5, 'nose/nose-point-down': .5, 'nose/nose-flaring-incr': .3, 'mouth/mouth-angles-up': .25}, eye=(.56, .5, .6), look=(7, -19, 6.0)),
    'scribe': dict(P={'LR:eyes/eye-eyefold-down': .4, 'nose/nose-point-width-decr': .5}),
    'heir': dict(P={'LR:eyes/eye-height2-incr': .45, 'nose/nose-width1-decr': .4, 'nose/nose-point-up': .2, 'mouth/mouth-lowerlip-volume-incr': .4}, eye=(.42, .5, .9), look=(-7, -19, 5.6), uzor=('gvozdika', 1.35, ['dfe4dc', '16344a', 'c89a4a', 'f0dca0', 'b8c4c4'], .15, .5)),
    'bazaar': dict(P={'X:eye-left-slit': .14, 'X:eye-right-slit': .20, 'nose/nose-point-up': .35, 'nose/nose-flaring-incr': .4, 'mouth/mouth-angles-up': .6, 'eyebrows/eyebrows-trans-up': .4}, eye=(.48, .6, .7), look=(4, -20, 6.9), uzor=('gvozdika', 1.1, ['e0b860', '143a38', 'c8602e', 'f0dca0', 'd0a84e'], .15, .5)),
    'ulema': dict(P={'LR:eyes/eye-eyefold-concave': .5, 'LR:eyes/eye-corner2-down': .4, 'nose/nose-width2-decr': .5, 'nose/nose-hump-incr': .6, 'mouth/mouth-scale-horiz-decr': .4}, eye=(.52, .45, .75), look=(-6, -19, 6.9)),
    'poet': dict(P={'LR:eyes/eye-scale-incr': .4, 'LR:eyes/eye-corner2-up': .3, 'nose/nose-point-width-decr': .5, 'mouth/mouth-upperlip-volume-incr': .3, 'eyebrows/eyebrows-trans-up': .4}, eye=(.40, .75, .45), look=(-8, -17, 7.6), uzor=('gvozdika', 1.3, ['e8c888', '30122e', 'c05a3a', 'f0dca0', 'd8b45a'], .15, .5)),
    'petitioner': dict(P={'LR:eyes/eye-height3-incr': .3, 'nose/nose-scale-vert-incr': .3}, look=(8, -19, 6.0)),
    'guard1': dict(P={'LR:eyes/eye-height3-incr': .3, 'nose/nose-flaring-incr': .4}, look=(6, -20, 6.9)),
    'guard2': dict(P={'X:eye-left-slit': .14, 'X:eye-right-slit': .14, 'mouth/mouth-angles-down': .3}, look=(-7, -20, 6.4)),
}
def spec(n):
    papaq = lambda c, h=1.4, **k: dict(k='papaq', h=h, c=c, fl=-.07, n=20000, z=.33, **k); turb = lambda c, top, t=10, **k: dict(k='turban', c=c, top=top, t=t, **k); A = lambda a, w='averageweight': AGE(CA, a, w)
    H = lambda c, l, s=.12, mo=.34, g=0., **k: dict(c=c, len=l, side=s, mo=mo, var=.35, grey=g, curl=.016, **k); sid = lambda h=3.0: dict(leg='stand', sid=h, podol=6.5)
    S = {
    'khan': dict(shar='1f2a44', P={**A(.3), 'head/head-rectangular': .5, 'LR:cheek/cheek-bones-incr': .6, 'chin/chin-prominent-incr': .5}, age=.35, **TAN, hair=H('1c130e', .46, .14, .40, .06, b='140e0a'), brow=(.13, .05, .05), nbrow=1000, hat=papaq('17110e', 1.5), coat='8a1c22', robe='d8c490', trim='d8b45a', sash='c8a04a', fur='d8ccb0', boot='c08a2a', hands='uper', nod=1, lean=4, poyas=1, scale=1.10, **sid(4.3)),
    'general': dict(P={**A(.45), 'head/head-square': .7, 'nose/nose-hump-incr': .5, 'neck/neck-scale-horiz-incr': .4, 'chin/chin-width-incr': .5}, age=.45, **DARK, hair=H('17100c', .26, .10, .46), brow=(.12, .04, .05), nbrow=950, hat=papaq('2a211b', 1.3), coat='34465e', robe='a83a2a', trim='c0bcb0', sash='8a2a22', boot='3a2418', hands='sablya', turn=8, lean=8, **sid()),
    'bek': dict(shar='3a2c22', P={**A(.95, 'minweight'), 'head/head-rectangular': .4, 'LR:cheek/cheek-bones-incr': .6, 'LR:cheek/cheek-volume-decr': .5, 'LR:eyes/eye-bag-incr': .4}, age=.95, **TAN, hair=H('dcd6c8', .95, .15, .36, 0., b='b0a898'), brow=(.15, .05, .02), nbrow=800, hat=papaq('d8ccb0', 1.3), coat='9a6a30', robe='d6c8a0', trim='5a2a1c', sash='2f5a56', boot='4a2a1c', hands='posoh', turn=8, lean=9, **sid()),
    'scribe': dict(P={**A(.55, 'minweight'), 'head/head-oval': .4}, age=.6, **TAN, hair=H('5a4c40', .5, .10, .26, .3), brow=(.15, .05, .0), hat=turb('d8c89c', '5a2a22', 8), coat='3c4c7c', robe='d6c69a', trim='b08a4a', sash='a0502e', hands='write', lean=14, nod=22),
    'heir': dict(shar='26303c', P={**A(.05), 'head/head-oval': .5, 'nose/nose-hump-incr': .3, 'LR:eyes/eye-scale-incr': .2}, age=.05, **FAIR, stubble=0, hair=dict(c='20150f', len=0, side=0, beard=0, mo=.20, var=.4, curl=.01, moup=.1), brow=(.15, .05, .04), nbrow=760, hat=papaq('3a2a1e', 1.35), coat='2f6484', robe='e0d2a8', trim='d0ccc0', sash='a83a2a', boot='8a1c1a', leg='stand', hands='kinjal', nod=3, lean=0, turn=-4, poyas=1, scale=.97, podol=6.4),
    'bazaar': dict(shar='4a2a1e', P={**A(.55, 'maxweight'), 'head/head-round': .7, 'nose/nose-volume-incr': .4, 'LR:cheek/cheek-volume-incr': .6, 'head/head-fat-incr': .5}, age=.55, **FAIR, hair=H('8a4420', .48, .15, .30, .1, b='5a2a14'), brow=(.16, .06, .03), hat=papaq('5a3c26', 1.1), coat='2a6460', robe='c8702e', trim='d0a84e', sash='d8c89c', boot='5a2a1c', hands='ogon', turn=-4, lean=7, **sid()),
    'ulema': dict(shar='3c3830', P={**A(.8, 'minweight'), 'head/head-triangular': .5, 'forehead/forehead-scale-vert-incr': .5, 'LR:cheek/cheek-volume-decr': .6}, age=.8, **TAN, hair=H('8a8278', .9, .15, .28, .3, b='5a534a'), brow=(.15, .05, .04), hat=turb('f0ebde', 'e0d8c4', 12, bulk=1.35), coat='2c4a38', robe='e2dac2', trim='7d7558', sash='d8ccb0', boot='3a2a1c', hands='beads', turn=6, **sid()),
    'poet': dict(P={**A(.3, 'minweight'), 'head/head-diamond': .5, 'nose/nose-greek-incr': .4, 'LR:cheek/cheek-bones-incr': .5}, age=.3, **FAIR, hair=H('4a2c1a', .30, .07, .28), brow=(.17, .06, .0), hat=papaq('a08a68', 1.1), coat='6a2a52', robe='dccfa8', trim='d0a84e', sash='3c6a66', leg='cross', hands='talk', turn=-6, flare=1.25),
    'petitioner': dict(P={**A(.5), 'nose/nose-hump-incr': .4, 'LR:cheek/cheek-volume-decr': .5}, age=.5, **DARK, hair=H('2a1d14', .3, .1, .26), brow=(.15, .05, .03), hat=papaq('6a5238', 1.15), coat='a08a62', robe='c8b890', trim='6a4a2c', sash='8a3a26', boot='5a3a24', leg='stand', hands='bow', bow=6, lean=7, nod=6),
    'guard1': dict(P={**A(.2), 'nose/nose-scale-vert-incr': .5, 'head/head-oval': .5}, age=.2, **TAN, hair=H('1a110c', .2, .08, .34), brow=(.14, .04, .04), hat=papaq('1b1613', 1.5), coat='7a3a24', robe='c0a468', trim='b8b0a0', sash='2a1e18', boot='3a2418', leg='stand', hands='guard', nod=0, lean=0),
    'guard2': dict(P={**A(.45), 'head/head-square': .5, 'nose/nose-hump-incr': .5}, age=.5, **DARK, hair=H('2c1a10', .4, .12, .36, .1), brow=(.13, .04, .045), hat=papaq('4a3828', 1.35), coat='3a5258', robe='a87a3a', trim='b8b0a0', sash='7a2a20', boot='3a2418', leg='stand', hands='guard', nod=0, lean=0),
    }
    c = S[n]; c['look'] = (0, -20, 6.5)
    for k, v in LICO.get(n, {}).items(): c[k] = {**c['P'], **v} if k == 'P' else v
    c['chisto'] = 1; c.setdefault('eye', (.52, .8, .5)); c['nbeard'] = 15000; c.setdefault('nbrow', 620); return c
LB.spec = court.spec = spec
_b0 = LB.build
def build(n):
    """сидящему — своя высота; посох старика и сабля воина стоят на полу"""
    C = spec(n); SID[0] = C.get('sid', 0); old = set(D.materials)
    try: r, b, M, o = _b0(n)
    finally: pass
    for m in set(D.materials) - old:   # ткань ровного тона, без пятен грязи
        for q in (m.node_tree.nodes if m.use_nodes else ()):
            if q.type == 'MAP_RANGE' and abs(q.inputs['To Min'].default_value - .78) < .01: q.inputs['To Min'].default_value = .93; q.inputs['To Max'].default_value = 1.07
    fz = r['floor']
    sk = [x for x in r.children_recursive if x.name.startswith('skirt')]
    if sk and C.get('leg') == 'stand' and n != 'petitioner':   # полы черкески расходятся: видны шаровары и сапоги
        me = sk[0].data; S_ = o['skirt'].reshape(-1, 200, 3); k2 = len(S_); i_ = np.arange(200) / 199; import bmesh
        for q in range(k2):   # каждый ряд петель сдвинут от середины в стороны: край гладкий
            v = q / (k2 - 1); e = (.125 if C.get('sid') else .070) * min(1, max(0, (v - .06) / .94)) ** .7; x = (e + (1 - 2 * e) * i_) * 200; a = np.floor(x).astype(int); t = (x - a)[:, None]; S_[q] = S_[q][a % 200] * (1 - t) + S_[q][(a + 1) % 200] * t
        me.vertices.foreach_set('co', S_.reshape(-1).astype(np.float32)); bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[bm.faces[q] for q in range(len(bm.faces)) if q % 200 == 199], context='FACES'); bm.to_mesh(me); bm.free()
        W = b.W; lw = W[:, [i for k, i in IX.items() if k.startswith(('upperleg', 'lowerleg', 'pelvis', 'root', 'spine05'))]].sum(1); fs = [b.F[i] for i in b.bf if all(lw[q] > .55 for q in b.F[i])]; us = sorted({q for f in fs for q in f}); m = {q: i for i, q in enumerate(us)}; PB = b.skin(M, b.V, W); vn = garment.vnorm(PB, [b.F[i] for i in b.bf]); lo = W[:, [i for k, i in IX.items() if k.startswith('lowerleg')]].sum(1); wd = .05 + .16 * np.clip(1 - np.abs(lo - .5) * 1.1, 0, 1); P = PB + vn * wd[:, None] * (1 + .25 * np.sin(PB[:, 2] * 5 + PB[:, 0] * 2))[:, None]
        P[us] = chisto.pod(chisto.pod(P[us], S_.reshape(-1, 3), o['skF'], .10), S_.reshape(-1, 3), o['skF'], .10)
        sh = garment.mobj('sharovary', P[us], [[m[q] for q in f] for f in fs]); k_ = sh.modifiers.new('s', 'SMOOTH'); k_.iterations = 6; k_.factor = .5; sh.data.materials.append(court.fabric('shar' + n, C.get('shar', '2c2420'), C.get('shar', '2c2420'))); sh.parent = r; sh.data.materials.append(PS.mat('golen' + n, lin(C.get('boot', '3a2417')), .5)); zk = b.H('lowerleg01.L')[2] - 1.1; sh.data.polygons.foreach_set('material_index', [int(np.mean([b.V[q][2] for q in f]) < zk) for f in fs])
    def rod(P, R_, m):
        cu = D.curves.new('rod', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = 5; cu.use_fill_caps = True; c = cu.splines.new('POLY'); c.points.add(len(P) - 1)
        for i, (p, q) in enumerate(zip(P, R_)): c.points[i].co = (*[float(x) for x in p], 1); c.points[i].radius = q
        cu.materials.append(m); x = D.objects.new('rod', cu); bpy.context.scene.collection.objects.link(x); x.parent = r
    if C['hands'] == 'posoh':
        g, ax = chisto.kulak(b, M, 'R'); g = np.array(g); e = g + [-.35, -.9, 0]; e[2] = fz; t = g + (g - e) * .32; W = PS.mat('pos', lin('6a4526'), .45)
        rod([e + (t - e) * k + [.03 * math.sin(k * 9), 0, 0] for k in np.linspace(0, 1, 14)], [.085] * 14, W); u = (t - e) / np.linalg.norm(t - e); rod([t + u * .25 + [s, 0, 0] for s in (-.55, -.3, 0, .3, .5)], [.07, .10, .13, .10, .06], W); rod([t - u * .1, t + u * .22], [.11, .12], PS.mat('posr', (.62, .6, .54), .3, Metallic=1.))
    if C['hands'] == 'sablya':
        g = (np.array(b.pt(M, 'finger3-1.R')) + np.array(b.pt(M, 'finger3-1.L'))) / 2 + [0, .05, -.22]; e = np.array([g[0] + .25, g[1] - .55, fz + .08]); S_ = PS.mat('sabs', (.66, .63, .56), .28, Metallic=1.); K_ = PS.mat('sabk', lin('2a1612'), .45); pt = lambda t: g + (e - g) * t + np.array([0, -.38 * math.sin(math.pi * t) ** 1.2 * t, 0])
        rod([pt(t) for t in np.linspace(.14, .985, 24)], [.115] * 24, K_); [rod([pt(t) for t in np.linspace(a, z, 6)], [.135] * 6, S_) for a, z in ((.16, .26), (.42, .47), (.62, .67), (.90, 1.))]; rod([pt(t) for t in np.linspace(0, .15, 5)], [.15, .12, .10, .10, .11], PS.mat('sabr', lin('d8ccb0'), .4)); q = pt(.15); rod([q + [-.5, 0, 0], q, q + [.5, 0, 0]], [.06, .10, .06], S_)
    return r, b, M, o
LB.build = build
if __name__ == '__main__':
    src = open(LB.__file__).read(); exec(src[src.index("if __name__ == '__main__':"):])
