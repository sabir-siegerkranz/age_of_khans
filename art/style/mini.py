"""Миниатюра: ставка хана Карабаха, нарисованная кодом в манере тебризской книжной живописи.
python3 mini.py  ->  out/mini.svg ; растр снимает shoot.js"""
import math, random, os
R = random.Random(1748)
INK = '#3a2418'
def f(x): return ('%.1f' % x).rstrip('0').rstrip('.')
def P(d, fill='none', st=INK, w=.65, o=''): return f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="{w}" {o}/>'
def C(x, y, r, fill, st='none', w=.5, o=''): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}" stroke="{st}" stroke-width="{w}" {o}/>'
def E(x, y, a, b, fill, st='none', w=.5, o=''): return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(a)}" ry="{f(b)}" fill="{fill}" stroke="{st}" stroke-width="{w}" {o}/>'
def G(s, x=0, y=0, k=1, flip=False, rot=0): return f'<g transform="translate({f(x)} {f(y)}) rotate({rot}) scale({-k if flip else k} {k})">{s}</g>'
def smooth(pts):
    n = len(pts); d = f'M{f(pts[0][0])},{f(pts[0][1])}'
    for i in range(n):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % n], pts[(i+2) % n]
        d += f'C{f(p1[0]+(p2[0]-p0[0])/6)},{f(p1[1]+(p2[1]-p0[1])/6)} {f(p2[0]-(p3[0]-p1[0])/6)},{f(p2[1]-(p3[1]-p1[1])/6)} {f(p2[0])},{f(p2[1])}'
    return d + 'Z'
