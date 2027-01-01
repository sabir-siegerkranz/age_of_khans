"""ART-49. Картинки открытой галереи Баку: небо с морем, карта берега, расписная панель с птицей.  python3 tex_more.py -> more/*.png"""
import math, random, os
from PIL import Image, ImageDraw, ImageFilter
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'more/'); os.makedirs(O, exist_ok=True); rg = random.Random(5); mixc = lambda a, b, t: tuple(round(p + (q - p) * t) for p, q in zip(a, b))
def more():   # 80 x 28 метров картины на ширину 2400: горизонт на доле GZ высоты
    W, H = 2400, 840; GZ = 560; m = Image.new('RGB', (W, H)); d = ImageDraw.Draw(m)
    for y in range(GZ): t = (y / GZ) ** 1.6; d.line((0, y, W, y), fill=mixc((92, 142, 190), (206, 220, 222), t))
    for y in range(GZ, H): t = ((y - GZ) / (H - GZ)) ** .55; d.line((0, y, W, y), fill=mixc((74, 124, 150), (18, 74, 112), t))
    c = Image.new('L', (W, H), 0); q = ImageDraw.Draw(c)   # редкие полуденные облака у горизонта
    for _ in range(9):
        x, y, w = rg.uniform(0, W), rg.uniform(GZ - 190, GZ - 50), rg.uniform(120, 330)
        for _ in range(26): a = rg.gauss(0, .36) * w; r = rg.uniform(8, 26) * (1 - min(.8, abs(a) / w)); q.ellipse((x + a - r * 2.4, y - r * .7, x + a + r * 2.4, y + r * .45), fill=rg.randrange(90, 170))
    m.paste((244, 240, 230), (0, 0), c.filter(ImageFilter.GaussianBlur(7))); g = Image.new('L', (W, H), 0); q = ImageDraw.Draw(g)
    for _ in range(5200):   # рябь: у горизонта мельче
        y = GZ + 3 + (H - GZ - 4) * rg.random() ** 1.6; k = (y - GZ) / (H - GZ); x = rg.uniform(0, W); w = 3 + 26 * k * rg.random(); q.line((x - w, y, x + w, y), fill=rg.randrange(40, 130), width=1 + int(k * 2))
    m.paste((150, 190, 204), (0, 0), g.filter(ImageFilter.GaussianBlur(.8))); m.save(O + 'more.png')
