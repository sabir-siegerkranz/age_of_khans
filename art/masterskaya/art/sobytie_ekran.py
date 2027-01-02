"""Картина в утверждённом экране события и файл в игру.
python3 sobytie_ekran.py ev_monety.png coin папка  -> папка/index.html#event с текстом из src/flavor.js и src/img/ev-coin.jpg до 250 КБ (файл пишется только с --v-igru)"""
import sys, os, re, shutil, io
from PIL import Image
pic, eid, out = sys.argv[1:4]; H = os.path.dirname(os.path.abspath(__file__)) + '/'; G = H + '../../../'; T = G + '../khanates-team/specs/ui/obrazec'
shutil.rmtree(out, ignore_errors=True); shutil.copytree(T, out); im = Image.open(pic).convert('RGB').resize((1600, 900), Image.LANCZOS); q = 90
while True:
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True, progressive=True)
    if b.tell() <= 250000 or q < 50: break
    q -= 2
open(out + '/img/saffron.jpg', 'wb').write(b.getvalue()); print(eid, 'качество', q, b.tell() // 1000, 'КБ')
if '--v-igru' in sys.argv: open(G + f'src/img/ev-{eid}.jpg', 'wb').write(b.getvalue())
f = open(G + 'src/flavor.js').read(); i = f.index(f"id: '{eid}'"); e = f.find("\n  { id: '", i); e = e if e > 0 else i + 4000; s = f[i:e]; S = r"(?:'((?:[^'\\]|\\.)*)'|(?:\(\) => )?`([^`]*)`)"
u = lambda m: re.sub(r'\$\{[^}]*\}', 'Bakı', (m[1] or m[2] or '').replace("\\'", '’')); t = u(re.search(r"\bt: " + S, s)); x = u(re.search(r"\bx: " + S, s)); o = [(u(re.match(S, m)), u(re.match(S + r"\s*,\s*" + S, m) and re.match(S, m[re.match(S, m).end():].lstrip(', ')))) for m in re.findall(r"\[('(?:[^'\\]|\\.)*',\s*'(?:[^'\\]|\\.)*')", s[re.search(r"\bx: " + S, s).end():])]
h = open(out + '/index.html').read(); a = h.index('id="event"'); z = h.index('</section>', a); d = h[a:z]; d = d.replace('Şuşa, the khan’s table, spring 1748', 'Bakı, spring 1748'); d = re.sub(r'<h1>.*?</h1><p>.*?</p>', lambda m: f'<h1>{t}</h1><p>{x}</p>', d, count=1); B = list(re.finditer(r'<button.*?</button>', d, re.S))
bs = ''.join(f'<button class="hit">“{p}”<br><span class="dim" style="font-size:2.1rem">{q_}</span></button>' for p, q_ in o)
if B: d = d[:B[0].start()] + bs + d[B[-1].end():]
open(out + '/index.html', 'w').write(h[:a] + d + h[z:])
