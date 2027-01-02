"""Узоры картины «состязание ашугов»: парча с бутой двух ашугов, кладка с бирюзовым кирпичом, закат над крышами. python3 tex_ashiq.py -> ashiq/*.png"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; s_ = open(H + 'tex_mugam.py').read(); exec(s_[:s_.index('Z = (214')]); O = H + 'ashiq/'; os.makedirs(O, exist_ok=True)
def buta(K, x, y, r, s, c1, c2, c3, kont):   # бута: капля с загнутым носиком, кайма, внутри цветок и веточка
    def P(k):
        t = np.linspace(0, 2 * math.pi, 70); a = np.abs(np.cos(t / 2)) ** 1.5; yy = -1.25 * np.cos(t); hx = .62 * np.sin(t) * a ** .55; up = np.clip((yy + .1) / 1.35, 0, 1); return [(x + s * r * k * (p + .62 * u ** 2.2), y - r * (k * q - (k - 1) * .0) + r * .1) for p, q, u in zip(hx, yy, up)]
    K.poly(P(1.16), kont); K.poly(P(1.), c1); K.poly(P(.80), c2); cvetok(K, x - s * r * .02, y + r * .42, r * .34, c1, c3, c1, kont, 8); [K.poly(lep(x + s * r * (.05 + .10 * i), y - r * (.05 + .22 * i), -1.57 + s * (.3 + e), r * .24, r * .06), c1) for i in range(3) for e in (.6, -.6)]
def butovaya(n, bg, c1, c2, c3, kont, zol, r=.150):
    K = Kist(bg)
    for x, y, s in ((.25, .25, 1), (.75, .75, -1)):
        buta(K, x, y, r, s, c1, c2, c3, kont); [K.poly(lep(x + 1.05 * r * math.cos(a), y + 1.5 * r * math.sin(a), a + 1.2, .045, .011), zol) for a in np.arange(.4, 6.2, .62)]
    for x, y in ((.75, .25), (.25, .75)):
        cvetok(K, x, y, .060, c1, c3, zol, kont, 8, .2); [K.line([(x + .07 * math.cos(a), y + .07 * math.sin(a)), (x + .125 * math.cos(a), y + .125 * math.sin(a))], .007, zol) for a in np.arange(.39, 6.2, math.pi / 4)]; [K.poly([(x + .14 * math.cos(a) + p, y + .14 * math.sin(a) + q_) for p, q_ in ((-.012, 0), (0, .014), (.012, 0), (0, -.014))], c1) for a in np.arange(.39, 6.2, math.pi / 4)]
    K.save(n)
butovaya('parcha_q', (160, 18, 26, 255), (236, 186, 92, 255), (110, 10, 22, 255), (246, 226, 184, 255), (78, 6, 14, 255), (222, 166, 72, 255))
butovaya('parcha_m', (26, 62, 138, 255), (240, 224, 184, 255), (168, 36, 36, 255), (226, 170, 72, 255), (12, 28, 74, 255), (226, 176, 82, 255))
butovaya('parcha_z', (24, 96, 70, 255), (232, 186, 96, 255), (16, 62, 50, 255), (220, 90, 60, 255), (10, 42, 34, 255), (214, 166, 76, 255), .13)
# кладка: охристый кирпич, по нему глазурью бирюза, кобальт и белый — ромбы лесенкой
q = random.Random(3); n = 32; W = 1536; cw = W / n; I = Image.new('RGB', (W, W), (128, 88, 58)); g = ImageDraw.Draw(I)
for j in range(n * 2):
    for i in range(-1, n + 1):
        a = i % n; x = (i + (.5 if j % 2 else 0)) ; yy = j / 2; u = abs((x + .25) % 16 - 8); v = abs(yy % 16 - 8); d = round(u + v); c = None
        if d == 8: c = (28, 138, 142)
        elif d in (3, 13): c = (36, 66, 150)
        elif d in (0, 16): c = (238, 226, 196)
        elif d == 5 or d == 11: c = (232, 190, 118)
        gl = c is not None and d not in (5, 11); c = c or (206, 142, 84); k = 1 + random.Random(a * 97 + j).uniform(-.13, .13); g.rounded_rectangle((x * cw + 2, yy * cw + 2, (x + 1) * cw - 2, (yy + .5) * cw - 2), 4, fill=tuple(min(255, int(p * k)) for p in c)); 
        if gl: g.line([(x * cw + 7, yy * cw + 6), ((x + 1) * cw - 9, yy * cw + 6)], fill=tuple(min(255, int(p * k + 46)) for p in c), width=2)
I.resize((1024, 1024), Image.LANCZOS).save(O + 'kladka.png')
# закат: золотой край неба, солнце у купола, розовые облака, крыши и кипарисы в дымке
W, Hh = 2700, 900; T = Hh; y, x = np.mgrid[0:Hh, 0:W] / Hh; u = y[..., None]; c = lambda *a: np.array(a, float); st = ((0, c(104, 104, 168)), (.25, c(196, 132, 158)), (.50, c(250, 158, 104)), (.72, c(255, 204, 112)), (1, c(255, 226, 150))); im = np.zeros((Hh, W, 3))
for (a, p), (b, r) in zip(st, st[1:]): w_ = (u >= a) & (u <= b); im = np.where(w_, p + (r - p) * (u - a) / (b - a), im)
sx, sy = 1.02, .62; im += (np.exp(-(np.hypot(x - sx, y - sy) / .30) ** 1.2) * 90)[..., None] * c(1, .8, .35)
rr = np.random.RandomState(5)
for k in range(26): a, b, w, h = rr.uniform(0, 3), rr.uniform(.12, .62), rr.uniform(.15, .5), rr.uniform(.006, .016); im += (np.exp(-((x - a) / w) ** 2 - ((y - b - .018 * np.sin(x * 9 + k) - .006 * np.sin(x * 37 + k)) / h) ** 2) * 62)[..., None] * c(1, .55, .42)
I = Image.fromarray(im.clip(0, 255).astype('uint8')); g = ImageDraw.Draw(I, 'RGBA'); g.ellipse(((sx - .075) * T, (sy - .075) * T, (sx + .075) * T, (sy + .075) * T), fill=(255, 246, 206))
def hr(y0, h, col, sd): r_ = np.random.RandomState(sd); xs = np.linspace(0, 3, 500); z = sum(np.interp(xs * k, np.arange(3 * k + 2), r_.rand(3 * k + 2)) / k for k in (2, 4, 9, 20)); z = (z - z.min()) / np.ptp(z); g.polygon([(a * T, (y0 - h * b) * T) for a, b in zip(xs, z)] + [(W, T), (0, T)], fill=col)
hr(.80, .16, (206, 136, 130), 3); hr(.86, .12, (170, 104, 112), 8)
def kupol(cx, by, r, h, col, hi): P = [(cx + r * math.cos(math.pi * (.5 - .5 * (1 - f) ** .62)), by - h * f) for f in np.linspace(0, 1, 50)]; g.polygon([(a * T, b * T) for a, b in P + [(2 * cx - a, b) for a, b in P[::-1]]], fill=col); g.polygon([(a * T, b * T) for a, b in [(cx + (p - cx) * .95, v) for p, v in P] + [(cx + (p - cx) * .5, v) for p, v in P][::-1]], fill=hi); g.line([(cx * T, (by - h) * T), (cx * T, (by - h - .05) * T)], fill=(120, 74, 44), width=6)
R = lambda a, b, a2, b2, col: g.rectangle((a * T, b * T, a2 * T, b2 * T), fill=col)
for a, b, w in ((.10, .84, .22), (.40, .88, .2), (1.25, .86, .28), (1.75, .84, .25), (2.1, .88, .3), (2.55, .85, .25)): R(a, b, a + w, 1, (150, 88, 78)); R(a - .01, b - .012, a + w + .01, b, (196, 126, 92))
R(.56, .80, .90, 1, (168, 102, 80)); R(.55, .785, .91, .805, (40, 122, 126)); kupol(.73, .785, .15, .25, (30, 112, 124), (82, 176, 168)); R(1.38, .40, 1.43, 1, (176, 108, 86)); [R(1.37, .46 + .11 * i, 1.44, .475 + .11 * i, (36, 112, 122)) for i in range(4)]; R(1.355, .385, 1.455, .405, (132, 78, 70)); kupol(1.405, .385, .034, .07, (30, 112, 124), (82, 176, 168)); R(2.2, .82, 2.44, 1, (160, 96, 78)); kupol(2.32, .82, .11, .18, (30, 112, 124), (82, 176, 168))
for a, b, h, w in ((.30, 1, .46, .035), (.38, 1, .36, .030), (1.14, 1, .34, .030), (1.62, 1, .46, .038), (1.70, 1, .36, .03), (2.05, 1, .44, .034), (2.80, 1, .5, .04)): g.polygon([((a + s * w * math.sin(math.pi * min(1, v ** .62)) * (1 + .1 * math.sin(v * 46 + a * 50 + s))) * T, (b - h * (1 - v)) * T) for s, V in ((1, np.linspace(0, 1, 70)), (-1, np.linspace(1, 0, 70))) for v in V], fill=(58, 62, 58))
q = random.Random(2)
for _ in range(13): a, b, s = q.uniform(.9, 1.7), q.uniform(.12, .42), q.uniform(.008, .015); g.line([((a - s) * T, (b - s * .5) * T), ((a - s * .4) * T, (b - s * .7) * T), (a * T, b * T), ((a + s * .4) * T, (b - s * .7) * T), ((a + s) * T, (b - s * .5) * T)], fill=(74, 48, 66), width=4)
I.save(O + 'nebo.png')
S_ = Image.new('RGB', (1640, 410)); [S_.paste(Image.open(O + f).convert('RGB').resize((400, 400)), (i * 410, 0)) for i, f in enumerate(('parcha_q.png', 'parcha_m.png', 'kladka.png'))]; S_.paste(I.resize((400, 133)), (1230, 0)); S_.save('/private/tmp/claude-501/s/753347359221/scratchpad/uz.jpg')
