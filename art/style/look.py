"""Проба без Chrome: сцена с людьми на местах.  python3 look.py kar 11 out/look.jpg"""
import sys, json, os
from PIL import Image
c, n, o = sys.argv[1], int(sys.argv[2]), sys.argv[3]; d = json.load(open(f'out/scene_{c}.json')); bg = Image.open('out/'+d['bg']).convert('RGBA'); men = Image.open('out/'+d['men']); k = bg.width/1234; cw, ch = men.width/6, men.height/2
for i, (x, y, s, f) in sorted(enumerate(d['seats'][:n]), key=lambda q: q[1][1]):
    a = men.crop((round(i % 6*cw), round(i//6*ch), round((i % 6+1)*cw), round((i//6+1)*ch))); w, h = 108*s*k, 126*s*k; a = a.resize((round(w), round(h)), Image.LANCZOS); ox = 50/108
    if f: a = a.transpose(0); ox = 1-ox
    bg.alpha_composite(a, (max(0, round((x-3)*k-w*ox)), round((y-3)*k-h*118/126)))
bg.convert('RGB').save(o, quality=88)
