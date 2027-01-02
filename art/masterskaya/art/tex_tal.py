"""ART-44. Ткани галереи в лесу: талышский ковёр (синее поле, белая кайма с розетками), полосатый джеджим, циновка из жёлтого и чёрного тростника, шёлк с бута, роспись Гиляна.  python3 tex_tal.py -> tal/*.png"""
import os
_p = os.path.dirname(os.path.abspath(__file__)) + '/'; _s = open(_p + 'tex_aul2.py').read(); __file__ = _p + 'tex_aul2.py'; exec(_s[:_s.index('def davagin')]); H0 = _p + 'tal/'; os.makedirs(H0, exist_ok=True)
SI, KR, BE, OH, TE, ZE, GO = (28, 44, 96), (150, 30, 36), (236, 226, 198), (214, 152, 62), (26, 20, 26), (52, 110, 84), (112, 150, 172)
def rozetka(d, x, y, r, c1, c2, c3):   # цветок о восьми лепестках ступенями
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)): d.rectangle((x + dx * r * .62 - r * .30, y + dy * r * .62 - r * .30, x + dx * r * .62 + r * .30, y + dy * r * .62 + r * .30), fill=c1)
    for dx, dy in ((-1, -1), (1, 1), (-1, 1), (1, -1)): d.rectangle((x + dx * r * .5 - r * .22, y + dy * r * .5 - r * .22, x + dx * r * .5 + r * .22, y + dy * r * .5 + r * .22), fill=c2)
    d.rectangle((x - r * .34, y - r * .34, x + r * .34, y + r * .34), fill=c3); d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=c1)
def kover(name, w, h, pole, q=6):
    im = Image.new('RGB', (w, h), pole); d = ImageDraw.Draw(im); B = 31
    for j, y in enumerate(range(B + 9, h - B - 4, 14)):   # поле: ряды мелких розеток, цвет идёт наискось
        for i, x in enumerate(range(B + 9 + (j % 2) * 9, w - B - 4, 18)): c = ((KR, BE, OH), (OH, KR, BE), (BE, ZE, KR), (GO, BE, OH))[(i + j) % 4] if pole == SI else ((BE, SI, OH), (OH, ZE, BE), (GO, BE, SI))[(i + j) % 3]; rozetka(d, x, y, 6, *c)
    for k, c, t in ((0, TE, 3), (3, KR, 4), (7, BE, 17), (24, TE, 1), (25, OH, 3), (28, TE, 1), (29, KR if pole == SI else SI, 2)): d.rectangle((k, k, w - 1 - k, h - 1 - k), outline=c, width=t)
    for L, hor in ((w, 1), (h, 0)):   # белая кайма Талыша: большая розетка, затем четыре малых квадрата
        n = round((L - 31) / 28); st = (L - 31) / n
        for s in (15, (h if hor else w) - 16):
            for i in range(n + 1):
                p = 15 + i * st; f = lambda a, b: (a, b) if hor else (b, a); rozetka(d, *f(p, s), 8, *((KR, OH, SI), (SI, GO, KR), (ZE, OH, KR))[i % 3])
                if i < n: [d.rectangle((*[z - 2 for z in f(p + st / 2 + a, s + b)], *[z + 1 for z in f(p + st / 2 + a, s + b)]), fill=(KR, SI)[(a > 0) ^ (b > 0)]) for a in (-3, 3) for b in (-4, 4)]
        for p in range(4, L - 4, 6):
            for s in (4, (h if hor else w) - 6): d.rectangle((p, s, p + 2, s + 1) if hor else (s, p, s + 1, p + 2), fill=BE)
    tkan(np.asarray(im), q, .05).save(H0 + name)
