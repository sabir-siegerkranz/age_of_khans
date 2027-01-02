"""Узоры ночи мугама: три парчи, роспись стены, ночное небо за окном, синее ночное шебеке. python3 tex_mugam.py -> mugam/*.png"""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)) + '/'; O = H + 'mugam/'; os.makedirs(O, exist_ok=True); S = 1536; F = 512
class Kist:   # рисунок на плитке: всё повторяется через край
    def __init__(s, bg): s.im = Image.new('RGBA', (S, S), bg); s.d = ImageDraw.Draw(s.im)
    def poly(s, P, c):
        for a in (-1, 0, 1):
            for b in (-1, 0, 1): s.d.polygon([((x + a) * S, (y + b) * S) for x, y in P], fill=c)
    def line(s, P, w, c):
        for a in (-1, 0, 1):
            for b in (-1, 0, 1): Q = [((x + a) * S, (y + b) * S) for x, y in P]; s.d.line(Q, fill=c, width=int(w * S), joint='curve'); [s.d.ellipse((x - w * S / 2, y - w * S / 2, x + w * S / 2, y + w * S / 2), fill=c) for x, y in (Q[0], Q[-1])]
    def save(s, n): s.im.resize((F * 2, F * 2), Image.LANCZOS).save(O + n + '.png')
def lep(x, y, a, l, w, k=.0, n=14):   # лепесток: острый лист от точки под углом a
    t = np.linspace(0, 1, n); b = w * np.sin(np.pi * t ** .8); c, s = math.cos(a), math.sin(a); L = [(l * u, v + k * u * u) for u, v in zip(t, b)] + [(l * u, -v + k * u * u) for u, v in zip(t[::-1], b[::-1])]; return [(x + p * c - q * s, y + p * s + q * c) for p, q in L]
def cvetok(K, x, y, r, c1, c2, c3, kont, n=8, a0=0.):   # розетка в два ряда с обводкой
    for m, rr, cc, ww in ((n, 1.14, kont, .30), (n, 1., c1, .24), (n, .62, c2, .15)):
        for i in range(m): a = a0 + 2 * math.pi * i / m; K.poly(lep(x, y, a, r * rr, r * ww), cc)
    K.poly([(x + r * .24 * math.cos(t), y + r * .24 * math.sin(t)) for t in np.linspace(0, 6.28, 20)], c3)
def granat_(K, x, y, r, c1, c2, zol, list_):   # цветок граната: чаша с зубцами, внутри чешуя, по бокам листья
    for s in (1, -1): K.poly(lep(x, y + r * .9, -math.pi / 2 + s * 1.15, r * 1.5, r * .22, s * -.0), list_); K.poly(lep(x, y + r * 1.0, -math.pi / 2 + s * 1.9, r * 1.0, r * .18), list_)
    for k, c in ((1.16, zol), (1., c1)):
        P = [(x + k * r * .78 * math.cos(t) * (1 - .22 * max(0, -math.sin(t))), y + k * r * math.sin(t) * .95) for t in np.linspace(-.9, math.pi + .9, 40)]; top = [(x - k * r * .42, y - k * r * 1.25), (x - k * r * .2, y - k * r * .85), (x, y - k * r * 1.45), (x + k * r * .2, y - k * r * .85), (x + k * r * .42, y - k * r * 1.25)]; K.poly(P + top, c)
    for i, yy in enumerate((.35, .0, -.35)):
        for j in range(3 - (i % 2)): K.poly(lep(x + (j - (2 - i % 2) / 2) * r * .42, y + yy * r + r * .2, -math.pi / 2, r * .34, r * .11), c2)
def reshetka(n, bg, loza, kont, g1, g2, zol, list_, r1, r2):   # стрельчатая сетка лоз, в каждом окне цветок граната, на скрещеньях розетки
    K = Kist(bg); t = np.linspace(0, 1, 60)
    for w, c in ((.030, kont), (.018, loza)):
        for s in (1, -1):
            for x0 in (.0, .5): K.line([(x0 + s * .25 * (.5 - .5 * math.cos(2 * math.pi * u)) * 1.0, u) for u in t], w, c)
    for s in (1, -1):
        for x0 in (.0, .5):
            for u in np.arange(.06, .95, .11):
                if abs(u - .5) < .08: continue
                x = x0 + s * .25 * (.5 - .5 * math.cos(2 * math.pi * u)); a = math.atan2(1, s * .25 * math.pi * math.sin(2 * math.pi * u)); K.poly(lep(x, u, a + .9, .055, .013), list_); K.poly(lep(x, u, a - .9, .055, .013), list_)
    for x, y in ((.25, .0), (.75, .0), (0, .5), (.5, .5)): granat_(K, x, y, .088, g1, g2, zol, list_)
    for x, y in ((0, 0), (.5, 0), (.25, .5), (.75, .5)): cvetok(K, x, y, .060, r1, r2, zol, kont)
    K.save(n)
