"""Узоры картины «манифест о Грузии»: царское знамя — гладкий малиновый шёлк с золотой каймой из ромбов; знаков, гербов и письма нет. python3 tex_manifest.py -> manifest/znamya.png"""
import os
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)) + '/'; O = H + 'manifest/'; os.makedirs(O, exist_ok=True)
W_, H_ = 1200, 1400; B = (128, 18, 34); Z = (228, 180, 88); im = Image.new('RGB', (W_, H_), B); g = ImageDraw.Draw(im)
for k, c in ((0, (92, 10, 24)), (46, Z), (54, B)): g.rectangle((k, k, W_ - 1 - k, H_ - 1 - k), outline=c, width=46 if k == 0 else 8)
for x in range(23, W_, 46):
    for y in (23, H_ - 23): g.polygon([(x - 15, y), (x, y - 15), (x + 15, y), (x, y + 15)], fill=Z)
for y in range(23, H_, 46):
    for x in (23, W_ - 23): g.polygon([(x - 15, y), (x, y - 15), (x + 15, y), (x, y + 15)], fill=Z)
for i, x in enumerate(range(150, W_ - 100, 150)):
    for j, y in enumerate(range(150, H_ - 100, 150)):
        if (i + j) % 2 == 0: g.polygon([(x - 14, y), (x, y - 22), (x + 14, y), (x, y + 22)], fill=(206, 158, 80))
im.save(O + 'znamya.png')
