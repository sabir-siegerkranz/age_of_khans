"""ART-43. Ткани плетёного аула: ковёр со звёздами, войлок с рогами-завитками, сукно с золотым шитьём.  python3 tex_pleten.py -> aul/pl_*.png"""
import os
_p = os.path.dirname(os.path.abspath(__file__)) + '/'; _s = open(_p + 'tex_aul2.py').read(); __file__ = _p + 'tex_aul2.py'; exec(_s[:_s.index('def davagin')] + _s[_s.index('def spir'):_s.index('def kaitag')])
KRA, SI, KRE, OH, TE, ZE = (140, 28, 32), (34, 52, 96), (232, 220, 186), (214, 156, 70), (30, 22, 24), (60, 104, 78)
def kover(name, w=312, h=180, n=3):   # поле красное, три звезды о восьми лучах в синих щитах, кайма рогами
    im = Image.new('RGB', (w, h), KRA); d = ImageDraw.Draw(im); cy = h // 2
    ro = lambda cx, cy, k, c: d.polygon([(cx - k, cy), (cx, cy - k), (cx + k, cy), (cx, cy + k)], fill=c); sq = lambda cx, cy, k, c: d.rectangle((cx - k, cy - k, cx + k, cy + k), fill=c)
    for i in range(n):
        cx = int(w / 2 + (i - (n - 1) / 2) * 84)
        for k, c in ((46, TE), (44, KRE), (42, SI if i % 2 == 0 else ZE)): d.polygon([(cx - k * .9, cy - k * .5), (cx - k * .45, cy - k), (cx + k * .45, cy - k), (cx + k * .9, cy - k * .5), (cx + k * .9, cy + k * .5), (cx + k * .45, cy + k), (cx - k * .45, cy + k), (cx - k * .9, cy + k * .5)], fill=c)
        for k, c in ((30, KRE), (27, KRA), (18, OH), (14, TE), (8, KRE)): ro(cx, cy, k, c); sq(cx, cy, int(k * .68), c)
        ro(cx, cy, 4, KRA)
        for sx in (-1, 1):
            for sy in (-1, 1):
                for a0, b0, a1, b1 in ((30, 30, 33, 42), (24, 30, 33, 33), (24, 30, 26, 37)): X = sorted((cx + sx * a0, cx + sx * a1)); Y = sorted((cy + sy * b0 * .8, cy + sy * b1 * .8)); d.rectangle((X[0], Y[0], X[1], Y[1]), fill=OH)
    for x in [int(w / 2 + (i - n / 2) * 84) for i in range(1, n)]:
        for y in (34, 52, h - 52, h - 34): ro(x, y, 7, KRE); ro(x, y, 5, SI if y < h / 2 else OH); ro(x, y, 2, KRA)
    for k, c, q in ((0, TE, 2), (2, KRA, 3), (5, KRE, 15), (20, TE, 1), (21, OH, 3), (24, TE, 1)): d.rectangle((k, k, w - 1 - k, h - 1 - k), outline=c, width=q)
    for L, hor in ((w, 1), (h, 0)):
        for i, p in enumerate(range(7, L - 14, 16)):
            for side in (0, 1):
                for a0, b0, a1, b1, c in ((0, 15, 14, 17, SI), (6, 8, 8, 16, SI), (2, 7, 12, 9, KRA), (2, 9, 4, 12, KRA), (10, 9, 12, 12, KRA)):
                    m = h if hor else w; lo, hi = (b0, b1) if not side else (m - 1 - b1, m - 1 - b0); d.rectangle((p + a0, lo, p + a1, hi) if hor else (lo, p + a0, hi, p + a1), fill=c if i % 2 else {SI: ZE, KRA: KRA}[c])
    tkan(np.asarray(im), 6).save(H0 + name)
def roga(name, c0, c1, c2, c3, w=1500, h=900, zol=0):   # рога-завитки вокруг древа, как на адыгском шитье
    im = Image.new('RGB', (w, h), c0); d = ImageDraw.Draw(im); lw = 20 if zol else 40
    def dv(P):
        vol(d, P, lw + 16, c2); vol(d, P, lw, c1)
    for i in range(3):
        cx = w * (i + .5) / 3 + (1 - i) * 30; cy = h / 2
        for t in (-1, 1):
            for s in (-1, 1):
                dv([(cx + s * 14, cy + t * u) for u in range(60, 230, 20)] + spir(cx + s * 92, cy + t * 232, 92, math.pi if s > 0 else 0, 1.15, s * t)); dv([(cx + s * 50, cy + t * 20), (cx + s * 110, cy + t * 30)] + spir(cx + s * 128, cy + t * 92, 62, -math.pi / 2 * t, 1.0, s * t))
            d.polygon([(cx, cy + t * 330), (cx - 30, cy + t * 275), (cx, cy + t * 220), (cx + 30, cy + t * 275)], fill=c3)
        for k, c in ((74, c2), (62, c1), (40, c0), (24, c3)): d.polygon([(cx - k, cy), (cx, cy - k * 1.25), (cx + k, cy), (cx, cy + k * 1.25)], fill=c)
    d.rectangle((0, 0, w - 1, h - 1), outline=c2, width=26); d.rectangle((40, 40, w - 41, h - 41), outline=c1, width=12); d.rectangle((62, 62, w - 63, h - 63), outline=c3, width=6)
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(.9))).astype(float) * R.normal(1, .06, (h, w, 1)); n = np.asarray(Image.fromarray((R.rand(30, 50) * 255).astype('uint8')).resize((w, h), Image.BICUBIC)).astype(float)[..., None] / 255; Image.fromarray((a * (.90 + .20 * n)).clip(0, 255).astype('uint8')).save(H0 + name)
kover('pl_kover.png'); kover('pl_kover2.png', 228, 190, 2); roga('pl_voylok.png', (218, 204, 172), (128, 32, 34), (44, 54, 88), (190, 130, 56)); roga('pl_zoloto.png', (112, 20, 30), (222, 174, 84), (70, 12, 20), (232, 206, 150), zol=1); roga('pl_temn.png', (40, 50, 82), (216, 196, 150), (22, 24, 40), (176, 50, 40))