def kusty(n, bg, steb, kont, cv, zol):   # цветущие кустики вразбежку: стебель, пять цветов, листья; ряд смотрит влево, ряд вправо
    K = Kist(bg)
    for i, (x, y) in enumerate(((.25, .30), (.75, .80))):
        s = 1 if i == 0 else -1
        for j, (dx, dy, r) in enumerate(((.0, -.22, .066), (-.135, -.11, .050), (.135, -.13, .050), (-.10, .03, .038), (.11, .02, .038))):
            K.line([(x, y + .17), (x + s * dx * .35, y + .08), (x + s * dx, y + dy)], .010, steb); cvetok(K, x + s * dx, y + dy, r, cv[j % len(cv)], cv[(j + 1) % len(cv)], zol, kont, 7 if j % 2 else 8, j)
        for a, l in ((-.5, .13), (-2.64, .13), (.35, .09), (2.8, .09), (-1.1, .10), (-2.05, .10)): K.poly(lep(x, y + .13, a, l, .018), steb)
        K.poly(lep(x - .05, y + .18, 0, .10, .016), zol)
    for x, y in ((.25, .80), (.75, .30)): cvetok(K, x, y, .030, zol, kont, cv[0], zol, 6); [K.poly(lep(x + .05 * math.cos(a), y + .05 * math.sin(a), a, .035, .009), zol) for a in np.arange(0, 6.2, math.pi / 2)]
    K.save(n)
def polosy(n, bg, bg2, zol, kont, cv, list_):   # полосатый шёлк: в широкой полосе вьётся лоза с цветами, узкие золотые
    K = Kist(bg)
    for x in (0, .5): K.poly([(x + .17, 0), (x + .33, 0), (x + .33, 1), (x + .17, 1)], bg2); [K.line([(x + a, -.05), (x + a, 1.05)], w, zol) for a, w in ((.17, .012), (.33, .012), (.145, .005), (.355, .005))]; [K.poly([(x + .25, y - .035), (x + .285, y), (x + .25, y + .035), (x + .215, y)], zol) for y in np.arange(.0625, 1, .125)]; [K.poly([(x + .25, y - .018), (x + .268, y), (x + .25, y + .018), (x + .232, y)], kont) for y in np.arange(.0625, 1, .125)]
    for x, s in ((0, 1), (.5, -1)):
        K.line([(x + s * .045 * math.sin(2 * math.pi * 2 * u), u) for u in np.linspace(-.02, 1.02, 140)], .011, list_)
        for k in range(4): y = .125 + k * .25; e = s * (1 if k % 2 == 0 else -1); cvetok(K, x + e * .035, y, .070, cv[k % 2], cv[2], zol, zol, 8, .2); K.poly(lep(x - e * .005, y + .10, .6 if e > 0 else 2.5, .085, .020), list_); K.poly(lep(x - e * .005, y + .11, -.5 if e > 0 else -2.6, .075, .018), list_)
    K.save(n)
Z = (214, 164, 74, 255)
reshetka('parcha_a', (236, 218, 178, 255), (176, 124, 46, 255), (236, 218, 178, 255), (168, 30, 38, 255), (232, 176, 92, 255), (196, 142, 56, 255), (62, 112, 78, 255), (34, 84, 122, 255), (226, 196, 130, 255))
kusty('parcha_b', (18, 92, 102, 255), (222, 178, 92, 255), (10, 50, 62, 255), ((238, 222, 184, 255), (204, 62, 48, 255)), (226, 176, 82, 255))
polosy('parcha_c', (98, 24, 62, 255), (66, 16, 54, 255), Z, (150, 30, 44, 255), ((236, 206, 150, 255), (222, 118, 70, 255), (150, 30, 44, 255)), (104, 132, 92, 255))
reshetka('stena', (126, 26, 30, 255), (206, 156, 72, 255), (84, 14, 22, 255), (232, 204, 148, 255), (176, 52, 40, 255), (206, 156, 72, 255), (46, 116, 108, 255), (36, 96, 116, 255), (230, 200, 140, 255))
# ночь за окном: луна, звёзды, горы, крыши Шуши с тёплыми окнами, кипарисы
W, Hh = 1500, 1500; q = random.Random(7); r = np.random.RandomState(7); y, x = np.mgrid[0:Hh, 0:W] / Hh; u = y[..., None]
c = lambda *a: np.array(a, float); im = np.where(u < .62, c(14, 26, 74) + (c(44, 86, 150) - c(14, 26, 74)) * (u / .62) ** 1.3, c(44, 86, 150) + (c(104, 132, 170) - c(44, 86, 150)) * np.clip((u - .62) / .16, 0, 1))
mx, my, mr = .30, .25, .050; d = np.hypot(x - mx, y - my); im += (np.exp(-(d / .16) ** 1.3) * 62)[..., None] * c(.75, .9, 1.) ; I = Image.fromarray(im.clip(0, 255).astype('uint8')).resize((W * 2, Hh * 2)); g = ImageDraw.Draw(I); T = 2 * Hh
for _ in range(210):
    a, b, s = q.random(), q.random() ** 1.3 * .66, q.choice((1, 1.5, 1.5, 2, 3, 4)); 
    if math.hypot(a - mx, b - my) > .09: k = q.uniform(.6, 1); g.ellipse((a * T - s, b * T - s, a * T + s, b * T + s), fill=tuple(int(v * k) for v in (255, 246, 226)))
