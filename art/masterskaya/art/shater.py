"""Ткани походного шатра. python shater.py -> baku/qanat.png (стенка: стрельчатые арки с кипарисом и цветами) и baku/shater.png (крыша: полосы со звёздами и побегом)"""
import math, os
from PIL import Image, ImageDraw
H_ = os.path.dirname(os.path.abspath(__file__)) + '/baku/'; G, K, T, N, R_, Z = (222, 164, 66), (244, 226, 184), (14, 106, 112), (28, 42, 96), (152, 20, 30), (40, 104, 62)
def cvet(d, x, y, r, c, n=8):   # цветок: лепестки, ободок, сердцевина
    for i in range(n): a = 6.2832 * i / n; e = r * .36; p, q = x + r * .62 * math.cos(a), y + r * .62 * math.sin(a); d.ellipse((p - e, q - e, p + e, q + e), fill=c, outline=G, width=3)
    d.ellipse((x - r * .42, y - r * .42, x + r * .42, y + r * .42), fill=K); d.ellipse((x - r * .22, y - r * .22, x + r * .22, y + r * .22), fill=G)
def arka(x0, w, h, zs, n=40): c = x0 + w / 2; return [(x0, h)] + [(c + s * w / 2 * math.sqrt(max(0, 1 - t ** 1.7)), zs - t * w * .62) for s, ts in ((-1, range(n + 1)), (1, range(n, -1, -1))) for t in [i / n for i in ts]] + [(x0 + w, h)]
def qanat():
    W, H = 1800, 1700; im = Image.new('RGB', (W, H), R_); d = ImageDraw.Draw(im)
    for k in range(3):
        x = k * 600; d.rectangle((x, 0, x + 600, H), fill=R_ if k != 1 else T)
        for a in range(4): [cvet(d, x + 75 + a * 150, y + (40 if a % 2 else 0), 34, N if k != 1 else R_, 6) for y in (230, 340)]
        for m, c in ((38, G), (52, N if k != 1 else R_), (84, G), (94, (236, 214, 166))): d.polygon([(a, min(b, H - 260)) for a, b in arka(x + m, 600 - 2 * m, H - 230, 760 + m * .2)], fill=c)
        cx = x + 300; yb = H - 300; f = lambda t: 92 * math.sin(math.pi * min(1, t * 1.02) ** .62) ** .8   # кипарис
        d.polygon([(cx - f(i / 60), 640 + 640 * i / 60) for i in range(61)] + [(cx + f(i / 60), 640 + 640 * i / 60) for i in range(60, -1, -1)], fill=Z); d.rectangle((cx - 12, 1270, cx + 12, yb - 10), fill=(120, 66, 34))
        for i in range(9): y = 760 + i * 58; w = f((y - 640) / 640) * .8; d.line([(cx - w, y - 26), (cx, y + 10), (cx + w, y - 26)], fill=(226, 190, 96), width=6)
        for s in (-1, 1):   # побег с цветами вокруг
            P = [(cx + s * (40 + 140 * math.sin(math.pi * t * .62) + 26 * math.sin(t * 15)), yb - 30 - 590 * t) for t in [i / 60 for i in range(61)]]; d.line(P, fill=Z, width=11, joint='curve')
            for j, i in enumerate((8, 20, 32, 44, 58)): cvet(d, *P[i], 48 - 3 * j, (R_, N, (206, 92, 40), T, R_)[(j + k) % 5])
            for i in range(4, 58, 6): a, b = P[i]; d.ellipse((a + (18 if i % 4 else -46), b - 12, a + (46 if i % 4 else -18), b + 10), fill=Z)
        d.polygon([(cx - 100, yb - 40), (cx + 100, yb - 40), (cx + 60, yb), (cx - 60, yb)], fill=N, outline=G, width=5)
        d.rectangle((x - 9, 0, x + 9, H), fill=G)
    for y0, y1 in ((0, 170), (H - 250, H)):
        d.rectangle((0, y0, W, y1), fill=N); m = (y0 + y1) / 2; [d.rectangle((0, y - 6, W, y + 6), fill=G) for y in (y0 + 10, y1 - 10)]
        for i in range(13): x = i * 150; d.line([(x, m), (x + 38, m - 44), (x + 75, m), (x + 112, m + 44), (x + 150, m)], fill=G, width=7, joint='curve'); cvet(d, x + 75, m, 44, R_ if i % 2 else T)
    im.save(H_ + 'qanat.png')
def krysha():
    W = 1600; im = Image.new('RGB', (W, W), R_); d = ImageDraw.Draw(im); S = W // 4
    for k in range(4):
        x = k * S; c = (R_, (226, 196, 138), R_, T)[k]; d.rectangle((x, 0, x + S, W), fill=c); [d.rectangle((x + e - 6, 0, x + e + 6, W), fill=G if k != 1 else N) for e in (26, S - 26)]; cx = x + S / 2
        P = [(cx + 70 * math.sin(2 * math.pi * y / 400), y) for y in range(-10, W + 20, 10)]; d.line(P, fill=G if k != 1 else Z, width=12, joint='curve')
        for j in range(8): y = 100 + 200 * j; cvet(d, cx + (70 if j % 2 == 0 else -70), y, 62, ((N, T, K, K)[k] if k % 2 == 0 else (R_, N)[j % 2]))
        for j in range(16): y = 50 + 100 * j; s = 1 if j % 4 in (1, 2) else -1; d.ellipse((cx + s * 96 - 30, y - 13, cx + s * 96 + 30, y + 13), fill=G if k != 1 else Z)
    im.save(H_ + 'shater.png')
qanat(); krysha()
