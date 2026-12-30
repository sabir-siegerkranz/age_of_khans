"""Карабахский ковёр узелками (по ковру «Ханлыг»): один узел — k пикселей.  carpet.py -> out/carpet.jpg, out/carpet_edge.png"""
import numpy as np, math, os
from PIL import Image
PAL = {'r': '#8e1f1f', 'R': '#b03a2c', 'n': '#1a2542', 'b': '#4a6d96', 'g': '#d9a94a', 'w': '#eadcb6', 'o': '#c96a3a', 'e': '#5c6b3c', 'k': '#1c1412', 'p': '#d98f7a'}
RGB = {k: np.array([int(v[i:i+2], 16) for i in (1, 3, 5)], float) for k, v in PAL.items()}
class Grid:
    def __init__(s, w, h, c, S=2): s.a = np.full((h*S, w*S), c, dtype='U1'); s.Y, s.X = (np.mgrid[0:h*S, 0:w*S]+.5)/S-.5  # S узлов на единицу рисунка
    def put(s, m, c): s.a[m] = c
    def polar(s, cx, cy, layers, up=0):
        """цветок: слои (радиус, лепестков, глубина, цвет, вытянутость вверх)"""
        dx, dy = s.X-cx, s.Y-cy; dx, dy = dx*math.cos(up)+dy*math.sin(up), -dx*math.sin(up)+dy*math.cos(up)
        for r, n, d, c, st in layers:
            y = np.where(dy < 0, dy/st, dy*1.15); q = np.hypot(dx, y); t = np.arctan2(dx, -y); s.put(q < r*(1-d+d*np.abs(np.cos(t*n/2))), c)
    def palmette(s, cx, cy, R, up=0, c=('g', 'n', 'p', 'w')): s.polar(cx, cy, [(R+1.2, 10, .34, 'k', 1.25), (R, 10, .34, c[0], 1.25), (R*.68, 8, .3, c[1], 1.2), (R*.48, 6, .3, c[2], 1.1), (R*.24, 4, 0, c[3], 1)], up)
    def rosette(s, cx, cy, R, c=('w', 'R', 'g')): s.polar(cx, cy, [(R+1, 5, .22, 'k', 1), (R, 5, .22, c[0], 1), (R*.55, 5, 0, c[1], 1), (R*.25, 4, 0, c[2], 1)])
    def line(s, x0, y0, x1, y1, c, w=.6):
        L = math.hypot(x1-x0, y1-y0) or 1; t = np.clip(((s.X-x0)*(x1-x0)+(s.Y-y0)*(y1-y0))/L/L, 0, 1); s.put(np.hypot(s.X-x0-t*(x1-x0), s.Y-y0-t*(y1-y0)) < w, c)
    def leaf(s, x, y, a, L, c): # перистый лист
        ca, sa = math.cos(a), math.sin(a); u = (s.X-x)*ca+(s.Y-y)*sa; v = -(s.X-x)*sa+(s.Y-y)*ca; s.put((u > 0) & (u < L) & (np.abs(v) < (1-u/L)*L*.28+.4) & ((np.floor(u) % 2 == 0) | (np.abs(v) < .6)), c)
