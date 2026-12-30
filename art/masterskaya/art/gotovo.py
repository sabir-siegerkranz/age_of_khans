"""Чистовой зал в игру: темнее верх под вкладки, мягкий край, JPEG 1920×1080 до 450 КБ и места людей видом SEATS.
python3 gotovo.py зал.png зал.json куда/имя   -> имя.jpg, имя.json"""
import sys, json, os
import numpy as np
from PIL import Image
src, js, out = sys.argv[1:4]; im = Image.open(src).convert('RGB'); W, H = im.size; a = np.asarray(im).astype(float) / 255; y = np.linspace(0, 1, H)[:, None, None]; x = np.linspace(-1, 1, W)[None, :, None]
s = lambda p, q, t: (lambda k: k * k * (3 - 2 * k))(np.clip((t - p) / (q - p), 0, 1)); a = a * (.34 + .66 * s(.0, .30, y)) * (1 - .22 * s(.72, 1, y)) * (1 - .30 * s(.62, 1.05, np.abs(x))); a = np.clip(a, 0, 1); g = a.mean(2, keepdims=True); a = np.clip(g + (a - g) * 1.06, 0, 1); im = Image.fromarray((a * 255 + .5).astype('uint8'))
if '--as-is' not in sys.argv: im = im.resize((1920, 1080), Image.LANCZOS)
q = 92
while True:
    im.save(out + '.jpg', quality=q, optimize=True, progressive=True)
    if os.path.getsize(out + '.jpg') <= 450000 or q < 60: break
    q -= 2
J = json.load(open(js)); K = dict(khan='khan', ledger='scribe', bazaar='bazaar', ulema='ulema', poet='poet', bek='bek', general='general', heir='heir', petition='petitioner')
r = dict(SEATS={k: [round(min(160, max(0, J[v]['left'])), 1), J[v]['top'], round(min(90 - J[v]['top'], J[v]['height']), 1), J[v]['width']] for k, v in K.items() if v in J}, head={k: J[v]['head'] for k, v in K.items() if v in J}, feet={k: J[v]['feet'] for k, v in K.items() if v in J}); open(out + '.json', 'w').write(json.dumps(r, separators=(', ', ': '))); print(q, os.path.getsize(out + '.jpg') // 1000, 'КБ', r['SEATS'])
