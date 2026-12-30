"""Росписи, шебеке, ковёр и рамка для зала бакинского хана: рисованный орнамент, людей здесь нет.  Запуск: tex_baku.py"""
import math, os, random
import resvg_py
HERE = os.path.dirname(os.path.abspath(__file__)); D = HERE + '/baku'; os.makedirs(D, exist_ok=True)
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
