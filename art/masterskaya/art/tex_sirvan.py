"""ART-39. Фактуры зала Ширвана: резной гипс gəc (сетка звёзд и панель с побегами), бледная шебеке, ковёр с синим полем и пальметтами.  python3 tex_sirvan.py -> sirvan/*.png"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
H0 = os.path.dirname(os.path.abspath(__file__)) + '/'; OUT = H0 + 'sirvan/'; os.makedirs(OUT, exist_ok=True)
NAVY, DEEP, IV, OC, MD, TQ, GR, RS, DK = [tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) for h in ('1a2850', '111a36', 'e0d0a8', 'bd8a36', '8a2438', '3a7c8a', '46684a', 'c0705c', '12111a')]
# ---- гипс: чёрное глубоко, белое наверху
def relef(m, o, b=3): a = np.asarray(m.filter(ImageFilter.GaussianBlur(b))).astype(float); n = np.random.RandomState(5).normal(0, 3, a.shape); Image.fromarray(np.clip(a + n, 0, 255).astype('uint8')).save(OUT + o)
def zavitok(d, x, y, a, L, s, w, c=235, n=40, listy=1):   # побег спиралью с листьями
    P = [];
    for i in range(n + 1):
        t = i / n; x += L / n * math.cos(a); y += L / n * math.sin(a); a += s * (.9 + 7.5 * t * t) / n * 1.5; P.append((x, y))
        if listy and i % 7 == 4 and i < n - 6:
            for k in (1, -1):
                b = a + k * .9; q = L * .13; u, v = math.cos(b), math.sin(b); d.polygon([(x, y), (x + q * .5 * u - q * .24 * v, y + q * .5 * v + q * .24 * u), (x + q * u, y + q * v), (x + q * .5 * u + q * .24 * v, y + q * .5 * v - q * .24 * u)], fill=c - 20)
    d.line(P, fill=c, width=w, joint='curve'); [d.ellipse((P[-1][0] + w * 1.6 * math.cos(k * 1.257) - w * 1.1, P[-1][1] + w * 1.6 * math.sin(k * 1.257) - w * 1.1, P[-1][0] + w * 1.6 * math.cos(k * 1.257) + w * 1.1, P[-1][1] + w * 1.6 * math.sin(k * 1.257) + w * 1.1), fill=c) for k in range(5)]; d.ellipse((P[-1][0] - w * .8, P[-1][1] - w * .8, P[-1][0] + w * .8, P[-1][1] + w * .8), fill=90)
def setka(S=256, n=4):   # восьмиконечные звёзды и кресты, плитка без шва
    m = Image.new('L', (S * n * 2,) * 2, 70); d = ImageDraw.Draw(m); s = S * 2
    for j in range(-1, n + 1):
        for i in range(-1, n + 1):
            x, y = (i + .5) * s, (j + .5) * s; st = lambda r: [(x + r * (1 if k % 2 == 0 else .765) * math.cos(k * math.pi / 8), y + r * (1 if k % 2 == 0 else .765) * math.sin(k * math.pi / 8)) for k in range(16)]; p = st(s * .5); d.polygon(p, fill=120); d.line(p + p[:2], fill=245, width=26, joint='curve'); p = st(s * .33); d.polygon(p, fill=60); d.line(p + p[:2], fill=215, width=14, joint='curve')
            for k in range(8): a = k * math.pi / 4; u, v = math.cos(a), math.sin(a); d.polygon([(x + 10 * u, y + 10 * v), (x + s * .13 * u - s * .05 * v, y + s * .13 * v + s * .05 * u), (x + s * .25 * u, y + s * .25 * v), (x + s * .13 * u + s * .05 * v, y + s * .13 * v - s * .05 * u)], fill=220)
            X, Y = x + s / 2, y + s / 2; d.polygon([(X - s * .15, Y), (X, Y - s * .15), (X + s * .15, Y), (X, Y + s * .15)], fill=190); d.ellipse((X - s * .05, Y - s * .05, X + s * .05, Y + s * .05), fill=80)
    relef(m.resize((S * n,) * 2, Image.LANCZOS), 'setka.png', 1.6)
def panel(W=620, H=1180):   # панель: валик, зубчатая арка, древо с завитками
    m = Image.new('L', (W, H), 200); d = ImageDraw.Draw(m); d.rectangle((26, 26, W - 27, H - 27), fill=250); d.rectangle((44, 44, W - 45, H - 45), fill=110)
    for a, L, ver in ((66, W, 0), (66, H, 1)):
        n = round((L - 132) / 44)
        for i in range(n + 1):
            p = 66 + (L - 132) * i / n
            for q in (66, (W if ver else H) - 66): x, y = (q, p) if ver else (p, q); d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=225); d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=100)
    d.rectangle((90, 90, W - 91, H - 91), fill=245); d.rectangle((104, 104, W - 105, H - 105), fill=215); cx = W / 2; w = W / 2 - 120; top, ps = 130, 420; A = []
    for i in range(141):   # зубчатая арка
        t = i / 140 * math.pi; r = .90 + .10 * abs(math.sin(5 * t)) ** .6; A.append((cx - w * r * math.cos(t), ps - (ps - top) * r * math.sin(t) ** .8))
    d.polygon([(cx - w * .9, H - 122)] + A + [(cx + w * .9, H - 122)], fill=75); d.line([(cx - w * .9, H - 122)] + A + [(cx + w * .9, H - 122), (cx - w * .9, H - 122)], fill=252, width=11, joint='curve'); [zavitok(d, cx + k * 170, 150, .6 if k > 0 else math.pi - .6, 120, -k * 1.0, 6) for k in (1, -1)]
    d.line((cx, H - 150, cx, 250), fill=240, width=12)
    for i in range(7):
        y = H - 190 - i * 112; L = 330 - i * 24
        for k in (1, -1): zavitok(d, cx, y, -math.pi / 2 + k * .95, L, k * 1.05, 9)
    for k in range(8): a = k * math.pi / 4; d.ellipse((cx + 34 * math.cos(a) - 20, 232 + 34 * math.sin(a) - 20, cx + 34 * math.cos(a) + 20, 232 + 34 * math.sin(a) + 20), fill=240)
    d.ellipse((cx - 14, 218, cx + 14, 246), fill=90); d.polygon([(cx - 70, H - 126), (cx - 30, H - 190), (cx - 52, H - 240), (cx + 52, H - 240), (cx + 30, H - 190), (cx + 70, H - 126)], fill=235); relef(m, 'panel.png', 1.8)
def friz(W=1200, H=150):   # пояс: волна с листьями, стык без шва
    m = Image.new('L', (W, H), 80); d = ImageDraw.Draw(m); d.rectangle((0, 0, W, 14), fill=250); d.rectangle((0, H - 15, W, H), fill=250); f = lambda x: H / 2 + 34 * math.sin(x / W * 2 * math.pi * 6); d.line([(x, f(x)) for x in range(-10, W + 10, 4)], fill=240, width=9)
    for i in range(-1, 13):
        x = (i + .5) * W / 12; k = 1 if i % 2 else -1; y = H / 2 - k * 12
        for j in range(6): a = j * math.pi / 3; d.ellipse((x + 17 * math.cos(a) - 12, y + 17 * math.sin(a) - 12, x + 17 * math.cos(a) + 12, y + 17 * math.sin(a) + 12), fill=230)
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=90); [d.polygon([(x + s * 30, y), (x + s * 42, y - 10), (x + s * 58, y + k * 8), (x + s * 42, y + 10)], fill=215) for s in (1, -1)]
    relef(m, 'friz.png', 1.4)
# ---- свод: роспись по белому и плитка вдоль рёбер, обе без шва
def rospis(S=1024):   # белое поле, звёздчатые медальоны и побеги кобальтом и бирюзой, редкие цветки мареной
    K = 2; W = S * K; WH, CO, TU, MA, OH = (240, 234, 218), (38, 62, 128), (44, 132, 142), (160, 52, 58), (198, 152, 70); m = Image.new('RGB', (W, W), WH); d = ImageDraw.Draw(m)
    def kr(x, y, f):   # рисовать с переносом через край
        for i in (-W, 0, W):
            for j in (-W, 0, W):
                if -W * .4 < x + i < W * 1.4 and -W * .4 < y + j < W * 1.4: f(x + i, y + j)
    def cvet(x, y, r, c, c2): [d.ellipse((x + r * .62 * math.cos(k * 1.0472) - r * .42, y + r * .62 * math.sin(k * 1.0472) - r * .42, x + r * .62 * math.cos(k * 1.0472) + r * .42, y + r * .62 * math.sin(k * 1.0472) + r * .42), fill=c) for k in range(6)]; d.ellipse((x - r * .30, y - r * .30, x + r * .30, y + r * .30), fill=c2)
    def medal(x, y, R=W * .17):
        for r, c, w in ((1., CO, 16), (.84, TU, 9)): p = [(x + R * r * (1 if k % 2 == 0 else .78) * math.cos(k * math.pi / 8), y + R * r * (1 if k % 2 == 0 else .78) * math.sin(k * math.pi / 8)) for k in range(16)]; d.line(p + p[:2], fill=c, width=w, joint='curve')
        for k in range(8): a = k * math.pi / 4; u, v = math.cos(a), math.sin(a); d.polygon([(x + R * .18 * u, y + R * .18 * v), (x + R * .40 * u - R * .09 * v, y + R * .40 * v + R * .09 * u), (x + R * .66 * u, y + R * .66 * v), (x + R * .40 * u + R * .09 * v, y + R * .40 * v - R * .09 * u)], fill=CO if k % 2 else TU)
        cvet(x, y, R * .20, MA, OH)
    def pobeg(x, y, a, k):
        for s in (1, -1):
            b, X, Y, P = a + (0 if s > 0 else math.pi), x, y, []
            for i in range(46):
                X += W * .0062 * math.cos(b); Y += W * .0062 * math.sin(b); b += k * (.035 + .0022 * i); P.append((X, Y))
                if i % 9 == 5: [d.polygon([(X, Y), (X + 34 * math.cos(b + q * .7) - 11 * math.sin(b + q * .7), Y + 34 * math.sin(b + q * .7) + 11 * math.cos(b + q * .7)), (X + 64 * math.cos(b + q * .7), Y + 64 * math.sin(b + q * .7)), (X + 34 * math.cos(b + q * .7) + 11 * math.sin(b + q * .7), Y + 34 * math.sin(b + q * .7) - 11 * math.cos(b + q * .7))], fill=TU) for q in (1, -1)]
            d.line(P, fill=CO, width=9, joint='curve'); cvet(X, Y, 34, CO if s > 0 else MA, OH)
    for x, y in ((.25, .25), (.75, .75)): kr(x * W, y * W, medal)
    for x, y, a, k in ((.75, .25, .78, 1), (.25, .75, .78, -1)): kr(x * W, y * W, lambda u, v: pobeg(u, v, a, k)); kr(x * W, y * W, lambda u, v: pobeg(u, v, a + 1.57, k)); kr(x * W, y * W, lambda u, v: cvet(u, v, 62, CO, OH))
    m.resize((S, S), Image.LANCZOS).save(OUT + 'rospis.png')
def plitka(S=128, n=4):   # звезда и крест: бирюза, кобальт, белый шов
    K = 4; s = S * K; m = Image.new('RGB', (s * n, s * n), (232, 226, 208)); d = ImageDraw.Draw(m); C = ((40, 128, 140), (34, 56, 122), (52, 146, 150), (30, 48, 104)); r = np.random.RandomState(3)
    for j in range(n + 1):
        for i in range(n + 1):
            x, y = i * s, j * s; c = C[((i % n) + 2 * (j % n)) % 2]; R = s * .36; d.polygon([(x + R * (1 if k % 2 == 0 else .765) * math.cos(k * math.pi / 8), y + R * (1 if k % 2 == 0 else .765) * math.sin(k * math.pi / 8)) for k in range(16)], fill=c); d.ellipse((x - s * .13, y - s * .13, x + s * .13, y + s * .13), fill=(232, 222, 196)); d.ellipse((x - s * .07, y - s * .07, x + s * .07, y + s * .07), fill=(196, 148, 62))
    for j in range(n):
        for i in range(n): x, y = (i + .5) * s, (j + .5) * s; q = s * .30; e = s * .11; d.polygon([(x - q, y), (x - e, y - e), (x, y - q), (x + e, y - e), (x + q, y), (x + e, y + e), (x, y + q), (x - e, y + e)], fill=C[3 if (i + j) % 2 else 1])
    m.resize((S * n,) * 2, Image.LANCZOS).save(OUT + 'plitka.png')
# ---- шебеке: мелкие звёзды, стекло прозрачное и бледно-голубое
def sheb(nx=10, ny=14, S=110):
    W, H = nx * S, ny * S; K = 2; g = Image.new('RGB', (W * K, H * K), (244, 244, 236)); d = ImageDraw.Draw(g); l = Image.new('L', (W * K, H * K), 0); e = ImageDraw.Draw(l); s = S * K; P = [(238, 242, 240), (176, 210, 226), (222, 232, 232), (120, 172, 204), (246, 236, 206)]
    def poly(p, c, w): d.polygon(p, fill=c); e.line(p + p[:2], fill=255, width=w, joint='curve')
    for j in range(-1, ny + 1):
        for i in range(-1, nx + 1):
            x, y = (i + .5) * s, (j + .5) * s; R = s / 2; st = [(x + R * (1 if k % 2 == 0 else .765) * math.cos(k * math.pi / 8), y + R * (1 if k % 2 == 0 else .765) * math.sin(k * math.pi / 8)) for k in range(16)]; poly(st, P[(i + 2 * j) % 3], 13); o = [(x + R * .50 * math.cos(k * math.pi / 4 + math.pi / 8), y + R * .50 * math.sin(k * math.pi / 4 + math.pi / 8)) for k in range(8)]; poly(o, P[3] if (i + j) % 2 else P[4], 10); [e.line([o[k], st[(2 * k + 1) % 16]], fill=255, width=9) for k in range(8)]; X, Y = x + R, y + R; poly([(X - s * .12, Y), (X, Y - s * .12), (X + s * .12, Y), (X, Y + s * .12)], P[1], 9)
    g.resize((W, H), Image.LANCZOS).save(OUT + 'sheb_g.png'); l.resize((W, H), Image.LANCZOS).save(OUT + 'sheb_l.png')
# ---- ковёр: узлы; синее поле, крупные пальметты рядами со сдвигом, побеги, кремовая кайма
def knot(m, o, W, H, seed):
    a = np.asarray(m).astype(float); n = np.random.RandomState(seed); ab = np.cumsum(n.normal(0, .012, H)); ab -= np.linspace(ab[0], ab[-1], H); a *= (1 + np.clip(ab, -.14, .14))[:, None, None]; a *= n.normal(1, .05, (H, W, 1)); k = np.repeat(np.repeat(a, 8, 0), 8, 1); yy, xx = np.mgrid[0:H * 8, 0:W * 8]; kn = .9 + .1 * np.abs(np.sin(xx * math.pi / 8)) * np.abs(np.sin(yy * math.pi / 8 + (xx // 8 % 2) * .6)); Image.fromarray(np.clip(k * kn[..., None], 0, 255).astype('uint8')).save(OUT + o)
def rh(d, x, y, r, c): [d.line((x - r + abs(k), y + k, x + r - abs(k), y + k), fill=c) for k in range(-r, r + 1)]
def palmetta(d, x, y, r, c, e, f, s=1):   # веер лепестков над чашечкой, ступенями
    for R, col in ((r, IV), (r - 2, c), (r * .66, e), (r * .58, f), (r * .30, IV), (r * .18, MD if f != MD else NAVY)):
        for v in range(-int(r * 1.1), int(r * 1.1) + 1):
            for u in range(-r, r + 1):
                a = math.atan2(-s * v, u); q = math.hypot(u, v * .92)
                lim = R * (1 + .13 * math.cos(9 * (a - math.pi / 2))) * (1.05 if s * v < 0 else .72 + .18 * abs(math.cos(a)))
                if q <= lim: d.point((x + u, y + v), fill=col)
    for k in (-1, 1): d.line((x + k * 2, y + s * int(r * .7), x + k * int(r * .8), y + s * int(r * 1.0)), fill=GR, width=2); rh(d, x + k * int(r * .85), y + s * int(r * 1.0), 3, OC)
def kaima(d, W, H, a, w, bg, cols, step):
    d.rectangle((a, a, W - 1 - a, H - 1 - a), fill=bg)
    for L, hor in ((W, 1), (H, 0)):
        n = round((L - 2 * a - w) / step); s = (L - 2 * a - w) / n
        for i in range(n + 1):
            p = round(a + w / 2 + i * s)
            for q in (a + w // 2, (H if hor else W) - 1 - a - w // 2): x, y = (p, q) if hor else (q, p); r = w // 2 - 2; rh(d, x, y, r, DK if w > 12 else cols[i % len(cols)]); rh(d, x, y, r - 1, cols[i % len(cols)]); rh(d, x, y, r // 2, IV if cols[i % len(cols)] != IV else MD); d.point((x, y), fill=DK)
def carpet(o, W, H, fld, kai, seed, sx, sy, r, pal):
    m = Image.new('RGB', (W, H), DK); d = ImageDraw.Draw(m); fr = lambda a, c: d.rectangle((a, a, W - 1 - a, H - 1 - a), fill=c); fr(2, MD); kaima(d, W, H, 5, 9, NAVY, (OC, IV), 9); fr(15, DK); kaima(d, W, H, 16, 23, kai, (MD, TQ, GR, OC), 23); fr(40, DK); kaima(d, W, H, 41, 9, MD, (IV, OC), 9); fr(51, DK); fr(52, fld); F = Image.new('RGB', (W, H), fld); q = ImageDraw.Draw(F); cx = W // 2; rows = int((H - 104) / sy) + 2
    for j in range(-1, rows):
        y = H // 2 + round((j - rows / 2 + .5) * sy); off = sx / 2 if j % 2 else 0
        for i in range(-3, 4):   # побеги ромбами между пальметтами
            x = cx + round(i * sx + off)
            for s in (1, -1): q.line([(x, y), (x + s * sx * .30, y + sy * .30), (x + s * sx / 2, y + sy)], fill=TQ, width=1); rh(q, round(x + s * sx * .30), round(y + sy * .32), 4, IV); rh(q, round(x + s * sx * .30), round(y + sy * .32), 3, (RS, OC)[(i + j) % 2]); rh(q, round(x + s * sx * .46), round(y + sy * .72), 2, GR)
        for i in range(-3, 4): x = cx + round(i * sx + off); c, e, f = pal[(abs(i * 2 + (1 if off and i >= 0 else 0) + (1 if off and i < 0 else 0)) + j) % len(pal)] if not off else pal[(j + min(abs(i), abs(i + 1))) % len(pal)]; palmetta(q, x, y, r, c, e, f, 1 if j % 2 else -1)
    m.paste(F.crop((53, 53, W - 53, H - 53)), (53, 53)); knot(m, o, W, H, seed)
if __name__ == '__main__':
    rospis(); plitka(); setka(); panel(); friz(); sheb(); carpet('carpet1.png', 240, 384, NAVY, IV, 3, 46, 46, 17, ((MD, OC, NAVY), (RS, IV, TQ), (OC, MD, IV), (TQ, IV, MD))); carpet('carpet2.png', 200, 420, (196, 176, 132), NAVY, 7, 36, 38, 11, ((NAVY, IV, MD), (TQ, IV, NAVY), (MD, OC, NAVY)))
