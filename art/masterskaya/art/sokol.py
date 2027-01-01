"""Охотничий сокол в клобучке на тумбе: чистые точки и цвета, без Blender, чтобы форму смотреть сразу. python sokol.py вых.png [поворот] — рисунок для проверки; в сцене: chasti() -> [(имя, V, F, C)]. Клюв к +x, лапы на z = 0, рост около .72."""
import math, sys, numpy as np
def setk(P, C, cyc=True): a, b = P.shape[:2]; i = np.arange(a * b).reshape(a, b); j = np.roll(i, -1, 1) if cyc else i[:, 1:]; k = i if cyc else i[:, :-1]; return P.reshape(-1, 3), np.stack([k[:-1], j[:-1], j[1:], k[1:]], -1).reshape(-1, 4), np.broadcast_to(C, P.shape).reshape(-1, 3).astype(float)
def spl(t, K): K = np.array(K, float); from_ = K[:, 0]; from scipy.interpolate import PchipInterpolator; return PchipInterpolator(from_, K[:, 1:])(t)
TELO = [(0, -.085, .100, .018, .020), (.10, -.070, .150, .050, .050), (.25, -.040, .225, .088, .078), (.45, .000, .345, .112, .104), (.62, .022, .455, .104, .110), (.75, .030, .535, .084, .090), (.84, .044, .575, .066, .066), (.90, .056, .612, .066, .058), (.95, .058, .648, .060, .054), (.985, .056, .672, .034, .032), (1, .055, .678, .002, .002)]   # t, x, z, радиус вперёд, радиус вбок
def telo():
    t = np.linspace(0, 1, 90); K = spl(t, TELO); a = np.linspace(0, 2 * math.pi, 72, endpoint=False); ca, sa = np.cos(a), np.sin(a); P = np.stack([K[:, None, 0] + K[:, None, 2] * ca, K[:, None, 3] * sa, K[:, None, 1] + K[:, None, 2] * ca * -.25], -1)
    C = np.empty(P.shape); w = np.clip((ca + .25) / .5, 0, 1)[None, :, None]; C[:] = np.array((236, 224, 200)) * w + np.array((112, 86, 64)) * (1 - w)   # грудь светлая, спина бурая
    r = np.random.RandomState(4)
    for k in range(13):   # тёмные капли на груди рядами, книзу крупнее
        for m in range(-4, 5):
            t0 = .20 + .042 * k; a0 = (m + .5 * (k % 2)) * .27 + r.normal(0, .03); g = np.exp(-(((t[:, None] - t0) / .017) ** 2 + ((((a + math.pi) % (2 * math.pi)) - math.pi - a0)[None] / .040) ** 2) ** 1.3)[..., None]; C = C * (1 - .85 * g) + np.array((84, 58, 42)) * .85 * g
    return setk(P, C)
def pero(a, b, n, w, c, kraj, pol=0, izg=.0, k=9):   # перо: от a к b, n — куда смотрит лицо, w — полуширина; светлый край, pol — поперечные полосы
    a, b, n = (np.array(q, float) for q in (a, b, n)); d = b - a; L = np.linalg.norm(d); d /= L; s = np.cross(n, d); s /= np.linalg.norm(s); V = []; C = []
    for i in range(k + 1):
        t = i / k; W = w * (min(1, .45 + 2.2 * t) * (1 - min(1, max(0, (t - .72) / .28)) ** 2.2) ** .5 + .02)
        for e in (-1, -.72, 0, .72, 1):
            V.append(a + d * L * t + s * W * e + n * (.10 * w * (1 - e * e) + izg * t * t)); q = np.array(c, float) * (1.12 if abs(e) < .5 else 1); q = q * .62 if e == 0 else q
            if pol and math.sin(t * pol * 6.28) > .35 and abs(e) < 1: q = np.array((204, 176, 138), float)
            C.append(np.array(kraj) if abs(e) == 1 or t > .93 else q)
    f = [(5 * i + j, 5 * i + j + 1, 5 * i + 6 + j, 5 * i + 5 + j) for i in range(k) for j in range(4)]; return np.array(V), np.array(f), np.array(C)
