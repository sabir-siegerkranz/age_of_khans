"""Узоры картины «Məhərrəm»: чёрный шёлк знамени, чёрная скатерть, двор мечети в сумерках. python tex_meherrem.py -> meherrem/*.png"""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)) + '/'; O = H + 'meherrem/'; os.makedirs(O, exist_ok=True)
CH, Z, S, K, T = (17, 16, 21), (214, 160, 72), (196, 190, 178), (128, 24, 34), (26, 104, 108)
def zv(d, x, y, r, c, k=.62, n=8): d.polygon([(x + (r if i % 2 == 0 else r * k) * math.cos(i * math.pi / n), y + (r if i % 2 == 0 else r * k) * math.sin(i * math.pi / n)) for i in range(2 * n)], fill=c)
def buta(d, x, y, s, c, f=1):   # бута: капля с загнутым носиком
    P = [(x + f * s * (.62 * math.sin(t) * math.sin(t / 2) ** 1.5 + .30 * max(0, math.cos(t / 2)) ** 5), y - s * math.cos(t / 2 * 1.) * 1. + s * .0) for t in np.linspace(0, 2 * math.pi, 60)]
    P = [(x + f * s * (.55 * math.sin(t) * (.25 + .75 * ((1 - math.cos(t)) / 2)) + .38 * ((1 + math.cos(t)) / 2) ** 3), y - s * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 60)]; d.polygon(P, fill=c)
def setka(d, W, H_, s, y0=0):
    for j in range(H_ // s + 2):
        for i in range(W // s + 2):
            x, y = i * s, y0 + j * s
            if (i + j) % 2: zv(d, x, y, s * .30, Z); zv(d, x, y, s * .245, CH); zv(d, x, y, s * .17, (K, T)[j % 2]); zv(d, x, y, s * .07, Z)
            else: f = 1 if j % 2 else -1; buta(d, x, y, s * .30, Z, f); buta(d, x, y + s * .03, s * .225, CH, f); buta(d, x, y + s * .06, s * .12, S, f)
def kaima(d, a, b, W, H_, niz=True):
    for o, w, c in ((0, b, (24, 22, 30)), (0, 9, Z), (b - 9, 9, Z), (b + 6, 4, S)): [d.rectangle(q, fill=c) for q in ((o, 0, o + w, H_), (W - o - w, 0, W - o, H_), (0, o, W, o + w), (0, H_ - o - w, W, H_ - o))]
    m = b // 2
    for L, v in ((W, 0), (H_, 1)):
        n = round(L / b)
        for i in range(n + 1):
            t = i * L / n
            for e in (m, (H_ if not v else W) - m): x, y = (t, e) if not v else (e, t); zv(d, x, y, b * .30, Z, .7); zv(d, x, y, b * .18, CH, .7); zv(d, x, y, b * .08, S, .7)
im = Image.new('RGB', (900, 2250), CH); d = ImageDraw.Draw(im); setka(d, 900, 2250, 150); kaima(d, 0, 110, 900, 2250)
# середина знамени: большой медальон без надписей
for r, c in ((262, Z), (250, T), (222, Z), (212, CH)): zv(d, 450, 900, r, c, .84)
for k in range(8): a = k * math.pi / 4; zv(d, 450 + 128 * math.cos(a), 900 + 128 * math.sin(a), 40, (Z, S)[k % 2], .6); zv(d, 450 + 128 * math.cos(a), 900 + 128 * math.sin(a), 20, K, .6)
zv(d, 450, 900, 76, Z); zv(d, 450, 900, 60, T); zv(d, 450, 900, 30, S); im.save(O + 'znamya.png')
im = Image.new('RGB', (1800, 1800), CH); d = ImageDraw.Draw(im); setka(d, 1800, 1800, 180); kaima(d, 0, 150, 1800, 1800); im.save(O + 'skatert.png')
# двор: закат из картины дервиша, но солнце село; огни в арках, далёкие спины людей со свечами
z = np.asarray(Image.open(H + 'dervish/zakat.png').convert('RGB')).astype(float)[:, ::-1]; n = z.shape[0]; y = np.linspace(0, 1, n)[:, None, None]
ogon = ((z[..., 0] > 215) & (z[..., 1] > 120) & (z[..., 1] < 175) & (z[..., 2] < 90) & (y[..., 0] > .62))[..., None]
nz = z * (np.array((.62, .50, .74)) * (1 - y) + np.array((.60, .42, .46)) * y) ; nz = np.where(ogon, z * (1.02, 1.0, .9), nz); im = Image.fromarray(nz.clip(0, 255).astype('uint8')); g = Image.new('RGB', im.size); gd = ImageDraw.Draw(g)
d = ImageDraw.Draw(im); q = random.Random(6)
for x, h, sh in ((.20, .20, 0), (.30, .23, 1), (.40, .19, 2), (.60, .20, 1), (.69, .235, 0), (.79, .20, 2)):   # спины: плечи, кафтан, папаха или чалма
    X, B, s = x * n, .985 * n, h * n; c = [(30, 22, 32), (38, 24, 28), (24, 26, 40)][sh]
    d.polygon([(X - .13 * s, B - .80 * s), (X + .13 * s, B - .80 * s), (X + .215 * s, B - .70 * s), (X + .235 * s, B - .42 * s), (X + .17 * s, B - .45 * s), (X + .245 * s, B), (X - .245 * s, B), (X - .17 * s, B - .45 * s), (X - .235 * s, B - .42 * s), (X - .215 * s, B - .70 * s)], fill=c); d.ellipse((X - .075 * s, B - .96 * s, X + .075 * s, B - .76 * s), fill=(74, 44, 36))
    if sh == 1: d.ellipse((X - .115 * s, B - 1.02 * s, X + .115 * s, B - .85 * s), fill=(150, 140, 130))
    else: d.polygon([(X - .095 * s, B - .87 * s), (X + .095 * s, B - .87 * s), (X + .11 * s, B - 1.05 * s), (X - .11 * s, B - 1.05 * s)], fill=(16, 12, 16))
    d.line((X - .19 * s, B - .38 * s, X + .19 * s, B - .38 * s), fill=(90, 40, 40), width=6)
    cx, cy = X + .27 * s, B - .66 * s; d.rectangle((cx - 3, cy, cx + 3, cy + .10 * s), fill=(230, 210, 170)); d.ellipse((cx - 5, cy - 18, cx + 5, cy + 2), fill=(255, 224, 140)); gd.ellipse((cx - 34, cy - 42, cx + 34, cy + 26), fill=(255, 130, 40))
im = Image.fromarray((np.asarray(im).astype(float) + np.asarray(g.filter(ImageFilter.GaussianBlur(20))) * .8).clip(0, 255).astype('uint8')); im.save(O + 'dvor.png')
