"""ART-49. Резьба по камню и расписной потолок галереи Баку.  python3 tex_more2.py -> more/rezba.png, more/potolok.png"""
import math, os
from PIL import Image, ImageDraw, ImageFilter
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'more/')
def zvezda(X, Y, R, r, n=8, f=0): return [(X + (R if k % 2 == 0 else r) * math.cos(f + k * math.pi / n), Y + (R if k % 2 == 0 else r) * math.sin(f + k * math.pi / n)) for k in range(2 * n)]
def rezba(N=1024):   # звёзды о восьми лучах, меж ними кресты и бутоны: выпуклое белым, фон чёрным; плитка без шва
    m = Image.new('L', (N, N), 20); d = ImageDraw.Draw(m); h = N // 2
    C = [(x, y) for x in (0, h, N) for y in (0, h, N)]
    for x, y in C:
        d.line(zvezda(x, y, h * .50, h * .36) + zvezda(x, y, h * .50, h * .36)[:2], fill=235, width=26, joint='curve'); d.line(zvezda(x, y, h * .30, h * .15) + zvezda(x, y, h * .30, h * .15)[:2], fill=190, width=16, joint='curve'); d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=230)
        for k in range(8): a = k * math.pi / 4 + math.pi / 8; u, v = x + h * .25 * math.cos(a), y + h * .25 * math.sin(a); d.ellipse((u - 15, v - 15, u + 15, v + 15), fill=200)
    for x in (h // 2, h * 3 // 2):
        for y in (h // 2, h * 3 // 2):
            d.line(zvezda(x, y, h * .30, h * .13, 4, math.pi / 4) + zvezda(x, y, h * .30, h * .13, 4, math.pi / 4)[:2], fill=220, width=20, joint='curve'); d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=230)
            for k in range(4): a = k * math.pi / 2; u, v = x + h * .22 * math.cos(a), y + h * .22 * math.sin(a); d.polygon([(u + 44 * math.cos(a), v + 44 * math.sin(a)), (u - 22 * math.sin(a), v + 22 * math.cos(a)), (u - 30 * math.cos(a), v - 30 * math.sin(a)), (u + 22 * math.sin(a), v - 22 * math.cos(a))], fill=210)
    m.filter(ImageFilter.GaussianBlur(3)).convert('RGB').save(O + 'rezba.png')
def potolok(S=2, N=900):   # светлые доски в клетку: бирюза, белила, золото, гвоздика
    N *= S; m = Image.new('RGB', (N, N), (224, 210, 176)); d = ImageDraw.Draw(m); k3 = N // 3; AU, TQ, NV, RD, IV = (206, 154, 62), (46, 122, 128), (30, 62, 108), (172, 58, 42), (236, 226, 200)
    for i in range(3):
        for j in range(3):
            x, y = i * k3, j * k3; c = (TQ, NV)[(i + j) % 2]; g = 22 * S; d.rectangle((x + g, y + g, x + k3 - g, y + k3 - g), fill=c, outline=AU, width=7 * S); X, Y = x + k3 / 2, y + k3 / 2; r = k3 * .36
            d.polygon(zvezda(X, Y, r, r * .74), fill=IV); d.polygon(zvezda(X, Y, r * .84, r * .62), fill=(RD, AU)[(i + j) % 2])
            for k in range(8): a = k * math.pi / 4; u, v = X + r * .36 * math.cos(a), Y + r * .36 * math.sin(a); q = r * .15; d.ellipse((u - q, v - q, u + q, v + q), fill=IV)
            d.ellipse((X - r * .2, Y - r * .2, X + r * .2, Y + r * .2), fill=c, outline=AU, width=4 * S)
            for a in (1, 3, 5, 7): u, v = X + k3 * .47 * math.cos(a * math.pi / 4) * 1.18, Y + k3 * .47 * math.sin(a * math.pi / 4) * 1.18; q = 13 * S; u = min(max(u, x + g + 22 * S), x + k3 - g - 22 * S); v = min(max(v, y + g + 22 * S), y + k3 - g - 22 * S); d.polygon([(u - q, v), (u, v - q), (u + q, v), (u, v + q)], fill=AU)
    for i in range(0, 12): d.line((0, i * N // 12, N, i * N // 12), fill=(150, 124, 84), width=S)
    m.resize((N // S, N // S), Image.LANCZOS).save(O + 'potolok.png')
rezba(); potolok()
