"""ART-43. Циновка плетёного аула: соломенное плетение в ёлочку, бурые полосы и ромбы.  python3 tex_aul.py -> aul/cinovka.png"""
import os, numpy as np
from PIL import Image
H0 = os.path.dirname(os.path.abspath(__file__)) + '/'; os.makedirs(H0 + 'aul', exist_ok=True)
W, H, q = 384, 128, 4   # клетка — одна соломина
y, x = np.mgrid[0:H, 0:W]; r = np.random.RandomState(4); e = ((x + np.where((x // 16) % 2 == 0, y, -y)) % 4 < 2)   # ёлочка
c = np.where(e[..., None], (196, 166, 108), (170, 138, 86)).astype(float); br, kr = np.array((92, 58, 36.)), np.array((140, 52, 38.))
for y0 in (10, 20, H - 22, H - 12): c[y0:y0 + 3] = br
rb = lambda cx, cy, s: np.abs((x - cx + W // 2) % W - W // 2) + np.abs(y - cy) * 1.2
for i in range(8):
    d = rb(24 + i * 48, H / 2, 0); c[(d < 21) & (d >= 16)] = br; c[(d < 11) & (d >= 6)] = kr if i % 2 else br; d = rb(i * 48, H / 2, 0); c[d < 4] = kr
c *= r.normal(1, .07, (H, W, 1)); a = np.repeat(np.repeat(c, q, 0), q, 1); yy, xx = np.mgrid[0:H * q, 0:W * q]; a *= (.80 + .20 * np.sin(np.pi * (xx % q + .5) / q) * np.sin(np.pi * (yy % q + .5) / q))[..., None]
Image.fromarray(a.clip(0, 255).astype('uint8')).save(H0 + 'aul/cinovka.png')
