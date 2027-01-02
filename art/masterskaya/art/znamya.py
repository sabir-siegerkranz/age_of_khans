"""Ткань знамени похода: багряный шёлк, золотая сетка восьмилучевых звёзд и ромбов, бирюзовая кайма. python znamya.py -> baku/znamya.png"""
import math, os
from PIL import Image, ImageDraw
W, H = 2400, 1500; S = 150; im = Image.new('RGB', (W, H), (150, 20, 28)); d = ImageDraw.Draw(im); G, K, T, N = (226, 170, 70), (244, 226, 184), (18, 116, 120), (30, 44, 92)
def zv(x, y, r, c, k=.62, n=8, a0=math.pi / 8): d.polygon([(x + (r if i % 2 == 0 else r * k) * math.cos(a0 + i * math.pi / n), y + (r if i % 2 == 0 else r * k) * math.sin(a0 + i * math.pi / n)) for i in range(2 * n)], fill=c)
def rb(x, y, a, b, c): d.polygon([(x - a, y), (x, y - b), (x + a, y), (x, y + b)], fill=c)
for j in range(H // S + 2):
    for i in range(W // S + 2):
        x, y = i * S, j * S
        if (i + j) % 2 == 0: zv(x, y, 62, G); zv(x, y, 50, (116, 12, 22)); zv(x, y, 36, G if i % 2 else K); zv(x, y, 17, T)
        else: rb(x, y, 40, 40, G); rb(x, y, 29, 29, N); rb(x, y, 13, 13, K)
        for s in (-1, 1): d.line([(x + 52, y + s * 52), (x + 98, y + s * 98)], fill=G, width=6)
for o, w, c in ((0, 150, T), (0, 26, G), (62, 9, G), (128, 22, G)): [d.rectangle(q, fill=c) for q in ((0, o, W, o + w), (0, H - o - w, W, H - o))]
for i in range(W // 100 + 1): [(rb(i * 100, y, 30, 26, K), rb(i * 100, y, 15, 13, (150, 20, 28))) for y in (98, H - 98)]
im.save(os.path.dirname(os.path.abspath(__file__)) + '/baku/znamya.png')
