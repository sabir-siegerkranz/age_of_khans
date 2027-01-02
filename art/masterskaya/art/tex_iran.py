"""ART-41. Фактуры айвана Ирана по znaniya/iran.md: золотые цветы и птицы по синему, две ниши с фигурой в рост, потолок из мелких квадратов с нечитаемым письмом, алый ковёр, изразцовый борт помоста.
python3 tex_iran.py -> iran/*.png"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import ornament as O
O.D = O.HERE + '/iran'; os.makedirs(O.D, exist_ok=True)
src = open(O.HERE + '/tex_baku.py').read(); D = O.D + '/'; exec(src[src.index("c_ = lambda"):src.index("carpet('carpet1.png')")])
carpet('carpet1.png', 250, 410, c_('8e1f1c'), c_('1c3058'), 5, 3, 1); carpet('carpet2.png', 190, 460, c_('9a2620'), c_('1e3a50'), 8, 3, 1)
carpet('carpet1_znd.png', 250, 410, c_('a86a34'), c_('3a2c22'), 15, 3, 1); carpet('carpet2_znd.png', 190, 460, c_('7a5a3a'), c_('4a5a50'), 18, 3, 1); carpet('carpet1_qaj.png', 250, 410, c_('22385e'), c_('7a1e22'), 25, 3, 1); carpet('carpet2_qaj.png', 190, 460, c_('1e4a44'), c_('7a2420'), 28, 3, 1)
GO, GL, GD = (206, 158, 66), (236, 202, 122), (146, 100, 34)
def sostar(m, seed=1, k=.24):   # потёртость, пятна и слабый рельеф кисти: стена, а не печать
    W, H = m.size; r = np.random.RandomState(seed); a = np.asarray(m.filter(ImageFilter.GaussianBlur(1.1))).astype(float); big = np.asarray(Image.fromarray((r.rand(max(2, H // 90), max(2, W // 90)) * 255).astype('uint8')).resize((W, H), Image.BICUBIC)).astype(float) / 255; f = np.asarray(Image.fromarray((r.rand(H // 3, W // 3) * 255).astype('uint8')).resize((W, H), Image.BICUBIC)).astype(float) / 255
    return Image.fromarray(np.clip(a * (1 - k / 2 + k * big[..., None]) * (.94 + .12 * f[..., None]), 0, 255).astype('uint8'))
def list_(d, x, y, a, L, w, c):   # лист: две дуги
    P = [(x + L * t * math.cos(a) - w * math.sin(math.pi * t) * s * math.sin(a), y + L * t * math.sin(a) + w * math.sin(math.pi * t) * s * math.cos(a)) for s, T in ((1, range(9)), (-1, range(8, -1, -1))) for t in (q / 8 for q in T)]; d.polygon(P, fill=c)
def cvet(d, x, y, r, kind, a0=0):   # золотой цветок трёх видов
    if kind == 0:
        for q, c, rr in ((0, GO, 1), (.39, GL, .68)): [d.ellipse([x + r * rr * .62 * math.cos(a0 + q + i * math.pi / 4) - r * rr * .34, y + r * rr * .62 * math.sin(a0 + q + i * math.pi / 4) - r * rr * .34, x + r * rr * .62 * math.cos(a0 + q + i * math.pi / 4) + r * rr * .34, y + r * rr * .62 * math.sin(a0 + q + i * math.pi / 4) + r * rr * .34], fill=c, outline=GD, width=3) for i in range(8)]
        d.ellipse([x - r * .22, y - r * .22, x + r * .22, y + r * .22], fill=(150, 44, 34), outline=GD, width=3)
    elif kind == 1:   # гвоздика-веер
        for i in range(-3, 4): list_(d, x, y + r * .3, a0 + i * .34, r * 1.35, r * .17, GL if i % 2 else GO)
        list_(d, x, y + r * .4, a0 + math.pi, r * .55, r * .2, GD)
    else:
        for i in range(5): list_(d, x, y, a0 + i * 2 * math.pi / 5, r, r * .34, GL if i % 2 else GO)
        d.ellipse([x - r * .18, y - r * .18, x + r * .18, y + r * .18], fill=GD)
def ptica(d, x, y, s, f=1):   # птица на ветке: тело, крыло, хвост, клюв
    X = lambda u: x + f * s * u; Y = lambda v: y + s * v
    d.polygon([(X(-.55), Y(.10)), (X(-1.55), Y(.62)), (X(-1.40), Y(.78)), (X(-.40), Y(.36))], fill=GO, outline=GD); P = [(X(.62 * math.cos(t) - .02), Y(.34 * math.sin(t) + .05 - .28 * math.cos(t))) for t in np.linspace(0, 6.28, 30)]; d.polygon(P, fill=GL, outline=GD)
    bx = sorted((X(.42), X(.94))); d.ellipse([bx[0], Y(-.62), bx[1], Y(-.12)], fill=GL, outline=GD, width=3); d.polygon([(X(.90), Y(-.44)), (X(1.20), Y(-.34)), (X(.90), Y(-.28))], fill=(150, 44, 34)); ex = X(.74); d.ellipse([ex - s * .05, Y(-.43), ex + s * .05, Y(-.33)], fill=(20, 20, 30))
    for i in range(3): list_(d, X(.28), Y(-.10 + i * .10), math.pi * (1 if f > 0 else 0) + f * (-.35 + i * .06), s * (.95 - .12 * i), s * .14, (GO, GD, GO)[i])
    for q in (.0, .2): d.line([(X(q), Y(.36)), (X(q + .05), Y(.62))], fill=GD, width=4)
def stena(n, W, H, seed):   # золото по лазури: вьющиеся стебли, крупные цветы, птицы
    random.seed(seed); m = Image.new('RGB', (W, H), (26, 52, 118)); d = ImageDraw.Draw(m)
    for s in range(900): x, y = random.random() * W, random.random() * H; d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(44, 76, 148))
    def half(f):
        Xc = W / 2
        for k, y0 in enumerate(np.arange(-.02, 1.02, .145)):
            y = H * y0; amp = W * (.15 if k % 2 else .33); pts = [(Xc + f * (W * .02 + amp * t * 1.25 + 26 * math.sin(t * 7 + k)), y + H * .075 * math.sin(t * 3.6 + k * 1.3)) for t in np.linspace(0, 1, 50)]; d.line(pts, fill=GD, width=13, joint='curve'); d.line(pts, fill=GO, width=7, joint='curve')
            for i in range(6, 50, 8):
                x, yy = pts[i]; a = math.atan2(pts[min(49, i + 1)][1] - pts[i - 1][1], pts[min(49, i + 1)][0] - pts[i - 1][0]); [list_(d, x, yy, a + q * .9, 74, 17, GO if q > 0 else GD) for q in (1, -1)]
            x, yy = pts[-1]; cvet(d, x, yy, 62 + 14 * (k % 3), k % 3, -math.pi / 2); x, yy = pts[26]; cvet(d, x, yy - 52, 36, (k + 1) % 3, -math.pi / 2)
            if k in (1, 3, 5): x, yy = pts[40]; ptica(d, x - f * 30, yy - 66, 62, -f)
    half(1); half(-1); S = [(W / 2 + 20 * math.sin(t * 20), H * t) for t in np.linspace(0, 1, 120)]; d.line(S, fill=GD, width=20, joint='curve'); d.line(S, fill=GO, width=12, joint='curve'); [cvet(d, W / 2, H * q, 92, 0, .2) for q in (.13, .42, .71, .96)]
    for w, c in ((44, (118, 30, 28)), (30, GO), (12, (26, 52, 118))): d.rectangle((w // 2, w // 2, W - w // 2, H - w // 2), outline=c, width=max(6, w // 4))
    sostar(m, seed).save(D + n)
stena('sinyaya.png', 1500, 1400, 4)
def pismo(n=9, S=220):   # мелкие квадраты; строка похожа на письмо, но не читается
    random.seed(8); W = n * S; m = Image.new('RGB', (W, W), (94, 52, 30)); d = ImageDraw.Draw(m); bg = [(30, 58, 120), (128, 36, 30), (38, 84, 74)]
    for j in range(n):
        for i in range(n):
            x, y = i * S, j * S; d.rectangle((x + 8, y + 8, x + S - 8, y + S - 8), fill=GD); d.rectangle((x + 16, y + 16, x + S - 16, y + S - 16), fill=bg[(i + 2 * j) % 3]); px = x + S - 38; by = y + S * .58
            while px > x + 44:
                w = random.uniform(18, 46); k = random.choice((0, 1, 1, 2, 3))
                if k == 0: d.line([(px, by), (px - 4, by - S * .30)], fill=GL, width=9)
                elif k == 1: d.arc([px - w, by - 20, px, by + 18], 0, 180, fill=GL, width=9)
                elif k == 2: d.arc([px - w, by - 6, px, by + 44], 10, 200, fill=GL, width=9)
                else: d.line([(px, by), (px - w, by - 3)], fill=GL, width=9); d.ellipse([px - w / 2 - 7, by - 34, px - w / 2 + 7, by - 20], outline=GL, width=7)
                if random.random() < .5: q = px - w / 2; dy = random.choice((-44, 34)); d.ellipse([q - 5, by + dy - 5, q + 5, by + dy + 5], fill=GL)
                px -= w * .9
    sostar(m, 5, .3).save(D + 'potolok.png')
pismo()
def figura(n, robe, sash, hat, seed, f=1):   # роспись в нише: вельможа в рост, плоско, как старая стенная живопись; не портрет
    W, H = 560, 1120; m = Image.new('RGB', (W, H), (150, 112, 58)); d = ImageDraw.Draw(m); X = lambda u: W / 2 + f * u; out = (52, 34, 24)
    for i in range(9): cvet(d, 60 + (i % 3) * 220, 90 + (i // 3) * 210, 30, i % 3, -1.57)
    d.rectangle((0, H - 190, W, H), fill=(74, 82, 52)); pg = lambda P, c: (d.polygon([(X(a), b) for a, b in P], fill=c), d.line([(X(a), b) for a, b in P + P[:1]], fill=out, width=6, joint='curve'))
    pg([(-48, 930), (-40, 1040), (-96, 1062), (-98, 1040), (-76, 930)], (118, 40, 30)); pg([(48, 930), (40, 1046), (104, 1066), (104, 1044), (76, 930)], (118, 40, 30))
    pg([(-62, 400), (62, 400), (82, 560), (70, 640), (150, 950), (60, 972), (-60, 972), (-150, 950), (-70, 640), (-82, 560)], robe); [d.line([(X(a), 660), (X(b), 955)], fill=tuple(int(c * .7) for c in robe), width=7) for a, b in ((-40, -98), (-8, -30), (24, 40), (48, 104))]
    pg([(-60, 405), (-112, 440), (-118, 590), (-22, 622), (-16, 594), (-84, 566), (-76, 470)], robe); pg([(60, 405), (112, 440), (118, 590), (22, 622), (16, 594), (84, 566), (76, 470)], robe); pg([(-78, 606), (78, 606), (80, 662), (-80, 662)], sash); pg([(10, 660), (44, 660), (58, 800), (22, 806)], sash)
    for a in (-22, 22): d.ellipse([X(a) - 20, 590, X(a) + 20, 624], fill=(206, 160, 118), outline=out, width=4)
    pg([(-22, 360), (22, 360), (28, 412), (0, 440), (-28, 412)], (206, 160, 118)); d.ellipse([X(0) - 54, 236, X(0) + 54, 384], fill=(212, 168, 126), outline=out, width=5); d.pieslice([X(0) - 52, 262, X(0) + 52, 412], 12, 168, fill=(40, 28, 24)); d.ellipse([X(4) - 15, 342, X(4) + 15, 352], fill=(160, 74, 60))
    for a in (-20, 24): d.line([(X(a - 13), 296), (X(a + 13), 296)], fill=out, width=6); d.arc([X(a) - 20, 272, X(a) + 20, 296], 190, 350, fill=out, width=6)
    d.line([(X(4), 300), (X(10), 330), (X(0), 334)], fill=(130, 84, 56), width=4); pg([(-58, 262), (-44, 150), (-16, 172), (0, 134), (16, 172), (44, 150), (58, 262)], hat); pg([(-66, 226), (66, 226), (70, 272), (-70, 272)], (224, 208, 172))
    g = sostar(m, seed, .5); a = np.asarray(g).astype(float); g = Image.fromarray(np.clip(a * .86 + np.array((150, 118, 74)) * .14, 0, 255).astype('uint8')); g.save(D + n)
if not os.path.exists(D + 'fig1_r.png'): figura('fig1.png', (64, 92, 84), (150, 44, 34), (150, 34, 30), 11); figura('fig2.png', (126, 52, 40), (196, 150, 66), (150, 34, 30), 12, -1)   # черновые; настоящие пишет lyudi/dvor/figury_iran.py с нашей модели
def bort(W=2000, H=220):   # борт помоста: лазурный изразец
    m = Image.new('RGB', (W, H), (34, 92, 120)); d = ImageDraw.Draw(m)
    for i in range(W // 200 + 1): x = i * 200; d.polygon([(x, 20), (x + 92, H / 2), (x, H - 20), (x - 92, H / 2)], fill=(26, 52, 118), outline=GL, width=6); cvet(d, x, H / 2, 46, 0); cvet(d, x + 100, H / 2, 24, 2)
    for y in (0, H - 14): d.rectangle((0, y, W, y + 14), fill=GO)
    sostar(m, 7).save(D + 'bort.png')
bort()

def cokol(W=1240, H=460):   # расписная панель цоколя: охра, ветвь гвоздик из вазы в обе стороны
    random.seed(21); m = Image.new('RGB', (W, H), (196, 150, 84)); d = ImageDraw.Draw(m); RE, GR = (150, 44, 34), (52, 84, 62)
    for f in (1, -1):
        P = [(W / 2 + f * (20 + 540 * t), H * .62 - 110 * math.sin(t * 6.0) * (1 - .35 * t)) for t in np.linspace(0, 1, 60)]; d.line(P, fill=GR, width=9, joint='curve')
        for i in range(5, 58, 6): x, y = P[i]; [list_(d, x, y, (0 if f > 0 else math.pi) + q * 1.0, 62, 14, GR) for q in (1, -1)]
        for i, r in ((15, 46), (31, 50), (46, 44), (59, 38)):
            x, y = P[i]; [list_(d, x, y + 12, -math.pi / 2 + k * .42, r * 1.25, r * .2, RE if k % 2 else (206, 92, 60)) for k in range(-2, 3)]; list_(d, x, y + 16, math.pi / 2, r * .5, r * .2, GR)
    d.ellipse([W / 2 - 62, H * .50, W / 2 + 62, H * .86], fill=(34, 74, 110), outline=GD, width=6); d.rectangle((W / 2 - 26, H * .40, W / 2 + 26, H * .54), fill=(34, 74, 110), outline=GD, width=5); cvet(d, W / 2, H * .68, 36, 0); cvet(d, W / 2, H * .30, 54, 1, -math.pi / 2)
    for w, c in ((16, (34, 74, 110)), (24, GD)): d.rectangle((w, w, W - w, H - w), outline=c, width=9)
    sostar(m, 9, .3).save(D + 'cokol.png')
cokol()