def carpet(W=430, H=241, border=True, medal=True):
    g = Grid(W, H, 'r'); X, Y = g.X, g.Y; d = np.minimum(np.minimum(X, W-1-X), np.minimum(Y, H-1-Y)); cx, cy = (W-1)/2, (H-1)/2; B = 31
    # поле: синие углы ступенями
    u, v = np.floor(np.abs(X-cx)/3)*3, np.floor(np.abs(Y-cy)/3)*3; e = u/(cx-B+8)+v/(cy-B+4); lim = 1.5
    g.put(e > lim-.045, 'k'); g.put(e > lim-.034, 'w'); g.put(e > lim-.01, 'k'); g.put(e > lim, 'n')
    for sx in (1, -1):
        for sy in (1, -1):
            P = lambda a, b: (cx+sx*(cx-B-a), cy+sy*(cy-B-b)); f = lambda a, b, R, c: g.palmette(*P(a, b), R, math.atan2(-sx*1., sy*1.)+math.pi*(sy < 0)*0, c)
            for a in ((6, 6, 40, 14), (12, 12, 14, 46), (40, 14, 62, 9), (14, 40, 8, 58), (26, 10, 30, 28)): g.line(*P(a[0], a[1]), *P(a[2], a[3]), 'e', .7)
            for a, b, t in ((22, 20, .5), (48, 8, 2.8), (9, 48, 1.2), (30, 24, 1.9), (56, 16, .3)): x, y = P(a, b); g.leaf(x, y, math.atan2(-sy*math.sin(t), -sx*math.cos(t)), 9, 'e')
            f(15, 14, 8, ('R', 'b', 'w', 'g')); f(41, 12, 6, ('g', 'R', 'w', 'n')); f(12, 42, 6, ('p', 'n', 'g', 'R')); g.rosette(*P(63, 7), 3.4, ('b', 'w', 'R')); g.rosette(*P(29, 27), 3.2, ('w', 'R', 'g')); g.rosette(*P(6, 58), 2.8, ('g', 'R', 'w')); g.rosette(*P(27, 7), 2.6, ('p', 'w', 'n'))
    if medal:
        u, v = np.floor(np.abs(X-cx)/2.5)*2.5, np.floor(np.abs(Y-cy)/2.5)*2.5; e = u/72+v/52
        for q, c in ((1.1, 'k'), (1.07, 'w'), (1.02, 'n'), (.62, 'k'), (.6, 'g'), (.55, 'b')): g.put(e < q, c)
        for a, b, R, t in ((0, -37, 5, 0), (0, 37, 5, math.pi), (50, 0, 6, math.pi/2), (-50, 0, 6, -math.pi/2)): g.palmette(cx+a, cy+b, R, t, ('R', 'w', 'g', 'n'))
        for a, b in ((27, 18), (-27, 18), (27, -18), (-27, -18)): g.rosette(cx+a, cy+b, 3.4, ('p', 'w', 'R'))
        g.polar(cx, cy, [(17, 8, .2, 'k', 1), (16, 8, .2, 'R', 1), (10, 8, .2, 'w', 1), (7, 8, .1, 'n', 1), (3, 4, 0, 'g', 1)])
    if border:
        for a, b, c in ((0, 2, 'k'), (2, 7, 'w'), (7, 8, 'k'), (8, 24, 'n'), (24, 25, 'k'), (25, 29, 'w'), (29, 31, 'k')): g.put((d >= a) & (d < b), c)
        for a, w in ((2, 5), (25, 4)): # охранные полосы: зубцы и крючки
            m = (d >= a) & (d < a+w); s = np.where(np.minimum(Y, H-1-Y) < np.minimum(X, W-1-X), np.abs(X-cx), np.abs(Y-cy)); z = (s % 8); q = d-a; g.put(m & (z < 4+0*q) & (np.abs(z-2) <= q*.6), 'R'); g.put(m & (z >= 4) & (np.abs(z-6) <= (w-1-q)*.6), 'b')
        def side(n, L, at): # пальметты вдоль полосы, стебель зигзагом
            st = L/n
            for i in range(n):
                t = -L/2+st*(i+.5); odd = i % 2; x, y, a = at(t, 16); x2, y2, _ = at(t+st/2, 16); 
                xa, ya, _ = at(t-st/2, 16); xo, yo, _ = at(t, 11 if odd else 21); g.line(xa, ya, xo, yo, 'g', .55); g.line(xo, yo, x2, y2, 'g', .55)
                for q in (-.32, .32): xl, yl, al = at(t+q*st, 20 if odd else 12); g.leaf(xl, yl, al+(1.57 if q > 0 else -1.57), 4.5, 'e')
                g.palmette(x, y, 6.2, a+(math.pi if odd else 0), [('R', 'w', 'b', 'g'), ('g', 'R', 'w', 'n'), ('p', 'n', 'g', 'w'), ('b', 'w', 'R', 'g')][(abs(2*i-n+1)//2) % 4]); g.rosette(x2, y2, 2.2, ('w', 'R', 'g'))
        nx, ny = 17, 9
        side(nx, W-34, lambda t, q: (cx+t, q-.5, 0)); side(nx, W-34, lambda t, q: (cx+t, H-.5-q, math.pi)); side(ny, H-34, lambda t, q: (q-.5, cy+t, -math.pi/2)); side(ny, H-34, lambda t, q: (W-.5-q, cy+t, math.pi/2))
    return g.a
def weave(a, k=4, seed=3):
    r = np.random.default_rng(seed); h, w = a.shape; c = np.zeros((h, w, 3))
    for q, v in RGB.items(): c[a == q] = v
    ab = np.repeat(np.interp(np.arange(h), np.arange(0, h+12, 6), r.normal(0, .05, len(np.arange(0, h+12, 6))))[:, None], w, 1) # абраш: полосы разной окраски шерсти
    c *= (1+ab+r.normal(0, .045, (h, w)))[..., None]; b = np.repeat(np.repeat(c, k, 0), k, 1); y, x = np.mgrid[0:h*k, 0:w*k]; u, v = (x % k)/(k-1)-.5, (y % k)/(k-1)-.5
    b *= (1.06-.34*(np.abs(v)**1.6*2+np.abs(u)**2*1.2))[..., None]; b += r.normal(0, 4, (h*k, w*k))[..., None]; return Image.fromarray(np.clip(b, 0, 255).astype('uint8'))
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))+'/out/'; os.makedirs(here, exist_ok=True)
    weave(carpet(), 3).save(here+'carpet_full.png'); weave(carpet(), 3).resize((1290, 723), Image.LANCZOS).save(here+'carpet.jpg', quality=80, optimize=True); print(os.path.getsize(here+'carpet.jpg')//1024, 'KB')
