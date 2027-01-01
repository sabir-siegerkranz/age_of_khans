"""ART-46. Дети: до 6 лет (k_<народ>_n) и от 6 до 13 (b_<народ>_n); 12-летние c_* остаются для 13-15. Лица из детских целей MakeHuman.
KHAN_WS=../ws python deti.py b_az_1 [lo|ser] -> ws/out/<id>.jpg (ser: серая проба лучами за секунды) ; --card [ids]: карточки и запись в manifest"""
import sys, os, time, hashlib, json
import numpy as np
from people import spec, ALIAS, FACES, BLACK, DBROWN, BROWN, LBROWN
from masters import HERE, suk
SKULL = lambda top, band='b98c3e', h=.92: dict(_replace=True, k='skull', top=top, band=band, h=h, z=.5)
BARE = dict(_replace=True, k='none')
# id: (народ, основа, лет на вид, доля младенца, выражение, черты, шапка, волосы, ткани: кафтан, рубаха, поворот)
D = {
 'k_az_1': ('az', 2, 3, .6, 'merry', dict(hround=.3, cvol=.3), BARE, dict(c=BROWN), ('7a2a2a', 'd8ccb2'), -12),
 'k_az_2': ('az', 4, 4, .45, 'firm', dict(esc=.3, hoval=.2), SKULL('2a3a5a'), dict(c=BLACK), ('3a5a3a', 'd8ccb2'), 13),
 'k_ir_1': ('ir', 1, 3, .55, 'firm', dict(esc=.3), SKULL('6a4a1e'), dict(c=BLACK), ('4a3a6a', 'd8ccb2'), 12),
 'k_ge_1': ('ge', 2, 4, .5, 'merry', dict(hround=.2), BARE, dict(c=DBROWN, hcurl=.03), ('2a3a5a', 'e0d8c8'), -13),
 'k_dg_1': ('dg', 2, 4, .5, 'firm', dict(chprom=.2), BARE, dict(c=LBROWN), ('5a4a3a', 'd8ccb2'), 12),
 'k_st_1': ('st', 1, 3, .55, 'merry', dict(cvol=.4, eepi=.4, hround=.4), BARE, dict(c=BLACK), ('8a3a2a', 'd8ccb2'), -12),
 'b_az_1': ('az', 1, 9, .0, 'firm', dict(nlong=.15, hoval=.3, cbone=.2), SKULL('5a1a1e'), dict(c=BLACK), ('24406a', 'd8ccb2'), 14),
 'b_az_2': ('az', 2, 8, .15, 'merry', dict(hround=.35, nup=.3, earw=.5), BARE, dict(c=BROWN), ('7a5a2a', 'd8ccb2'), -14),
 'b_ir_1': ('ir', 2, 9, .0, 'sly', dict(esc=.3, hlong=.2), SKULL('1e3a2a'), dict(c=BLACK), ('6a2a2a', 'd8ccb2'), -13),
 'b_ge_1': ('ge', 1, 9, .0, 'proud', dict(hoval=.3, ngreek=.3), BARE, dict(c=DBROWN, hcurl=.035), ('5a1a2e', 'e0d8c8'), 14),
 'b_dg_1': ('dg', 1, 9, .0, 'firm', dict(hsquare=.3, chprom=.3), dict(_replace=True, k='papaq', h=.62, c='4a3a2c', fl=.1, z=.5), dict(c=BROWN), ('3a3a34', 'd8ccb2'), -14),
 'b_st_1': ('st', 2, 9, .05, 'firm', dict(eepi=.4, cbone=.3, hwide=.2), dict(_replace=True, k='furhat', c='5a3a22', top='2a4a45', h=.6, z=.47), dict(c=BLACK), ('5a3820', 'd8ccb2'), 13),
}


