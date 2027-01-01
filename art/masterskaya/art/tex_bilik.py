"""Чертёж и страницы с фигурами для картины «New Knowledge»: только линии, ни одной буквы. ~/khanates-blender/bin/python tex_bilik.py  -> tx_bilik.png, tx_figury.png"""
import math, random, os
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; random.seed(6); K = 2
def bumaga(w, h, c):
    r = np.random.RandomState(3); n = sum(np.asarray(Image.fromarray((r.rand(h // s + 2, w // s + 2) * 255).astype('uint8')).resize((w, h), Image.BICUBIC), float) / 255 * k for s, k in ((240, .5), (60, .3), (9, .2))); return Image.fromarray(np.clip(np.array(c)[None, None] * (.90 + .16 * n[..., None]), 0, 255).astype('uint8'))
class L:   # рука, а не машина: линия чуть дрожит, нажим меняется
    def __init__(s, im, ink): s.d = ImageDraw.Draw(im); s.ink = ink
    def lin(s, P, w=3, c=None):
        Q = []
        for a, b in zip(P, P[1:]): m = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 14)); Q += [(a[0] + (b[0] - a[0]) * i / m, a[1] + (b[1] - a[1]) * i / m) for i in range(m)]
        Q.append(P[-1]); f = random.uniform(0, 6); Q = [(x + .9 * math.sin(i * .5 + f), y + .9 * math.cos(i * .37 + f)) for i, (x, y) in enumerate(Q)]
        for i, (a, b) in enumerate(zip(Q, Q[1:])): s.d.line([a, b], fill=c or s.ink, width=max(1, int(w + 1.1 * math.sin(i * .21 + f))))
    def okr(s, x, y, r, w=3, a=0, b=2 * math.pi, c=None): n = max(16, int(r * abs(b - a) / 9)); s.lin([(x + r * math.cos(a + (b - a) * i / n), y + r * math.sin(a + (b - a) * i / n)) for i in range(n + 1)], w, c)
    def pun(s, a, b, w=2, c=None): n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 26)); [s.lin([(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n), (a[0] + (b[0] - a[0]) * (i + .55) / n, a[1] + (b[1] - a[1]) * (i + .55) / n)], w, c) for i in range(n)]
    def shtr(s, x, y, w, h, n=9): [s.lin([(x + w * i / n, y + h), (x + w * (i + .7) / n, y)], 1) for i in range(n)]
RED = (150, 42, 30)
def chertezh():   # водяное колесо с зубчатой передачей, под ним свод моста; оси красным
    W, Hh = 1500, 1060; im = bumaga(W, Hh, (226, 206, 166)); q = L(im, (52, 34, 24)); x, y, r = 470, 420, 290; q.okr(x, y, r, 5); q.okr(x, y, r - 34, 3); q.okr(x, y, 52, 4); q.okr(x, y, 18, 4)
    for i in range(12): a = 2 * math.pi * i / 12 + .1; c, s = math.cos(a), math.sin(a); [q.lin([(x + 50 * c - k * s, y + 50 * s + k * c), (x + (r - 34) * c - k * s, y + (r - 34) * s + k * c)], 2) for k in (-7, 7)]; q.lin([(x + (r - 34) * c, y + (r - 34) * s), (x + (r + 44) * math.cos(a + .13), y + (r + 44) * math.sin(a + .13)), (x + r * math.cos(a + .24), y + r * math.sin(a + .24))], 4)
    gx, gy, gr = 905, 420, 142; q.okr(gx, gy, gr - 20, 3); q.okr(gx, gy, 34, 3); z = 24; q.lin([(gx + (gr if i % 4 in (1, 2) else gr - 20) * math.cos(2 * math.pi * (i // 2 * 2 + (i % 2)) / (z * 2) ), gy + (gr if i % 4 in (1, 2) else gr - 20) * math.sin(2 * math.pi * (i // 2 * 2 + (i % 2)) / (z * 2))) for i in range(z * 2 + 1)], 3); px, py = 1108, 420; q.okr(px, py, 62, 3); q.okr(px, py, 16, 3)
    [q.lin([(px + 62 * math.cos(a), py + 62 * math.sin(a)), (px + 76 * math.cos(a + .08), py + 76 * math.sin(a + .08)), (px + 62 * math.cos(a + .2), py + 62 * math.sin(a + .2))], 3) for a in [2 * math.pi * i / 14 for i in range(14)]]
    q.pun((90, 420), (1310, 420), 3, RED); q.pun((470, 40), (470, 800), 3, RED); q.pun((905, 210), (905, 640), 2, RED)
    for a, b in ((90, 400), (540, 860), (980, 1290)): q.okr((a + b) / 2, 930, (b - a) / 2, 4, math.pi, 2 * math.pi); q.okr((a + b) / 2, 930, (b - a) / 2 + 30, 3, math.pi, 2 * math.pi); [q.lin([((a + b) / 2 + R_ * math.cos(t), 930 + R_ * math.sin(t)) for R_ in ((b - a) / 2, (b - a) / 2 + 30)], 2) for t in [math.pi * (1 + i / 11) for i in range(12)]]
    q.lin([(40, 930), (1400, 930)], 4); q.lin([(50, 748), (1390, 748)], 3); q.shtr(405, 860, 130, 66); q.shtr(865, 860, 110, 66); [q.lin([(x0, 985 + 9 * math.sin(x0 * .04 + k)) for x0 in range(60 + 30 * k, 1380 - 60 * k, 16)], 2) for k in range(3)]
    q.lin([(1180, 110), (1420, 110), (1420, 260), (1180, 260), (1180, 110)], 3); q.lin([(1180, 110), (1240, 70), (1470, 70), (1420, 110)], 3); q.lin([(1470, 70), (1470, 215), (1420, 260)], 3); q.okr(1300, 185, 44, 3); [q.okr(1180 + 12 * i, 300, 3, 2) for i in range(1, 20, 2)]
    for a, b in (((180, 90), (760, 90)), ((1040, 560), (1180, 560))): q.lin([a, b], 2, RED); [q.lin([(p[0] - 8, p[1] - 12), (p[0] + 8, p[1] + 12)], 3, RED) for p in (a, b)]   # размерные линии без цифр
    im = im.filter(ImageFilter.GaussianBlur(.7)); im.save(H + 'tx_bilik.png')
def figury():   # две страницы книги: круги, призмы, рычаг, звёзды; узкая красная рамка
    W, Hh = 1400, 1030; im = bumaga(W, Hh, (232, 216, 180)); q = L(im, (46, 32, 26))
    for x0 in (80, 780): [q.lin([(x0 - e, 80 - e), (x0 + 540 + e, 80 - e), (x0 + 540 + e, 950 + e), (x0 - e, 950 + e), (x0 - e, 80 - e)], 2, RED if e else (60, 70, 110)) for e in (0, 9)]
    x, y = 350, 290; q.okr(x, y, 160, 4); q.okr(x, y, 110, 2); P = [(x + 160 * math.cos(2 * math.pi * i * 3 / 8 - 1.57), y + 160 * math.sin(2 * math.pi * i * 3 / 8 - 1.57)) for i in range(9)]; q.lin(P, 3); q.pun((x - 200, y), (x + 200, y), 2, RED)
    q.lin([(150, 860), (550, 860), (550, 560), (150, 860)], 4); q.okr(150, 860, 70, 2, -.64, 0); q.lin([(520, 860), (520, 830), (550, 830)], 2); q.lin([(390, 860), (550, 655)], 2, RED); q.pun((150, 560), (550, 560), 2)
    x = 1050; q.lin([(830, 330), (1270, 250)], 5); q.lin([(x - 40, 400), (x, 290), (x + 40, 400), (x - 40, 400)], 4); q.okr(850, 378, 34, 3); q.lin([(850, 326), (850, 344)], 2); q.okr(1250, 330, 56, 3); q.lin([(1250, 254), (1250, 274)], 2); q.shtr(980, 402, 140, 20)
    for r in (40, 90, 140, 190): q.okr(x, 720, r, 3 if r != 90 else 2)
    [q.okr(x + r * math.cos(a), 720 + r * math.sin(a), s, 4, c=RED if s == 13 else None) for r, a, s in ((90, .6, 9), (140, 2.4, 13), (190, 4.4, 11), (0, 0, 22))]; q.pun((x - 205, 720), (x + 205, 720), 2, RED)
    im = im.filter(ImageFilter.GaussianBlur(.6)); d = np.asarray(im, float); u = np.abs(np.linspace(-1, 1, W)); im = Image.fromarray((d * (1 - .35 * np.exp(-(u / .03) ** 2))[None, :, None]).astype('uint8')); im.save(H + 'tx_figury.png')
if __name__ == '__main__': chertezh(); figury()