def karta():   # берег от Дербента до Ленкорани с Апшероном; подписей нет, чтобы не выдумывать букв
    W, H = 900, 1200; m = Image.new('RGB', (W, H), (214, 192, 146)); d = ImageDraw.Draw(m)
    for _ in range(420): x, y, r = rg.uniform(0, W), rg.uniform(0, H), rg.uniform(4, 60); d.ellipse((x - r, y - r, x + r, y + r), outline=mixc((214, 192, 146), (184, 156, 106), rg.random() * .5))
    m = m.filter(ImageFilter.GaussianBlur(5)); d = ImageDraw.Draw(m); INK = (66, 42, 26)
    K = [(250, -20), (285, 90), (330, 200), (360, 300), (430, 380), (520, 430), (640, 452), (735, 440), (742, 470), (650, 505), (560, 520), (500, 560), (452, 650), (430, 730), (470, 790), (462, 850), (400, 900), (372, 990), (360, 1090), (330, 1220)]
    def sgl(P, n=3):
        for _ in range(n): P = [p for a, b in zip(P, P[1:]) for p in (((a[0] * 3 + b[0]) / 4, (a[1] * 3 + b[1]) / 4), ((a[0] + b[0] * 3) / 4, (a[1] + b[1] * 3) / 4))]
        return P
    B = [(x + rg.gauss(0, 1.6), y + rg.gauss(0, 1.6)) for x, y in sgl(K)]; s = m.copy(); ImageDraw.Draw(s).polygon(B + [(W, H), (W, 0)], fill=(124, 158, 158)); m = Image.blend(m, s, .55); d = ImageDraw.Draw(m)
    for k, a in ((9, .55), (19, .38), (31, .22)): d.line([(x + k, y + k * .25) for x, y in B], fill=mixc((170, 176, 152), INK, a), width=2)
    d.line(B, fill=INK, width=5)
    for x, y in ((600, 560), (640, 590), (690, 540), (540, 840), (560, 900)): d.ellipse((x - 9, y - 6, x + 9, y + 6), fill=(206, 184, 138), outline=INK, width=2)
    for _ in range(36):   # горы рядами горок
        y = rg.uniform(40, 560); x = rg.uniform(30, 190) + y * .12; r = rg.uniform(12, 24); d.line([(x - r, y + r * .6), (x - r * .2, y - r * .7), (x + r, y + r * .6)], fill=INK, width=3); d.line([(x, y - r * .4), (x + r * .4, y + r * .5)], fill=(120, 86, 54), width=2)
    for P in ([(60, 640), (190, 690), (310, 720), (430, 742)], [(40, 940), (170, 880), (300, 860), (462, 842)]): d.line(sgl(P), fill=(60, 96, 108), width=5)
    for x, y in ((300, 170), (592, 486), (388, 700), (380, 985)): d.rectangle((x - 9, y - 9, x + 9, y + 9), fill=(150, 40, 30), outline=INK, width=2); d.line((x, y - 9, x, y - 24), fill=INK, width=3)
    X, Y, R = 720, 950, 92   # роза ветров и лучи
    for k in range(16): a = k * math.pi / 8; d.line((X, Y, X + 900 * math.cos(a), Y + 900 * math.sin(a)), fill=mixc((168, 174, 150), INK, .22), width=1)
    for k in range(16):
        a = k * math.pi / 8 - math.pi / 2; r = R * (1, .5, .72, .5)[k % 4]; q = [(X + r * math.cos(a), Y + r * math.sin(a))]; [q.append((X + R * .2 * math.cos(a + s), Y + R * .2 * math.sin(a + s))) for s in (.36, 0)]; d.polygon(q + [(X, Y)], fill=(150, 40, 30) if k % 4 == 0 else INK); q2 = [q[0], (X + R * .2 * math.cos(a - .36), Y + R * .2 * math.sin(a - .36)), (X, Y)]; d.polygon(q2, fill=(226, 206, 160), outline=INK)
    d.ellipse((X - 15, Y - 15, X + 15, Y + 15), fill=(196, 148, 62), outline=INK, width=2)
    for k in (0, 1): d.rectangle((16 + 10 * k, 16 + 10 * k, W - 17 - 10 * k, H - 17 - 10 * k), outline=INK, width=4 - 2 * k)
    m.filter(ImageFilter.GaussianBlur(.7)).save(O + 'karta.png')
