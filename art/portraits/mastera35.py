"""ART-35. Шесть пришлых мастеров, по одному лицу на ремесло. Вещи и наряды — masters.py, приём «свои черты, взгляд, веки, бровь» — molodye53.py; астролябия своя.
KHAN_WS=../ws python mastera35.py m_dervis_1 [lo] -> ws/out/<id>.jpg ; карточки: mastera35.py --card [ids] ; лист: mastera35.py --list куда.jpg"""
import sys, os, json, time, hashlib, math, inspect
import numpy as np
import masters as MS, molodye53 as M5
from masters import HERE, boroda, usy, suk, VOYLOK, CHALMA, PLOSK, CVET, R, BLACK, DBROWN, BROWN
from praviteli37 import OT, ROV
SMILE = {'mouth/mouth-angles-up': .75, 'X:mouth-corner-puller': .30, 'LR:cheek/cheek-trans-up': .4}
# id: ((народ, лицо, лет, нрав, черты, правки, роль, вещи), свои: P мимика и веки, gaze взгляд, brow бровь, tint фон, H волосы, C прочее)
N = {
 # дервиш: обожжён солнцем, худой, горбатый нос, распахнутые глаза смотрят сквозь тебя, чёрная грива с сединой, кяшкюль, топорик
 'm_dervis_1': (('az', 1, 48, 'pious', dict(hlong=.45, hnarrow=.25, hump=.9, nlong=.35, cbone=.9, esc=.55, eh2=.35, fhh=.2, **{'cvol-': .8}), dict(weight=.08, skin='8a5c3e', eye='brown', hat=VOYLOK('c8b48a', '3a5a44', 1.1), hair=boroda(.75, BLACK, .22, side=.16, curl=.04, dens=.9, head='long', hcurl=.055), dress=suk('5e4a34', '7a6a4c', 'b8a988', open=.36), pose=dict(yaw=15, cam=-2, pitch=3, roll=-3, bot=2.6)), 'poet', ('zaplaty', 'kyashkul', 'tabarzin')),
   dict(P={**OT(.34), **ROV}, gaze=(0, 0, 1.0), brow=dict(z=.135, arch=.040, pik=1.3, tilt=.010, lift=.0, thick=1.35, len=1.5, x0=.07, x1=.54), tint=(44, 62, 50))),
 # ашуг: широкое румяное лицо, нос картошкой, смеющиеся щёлки, усы крыльями, мохнатая бурая папаха, саз за плечом
 'm_asiq_1': (('az', 5, 42, 'merry', dict(hround=.6, hwide=.3, nvol=.8, nshort=.35, ntipw=.6, nup=.2, cvol=.7, chw=.4, mw=.5, earw=.3, **{'esc-': .1}), dict(weight=.7, skin='c08a66', eye='brownlight', hat=R(k='papaq', h=.85, c='5a4632', fl=.14, taper=0, z=.45, tilt=-11), hair=usy(DBROWN, .06, mow=.34, tip=(.56, .20), mothick=1.05, stubble=.3, curl=.03), dress=suk('7a2a22', '26424a', buttons='b98c3e', btop=6.1, trim='b98c3e', edgec='b98c3e'), pose=dict(yaw=-17, cam=-3, pitch=4, roll=-5, bot=2.6)), 'poet', ('saz',)),
   dict(P={**SMILE, **OT(.16)}, gaze=(0, 0, .4), brow=dict(z=.185, arch=.060, pik=1.3, tilt=.020, lift=.0, thick=1.3, len=1.3, x0=.11, x1=.53), tint=(50, 72, 82))),
 # ханенде: холёный городской красавец, гладкие щёки, полные губы, прямой нос, тонкие усики; бровь вверх, взгляд вверх; гавал у щеки, шёлк с золотом, высокая чёрная папаха
 'm_xanende_1': (('az', 2, 31, 'proud', dict(hoval=.5, ngreek=.7, nnarrow=.2, lipl=.8, lipu=.6, chcleft=.3, cvol=.25, esc=.35, **{'mw-': .15}), dict(weight=.5, skin='d2a686', eye='green', hat=R(k='papaq', h=1.2, c='17120f', fl=.0, taper=.16, z=.44, tilt=-9), hair=usy(BLACK, 0, mow=.22, tip=(.36, .03), mothick=.55, stubble=.08), dress=suk('5a2050', 'c8a45a', 'e8e0cc', silk=1, buttons='c9a24a', btop=6.38, bstep=.15, bsize=.028, trim='c9a24a', edgec='c9a24a'), pose=dict(yaw=17, cam=3, pitch=7, roll=-7, bot=2.6)), 'poet', ('gaval',)),
   dict(P={**OT(.10), 'X:eyebrows-left-up': .3, 'X:eyebrows-right-up': .3, 'X:eyebrows-left-inner-up': .25, 'X:eyebrows-right-inner-up': .25}, gaze=(3., 0, .8), brow=dict(z=.175, arch=.060, pik=1.2, tilt=-.005, lift=-.01, thick=.95, x0=.11, x1=.52), tint=(72, 46, 74))),
 # ахунд: тяжёлое квадратное лицо, мясистый нос, сросшиеся низкие брови, строгий взгляд в упор, широкая чёрная с проседью борода; огромная белая чалма, чётки
 'm_axund_1': (('az', 5, 57, 'firm', dict(hsquare=.8, hwide=.45, nvol=.7, nwide=.5, ndown=.3, nlong=.2, bdown=.35, cbone=.3, nkw=.4, **{'lipu-': .3}), dict(weight=.8, skin='b88a68', eye='brown', hat=CHALMA('ece6d8', 11, 1.5), hair=boroda(.85, BLACK, .30, side=.34, curl=.02, mow=.34), dress=suk('2a2622', 'd0c6ae', 'e8e4d8', open=.50), pose=dict(yaw=-11, cam=2, pitch=-2, roll=0, bot=2.5)), 'mullah', ('chetki',)),
   dict(P={'X:eye-left-closure': .04, 'X:eye-right-closure': .04, **ROV, 'X:eyebrows-left-down': .6, 'X:eyebrows-right-down': .6}, gaze=(0, 0, 0), brow=dict(z=.105, arch=.022, pik=1.3, tilt=.040, lift=.0, thick=1.6, len=1.5, x0=.05, x1=.54), tint=(84, 52, 44))),
 # каллиграф: узкое бледное лицо, длинный тонкий нос, веки опущены на строку, острая бородка; бирюзовая чалма, калам, лист, пенал
 'm_xettat_1': (('az', 4, 34, 'tired', dict(hlong=.5, hinv=.5, nlong=.5, nnarrow=.5, ndown=.2, chtri=.5, lipl=.2, earw=.35, **{'cvol-': .3, 'mw-': .3}), dict(weight=.15, skin='d0a888', eye='brown', hat=CVET('4a7e84', '7a2b2e', 7), hair=boroda(.26, DBROWN, 0, side=.04, kind='chin', chinw=.30, mow=.22, mothick=.5, tip=(.33, -.12), dens=.8), dress=suk('3a4a6a', 'b8a478', 'e4dcc8'), pose=dict(yaw=17, cam=1, pitch=-6, roll=4, bot=2.6)), 'scribe', ('kalam', 'list', 'qelemdan')),
   dict(P={'X:eye-left-closure': .06, 'X:eye-right-closure': .06}, gaze=(-1., 0, -3.), brow=dict(z=.155, arch=.048, pik=1.1, tilt=.0, lift=-.02, thick=.7, x0=.11, x1=.50), tint=(88, 70, 42))),
 # учёный: сухой старик, высокий лоб, крючковатый нос, одна бровь любопытно выше, живые глаза за очками, белая борода клином; астролябия на цепи
 'm_alim_1': (('az', 6, 69, 'sly', dict(hrect=.3, hnarrow=.35, fhh=.6, nconv=.6, ndown=.7, ntipw=.3, earw=.5, eh2=.3, **{'cvol-': .7}), dict(weight=.25, skin='c89a7a', eye='grey', hat=PLOSK('d8ccb2', '24466a'), hair=boroda(.62, DBROWN, .97, side=.07, kind='chin', chinw=.42, mow=.28, mothick=1.1, tip=(.42, -.10)), dress=suk('24466a', '8a6a3c', 'e4dcc8', fur='3a2a1e', furlen=(.10, .22), stoyka=0, obtach=0), pose=dict(yaw=-15, cam=3, pitch=-3, roll=3, bot=2.6)), 'scribe', ('ochki', 'astro')),
   dict(P={**OT(.28), **{k: w * .5 for k, w in SMILE.items()}, 'X:eyebrows-left-up': .5, 'X:eyebrows-right-up': .2}, gaze=(0, 0, .6), brow=dict(z=.170, arch=.060, pik=1.2, tilt=.0, lift=-.02, thick=1.2, len=1.7, x0=.10, x1=.52), tint=(48, 60, 84), C=dict(texage=.8))),
}
VID = dict(m_asiq_1='brown', m_xettat_1='turban', m_xanende_1='black', m_axund_1='turban', m_alim_1='kavuk', m_dervis_1='kulah')
M5.N.update(N)
# гавал выше, у щеки певца: только место круга, сам он из masters.py
_s = inspect.getsource(MS.veshi); _a = "c = np.array([s * 1.12, -1.62, 5.58])"; assert _a in _s
_b = "c = np.array([-s * .92, -1.75, 5.80])"; assert _b in _s   # кяшкюль целиком в кадре
exec(_s.replace(_a, "c = np.array([s * 1.20, -1.75, 6.02])").replace(_b, "c = np.array([-s * .92, -1.75, 6.02])"), MS.__dict__)


