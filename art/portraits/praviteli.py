"""ART-37. Десять правителей держав кампаний: у каждого свои скулы, нос, борода, шапка; возраст 1748 года из src/data.js. Знание: znaniya/portrety.md.
KHAN_WS=../ws python praviteli.py r_kar [lo] -> ws/out/<id>.jpg ; карточки: praviteli.py --card [ids]"""
import sys, os, time, hashlib, json
from masters import utochnit, veshi, boroda, usy, suk, R, BLACK, DBROWN, BROWN, RED, HERE, brov
from cast import papaq, kulah, furcap, turban, JQ
from people import ALIAS
GOLD = 'c9a24a'
# id: (народ, основа, лет, выражение, черты лица, правки). Черты заданы сами, а не случайно: основа даёт только кожу и народ
P = {
 # Карабах: длинное худое лицо, орлиный нос, впалые щёки; борода клином с проседью; самая высокая папаха
 'r_kar': ('az', 4, 55, 'firm', dict(hlong=.75, hnarrow=.45, hump=.8, ndepth=.55, ndown=.3, cbone=.65, **{'cvol-': .65}, chtri=.35, bfwd=.5), dict(weight=.25, muscle=.7, hat=papaq(1.3, jiqqa=JQ), hair=boroda(.55, BLACK, .45, side=.12, mow=.32, tip=(.50, -.08)), dress=suk('4a1a24', '2f4a35', fur='2a1c14', furlen=(.12, .25), stoyka=0, obtach=0, brocade=('2a4a34', GOLD, '7a1c24')), pose=dict(yaw=-15, cam=-4, pitch=3, roll=0))),
 # Куба: широкое квадратное лицо, прямой толстый нос, полные щёки; усы, подбородок бритый; папаха низкая и широкая
 'r_qub': ('az', 5, 39, 'proud', dict(hsquare=.9, hwide=.55, nvol=.5, ngreek=.6, nwide=.3, cvol=.4, chw=.7, chprom=.4, **{'nkw-': .35}), dict(weight=.6, muscle=.9, eye='brown', hat=papaq(.88, c='241a14', fl=.2, jiqqa=dict(z=.5, gem='1d4a7a', plume=None)), hair=usy(BLACK, .05, mow=.34, tip=(.56, .10), mothick=1.4, stubble=.5), dress=suk('332a40', '5e4826', buttons=GOLD, btop=6.1, edgec='8a6a3a', trim=GOLD, brocade=('5a4424', 'a8843a', '4a2024')), pose=dict(yaw=16, cam=0, pitch=2, roll=-2))),
 # Шеки: широкие скулы, короткий вздёрнутый нос; рыжеватая короткая борода; большая белая чалма
 'r_shk': ('az', 2, 45, 'fierce', dict(hround=.35, hoval=.3, nshort=.6, nup=.35, nvol=.45, ntipw=.3, cbone=.75, chprom=.4, jaw=.25, ebag=.3), dict(weight=.68, muscle=.7, skin='b88a68', eye='brown', hat=turban('e0d6bc', '5a1a1e', 10, 1.25, jiqqa=dict(z=.5, gem='1e6a4a', plume=None, size=1.15)), hair=boroda(.28, '2e1a10', .10, b='1a110c', mow=.30, tip=(.44, .0)), dress=suk('26344a', '2c4634', buttons=GOLD, btop=6.1, edgec='8a6a3a', fur='3e281a', furlen=(.12, .24), stoyka=0, obtach=0, brocade=('28402f', 'a8843a', '6a1e22')), pose=dict(yaw=-17, cam=2, pitch=1, roll=2))),
 # Ширван: сухое смуглое лицо, длинный тонкий нос, узкий подбородок; бородка на подбородке; синяя намотка
 'r_shr': ('az', 1, 43, 'firm', dict(hthin=.5, hinv=.7, nlong=.5, nnarrow=.6, ndown=.35, chtri=.35, chh=.15, **{'cvol-': .5, 'chw-': .5, 'esc-': .25}, fhh=.4), dict(weight=.12, eye='brown', hat=kulah('2a3f66', 'd8ccb2', t=7, h=.85, hh=.75, bulk=1.1, jiqqa=dict(z=.5, gem='8a1220', plume='2a2420', size=1.1)), hair=boroda(.36, BLACK, .12, side=.05, thin=.85, dens=.72, mow=.27, tip=(.38, -.16), mothick=.9), dress=suk('a89c82', '2e4a62', 'd8d0bc', buttons=GOLD, btop=6.1, trim=GOLD, edgec=GOLD, brocade=('2a4258', 'a89c7c', '6a2a2a')), pose=dict(yaw=18, cam=3, pitch=-2, roll=-3))),
 # Гянджа: тяжёлое лицо, двойной подбородок, мясистый нос, мешки под глазами; вислые седеющие усы; бурая папаха
 'r_gan': ('az', 5, 48, 'firm', dict(hfat=.6, hsquare=.35, nvol=.9, nwide=.6, ntipw=.5, ebag=.7, cvol=.6, ndbl=.2, lipl=.4), dict(weight=.84, hat=papaq(1.12, c='3b2415', fl=.06, jiqqa=dict(z=.5, gem='b8b0a0', plume=None, size=1.2)), hair=usy(DBROWN, .4, mow=.38, tip=(.54, -.34), mothick=1.5, stubble=.5), dress=suk('1c1917', '5a2420', fur='7a6e5c', furlen=(.10, .22), stoyka=0, obtach=0, brocade=('58221e', 'a8843a', '26303c')), pose=dict(yaw=-14, cam=-2, pitch=-1, roll=-2))),
 # Грузия: Теймураз II по портрету Антропова: полное лицо, широкая чёрная борода; белая чалма, золотая парча
 'r_geo': ('ge', 2, 50, 'firm', dict(hsquare=.45, chw=.45, jaw=.28, nvol=.3, cbone=.3, cvol=.3, ebag=.5, hfat=.3), dict(weight=.82, hat=turban('e0d8c0', 'd8ccb0', 9, 1.15, c2='a83a2a'), hair=boroda(.30, BLACK, .04, side=.24, mow=.34, tip=(.44, -.16), curl=.03), brow=dict(thick=1.6, arch=.09), dress=suk('7a5c26', '8a6a2a', brocade=('8a6a2a', '8a2a1e', '3a5a34'), buttons='d8b050', btop=6.1, trim='d8b050', edgec='d8b050'), pose=dict(yaw=15, cam=1, pitch=0, roll=1))),
 # Каджары: молодой, раскосые глаза, острые скулы, узкий нос с горбинкой; тонкие усы; красный верх, жёлтая намотка
 'r_qaj': ('ir', 4, 29, 'firm', dict(hsquare=.45, hwide=.55, cbone=1., eup=.25, eepi=.1, ngreek=.55, nvol=.25, nshort=.15, chprom=.6, chw=.55, jaw=.2, bdown=.2, nkw=.3), dict(weight=.4, muscle=1., hat=kulah('c8a04a', '8a1e22', t=5, h=1.0, hh=.6, bulk=.8, jiqqa=JQ), hair=usy(BLACK, 0, mow=.28, tip=(.47, .07), mothick=1.1, stubble=.45), dress=suk('3a4460', '5a6a8a', fur='2a1c14', furlen=(.12, .25), stoyka=0, obtach=0, brocade=('96702c', '60201e', '1e4854')), pose=dict(yaw=-18, cam=-4, pitch=5, roll=-2))),
 # Иреван: вытянутый овал, тяжёлые веки, прямой длинный нос, высокий лоб; ровная чёрная борода; зелёная чалма (род сейидов по слову «Mir»: предположение)
 'r_eri': ('az', 4, 48, 'tired', dict(hoval=.9, hlong=.4, nlong=.5, ngreek=.7, efold=.6, **{'eh2-': .35}, mw=.3, chh=.35, fhh=.5), dict(weight=.4, hat=turban('2c5a3c', '161210', 10, 1.2, jiqqa=JQ), hair=boroda(.50, BLACK, .12, side=.16, mow=.26, tip=(.38, -.16), curl=.012), dress=suk('1e1a2a', '3a3054', brocade=('352c50', 'a8843a', '5a1a24'), buttons=GOLD, btop=6.1, trim=GOLD, edgec=GOLD), pose=dict(yaw=17, cam=-2, pitch=-3, roll=2))),
 # Талыш: «Qara», смуглый, густые низкие брови; курчавая борода; намотка охрой
 'r_tal': ('az', 1, 40, 'sly', dict(hump=.3, nvol=.25, hwide=.2, hround=.4, cbone=.35, bdown=.2, jaw=.25, chprom=.3), dict(weight=.5, skin='946a4e', eye='brown', hat=kulah('b07a30', '24201c', t=6, h=.8, hh=.8, bulk=1.2), hair=boroda(.34, BLACK, 0, side=.2, curl=.045, mow=.28, tip=(.38, -.10)), dress=suk('1a2c20', '5a4024', 'c8bca0', brocade=('54391f', 'a87a3a', '24382a'), buttons='8a8a86', btop=6.1), pose=dict(yaw=-16, cam=4, pitch=-1, roll=3))),
 # Урмия: воин, квадратная челюсть, глубокие глаза, сломанный нос, шрам; рыжие усы вверх и короткая борода; красная шапка с мехом
 'r_urm': ('az', 6, 38, 'fierce', dict(hrect=.7, jaw=.6, chw=.6, chcleft=.5, bfwd=.9, bdown=.6, nwide=.25, hump=.5, nflat=.25, chbone=.4, nkw=.5), dict(weight=.55, muscle=1., eye='green', scar=dict(side=-1), hat=furcap('2a1c14', 'a01e22', 1.5, jiqqa=dict(z=.55, gem='8a1220', plume=None)), hair=boroda(.18, RED, 0, side=.10, mow=.36, tip=(.56, .28), mothick=1.2), dress=suk('1c2638', '6e2620', brocade=('68221e', 'b08a3a', '1c2638'), trim=GOLD, edgec=GOLD, buttons=GOLD, btop=6.1), pose=dict(yaw=14, cam=-5, pitch=3, roll=-3))),
 # Баку: лицо прежнее, из cast.py, его знают по портрету; исправлены полоса в бороде и щель рта. 21 год, бывший моряк: загар, короткая мягкая борода
 'r_bak': ('az', 2, 21, 'merry', {}, dict(weight=.3, skin='b98562', texage=.06, wr=.35, hat=kulah('b89a5a', '1e2a3a', h=.9, jiqqa=JQ), hair=boroda(.13, BLACK, 0, side=.05, mow=.20, tip=(.36, -.10), mothick=.55, dens=.7, curl=.012), eye='brownlight', dress=suk('24406a', '8a7a30', 'e6dec8', fur='3a2a1e', furlen=(.12, .24), stoyka=0, obtach=0))),
}
SVOE = {'r_bak'}   # черты не ослаблять: лицо должно остаться тем же
RYAD = {   # «лица из хлеба» из той же карточки: не правители, роль и возраст прежние
 'p_ge_02': ('ge', 2, 50, 'sly', dict(hsquare=.4, hump=.5, nvol=.3, cbone=.45, chw=.35, jaw=.2, bdown=.2), dict(weight=.55, hair=usy(DBROWN, .55, mow=.36, tip=(.54, -.10), mothick=1.2, stubble=.45, head='mid', hcurl=.03), dress=suk('2a2622', '2a3f66', 'd8ccb2', buttons=GOLD, btop=6.1), pose=dict(yaw=-14, cam=-2, pitch=1, roll=1)), 'courtier'),
 # ART-38: вождь в белой папахе (сидит на лбу, крупный завиток), два безусых юноши с разной костью, писцы с пером за ухом или в складке чалмы
 'p_az_09': ('az', 3, 50, 'firm', dict(hsquare=.35, hwide=.3, cbone=.8, eepi=.35, nflat=.2, **{'cvol-': .35}), dict(weight=.45, hat=dict(papaq(.86, c='cfc8b8', fl=.16, n=60000), z=.36), hair=boroda(.30, BLACK, .4, kind='chin', chinw=.34, side=.06, dens=.75, mow=.30, tip=(.42, -.20), mothick=.8, stubble=.35), dress=suk('4a3a2c', '7a2a22', 'd8ccb2', fur='3a2a1e', furlen=(.12, .25), stoyka=0, obtach=0), pose=dict(yaw=15, cam=1, pitch=2, roll=1)), 'chief'),
 'p_az_25': ('az', 2, 17, 'merry', dict(hround=.55, nshort=.4, nup=.25, nvol=.3, cvol=.55, chw=.3, earw=.5, mw=.3), dict(weight=.5, skin='b98a64', eye='brown', texage=.16, pory=1.0, hat=dict(papaq(.95, c='3b2415', fl=.14), z=.40), hair=dict(c=DBROWN, b=DBROWN, len=0, side=0, mo=0, mow=.24, pushok=1., stubble=0, curl=.008, dens=1., grey=0), dress=suk('2f4a5a', 'a8843a', buttons='8a6a3a', btop=6.5, v=0., stn=.20), pose=dict(yaw=-15, cam=-1, pitch=2, roll=-2)), 'heir'),
 'p_ir_07': ('ir', 2, 20, 'sly', dict(hlong=.45, hnarrow=.3, hump=.55, nlong=.3, cbone=.5, chprom=.4, esc=.3, **{'cvol-': .35}), dict(weight=.25, skin='b88a68', eye='brown', hat=dict(papaq(.62, c='7a6a58', fl=.10), z=.42), hair=usy(BLACK, 0, mow=.2, mothick=.3, stubble=.3, mo=0, tonvis=1), dress=suk('3c2c4c', '94442a', buttons='8a6a3a', btop=6.6, v=0., odin=1), pose=dict(yaw=16, cam=2, pitch=0, roll=2)), 'agent'),
 'p_az_17': ('az', 5, 50, 'sly', dict(hfat=.3, nvol=.5, ebag=.5, cvol=.25, fhh=.25), dict(weight=.6, hat=kulah('c8a860', '5a1a1e', t=5, h=.85, hh=.6, bulk=.9), hair=boroda(.40, DBROWN, .45, side=.2, mow=.26, tip=(.38, -.16)), dress=suk('2a4468', '94442a', buttons='8a6a3a', btop=6.6, v=0., odin=1), pose=dict(yaw=-15, cam=0, pitch=-3, roll=-2)), 'scribe', ('kalam',)),
 'p_ir_04': ('ir', 4, 70, 'proud', dict(hlong=.4, nlong=.35, hump=.5, ndown=.3, cbone=.5, hold=.3, **{'cvol-': .5}), dict(weight=.25, hat=turban('d8ccb2', '2a4a34', 9, .9), hair=boroda(.66, DBROWN, 1., side=.17, dens=.8, mow=.28, tip=(.40, -.2)), dress=suk('2f4a35', '8a6a30', 'd8ccb2', buttons='8a6a3a', btop=6.6, v=0., odin=1, odz=6.79), pose=dict(yaw=15, cam=2, pitch=-2, roll=1)), 'mullah'),
 'p_az_04': ('az', 4, 70, 'proud', dict(hoval=.5, nlong=.35, hump=.4, hold=.4, fhh=.3, **{'cvol-': .45}), dict(weight=.3, hat=dict(_replace=True, k='skull', top='5a2a22', band='3a2018', h=.80, z=.40, rib=1), hair=boroda(.85, DBROWN, 1., side=.2, mow=.3, tip=(.42, -.25)), dress=suk('3a4a3c', '2f5a4a', 'd8ccb2', buttons='8a6a3a', btop=6.6, v=0., odin=1), pose=dict(yaw=-14, cam=-2, pitch=1, roll=-1)), 'scribe', ('kalam_uho',)),
 'p_ru_09': ('ru', 1, 50, 'firm', dict(hround=.35, nvol=.4, nup=.2, cbone=.2, ebag=.4, chw=.3, chcleft=.3), dict(weight=.55, hair=dict(len=0, side=0, mo=0, stubble=.15), pose=dict(yaw=14, cam=2, pitch=1, roll=-1)), 'chief'),
 'p_ru_08': ('ru', 4, 35, 'sly', dict(hump=.45, hoval=.35, esc=.2, cbone=.35, nnarrow=.2, chprom=.25), dict(weight=.3, hair=dict(len=0, side=0, mo=0, stubble=.2), pose=dict(yaw=-15, cam=-2, pitch=1, roll=1)), 'poet'),   # щель рта на старом портрете; после ART-45
}
ID = ('nose/', 'chin/', 'head/', 'LR:cheek/', 'LR:eyes/', 'mouth/', 'forehead/', 'neck/', 'LR:ears/', 'eyebrows/')