ZT = spl(np.linspace(0, 1, 120), TELO)[:, [0, 2, 1, 3]]
def krylo(s):   # сложенное крыло: маховые к хвосту, поверх три ряда кроющих; s — сторона
    O = []; r = np.random.RandomState(7); bur, kr = (98, 72, 52), (196, 164, 126)
    def S(u, v):   # крыло лежит по телу: u вниз от плеча, v от переднего края к спине
        z = .515 - .535 * u + .035 * math.sin(math.pi * min(1, v * .9 + .1)) * (1 - u) ** 2; f0 = math.radians(48 + 84 * min(1, max(0, u) * 1.15) ** 1.2); f1 = math.radians(158 + 10 * u); f = f0 + (f1 - f0) * v
        if z > .17: cx, rx, ry = (float(np.interp(z, ZT[:, 2], ZT[:, i])) for i in (0, 1, 3))
        else: k = .17 - z; cx, rx, ry = (float(np.interp(.17, ZT[:, 2], ZT[:, i])) for i in (0, 1, 3)); cx -= .42 * k; rx *= 1 - .8 * k; ry *= 1 - 1.1 * k
        g = .010 + .012 * math.sin(math.pi * min(1, u + .12)); return np.array((cx + (rx + g) * math.cos(f), s * (ry + g) * math.sin(f), z))
    def N(u, v): e = .02; n = np.cross(S(u + e, v) - S(u, v), S(u, v + e) - S(u, v)); n /= np.linalg.norm(n); return n * (1 if n[1] * s > 0 else -1)
    for i in range(10): v = 1 - i / 9; n = N(.45, v); O.append(pero(S(.34, v) + n * (.002 + .0012 * i), S(.78 + .022 * i, v) + n * (.001 + .0012 * i), n, .021, (76, 56, 44), (150, 122, 94), 0, 0, 14))   # маховые
    for ryad, (u0, L, w, m) in enumerate(((.34, .17, .020, 9), (.24, .14, .019, 9), (.15, .12, .018, 8), (.07, .11, .017, 8), (.0, .10, .016, 7))):
        for i in range(m): v = (i + .5 * (ryad % 2)) / (m - .5); n = N(u0 + .05, min(v, 1)); c = np.array(bur) * r.uniform(.86, 1.16); O.append(pero(S(u0 + r.uniform(-.01, .01), v) + n * (.018 + .003 * ryad), S(u0 + L * 1.25, v * .97) + n * (.011 + .002 * ryad), n, w, c, kr))
    return O
