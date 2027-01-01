"""ART-38: у p_ir_04 кончик калама торчал из-за чалмы ни на чём. Стирает его по контуру на прозрачном фоне; только для рендера 720x900 от 01.01, 12:12. python bez_kalama.py p_ir_04.png"""
import sys, numpy as np
from PIL import Image, ImageDraw
f = sys.argv[1]; im = Image.open(f).convert('RGBA'); S = 4; m = Image.new('L', (im.width * S, im.height * S), 0)
K = [(70, 130), (165, 140), (250, 322), (263, 392), (252, 418), (243, 450), (240, 494), (225, 488), (130, 360)]   # точки на увеличенном вчетверо куске от (80, 60)
ImageDraw.Draw(m).polygon([(x + 80 * S, y + 60 * S) for x, y in K], fill=255); m = np.asarray(m.resize(im.size, Image.BOX)) / 255.
a = np.array(im); a[..., 3] = (a[..., 3] * (1 - m)).astype('uint8'); Image.fromarray(a).save(f); print('стёрто точек', int((m > .5).sum()))
# та же отделка под масло, что в praviteli.py: лицо почти не трогается
import os, hashlib
sys.argv = ['x', 'y']; import praviteli, post
pid = 'p_ir_04'; C = praviteli.spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); post.oil(f, C['tint'], seed, C['light'].get('side', -1), (400, 470, 115, 135)).save(f[:-3] + 'jpg', quality=94); print('карточка', f[:-3] + 'jpg')
