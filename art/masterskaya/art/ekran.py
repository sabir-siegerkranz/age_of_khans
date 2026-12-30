"""Зал в утверждённом экране дивана: копия specs/ui/obrazec с нашей картинкой, флагом и местами людей.
python ekran.py зал.(png|jpg) зал.json папка-куда  -> папка/index.html#divan"""
import sys, os, re, json, shutil
pic, js, out = sys.argv[1:4]; T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../khanates-team/specs/ui/obrazec'); shutil.rmtree(out, ignore_errors=True); shutil.copytree(T, out); shutil.copy(pic, out + '/img/zal' + os.path.splitext(pic)[1]); J = json.load(open(js)); I = {'ledger': 'scribe', 'petition': 'petitioner'}
h = open(out + '/index.html').read().replace('url(img/divan.jpg)', 'url(img/zal%s)' % os.path.splitext(pic)[1])
def f(m):
    b = J.get(I.get(m[1], m[1])); return m[0] if not b else f'data-who="{m[1]}" style="' + ';'.join(f'{k}:{b[k]}rem' for k in ('left', 'top', 'height', 'width')) + '"'
h = re.sub(r'data-who="([a-z]+)" style="[^"]*"', f, h); fl = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../src/flags'); g = [x for x in os.listdir(fl) if x.startswith('bak')] if os.path.isdir(fl) else []
i = h.index('id="divan"'); e = h.index('</section>', i); d = h[i:e]
if g: shutil.copy(os.path.join(fl, g[0]), out + '/img/' + g[0]); d = d.replace('img/flag-kar.png', 'img/' + g[0])
for a, b in (('Qarabağ', 'Bakı'), ('Hacı Səlim', 'Hacı Qasım'), ('Axund Yusif', 'Axund Əbdülrəhim')): d = d.replace(a, b)
if os.environ.get('BOX'): d = d.replace('class="k-who sh"', 'class="k-who sh on"').replace('<button class="k-who', '<button data-b class="k-who'); h = h.replace('</style>', '[data-b]{outline:.2rem solid #7fd0ff!important}</style>', 1)
open(out + '/index.html', 'w').write(h[:i] + d + h[e:])
