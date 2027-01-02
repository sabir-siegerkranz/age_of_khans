"""Узор похода Зубова: малиновый бархатный чепрак генерала с двойным золотым галуном и лавровой ветвью по краю; ни вензеля, ни герба. python3 tex_zubov.py -> zubov/chepr.png"""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)) + '/'; O_ = H + 'zubov/'; os.makedirs(O_, exist_ok=True); q = random.Random(4)
W = 1024; im = Image.new('RGB', (W, W), (138, 18, 30)); d = ImageDraw.Draw(im); Z = (232, 184, 84); Z2 = (150, 100, 30); ZS = (252, 226, 150)
for i in range(26000): x, y = q.randrange(W), q.randrange(W); k = q.randint(-14, 14); d.point((x, y), (138 + k, 18 + k // 3, 30 + k // 3))   # ворс бархата
for m, w, c in ((0, 70, Z), (8, 54, Z2), (14, 42, Z), (96, 14, Z)): d.rectangle((m, m, W - 1 - m, W - 1 - m), outline=c, width=w if c != Z2 else 6)
for i in range(0, W, 12):   # нить галуна ёлочкой
    for a, b in ((16, 54), (W - 55, W - 17)): d.line((i, a, i + 12, (a + b) // 2), ZS, 2); d.line((i + 12, (a + b) // 2, i, b), Z2, 2); d.line((a, i, (a + b) // 2, i + 12), ZS, 2); d.line(((a + b) // 2, i + 12, b, i), Z2, 2)
def list_(x, y, a, L=30, w=10):
    c, s = math.cos(a), math.sin(a); P = [(x, y), (x + c * L * .5 - s * w, y + s * L * .5 + c * w), (x + c * L, y + s * L), (x + c * L * .5 + s * w, y + s * L * .5 - c * w)]; d.polygon(P, Z, Z2); d.line((x, y, x + c * L, y + s * L), ZS, 1)
for k in range(4):   # лавровая ветвь вдоль каждого края, от углов к середине
    for j in range(22):
        t = 140 + (W - 280) * j / 21; dr = 1 if j < 11 else -1
        for sd in (-1, 1):
            if k == 0: list_(t, 150, (0 if dr > 0 else math.pi) + sd * .6 * dr)
            if k == 1: list_(t, W - 150, (0 if dr > 0 else math.pi) + sd * .6 * dr)
            if k == 2: list_(150, t, math.pi / 2 * dr + sd * .6)
            if k == 3: list_(W - 150, t, math.pi / 2 * dr + sd * .6)
for x, y in ((150, 150), (W - 150, 150), (150, W - 150), (W - 150, W - 150)): d.ellipse((x - 20, y - 20, x + 20, y + 20), Z, Z2, 3); d.ellipse((x - 8, y - 8, x + 8, y + 8), ZS)
im.filter(ImageFilter.GaussianBlur(.6)).save(O_ + 'chepr.png'); print('ok')
