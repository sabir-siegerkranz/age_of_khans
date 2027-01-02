"""ART-53. Четыре молодых лица двора, 22–28 лет: писец и воин Карабаху, писец и бек Гяндже. Основа — praviteli.py, приёмы взгляда и век — praviteli37.py.
KHAN_WS=../ws python molodye53.py p_az_27 [lo] -> ws/out/<id>.jpg ; карточки: molodye53.py --card [ids] ; лист: molodye53.py --list куда.jpg"""
import sys, os, json, time, hashlib
import praviteli as PR
from masters import HERE, boroda, usy, suk, veshi, CVET, BLACK, DBROWN, BROWN
from cast import papaq, kulah, furcap
from people import ALIAS
from praviteli37 import OT, ROV
GOLD = 'c9a24a'
PUSH = lambda c, **k: {**dict(c=c, b=c, len=0, side=0, mo=0, mow=.25, pushok=1., stubble=0, curl=.008, dens=1., grey=0), **k}
UL = {'mouth/mouth-angles-up': .55, 'X:mouth-corner-puller': .18, 'X:mouth-compression': .05}
# id: (народ, лицо, лет, нрав, черты, правки, роль, вещи), затем свои: P мимика и веки, gaze взгляд, brow бровь, tint фон, шапка и борода для раздачи
N = {
 # Карабах, писец: мягкий овал, короткий вздёрнутый нос, большие светлые глаза смотрят в сторону, улыбка, пушок
 'p_az_27': (('az', 6, 24, 'merry', dict(hoval=.45, hround=.25, nshort=.55, nup=.45, nnarrow=.25, esc=.45, cvol=.35, lipl=.35, earw=.45, **{'chw-': .3}), dict(weight=.38, skin='c49a74', eye='brown', hat=kulah('b8863a', '2f4a45', t=6, h=.84, hh=.6, bulk=.9), hair=PUSH('1c130e', pushok=.45), dress=suk('3f5a4a', 'd0b888', buttons='8a6a3a', btop=6.5, v=0., stn=.20), pose=dict(yaw=17, cam=1, pitch=3, roll=4, bot=2.12)), 'scribe', ('kalam',)),
   dict(P={**OT(.10), **UL}, gaze=(4., 0, 1.2), brow=dict(z=.170, arch=.060, pik=1., tilt=-.005, lift=-.02, thick=1.05, len=1.15, x0=.10, x1=.53), tint=(52, 66, 74), vid='kulah bare')),
 # Карабах, воин: широкие скулы, приплюснутый сломанный нос, тяжёлая челюсть, прищур в упор; короткие усы и щетина; рысья шапка с красным верхом
 'p_az_28': (('az', 3, 28, 'firm', dict(hsquare=.75, hwide=.5, cbone=.9, nflat=.35, nwide=.55, nvol=.35, hump=.3, jaw=.35, chw=.7, chcleft=.5, eepi=.3, eup=.2, nkw=.6, **{'esc-': .2}), dict(weight=.5, muscle=1., skin='a87850', eye='brown', hat=papaq(.80, c='5e4028', fl=.16), hair=usy(BLACK, 0, mow=.25, mothick=.6, stubble=.5, tip=(.37, -.05)), dress=suk('6a2420', '3a4a5a', buttons='9a9a94', btop=6.1, edgec='8a8a86', fur='2a1c14', furlen=(.12, .24), stoyka=0, obtach=0), pose=dict(yaw=-13, cam=-3, pitch=2, roll=-3)), 'general'),
   dict(P={'X:eye-left-slit': .14, 'X:eye-right-slit': .14, **ROV}, gaze=(0, 0, 0), brow=dict(z=.108, arch=.020, pik=1.4, tilt=.030, lift=.01, thick=1.35, len=1.2, x0=.09, x1=.53), tint=(84, 62, 42), vid='low moustache')),
 # Гянджа, писец: длинное худое лицо, орлиный нос, впалые щёки, сросшиеся брови, внимательный взгляд вниз вбок; молодая бородка
 'p_ir_14': (('ir', 3, 26, 'sly', dict(hlong=.65, hnarrow=.15, hump=.75, nlong=.45, nnarrow=.35, ndown=.35, chtri=.4, fhh=.3, **{'cvol-': .5, 'mw-': .15}), dict(weight=.18, skin='b88a68', eye='brown', hat={**CVET('2f4668', '6a3a24', 7), 'h': 1.22}, hair=boroda(.15, BLACK, 0, side=.05, kind='chin', chinw=.36, mow=.23, mothick=.55, tip=(.36, -.14), dens=.6), dress=suk('4a3048', '8a6a3c', 'e0d6c0', buttons='8a6a3a', btop=6.1), pose=dict(yaw=-18, cam=-1, pitch=-3, roll=2)), 'scribe', ('kalam',)),
   dict(P={'X:eye-left-closure': .05, 'X:eye-right-closure': .05, **ROV}, gaze=(-3.2, 0, -.6), brow=dict(z=.122, arch=.045, pik=1.3, tilt=.030, lift=-.02, thick=1.0, x0=.04, x1=.50), tint=(92, 74, 46), vid='turban dark')),
 # Гянджа, бек: красивый наследник, прямой греческий нос, ямка на подбородке, зелёные открытые глаза, бровь крылом, тонкие каштановые усы; соболья шапка с синим верхом
 'p_ir_15': (('ir', 1, 22, 'proud', dict(hinv=.45, ngreek=.75, nnarrow=.15, cbone=.5, chprom=.35, chcleft=.3, lipl=.45, lipu=.3, fhh=.1), dict(weight=.4, muscle=.8, skin='c8a080', eye='brown', hat=furcap('3a2618', '24466a', 1.35, jiqqa=dict(z=.55, gem='8a1220', plume=None)), hair=usy(DBROWN, 0, mow=.22, mothick=.45, stubble=.12, tip=(.34, .03)), dress=suk('2a4a5a', '8a2a2a', brocade=('7a2424', 'c09a4a', '24404a'), trim=GOLD, edgec=GOLD, buttons=GOLD, btop=6.1), pose=dict(yaw=14, cam=-4, pitch=5, roll=-2)), 'heir'),
   dict(P={**OT(.34), 'X:mouth-compression': .1}, gaze=(0, 0, .6), brow=dict(z=.140, arch=.050, pik=1.6, tilt=.018, lift=.01, thick=1.0, x0=.10, x1=.53), tint=(70, 44, 42), vid='furhat moustache')),
}

