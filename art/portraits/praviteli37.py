"""ART-37, десять правителей двумя пятёрками. Кость, борода и шапка — из praviteli.py, здесь взгляд, веки и правки по листу.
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
 # вторая пятёрка. srez: борода подстрижена: (на сколько ниже подбородка, насколько край поднимается к щекам)
 'r_geo': dict(age=53, lid=.02, gaze=(-2.5, 0, .5), srez=(.50, .55), P={**ROV, 'nose/nose-volume-incr': .7, 'nose/nose-scale-horiz-incr': .45, 'nose/nose-point-width-incr': .4}, H=dict(grey=.06, len=.9, side=.6, fork=.5, thin=.1), C=dict(brow=dict(z=.140, arch=.045, pik=1.3, tilt=.022, lift=-.005, thick=1.5))),   # царь: спокойный широкий взгляд мимо, борода лопатой с проседью
 'r_qaj': dict(age=26, P={**OT(.14), **ROV}, gaze=(0, 0, 1.), C=dict(brow=dict(z=.120, arch=.025, pik=1.6, tilt=.030, lift=.045, thick=1.0))),   # молодой: раскосый, открытый, дерзкий
 'r_eri': dict(lid=.10, gaze=(2.6, 0, 0), srez=(.46, .0), P={**ROV, 'nose/nose-hump-incr': .6, 'nose/nose-scale-horiz-decr': .4, 'LR:cheek/cheek-volume-decr': .5}, H=dict(grey=.45, len=.9, side=.13, fork=.36, thin=.93), C=dict(brow=dict(z=.155, arch=.060, pik=1.2, tilt=.020, lift=.0, thick=.8))),   # сейид: тяжёлое веко, бровь дугой, борода ровно срезана
 'r_tal': dict(lid=.07, gaze=(-2.6, 0, 0), light=dict(key=1750, kel=14, ka=26, fill=.42), srez=(.22, .35), P=ROV, H=dict(len=.6, side=.45, fork=.45, thin=0, curl=.05), C=dict(brow=dict(z=.112, arch=.030, pik=1.2, tilt=.010, lift=-.03, thick=1.5, x0=.035))),   # хитрец: прищур вбок, сросшиеся брови, борода шаром
 'r_urm': dict(P={**OT(.10), **ROV}, srez=(.0, .30), H=dict(len=.3, side=.16, fork=.45, c='43200f', b='43200f'), C=dict(brow=dict(z=.105, arch=.040, pik=1.7, tilt=.045, lift=.02, thick=1.2))),   # рубака: в упор, бровь вниз к переносице, рыжий
 'r_gan': dict(lid=.13, gaze=(0, 0, -.6), P=ROV, C=dict(brow=dict(z=.105, arch=.018, pik=1.3, tilt=.030, lift=-.005, thick=1.05, len=1.3))),                                                       # тяжёлые веки, сверху вниз
}
VID = dict(r_kar='black grey', r_qub='low moustache', r_shk='turban brown', r_shr='kulah dark', r_gan='brown moustache', r_eri='turban grey', r_tal='kulah dark', r_urm='furhat brown')


for _p, _v in V.items():
    if 'age' in _v: PR.P[_p] = PR.P[_p][:2] + (_v['age'],) + PR.P[_p][3:]   # возраст 1748 года из src/data.js


def strizhka(khan):   # волос не длиннее среза: низ бороды плотный и ровный, а не редкая острая прядь
    H0 = khan.Man.hairs; import numpy as np

    def hairs(self, name, pt, dr, Ln, *a, **k):
        q = self.C['hair'].get('srez')
        if q and name == 'beard':
            cut = self.chin - q[0] + q[1] * (pt[:, 0] / .5) ** 2; do = np.maximum(pt[:, 2] - cut, .05)
            Ln = np.minimum(np.maximum(Ln, .8 * self.C['hair']['len'] * np.exp(-(pt[:, 0] / .6) ** 4)), do * self.rng.uniform(.86, 1.06, len(Ln)))
        return H0(self, name, pt, dr, Ln, *a, **k)
    khan.Man.hairs = hairs


def spec_of(pid):
    C = PR.spec_of(pid); v = V[pid]; C['hair'].update(v.get('H', {})); C['hair'].update({'srez': v['srez']} if 'srez' in v else {}); Q = C['P']
    for k, w in v.get('P', {}).items(): Q[k] = w
    if 'lid' in v: Q.update({'X:eye-left-closure': v['lid'], 'X:eye-right-closure': v['lid']})
    if 'gaze' in v: C['gaze'] = v['gaze']
    for k, w in v.get('C', {}).items():
        if k == 'jiqqa': C['hat'] = {**C['hat'], 'jiqqa': {**C['hat']['jiqqa'], **w}}; continue   # перо уходило за край
        if isinstance(w, dict) and isinstance(C.get(k), dict): C[k] = {**C[k], **w}
        else: C[k] = w
    C['light'] = {**C.get('light', {}), **v.get('light', {})}; C['light']['fill'] = max(.30, C['light'].get('fill', .2))   # дальняя щека не в тени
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
                if m['id'] == pid: m['age'], m['face'], m['expr'] = PR.P[pid][2], PR.P[pid][1], PR.P[pid][3]; m.update(zip(('hat', 'beard'), VID.get(pid, '').split()))
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    import khan; strizhka(khan)
    pid = sys.argv[1]; C = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/{pid}.png'
    lo = 'lo' in sys.argv; M = khan.Man(C, seed).build()
    if not lo:   # на черновике Metal не даёт выигрыша, на чистовой включён; METAL=0 возвращает процессор
        sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'khanates-team', 'tools')); import metal; metal.vklyuchi(M.sc)
    fc = M.shoot(png, *((360, 450, 24) if lo else (720, 900, 40)))
    post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