def spec_of(pid):
    pe, face, y, t, ex, F, hat, hair, (coat, shirt), yaw = D[pid]
    sg = 1 if yaw > 0 else -1
    C = spec(pid, pe, face, 12, 'child', ex, ruler=False, idn=0, hat=hat, pose=dict(yaw=yaw, cam=yaw - 11 * sg, pitch=1, roll=sg * 1.5, el=1),
             hair=dict(hair, grey=0, head='short' if hat['k'] == 'none' else 'temples', hdens=1.5, recede=-.12), dress=suk(coat, shirt, shirt, fur=None, brocade=None, shirt_top=7.02 if y < 6 else 6.9, stz=6.98 if y < 6 else 6.9))
    eth = {}   # у африканской детской цели шов вокруг лица и рта не сходится: её доля отдана кавказской
    for e, v in FACES[pe][face - 1][1].items(): e = 'caucasian' if e == 'african' else e; eth[e] = eth.get(e, 0) + v
    P = {k: v for k, v in C['P'].items() if k.startswith('X:')}
    for k in P: P[k] *= .7
    for kind, w in (('child', 1 - t), ('baby', t)):
        for e, v in eth.items(): P[f'macrodetails/{e}-male-{kind}'] = v * w
        P[f'macrodetails/universal-male-{kind}-averagemuscle-averageweight'] = w
    for k, v in F.items(): P[ALIAS[k]] = P.get(ALIAS[k], 0) + v
    C.update(P=P, kid=1, nosz=.33 - .13 * t, rotz=.63 - .2 * t, years=y, age=0., texage=0., naso=0, wr=0, flush=.9, soft=.6, bezrta=1, role='child'); C['hair'].update(len=0, side=0, mo=0, stubble=0)
    C['brow'].update(x1=.47, thick=.62, tilt=min(.02, C['brow'].get('tilt', 0))); C['gaze'] = (0, 0, 0); return C


def seraya(M, out, w=288, h=360):   # серая проба: видно форму, посадку шапки и ворота; волос нет
    import bpy; from mathutils import Vector; from PIL import Image; import math
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); top, bot = M.frame(); cp = M.camera_pos(); D_ = 14.
    hx = M.pose(np.array([[0, -.45, M.ez]]), True)[0]; aim = np.array([hx[0] * .75, -.45, (top + bot) / 2]); cp[2] = aim[2]; f = (aim - cp) / np.linalg.norm(aim - cp); r = np.cross(f, [0, 0, 1]); r /= np.linalg.norm(r); u = np.cross(r, f); k = (top - bot) / h
    A = np.zeros((h, w, 3), np.uint8) + 30; L = np.array([-.5, -.7, .5]); L /= np.linalg.norm(L)
    for j in range(h):
        for i in range(w):
            d = aim + r * (i - w / 2) * k + u * (h / 2 - j) * k - cp; d /= np.linalg.norm(d); q = bpy.context.scene.ray_cast(dg, Vector(cp), Vector(d))
            if q[0]:
                n = np.array(q[2]); n = -n if n @ d > .15 else n; c = np.array([.8, .78, .75]); A[j, i] = np.clip((35 + 205 * max(0, n @ L)) * c, 0, 255)
    Image.fromarray(A).save(out)


if __name__ == '__main__':
    from mh import WS
    if sys.argv[1] == '--card':
        import post; from PIL import Image
        O = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); mf = os.path.join(O, 'manifest.json'); E = json.load(open(mf))
        for pid in sys.argv[2:] or D:
            f = f'{WS}/out/{pid}.jpg'
            if not os.path.exists(f): continue
            post.save_card(Image.open(f), os.path.join(O, pid + '.jpg'), (300, 375), 86); d = D[pid]
            E = [m for m in E if m['id'] != pid] + [dict(id=pid, people=d[0], face=d[1], age=d[2], role='child', expr=d[4], ruler=None, name=None)]
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    import khan, post
    for pid in [a for a in sys.argv[1:] if a in D]:
        C = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); M = khan.Man(C, seed).build()
        if 'ser' in sys.argv: seraya(M, f'{WS}/out/{pid}_ser.png'); print('СЕРАЯ', pid, '%.0fs' % (time.time() - t), flush=True); continue
        png = f'{WS}/out/{pid}.png'; fc = M.shoot(png, *((360, 450, 24) if 'lo' in sys.argv else (720, 900, 72))); post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
