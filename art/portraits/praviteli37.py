"""ART-37, первая пятёрка: Карабах, Куба, Шеки, Ширван, Гянджа. Кость, борода и шапка — из praviteli.py, здесь взгляд, веки и правки по листу.
KHAN_WS=../ws python praviteli37.py r_kar [lo] -> ws/out/<id>.jpg ; карточка: praviteli37.py --card [ids]"""
import sys, os, json, time, hashlib
import praviteli as PR
from masters import HERE
# id: (closure века: плюс прикрыто, минус распахнуто; взгляд; добавка к чертам; правки spec)
OT = lambda w: {'X:eye-left-opened-up': w, 'X:eye-right-opened-up': w}   # веки распахнуты
ROV = {'X:eyebrows-left-inner-up': 0, 'X:eyebrows-right-inner-up': 0, 'X:eyebrows-left-down': .35, 'X:eyebrows-right-down': .35}   # без жалобной складки
V = {
 'r_kar': dict(lid=.05, P=ROV, C=dict(brow=dict(z=.118, arch=.040, pik=1.6, tilt=.028, lift=.0, thick=1.15))),   # орёл: бровь изломом, внутренний край ниже, смотрит в упор
 'r_qub': dict(lid=0, gaze=(3.5, 0, .8), C=dict(brow=dict(thick=1.25))),                       # спокойный и гордый, смотрит мимо
 'r_shk': dict(P={**OT(.22), **ROV}, C=dict(brow=dict(z=.112, arch=.030, pik=1.5, tilt=.040, lift=.005, thick=.95, len=1.2))),                                        # распахнутый дерзкий взгляд
 'r_shr': dict(lid=.10, gaze=(-4., 0, 0), C=dict(brow=dict(thick=.75, arch=.05, lift=.0), jiqqa=dict(size=.8))),      # прищур купца, глаза вбок
 'r_gan': dict(lid=.13, gaze=(0, 0, -.6), P=ROV, C=dict(brow=dict(z=.105, arch=.018, pik=1.3, tilt=.030, lift=-.005, thick=1.05, len=1.3))),                                                       # тяжёлые веки, сверху вниз
}
VID = dict(r_kar='black grey', r_qub='low moustache', r_shk='turban brown', r_shr='kulah dark', r_gan='brown moustache')


def spec_of(pid):
    C = PR.spec_of(pid); v = V[pid]; Q = C['P']
    for k, w in v.get('P', {}).items(): Q[k] = w
    if 'lid' in v: Q.update({'X:eye-left-closure': v['lid'], 'X:eye-right-closure': v['lid']})
    if 'gaze' in v: C['gaze'] = v['gaze']
    for k, w in v.get('C', {}).items():
        if k == 'jiqqa': C['hat'] = {**C['hat'], 'jiqqa': {**C['hat']['jiqqa'], **w}}; continue   # перо уходило за край
        if isinstance(w, dict) and isinstance(C.get(k), dict): C[k] = {**C[k], **w}
        else: C[k] = w
    C['light'] = {**C.get('light', {}), 'fill': max(.30, C.get('light', {}).get('fill', .2))}   # дальняя щека не в тени
    return C


if __name__ == '__main__':
    from mh import WS
    import post
    if sys.argv[1] == '--card':
        from PIL import Image
        D = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); mf = os.path.join(D, 'manifest.json'); E = json.load(open(mf))
        for pid in sys.argv[2:] or V:
            im = Image.open(f'{WS}/out/{pid}.jpg'); assert im.width == 720, pid
            q = im.width // 160; post.save_card(im.crop((q, q * 5 // 4, im.width - q, im.height - q * 5 // 4)), os.path.join(D, pid + '.jpg'), (300, 375), 86, 20000)
            for m in E:
                if m['id'] == pid: m['age'], m['face'], m['expr'] = PR.P[pid][2], PR.P[pid][1], PR.P[pid][3]; m.update(zip(('hat', 'beard'), VID[pid].split()))
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    import khan
    pid = sys.argv[1]; C = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/{pid}.png'
    lo = 'lo' in sys.argv; M = khan.Man(C, seed).build()
    if not lo:   # на черновике Metal не даёт выигрыша, на чистовой включён; METAL=0 возвращает процессор
        sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'khanates-team', 'tools')); import metal; metal.vklyuchi(M.sc)
    fc = M.shoot(png, *((360, 450, 24) if lo else (720, 900, 40)))
    post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
