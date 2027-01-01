"""ART-55. Тот же человек через четверть века: голова, нос, глаза, шапка и поворот прежние; борода седая, веки ниже, кожа темнее, сукно строже.
Рецепты первых портретов лежат в starshie.json: их взяли из a4726fc1 и a6c78657, по нынешнему cast.py выходят другие люди.
KHAN_WS=../ws python starshie.py p_az_31 [lo] -> ws/out/<id>.jpg ; карточки: starshie.py --card [ids]"""
import sys, os, json, time, hashlib, copy
from masters import utochnit, suk, HERE
from people import ALIAS
# новый id: (чей портрет, лет, шапка и борода для раздачи, борода, сукно)
S = {
 'p_az_31': ('p_az_08', 64, 'low grey', dict(len=.24, grey=.80, thin=.6), suk('33283e', '35522f', 'd8ccb2')),
 'p_ir_17': ('p_ir_12', 64, 'kulah grey', dict(len=.30, grey=.85, thin=.6), suk('22333f', '5e1e26', 'd8ccb2', fur='4a3222', furlen=(.12, .25), stoyka=0, obtach=0)),
 'p_az_32': ('p_az_01', 64, 'black grey', dict(len=.36, grey=.75, thin=.6), suk('1f3835', '2a4c40', 'd0c4aa')),
 'p_ir_18': ('p_ir_03', 64, 'kulah moustache', dict(len=0, grey=.85, stubble=.45), suk('1f3a36', '38572f', 'c8bca0', fur='5e3c22', furlen=(.12, .25), stoyka=0, obtach=0)),
 'p_az_33': ('p_az_22', 70, 'low moustache', dict(len=0, grey=1., stubble=.4), suk('332a24', '661f27', 'c8bca0', fur='3a2f26', furlen=(.14, .28), stoyka=0, obtach=0)),
 'p_az_34': ('p_az_14', 64, 'black grey', dict(len=.34, grey=.80, thin=.6), suk('1b1d22', '521a1c', 'd0c4aa', buttons='8a6a3a')),
}


def ishod(src):
    if src == 'p_az_14': import court5; return court5.spec_of(src)
    return json.load(open(os.path.join(HERE, 'starshie.json')))[src]


def spec_of(pid):
    src, y, _, hr, dr = S[pid]; C = copy.deepcopy(ishod(src)); y0 = C['years']; Q = C['P']; C.update(id=pid, years=y, v4=1)
    a0, a1 = max(0, (y0 - 22) / 50), .62 + .012 * (y - 60)   # доля старика: больше — и голова уже другая
    for k in [k for k in Q if k.startswith('macrodetails/') and '-young' in k]: d = Q[k] * (1 - (1 - a1) / (1 - a0)); Q[k] -= d; o = k.replace('-young', '-old'); Q[o] = Q.get(o, 0) + d
    for k, v in (('ebag', .55), ('efold', .40), ('cvol-', .35), ('earw', .2), ('nlong', .12)): Q[ALIAS[k]] = max(Q.get(ALIAS[k], 0), v) if k != 'nlong' else Q.get(ALIAS[k], 0) + v
    Q[ALIAS['hold']] = 0
    face = dict(Q); utochnit(C)   # кожа и волос новые, а черты лица свои: не сужать и не скулить
    C['P'] = {k: v for k, v in face.items() if k in C['P'] or not k.startswith('asym/')}
    C['P'].update({'X:eye-left-closure': .10, 'X:eye-right-closure': .10}); C['P']['X:mouth-compression'] = C['P'].get('X:mouth-compression', 0) * .3
    for k in list(C['P']):
        if k.startswith('asym/asym-mouth') or k.startswith('asym/asym-eye'): C['P'][k] *= .4
    C.update(naso=0, nosok=.8, flush=.4, wr=1.1, pory=1., texage=.95, age=.85); H = C['hair']; H.update({k: v for k, v in hr.items()}); H['browgrey'] = .8; H['mothick'] = H.get('mothick', 1.) * .9
    if H['len']: H['cheek'] = max(H.get('cheek', 0), .05)
    r = lambda h: ''.join('%02x' % int(int(h[i:i + 2], 16) * k) for i, k in ((0, .93), (2, .88), (4, .84))); C['skin'] = r(C['skin'])
    C['dress'] = {k: v for k, v in dr.items() if k != '_replace'}; return C


if __name__ == '__main__':
    from mh import WS
    if sys.argv[1] == '--card':
        import post; from PIL import Image
        D = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); mf = os.path.join(D, 'manifest.json'); E = json.load(open(mf))
        for pid in sys.argv[2:] or S:
            f = f'{WS}/out/{pid}.jpg'
            if not os.path.exists(f): continue
            im = Image.open(f); q = im.width // 160; p = os.path.join(D, pid + '.jpg'); post.save_card(im.crop((q, q * 5 // 4, im.width - q, im.height - q * 5 // 4)), p, (300, 375), 84); src, y, vid, *_ = S[pid]
            E = [m for m in E if m['id'] != pid]; m = dict(next(m for m in E if m['id'] == src)); m.update(id=pid, age=y, hat=vid.split()[0], beard=vid.split()[1]); E.append(m); print(pid, os.path.getsize(p), 'байт')
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    import khan, post
    pid = sys.argv[1]; C = spec_of(pid); seed = int(hashlib.md5(S[pid][0].encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/{pid}.png'; M = khan.Man(C, seed).build()
    fc = M.shoot(png, *((360, 450, 24) if 'lo' in sys.argv else (720, 900, 40))); post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
