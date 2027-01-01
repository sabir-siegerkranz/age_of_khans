"""ART-36. Фактуры зала Шеки по znaniya/seki.md: наборный потолок, шебеке (ромбы на синем внизу, мелкие звёзды вверху), роспись на оливковом, синий по белому фриз, ковёр ширванского рисунка.
python3 tex_seki.py -> seki/*.png"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import ornament as O
O.D = O.HERE + '/seki'; os.makedirs(O.D, exist_ok=True)
src = open(O.HERE + '/tex_baku.py').read(); i, j = src.index("c_ = lambda"), src.index("carpet('carpet1.png')"); D = O.D + '/'; exec(src[i:j])   # узлы и рисунок ковра общие
k = src.index('def wear('); exec(src[k:src.index('O.panel(')])
S_ = src.index('def shebeke('); exec(src[S_:src.index("shebeke('sheb')")])
# ---- ковёр: ширванский, мелкие звёзды и ромбы по красному и синему полю, без буты
carpet('carpet1.png', 250, 410, c_('6e1f1c'), c_('1b2c50'), 7, 3, 1); carpet('carpet2.png', 190, 460, c_('22365a'), c_('7c2420'), 9, 3, 1)
def star(d, x, y, r, r2, n, c, a0=0, o=None, w=3): d.polygon([(x + (r if i % 2 == 0 else r2) * math.cos(a0 + i * math.pi / n), y + (r if i % 2 == 0 else r2) * math.sin(a0 + i * math.pi / n)) for i in range(2 * n)], fill=c, outline=o, width=w)
# ---- шебеке: рама ореховая, стёкла синие, голубые, жёлтые, красные
def romby(nx=8, ny=8, S=150):   # низ окна: ромбы на синем
    K = 2; s = S * K; W, H = nx * s, ny * s; g = Image.new('RGB', (W, H), (24, 62, 168)); d = ImageDraw.Draw(g); l = Image.new('L', (W, H), 0); e = ImageDraw.Draw(l); C = [(232, 168, 30), (190, 24, 28), (96, 186, 206), (240, 222, 170)]
    for j in range(-1, ny + 1):
        for i in range(-1, nx + 1):
            for dx, dy, q in ((0, 0, 0), (.5, .5, 1)):
                x, y = (i + .5 + dx) * s, (j + .5 + dy) * s; z = lambda r: [(x, y - r), (x + r, y), (x, y + r), (x - r, y), (x, y - r)]
                d.polygon(z(s * .5), fill=(24, 62, 168) if q else (40, 110, 196)); e.line(z(s * .5), fill=255, width=16); d.polygon(z(s * .27), fill=C[(i + j + 2 * q) % 4]); e.line(z(s * .27), fill=255, width=11)
                for a in range(4): p, u = z(s * .5)[a], z(s * .27)[a]; e.line([p, u], fill=255, width=9)
    return g, l
def zvezdy(nx=8, ny=8, S=150):   # верх окна: мелкие восьмиконечные звёзды
    K = 2; s = S * K; W, H = nx * s, ny * s; g = Image.new('RGB', (W, H), (58, 104, 190)); d = ImageDraw.Draw(g); l = Image.new('L', (W, H), 0); e = ImageDraw.Draw(l); C = [(24, 62, 168), (190, 24, 28), (232, 168, 30), (96, 186, 206)]
    for j in range(-1, ny + 1):
        for i in range(-1, nx + 1):
            x, y = (i + .5) * s, (j + .5) * s; P = [(x + (.5 if a % 2 == 0 else .36) * s * math.cos(a * math.pi / 8), y + (.5 if a % 2 == 0 else .36) * s * math.sin(a * math.pi / 8)) for a in range(17)]; c = C[(i + 2 * j) % 4]
            d.polygon(P, fill=c); e.line(P, fill=255, width=14, joint='curve'); q = [(x + .21 * s * math.cos(a * math.pi / 4 + .393), y + .21 * s * math.sin(a * math.pi / 4 + .393)) for a in range(9)]; d.polygon(q, fill=C[(i + 2 * j + 2) % 4]); e.line(q, fill=255, width=10)
            for a in range(8): e.line([q[a], P[(2 * a + 1) % 16]], fill=255, width=9)
            x2, y2 = x + s / 2, y + s / 2; r = s * .15; z = [(x2, y2 - r), (x2 + r, y2), (x2, y2 + r), (x2 - r, y2), (x2, y2 - r)]; d.polygon(z, fill=(40, 110, 196)); e.line(z, fill=255, width=10)
    return g, l
(g1, l1), (g2, l2) = zvezdy(ny=4), romby(ny=8)
for n, a, b in (('sheb_g', g1, g2), ('sheb_l', l1, l2)): W, H = a.size; m = Image.new(a.mode, (W, H + b.height)); m.paste(a, (0, 0)); m.paste(b, (0, H)); m.resize((m.width // 2, m.height // 2), Image.LANCZOS).save(D + n + '.png')
# ---- потолок: дерево набором, звёзды с чёрным контуром и светлыми цветами
def potolok(n=5, S=420):
    W = n * S; m = Image.new('RGB', (W, W), (122, 70, 34)); d = ImageDraw.Draw(m); bl, oc, rd, gr, bu, iv = (22, 16, 14), (196, 138, 58), (128, 42, 30), (58, 84, 58), (40, 66, 100), (224, 204, 160)
    for j in range(-1, n + 1):
        for i in range(-1, n + 1):
            x, y = (i + .5) * S, (j + .5) * S; h = S / 2
            d.rectangle((x - h, y - h, x + h, y + h), fill=(112, 62, 30), outline=bl, width=9)
            for a in range(4):   # квадраты в углах: четверть звезды соседей
                cx, cy = x + h * (1, 1, -1, -1)[a], y + h * (1, -1, 1, -1)[a]; star(d, cx, cy, S * .20, S * .125, 4, (bu, rd)[(i + j) % 2], math.pi / 4, bl, 8); d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=iv)
            star(d, x, y, S * .47, S * .33, 8, bl, math.pi / 8); star(d, x, y, S * .445, S * .31, 8, (oc, gr)[(i + j) % 2], math.pi / 8); star(d, x, y, S * .33, S * .24, 8, bl, 0); star(d, x, y, S * .31, S * .225, 8, (rd, bu)[(i + j) % 2], 0)
            d.ellipse([x - S * .155, y - S * .155, x + S * .155, y + S * .155], fill=bl)
            for a in range(8): q = a * math.pi / 4; px, py = x + S * .095 * math.cos(q), y + S * .095 * math.sin(q); d.ellipse([px - 20, py - 20, px + 20, py + 20], fill=iv); px, py = x + S * .39 * math.cos(q + .393), y + S * .39 * math.sin(q + .393); d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=iv)
            d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=oc)
    r = np.random.RandomState(3); a = np.asarray(m.filter(ImageFilter.GaussianBlur(1))).astype(float); v = np.asarray(Image.fromarray((r.rand(W, W // 60) * 255).astype('uint8')).resize((W, W), Image.BICUBIC)).astype(float) / 255; Image.fromarray(np.clip(a * (.82 + .3 * v[..., None]), 0, 255).astype('uint8')).save(D + 'potolok.png')
potolok()
# ---- роспись: тона мягче, фон оливковый; синее по белому для сталактитов
o_ = open(O.HERE + '/ornament.py').read(); BG = '#69713f'; o_ = o_[o_.index('def panel('):o_.index('# ---- фриз и цоколь')].replace("P(ar(24), IVO, INK, 14)", "P(ar(24), BG, INK, 14)"); ns = {**vars(O), 'BG': BG, 'GRN': '#31583a'}; exec(o_, ns)   # XVIII век: букет на оливковом, не на белом
for n, a, b, sd, bg in (('panel', '#7a3b2a', '#a2572f', 5, '#69713f'), ('panel2', '#3f6470', '#8a3a3a', 4, '#7b7c46'), ('panel3', '#a07c3a', '#57406a', 7, '#586a45')): ns['BG'] = bg; ns['panel'](n, a, b, sd)
def ptica(n, pts, c1, c2):   # птицы среди букета
    m = Image.open(D + n + '.png').convert('RGB'); d = ImageDraw.Draw(m); W, H = m.size
    for u, v, f in pts:
        x, y, s = u * W, v * H, W * .085; X = lambda a: x + f * s * a; Y = lambda b: y + s * b; ink = (40, 28, 22)
        d.polygon([(X(-.5), Y(.05)), (X(-1.6), Y(.55)), (X(-1.4), Y(.75)), (X(-.35), Y(.36))], fill=c2, outline=ink); d.polygon([(X(.62 * math.cos(t)), Y(.34 * math.sin(t) + .05 - .28 * math.cos(t))) for t in np.linspace(0, 6.28, 30)], fill=c1, outline=ink)
        b = sorted((X(.42), X(.94))); d.ellipse([b[0], Y(-.62), b[1], Y(-.12)], fill=c1, outline=ink, width=3); d.polygon([(X(.9), Y(-.44)), (X(1.2), Y(-.34)), (X(.9), Y(-.28))], fill=(160, 60, 40)); d.ellipse([X(.74) - s * .05, Y(-.43), X(.74) + s * .05, Y(-.33)], fill=ink)
        d.polygon([(X(.3), Y(-.12)), (X(-.25), Y(-.18)), (X(-.75), Y(.22)), (X(-.15), Y(.24))], fill=c2, outline=ink)
    m.save(D + n + '.png')
ptica('panel', ((.25, .30, 1), (.75, .30, -1)), (206, 190, 150), (70, 104, 120)); ptica('panel3', ((.24, .52, 1), (.77, .36, -1)), (190, 120, 62), (120, 50, 40))
O.frieze(); O.dado()
for i, n in enumerate(('panel', 'panel2', 'panel3', 'frieze', 'dado')): wear(n, i + 20, .26, (206, 190, 150))
