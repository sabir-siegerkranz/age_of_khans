"""ART-40. Фактуры зала Грузии по znaniya/gurcustan.md: потолок мелким набором, роспись колонн винная с лозой, балка, ковры, даль за колоннами.
python3 tex_gurcu.py -> gurcu/*.png"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
import ornament as O
O.D = O.HERE + '/gurcu'; os.makedirs(O.D, exist_ok=True)
src = open(O.HERE + '/tex_baku.py').read(); i, j = src.index("c_ = lambda"), src.index("carpet('carpet1.png')"); D = O.D + '/'; exec(src[i:j]); k = src.index('def wear('); exec(src[k:src.index('O.panel(')])
carpet('carpet1.png', 250, 400, c_('5a1626'), c_('2c4434'), 11, 3, 1); carpet('carpet2.png', 190, 460, c_('2c3a34'), c_('6a1c2a'), 13, 3, 1); carpet('carpet3.png', 210, 300, c_('8a5a2c'), c_('5a1626'), 17, 1, 1)
WN, WD, GO, IVO_, GRN, INK = (104, 26, 36), (70, 16, 26), (206, 156, 70), (226, 208, 166), (66, 92, 58), (28, 16, 14)
# ---- потолок: плоский, мелкий набор: шестиугольники и ромбы из ореха, груши и кости, крупная клетка из реек
def potolok(n=4, S=480):
    W = n * S; m = Image.new('RGB', (W, W), (98, 56, 28)); d = ImageDraw.Draw(m); r = 30; C = [(150, 92, 44), (92, 50, 26), (186, 132, 70), (122, 40, 32), (72, 84, 54)]
    dx, dy = r * 1.732, r * 1.5
    for a in range(-1, int(W / dy) + 2):
        for b in range(-1, int(W / dx) + 2):
            x, y = (b + (a % 2) * .5) * dx, a * dy; P = lambda q, s=0: [(x + q * math.sin(s + t * math.pi / 3), y + q * math.cos(s + t * math.pi / 3)) for t in range(6)]; c = C[(b - a // 2 + 2 * (a % 2)) % 3 if (a + b) % 7 else 3 + a % 2]
            d.polygon(P(r), fill=c, outline=INK, width=3)
            for t in range(6): d.line([(x, y), P(r * .95)[t]], fill=tuple(int(q * .78) for q in c), width=3)
            d.polygon(P(r * .36, .52), fill=IVO_ if (a + b) % 3 == 0 else GO, outline=INK)
    for q in range(n + 1):
        for L in (0, 1):
            p = q * S; R = lambda w, c: d.rectangle((p - w, 0, p + w, W) if L else (0, p - w, W, p + w), fill=c)
            R(38, INK); R(33, WN); R(20, GO); R(17, WD)
            for u in range(0, W, 48): cx, cy = (p, u + 24) if L else (u + 24, p); d.polygon([(cx, cy - 12), (cx + 12, cy), (cx, cy + 12), (cx - 12, cy)], fill=IVO_)
    for a in range(n + 1):
        for b in range(n + 1): x, y = a * S, b * S; d.ellipse((x - 62, y - 62, x + 62, y + 62), fill=INK); d.ellipse((x - 56, y - 56, x + 56, y + 56), fill=GO); [d.ellipse((x + 34 * math.cos(t) - 13, y + 34 * math.sin(t) - 13, x + 34 * math.cos(t) + 13, y + 34 * math.sin(t) + 13), fill=WN) for t in np.arange(8) * math.pi / 4]; d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=GRN)
    m.save(D + 'potolok.png'); wear('potolok', 4, .06, (150, 110, 70))
potolok()
# ---- лоза: гибкий стебель, листья тремя долями, кисти ягод; одинаково годится для колонны и балки
def loza(n, W, H, bg, amp, per, sc):   # вдоль оси x
    m = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(m); y = lambda x: H / 2 + amp * math.sin(x * 2 * math.pi / per); d.line([(x, y(x)) for x in range(-20, W + 20, 4)], fill=GO, width=int(9 * sc))
    for q in range(-1, int(2 * W / per) + 2):
        x = (q + .5) * per / 2; s = 1 if q % 2 == 0 else -1; yy = y(x); cx, cy = x, yy - s * amp * 1.05; d.line([(x - per * .1, y(x - per * .1)), (cx, cy)], fill=GO, width=int(6 * sc))
        if q % 2 == 0:
            for t in (-.9, 0, .9): a = -s * math.pi / 2 + t; px, py = cx + 24 * sc * math.cos(a), cy + 24 * sc * math.sin(a); d.ellipse((px - 20 * sc, py - 20 * sc, px + 20 * sc, py + 20 * sc), fill=GRN, outline=GO, width=3)
        else:
            for r_ in range(4):
                for k_ in range(4 - r_): px, py = cx + (k_ - (3 - r_) / 2) * 17 * sc, cy - s * (r_ * 15 - 10) * sc; d.ellipse((px - 9 * sc, py - 9 * sc, px + 9 * sc, py + 9 * sc), fill=IVO_, outline=INK)
    for z in (0, H - 1): d.rectangle((0, min(z, H - 26), W, max(z, 0) if z else 26), fill=GO); 
    d.rectangle((0, 9, W, 15), fill=INK); d.rectangle((0, H - 16, W, H - 10), fill=INK); m.save(D + n + '.png'); wear(n, len(n), .10, (170, 120, 90))
loza('balka', 2048, 256, WN, 46, 512, 1.); loza('balka2', 2048, 200, (38, 58, 54), 34, 410, .8)
def kolonna(W=640, H=3200):   # развёртка: пояса с лозой, ромбы, золотые кольца
    m = Image.new('RGB', (W, H), WN); d = ImageDraw.Draw(m); z = 0; i = 0
    while z < H:
        h = (420, 150)[i % 2]
        if i % 2 == 0:
            d.rectangle((0, z, W, z + h), fill=(WN, WD)[i // 2 % 2])
            for a in range(4):
                x = (a + .5) * W / 4; d.line([(x + 34 * math.sin((q / h) * 2 * math.pi), z + q) for q in range(0, h, 4)], fill=GO, width=8)
                for q, s in ((.25, -1), (.75, 1)):
                    cx, cy = x - s * 34, z + q * h; [d.ellipse((cx + s * 20 + 18 * math.cos(t) - 15, cy + 18 * math.sin(t) - 15, cx + s * 20 + 18 * math.cos(t) + 15, cy + 18 * math.sin(t) + 15), fill=GRN if t else IVO_) for t in (0, 2.1, 4.2)]
        else:
            d.rectangle((0, z, W, z + h), fill=(38, 58, 54))
            for a in range(8): x = (a + .5) * W / 8; y = z + h / 2; d.polygon([(x, y - 50), (x + 34, y), (x, y + 50), (x - 34, y)], fill=GO); d.polygon([(x, y - 28), (x + 19, y), (x, y + 28), (x - 19, y)], fill=WN)
        d.rectangle((0, z - 11, W, z + 11), fill=GO); d.rectangle((0, z - 3, W, z + 3), fill=INK); z += h; i += 1
    m.save(D + 'kolonna.png'); wear('kolonna', 9, .08, (170, 120, 90))
kolonna()
# ---- даль: небо, снежный хребет, три гряды в дымке, низ долины. Свет справа спереди
def dal(W=3600, H=1300):
    r = np.random.RandomState(11); xx, yy = np.meshgrid(np.arange(W) / W, np.arange(H) / H)
    def noise(n, oc=7, p=.5, seed=0):   # ломаная гряда
        q = np.random.RandomState(seed); y = np.zeros(W); a = 1
        for o in range(oc): k = n * 2 ** o; y += a * np.interp(np.linspace(0, k, W), np.arange(k + 1), q.rand(k + 1) - .5); a *= p
        return y
    def cloud(seed):
        q = np.random.RandomState(seed); s = np.zeros((H, W)); a = 1
        for o in range(6): k = 2 ** o; s += a * np.asarray(Image.fromarray(q.rand(5 * k, 7 * k).astype('float32')).resize((W, H), Image.BICUBIC)); a *= .55
        return s / 2.2
    g = lambda c: np.array(c, float); t = yy[..., None]; im = g((116, 158, 196)) * (1 - t * 1.6).clip(0, 1) + g((226, 218, 196)) * (t * 1.6).clip(0, 1); cl = np.clip((cloud(3) - .52) * 5, 0, 1)[..., None] * np.clip(1.1 - t * 1.5, 0, 1); im = im * (1 - cl * .8) + g((246, 238, 222)) * cl * .8
    mm = W / 3600; AIR = g((216, 212, 198))
    def pole(x, y, sg, seed):   # мягкий шум, 0 в среднем, 1 в разбросе
        k = 6 if W > 2000 else 2; q = np.random.RandomState(seed).randn(H // k + 1, W // k + 1); z = gaussian_filter(q, sg * mm / k); z = np.asarray(Image.fromarray((z / z.std()).astype('float32')).resize((W, H), Image.BICUBIC)); i = np.clip(x, 0, W - 1).astype(int); j = np.clip(y, 0, H - 1).astype(int); return z[j, i]
    def ridge(base, h, n, seed, lit, sha, p=.5, snow=None, haze=0, con=.3, air=2.2, les=0):   # гряда: отроги расходятся от гребня наискось, внизу тонет в воздухе
        nonlocal im
        y = base - h * (noise(n, 8, .5, seed) + .5); y = gaussian_filter(y, 3 * mm); mask = np.clip((yy - y[None]) * H / (2.5 * mm), 0, 1)[..., None]; dep = np.clip((yy - y[None]) / h, 0, 9)
        px, py = xx * W, yy * H; vx = pole(px, py, 90, seed + 1) * 46 * mm; l = np.zeros((H, W))
        for sg, am in ((70, 1.), (34, .55), (16, .28)):   # склон читается крупной светотенью: наклон отрога меняет знак от места к месту
            Q = lambda d: pole(px + vx + d - (dep * h * H * .22 if sg > 40 else 0), py * (.9 if snow is None else .62) + vx * .8, sg, seed + sg); l += am * (Q(0) - Q(-max(1, int(sg * .6 * mm))))
        l = np.clip(.5 + con * gaussian_filter(l, 2.5 * mm) + .9 * np.clip(np.gradient(gaussian_filter(y, 22 * mm)) * W / H, -.5, .5)[None] * np.exp(-dep * 1.2) * con * 2, 0, 1)[..., None]; c = g(sha) * (1 - l) + g(lit) * l
        if les: c = c * (1 + les * gaussian_filter(np.random.RandomState(seed).randn(H, W), (2.2 * mm, 3. * mm))[..., None] * 3)
        if snow is not None: s_ = np.clip((snow - dep + .22 * pole(px + vx, py, 26, seed + 7) + .12 * pole(px, py, 9, seed + 8)) * 3.2, 0, 1)[..., None]; c = c * (1 - s_) + (g((168, 182, 206)) * (1 - l) + g((252, 244, 230)) * l) * s_
        hz = (haze + (1 - haze) * (1 - np.exp(-(dep * air * .42) ** 1.5)))[..., None]; c = c * (1 - hz) + AIR * hz; im = im * (1 - mask) + c * mask
    ridge(.60, .42, 5, 21, (158, 156, 160), (104, 114, 140), .5, .62, .34, .55, 1.5); ridge(.655, .17, 5, 31, (150, 160, 166), (120, 134, 150), .42, None, .52, .16, 1.6); ridge(.72, .17, 6, 4, (140, 152, 140), (98, 116, 122), .42, None, .34, .20, 1.5); ridge(.80, .13, 5, 8, (134, 146, 100), (82, 104, 84), .42, None, .16, .24, 1.1, .05); ridge(.885, .08, 4, 15, (146, 148, 88), (80, 102, 60), .42, None, .05, .34, .7, .10)
    # поля и река внизу
    m = Image.fromarray(np.clip(im, 0, 255).astype('uint8')); d = ImageDraw.Draw(m); q = random.Random(5)
    for _ in range(260):
        v = q.random() ** 1.4; y = H * (.885 + .11 * v); x = q.random() * W; w, h = 40 + 180 * v, 3 + 16 * v; d.polygon([(x, y), (x + w, y - h * .2), (x + w * 1.2, y + h), (x + w * .15, y + h)], fill=q.choice([(168, 160, 92), (126, 140, 76), (190, 172, 106), (104, 126, 68)]))
    d.line([(x, H * (.925 + .018 * math.sin(x / 260) + .008 * math.sin(x / 90))) for x in range(0, W, 12)], fill=(186, 200, 204), width=9)
    for _ in range(1500): v = q.random(); y = H * (.89 + .11 * v); x = q.random() * W; s = 3 + 9 * v; d.ellipse((x - s, y - s * 1.1, x + s, y + s * .5), fill=q.choice([(66, 90, 48), (82, 104, 54), (54, 78, 46)]))
    m.filter(ImageFilter.GaussianBlur(1.2)).save(D + 'dal.png')
dal()
