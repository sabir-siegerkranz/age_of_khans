"""Росписи, шебеке, ковёр и рамка для зала бакинского хана: рисованный орнамент, людей здесь нет.  python3 tex.py -> ../../ws/bak/*.png"""
import math, os, random
import resvg_py
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.environ.get('KHAN_WS', os.path.join(HERE, '..', '..', 'ws')) + '/bak'; os.makedirs(D, exist_ok=True)
INK, GO, GO2, RED, LAP, TUR, GRN, IVO = '#2a1a10', '#d8ab4b', '#8f6420', '#a5302a', '#1f3f7a', '#1f7f94', '#2f6a48', '#f3e6c6'
f = lambda x: ('%.1f' % x).rstrip('0').rstrip('.')
P = lambda d, c='none', st='none', w=2, o='': f'<path d="{d}" fill="{c}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {o}/>'
C = lambda x, y, r, c, st='none', w=1.5: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" stroke="{st}" stroke-width="{w}"/>'
G = lambda s, x=0, y=0, k=1, r=0, fl=1: f'<g transform="translate({f(x)} {f(y)}) rotate({f(r)}) scale({k*fl} {k})">{s}</g>'
def save(name, w, h, body, px=1):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*px:.0f}" height="{h*px:.0f}">{body}</svg>'; open(f'{D}/{name}.svg', 'w').write(s); open(f'{D}/{name}.png', 'wb').write(bytes(resvg_py.svg_to_bytes(svg_string=s))); print(name, w*px, h*px)
def poly(n, r, r2=None, a0=0): return 'M'+'L'.join(f'{f((r if i%2==0 or not r2 else r2)*math.cos(a0+i*2*math.pi/n))},{f((r if i%2==0 or not r2 else r2)*math.sin(a0+i*2*math.pi/n))}' for i in range(n))+'Z'
# ---- цветы и листья
def rose(r, c, c2, ce=GO): return ''.join(G(C(0, -r*.58, r*.44, c, INK, r*.05), 0, 0, 1, a) for a in range(0, 360, 60))+''.join(G(C(0, -r*.32, r*.28, c2), 0, 0, 1, a+30) for a in range(0, 360, 60))+C(0, 0, r*.24, ce, INK, r*.05)
def iris(r, c, c2): return P(f'M0,0C{-r*.9},{-r*.2} {-r},{-r*.9} {-r*.62},{-r*1.2}C{-r*.4},{-r*.9} {-r*.2},{-r*.9} 0,{-r*1.5}C{r*.2},{-r*.9} {r*.4},{-r*.9} {r*.62},{-r*1.2}C{r},{-r*.9} {r*.9},{-r*.2} 0,0Z', c, INK, r*.06)+P(f'M0,{-r*.1}C{-r*.35},{-r*.5} {-r*.2},{-r*.9} 0,{-r*1.1}C{r*.2},{-r*.9} {r*.35},{-r*.5} 0,{-r*.1}Z', c2)
def pink(r, c, c2): return P(f'M0,0L{-r*.95},{-r*.75}L{-r*.7},{-r*.85}L{-r*.6},{-r*1.15}L{-r*.3},{-r*1.02}L0,{-r*1.3}L{r*.3},{-r*1.02}L{r*.6},{-r*1.15}L{r*.7},{-r*.85}L{r*.95},{-r*.75}Z', c, INK, r*.06)+P(f'M0,{-r*.1}L{-r*.4},{-r*.7}M0,{-r*.1}L0,{-r*.85}M0,{-r*.1}L{r*.4},{-r*.7}', 'none', c2, r*.08)+P(f'M{-r*.2},{r*.05}L0,{-r*.35}L{r*.2},{r*.05}Z', GRN, INK, r*.05)
def leaf(l, c=GRN): return P(f'M0,0C{l*.35},{-l*.38} {l*.8},{-l*.3} {l},0C{l*.7},{l*.16} {l*.3},{l*.2} 0,0Z', c, INK, l*.035)+P(f'M{l*.1},0Q{l*.5},{-l*.1} {l*.9},{-l*.02}', 'none', '#8fbf7a', l*.03)
def stem(pts, w=5): (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts; return P(f'M{x0},{y0}C{x1},{y1} {x2},{y2} {x3},{y3}', 'none', INK, w+2.500)+P(f'M{x0},{y0}C{x1},{y1} {x2},{y2} {x3},{y3}', 'none', '#4f8a58', w)
def bz(p, t): a = (1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3; return tuple(sum(k*q[i] for k, q in zip(a, p)) for i in (0, 1))
def bird(c, c2): return P('M-46,14C-40,-8 -16,-18 6,-14C12,-34 36,-36 40,-18L54,-12L40,-8C38,14 12,26 -8,20L-60,44Z', c, INK, 2.500)+P('M-34,8C-20,-6 0,-6 12,2C2,14 -16,18 -34,8Z', c2, INK, 1.800)+C(29, -20, 3, INK)+P('M-8,20l-2,16M2,20l2,16', 'none', INK, 2.500)
# ---- шебеке: восьмиконечные звёзды, дерево и стекло
def shebeke(lines='#5b341a', hi='#a5713f'):
    T = 160; s = f'<rect width="{T}" height="{T}" fill="#2f5fa8"/>'; h = T/2; g = []
    r = 46; k = r*.7654
    star = poly(16, r, r*.72, math.pi/8); 
    s += ''.join(G(P(poly(8, 34, None, math.pi/8), '#e8a92c'), x, y) for x, y in ((h, 0), (0, h), (h, T), (T, h)))
    s += ''.join(G(P(star, '#d2322a'), x, y) for x, y in ((0, 0), (T, 0), (0, T), (T, T)))+G(P(star, '#1f9a62'), h, h)
    s += ''.join(G(P(poly(8, 19, 12, 0), '#fdf3cf'), x, y) for x, y in ((0, 0), (T, 0), (0, T), (T, T), (h, h)))+''.join(G(P(poly(4, 15), c), x, y) for (x, y), c in (((h, 0), '#8a3fa0'), ((h, T), '#8a3fa0'), ((0, h), '#8a3fa0'), ((T, h), '#8a3fa0')))
    ln = ''.join(G(P(star)+P(poly(8, 19, 12, 0)), x, y) for x, y in ((0, 0), (T, 0), (0, T), (T, T), (h, h)))+''.join(G(P(poly(8, 34, None, math.pi/8))+P(poly(4, 15)), x, y) for x, y in ((h, 0), (0, h), (h, T), (T, h)))
    ln += ''.join(P(f'M{f(h+r*math.cos(a))},{f(h+r*math.sin(a))}L{f(h+h*1.414*math.cos(a))},{f(h+h*1.414*math.sin(a))}') for a in (math.pi/4, 3*math.pi/4, 5*math.pi/4, 7*math.pi/4))
    ln = ln.replace('stroke="none"', ''); ln = __import__('re').sub(r' stroke-width="[^"]*"', '', ln)
    return s+f'<g fill="none" stroke="{lines}" stroke-width="7">{ln}</g><g fill="none" stroke="{hi}" stroke-width="2">{ln}</g>', T
def tiled(name, w, h, tile, T, px, over=''): save(name, w, h, f'<defs><pattern id="t" width="{T}" height="{T}" patternUnits="userSpaceOnUse">{tile}</pattern></defs><rect width="{w}" height="{h}" fill="url(#t)"/>'+over, px)
# ---- расписная ниша: ваза с букетом и птицы под стрельчатой аркой
def panel(name, a, b, seed):
    W, H = 600, 1060; ar = lambda q: f'M{q},{H-q}V{330}C{q},{190} {150+q*.3},{170} {W/2},{56+q*1.2}C{W-150-q*.3},{170} {W-q},{190} {W-q},{330}V{H-q}Z'
    s = f'<rect width="{W}" height="{H}" fill="{a}"/>'
    for m in (1, -1):   # пазухи арки
        q = stem([(0, 0), (40, 60), (120, 40), (150, 120)], 4)+G(rose(26, IVO, RED), 34, 40)+G(rose(20, GO, RED), 100, 58)+G(leaf(40), 60, 60, 1, 100)+G(leaf(40), 24, 90, 1, 70)+G(rose(16, IVO, TUR), 26, 130)+G(leaf(34), 120, 30, 1, -10)
        s += G(q, 0 if m > 0 else W, 14, 1, 0, 1) if m > 0 else f'<g transform="translate({W} 14) scale(-1 1)">{q}</g>'
    s += P(ar(24), IVO, INK, 14)+P(ar(24), 'none', GO, 9)+P(ar(46), 'none', b, 4)
    # ваза
    s += P(f'M210,1006H390L372,980H228Z', GO, INK, 3)+P('M236,980C196,930 190,860 236,820H364C410,860 404,930 364,980Z', b, INK, 3.500)+P('M232,820L216,790H384L368,820Z', GO, INK, 3)+P('M206,890C250,908 350,908 394,890M212,930C254,946 346,946 388,930', 'none', GO, 5)+G(rose(26, IVO, RED), 300, 866)
    R = random.Random(seed); st = []
    for m in (1, -1):
        L = [[(300, 792), (300+m*20, 640), (300+m*150, 640), (300+m*176, 470)], [(300, 792), (300+m*60, 720), (300+m*150, 760), (300+m*206, 660)], [(300, 792), (300+m*6, 600), (300+m*80, 480), (300+m*66, 330)]]
        for i, p in enumerate(L):
            st.append(stem(p))
            for t in (.3, .48, .66, .82): x, y = bz(p, t); x2, y2 = bz(p, t+.02); an = math.degrees(math.atan2(y2-y, x2-x)); st.append(G(leaf(46-6*i), x, y, 1, an-50)); st.append(G(leaf(42-6*i), x, y, 1, an+50, 1))
    c = [(RED, '#e6a49a'), (LAP, '#8fb0dc'), ('#c9682c', '#f0c890'), (TUR, '#a8dce0')]; R.shuffle(c)
    st.append(stem([(300, 792), (296, 640), (304, 460), (300, 280)]))
    for t in (.25, .4, .56, .72): st += [G(leaf(44), 300, 792-512*t, 1, -150), G(leaf(44), 300, 792-512*t, 1, -30)]
    for m in (1, -1): st += [G(iris(54, *c[0]), 300+m*176, 480, 1, m*18), G(pink(50, *c[1]), 300+m*206, 672, 1, m*42), G(pink(42, *c[2]), 300+m*66, 340, 1, m*8), G(rose(38, *c[2]), 300+m*92, 600), G(rose(30, *c[3]), 300+m*120, 740)]
    st += [G(rose(60, *c[0]), 300, 250), G(rose(44, *c[3]), 300, 440), G(rose(36, *c[1]), 300, 610)]
    s += ''.join(st)+G(bird(TUR, GO), 128, 838, 1.05)+f'<g transform="translate(472 838) scale(-1.05 1.05)">{bird(TUR, GO)}</g>'
    save(name, W, H, s, 1)
# ---- фриз и цоколь
def frieze():
    T, H = 360, 150; v = stem([(0, 75), (60, -10), (120, -10), (180, 75)], 5)+stem([(180, 75), (240, 160), (300, 160), (360, 75)], 5)
    v += G(rose(38, IVO, RED), 90, 78)+G(rose(38, IVO, '#c9682c'), 270, 72)+G(iris(22, GO, RED), 180, 92)+G(iris(22, GO, RED), 0, 92)+G(iris(22, GO, RED), 360, 92)+''.join(G(leaf(34, '#4f9a6a'), x, y, 1, a) for x, y, a in ((30, 34, 20), (60, 16, 60), (130, 18, 100), (158, 42, 60), (210, 112, -20), (240, 134, -60), (310, 132, -100), (338, 108, -60)))
    tiled('frieze', T*4, H, f'<rect width="{T}" height="{H}" fill="{LAP}"/><rect width="{T}" height="12" fill="{GO}"/><rect y="{H-12}" width="{T}" height="12" fill="{GO}"/><path d="M0,14H{T}M0,{H-14}H{T}" stroke="{INK}" stroke-width="3"/>'+v, T, 1.2)
def dado():
    T, H = 420, 300; s = f'<rect width="{T}" height="{H}" fill="#7d231f"/><rect x="0" width="{T}" height="20" fill="{GO}"/><rect x="16" y="38" width="{T-32}" height="{H-60}" fill="{IVO}" stroke="{INK}" stroke-width="4"/><rect x="28" y="50" width="{T-56}" height="{H-84}" fill="{TUR}" stroke="{GO}" stroke-width="5"/>'
    s += G(P('M-130,0C-110,-50 -50,-40 0,-82C50,-40 110,-50 130,0C110,50 50,40 0,82C-50,40 -110,50 -130,0Z', IVO, GO, 6), T/2, H/2+8)+G(rose(44, RED, '#e6a49a'), T/2, H/2+8)+''.join(G(leaf(56), T/2+x, H/2+8, 1, a) for x, a in ((44, -14), (44, 14), (-44, 166), (-44, 194)))+''.join(G(rose(20, GO, RED), x, y) for x, y in ((62, 82), (T-62, 82), (62, H-66), (T-62, H-66)))
    tiled('dado', T*4, H, s, T, 1)
# ---- ковёр: ширванский, медальоны, три каймы
def carpet(name, W, H, bg, fld, m1, m2):
    s = f'<rect width="{W}" height="{H}" fill="{INK}"/>'; b = 0
    def band(q, w, c): return f'<rect x="{q+w/2}" y="{q+w/2}" width="{W-2*q-w}" height="{H-2*q-w}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    s += band(8, 26, bg)+band(34, 14, GO)+band(48, 92, IVO)+band(140, 14, GO)+band(154, 30, bg)+band(184, 8, INK)+f'<rect x="192" y="192" width="{W-384}" height="{H-384}" fill="{fld}"/>'
    def run(q, n, el, horiz, far): 
        L = (W if horiz else H)-2*q; k = max(1, round(L/n)); st = L/k; return ''.join(G(el(i), q+st*(i+.5) if horiz else (W-q if far else q), (H-q if far else q) if horiz else q+st*(i+.5)) for i in range(k))
    el = lambda i: P('M0,-36L12,-24H24V-12L36,0L24,12V24H12L0,36L-12,24H-24V12L-36,0L-24,-12V-24H-12Z', (RED, LAP, GRN, '#c9682c')[i % 4], INK, 3)+P('M0,-16L16,0L0,16L-16,0Z', IVO, INK, 2)+P('M0,-7L7,0L0,7L-7,0Z', RED)
    sm = lambda i: P('M-14,8L0,-9L14,8Z', (GO, IVO)[i % 2])
    for hz in (1, 0):
        for far in (0, 1): s += run(94, 94, el, hz, far)+run(169, 34, sm, hz, far)+run(21, 34, sm, hz, far)
    R = random.Random(4)
    for y in range(230, H-210, 54):   # мелкий сад поля
        for x in range(230+(27 if (y//54) % 2 else 0), W-210, 54): c = R.choice((GO, IVO, m1, '#c9682c', TUR)); s += G(P('M0,-12L5,-5L12,0L5,5L0,12L-5,5L-12,0L-5,-5Z', c, INK, 1.5), x, y)
    def med(k): 
        d = lambda q: 'M'+'L'.join(f'{f(x*q)},{f(y*q)}' for x, y in ((0, -230), (40, -190), (90, -190), (90, -150), (150, -110), (190, -110), (190, -60), (230, 0), (190, 60), (190, 110), (150, 110), (90, 150), (90, 190), (40, 190), (0, 230), (-40, 190), (-90, 190), (-90, 150), (-150, 110), (-190, 110), (-190, 60), (-230, 0), (-190, -60), (-190, -110), (-150, -110), (-90, -150), (-90, -190), (-40, -190)))+'Z'
        return P(d(1), INK)+P(d(.96), GO)+P(d(.92), m1)+P(d(.74), IVO, INK, 4)+P(d(.68), m2)+P(d(.44), GO, INK, 4)+P(d(.38), fld)+P(d(.18), IVO, INK, 3)+''.join(G(P('M0,-26C-22,-30 -26,-2 -8,-2C-16,-12 -6,-18 0,-12C6,-18 16,-12 8,-2C26,-2 22,-30 0,-26Z', IVO, INK, 2.5), 128*math.cos(a), 128*math.sin(a), 1, math.degrees(a)+90) for a in (i*math.pi/4 for i in range(8)))
    n = 3 if W > H*1.4 else 1
    for i in range(n): s += G(med(1), W/2+(i-(n-1)/2)*(W-560)/max(1, n-1)*.86 if n > 1 else W/2, H/2, min(1.15, (H-400)/480))
    save(name, W, H, s, 1)
if __name__ == '__main__':
    t, T = shebeke(); tiled('shebeke', T*6, T*7, t, T, 1.7); panel('panel1', LAP, RED, 1); panel('panel2', '#1f6f7f', LAP, 5); frieze(); dado(); carpet('carpet', 2400, 1500, '#7d1d1f', '#7d1d1f', LAP, GRN); carpet('takht', 1500, 900, '#1a2f5c', '#1a2f5c', RED, TUR)
