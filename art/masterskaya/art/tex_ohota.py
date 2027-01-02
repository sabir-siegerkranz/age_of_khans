"""Узоры большой охоты: парча бека, кафтан псаря, чепрак, кожа колчана и чехла. python3 tex_ohota.py -> ohota/*.png"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; s_ = open(H + 'tex_mugam.py').read(); exec(s_[:s_.index('Z = (214')]); O = H + 'ohota/'; os.makedirs(O, exist_ok=True)
reshetka('parcha_r', (146, 22, 34, 255), (222, 168, 74, 255), (92, 10, 24, 255), (236, 196, 110, 255), (178, 40, 44, 255), (226, 176, 82, 255), (40, 104, 96, 255), (240, 222, 178, 255), (34, 92, 108, 255))
kusty('parcha_s', (30, 78, 128, 255), (226, 196, 128, 255), (16, 40, 78, 255), ((240, 226, 190, 255), (214, 88, 48, 255)), (228, 178, 84, 255))
def polosa_(K, x0, y0, x1, y1, n, c, c2, c3, kont, zol):   # кайма: ряд розеток и листьев вдоль полосы
    for i in range(n):
        f = (i + .5) / n; x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f; a = math.atan2(y1 - y0, x1 - x0); d = math.hypot(x1 - x0, y1 - y0) / n; cvetok(K, x, y, d * .36, c if i % 2 else c2, c3, zol, kont, 8, a)
        u, v = x + math.cos(a) * d / 2, y + math.sin(a) * d / 2
        for s in (1, -1): K.poly(lep(u, v, a + s * 1.57, d * .30, d * .09), zol)
class List(Kist):   # лист без повтора через край
    def poly(s, P, c): s.d.polygon([(x * S, y * S) for x, y in P], fill=c)
def ramka(K, m, c): K.poly([(m, m), (1 - m, m), (1 - m, 1 - m), (m, 1 - m)], c)
K = List((150, 24, 32, 255)); Z = (224, 172, 76, 255); KR = (240, 224, 184, 255); SI = (22, 44, 92, 255); BI = (24, 112, 114, 255); KO = (74, 12, 24, 255)
ramka(K, .012, Z); ramka(K, .022, (150, 24, 32, 255)); ramka(K, .118, Z); ramka(K, .128, KR); ramka(K, .165, KO); ramka(K, .172, SI)
for a in ((.07, .07, .93, .07), (.07, .93, .93, .93), (.07, .07, .07, .93), (.93, .07, .93, .93)): polosa_(K, *a, 11, KR, BI, Z, KO, Z)
for i in range(44):
    f = .128 + .744 * (i + .5) / 44
    for x, y in ((f, .1465), (f, .8535), (.1465, f), (.8535, f)): K.poly([(x - .0075, y), (x, y - .012), (x + .0075, y), (x, y + .012)], (150, 24, 32, 255) if i % 2 else BI)
# поле: по кобальту золотые лозы, на боках большие медальоны с сайгаком
for cx, cy in ((.34, .30), (.66, .30), (.34, .70), (.66, .70), (.5, .5), (.22, .5), (.78, .5)):
    for s in (1, -1):
        for t in (1, -1): K.line([(cx + s * .13 * math.sin(u * 2.6), cy + t * (.015 + .125 * u)) for u in np.linspace(0, 1, 30)], .0045, Z); [K.poly(lep(cx + s * .13 * math.sin(u * 2.6), cy + t * (.015 + .125 * u), (0 if s > 0 else math.pi) + .5 * t, .030, .0075), BI) for u in (.25, .45, .65, .85)]
def medal(cx, cy, r):
    for k, c in ((1.10, Z), (1.03, (150, 24, 32, 255)), (.90, Z), (.86, KR)): K.poly([(cx + k * r * (1 + .07 * math.cos(8 * t)) * math.cos(t), cy + k * r * .82 * (1 + .07 * math.cos(8 * t)) * math.sin(t)) for t in np.linspace(0, 6.283, 160)], c)
    for i in range(16): t = i * math.pi / 8; cvetok(K, cx + r * .965 * math.cos(t), cy + r * .80 * math.sin(t), r * .07, KR, Z, Z, KO, 6)
    cvetok(K, cx, cy, r * .62, (150, 24, 32, 255), BI, Z, KO, 12); cvetok(K, cx, cy, r * .32, SI, Z, KR, KO, 8)
medal(.5, .27, .105); medal(.5, .73, .105)
for x, y in ((.25, .25), (.75, .25), (.25, .75), (.75, .75), (.30, .5), (.70, .5), (.5, .5)): cvetok(K, x, y, .040, (196, 48, 44, 255), KR, Z, Z, 8)
K.save('chepr')
# тиснёная кожа колчана: красная, золотые лозы между рамками
K = List((112, 30, 20, 255)); [ramka(K, m, c) for m, c in ((.03, Z), (.045, (112, 30, 20, 255)), (.10, Z), (.11, (82, 20, 16, 255)))]
for s in (1, -1): K.line([(.5 + s * .24 * math.sin(u * 6.283 * 1.5), .13 + .74 * u) for u in np.linspace(0, 1, 120)], .012, Z); [K.poly(lep(.5 + s * .24 * math.sin(u * 9.42), .13 + .74 * u, 1.57 * (1 + math.cos(u * 30)), .085, .022), Z) for u in np.linspace(.05, .95, 15)]
[cvetok(K, .5, y, .085, Z, (160, 40, 30, 255), KR, Z, 8) for y in (.13, .375, .625, .87)]; K.save('kolchan')
