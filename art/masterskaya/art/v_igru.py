"""Готовую картину события — в игру: python v_igru.py имя [имя…]: ev_имя.png -> src/img/ev-имя.jpg, до 250 КБ"""
import os, sys
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/'
for n in sys.argv[1:]:
    im = Image.open(H + f'ev_{n}.png').convert('RGB'); assert im.size == (1600, 900), (n, im.size); o = H + f'../../../src/img/ev-{n}.jpg'
    for q in range(90, 50, -3):
        im.save(o, quality=q, optimize=True, progressive=True)
        if os.path.getsize(o) < 245 * 1024: break
    print(n, q, os.path.getsize(o) // 1024, 'КБ')