def spec_of(pid):
    C = M5.spec_of(pid); rec, v = N[pid]; h = rec[5]['hair']; y = rec[2]
    if 'head' in h: C['hair']['head'] = h['head']
    if y > 40 and h.get('len', 0) > .25 and h.get('kind') != 'chin': C['hair']['cheek'] = .09
    C['texage'] = .3 if y < 45 else .55; C.update(v.get('C', {})); return C


def astro(M):   # астролябия на цепи у груди: латунный круг со шкалой, сетка звёзд, линейка, кольцо
    from mh import lin, mesh
    from hats import tube, ball
    s = 1 if M.C['pose']['yaw'] > 0 else -1; c = np.array([-s * .98, -1.72, 5.90]); r = .50; g = M.mat('lat2', lin('c0923c'), .34, Metallic=.9); d = M.mat('lat3', lin('5a3c16'), .5, Metallic=.8); A = np.linspace(0, 2 * math.pi, 73)[:-1]
    o = lambda x, z, y=0: tuple(c + np.array([x, y, z])); K = lambda R_, x=0, z=0, y=0: [o(x + R_ * math.cos(a), z + R_ * math.sin(a), y) for a in A]
    m, _ = mesh('astro', np.array([o(0, 0)] + K(r)), [[0, 1 + i, 1 + (i + 1) % 72] for i in range(72)]); m.data.materials.append(d)
    tube(M, K(r), .045, g, True, rigid=None); tube(M, K(r * .80, y=-.02), .014, g, True, rigid=None); tube(M, K(r * .48, 0, r * .26, -.04), .026, g, True, rigid=None); tube(M, K(r * .24, y=-.03), .014, g, True, rigid=None)
    for i in range(36): a = i / 36 * 2 * math.pi; tube(M, [o(r * .82 * math.cos(a), r * .82 * math.sin(a), -.02), o(r * .95 * math.cos(a), r * .95 * math.sin(a), -.02)], .007, g, rigid=None)
    a = .9; tube(M, [o(-r * .92 * math.cos(a), -r * .92 * math.sin(a), -.07), o(r * .92 * math.cos(a), r * .92 * math.sin(a), -.07)], .030, g, rigid=None); ball(M, o(0, 0, -.08), .05, g, (1, 1, 1), None)
    ball(M, o(0, r + .07), .085, g, (1.3, .5, 1), None); tube(M, [o(.085 * math.cos(q), r + .21 + .085 * math.sin(q)) for q in A[::4]], .018, g, True, rigid=None)
    A0 = np.array(o(0, r + .29))
    for e in (-.30, .30):
        B0 = np.array([c[0] + e, -.7, 6.85])
        for i in range(12): p = A0 + (B0 - A0) * i / 12; u = i % 2; tube(M, [tuple(p + np.array([.032 * math.cos(q) * (1 - u), .032 * math.cos(q) * u, .05 * math.sin(q)])) for q in np.linspace(0, 6.28, 12)[:-1]], .010, g, True, rigid=None)