def sphera(c, r, col, n=20, m=14): a = np.linspace(0, 2 * math.pi, n, endpoint=False); f = np.linspace(.01, math.pi - .01, m)[:, None]; P = np.stack([c[0] + r[0] * np.sin(f) * np.cos(a), c[1] + r[1] * np.sin(f) * np.sin(a), c[2] + r[2] * np.cos(f) * np.ones(n)], -1); return setk(P, col)
def truba(P, R, col, n=10):
    P = np.array(P, float); R = np.broadcast_to(R, len(P)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; u = np.cross(T, (.13, .97, .21)); u /= np.linalg.norm(u, axis=1)[:, None]; w = np.cross(T, u); a = np.linspace(0, 2 * math.pi, n, endpoint=False); return setk(P[:, None] + R[:, None, None] * (u[:, None] * np.cos(a)[None, :, None] + w[:, None] * np.sin(a)[None, :, None]), col)
def chasti():
    O = [('pero', *telo())]; O += [('pero', *q) for s in (-1, 1) for q in krylo(s)]
    for i in range(9): e = (i - 4) / 4; O.append(('pero', *pero((-.080, .030 * e, .150 - .004 * abs(e)), (-.195 - .006 * (1 - abs(e)), .046 * e, -.150 + .012 * abs(e)), (-.9, .25 * e, .42), .017, (104, 78, 58), (206, 184, 150), 5, 0, 24)))   # хвост в поперечных полосах
    for s in (-1, 1):   # штаны, цевка, пальцы с когтями, путцы и бубенец
        O.append(('pero', *sphera((-.010, s * .044, .140), (.052, .042, .092), (228, 212, 184)))); O.append(('lapa', *truba([(-.005, s * .046, .10), (.0, s * .046, .05), (.004, s * .046, .022)], .0115, (214, 168, 62))))
        for a, L in ((-.45, .074), (0, .084), (.45, .074), (math.pi, .050)):
            d = np.array((math.cos(a), math.sin(a) + s * .12 * (a != math.pi), 0)); p = np.array((.004, s * .046, 0)); O.append(('lapa', *truba([p + d * L * t + np.array((0, 0, .020 - .008 * t + .006 * math.sin(math.pi * t))) for t in np.linspace(0, 1, 7)], np.linspace(.0105, .0070, 7), (214, 168, 62)))); O.append(('kogot', *truba([p + d * (L + g) + np.array((0, 0, h)) for g, h in ((-.004, .013), (.012, .016), (.022, .010), (.025, .001))], (.0055, .0045, .003, .0008), (34, 26, 24), 8)))
        O.append(('kozha', *truba([(.016 * math.cos(t) - .002, s * .046 + .016 * math.sin(t), .050) for t in np.linspace(0, 6.3, 20)], .0050, (128, 74, 42)))); O.append(('kozha', *truba([(-.016, s * .046, .050), (-.040, s * .060, .020), (-.050, s * .075, -.040), (-.042, s * .080, -.120)], .0042, (128, 74, 42)))); O.append(('zoloto', *sphera((.018, s * .060, .060), (.0105,) * 3, (220, 176, 84))))
    # клобучок: кожа по голове, шов, золотая кайма, хохолок; клюв открыт
    t = np.linspace(.872, .9995, 30); K = spl(t, TELO); a = np.linspace(0, 2 * math.pi, 48, endpoint=False); ca, sa = np.cos(a), np.sin(a); g = .008; P = np.stack([K[:, None, 0] + (K[:, None, 2] + g) * ca, (K[:, None, 3] + g) * sa, K[:, None, 1] + g * np.linspace(0, 1, 30)[:, None] - .012 * np.maximum(0, -ca)[None] * np.linspace(1, 0, 30)[:, None]], -1); C = np.empty(P.shape); C[:] = (150, 30, 30); C[:, np.abs(np.abs(((a + math.pi) % (2 * math.pi)) - math.pi) - 1.05) < .07] = (222, 178, 88); O.append(('kozha', *setk(P, C))); O.append(('zoloto', *truba(np.vstack([P[0], P[:1, 0]]), .0045, (222, 178, 88), 8)))
    for s in (-1, 1): O.append(('kozha', *sphera((.088, s * .046, .625), (.022, .014, .020), (40, 92, 66))))   # выпуклые наглазники
    top = np.array((.055, 0, .692)); O.append(('zoloto', *sphera(top, (.010, .010, .012), (222, 178, 88))))
    for i in range(11): b = i * 2.4; f = .15 + .05 * i; O.append(('pero', *pero(top, top + np.array((.05 * f * math.cos(b) * 1.3 - .012, .05 * f * math.sin(b) * 1.3, .075 - .004 * i)), (math.cos(b), math.sin(b), .2), .006, ((232, 222, 200), (40, 92, 66), (150, 30, 30))[i % 3], (236, 228, 208))))
    O.append(('kogot', *truba([(.108, 0, .610), (.130, 0, .614), (.146, 0, .604), (.150, 0, .586), (.145, 0, .576)], (.020, .0165, .0110, .0055, .001), (78, 84, 94), 14))); O.append(('kogot', *truba([(.108, 0, .596), (.126, 0, .594), (.138, 0, .588)], (.014, .010, .003), (96, 98, 104), 12))); O.append(('lapa', *truba([(.106, 0, .614), (.118, 0, .617)], (.0225, .0195), (222, 184, 80), 14)))
    return O
if __name__ == '__main__':   # рисунок: грани по глубине, один свет
    from PIL import Image, ImageDraw
    a = float(sys.argv[2]) if len(sys.argv) > 2 else -.5; c, s = math.cos(a), math.sin(a); R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]); im = Image.new('RGB', (900, 1100), (150, 156, 166)); d = ImageDraw.Draw(im); T = []; Lt = np.array((-.45, -.65, .6)); Lt /= np.linalg.norm(Lt)
    for _, V, F, C in chasti():
        V = V @ R.T; Q = V[F]; n = np.cross(Q[:, 2] - Q[:, 0], Q[:, 3] - Q[:, 1]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12; n *= np.where(n[:, 1:2] > 0, -1, 1); k = .42 + .68 * np.maximum(0, n @ Lt); T += list(zip(Q[:, :, 1].mean(1), Q, C[F].mean(1) * k[:, None]))
    for _, q, col in sorted(T, key=lambda t: -t[0]): d.polygon([(450 + 1150 * p[0], 880 - 1150 * p[2]) for p in q], fill=tuple(int(min(255, v)) for v in col))
    im.save(sys.argv[1])
