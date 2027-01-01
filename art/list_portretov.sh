#!/bin/zsh
# Лист портретов: сверху как в dev, снизу новое; крупно 300×375 вдвое и плитка 120×150. zsh art/list_portretov.sh вых.jpg p_az_23 p_ir_10 …   (новое — art/ws/out/<id>.jpg)
o=${1:a}; shift; cd ${0:a:h}/..; git fetch -q
~/khanates-blender/bin/python - $o $@ <<'P'
import sys, io, os, subprocess
from PIL import Image, ImageDraw
o, *I = sys.argv[1:]; S = Image.new('RGB', (len(I) * 620 + 10, 1900), (24, 22, 20)); d = ImageDraw.Draw(S)
def star(i):
    b = subprocess.run(['git', 'show', f'origin/dev:src/img/por/{i}.jpg'], capture_output=True).stdout; return Image.open(io.BytesIO(b)).convert('RGB') if b else None
def nov(i):
    f = f'art/ws/out/{i}.jpg'
    if not os.path.exists(f): return None
    im = Image.open(f).convert('RGB'); q = im.width // 160; return im.crop((q, q * 5 // 4, im.width - q, im.height - q * 5 // 4)).resize((300, 375), Image.LANCZOS)
for n, i in enumerate(I):
    for r, im in enumerate((star(i), nov(i))):
        x, y = 10 + n * 620, 10 + r * 945
        if im is None: d.text((x, y), i + ': no file', fill='white'); continue
        S.paste(im.resize((600, 750), Image.LANCZOS), (x, y)); S.paste(im.resize((120, 150), Image.LANCZOS), (x, y + 760)); d.text((x + 140, y + 770), i + (' dev' if r == 0 else ' new'), fill='white')
S.save(o, quality=90); print(o, S.size)
P
