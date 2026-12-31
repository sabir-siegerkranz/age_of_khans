"""ART-30. Текстуры зала Баку: ковёр хиле-бута узлами, шебеке из шестиконечных звёзд, роспись, изразцы, резной камень.  python3 tex_baku.py -> baku/*.png"""
import math, random, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import ornament as O
from ornament import D, LAP, RED, TUR, IVO, GO, GRN, INK
D = D + '/'; c_ = lambda h: tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
NAVY, DEEP, IV, OC, MD, TQ, GR, RS, DK = map(c_, ('1b2c50', '101a34', 'dccba0', 'b8842e', '7c2420', '2a6f7c', '3a5a3c', 'b0604a', '14121a'))
# ---- ковёр: узлы, как в мастерской, рисунок свой, абшеронский: бута рядами, ступенчатый медальон
BUTA = ['....11111....', '..112222211..', '.12222222221.', '.12233322221.', '122344432221.', '1223444322221', '1223444322221', '.122333222221', '.122222222221', '..12222222221', '...1122222221', '.....11222221', '.......122221', '........12221', '...11...12221', '..1221..1221.', '..1221111221.', '...12222211..', '....11111....'][::-1]
def knot(m, o, W, H, seed):
    a = np.asarray(m).astype(float); n = np.random.RandomState(seed); ab = np.cumsum(n.normal(0, .012, H)); ab -= np.linspace(ab[0], ab[-1], H); a *= (1 + np.clip(ab, -.14, .14))[:, None, None]; a *= n.normal(1, .055, (H, W, 1)); m = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).resize((W * 8, H * 8), Image.NEAREST); k = np.asarray(m).astype(float); yy, xx = np.mgrid[0:H * 8, 0:W * 8]; kn = .9 + .1 * np.abs(np.sin(xx * math.pi / 8)) * np.abs(np.sin(yy * math.pi / 8 + (xx // 8 % 2) * .6)); Image.fromarray(np.clip(k * kn[..., None], 0, 255).astype('uint8')).save(D + o)
def rhomb(d, x, y, r, c, step=1):
    for k in range(-r, r + 1): q = (r - abs(k)) // step * step; d.line((x - q, y + k, x + q, y + k), fill=c)
def border(d, W, H, a, w, bg, cols, step, mot):
    d.rectangle((a, a, W-1-a, H-1-a), fill=bg)
    for L, hor in ((W, 1), (H, 0)):
        n = round((L - 2*a - w) / step); s = (L - 2*a - w) / n
        for i in range(n + 1):
            p = round(a + w / 2 + i * s)
            for q in (a + w // 2, (H if hor else W) - 1 - a - w // 2): mot(d, p if hor else q, q if hor else p, cols[i % len(cols)])
def romb(d, x, y, c, e, o):   # крючковатый ромб: симметричен во все стороны, на цифру и букву не похож
    rhomb(d, x, y, 6, o); rhomb(d, x, y, 5, c); rhomb(d, x, y, 3, e); rhomb(d, x, y, 1, DK)
    for s in (1, -1):
        d.point([(x, y + 7 * s), (x + 7 * s, y)], fill=o)
        for q in (1, -1): d.point([(x + q, y + 8 * s), (x + 2 * q, y + 8 * s), (x + 3 * q, y + 8 * s), (x + 4 * q, y + 7 * s), (x + 4 * q, y + 6 * s), (x + 3 * q, y + 6 * s), (x + 8 * s, y + q), (x + 8 * s, y + 2 * q), (x + 8 * s, y + 3 * q), (x + 7 * s, y + 4 * q), (x + 6 * s, y + 4 * q), (x + 6 * s, y + 3 * q)], fill=o)
def zvezda(d, x, y, c, e, o): rhomb(d, x, y, 7, o); d.rectangle((x - 5, y - 5, x + 5, y + 5), fill=o); rhomb(d, x, y, 6, c); d.rectangle((x - 4, y - 4, x + 4, y + 4), fill=c); rhomb(d, x, y, 3, e); rhomb(d, x, y, 1, DK)
def carpet(o, W=240, H=384, fld=NAVY, md=MD, seed=2, meds=1, gel=0):
    m = Image.new('RGB', (W, H), DK); d = ImageDraw.Draw(m); fr = lambda a, c: d.rectangle((a, a, W-1-a, H-1-a), fill=c)
    star = lambda r, e: lambda d, x, y, c: (rhomb(d, x, y, r, c), d.rectangle((x - r*6//10, y - r*6//10, x + r*6//10, y + r*6//10), fill=c), rhomb(d, x, y, r // 2, e))
    tri = lambda d, x, y, c: [d.line((x - k, y - 3 + k * 2, x + k, y - 3 + k * 2), fill=c) or d.line((x - k, y - 2 + k * 2, x + k, y - 2 + k * 2), fill=c) for k in range(4)]
    fr(0, md); fr(3, IV); fr(4, DK); border(d, W, H, 5, 9, md, [OC, IV], 9, tri); fr(14, DK); fr(15, OC); border(d, W, H, 16, 21, IV, [MD, TQ, NAVY, OC, GR], 19, star(8, IV)); fr(37, OC); fr(38, DK); border(d, W, H, 39, 9, TQ, [IV, OC], 9, star(3, md)); fr(48, DK); fr(49, OC); fr(51, fld)
    cols = [MD, IV, OC, TQ, RS, GR]; rnd = random.Random(seed)
    for j, y in enumerate(range(54, H - 70, 22)):
        for i, x in enumerate(range(55 + (9 if j % 2 else 0), W - 66, 18)):
            c = cols[(i + j * 2) % 6]; e = IV if c != IV else MD
            if gel:   # обрезанных знаков нет: обрывок крючка похож на букву
                X, Y = x + 7, y + 9; u, w = min(X - 51, W - 52 - X), min(Y - 51, H - 52 - Y)
                if u < 9 or w < 9 or meds == 1 and u + w < 76 or any(abs(X - W // 2) + abs(Y - (H / 2 + (q - (meds - 1) / 2) * 98)) < 67 or max(abs(X - W // 2), abs(Y - (H / 2 + (q - (meds - 1) / 2) * 98))) < 43 for q in range(meds)): continue
            if gel: (zvezda if (i + j) % 2 else romb)(d, x + 7, y + 9, c, e, OC if c != OC else IV); continue
            for r, l in enumerate(BUTA):
                for k, v in enumerate(l if (j // 1) % 2 else l[::-1]):
                    if v != '.' : d.point((x + k, y + r), fill={'1': OC if c != OC else IV, '2': c, '3': e, '4': DK}[v])
    cx = W // 2; lob = lambda x, y, r, c, st=4: (rhomb(d, x, y, r, c, st), d.rectangle((x - r*62//100, y - r*62//100, x + r*62//100, y + r*62//100), fill=c))
    for i in range(meds):
        cy = round(H / 2 + (i - (meds - 1) / 2) * 98)
        for r, c in ((54, DK), (52, OC), (50, md), (39, IV), (37, TQ), (27, OC), (25, DK), (23, IV), (14, md), (7, OC)): lob(cx, cy, r, c)
        for k in range(8): a = k * math.pi / 4; x, y = round(cx + 43 * math.cos(a) * (1 if k % 2 == 0 else .98)), round(cy + 43 * math.sin(a) * (1 if k % 2 == 0 else .98)); rhomb(d, x, y, 4, IV); rhomb(d, x, y, 1, md)
        for k in range(8): a = k * math.pi / 4; rhomb(d, round(cx + 31 * math.cos(a)), round(cy + 31 * math.sin(a)), 3, OC)
    if meds == 1:   # углы поля
        for sx in (0, 1):
            for sy in (0, 1):
                for r, c in ((62, OC), (60, md), (46, IV), (44, TQ), (30, OC), (28, md)):
                    for k in range(r): q = (r - k) // 4 * 4; x0, y0 = 51, 51 + k; x1 = 51 + q; y0 = y0 if not sy else H - 1 - y0; d.line((x0, y0, x1, y0) if not sx else (W - 1 - x1, y0, W - 1 - x0, y0), fill=c)
    knot(m, o, W, H, seed)
carpet('carpet1.png'); carpet('carpet2.png', 190, 460, MD, NAVY, 5, 3); carpet('gel1.png', gel=1); carpet('gel2.png', 190, 460, MD, NAVY, 5, 3, 1)   # gel: для картин событий, без буты
# ---- шебеке
def shebeke(o, nx=6, ny=5, S=200):
    K = 2; s = S * K; h = s * math.sqrt(3) / 2; W, H = round(nx * s), round(ny * 2 * h); g = Image.new('RGB', (W, H), (236, 214, 160)); d = ImageDraw.Draw(g); l = Image.new('L', (W, H), 0); e = ImageDraw.Draw(l); T, B, A, C, R = (22, 132, 150), (24, 62, 168), (232, 138, 20), (246, 218, 160), (178, 18, 24)
    def poly(p, c, w): d.polygon(p, fill=c); e.line(p + p[:2], fill=255, width=w, joint='curve')
    P = lambda x, y, r, a: (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
    for j in range(-1, 2 * ny + 2):
        for i in range(-1, nx + 2):
            x, y = (i + (.5 if j % 2 else 0)) * s, j * h; q = (i - (j // 2)) % 3 if j % 2 == 0 else (i - (j // 2) + 1) % 3
            for k in range(6):   # ромбы между звёздами
                a = 60 * k; v = P(x, y, s / math.sqrt(3), a + 30); poly([P(x, y, s / 2, a), P(x, y, s * .285, a + 30), v], (A, C, (96, 186, 186))[k % 3], 11); poly([P(x, y, s / 2, a + 60), P(x, y, s * .285, a + 30), v], (A, C, (96, 186, 186))[k % 3], 11)
            poly([P(x, y, s / 2 if k % 2 == 0 else s * .285, 30 * k) for k in range(12)], (T, B, T)[q], 16); poly([P(x, y, s * .255, 60 * k) for k in range(6)], (A, C, C)[q], 12); poly([P(x, y, s * .15 if k % 2 == 0 else s * .087, 30 * k + 30) for k in range(12)], (R, R, B)[q], 9)
    g, l = [i.resize((W // K, H // K), Image.LANCZOS) for i in (g, l)]; n = np.random.RandomState(1); b = np.asarray(Image.fromarray((n.rand(H // 60, W // 60) * 255).astype('uint8')).resize(g.size, Image.BICUBIC)).astype(float) / 255; Image.fromarray(np.clip(np.asarray(g) * (.72 + .42 * b[..., None]), 0, 255).astype('uint8')).save(D + 'sheb_g.png'); l.save(D + 'sheb_l.png')
shebeke('sheb')
# ---- роспись: рисунок из ornament.py, поверх время: выцвело, стёрлось, пошла штукатурка
def wear(n, seed, fade=.16, bg=(214, 196, 156)):
    m = Image.open(D + n + '.png').convert('RGB'); W, H = m.size; r = np.random.RandomState(seed); a = np.asarray(m.filter(ImageFilter.GaussianBlur(1.1))).astype(float); f = lambda w, h: np.asarray(Image.fromarray((r.rand(h, w) * 255).astype('uint8')).resize((W, H), Image.BICUBIC)).astype(float)[..., None] / 255
    a = a * (1 - fade) + np.array(bg) * fade; a *= .8 + .28 * f(max(3, W // 100), max(3, H // 100)); k = np.clip((f(max(4, W // 9), max(4, H // 9)) * .5 + f(max(4, W // 40), max(4, H // 40)) * .5 - .74) * 9, 0, .55); a = a * (1 - k) + np.array(bg) * .86 * k; Image.fromarray(np.clip(a * r.normal(1, .03, (H, W, 1)), 0, 255).astype('uint8')).save(D + n + '.png')
O.panel('panel', '#1f6470', LAP, 5); O.panel('panel2', '#7f2a22', TUR, 1); O.frieze(); O.dado()
for i, n in enumerate(('panel', 'panel2', 'frieze', 'dado')): wear(n, i)