def panel():   # ветка граната и птица маслом по тёмно-синему, золотая кайма
    S = 2; W, H = 760 * S, 1100 * S; m = Image.new('RGB', (W, H), (190, 142, 62)); d = ImageDraw.Draw(m); AU, AU2, NV, IV, GR, GR2, RD, RD2 = (204, 156, 72), (150, 104, 40), (22, 42, 74), (226, 212, 176), (62, 98, 62), (106, 134, 76), (158, 44, 34), (208, 92, 62)
    d.rectangle((18 * S, 18 * S, W - 18 * S, H - 18 * S), fill=NV); d.rectangle((62 * S, 62 * S, W - 62 * S, H - 62 * S), fill=AU)
    for L, hor in ((W, 1), (H, 0)):
        n = round((L - 80 * S) / (34 * S)); st = (L - 80 * S) / n
        for i in range(n + 1):
            for q in (40 * S, (H if hor else W) - 40 * S): x, y = (40 * S + i * st, q) if hor else (q, 40 * S + i * st); r = (11 if i % 2 else 7) * S; d.polygon([(x - r, y), (x, y - r), (x + r, y), (x, y + r)], fill=(AU, RD2)[i % 2])
    A, B_, C_ = 72 * S, W - 72 * S, H - 72 * S; cx = W / 2; hw = (B_ - A) / 2; T = 250 * S; r_ = (hw * hw + T * T) / (2 * hw); arc = [(A + r_ - r_ * math.cos(a), 72 * S + T - r_ * math.sin(a)) for a in (math.asin(min(1, T / r_)) * k / 30 for k in range(31))]; d.polygon([(A, C_)] + arc + [(2 * cx - x, y) for x, y in arc[::-1]] + [(B_, C_)], fill=(30, 58, 84)); d.line([(A, C_)] + arc + [(2 * cx - x, y) for x, y in arc[::-1]] + [(B_, C_)], fill=AU2, width=5 * S)
    bz = lambda P, n=40: [tuple(sum(c * p[i] for c, p in zip(((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3), P)) * S for i in (0, 1)) for t in (k / n for k in range(n + 1))]
    def vetka(P, w):
        L = bz(P); [d.ellipse((x - w * S * (1 - .7 * k / 40), y - w * S * (1 - .7 * k / 40), x + w * S * (1 - .7 * k / 40), y + w * S * (1 - .7 * k / 40)), fill=(108, 74, 44)) for k, (x, y) in enumerate(L)]; return L
    def list_(x, y, a, l):
        for s, c in ((1, GR), (-1, GR2)): d.polygon([(x + l * S * (t * math.cos(a) - s * .20 * math.sin(math.pi * t) * math.sin(a)), y + l * S * (t * math.sin(a) + s * .20 * math.sin(math.pi * t) * math.cos(a))) for t in (k / 12 for k in range(13))], fill=c)
        d.line((x, y, x + l * S * math.cos(a), y + l * S * math.sin(a)), fill=AU, width=S)
    L = [vetka(P, w) for P, w in (([(250, 1010), (300, 800), (470, 690), (400, 420)], 10), ([(330, 790), (200, 700), (190, 560), (240, 450)], 6), ([(425, 620), (560, 560), (590, 470), (560, 360)], 6), ([(300, 850), (460, 830), (540, 760), (600, 690)], 6))]
    for Q in L:
        for k in range(4, 41, 4): x, y = Q[k]; a = math.atan2(y - Q[k - 2][1], x - Q[k - 2][0]); [list_(x, y, a + s * rg.uniform(.6, 1.1), rg.uniform(46, 70)) for s in (1, -1)]
    for x, y, r in ((250, 440, 44), (566, 350, 40), (606, 690, 46), (396, 400, 34)):   # гранаты
        d.ellipse([S * q for q in (x - r, y - r, x + r, y + r)], fill=RD); d.ellipse([S * q for q in (x - r * .7, y - r * .75, x + r * .1, y + r * .1)], fill=RD2); d.polygon([(S * (x + u), S * (y + v)) for u, v in ((-r * .3, -r * .9), (-r * .42, -r * 1.35), (-r * .14, -r * 1.15), (0, -r * 1.42), (r * .14, -r * 1.15), (r * .42, -r * 1.35), (r * .3, -r * .9))], fill=AU)
    px = lambda *P: [(S * x, S * y) for x, y in P]   # птица на нижней ветке
    d.polygon(px((470, 760), (330, 905), (300, 960), (345, 940), (372, 965), (400, 905), (500, 800)), fill=AU2); d.polygon(bz([(430, 800), (440, 690), (520, 650), (590, 640)]) + bz([(590, 640), (610, 740), (540, 830), (430, 800)]), fill=(44, 116, 122)); d.polygon(bz([(430, 795), (470, 720), (520, 720), (560, 735)]) + bz([(560, 735), (540, 800), (480, 820), (430, 795)]), fill=AU)
    for k in range(5): d.line(px((450 + k * 18, 790 - k * 4), (490 + k * 15, 735 + k * 4)), fill=AU2, width=3 * S)
    d.ellipse([S * q for q in (556, 590, 624, 660)], fill=(44, 116, 122)); d.ellipse([S * q for q in (568, 630, 620, 690)], fill=RD2); d.polygon(px((618, 612), (652, 628), (617, 636)), fill=AU); d.ellipse([S * q for q in (594, 608, 606, 620)], fill=IV); d.ellipse([S * q for q in (598, 611, 605, 618)], fill=(16, 14, 16))
    for x in (500, 524): d.line(px((x, 812), (x + 4, 842)), fill=AU2, width=4 * S)
    for _ in range(900): x, y = rg.uniform(0, W), rg.uniform(0, H); r = rg.uniform(1, 4); d.ellipse((x - r, y - r, x + r, y + r), fill=mixc(m.getpixel((int(min(x, W - 1)), int(min(y, H - 1)))), (196, 176, 138), .35))   # старая краска: мелкие сколы
    m.resize((W // S, H // S), Image.LANCZOS).save(O + 'panel.png')
more(); karta(); panel()