def jejim(name, cv, w=300, h=200):   # шерсть с шёлком, полосы разной ширины, в широких мелкий узор
    a = np.zeros((h, w, 3)); x = 0; i = 0; r = np.random.RandomState(3)
    while x < w:
        k = (18, 3, 5, 3, 10, 3, 5, 3)[i % 8]; c = cv[(i // 2) % len(cv)] if k > 4 else BE if k == 3 and i % 4 == 1 else TE; a[:, x:x + k] = c
        if k >= 10:
            m = x + k // 2; yy = np.arange(h)
            for s in (-1, 1): a[yy, np.clip(m + s * (abs(yy % 12 - 6) * (k // 10) // 1).astype(int), 0, w - 1)] = BE
            for y in range(6, h, 12): a[y - 1:y + 2, m - 1:m + 2] = OH if c != OH else KR
        x += k; i += 1
    tkan(a, 5, .05).save(H0 + name)
def cinovka():   # жёлтый тростник, чёрным ромбы и пояса; саржа наискось с переливом
    w, h = 1200, 800; y, x = np.mgrid[0:h, 0:w]; u, v = x // 10, y // 10; z = (u + 2 * v) % 4 < 2; U, V_ = u % 24 - 12, v % 20 - 10; cher = ((np.abs(np.abs(U) + np.abs(V_) - 9) < 1) | (np.abs(U) + np.abs(V_) < 3)); a = np.where(z[..., None], (206, 168, 92), (182, 140, 70)).astype(float); a = np.where(cher[..., None], np.where(z[..., None], (62, 44, 32), (44, 32, 26)), a)
    lx = np.where(z, x % 10, y % 10) / 10.; a *= (.70 + .36 * np.sin(np.pi * np.clip(lx + .03, 0, 1)) ** .6)[..., None]; rr = np.random.RandomState(2); a *= (1 + .09 * rr.normal(size=(h // 10, w // 10)).repeat(10, 0).repeat(10, 1))[..., None]; Image.fromarray(a.clip(0, 255).astype('uint8')).save(H0 + 'cinovka.png')
def shelk():   # шёлк: красное поле, золотые бута рядами, кайма
    w, h = 900, 1300; im = Image.new('RGB', (w, h), (142, 22, 34)); d = ImageDraw.Draw(im); Gd, Gl = (224, 172, 80), (248, 218, 142)
    def buta(x, y, r, s):
        P = []
        for t in np.linspace(0, 1, 40): a = t * 2 * math.pi; q = r * (.62 + .38 * math.cos(a / 2) ** 2); P.append((x + s * (q * .62 * math.sin(a) + .30 * r * max(0, math.cos(a)) ** 3), y - q * math.cos(a) * 1.15))
        d.polygon(P, fill=Gd); d.polygon([(x + (a - x) * .74, y + 4 + (b - y) * .74) for a, b in P], fill=(142, 22, 34)); d.polygon([(x + (a - x) * .50, y + 6 + (b - y) * .50) for a, b in P], fill=(40, 92, 82)); d.ellipse((x - r * .14, y + 6 - r * .14, x + r * .14, y + 6 + r * .14), fill=Gl)
        for k in range(9): a = .5 + k * .66; d.ellipse((x + math.sin(a) * r * .92 - 4, y - math.cos(a) * r * 1.2 - 4, x + math.sin(a) * r * .92 + 4, y - math.cos(a) * r * 1.2 + 4), fill=Gl)
    for j in range(8):
        for i in range(5): buta(190 + i * 130 + (j % 2) * 0, 200 + j * 130, 40, 1 if j % 2 else -1)
    for k, c, t in ((0, Gd, 14), (14, (30, 52, 66), 74), (88, Gd, 10), (104, Gl, 4)): d.rectangle((k, k, w - 1 - k, h - 1 - k), outline=c, width=t)
    for L, hor in ((w, 1), (h, 0)):
        n = round((L - 100) / 76); st = (L - 102) / n
        for i in range(n + 1):
            for s in (51, (h if hor else w) - 52):
                p = 51 + i * st; x, y = (p, s) if hor else (s, p); [d.ellipse((x + 15 * math.cos(b) - 9, y + 15 * math.sin(b) - 9, x + 15 * math.cos(b) + 9, y + 15 * math.sin(b) + 9), fill=(214, 96, 70) if i % 2 else Gl) for b in np.arange(5) * 1.2566]; d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=Gd)
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(.8))).astype(float); y, x = np.mgrid[0:h, 0:w]; a *= (.94 + .07 * np.sin((x + y) * 1.1))[..., None]; Image.fromarray(a.clip(0, 255).astype('uint8')).save(H0 + 'shelk.png')
def rospis(name, fon, seed):   # Гилян: ваза с розами и ирисами на побелке, птицы по сторонам
    w, h = 600, 1000; im = Image.new('RGB', (w * 2, h * 2), fon); d = ImageDraw.Draw(im); r = np.random.RandomState(seed); Zl = (62, 104, 66); cv = [(188, 44, 48), (224, 128, 116), (48, 74, 140), (222, 160, 62)]
    def roza(x, y, q, c):
        for k, s in ((1, .78), (.74, 1.0), (.48, .8), (.24, 1.1)):
            cc = tuple(int(min(255, z * s)) for z in c)
            for b in np.arange(6) * 1.047 + k * 3: d.ellipse((x + q * k * .5 * math.cos(b) - q * k * .55, y + q * k * .5 * math.sin(b) - q * k * .55, x + q * k * .5 * math.cos(b) + q * k * .55, y + q * k * .5 * math.sin(b) + q * k * .55), fill=cc)
        d.ellipse((x - q * .1, y - q * .1, x + q * .1, y + q * .1), fill=(236, 190, 90))
    def list_(x, y, a, l): d.polygon([(x, y), (x + l * .5 * math.cos(a - .4), y + l * .5 * math.sin(a - .4)), (x + l * math.cos(a), y + l * math.sin(a)), (x + l * .5 * math.cos(a + .4), y + l * .5 * math.sin(a + .4))], fill=Zl if r.rand() < .6 else (96, 134, 72))
    cv_ = []
    for s, a0, L in ((0, 0, 1250), (-1, .34, 1120), (1, .34, 1120), (-1, .72, 860), (1, .72, 860), (-1, 1.15, 620), (1, 1.15, 620)):
        P = [(w + s * L * t * math.sin(a0 * (.5 + .6 * t)) * .72, 1560 - L * t * math.cos(a0 * (.5 + .7 * t))) for t in np.linspace(0, 1, 30)]; d.line(P, fill=Zl, width=12, joint='curve')
        for i in range(5, 29, 3): a = math.atan2(P[i][1] - P[i - 1][1], P[i][0] - P[i - 1][0]); list_(*P[i], a + .8, 90); list_(*P[i], a - .8, 90)
        cv_ += [(P[-1], 88, cv[(s + int(a0 * 5)) % 4]), (P[17], 52, cv[(s + 2 + int(a0 * 5)) % 4])]
    for p, q, c in cv_: roza(*p, q, c)
    V = [(0, 1900), (110, 1900), (70, 1850), (170, 1740), (150, 1640), (80, 1580), (110, 1540), (0, 1540)]; d.polygon([(w + a, b) for a, b in V] + [(w - a, b) for a, b in V[::-1]], fill=(44, 84, 132)); d.rectangle((w - 160, 1690, w + 160, 1712), fill=(222, 170, 80)); d.rectangle((w - 104, 1545, w + 104, 1562), fill=(222, 170, 80)); roza(w, 1775, 46, (232, 220, 190))
    for k, c, t in ((0, (160, 46, 44), 34), (34, (222, 170, 80), 12), (60, (44, 84, 132), 6)): d.rectangle((k, k, 2 * w - 1 - k, 2 * h - 1 - k), outline=c, width=t)
    im.resize((w, h), Image.LANCZOS).save(H0 + name)
if __name__ == '__main__':
    kover('kover.png', 176, 300, SI); kover('kover2.png', 170, 230, KR); jejim('jejim.png', [KR, OH, SI, ZE]); jejim('jejim2.png', [SI, KR, GO, OH]); cinovka(); shelk(); rospis('rospis1.png', (236, 228, 208), 1); rospis('rospis2.png', (236, 228, 208), 5)
    ims = [Image.open(H0 + f).convert('RGB') for f in ('kover.png', 'kover2.png', 'jejim.png', 'cinovka.png', 'shelk.png', 'rospis1.png')]; L = Image.new('RGB', (1800, 500))
    for i, m in enumerate(ims): m.thumbnail((296, 496)); L.paste(m, (i * 300, 0))
    L.save('/tmp/tal-tex.jpg')
