"""Узоры картины «дервиш у ворот»: лоскутная хирка, кафтан слуги, двор за воротами на закате. python3 tex_dervish.py -> dervish/*.png"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; s_ = open(H + 'tex_mugam.py').read(); exec(s_[:s_.index('Z = (214')]); O = H + 'dervish/'; os.makedirs(O, exist_ok=True); q = random.Random(11)
# хирка: лоскуты старых тканей, у каждого свой цвет и узор, по краям крупные стежки
CV = [(142, 92, 52), (168, 62, 44), (40, 66, 104), (190, 138, 62), (74, 98, 72), (206, 178, 130), (112, 66, 44), (34, 104, 104), (150, 104, 66), (122, 36, 44)]; n = 5; K = Kist((126, 84, 50, 255)); q2 = random.Random(4)
U = [[((i + q.uniform(-.16, .16)) / n, (j + q.uniform(-.16, .16)) / n) for j in range(n)] for i in range(n)]
def ug(i, j): x, y = U[i % n][j % n]; return x + i // n, y + j // n
pr = {}
for i in range(n):
    for j in range(n):
        P = [ug(i, j), ug(i + 1, j), ug(i + 1, j + 1), ug(i, j + 1)]; bad = {pr.get((i - 1, j)), pr.get((i, j - 1)), pr.get((0, j)) if i == n - 1 else None, pr.get((i, 0)) if j == n - 1 else None}; c = q.choice([v for v in CV if v not in bad]); pr[i, j] = c; K.poly(P, c + (255,)); cx, cy = sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4; l = tuple(min(255, int(v * 1.45 + 26)) for v in c) + (255,); t = tuple(int(v * .62) for v in c) + (255,); vid = q.choice('пклцгп'); T = lambda a, b: tuple((1 - a) * ((1 - b) * P[0][k] + b * P[3][k]) + a * ((1 - b) * P[1][k] + b * P[2][k]) for k in (0, 1))
        if vid == 'п': [K.line([T(a, .07), T(a, .93)], .0055, l if m % 2 else t) for m, a in enumerate(np.linspace(.12, .88, 7))]
        if vid == 'к': [K.line([T(a, .07), T(a, .93)], .004, t) or K.line([T(.07, a), T(.93, a)], .004, l) for a in np.linspace(.16, .84, 5)]
        if vid == 'ц': [cvetok(K, *T(a, b), .020, l, t, c + (255,), t, 6) for a in (.25, .75) for b in (.25, .75)]; cvetok(K, cx, cy, .028, l, t, l, t, 8)
        if vid == 'г': [K.poly([(x - .012, y), (x, y - .017), (x + .012, y), (x, y + .017)], l if (a + b) % 2 else t) for a in range(4) for b in range(4) for x, y in (T(.14 + a * .24, .14 + b * .24),)]
for i in range(n):
    for j in range(n):
        for a, b in ((ug(i, j), ug(i + 1, j)), (ug(i, j), ug(i, j + 1))):
            K.line([a, b], .007, (66, 40, 26, 255)); d = math.hypot(b[0] - a[0], b[1] - a[1]); m = int(d / .026); nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
            for k in range(1, m): f = (k + q2.uniform(-.2, .2)) / m; x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f; e = q2.uniform(.011, .016); K.line([(x - nx * e, y - ny * e), (x + nx * e + (b[0] - a[0]) / d * .004, y + ny * e)], .0042, (240, 222, 180, 255))
K.save('loskut')
kusty('parcha_n', (138, 20, 38, 255), (222, 172, 82, 255), (74, 8, 22, 255), ((246, 226, 184, 255), (46, 124, 122, 255)), (232, 182, 92, 255))
# двор за воротами: закат, бирюзовый купол, айван с огнями, кипарисы, розы
W = Hh = 1600; T = W; y, x = np.mgrid[0:Hh, 0:W] / Hh; u = y[..., None]; c = lambda *a: np.array(a, float); st = ((0, c(92, 104, 168)), (.22, c(172, 132, 168)), (.40, c(244, 168, 128)), (.56, c(255, 206, 126)), (1, c(255, 224, 150))); im = np.zeros((Hh, W, 3))
for (a, p), (b, r) in zip(st, st[1:]): g = (u >= a) & (u <= b); im = np.where(g, p + (r - p) * (u - a) / (b - a), im)
im += (np.exp(-(np.hypot(x - .62, (y - .56) * 1.2) / .22) ** 1.4) * 70)[..., None] * c(1, .8, .4)
for k, (a, b, w) in enumerate(((.25, .25, .30), (.62, .33, .36), (.40, .17, .22), (.85, .21, .2))): im += (np.exp(-((x - a) / w) ** 2 - ((y - b - .012 * np.sin(x * 19 + k)) / .011) ** 2) * 66)[..., None] * c(1, .62, .5)
I = Image.fromarray(im.clip(0, 255).astype('uint8')); g = ImageDraw.Draw(I, 'RGBA'); R = lambda a, b, a2, b2, col: g.rectangle((a * T, b * T, a2 * T, b2 * T), fill=col)
def kupol(cx, by, r, h, col, hi): P = [(cx + r * (1.05 if f < .25 else 1) * math.cos(math.pi * (.5 - .5 * (1 - f) ** .62)) * 1., by - h * f) for f in np.linspace(0, 1, 50)]; L = [(2 * cx - a, b) for a, b in P]; g.polygon([(a * T, b * T) for a, b in P + L[::-1]], fill=col); g.polygon([(a * T, b * T) for a, b in [(cx + (p - cx) * .95, v) for p, v in P] + [(cx + (p - cx) * .45, v) for p, v in P][::-1]], fill=hi); [g.line([((cx + (p - cx) * e) * T, v * T) for p, v in (P if e > 0 else L)], fill=(232, 206, 140, 150), width=4) for e in (.18, .45, .72)] + [g.line([((cx - (p - cx) * e) * T, v * T) for p, v in P], fill=(150, 206, 190, 130), width=4) for e in (.18, .45, .72)]; g.line([(cx * T, (by - h) * T), (cx * T, (by - h - .05) * T)], fill=(226, 176, 82), width=7)
R(.60, .47, .96, .9, (214, 146, 88)); R(.58, .455, .98, .475, (40, 120, 124)); R(.66, .40, .90, .46, (206, 136, 82)); [R(.67 + .03 * i, .415, .688 + .03 * i, .45, (34, 96, 116)) for i in range(8)]; kupol(.78, .40, .115, .17, (28, 116, 124), (70, 168, 164))
R(.475, .24, .525, .9, (190, 128, 96)); [R(.47, .30 + .1 * i, .53, .318 + .1 * i, (36, 110, 124)) for i in range(5)]; R(.455, .225, .545, .245, (150, 96, 76)); kupol(.5, .225, .032, .06, (28, 116, 124), (70, 168, 164))
R(0, .60, 1, .92, (196, 138, 100)); R(0, .585, 1, .605, (36, 112, 122)); R(0, .61, 1, .632, (226, 190, 130))
for i in range(7):   # айван: арки с тёплым светом внутри
    a = .01 + i * .145; b = a + .11; cx = (a + b) / 2
    for e, col in ((.008, (36, 104, 112)), (0, (112, 52, 36)), (-.012, (236, 150, 66))): g.polygon([((cx + (.055 + e) * math.cos(t)) * T, (.715 - (.062 + e) * math.sin(t) ** .8) * T) for t in np.linspace(0, math.pi, 40)] + [((a - e) * T, .9 * T), ((b + e) * T, .9 * T)], fill=col)
    for s in (.3, .5, .7): g.line([((a + .11 * s) * T, .66 * T), ((a + .11 * s) * T, .9 * T)], fill=(150, 70, 40), width=4)
R(0, .9, 1, 1, (196, 150, 108))
def kiparis(a, b, h, w, col): g.polygon([((a + s * w * math.sin(math.pi * min(1, v ** .62)) * (1 + .10 * math.sin(v * 46 + a * 50 + s))) * T, (b - h * (1 - v)) * T) for s, V in ((1, np.linspace(0, 1, 70)), (-1, np.linspace(1, 0, 70))) for v in V], fill=col)
for a, b, h, w in ((.15, .93, .56, .050), (.30, .94, .44, .042), (.66, .94, .40, .038), (.93, .95, .60, .05)): kiparis(a, b, h, w, (28, 62, 52)); kiparis(a + w * .3, b - .01, h * .9, w * .4, (82, 112, 62))
for i in range(1500): a = q.random(); b = .985 - .10 * q.random() ** 1.3 * (.6 + .4 * math.sin(a * 21)); r = q.uniform(.004, .009); g.ellipse(((a - r) * T, (b - r) * T, (a + r) * T, (b + r) * T), fill=q.choice(((52, 92, 50), (76, 118, 58), (38, 74, 46), (110, 136, 62))) if q.random() < .8 else q.choice(((206, 44, 52), (238, 120, 110), (250, 214, 190))))
I.transpose(Image.FLIP_LEFT_RIGHT).resize((1100, 1100), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8)).save(O + 'zakat.png')
S_ = Image.new('RGB', (1300, 420)); [S_.paste(Image.open(O + f).convert('RGB').resize((410, 410)), (i * 430, 0)) for i, f in enumerate(('loskut.png', 'parcha_n.png', 'zakat.png'))]; S_.save('/private/tmp/claude-501/s/753347359221/scratchpad/uz.jpg')
