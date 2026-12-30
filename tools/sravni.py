#!/usr/bin/env python3
"""Снимок игры рядом с эталоном: python3 sravni.py эталон.jpg игра.png лист.jpg [x,y,ширина,высота ...]
Верх: эталон и игра. Ниже: где они расходятся (чем краснее, тем сильнее), потом каждый указанный кусок крупно, слева эталон, справа игра.
Куски задаются в точках эталона. Без кусков лист сам возьмёт три места, где расхождение самое большое."""
import sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter
if len(sys.argv) < 4: sys.exit(__doc__)
A, B = [Image.open(p).convert('RGB') for p in sys.argv[1:3]]
if abs(A.width / A.height - B.width / B.height) > .01: print('Внимание: у снимков разные пропорции, сравнение неточное')
B = B.resize(A.size, Image.LANCZOS); W, H = A.size
d = ImageChops.difference(A, B).convert('L').filter(ImageFilter.GaussianBlur(W / 300))
heat = Image.composite(Image.new('RGB', A.size, (230, 30, 20)), A.convert('L').point(lambda v: v // 3).convert('RGB'), d.point(lambda v: min(255, v * 4)))
cuts = [tuple(map(int, a.split(','))) for a in sys.argv[4:]]
if not cuts:
    n = 8; w, h = W // n, H // n; cell = sorted(((sum(d.crop((x * w, y * h, x * w + w, y * h + h)).resize((1, 1), Image.BOX).tobytes()), x * w, y * h) for x in range(n) for y in range(n)), reverse=True)
    for v, x, y in cell:
        c = (max(0, min(W - 2 * w, x - w // 2)), max(0, min(H - 2 * h, y - h // 2)), 2 * w, 2 * h)
        if v > 3 and all(abs(c[0] - q[0]) >= w or abs(c[1] - q[1]) >= h for q in cuts): cuts.append(c)
        if len(cuts) == 3: break
S = 900; hh = S * H // W; rows = [(A, B, 'REFERENCE', 'GAME', hh), (heat, None, 'DIFFERENCE', '', hh)] + [(A.crop((x, y, x + w, y + h)), B.crop((x, y, x + w, y + h)), f'reference {x},{y}', 'game', S * h // w) for x, y, w, h in cuts]
out = Image.new('RGB', (2 * S, sum(r[4] + 24 for r in rows)), '#14100c'); g = ImageDraw.Draw(out); y = 0
try:
    from PIL import ImageFont; f = ImageFont.load_default(size=16)
except TypeError: f = None
for a, b, ta, tb, h in rows:
    for i, (m, t) in enumerate(((a, ta), (b, tb))):
        if m: out.paste(m.resize((S - 4, h), Image.LANCZOS), (i * S, y + 24)); g.text((i * S + 6, y + 3), t, font=f, fill='#f4e3c0')
    y += h + 24
out.save(sys.argv[3], quality=92)
far = sum(i * c for i, c in enumerate(d.histogram())) / (W * H) / 255 * 100
print(f'Среднее расхождение {far:.1f}%. Лист: {sys.argv[3]}. Число — подсказка, решают глаза.')
