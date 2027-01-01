"""ART-51. Чёрные точки на конях и людях: фон между кусками текстуры чёрный и на уменьшенных копиях течёт в швы. Закрашиваем фон ближайшим цветом куска, сами куски не трогаем.
python shvy.py папка_игры [вых.json] [--list лист.png]   (без вых.json — правит art/masterskaya/lyudi/host_new.json)"""
import sys, json, base64, io, os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt
G = sys.argv[1]; out = sys.argv[2]; J = json.load(open(os.path.join(G, 'src/model/host.json')))
b = lambda s, t: np.frombuffer(base64.b64decode(s), t)
for k in ('horse', 'man'):
    H = J[k]; uv = b(H['uv'], 'f4').reshape(-1, 2); ix = b(H['idx'], 'u2').reshape(-1, 3)
    for t in ('ta', 'tm', 'tn'):
        head, data = H[t].split(','); raw = base64.b64decode(data); im = Image.open(io.BytesIO(raw)).convert('RGB'); W, h = im.size
        best = None
        for flip in (0, 1):
            m = Image.new('L', (W, h), 0); d = ImageDraw.Draw(m); q = uv.copy(); q[:, 1] = 1 - q[:, 1] if flip else q[:, 1]; q = q * [W, h]
            for a in ix: d.polygon([tuple(q[i]) for i in a], fill=255, outline=255)
            m = np.asarray(m) > 0; a = np.asarray(Image.open(io.BytesIO(base64.b64decode(H['ta'].split(',')[1]))).convert('RGB').resize((W, h))).sum(2); dark = (a[m] < 12).mean(); best = min(best, (dark, flip)) if best else (dark, flip); 
            if best[1] == flip: M = m
        A = np.asarray(im); I = edt(~M, return_distances=False, return_indices=True); N = A[I[0], I[1]]; bf = io.BytesIO(); Image.fromarray(N).save(bf, 'JPEG', quality=86, subsampling=0 if t == 'tn' else 2)
        print(k, t, im.size, 'черно внутри кусков %.3f' % best[0], 'flip', best[1], 'занято %.2f' % M.mean(), len(raw) // 1000, '->', len(bf.getvalue()) // 1000, 'КБ'); H[t] = 'data:image/jpeg;base64,' + base64.b64encode(bf.getvalue()).decode()
json.dump(J, open(out, 'w'), separators=(',', ':')); print('ГОТОВО', out, os.path.getsize(out) // 1000, 'КБ')