def list_(out, hi=True):   # шестеро, под ними 120×150 рядом с обычными лицами двора и двор эталона
    from PIL import Image
    D = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); W = Image.new('RGB', (1560, 950), '#1a1410')
    def o(p, s): q = f'{os.environ["KHAN_WS"]}/out/{p}.jpg' if p in N and not hi else f'{D}/{p}.jpg'; return Image.open(q).convert('RGB').resize(s, 1)
    for i, p in enumerate(N): W.paste(o(p, (250, 312)), (8 + i * 258, 8)); W.paste(o(p, (120, 150)), (8 + i * 126, 330))
    for i, p in enumerate('p_az_04 p_az_27 p_ir_14 p_az_28 p_az_17 p_az_09'.split()): W.paste(o(p, (120, 150)), (800 + i * 126, 330))
    e = Image.open(os.path.join(HERE, '../../../khanates-team/specs/ui/etalon/6-dvor.jpg')).convert('RGB').crop((70, 255, 1170, 640)); W.paste(e.resize((1257, 440), 1), (150, 495)); W.save(out, quality=88)


if __name__ == '__main__':
    from mh import WS
    import post
    if sys.argv[1] == '--list': list_(sys.argv[2], 'lo' not in sys.argv); sys.exit()
    if sys.argv[1] == '--card':
        from PIL import Image
        D = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); mf = os.path.join(D, 'manifest.json'); E = json.load(open(mf))
        for pid in sys.argv[2:] or N:
            im = Image.open(f'{WS}/out/{pid}.jpg'); assert im.width == 720, pid; rec = N[pid][0]; q = im.width // 160
            if pid == 'm_xettat_1': im.paste(im.crop((640, 732, 675, 772)).resize((40, 40)), (680, 732))   # обрывок подкладки у края рукава
            p = os.path.join(D, pid + '.jpg')
            post.save_card(im.crop((q, q * 5 // 4, im.width - q, im.height - q * 5 // 4)), p, (300, 375), 86, 20000); print(pid, os.path.getsize(p))
            m = dict(id=pid, people=rec[0], face=rec[1], age=rec[2], role=pid.split('_')[1], expr=rec[3], ruler=None, name=None, hat=VID[pid]); i = next((i for i, x in enumerate(E) if x['id'] == pid), None)
            if i is None: E.append(m)
            else: E[i] = m
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    import khan
    pid = sys.argv[1]; C = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/{pid}.png'; lo = 'lo' in sys.argv; L = N[pid][0][7]
    M = khan.Man(C, seed).build(); MS.veshi(M, L)
    if 'astro' in L: astro(M)
    if not lo: sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'khanates-team', 'tools')); import metal; metal.vklyuchi(M.sc)
    fc = M.shoot(png, *((360, 450, 24) if lo else (720, 900, 40)))
    post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
