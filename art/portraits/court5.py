"""ART-1. Пять мужчин двора, четвёртое поколение: те же люди и роли, новые усы, край бороды, виски, сукно и осанка.
KHAN_WS=../ws python court5.py p_az_14 [lo]   ->  ws/out/v4_<id>.png/.jpg ; карточку в игру кладёт court5.py --card <id>"""
import sys, os, time, hashlib, copy
HERE = os.path.dirname(os.path.abspath(__file__))
BLACK, DBROWN, BROWN = '0f0b09', '1c120d', '3a2214'
R = lambda **k: dict(_replace=True, **k)
FIVE = {
    # полководец: усталый рубака, рыжеватый, чёрная чуха на все крючки, перевязь
    'p_az_14': dict(hair=dict(c='4a2612', b='2a170d', len=.24, side=.10, mo=1, mow=.29, tip=(.47, -.10), mothick=1.1, curl=.012, dens=.95, cheek=-.10, grey=.06), brow=dict(thick=1.3, tilt=.04, z=.145), hat=R(k='papaq', h=1.12, c='17120f', fl=.12, taper=0, z=.43, tilt=-10),
                    dress=R(k='kaftan', v4=1, coat='1b1d22', robe='5a1a1c', shirt='d8ccb2', v=.0, robe_top=6.76, shirt_top=6.6, buttons='c9a24a', btop=6.68, bstep=.13, bsize=.028, placket='b98c3e', trim='b98c3e', open=.46, openk=.05, coat_neck=.45, edgec='b98c3e'), pose=dict(yaw=-20, cam=-6, pitch=1, roll=-3, el=0), skin='c89a76', wr=1.7, soft=.45, scar=dict(side=1), light=dict(side=1, ka=44, kel=30, fill=.13, rim=.5), tint=(66, 50, 38)),
    # старший придворный: полный, холёный, парча и соболь
    'p_az_02': dict(hair=dict(c='241812', b='241812', len=.42, side=.15, mo=1, mow=.3, tip=(.40, -.16), mothick=1.2, curl=.018, dens=1.05, cheek=-.05, grey=.42), brow=dict(thick=1.4), hat=R(k='kulah', c='c8b48a', top='6d1f1f', t=6, h=.95, hh=.6, bulk=1.0, z=.42),
                    dress=R(k='kaftan', v4=1, coat='4a1a34', robe='96702c', silk=1, brocade=('6a2a1c', 'd8b050', '1e4854'), shirt='e4dcc8', v=.13, vz=6.1, robe_top=6.82, shirt_top=6.88, trim='d8b050', fur='2a1c14', furlen=(.16, .32), open=.42, openk=.1, coat_neck=.45), pose=dict(yaw=17, cam=2, pitch=-3, roll=4, el=1), skin='d0a482', wr=1.5, soft=.5, light=dict(side=-1, ka=40, kel=34, fill=.18, rim=.35), tint=(48, 58, 56)),
    # наследник, двадцать лет: первые усы, шёлк, взгляд сверху
    'p_az_16': dict(hair=dict(c=BLACK, len=0, side=0, mo=1, mow=.21, tip=(.31, -.03), mothick=.26, stubble=.22, dens=.7, temple=0), P={'head/head-round': .1, 'head/head-oval': .8, 'LR:cheek/cheek-bones-incr': .35, 'LR:cheek/cheek-volume-decr': .7}, brow=dict(thick=1.35, tilt=.03), hat=R(k='papaq', h=1.3, c='17120f', fl=.02, taper=.14, z=.44, tilt=-13),
                    dress=R(k='kaftan', v4=1, coat='1f4a52', robe='c8b88e', silk=1, shirt='e8e0cc', v=.0, robe_top=6.74, shirt_top=6.7, buttons='c9a24a', btop=6.88, bstep=.12, bsize=.026, placket='c9a24a', trim='c9a24a', open=.44, openk=.09, coat_neck=.45, edgec='c9a24a'), pose=dict(yaw=22, cam=8, pitch=6, roll=-5, el=-2), skin='d2a583', wr=.8, soft=.5, light=dict(side=1, ka=38, kel=36, fill=.2, rim=.45), tint=(80, 58, 38)),
    # племенной вождь: степное лицо, проседь, бурка, белая мохнатая шапка
    'p_az_09': dict(hair=dict(c=DBROWN, b=DBROWN, kind='chin', chinw=.3, len=.55, side=.06, mo=1, mow=.31, tip=(.45, -.30), mothick=.8, curl=.012, dens=.55, grey=.5), brow=dict(thick=1.05, tilt=.05), hat=R(k='shaggy', c='c9c2b2', h=.95, z=.58, shag=1.2, fl=.03, tilt=-6),
                    dress=R(k='burka', v4=1, coat='26211d', robe='6a2420', shirt='cfc3a6', robe_top=6.9, shirt_top=6.7, pad=.3), pose=dict(yaw=-14, cam=4, pitch=-1, roll=2, el=-3), skin='b98a62', wr=2., soft=.35, light=dict(side=-1, ka=50, kel=26, fill=.12, rim=.55), tint=(52, 58, 64)),
    # лазутчик, двадцать лет: худой, щетина вместо бороды, простая овчина и суконный ворот, глаза в сторону
    'p_az_20': dict(hair=dict(c='1e140f', b='1e140f', len=0, side=.04, mo=1, mow=.22, tip=(.33, -.06), mothick=.3, stubble=.5, dens=.7, grey=0, temple=0), brow=dict(thick=.95, tilt=.0), hat=R(k='papaq', h=.68, c='4a3220', fl=.1, taper=0, z=.47, tilt=-4),
                    dress=R(k='kaftan', v4=1, coat='4c4636', robe='3c4a3c', shirt='c8bca0', v=.0, robe_top=6.74, shirt_top=6.7, trim=0, edgec='2c261c', open=.4, openk=.12, coat_neck=.45), pose=dict(yaw=-24, cam=-2, pitch=-5, roll=6, el=2), gaze=(3.4, 0, .3), skin='cfa27e', wr=.7, soft=.45, light=dict(side=-1, ka=54, kel=22, fill=.1, rim=.6), tint=(60, 62, 48)),
}


def spec_of(pid):
    import cast
    C = copy.deepcopy([c for c, m in cast.everyone() if m['id'] == pid][0]); C['v4'] = 1
    for k, v in FIVE[pid].items():
        if isinstance(v, dict) and isinstance(C.get(k), dict) and not v.get('_replace'): C[k] = {**C[k], **v}
        else: C[k] = {a: b for a, b in v.items() if a != '_replace'} if isinstance(v, dict) else v
    return C


if __name__ == '__main__':
    from mh import WS
    if sys.argv[1] == '--card':
        import post; from PIL import Image
        for pid in sys.argv[2:] or FIVE: p = os.path.join(HERE, '..', '..', 'src', 'img', 'por', pid + '.jpg'); post.save_card(Image.open(f'{WS}/out/v4_{pid}.jpg'), p, (400, 500), 85); print(pid, os.path.getsize(p) // 1024, 'KB')
        sys.exit()
    from khan import Man; import post
    pid = sys.argv[1]; lo = 'lo' in sys.argv; C = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/v4_{pid}.png'
    fc = Man(C, seed).build().shoot(png, *((360, 450, 24) if lo else (640, 800, 72))); post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
