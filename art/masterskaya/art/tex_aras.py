"""Узоры перехода через Аракс: золотая парча шаха, синяя парча знаменосца, изумрудный чепрак, знамя без герба. python3 tex_aras.py -> aras/*.png"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; O_ = H + 'aras/'; os.makedirs(O_, exist_ok=True)
s_ = open(H + 'tex_ohota.py').read(); s_ = s_.replace("H + 'ohota/'", "H + 'aras/'")
a = s_.index("reshetka('parcha_r'"); b = s_.index('def polosa_')
s_ = s_[:a] + "reshetka('parcha_sh', (204, 146, 44, 255), (122, 18, 30, 255), (140, 88, 20, 255), (250, 230, 170, 255), (150, 28, 40, 255), (110, 16, 28, 255), (28, 96, 84, 255), (252, 240, 206, 255), (26, 66, 112, 255))\nkusty('parcha_e', (24, 52, 100, 255), (222, 186, 110, 255), (12, 26, 56, 255), ((236, 222, 186, 255), (196, 60, 44, 255)), (226, 176, 82, 255))\n" + s_[b:]
s_ = s_.replace('(150, 24, 32, 255)', '(16, 88, 72, 255)').replace('(74, 12, 24, 255)', '(8, 44, 40, 255)')
exec(s_)
from PIL import Image, ImageDraw
# знамя: алое поле, золотая кайма с ромбами, зелёная полоса; ни герба, ни букв
W, Hh = 1280, 800; im = Image.new('RGB', (W, Hh), (168, 24, 30)); d = ImageDraw.Draw(im); Z = (226, 176, 80); G = (22, 96, 70); KR = (244, 228, 188)
for m, c in ((0, Z), (14, (120, 12, 22)), (22, G), (74, Z), (84, (168, 24, 30))): d.rectangle((m, m, W - 1 - m, Hh - 1 - m), fill=c)
for i in range(40):
    x = 48 + (W - 96) * (i + .5) / 40
    for y in (48, Hh - 48): d.polygon([(x - 11, y), (x, y - 17), (x + 11, y), (x, y + 17)], fill=Z if i % 2 else KR)
for i in range(24):
    y = 48 + (Hh - 96) * (i + .5) / 24
    for x in (48, W - 48): d.polygon([(x - 11, y), (x, y - 17), (x + 11, y), (x, y + 17)], fill=Z if i % 2 else KR)
for i in range(9):
    for j in range(5):
        x = 150 + (W - 300) * (i + (.5 if j % 2 else 0)) / 9; y = 150 + (Hh - 300) * j / 4
        if x < W - 120: d.polygon([(x - 16, y), (x, y - 24), (x + 16, y), (x, y + 24)], fill=Z); d.polygon([(x - 7, y), (x, y - 11), (x + 7, y), (x, y + 11)], fill=(120, 12, 22))
im.save(O_ + 'znamya.png')
