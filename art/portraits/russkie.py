"""ART-45. Русские начальники 1802-1830 без париков. Знание: znaniya/namestnik.md, «Одежда по годам».
KHAN_WS=../ws python russkie.py r_rus_2 [lo] ; серая проба: ser.py russkie r_rus_2 g_rus_1 ; карточки: russkie.py --card"""
import sys, os, time, hashlib, json
from masters import utochnit, brov, HERE
from people import spec, ALIAS
ID = ('nose/', 'chin/', 'head/', 'LR:cheek/', 'LR:eyes/', 'mouth/', 'forehead/', 'neck/', 'LR:ears/', 'eyebrows/')
BRIT = dict(len=0, side=0, mo=0, stubble=.18, wig=False, hdens=1.6, hlen=(.10, .24))
M_ = dict(_replace=True, k='mundir', v4=1, shirt='dedacd', stoyka=0, stgap=.26, stz=7.0, btop=6.3)
P = {   # начальник 1802-1809: сухой, длинное лицо, седеющие короткие волосы; генерал 1810-1830: широкий, бакенбарды, дубовое шитьё
 'r_rus_2': ('ru', 2, 54, 'firm', 'ruler', dict(hlong=.2, hrect=.35, nlong=.3, hump=.5, nnarrow=.25, chprom=.4, fhh=.1, **{'cvol-': .5, 'lipu-': .3}), dict(weight=.3, eye='grey', hat=dict(_replace=True, k='none'), hair=dict(BRIT, c='3a3028', grey=.65, head='short', recede=.16, hcurl=.02, hc='3a3028'), dress=dict(M_, coat='16281e', stc='16281e', thick=0, ordena=((.62, 5.35, .15, '7a1a1e'),)), pose=dict(yaw=-16, cam=-3, pitch=3, roll=0, bot=2.6)), (1802, 1809)),
 'g_rus_1': ('ru', 3, 46, 'firm', 'general', dict(hsquare=.6, hwide=.3, chw=.6, jaw=.35, nwide=.35, nvol=.4, bdown=.5, chcleft=.5, nkw=.5), dict(weight=.62, muscle=1., eye='bluegreen', hat=dict(_replace=True, k='none'), hair=dict(BRIT, c='2c1f16', b='2c1f16', grey=.15, head='short', recede=.03, hcurl=.045, hc='2c1f16'), dress=dict(M_, coat='14261c', stc='7e1b20', oak=1, thick=1, ordena=((.62, 5.35, .17, '2a4a8a'), (.62, 4.9, .11, '7a1a1e'))), pose=dict(yaw=17, cam=3, pitch=2, roll=-1, bot=2.6)), (1802, 1830)),
}


def spec_of(pid):
    pe, face, y, ex, role, F, ov, _ = P[pid]; C = spec(pid, pe, face, y, role, ex, ruler=role == 'ruler', idn=0, **ov); C['v4'] = 1; Q = C['P']
    for k in [k for k in Q if k.startswith(ID)]: Q[k] *= .25
    for k, v in F.items(): Q[ALIAS[k]] = Q.get(ALIAS[k], 0) + v
    utochnit(C); brov(C, pid); C['pory'] = 1.; C['naso'] = .6
    for k, v in F.items(): C['P'][ALIAS[k]] = max(C['P'].get(ALIAS[k], 0), v)
    return C


if __name__ == '__main__':
    from mh import WS
    if sys.argv[1] == '--card':
        import post; from PIL import Image
        D = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); mf = os.path.join(D, 'manifest.json'); E = json.load(open(mf))
        for pid, d in P.items():
            post.save_card(Image.open(f'{WS}/out/{pid}.jpg'), os.path.join(D, pid + '.jpg'), (300, 375), 86)
            nach = d[4] == 'ruler'; E = [m for m in E if m['id'] != pid] + [dict(id=pid, people='ru', face=d[1], age=d[2], role=d[4], expr=d[3], ruler='rus' if nach else None, name='Commander-in-Chief in Georgia' if nach else None, **({} if nach else dict(years=d[7])))]   # начальника игра находит по имени должности, генерала по годам
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    import khan, post
    for pid in [a for a in sys.argv[1:] if a in P]:
        C = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/{pid}.png'
        M = khan.Man(C, seed).build(); fc = M.shoot(png, *((360, 450, 24) if 'lo' in sys.argv else (720, 900, 40))); post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
