"""Вклеить пересчитанный кусок в готовую картину: python vkleit.py имя место x0,x1,y0,y1 затемнение [верх]
Берёт kr_имя_место_p1..3.png и ev_имя.png, затемняет кусок той же формулой, меряет разницу по краю рамки. Шов виден — ничего не пишет. Иначе ev_имя.png, прежняя остаётся в ev_имя.do.png"""
import os, sys
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/'; n, me = sys.argv[1:3]; k = [float(v) for v in sys.argv[3].split(',')]; ten = float(sys.argv[4]); verh = float(sys.argv[5]) if len(sys.argv) > 5 else .12; PR = 12; POROG = 4.
st_ = np.asarray(Image.open(H + f'ev_{n}.png').convert('RGB')).astype(float); h, w = st_.shape[:2]; x0, x1, y0, y1 = round(k[0] * w), round(k[1] * w), round(k[2] * h), round(k[3] * h)
P = [np.asarray(Image.open(H + f'kr_{n}_{me}_p{i}.png').convert('RGB')).astype(float) for i in (1, 2, 3)]; assert all(p.shape[:2] == (y1 - y0, x1 - x0) for p in P), (P[0].shape, y1 - y0, x1 - x0)
im = np.zeros_like(st_); im[y0:y1, x0:x1] = np.mean(P, axis=0); s = open(H + 'sobytie.py').read(); s = s[s.index('xx = np.linspace'):s.index('Image.fromarray(im.clip', s.index('xx = np.linspace'))]   # та же формула, что в чистовой, с теми же заменами, что в pole.py
for a, b in (('.80 * st(.46, .80, xx)', '%s * st(.34, 1.02, xx)' % ten), ('.35 * st(.16, 0, yy)', '%s * st(.16, 0, yy)' % verh)): assert a in s, a; s = s.replace(a, b)
exec(s); d = im - st_; D = d[y0:y1, x0:x1]; bad = False
for name, b, kraj in (('слева', D[:, :4].T, x0 == 0), ('справа', D[:, -4:].T, x1 == w), ('сверху', D[:4].transpose(2, 0, 1), y0 == 0), ('снизу', D[-4:].transpose(2, 0, 1), y1 == h)):   # четыре строки у самой линии стыка: шов виден там, внутри рамки картина и должна измениться
    if kraj: continue   # край самой картины, шва здесь не бывает
    l = b.mean((0, 1)); m = np.abs(np.convolve(l, np.ones(PR) / PR, 'valid')).max(); print(f'{name}: в среднем {l.mean():+.1f}, самое большое пятно {m:.1f} из 255'); bad |= m > POROG or abs(l.mean()) > POROG / 2
if bad: print('ШОВ: не вклеиваю, считать целиком'); sys.exit(1)
e = lambda a, b, t: np.minimum(np.clip((t - a) / PR, 0, 1) if a else 1. * (t >= a), np.clip((b - 1 - t) / PR, 0, 1) if b < len(t) else 1. * (t < b)); f = (e(x0, x1, np.arange(w))[None] * e(y0, y1, np.arange(h))[:, None])[..., None]
os.replace(H + f'ev_{n}.png', H + f'ev_{n}.do.png'); Image.fromarray((st_ + d * f).clip(0, 255).astype('uint8')).save(H + f'ev_{n}.png'); print('ВКЛЕЕНО', n)
