"""out/bina/*.svg -> ../../src/img/bina/*.webp (160 точек) и лист рядом с нынешними значками.  python3 bina.py [лист.jpg]"""
import os, sys, io, resvg_py, json, re
from PIL import Image, ImageDraw, ImageFont
from paint import paint
from mini_bina import ALL
D = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(D, '../../src/img/bina'); os.makedirs(O, exist_ok=True); tot = 0; im = {}
for k, n, _ in ALL:
    i = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=open(f'{D}/out/bina/{k}.svg').read(), width=480)))); i = paint(i, 7, .7).resize((160, 160), Image.LANCZOS); i.save(f'{O}/{k}.webp', quality=80, method=6); tot += os.path.getsize(f'{O}/{k}.webp'); im[k] = Image.open(f'{O}/{k}.webp').convert('RGB')
print('всего', round(tot/1024, 1), 'КБ')
if len(sys.argv) > 1:
    bic = dict(re.findall(r"(\w+): '((?:<[^']*))'", re.search(r'const BIC = \{(.*)\n?', open(f'{D}/../../src/ui/city.js').read())[1])); N = len(ALL); cw = 190
    s = Image.new('RGB', (cw*8+20, 2*400+20), '#f0e2c0'); d = ImageDraw.Draw(s); F = ImageFont.truetype(f'{D}/fonts/Alegreya.ttf', 17) if os.path.exists(f'{D}/fonts/Alegreya.ttf') else ImageFont.load_default(17)
    for q, (k, n, _) in enumerate(ALL):
        x, y = 20+q % 8*cw, 14+q//8*400; d.text((x, y), n, '#2a1a10', font=F); s.paste(im[k], (x, y+28)); s.paste(im[k].resize((64, 64), Image.LANCZOS), (x, y+200)); s.paste(im[k].resize((40, 40), Image.LANCZOS), (x+76, y+212))
        b = bic.get(k.split('_')[0].rstrip('2'), '')
        if b: v = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 34" width="40" height="34"><style>.f{{fill:#d8b25c}}</style><g fill="none" stroke="#8e1f1f" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round">{b}</g></svg>', width=80)))).convert('RGBA'); s.paste(v, (x, y+290), v)
        d.text((x, y+268), 'сейчас', '#5e4a33', font=ImageFont.truetype(f'{D}/fonts/Alegreya.ttf', 14))
    s.save(sys.argv[1], quality=88)