t = np.linspace(-2.15, 2.15, 60); kr = [(mx + mr * math.cos(v + .5), my + mr * math.sin(v + .5)) for v in t]; ox, oy = mx - mr * .46 * math.cos(.5), my - mr * .46 * math.sin(.5); e0 = kr[-1]; e1 = kr[0]; R2 = math.hypot(e0[0] - ox, e0[1] - oy); a0, a1 = math.atan2(e0[1] - oy, e0[0] - ox), math.atan2(e1[1] - oy, e1[0] - ox); kr += [(ox + R2 * math.cos(v), oy + R2 * math.sin(v)) for v in np.linspace(a0, a1, 50)]; g.polygon([(a * T, b * T) for a, b in kr], fill=(255, 244, 214))
def hrebet(y0, h, f, col, sd): rr = np.random.RandomState(sd); xs = np.linspace(0, 1, 400); z = sum(np.interp(xs * k, np.arange(k + 2), rr.rand(k + 2)) / k ** .8 for k in (3, 6, 13, 29)); z = (z - z.min()) / np.ptp(z); g.polygon([(a * T, (y0 - h * b) * T) for a, b in zip(xs, z)] + [(T, T), (0, T)], fill=col)
hrebet(.72, .17, 3, (50, 74, 124), 4); hrebet(.76, .10, 3, (32, 50, 92), 9)
for ry, n, k in ((.775, 26, .8), (.815, 20, 1.1), (.87, 15, 1.5)):
    for i in range(n):
        a = (i + q.uniform(.1, .9)) / n; w, h = k * q.uniform(.026, .05), k * q.uniform(.022, .045); col = tuple(int(v * q.uniform(.8, 1.15)) for v in ((30, 38, 66) if k < 1 else (24, 27, 48) if k < 1.3 else (18, 18, 34))); g.rectangle([(a - w) * T, (ry - h) * T, (a + w) * T, T], fill=col); g.rectangle([(a - w * 1.08) * T, (ry - h - .004 * k) * T, (a + w * 1.08) * T, (ry - h) * T], fill=tuple(int(v * 1.7) for v in col))
        for j in range(q.choice((0, 1, 2, 2))): b = a + q.uniform(-.7, .6) * w; z = ry - h * .62; ww = .0045 * k; g.rectangle([(b - ww) * T, z * T, (b + ww) * T, (z + .013 * k) * T], fill=q.choice(((255, 188, 92), (248, 160, 70)))); g.pieslice([(b - ww) * T, (z - ww) * T, (b + ww) * T, (z + ww) * T], 180, 360, fill=(255, 188, 92))
def kiparis(a, b, h, w, col):
    L = [(a + w * math.sin(math.pi * min(1, v ** .62)) * (1 + .12 * math.sin(v * 46 + a * 50)) * .9, b - h * (1 - v)) for v in np.linspace(0, 1, 70)]; Rr = [(a - w * math.sin(math.pi * min(1, v ** .62)) * (1 + .12 * math.sin(v * 41 + a * 20)) * .9, b - h * (1 - v)) for v in np.linspace(1, 0, 70)]; g.polygon([(p * T, s * T) for p, s in L + Rr], fill=col)
for a, b, h, w in ((.07, .96, .46, .040), (.155, .99, .36, .034), (.86, .97, .52, .044), (.95, 1., .40, .038), (.60, .96, .22, .022)): kiparis(a, b, h, w, (12, 26, 36)); kiparis(a - w * .30, b - .01, h * .9, w * .30, (26, 52, 68))
I = I.resize((W, Hh), Image.LANCZOS); B = I.filter(ImageFilter.GaussianBlur(9)); I = Image.fromarray((np.asarray(I, float) + np.asarray(B, float) * .16).clip(0, 255).astype('uint8')); I.save(O + 'noch.png')
# шебеке ночью: то же стекло, луна за ним — кобальт и бирюза, кое-где янтарь от комнатных свечей
G = np.asarray(Image.open(H + 'baku/sheb_g.png').convert('RGB'), float) / 255; mxx, mn = G.max(-1, keepdims=True), G.min(-1, keepdims=True); tep = np.clip((G[..., :1] - G[..., 2:]) * 1.6, 0, 1); N = G * c(.42, .80, 1.25) * (1 - tep * .35) + tep * c(.34, .12, .02); Image.fromarray((N * 255).clip(0, 255).astype('uint8')).save(O + 'sheb_n.png')
S_ = Image.new('RGB', (1500, 420)); [S_.paste(Image.open(O + f).convert('RGB').resize((295, 400)), (i * 300, 0)) for i, f in enumerate(('parcha_a.png', 'parcha_b.png', 'parcha_c.png', 'stena.png', 'noch.png'))]; S_.save('/private/tmp/claude-501/s/753347359221/scratchpad/uz.jpg')
