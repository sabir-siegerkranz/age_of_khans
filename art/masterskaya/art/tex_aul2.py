"""ART-42. Ткани и резьба каменного аула: давагин (синий безворсовый ковёр аварцев с красной решёткой крючьев), кайтагская вышивка (солнце и завитки), войлок арбабаш в два цвета, резная дубовая доска.  python3 tex_aul2.py -> aul/*.png"""
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
H0 = os.path.dirname(os.path.abspath(__file__)) + '/aul/'; os.makedirs(H0, exist_ok=True); R = np.random.RandomState(7)
def tkan(a, q, s=.06, rel=.16):   # клетка узора -> нитки: рубчик, неровная краска полосами
    h, w = a.shape[:2]; a = a.astype(float) * (1 + R.normal(0, s * .6, (h, 1, 1)).repeat(w, 1)) * R.normal(1, s, (h, w, 1)); a = a.repeat(q, 0).repeat(q, 1); y, x = np.mgrid[0:h * q, 0:w * q]; a *= (1 - rel + rel * np.abs(np.sin(np.pi * (x / q + (y // q % 2) * .5))) * np.sin(np.pi * (y % q + .5) / q))[..., None]; return Image.fromarray(a.clip(0, 255).astype('uint8'))
SIN, KR, BEL, OHR, CH, GOL, ZEL = (30, 48, 92), (158, 38, 34), (226, 212, 176), (206, 146, 62), (26, 20, 24), (92, 132, 158), (52, 88, 66)
def davagin():
    w, h = 260, 160; im = Image.new('RGB', (w, h), SIN); d = ImageDraw.Draw(im)
    def sym(f, cx, cy):   # фигура в четверти -> четыре зеркала
        for sx in (-1, 1):
            for sy in (-1, 1): f(lambda x0, y0, x1, y1, c: d.rectangle((min(cx + sx * x0, cx + sx * x1), min(cy + sy * y0, cy + sy * y1), max(cx + sx * x0, cx + sx * x1), max(cy + sy * y0, cy + sy * y1)), fill=c))
    def ruk(r):   # рукзал: ствол, ветви лестницей, на концах крючья
        for o, c in ((2, BEL), (0, KR)):
            r(0, 0, 9 + o, 50 + o, c)
            for y, l in ((0, 30), (17, 24), (34, 30)): r(0, y - o if y else 0, l + o, y + 6 + o, c); r(l - 5 - o, y - o if y else 0, l + o, y + 12 + o, c); r(l - 11 - o, y + 8 - o, l, y + 12 + o, c)
        r(0, 0, 4, 46, SIN); r(0, 0, 2, 42, OHR)
        for y in (3, 20, 37): r(12, y - 1, 20, y, OHR)
    for cx in (55, 130, 205): sym(ruk, cx, h // 2)
    for cx in (92, 167):
        for cy in (34, 80, 126):
            for k, c in ((10, BEL), (8, OHR), (5, CH), (3, KR)): d.polygon([(cx, cy - k), (cx + k, cy), (cx, cy + k), (cx - k, cy)], fill=c)
    for k, c in ((0, CH), (3, KR), (15, BEL), (17, CH)): d.rectangle((k, k, w - 1 - k, h - 1 - k), outline=c, width=3 if k in (0, 17) else 12 if k == 3 else 2)
    for L, hor in ((w, 1), (h, 0)):   # кайма: бегущая волна ступенями
        for i, p in enumerate(range(8, L - 8, 12)):
            for side in (0, 1):
                for a0, b0, a1, b1, c in ((0, 5, 8, 7, BEL), (6, 5, 8, 11, BEL), (2, 9, 4, 12, OHR)):
                    b0_, b1_ = (b0, b1) if not side else ((h if hor else w) - 1 - b1, (h if hor else w) - 1 - b0); d.rectangle((p + a0, b0_, p + a1, b1_) if hor else (b0_, p + a0, b1_, p + a1), fill=c)
    tkan(np.asarray(im), 6).save(H0 + 'davagin.png')
def spir(cx, cy, r, a, n=1.25, k=1): return [(cx + r * (1 - t) * math.cos(a + k * t * n * 6.283), cy + r * (1 - t) * math.sin(a + k * t * n * 6.283)) for t in np.linspace(0, .86, 40)]
def vol(d, P, w, c): d.line(P, fill=c, width=w, joint='curve'); [d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=c) for x, y in (P[0], P[-1])]
def kaitag():
    w, h = 900, 1400; im = Image.new('RGB', (w, h), (34, 44, 78)); d = ImageDraw.Draw(im); O = (222, 168, 78); K = (172, 46, 36); B = (232, 218, 182); Z = (70, 108, 92)
    def sol(cx, cy, r):
        for q, c in ((1.12, B), (1.04, K), (.70, O), (.60, (34, 44, 78)), (.34, B), (.26, K)): d.ellipse((cx - r * q, cy - r * q, cx + r * q, cy + r * q), fill=c)
        for i in range(12): a = i * math.pi / 6; vol(d, [(cx + r * .74 * math.cos(a), cy + r * .74 * math.sin(a)), (cx + r * .98 * math.cos(a + .18), cy + r * .98 * math.sin(a + .18))], 15, O if i % 2 else B); vol(d, [(cx + r * .40 * math.cos(a), cy + r * .40 * math.sin(a)), (cx + r * .54 * math.cos(a), cy + r * .54 * math.sin(a))], 12, O)
    for y in (.16, .84):
        for s in (-1, 1):
            X, Y = w / 2 + s * 205, h * y; vol(d, spir(X, Y, 140, .5 if s > 0 else 2.64, 1.3, s), 50, B); vol(d, spir(X, Y, 140, .5 if s > 0 else 2.64, 1.3, s), 36, O if y < .5 else Z)
    for s in (-1, 1):
        for y, k in ((.36, 1), (.64, -1)): X, Y = w / 2 + s * 265, h * y; vol(d, spir(X, Y, 110, math.pi / 2 * k, 1.1, s * k), 44, B); vol(d, spir(X, Y, 110, math.pi / 2 * k, 1.1, s * k), 30, K)
        vol(d, [(w / 2 + s * (290 + 40 * math.sin(t * 6)), h * (.43 + .14 * t)) for t in np.linspace(0, 1, 20)], 24, Z)
    sol(w / 2, h / 2, 190); sol(w / 2, h * .22, 85); sol(w / 2, h * .78, 85)
    d.rectangle((0, 0, w - 1, h - 1), outline=K, width=46); d.rectangle((46, 46, w - 47, h - 47), outline=O, width=12)
    for p in range(40, h, 64): [d.ellipse((x - 13, p - 13, x + 13, p + 13), fill=O) for x in (23, w - 24)]
    for p in range(40, w, 64): [d.ellipse((p - 13, y - 13, p + 13, y + 13), fill=O) for y in (23, h - 24)]
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(1))).astype(float); y, x = np.mgrid[0:h, 0:w]; n = np.asarray(Image.fromarray((R.rand(h // 50, w // 50) * 255).astype('uint8')).resize((w, h), Image.BICUBIC)).astype(float) / 255; a *= (.86 + .10 * np.sin((x * .5 + y * .87) * 1.6) + .16 * (n - .5))[..., None] * R.normal(1, .05, (h, w, 1)); Image.fromarray(a.clip(0, 255).astype('uint8')).save(H0 + 'kaitag.png')
def voylok(name, c0, c1, c2):
    w, h = 900, 600; im = Image.new('RGB', (w * 2, h * 2), c0); d = ImageDraw.Draw(im)
    for cx in (360, 900, 1440):
        for s in (-1, 1):
            for t in (-1, 1): P = [(cx + s * 24, 600), *[(cx + s * (24 + 160 * u), 600 + t * (60 + 300 * u ** .8)) for u in np.linspace(.1, .55, 8)], *spir(cx + s * 120, 600 + t * 290, 95, (-.9 if t > 0 else .9) if s > 0 else (math.pi + (.9 if t > 0 else -.9)), 1.1, s * t)]; vol(d, P, 66, c2); vol(d, P, 48, c1)
        for k, c in ((120, c2), (98, c1), (58, c0), (32, c2)): d.polygon([(cx, 600 - k * 1.3), (cx + k, 600), (cx, 600 + k * 1.3), (cx - k, 600)], fill=c)
    d.rectangle((0, 0, 2 * w - 1, 2 * h - 1), outline=c2, width=34); d.rectangle((60, 60, 2 * w - 61, 2 * h - 61), outline=c1, width=40)
    for L, hor in ((2 * w, 1), (2 * h, 0)):
        for p in range(110, L - 80, 90):
            for q in (80, (2 * h if hor else 2 * w) - 80): Q = [(-34, 0), (0, -26), (34, 0), (0, 26)]; d.polygon([(p + a, q + b) if hor else (q + b, p + a) for a, b in Q], fill=c2)
    im = im.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8)); a = np.asarray(im).astype(float) * R.normal(1, .07, (h, w, 1)); n = np.asarray(Image.fromarray((R.rand(40, 60) * 255).astype('uint8')).resize((w, h), Image.BICUBIC)).astype(float)[..., None] / 255; Image.fromarray((a * (.88 + .24 * n)).clip(0, 255).astype('uint8')).save(H0 + name)
def rezba():   # резная доска: плетёнка и розетки; светлее гребни, тёмнее дно
    w, h = 1536, 384; z = np.zeros((h, w)); y, x = np.mgrid[0:h, 0:w].astype(float)
    for i in range(4):
        cx = 192 + i * 384; r = np.hypot(x - cx, y - 192); t = np.arctan2(y - 192, x - cx)
        if i % 2 == 0: z = np.maximum(z, (r < 158) * (.35 + .5 * np.abs(np.cos(6 * t + r / 60)) ** .6) * (r > 34)); z = np.maximum(z, np.clip(1 - np.abs(r - 168) / 12, 0, 1)); z = np.maximum(z, np.clip(1.1 - r / 30, 0, 1))
        else:
            for q in range(2):
                for s in (-1, 1): u = np.abs((x - cx) * .707 + s * (y - 192) * .707 + (q - .5) * 120) ; m = (np.abs(x - cx) < 170) & (np.abs(y - 192) < 170); ov = .75 + .25 * np.sign(np.sin(((x - cx) * .707 - s * (y - 192) * .707) / 120 * np.pi) * s); z = np.maximum(z, m * np.clip(1.25 - u / 26, 0, 1) * ov * (.7 + .3 * (np.abs(u - 11) > 3)))
            v = np.maximum(np.abs(x - cx), np.abs(y - 192)); z = np.maximum(z, np.clip(1 - np.abs(v - 172) / 9, 0, 1))
    z[:14] = z[-14:] = .9; z = np.asarray(Image.fromarray((z * 255).clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2))).astype(float) / 255
    g = np.asarray(Image.fromarray((R.rand(h // 3, w // 90) * 255).astype('uint8')).resize((w, h), Image.BICUBIC)).astype(float) / 255; a = np.array((34, 19, 11.)) + (np.array((156, 100, 56.)) - (34, 19, 11)) * (z * (.78 + .44 * (g - .5)))[..., None] + np.gradient(z, axis=0)[..., None] * 260; Image.fromarray(a.clip(0, 255).astype('uint8')).save(H0 + 'rezba.png')
davagin(); kaitag(); voylok('voylok1.png', (74, 48, 34), (212, 184, 132), (150, 44, 34)); voylok('voylok2.png', (150, 44, 36), (222, 204, 160), (34, 40, 62)); rezba()
