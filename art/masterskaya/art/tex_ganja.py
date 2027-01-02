"""Узоры картины «штурм Гянджи»: винная парча хана с золотыми кустами, зелёная парча стрелка. python3 tex_ganja.py -> ganja/*.png"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; s_ = open(H + 'tex_mugam.py').read(); exec(s_[:s_.index('Z = (214')]); O = H + 'ganja/'; os.makedirs(O, exist_ok=True)
kusty('parcha_x', (126, 22, 38, 255), (232, 184, 92, 255), (72, 10, 24, 255), ((246, 228, 184, 255), (34, 118, 106, 255)), (236, 190, 96, 255))
kusty('parcha_t', (26, 92, 96, 255), (222, 186, 110, 255), (12, 50, 56, 255), ((240, 224, 186, 255), (196, 84, 44, 255)), (226, 180, 90, 255))
# знамя: гладкий зелёный шёлк с золотой каймой из ромбов; знаков и письма нет
W_, H_ = 1200, 700; im = Image.new('RGB', (W_, H_), (30, 104, 72)); g = ImageDraw.Draw(im)
for k, c in ((0, (150, 24, 34)), (46, (226, 178, 86)), (54, (30, 104, 72))): g.rectangle((k, k, W_ - 1 - k, H_ - 1 - k), outline=c, width=46 if k == 0 else 8)
for x in range(23, W_, 46):
    for y in (23, H_ - 23): g.polygon([(x - 15, y), (x, y - 15), (x + 15, y), (x, y + 15)], fill=(226, 178, 86))
for y in range(23, H_, 46):
    for x in (23, W_ - 23): g.polygon([(x - 15, y), (x, y - 15), (x + 15, y), (x, y + 15)], fill=(226, 178, 86))
for x in range(140, W_ - 100, 130):
    for y in range(130, H_ - 90, 110): g.polygon([(x - 12, y), (x, y - 18), (x + 12, y), (x, y + 18)], fill=(214, 170, 84))
im.save(O + 'znamya.png')