LISH = lambda pid: (RYAD.get(pid) or ())[7:] and RYAD[pid][7] or ()


def spec_of(pid):
    from people import spec
    pe, face, y, ex, F, ov, *ro = (P.get(pid) or RYAD[pid]); ro = ro[0] if ro else 'ruler'; C = spec(pid, pe, face, y, ro, ex, ruler=ro == 'ruler', idn=4 if pid in SVOE else 0, **ov); C['v4'] = 1; Q = C['P']
    for k in [k for k in Q if k.startswith(ID) and pid not in SVOE]: Q[k] *= .25   # от основы и выражения остаётся намёк
    for k, v in F.items(): Q[ALIAS[k]] = Q.get(ALIAS[k], 0) + v
    Q.update({'X:eye-left-closure': 0, 'X:eye-right-closure': 0}); Q[ALIAS['hold']] = 0; C['naso'] = 0; C['flush'] = .45
    for k in list(Q):   # косой рот читался гримасой
        if k.startswith(('asym/asym-mouth', 'asym/asym-jaw', 'mouth/mouth-angles')): Q[k] *= .25
    utochnit(C)
    if C['hair'].get('pushok'): C['hair']['stubble'] = 0; C['naso'] = 0; [C['P'].update({k: 0}) for k in ('LR:cheek/cheek-bones-incr', 'LR:cheek/cheek-volume-decr', 'head/head-fat-decr', 'chin/chin-prominent-incr')]; C['P']['chin/chin-width-decr'] = .2   # юноша до двадцати: щёки полные, щетины нет
    brov(C, pid); C['pory'] = ov.get('pory', 1. if y > 30 else .8); C['gaze'] = (0, 0, 0) if ro == 'ruler' else C.get('gaze', (0, 0, 0))   # правитель смотрит прямо
    for k, v in F.items(): C['P'][ALIAS[k]] = max(C['P'].get(ALIAS[k], 0), v)   # усатых не сглаживать под одно лицо
    if F.get('cvol') or F.get('chw') or F.get('hfat'): [C['P'].update({ALIAS[k]: 0}) for k, o in (('cvol-', 'cvol'), ('chw-', 'chw'), ('hthin', 'hfat')) if F.get(o)]
    return C


