"""Узоры картины «бунт учеников медресе»: кобальтовый изразец с лозой, полосатая алача, сукно абы с каймой, страницы книги с чертежом (письма на них нет). python3 tex_telebe.py -> telebe/*.png"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; s_ = open(H + 'tex_mugam.py').read(); exec(s_[:s_.index('Z = (214')]); O = H + 'telebe/'; os.makedirs(O, exist_ok=True); q = random.Random(7)
Z = (222, 176, 88, 255); B = (244, 236, 212, 255)
reshetka('izrazec', (22, 52, 128, 255), (38, 156, 156, 255), (14, 34, 92, 255), (240, 226, 190, 255), (206, 70, 48, 255), Z, (40, 150, 138, 255), B, (226, 168, 66, 255))
def alaca(n, bg, P):   # алача: ровные тонкие полосы, по краям полос стежок
    K = Kist(bg)
    for x0 in (0, .5):
        for a, w, c in P: K.line([(x0 + a, -.05), (x0 + a, 1.05)], w, c)
        [K.poly([(x0 + .25, y - .020), (x0 + .262, y), (x0 + .25, y + .020), (x0 + .238, y)], B) for y in np.arange(.03125, 1, .0625)]
    K.save(n)
alaca('alaca_g', (30, 78, 132, 255), ((.25, .060, (132, 30, 40, 255)), (.205, .010, Z), (.295, .010, Z), (.05, .016, (226, 206, 160, 255)), (.45, .016, (226, 206, 160, 255)), (0, .040, (20, 52, 98, 255))))
alaca('alaca_q', (176, 66, 34, 255), ((.25, .050, (30, 96, 92, 255)), (.210, .012, (240, 214, 150, 255)), (.290, .012, (240, 214, 150, 255)), (.08, .020, (116, 28, 30, 255)), (.42, .020, (116, 28, 30, 255)), (0, .014, Z)))
kusty('parcha_y', (86, 108, 52, 255), (206, 176, 96, 255), (44, 60, 30, 255), ((238, 222, 184, 255), (190, 74, 44, 255)), (222, 178, 88, 255))
polosy('parcha_s', (222, 206, 164, 255), (206, 184, 134, 255), Z, (120, 84, 40, 255), ((60, 128, 110, 255), (178, 70, 50, 255), (226, 176, 82, 255)), (88, 122, 82, 255))
# аба: u по ширине полотнища, v от ворота вниз; по двум краям и подолу золотая кайма, у ворота клин шитья
def aba(n, bg, bg2, niti, kr):
    W, Hh = 1500, 1000; im = Image.new('RGB', (W, Hh), bg); g = ImageDraw.Draw(im); r = random.Random(3)
    for x in range(0, W, 50): g.rectangle((x, 0, x + 9, Hh), fill=bg2)
    for e in (0, 1):
        X = lambda a: a if e == 0 else W - 1 - a; R = lambda a, b, c: g.rectangle((min(X(a), X(b)), 0, max(X(a), X(b)), Hh), fill=c)
        R(0, 62, kr); R(0, 7, niti); R(54, 62, niti)
        for y in range(0, Hh, 40): cx = X(30); g.polygon([(cx - 18, y + 20), (cx, y + 3), (cx + 18, y + 20), (cx, y + 37)], fill=niti); g.polygon([(cx - 8, y + 20), (cx, y + 12), (cx + 8, y + 20), (cx, y + 28)], fill=kr)
    g.rectangle((0, Hh - 46, W, Hh), fill=kr); g.rectangle((0, Hh - 46, W, Hh - 41), fill=niti); [g.polygon([(x, Hh - 23), (x + 15, Hh - 38), (x + 30, Hh - 23), (x + 15, Hh - 8)], fill=niti) for x in range(0, W, 40)]
    for x in range(W // 2 - 260, W // 2 + 261, 40): h = 190 * (1 - abs(x - W / 2) / 300); g.line((x, 0, x, h), fill=niti, width=5); g.ellipse((x - 9, h - 6, x + 9, h + 12), fill=niti)
    a = np.asarray(im).astype(float); a *= 1 + .05 * np.random.RandomState(1).normal(0, 1, (Hh, W, 1)); Image.fromarray(a.clip(0, 255).astype('uint8')).save(O + n + '.png')
aba('aba_m', (92, 46, 34), (78, 38, 30), (226, 178, 86), (58, 24, 26)); aba('aba_g', (204, 178, 128), (128, 78, 46), (150, 92, 40), (92, 40, 30))
# разворот: рамки, волнистые строчки вместо письма, слева круг неба, справа звезда
W, Hh = 1400, 1000; im = Image.new('RGB', (W, Hh), (242, 228, 192)); g = ImageDraw.Draw(im); r = random.Random(5)
for e in (0, 1):
    x0 = e * 700; [g.rectangle((x0 + 60 - k, 70 - k, x0 + 640 + k, 930 + k), outline=c, width=w) for k, c, w in ((0, (30, 74, 132), 8), (14, (206, 156, 62), 9))]; cx, cy = x0 + 350, 330
    for R in (210, 165, 110) if e == 0 else (210,): g.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(150, 34, 34), width=7)
    if e == 0: [g.line((cx, cy, cx + 210 * math.cos(a), cy + 210 * math.sin(a)), fill=(40, 60, 90), width=4) for a in np.arange(0, 6.28, math.pi / 6)]; g.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), fill=(222, 168, 60))
    else: [g.polygon([(cx + 205 * math.cos(a + o), cy + 205 * math.sin(a + o)) for a in np.arange(0, 6.28, math.pi / 2)], outline=c, width=9) for o, c in ((0, (30, 74, 132)), (math.pi / 4, (30, 120, 110)))]; g.ellipse((cx - 60, cy - 60, cx + 60, cy + 60), fill=(190, 60, 44))
    for j in range(7):
        y = 600 + j * 46; x = x0 + 100
        while x < x0 + 590: l = r.randint(36, 100); g.line([(x + t, y + 6 * math.sin(t / 9 + j)) for t in range(0, l, 3)], fill=(60, 40, 28), width=7); x += l + 22
im.save(O + 'kniga.png')
S_ = Image.new('RGB', (1650, 820)); [S_.paste(Image.open(O + f + '.png').convert('RGB').resize((400, 400)), (i % 4 * 410, i // 4 * 410)) for i, f in enumerate(('izrazec', 'alaca_g', 'alaca_q', 'parcha_y', 'parcha_s', 'aba_m', 'aba_g', 'kniga'))]; S_.save('/private/tmp/claude-501/s/753347359221/scratchpad/uz.jpg')
