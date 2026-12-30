"""Лист людей с прозрачностью из белого и чёрного снимков.  python3 men.py белый.png чёрный.png выход.webp [ширина] [качество]"""
import sys, os, numpy as np
from PIL import Image
from paint import paint
w, b = (np.asarray(Image.open(p).convert('RGB'), float)/255 for p in sys.argv[1:3]); al = np.clip(1-(w-b).mean(2), 0, 1); al[al < .02] = 0
rgb = np.where(al[..., None] > 0, b/np.maximum(al, .02)[..., None], .5); im = np.asarray(paint(Image.fromarray((np.clip(rgb, 0, 1)*255).astype('uint8')), 11), float)
o = Image.fromarray(np.dstack([im, al*255]).astype('uint8'), 'RGBA'); W = int(sys.argv[4]) if len(sys.argv) > 4 else o.width
o = o.resize((W, round(o.height*W/o.width)), Image.LANCZOS); o.save(sys.argv[3], quality=int(sys.argv[5]) if len(sys.argv) > 5 else 82, alpha_quality=80, method=6); print(sys.argv[3], o.size, os.path.getsize(sys.argv[3])//1024, 'KB')