def poverh(M, z0):
    """Борода ложится поверх ворота: пряди, ушедшие под рубаху, выходят наружу её края."""
    import bpy, numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); ob = [o for o in M.sc.objects if o.name.startswith('robe')][0]; q = ob.evaluated_get(dg).to_mesh(); T = BVHTree.FromPolygons([v.co[:] for v in q.vertices], [f.vertices[:] for f in q.polygons])
    BV = M.BV; n_ = BV[(BV[:, 2] > 6.75) & (BV[:, 2] < 6.95) & (np.hypot(BV[:, 0], BV[:, 1]) < 1.2)]; cx, cy = (n_[:, :2].min(0) + n_[:, :2].max(0)) / 2; N = 120; Z = np.linspace(5.6, z0 - .12, 30); R = np.zeros((30, N))
    for j, z in enumerate(Z):
        for i in range(N): t = 2 * np.pi * i / N; h = T.ray_cast(Vector((cx, cy, z)), Vector((np.cos(t), np.sin(t), 0))); R[j, i] = h[3] if h[0] else 0
    sm = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(np.clip((x - a) / (b - a), 0, 1)); k_ = 0
    for o in M.sc.objects:
        if o.type != 'CURVES' or not o.name.startswith(('beard', 'fuzz')): continue
        a_ = o.data.points if hasattr(o.data, 'points') else None; P = np.zeros(len(a_) * 3, np.float32); a_.foreach_get('position', P); P = P.reshape(-1, 3); d = P[:, :2] - [cx, cy]; r = np.hypot(*d.T); t = np.arctan2(d[:, 1], d[:, 0]) % (2 * np.pi); i = np.round(t / (2 * np.pi) * N).astype(int) % N; j = np.clip(np.round((P[:, 2] - Z[0]) / (Z[-1] - Z[0]) * 29).astype(int), 0, 29)
        rr = R[j, i]; w = sm(z0 + .22, z0 - .06, P[:, 2]) * sm(.25, -.15, P[:, 1]) * (rr > 0) * (P[:, 2] > 5.6); need = rr + .055 + .05 * (np.sin(np.arange(len(P)) // 10 * 12.9) * .5 + .5); g = np.where(w > 0, np.maximum(r, r + (need - r) * w), r); k_ += int((g > r + .002).sum())
        P[:, :2] = [cx, cy] + d * (g / np.maximum(r, 1e-6))[:, None]; a_.foreach_set('position', P.reshape(-1).astype(np.float32)); o.data.update_tag()
    print('борода поверх ворота, точек:', k_, flush=True)


if __name__ == '__main__':
    from mh import WS
    if sys.argv[1] == '--card':
        VID = dict(r_bak='kulah dark', r_kar='black grey', r_qub='low moustache', r_shk='turban brown', r_shr='kulah dark', r_gan='brown moustache', r_eri='turban dark', r_tal='kulah dark', r_urm='furhat brown', p_az_09='low grey', p_az_25='low bare', p_ir_07='low bare', p_az_17='kulah grey', p_ir_04='turban grey', p_az_04='skull grey')   # силуэт шапки и борода: по ним src/faces.js раздаёт лица двору
        import post; from PIL import Image
        D = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); mf = os.path.join(D, 'manifest.json'); E = json.load(open(mf))
        for pid in sys.argv[2:] or [*P, *RYAD]:
            f = f'{WS}/out/{pid}.jpg'
            if not os.path.exists(f): continue
            im = Image.open(f); q = im.width // 160; post.save_card(im.crop((q, q * 5 // 4, im.width - q, im.height - q * 5 // 4)), os.path.join(D, pid + '.jpg'), (300, 375), 86)
            for m in E:
                if m['id'] == pid and pid in RYAD: m['role'] = RYAD[pid][6]
                if m['id'] == pid: m['age'], m['face'] = (P.get(pid) or RYAD[pid])[2], (P.get(pid) or RYAD[pid])[1]; m['expr'] = (P.get(pid) or RYAD[pid])[3]; m.update(dict(zip(('hat', 'beard'), VID[pid].split())) if pid in VID else {})
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    import khan, post
    pid = sys.argv[1]; C = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/{pid}.png'
    M = khan.Man(C, seed).build(); veshi(M, LISH(pid))
    if C['dress'].get('odin') and C['hair'].get('len', 0) > .15:
        try: poverh(M, C['dress'].get('odz', 6.90))
        except Exception as e: print('error poverh', repr(e), flush=True)
    fc = M.shoot(png, *((360, 450, 24) if 'lo' in sys.argv else (720, 900, 40))); post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