def mix(a, b, t):
    a, b = [int(a[i:i+2], 16) for i in (1, 3, 5)], [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(round(x+(y-x)*t) for x, y in zip(a, b))
DEF = []
def grad(a, b, k=[0]):
    k[0] += 1; DEF.append(f'<linearGradient id="g{k[0]}" x1="0" y1="0" x2=".25" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".95" stop-color="{b}"/></linearGradient>'); return f'url(#g{k[0]})'
def pat(id, w, h, body, tr=''): DEF.append(f'<pattern id="{id}" width="{w}" height="{h}" patternUnits="userSpaceOnUse" patternTransform="{tr}">{body}</pattern>'); return f'url(#{id})'

# ---- скалы: гроздья округлых «губчатых» камней, у каждого светлый верх и тёмный корень
ROCK = [('#e6cfd6', '#a67f9c'), ('#e9c9bd', '#bd7f6e'), ('#ead2b0', '#bf8d57'), ('#d3d0e2', '#7f7fae'), ('#c9d5dd', '#6f8fa8'), ('#dcc6da', '#8d6f9c')]
def blob(x, y, r, a, b):
    n = R.randint(7, 9); ph = R.random()*6.28; pts = []
    for i in range(n):
        t = ph+i*6.283/n; q = r*(1+R.uniform(-.2, .2)); pts.append((x+math.cos(t)*q*.86, y+math.sin(t)*q*(1.2 if math.sin(t) > 0 else 1.02)))
    s = P(smooth(pts), grad(a, b), mix(b, INK, .3), .6)
    q = [(x+(u-x)*.7-r*.05, y+(v-y)*.7-r*.07) for u, v in pts]; s += P(smooth(q), 'none', mix(a, '#ffffff', .55), .7, 'opacity=".75"')
    for i in range(3): t = R.uniform(.4, 2.6); s += f'<path d="M{f(x+math.cos(t)*r*.5)},{f(y+math.sin(t)*r*.55)}l{f(math.cos(t)*r*.3)},{f(math.sin(t)*r*.42)}" stroke="{mix(b, INK, .3)}" stroke-width=".55" opacity=".6"/>'
    return s
def rocks(ridge, base, x0, x1, step=15, seed=1, pal=None):
    """гребень ridge(x), низ base; камни кладутся рядами сверху вниз"""
    R.seed(seed); s = ''; pal = pal or ROCK; rows = []
    x = x0
    while x < x1:
        top = ridge(x); y = top; i = 0
        while y < base:
            r = R.uniform(.42, 1.25)*step*(.75+.35*i/3); rows.append((y+R.uniform(-3, 3), x+R.uniform(-.4, .4)*step, r)); y += r*1.15; i += 1
        x += step*.95
    for y, x, r in sorted(rows):
        z = (math.sin(x*.013+seed)+math.sin(x*.031+y*.05+seed*2)+2)/4; a, b = pal[int(z*len(pal)*.999+R.uniform(-.35, .35)) % len(pal)]; d = max(0, min(.35, (y-ridge(x))/260)); s += blob(x, y, r, a, mix(b, '#ffffff', .12-d*.3 if d < .4 else 0))
    return s
# ---- растения
def tuft(x, y, k=1):
    c = R.choice(['#c8392f', '#f3ede0', '#d9791f', '#7d4a9a', '#e9a9b4', '#3e63a8']); s = ''
    for a in (-34, -16, 0, 17, 35): t = math.radians(a); s += f'<path d="M0,0Q{f(math.sin(t)*3)},{f(-5)} {f(math.sin(t)*9)},{f(-math.cos(t)*9)}" stroke="#5f9150" stroke-width="1.4" fill="none" stroke-linecap="round"/>'
    for a in (-24, 0, 25):
        t = math.radians(a); u, v = math.sin(t)*11, -math.cos(t)*12.5; s += f'<path d="M0,0L{f(u)},{f(v)}" stroke="#7fae63" stroke-width=".7"/>'
        for j in range(5): q = j*1.2566; s += C(u+math.cos(q)*1.7, v+math.sin(q)*1.7, 1.25, c, mix(c, INK, .35), .25)
        s += C(u, v, .95, '#f0c74a')
    return G(s, x, y, k)
def cypress(x, y, h, w):
    d = f'M0,0C{-w*.6:.1f},-4 {-w:.1f},{-h*.2:.1f} {-w*.82:.1f},{-h*.42:.1f}C{-w*.6:.1f},{-h*.72:.1f} {-w*.2:.1f},{-h*.86:.1f} {w*.1:.1f},{-h}C{w*.2:.1f},{-h*.85:.1f} {w*.66:.1f},{-h*.7:.1f} {w*.84:.1f},{-h*.42:.1f}C{w:.1f},{-h*.2:.1f} {w*.6:.1f},-4 0,0Z'
    s = f'<path d="M-2.5,12L-2,-6L2,-6L2.500,12Z" fill="#8a5a34" stroke="{INK}" stroke-width=".7"/>' + P(d, grad('#3f7048', '#173c2c'), '#122a1e', 1)
    for i in range(int(h*w/26)):
        t = R.random()**.8*.93; hw = w*(.8*math.sin(math.pi*min(1, (1-t)*.62+.02))**.8); u = R.uniform(-1, 1)*hw*.9; v = -h*t-2
        s += f'<path d="M{f(u-2)},{f(v)}q2,-5 4,0" stroke="{R.choice(["#7fa866", "#5b8a55", "#9bbb6a"])}" stroke-width=".8" fill="none"/>'
    return G(s, x, y)
def branchy(x, y, h, leaf, seed, spread=1, lean=0):
    R.seed(seed); wood, tips = [], []
    def go(x, y, a, l, w, n):
        x2, y2 = x+math.sin(a)*l, y-math.cos(a)*l; m = R.uniform(-.22, .22)*l; cx, cy = (x+x2)/2+math.cos(a)*m, (y+y2)/2+math.sin(a)*m; wood.append((x, y, cx, cy, x2, y2, w))
        if n == 0: tips.append((x2, y2)); return
        if n < 3: tips.append((x2, y2))
        for q in ([-.55, .5] if n % 2 else [-.7, .05, .62]): go(x2, y2, a+q*spread+R.uniform(-.16, .16), l*R.uniform(.62, .8), w*.6, n-1)
    go(x, y, lean, h*.34, h*.05, 4); s = ''
    for q, c in ((1.5, INK), (0, '#9a6d43')):
        for a in wood: s += f'<path d="M{f(a[0])},{f(a[1])}Q{f(a[2])},{f(a[3])} {f(a[4])},{f(a[5])}" stroke="{c}" stroke-width="{f(max(.7, a[6])+q*.8)}" fill="none" stroke-linecap="round"/>'
    for u, v in tips: s += leaf(u, v)
    return s
def almond(u, v):
    s = ''
    for i in range(5):
        a, b = u+R.gauss(0, 6), v+R.gauss(0, 5); c = R.choice(['#fbeef0', '#f3c9d1', '#eba7b5', '#fff8f2'])
        for j in range(5): q = j*1.2566+i; s += C(a+math.cos(q)*1.6, b+math.sin(q)*1.6, 1.35, c, '#b76a7c', .22)
        s += C(a, b, .8, '#b03a4a')
    return s
def chinar(u, v):
    s = ''
    for i in range(6):
        a, b, t, k = u+R.gauss(0, 8), v+R.gauss(0, 6.500), R.uniform(0, 360), R.uniform(.75, 1.15); c = R.choice(['#5f8f3e', '#7da544', '#3f7440', '#c9b04a', '#d98a35', '#4d8348'])
        s += G(f'<path d="M0,4L-1,1L-5,2.500L-3.500,-.5L-5.500,-3.500L-2,-3L0,-7L2,-3L5.500,-3.500L3.500,-.5L5,2.500L1,1Z" fill="{c}" stroke="{mix(c, INK, .5)}" stroke-width=".4"/>', a, b, k, rot=round(t))
    return s
# ---- ткани
def cloth(id, base, m, k=13, kind='bud'):
    if kind == 'plain': return pat('c'+id, 10, 10, f'<rect width="10" height="10" fill="{base}"/>')
    b = '<path d="M0,-2.300C1.700,-1.300 1.700,.9 0,1.700C-1.700,.9 -1.700,-1.300 0,-2.300Z"/><path d="M0,1.500v1.800M-1.300,2.900Q0,2.600 0,1.700Q0,2.600 1.300,2.900" stroke="%s" stroke-width=".45" fill="none"/>' % m if kind == 'bud' else ''.join(f'<circle cx="{math.cos(q*1.2566)*1.1:.2f}" cy="{math.sin(q*1.2566)*1.1:.2f}" r=".72"/>' for q in range(5))
    return pat('c'+id, k, k, f'<rect width="{k}" height="{k}" fill="{base}"/><g fill="{m}"><g transform="translate({k*.25} {k*.27})">{b}</g><g transform="translate({k*.75} {k*.77})">{b}</g></g>', 'scale(.78)')
def setup():
    pat('wool', 3, 3, '<rect width="3" height="3" fill="#211b19"/><path d="M0,1.500q.75,-1.600 1.500,0t1.500,0" stroke="#5b4a42" stroke-width=".55" fill="none"/>')
    pat('woolg', 3, 3, '<rect width="3" height="3" fill="#c9c2b6"/><path d="M0,1.500q.75,-1.600 1.500,0t1.500,0" stroke="#7d7468" stroke-width=".5" fill="none"/>')
    pat('stripe', 26, 200, '<rect width="26" height="200" fill="#a5302a"/><rect x="9" width="8" height="200" fill="#f0dfb4"/><rect x="10.500" width="5" height="200" fill="#2d4d7c"/><path d="M13,0v200" stroke="#d9a93e" stroke-width="1.200"/><path d="M0,0v200M26,0v200" stroke="#d9a93e" stroke-width="1"/>')
    pat('rug', 16, 16,  '<rect width="16" height="16" fill="#8d1f22"/><path d="M8,1L15,8L8,15L1,8Z" fill="#20345c" stroke="#e0b65a" stroke-width=".8"/><path d="M8,5L11,8L8,11L5,8Z" fill="#e8d6a6"/><path d="M8,6.500L9.500,8L8,9.500L6.500,8Z" fill="#b5332c"/><circle cx="0" cy="0" r="1.500" fill="#e0b65a"/><circle cx="16" cy="0" r="1.500" fill="#e0b65a"/><circle cx="0" cy="16" r="1.500" fill="#e0b65a"/><circle cx="16" cy="16" r="1.500" fill="#e0b65a"/>', 'scale(.72 .44)')
    pat('gold', 40, 40, '<rect width="40" height="40" fill="#dcb55c"/><path d="M3,9l2,1M17,4l1.500,-.6M28,13l2,.4M9,24l1,1.500M22,29l2,-.4M35,33l1.500,.8M33,3l1,.6M13,36l2,0" stroke="#f3dc96" stroke-width="1.100"/><path d="M8,16l1.500,.3M25,21l1,.8M37,22l1,-.6M4,33l1,.6M29,37l1,.2" stroke="#b98c37" stroke-width=".9"/>')
# ---- люди. Ноль внизу посередине; смотрит вправо
def hat(kind):
    if kind == 'pap': return P('M-8.500,-83C-10,-92 -9.500,-101 -8,-104C-3,-106.500 6,-106.500 10,-104C11,-99 10.500,-90 10,-83C4,-81 -4,-81 -8.500,-83Z', 'url(#wool)', '#120d0b', .8)
    if kind == 'papk': return hat('pap')+P('M4,-101l1.500,-14q3,6 2,14z', '#f6f0e2', INK, .5)+C(5.500, -97, 1.900, '#d23a35', '#e9c258', 1)
    if kind == 'grey': return P('M-10,-82C-13,-90 -12,-98 -7,-100C-2,-103 6,-102 10,-99C13,-95 13,-87 11,-82C5,-79.500 -5,-79.500 -10,-82Z', 'url(#woolg)', '#5d5449', .8)
    if kind == 'turb': return P('M-6,-97C-4,-105 5,-105 7,-97Z', '#a22b2b')+P('M-11,-84C-14,-92 -9,-99 0,-100C9,-101 14,-93 12,-85C6,-81 -5,-80 -11,-84Z', '#f7f1e3')+f'<path d="M-11,-86C-4,-88 6,-92 10,-97M-9,-82C0,-84 9,-87 12.500,-91M-10,-93C-4,-93 2,-96 4,-100" stroke="#a99a80" stroke-width=".8" fill="none"/>'
    if kind == 'helm': return P('M-8.500,-83C-9,-96 -2,-101 1,-104C4,-101 10.500,-96 10,-83Z', grad('#eef0f0', '#7c868e'))+f'<path d="M1,-104v-8" stroke="{INK}" stroke-width="1.400"/><path d="M-8.500,-85h18.500" stroke="#d8ab45" stroke-width="2"/>'
def head(h, beard='#241712', skin='#efc9a0', long=0):
    s = P('M-4,-70L-4,-60L6,-60L6,-70Z', skin, INK, .5) + P('M-8,-85C-9,-76 -6,-68 1,-66C7,-66.500 10,-73 10,-79C10.500,-82 10,-84 10,-86Z', skin)
    if beard: s += P(f'M-8,-79C-8.500,-72 -6,-67 -3,-63C0,{-56+(-long)*-1 if False else -58+long} 5,{-59+long} 6,-65C9,-69 9.500,-72 9.500,-74.500C6,-74 4,-73.300 2.500,-74.300C0,-73.500 -3,-73.500 -5,-77Z', beard, INK, .4)
    s += P('M1.500,-74.300C4,-75.800 6,-75.500 9.800,-73.500C7,-73.300 4,-73.300 1.500,-74.300Z', beard or '#241712', 'none') + f'<path d="M4.500,-71.600q2,.8 3.600,0" stroke="#b1433a" stroke-width="1" fill="none"/>'
    s += f'<path d="M-3.500,-81.500q3,-1.900 5.200,-.2M5.200,-81.600q2.300,-1.500 4.200,.2" stroke="{INK}" stroke-width="1" fill="none"/><path d="M-2.700,-79.300q2.200,-1.300 4,.1M5.600,-79.300q1.700,-1.100 3.300,.1" stroke="{INK}" stroke-width=".7" fill="none"/><path d="M4.200,-80.500q1.500,3.600 .7,4.700q-1,.5 -1.900,.1" stroke="#9c5f3e" stroke-width=".6" fill="none"/>' + C(-.3, -78.700, .8, INK) + C(7.300, -78.700, .75, INK) + E(-8, -77.500, 1.500, 2.600, skin, INK, .5) + E(-1.500, -76, 2, 1.200, '#dd8f77', o='opacity=".45"')
    return s + hat(h)
def coat(c): return c if c.startswith('url') else c
def seated(robe, inner, sash, h='pap', beard='#241712', pose=0, fur='', long=0, skin='#efc9a0'):
    s = P('M-33,0C-41,-10 -36,-25 -20,-30L16,-31C32,-29 45,-15 41,-2C36,3 -26,3 -33,0Z', robe) + P('M6,-30C10,-20 18,-8 40,-3C34,3 12,2 6,1C0,-10 0,-20 1,-30Z', inner, INK, .6)
    s += f'<path d="M-19,-29C-26,-20 -28,-10 -22,0M-10,-30C-14,-18 -12,-8 -6,1M17,-30C24,-24 32,-16 37,-8" stroke="{INK}" stroke-width=".6" fill="none" opacity=".65"/>'+P('M-33,0C-41,-10 -36,-25 -20,-30C-26,-20 -26,-8 -12,1.500C-22,2 -30,1 -33,0Z', INK, 'none', 0, 'opacity=".2"')
    s += P('M-18,-29C-22,-44 -20,-57 -10,-63C-3,-66 6,-66 11,-63C19,-58 20,-44 16,-30Z', robe) + P('M-3,-65L3,-30L7,-30L8,-65C5,-62 0,-62 -3,-65Z', inner, INK, .6) + P('M-18.500,-33C-8,-30 8,-30 16.500,-33L16,-28C6,-25.500 -8,-25.500 -18.500,-28Z', sash, INK, .7)
    if fur: s += P('M-6,-65C-9,-50 -5,-40 1,-31L4,-31C0,-42 -2,-52 -1,-64ZM10,-65C13,-52 10,-40 8,-31L5,-31C6,-42 7,-52 6,-64Z', fur, INK, .5)
    s += head(h, beard, skin, long)
    if pose == 0: s += P('M12,-60C22,-56 26,-44 27,-33C24,-29 18,-29 16,-32C16,-40 13,-46 9,-50Z', robe)+E(23, -29, 4, 2.800, skin, INK, .5)+P('M-12,-61C-23,-56 -28,-44 -22,-35C-14,-30 -6,-27 1,-24L4,-29C-3,-34 -9,-38 -10,-42Z', robe)+E(4, -26, 4, 2.800, skin, INK, .5)
    if pose == 1: s += P('M12,-60C24,-57 32,-53 38,-58L41,-53C34,-45 22,-44 12,-48Z', robe)+P('M38,-59C41,-65 45,-64 44,-58C44,-54 41,-52 39,-53Z', skin, INK, .5)+P('M-12,-61C-23,-56 -28,-44 -22,-35C-14,-30 -6,-27 1,-24L4,-29C-3,-34 -9,-38 -10,-42Z', robe)+E(4, -26, 4, 2.800, skin, INK, .5)
    if pose == 2: s += P('M-12,-61C-23,-56 -28,-44 -20,-34C-10,-32 0,-38 9,-44L6,-49C0,-45 -6,-43 -10,-44Z', robe)+P('M12,-60C22,-54 24,-44 18,-38C14,-38 10,-42 9,-46Z', robe)+E(10, -45, 4.500, 3, skin, INK, .5)+P('M9,-51l12,-3l2,9l-12,4z', '#f7f0de', INK, .6)+'<path d="M11.500,-49l8,-2M12,-46.500l8,-2M12.500,-44l7,-2" stroke="#6b5236" stroke-width=".5"/>'
    s += '<path d="M-17,-52C-20,-46 -19,-40 -14,-37" stroke="#3a2418" stroke-width=".5" fill="none" opacity=".6"/>'
    return s
def standing(robe, inner, sash, h='pap', beard='#241712', hold='', skin='#efc9a0', boot='#3a2a22'):
    s = P('M-10,-6L-9,8L4,9L2,4L0,-6ZM6,-6L7,8L20,9L18,4L14,-6Z', boot, INK, .6) + P('M-15,-60C-18,-40 -22,-20 -20,-3C-8,1 12,1 23,-3C24,-20 18,-40 15,-60Z', robe) + P('M1,-60C2,-40 4,-20 3,-1L11,-1C11,-20 9,-40 6,-60Z', inner, INK, .6) + f'<path d="M-9,-58C-11,-40 -13,-20 -12,-3M13,-56C15,-40 18,-20 17,-3" stroke="{INK}" stroke-width=".55" fill="none" opacity=".6"/>'
    s2 = P('M-15,-58C-18,-74 -17,-86 -10,-91C-3,-94 6,-94 11,-91C17,-86 18,-74 15,-58Z', robe) + P('M-3,-93L2,-58L6,-58L8,-93C5,-90 0,-90 -3,-93Z', inner, INK, .6) + P('M-15.500,-62C-6,-59 6,-59 15.500,-62L15,-57C6,-54.500 -6,-54.500 -15.500,-57Z', sash, INK, .7) + P('M4,-58l3,13l4,-1l-2,-12z', sash, INK, .5)
    s += s2 + G(head(h, beard, skin), 0, -28)
    if hold == 'spear': s += '<path d="M24,10L24,-150" stroke="#3a2418" stroke-width="2.400"/><path d="M24,10L24,-150" stroke="#b8803f" stroke-width="1.200"/>'+P('M24,-168L27.500,-154L24,-149L20.500,-154Z', '#dfe3e6')+P('M12,-88C22,-84 28,-74 27,-66L21,-64C18,-70 14,-74 9,-77Z', robe)+E(24, -65, 3.600, 3, skin, INK, .5)
    elif hold == 'falcon': s += P('M12,-88C22,-86 32,-82 36,-86L38,-80C30,-73 20,-73 10,-77Z', robe)+P('M34,-88h10v6h-10z', '#6b4327', INK, .6)+P('M36,-88C34,-98 38,-106 43,-107C47,-107 48,-103 47,-100C49,-94 47,-88 44,-87L46,-80L42,-86Z', '#e9e2d2')+'<path d="M38,-100q4,2 3,11M41,-100q3,3 2,11" stroke="#6b5236" stroke-width=".7" fill="none"/>'+C(44.500, -104, .8, INK)+P('M47,-104l3,1l-3,1z', '#d79a2e', INK, .4)
    elif hold == 'tray': s += P('M12,-88C22,-84 27,-76 30,-70L25,-66C18,-70 14,-74 9,-77Z', robe)+E(32, -70, 11, 2.600, '#d9ab45', INK, .7)+P('M28,-72C25,-78 30,-81 29,-86L34,-86C33,-81 38,-78 35,-72Z', '#d9ab45', INK, .6)
    else: s += P('M12,-88C22,-83 24,-72 16,-66L4,-66L4,-71C10,-72 12,-75 9,-79Z', robe)
    s += P('M-12,-89C-23,-84 -26,-72 -17,-65L4,-65L5,-70C-4,-71 -10,-74 -9,-79Z', robe) + ('' if hold else E(6, -68, 4, 2.800, skin, INK, .5))
    return s
# ---- лошадь: маленькая голова, крутая шея, поджарое тело, как в тебризских книгах. Смотрит вправо
def horse(c, dark, mane, cloth_):
    leg = lambda x, y, b, o=0: P(f'M{x-4},{y}C{x-4+b},{y+16} {x-2+b*1.5},{y+22} {x-2+b},{y+30}L{x-3+b*.6},{y+46}L{x+4+b*.6},{y+46}L{x+2+b},{y+30}C{x+5+b},{y+18} {x+8},{y+8} {x+8},{y-2}Z', mix(c, dark, .35) if o else c, INK, .8) + P(f'M{x-3.500+b*.6},{y+46}h8l1.500,5h-10.500z', '#2c211c', INK, .5)
    s = leg(-36, -46, -4, 1) + leg(34, -46, 5, 1)
    s += P('M-48,-72C-58,-66 -60,-44 -56,-26C-53,-20 -50,-30 -50,-40C-49,-52 -46,-60 -42,-66Z', mane, INK, .7)
    s += P('M-47,-66C-47,-78 -36,-84 -22,-81C-8,-78 8,-78 20,-83C28,-88 32,-100 38,-110C42,-118 50,-121 56,-119L58,-125L62,-117C68,-112 74,-104 78,-98C80,-94 76,-90 72,-92C66,-95 60,-98 56,-99C54,-88 50,-74 47,-62C45,-50 38,-44 28,-43C12,-38 -14,-38 -26,-44C-38,-46 -47,-54 -47,-66Z', c)
    s += leg(-30, -46, 3) + leg(27, -45, 0).replace('Z"', 'Z"')
    s += P('M20,-83C28,-88 32,-100 38,-110C42,-118 50,-121 57,-119C50,-114 47,-108 43,-99C39,-90 33,-84 26,-80Z', mane, INK, .5)+C(64, -108, 1.500, INK)+'<path d="M74,-95.500q-3,-.5 -5,-2.500" stroke="#3a2418" stroke-width=".6" fill="none"/>'
    s += P('M-26,-83C-12,-79 4,-79 16,-83L20,-52C6,-46 -16,-46 -30,-52Z', cloth_, INK, .8)+'<path d="M-29,-55C-16,-49 6,-49 19.500,-55" stroke="#e2b851" stroke-width="2.200" fill="none"/>'+P('M-14,-81C-14,-88 -9,-88 -8,-84C-2,-82 4,-83 6,-89C11,-89 10,-83 8,-80C2,-77 -8,-77 -14,-81Z', '#8d2b22')
    s += '<path d="M60,-119C61,-108 60,-103 57,-99M61,-105L73,-102M72,-104L70,-93" stroke="#d6a53d" stroke-width="1.300" fill="none"/><path d="M71,-97C62,-86 40,-82 8,-84" stroke="#8d2b22" stroke-width="1.100" fill="none"/><path d="M21,-78C32,-72 40,-72 48,-78" stroke="#d6a53d" stroke-width="1.600" fill="none"/>'+''.join(P(f'M{x},{y}l-1.500,6h3z', '#b5322b', INK, .3) for x, y in ((28, -74), (35, -72.500), (42, -74)))
    return s
# ---- шатры
def alachig(k, felt, band, door):  # войлочный купол карабахских кочевий
    s = P('M-60,0C-60,-34 -46,-60 0,-68C46,-60 60,-34 60,0Z', grad(felt, mix(felt, '#a98d68', .55)))
    for q in (-38, -19, 0, 19, 38): s += f'<path d="M{q},0C{q},-30 {q*.7:.0f},-54 0,-68" stroke="{mix(felt, INK, .35)}" stroke-width=".7" fill="none"/>'
    s += f'<path d="M-59,-14C-30,-8 30,-8 59,-14" stroke="{INK}" stroke-width="8.500" fill="none"/><path d="M-59,-14C-30,-8 30,-8 59,-14" stroke="{band}" stroke-width="7" fill="none"/><path d="M-59,-14C-30,-8 30,-8 59,-14" stroke="#f0dcaa" stroke-width="3" stroke-dasharray="3 5" fill="none"/><path d="M-50,-38C-26,-33 26,-33 50,-38" stroke="{band}" stroke-width="3" fill="none"/>'
    s += P('M-15,0C-15,-22 -11,-33 0,-36C11,-33 15,-22 15,0Z', '#3b231c') + P('M0,-36C11,-33 15,-22 15,0L5,0C8,-14 6,-26 0,-36Z', door) + P('M-9,-66C-6,-73 6,-73 9,-66C4,-62 -4,-62 -9,-66Z', band)
    return G(s, 0, 0, k)
def marquee(w, h):
    """большой ханский шатёр-навес: полосатая задняя стенка, крыша с фестонами, столбы"""
    n = 9; a = w/2; s = P(f'M{-a},0L{-a},{-h}L{a},{-h}L{a},0Z', 'url(#stripe)')
    s += f'<rect x="{-a}" y="{-h}" width="{w}" height="26" fill="#1d1410" opacity=".28"/>'
    # три расшитых панно
    for x in (-a*.62, a*.62):
        s += P(f'M{x-26:.0f},-14V{-h+44:.0f}C{x-26:.0f},{-h+30:.0f} {x-9:.0f},{-h+28:.0f} {x:.0f},{-h+16:.0f}C{x+9:.0f},{-h+28:.0f} {x+26:.0f},{-h+30:.0f} {x+26:.0f},{-h+44:.0f}V-14Z', '#1f3a63', '#e0b65a', 2)+G(vine(9, '#e0b65a', '#e9a28e'), x, -h*.44, .9)
    s += P(f'M-40,0V{-h+46}C-40,{-h+28} -13,{-h+26} 0,{-h+10}C13,{-h+26} 40,{-h+28} 40,{-h+46}V0Z', '#f1e0b6', '#a5302a', 3)+P(f'M-34,0V{-h+48}C-34,{-h+33} -11,{-h+31} 0,{-h+18}C11,{-h+31} 34,{-h+33} 34,{-h+48}V0Z', 'url(#cking)', '#c99a3c', 1)
    b = a+16; hh = h+44
    s += P(f'M{-b},{-h+2}C{-b*.7},{-h-20} {-b*.3},{-hh+6} 0,{-hh}C{b*.3},{-hh+6} {b*.7},{-h-20} {b},{-h+2}Z', grad('#c8403a', '#8a1f22'))
    for i in range(1, n): x = -b+2*b*i/n; s += f'<path d="M{x:.1f},{-h+2}C{x*.8:.1f},{-h-14:.0f} {x*.35:.1f},{-hh+10} 0,{-hh}" stroke="#e3b957" stroke-width="1.200" fill="none"/>'
    for i in range(n): x = -b+2*b*(i+.5)/n; s += G(vine(4, '#f2dca2', '#f2dca2'), x*.86, -h-8+abs(x)/b*6-3, .33)
    m = 22; q = 2*b/m
    for i in range(m): x = -b+q*i; c = ('#1f3a63', '#e6c676', '#a5302a')[i % 3]; s += P(f'M{x:.1f},{-h}h{q:.1f}v10q{-q/2:.1f},12 {-q:.1f},0z', c, INK, .7)+C(x+q/2, -h+8, 1.900, '#f6ecd0')
    s += f'<rect x="{-b}" y="{-h-3}" width="{2*b}" height="5" fill="#e0b65a" stroke="{INK}" stroke-width=".7"/>'
    s += P(f'M-3,{-hh}L0,{-hh-22}L3,{-hh}Z', '#e0b65a')+C(0, -hh-3, 5, '#e0b65a', INK, .8)+C(0, -hh-12, 3, '#e0b65a', INK, .8)
    for x in (-b+6, b-6): s += f'<rect x="{x-2.500}" y="{-h}" width="5" height="{h+8}" fill="#c1893e" stroke="{INK}" stroke-width=".8"/>'+''.join(f'<path d="M{x-2.500},{-y}l5,-5" stroke="#7a2420" stroke-width="1.600"/>' for y in range(4, int(h), 11))+C(x, -h-4, 4, '#e0b65a', INK, .8)
    return s
def vine(n, c, fl):
    s = ''
    for d in (1, -1): s += f'<path d="M0,26C{d*14},20 {d*16},6 {d*4},2C{d*-6},-2 {d*-4},-14 {d*6},-16C{d*13},-17 {d*12},-26 {d*3},-27" stroke="{c}" stroke-width="1.300" fill="none"/>'
    for x, y in ((0, -28), (9, 12), (-9, 12), (8, -14), (-8, -14), (0, 0), (0, 26))[:max(3, n)]:
        for j in range(5): q = j*1.2566; s += C(x+math.cos(q)*2.300, y+math.sin(q)*2.300, 1.700, fl, c, .3)
        s += C(x, y, 1.100, c)
    return s
def cloud(x, y, k, flip=False):
    d = 'M0,0C-9,2 -14,-6 -8,-10C-10,-19 4,-22 8,-15C14,-24 30,-20 28,-10C36,-14 46,-8 42,-1C56,-6 74,0 96,-6C80,6 60,7 46,5C34,10 12,8 0,0Z'
    return G(P(d, '#f8f3e8', '#5d7eb3', 1.300)+'<path d="M-2,-4C-6,-8 0,-13 4,-9C7,-5 1,-3 0,-6M12,-6C8,-12 18,-17 22,-11C25,-6 17,-4 16,-8M32,-3C31,-8 38,-9 38,-4M50,0C62,1 74,1 84,-3" stroke="#7f9cc8" stroke-width="1.200" fill="none"/>', x, y, k, flip)

# одиннадцать мест на ковре: x, y от середины шатра, размер, лицом влево. Порядок — порядок заполнения, ближе к хану — раньше
SEATS = [(-112, 20, .9, 0), (112, 20, .9, 1), (-138, 52, .94, 0), (138, 52, .94, 1), (-172, 18, .9, 0), (172, 18, .9, 1), (-54, 84, .98, 0), (54, 84, .98, 1), (-204, 54, .94, 0), (204, 54, .94, 1), (-122, 88, .98, 0)]
def palette(): return [cloth(n, a, b, 13, t) for n, a, b, t in (('red', '#9e2620', '#e9c25c', 'bud'), ('blue', '#2b4a86', '#f0dca0', 'plain'), ('green', '#2f5f45', '#e6c676', 'ros'), ('plum', '#5a2f58', '#e6c676', 'bud'), ('sand', '#dba94f', '#8d2b22', 'ros'), ('white', '#efe6d0', '#b5463a', 'bud'), ('rust', '#cf5a22', '#f4e2ac', 'plain'), ('teal', '#4d86a8', '#f0dca0', 'plain'))]
def council(red, blue, green, plum, sand, white, rust, teal):
    """двенадцать разных людей: наследник, старый визирь, мирза с бумагой, воины, старейшины"""
    return [seated(blue, '#f0dcaa', '#a5302a', 'pap', '', 0), seated(green, '#e8b05a', '#1f3a63', 'turb', '#d8d2c6', 2, '', 5), seated(rust, '#24406c', '#f0dcaa', 'grey', '#5b4a40', 1), seated(plum, '#e6c676', '#2f6a55', 'pap', '#1c1412', 0, '#6b4a34'),
            seated(sand, '#2f5f45', '#8e1f1f', 'pap', '#6b3a1e', 1), seated(red, '#f0dcaa', '#1f3a63', 'grey', '#cfc6b6', 0, '#3a2a22', 4), seated(teal, '#f0dcaa', '#a5302a', 'pap', '#1c1412', 2), seated(white, '#a5302a', '#1f3a63', 'helm', '#8d8478', 0),
            seated(green, '#f0dcaa', '#c8403a', 'pap', '#2a1c17', 0, '', 3), seated(blue, '#e6c676', '#8e1f1f', 'turb', '#3a2a20', 1), seated(plum, '#f0dcaa', '#c8923f', 'grey', '#7a4a2a', 2), seated(rust, '#efe6d0', '#2f5f45', 'pap', '', 1)]
HAND = '<filter id="hand" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter>'
CW, CH = 108, 126 # клетка листа людей
def sheet(men, bg):
    """лист людей 6 на 2 на ровном фоне: белый и чёрный снимки дают прозрачность"""
    s = ''.join(G(q, (i % 6+.5)*CW-4, (i//6+1)*CH-8) for i, q in enumerate(men))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {6*CW} {2*CH}" width="{6*CW}" height="{2*CH}"><defs>{"".join(DEF)}{HAND}</defs><rect width="100%" height="100%" fill="{bg}"/><g filter="url(#hand)">{s}</g></svg>'
def meta(cu, X, Y, seats):
    """места и подписи сцены для страницы: out/scenes.js собирается из всех out/scene_*.json"""
    import json, glob; o = os.path.dirname(os.path.abspath(__file__))+'/out/'; json.dump(dict(json.load(open(o+f'../people/{cu}.json')), seats=[[X+x, Y+y, k, fl] for x, y, k, fl in seats]), open(o+f'scene_{cu}.json', 'w'), ensure_ascii=False)
    open(o+'scenes.js', 'w').write('const SCENES = {'+',\n'.join(os.path.basename(p)[6:-5]+': '+open(p).read() for p in sorted(glob.glob(o+'scene_*.json')))+'};\n')
def scene(W=1240, H=400):
    setup(); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'
    for a in ((90, 62, 1.1, 0), (330, 34, .9, 1), (505, 66, .8, 0), (1040, 40, 1.15, 1), (1196, 84, .8, 1)): s += cloud(*a[:3], bool(a[3]))
    s += ''.join(f'<path d="M{x-6},{y}q3,-4 6,0q3,-4 6,0" stroke="{INK}" stroke-width="1" fill="none"/>' for x, y in ((250, 44), (268, 52), (238, 58), (920, 40), (936, 34)))
    far = lambda x: 118+26*math.sin(x*.011+.6)+16*math.sin(x*.027)+7*math.sin(x*.09)
    s += rocks(far, 215, -10, W+10, 19, 3)
    R.seed(5)
    for x, h in ((56, 128), (87, 98), (1168, 132), (1205, 100)): s += cypress(x, 214, h, h*.15)
    s += branchy(150, 232, 132, almond, 12, 1.05, .1)
    mead = lambda x: 196+10*math.sin(x*.008+1)+5*math.sin(x*.021)
    low = lambda x: 262+13*math.sin(x*.0062+2.2)+5*math.sin(x*.035)+2*math.sin(x*.11)
    pts = ' '.join(f'L{x},{f(mead(x))}' for x in range(0, W+1, 20))
    s += P(f'M0,{H}L0,{f(mead(0))}{pts}L{W},{H}Z', grad('#e3cdd3', '#c9a9b4'), '#a07f92', .8)+P(f'M0,{H}L0,{f(low(0))}'+' '.join(f'L{x},{f(low(x))}' for x in range(0, W+1, 10))+f'L{W},{H}Z', grad('#3f6b4a', '#1f4534'), '#1a3527', 1)
    R.seed(8); used = []
    for i in range(1500):
        x, y = R.uniform(4, W-4), R.uniform(218, H-3)
        if all((x-a)**2+((y-b)*1.5)**2 > (30 if y > low(x) else 52)**2 for a, b in used): used.append((x, y))
    for x, y in sorted(used, key=lambda q: q[1]): s += tuft(x, y, .72+(y-200)/520)
    # дальние шатры
    for x, y, k, a in ((262, 236, .95, ('#f4ecdb', '#a5302a', '#c8923f')), (388, 226, .72, ('#efe3c9', '#1f3a63', '#a5302a')), (1000, 226, .74, ('#f4ecdb', '#2f6a55', '#c8923f')), (1108, 240, 1, ('#ead9b8', '#a5302a', '#1f3a63'))): s += G(alachig(k, *a), x, y)
    # ручей
    s += P(f'M0,352C80,330 150,344 210,364C260,382 300,384 330,{H}L250,{H}C200,398 120,372 0,384Z', grad('#dfe5e8', '#8aa0b4'), '#4a5f74', 1.300)+''.join(f'<path d="M{20+i*34},{362+6*math.sin(i)}q8,-5 16,0t16,0" stroke="#f3f7fa" stroke-width="1" fill="none"/>' for i in range(7))
    R.seed(2)
    for i in range(34): t = i/33; x = t*330; y = 352-14*math.sin(t*3)+30*t*t*1.2; s += E(x, y-1, R.uniform(3, 5.500), R.uniform(2.500, 4), R.choice([a for a, b in ROCK]), INK, .6)
    # ханский шатёр
    X, Y = 700, 296
    for d in (1, -1): s += f'<path d="M{X+d*196},{Y-128}L{X+d*300},{Y+4}M{X+d*196},{Y-128}L{X+d*262},{Y+16}" stroke="{INK}" stroke-width="1.600"/><path d="M{X+d*196},{Y-128}L{X+d*300},{Y+4}M{X+d*196},{Y-128}L{X+d*262},{Y+16}" stroke="#efe0b6" stroke-width=".7"/>'
    cloth('king', '#f1e0b6', '#b5322b', 11, 'ros'); red, blue, green, plum, sand, white, rust, teal = palette()
    s += G(marquee(360, 132), X, Y)
    a0, a1, y1 = 190, 268, 94 # ковёр: полширины сзади и спереди, глубина
    s += P(f'M{X-a1-7},{Y+y1+4}L{X-a0-5},{Y-12}L{X+a0+5},{Y-12}L{X+a1+7},{Y+y1+4}Z', '#e6c676', INK, 1)+P(f'M{X-a1},{Y+y1}L{X-a0},{Y-8}L{X+a0},{Y-8}L{X+a1},{Y+y1}Z', '#20345c', INK, .6)
    dia = '<path d="M0,-4L4,0L0,4L-4,0Z" fill="#c8403a" stroke="#f0dcaa" stroke-width=".7"/>'
    for i in range(31): t = (i+.5)/31; s += G(dia, X-a1+4+(2*a1-8)*t, Y+y1-8)+G(dia, X-a0+2*a0*t, Y-3, .7)
    for d in (1, -1):
        for i in range(6): t = (i+.5)/6; s += G(dia, X+d*(a0+5+(a1-a0-10)*t), Y-2+(y1-10)*t, .9)
    s += P(f'M{X-a1+22},{Y+y1-16}L{X-a0+8},{Y+3}L{X+a0-8},{Y+3}L{X+a1-22},{Y+y1-16}Z', 'url(#rug)', '#e6c676', 2)
    # пустые подушки: по одной на каждое место, люди садятся сверху отдельным слоем
    for i, (x, y, k, fl) in enumerate(SEATS): s += G(E(3, 3, 36, 8, '#120c14', o='opacity=".35"')+P('M-27,-1C-31,-10 -25,-14 0,-14C27,-14 34,-10 30,-1C28,5 -24,5 -27,-1Z', ('url(#cgreen)', 'url(#cking)', 'url(#cblue)')[i % 3])+'<path d="M-25,1C-10,5 14,5 28,1" stroke="#e0b65a" stroke-width="1.400" fill="none"/>', X+x, Y+y, k, fl)
    # хан: тахта, подушки, сам
    s += P(f'M{X-58},{Y+12}V{Y-6}H{X+58}V{Y+12}Z', '#c99a3c')+P(f'M{X-54},{Y+9}V{Y-3}H{X+54}V{Y+9}Z', 'url(#cblue)', INK, .5)+P(f'M{X-60},{Y-6}C{X-60},{Y-15} {X+60},{Y-15} {X+60},{Y-6}Z', 'url(#cwhite)')
    s += E(X-42, Y-20, 15, 11, 'url(#cgreen)', INK, .9)+E(X+44, Y-20, 15, 11, 'url(#cgreen)', INK, .9)+f'<path d="M{X-56},{Y-20}h28M{X+30},{Y-20}h28" stroke="#e0b65a" stroke-width="1.500"/>'
    s += G(seated(red, '#2f6a55', '#e0b65a', 'papk', '#2a1c17', 1, '#4a2f22', 5), X, Y-6, 1.22)
    # кофейник и блюдо
    s += E(X, Y+44, 24, 7, '#e0b65a', INK, .9)+E(X, Y+42.500, 19, 5, '#c99a3c', INK, .5)+''.join(C(X+a, Y+b, 4.200, c, INK, .6) for a, b, c in ((-9, 40, '#c8403a'), (0, 41, '#d9791f'), (9, 40, '#c8403a'), (-4, 35, '#d9a93e'), (5, 35, '#b5322b')))+G(P('M-5,0C-10,-8 -3,-12 -3,-20L3,-20C3,-12 10,-8 5,0ZM5,-6C12,-8 12,-14 15,-17', '#e8edf0')+P('M-3,-20L0,-27L3,-20Z', '#e0b65a'), X+34, Y+48)
    # стража, сокольничий, слуга
    s += G(standing(green, '#e8b05a', '#a5302a', 'helm', '#2a1c17', 'spear'), X-298, Y+50, .96)+G(standing(sand, '#24406c', '#a5302a', 'pap', '', 'falcon'), X+292, Y+46, .96, True)+G(standing(blue, '#f0dcaa', '#c8403a', 'grey', '#2a1c17', 'spear'), X+338, Y+66, 1, True)+G(standing(red, '#f0dcaa', '#2f548c', 'pap', '', 'tray'), X-338, Y+86, .95)
    # кони и конюх
    s += G(horse('#7d4a30', '#3a2018', '#241814', blue), 1112, Y+48, .98, True)+G(horse('#e9e2d6', '#a59a8c', '#8f8576', 'url(#cred)'), 1160, Y+88, 1.06, True)+G(standing(rust, '#f0dcaa', '#1f3a63', 'grey', '#5b3a26'), 1080, Y+96, .92)
    s += branchy(352, 318, 168, chinar, 31, .92, -.08)
    # овцы и ягнята у ручья
    R.seed(6)
    for x, y, k, c in ((110, 300, 1, '#f4eee0'), (142, 312, 1.1, '#5a4636'), (82, 316, 1.05, '#f4eee0'), (176, 300, .95, '#e6dbc5'), (208, 318, 1, '#f4eee0')):
        q = P('M-3,-1v7M3,-1v7M12,-1v7M17,-1v7', 'none', INK, 1.500)+P(smooth([(-7, -4), (-5, -12), (2, -14), (9, -15), (17, -13), (21, -6), (17, 0), (7, 2), (-3, 1)]), c, INK, .7)+''.join(f'<path d="M{a},{b}q1.500,-2 3,0" stroke="{mix(c, INK, .35)}" stroke-width=".6" fill="none"/>' for a, b in ((-3, -6), (3, -9), (9, -7), (13, -10), (5, -3), (13, -3)))+P('M18,-11C19,-17 25,-17 28,-12C30,-9 27,-7 24,-8C21,-7 18,-8 18,-11Z', mix(c, '#3a2a22', .55), INK, .6)+C(23.500, -12.500, .7, '#fff')
        s += G(q, x, y, k, x == 142)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="3 3 {W-6} {H-6}" width="{W}" height="{H-1.9:.0f}"><defs>{"".join(DEF)}<filter id="hand" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter></defs><g filter="url(#hand)">{s}</g></svg>'
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__)); os.makedirs(here+'/out', exist_ok=True); w = lambda n, t: (open(f'{here}/out/{n}', 'w').write(t), print(n, len(t)//1024, 'KB'))
    w('mini.svg', scene()); meta('kar', 700, 296, SEATS)
    men = council(*palette()); w('men_w.svg', sheet(men, '#fff')); w('men_b.svg', sheet(men, '#000'))