RET = {'p_ir_14': ((340, 28, 394, 50, 62, 0),), 'p_az_27': ((0, 866, 9, 900, 10, 0),)}   # ретушь: шов на макушке колпака и обрывок рукава у края


def spec_of(pid):
    rec, v = N[pid]; PR.RYAD[pid] = rec; C = PR.spec_of(pid); Q = C['P']; F = rec[4]; svoi = {ALIAS[k]: w for k, w in F.items()}
    for k in [k for k in Q if k.startswith(PR.ID) or k.startswith('X:')]: Q[k] = 0 if k.startswith('X:') else Q[k] * .2   # общая лепка безбородых снята: остаются только свои черты
    Q.update(svoi); Q.update(v['P']); Q[ALIAS['ebag']] = 0
    C['gaze'] = v['gaze']; C['brow'] = {'asym': 0, **v['brow']}; C['tint'] = v['tint']; C['naso'] = .5; C['flush'] = .6; C['texage'] = .12 if C['years'] < 25 else .25; C['hair']['stubble'] = rec[5]['hair'].get('stubble', 0)
    C['light'] = {**C.get('light', {}), 'fill': .44, 'ka': 30}; return C


def list_(out):   # четыре новых, под ними 120×150 среди нынешних молодых и двор эталона
    from PIL import Image, ImageOps
    D = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); o = lambda p, s: Image.open(p).convert('RGB').resize(s, 1); W = Image.new('RGB', (1240, 1010), '#1a1410')
    for i, p in enumerate(N):
        q = f'{D}/{p}.jpg'; W.paste(o(q if os.path.exists(q) else f'{os.environ["KHAN_WS"]}/out/{p}.jpg', (300, 375)), (8 + i * 308, 8)); W.paste(o(q if os.path.exists(q) else f'{os.environ["KHAN_WS"]}/out/{p}.jpg', (120, 150)), (8 + i * 124, 391))
    for i, p in enumerate('p_az_07 p_az_16 p_az_20 p_az_25 p_ir_07'.split()): W.paste(o(f'{D}/{p}.jpg', (120, 150)), (540 + i * 124, 391))
    e = Image.open(os.path.join(HERE, '../../../khanates-team/specs/ui/etalon/6-dvor.jpg')).convert('RGB').crop((70, 255, 1170, 640)); W.paste(e.resize((1224, 428), 1), (8, 560)); W.save(out, quality=88)


if __name__ == '__main__':
    from mh import WS
    import post
    if sys.argv[1] == '--list': list_(sys.argv[2]); sys.exit()
    if sys.argv[1] == '--card':
        from PIL import Image
        D = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); mf = os.path.join(D, 'manifest.json'); E = json.load(open(mf))
        for pid in sys.argv[2:] or N:
            im = Image.open(f'{WS}/out/{pid}.jpg'); assert im.width == 720, pid; rec, v = N[pid]
            for x0, y0, x1, y1, dx, dy in RET.get(pid, ()): im.paste(im.crop((x0 + dx, y0 + dy, x1 + dx, y1 + dy)), (x0, y0))
            q = im.width // 160; p = os.path.join(D, pid + '.jpg'); post.save_card(im.crop((q, q * 5 // 4, im.width - q, im.height - q * 5 // 4)), p, (300, 375), 86, 20000); print(pid, os.path.getsize(p))
            m = dict(id=pid, people=rec[0], face=rec[1], age=rec[2], role=rec[6], expr=rec[3], ruler=None, name=None, hat=v['vid'].split()[0], beard=v['vid'].split()[1])
            i = next((i for i, x in enumerate(E) if x['id'] == pid), None)
            if i is None: E.append(m)
            else: E[i] = m
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    import khan
    pid = sys.argv[1]; C = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/{pid}.png'; lo = 'lo' in sys.argv
    M = khan.Man(C, seed).build(); veshi(M, N[pid][0][7] if len(N[pid][0]) > 7 else ())
    if not lo: sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'khanates-team', 'tools')); import metal; metal.vklyuchi(M.sc)
    fc = M.shoot(png, *((360, 450, 24) if lo else (720, 900, 40)))
    post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
