"""Зал в утверждённом экране дивана: все подписи открыты.
python3 divan_ekran.py зал.png зал.json папка "Şamaxı" -> папка/index.html#divan; в консоль: чьи подписи легли на чужую голову (ширина подписи прикинута, глаза главнее)"""
import sys, os, re, shutil, json
from PIL import Image
pic, js, out, name = sys.argv[1:5]; H = os.path.dirname(os.path.abspath(__file__)) + '/'; T = H + '../../../../khanates-team/specs/ui/obrazec'
shutil.rmtree(out, ignore_errors=True); shutil.copytree(T, out); Image.open(pic).convert('RGB').resize((1600, 900), Image.LANCZOS).save(out + '/img/divan.jpg', quality=92)
J = json.load(open(js)); J = J.get('seats', J); K = {'scribe': 'ledger', 'petitioner': 'petition', 'man': 'petition'}
L = {'khan': ('The khan’s seat', 'offices of the realm', 'one office stands empty'), 'ledger': ('The ledger', 'Mirzə Vəli, treasurer', '+83 every season'), 'bazaar': ('The bazaar', 'favour 62', 'content'), 'ulema': ('The ulema', 'favour 38', 'discontented'), 'poet': ('Protégés', 'Molla Pənah Vaqif', 'happy here'), 'bek': ('The nobles', 'favour 31', 'he may break away'), 'general': ('The army', 'Mehrəli bəy, general', 'loyal'), 'heir': ('The heir', 'Ağası bəy', ''), 'petition': ('A petition', 'two matters to hear', 'waits for your word')}
b, box, head = '', {}, {}
for k, v in J.items():
    head[K.get(k, k)] = v['head']; k = K.get(k, k)
    if k not in L: continue
    t, n, s = L[k]; w = max(len(t) * 1.25, len(n) * .92, len(s) * .98) + 3.2; h = 9.2 if s else 7
    b += f'<button class="k-who sh on" data-who="{k}" style="left:{v["left"]}rem;top:{v["top"]}rem;height:{v["height"]}rem;width:{v["width"]}rem"><span style="left:{(v["head"][0] - v["left"]) / v["width"] * 100 + 50}%"><i class="t">{t}</i><small>{n}</small><b class="good">{s}</b></span></button>'
    x = min(max(v['head'][0], w / 2 + 1), 155 - w / 2); box[k] = (x - w / 2 + 1.6, v['top'] - 1 - h, x + w / 2 - 1.6, v['top'] - 1)
for k, (x0, y0, x1, y1) in box.items():
    for q, (hx, hy) in head.items():
        if x0 - 2 < hx < x1 + 2 and y0 - 2.5 < hy < y1 + 2.5: print('НА ЛИЦЕ', k, '->', q)
    if y0 < 9: print('ПОД ВЕРХНЕЙ ПОЛОСОЙ', k, round(y0, 1))
    for q, r in box.items():
        if q > k and x0 < r[2] and x1 > r[0] and y0 < r[3] and y1 > r[1]: print('ПОДПИСИ СТЫКНУЛИСЬ', k, q)
h = open(out + '/index.html').read(); a = h.index('id="divan"'); z = h.index('</section>', a); d = h[a:z].replace('Qarabağ', name); B = list(re.finditer(r'<button class="k-who.*?</button>', d, re.S)); d = d[:B[0].start()] + b + d[B[-1].end():]
open(out + '/index.html', 'w').write(h[:a] + d + h[z:])
