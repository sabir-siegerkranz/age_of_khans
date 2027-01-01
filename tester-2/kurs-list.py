#!/usr/bin/env python3
"""Лист сверки курса: kurs-list.py <папка кадров> <метка, например 0101-utro> [метка прошлой сверки, 0101]
Восемь строк: эталон | прошлая сверка | сейчас. Второй лист: три худших места прошлого раза крупно, в том же порядке."""
import sys, glob, os
from PIL import Image, ImageDraw
if len(sys.argv) < 3: sys.exit(__doc__)
D, M, P = sys.argv[1], sys.argv[2], (sys.argv[3:] or ['0101'])[0]; R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def one(n): return Image.open(sorted(glob.glob(f'{R}/specs/ui/etalon/{n}-*.jpg'))[0]).convert('RGB').resize((1600, 900))
def old(n): return Image.open(f'{R}/shots/kurs-{P}-{n}.jpg').convert('RGB').resize((1600, 900))
def new(n):
    im = Image.open(f'{D}/{n}.png').convert('RGB').resize((1600, 900)); im.save(f'{R}/shots/kurs-{M}-{n}.jpg', quality=88); return im
F = {n: (one(n), old(n), new(n)) for n in range(1, 9)}
def sheet(rows, w, h, out):
    im = Image.new('RGB', (3 * w + 20, len(rows) * (h + 26)), '#14100c'); g = ImageDraw.Draw(im)
    for i, (cap, tri) in enumerate(rows):
        for j, (a, t) in enumerate(zip(tri, ('REFERENCE', 'BEFORE ' + P, 'NOW ' + M))): im.paste(a.resize((w, h), Image.LANCZOS), (j * (w + 10), i * (h + 26) + 24)); g.text((j * (w + 10) + 6, i * (h + 26) + 6), f'{cap}  {t}', fill='#f4e3c0')
    im.save(out, quality=88); print(out, im.size)
sheet([(str(n), F[n]) for n in F], 800, 450, f'{R}/shots/kurs-{M}-list.jpg')
Z = [('1 path', 1, (640, 200, 480, 270)), ('2 road', 1, (900, 330, 480, 270)), ('3 court', 6, (40, 250, 784, 441))]
sheet([(c, [a.crop((x, y, x + w, y + h)) for a in F[n]]) for c, n, (x, y, w, h) in Z], 800, 450, f'{R}/shots/kurs-{M}-krupno.jpg')
