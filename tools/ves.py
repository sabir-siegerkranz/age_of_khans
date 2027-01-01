# Файлы для глаз: размер, вес, растянутость. <khanates-team>/.venv/bin/python ves.py <папка игры> [файл или папка …]; без списка — вся src/img, src/tex, src/ui
import sys, os, glob
from PIL import Image, ImageFilter, ImageChops, ImageStat
R = sys.argv[1]; what = [os.path.join(R, x) if not os.path.isabs(x) else x for x in sys.argv[2:]] or [os.path.join(R, 'src', d) for d in ('img', 'tex', 'ui')]
files = [f for w in what for f in (glob.glob(w + '/**/*', recursive=True) if os.path.isdir(w) else [w]) if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))]
def rule(f, im):  # (ширина, высота, предел КБ, источник)
    b = os.path.basename(f)
    if '/por/' in f: return (300, 375, None, 'ТЗ 4.13')
    if b.startswith('ev-'): return (1600, 900, 250, 'ТЗ 7')
    if b.startswith('court_') and os.path.exists(os.path.splitext(f)[0] + '.json'): return (1920, 1080, 450, 'INSTRUMENTY')
    return None
bad = 0; total = 0; rest = 0
for f in sorted(files):
    kb = os.path.getsize(f) / 1024; total += kb; im = Image.open(f); r = rule(f, im); no = []
    if r:
        if im.size != r[:2]: no.append('размер %d×%d вместо %d×%d, %s' % (*im.size, *r[:2], r[3]))
        if r[2] and kb > r[2]: no.append('%.0f КБ при пределе %d, %s' % (kb, r[2], r[3]))
        g = im.convert('L'); h = g.resize((g.width // 2, g.height // 2), Image.BICUBIC).resize(g.size, Image.BICUBIC)
        if ImageStat.Stat(ImageChops.difference(g, h)).mean[0] < .35: no.append('похоже на растянутую: мелких деталей нет, посмотри глазами')
    else: rest += 1
    if no: bad += 1; print('НЕТ ', os.path.relpath(f, R), '—', '; '.join(no))
b = os.path.join(R, 'Khanates.html')
if not sys.argv[2:] and os.path.exists(b):
    mb = os.path.getsize(b) / 1048576; print('Сборка %.1f МБ из 40, ТЗ 2' % mb); bad += mb > 40
print('%s: файлов %d, %.1f МБ; без правила в ТЗ %d' % ('ВЕС: НЕЧИСТО, %d' % bad if bad else 'ВЕС: ЧИСТО', len(files), total / 1024, rest)); sys.exit(1 if bad else 0)
