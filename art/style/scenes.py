"""ART-5. Дворы других культур в той же манере, что карабахская ставка (mini.py): каждому своя земля, дом, посадка и одежда.
python3 scenes.py [shr|geo|gaz|rus] -> out/scene_<кто>.svg, out/men_<кто>_w.svg, _b.svg, места людей"""
import sys, os, math
import mini as m
from mini import *
R = m.R; GD = '#e0b65a'; HAT0 = m.hat
def hat2(k):
    if k == 'shir': return P('M-6,-96C-5,-108 6,-109 7,-96Z', '#9e2620', INK, .7)+P('M-11,-84C-14,-91 -10,-98 0,-99C10,-100 14,-93 12,-85C6,-81 -5,-80 -11,-84Z', '#e9dcc0', INK, .8)+'<path d="M-10,-88C-3,-85 6,-88 12,-93M-9,-94C-2,-91 5,-94 9,-98" stroke="#2f6f9a" stroke-width="2" fill="none"/>'
    if k == 'low': return P('M-9.500,-83C-11,-89 -10.500,-93 -9,-95C-3,-97.500 7,-97.500 11,-95C12,-91 11.500,-87 10.500,-83C4,-81 -4,-81 -9.500,-83Z', 'url(#wool)', '#120d0b', .8)+P('M-8,-95C-5,-99 8,-99 10,-95C4,-97 -3,-97 -8,-95Z', '#8e1f1f', INK, .5)
    if k == 'crown': return hat2('low')+P('M-9,-89L-10,-101L-5,-95L-1,-104L3,-95.500L8,-103L10,-95L11.500,-89C5,-87 -3,-87 -9,-89Z', '#e9bf55', INK, .7)+''.join(C(x, y, 1.300, c) for x, y, c in ((-5, -91, '#a5302a'), (1, -91, '#2f6f9a'), (7, -91, '#a5302a')))
    if k in ('shag', 'shagw'):
        c, d = ('#3a2f28', '#1a1411') if k == 'shag' else ('#e4dac6', '#8d806c'); s = P('M-12,-83C-18,-90 -17,-103 -9,-107C-2,-111 8,-110 13,-105C18,-99 17,-89 13,-83C6,-81.500 -5,-81.500 -12,-83Z', c, d, .8)
        R.seed(3); return s+''.join(f'<path d="M{f(x)},{f(y)}q{f(R.uniform(-2,2))},3 {f(R.uniform(-1.500,1.500))},6" stroke="{d}" stroke-width=".8" fill="none"/>' for x, y in ((R.uniform(-13, 13), R.uniform(-106, -90)) for _ in range(46)))
    if k in ('wig', 'tri'):
        s = P('M-9,-84C-13,-94 -4,-100 3,-99C11,-99 13,-92 11,-86C6,-90 0,-90 -4,-86C-5,-80 -6,-74 -10,-72C-14,-75 -13,-81 -9,-84Z', '#f3efe6', '#8f8a80', .7)+'<path d="M-12,-82h6M-12.500,-78h6M-11.500,-74.500h5" stroke="#b9b3a6" stroke-width="1"/>'+P('M-12,-72l-5,3l2,-6zM-12,-72l1,6l4,-4z', '#1c1a20', INK, .4)+'<path d="M-13,-71q-3,9 0,17" stroke="#f3efe6" stroke-width="3" fill="none"/>'
        return s+(P('M-15,-92C-6,-91 8,-91 17,-94C13,-101 8,-107 1,-107C-7,-107 -12,-101 -15,-92Z', '#1d1b22', '#e9c95e', 1.200)+C(-4, -97, 2, '#e8e2d4', INK, .4) if k == 'tri' else '')
    return HAT0(k)
m.hat = hat2
HEAD0 = m.head
def head2(h, beard='#241712', skin='#efc9a0', long=0): # в парике — без усов: устав велит бриться
    s = HEAD0(h, beard, skin, long); mo = P('M1.500,-74.300C4,-75.800 6,-75.500 9.800,-73.500C7,-73.300 4,-73.300 1.500,-74.300Z', '#241712', 'none')
    return s.replace(mo, '') if h in ('wig', 'tri') and not beard else s
m.head = head = head2
clip = [0]
def cut(s, y): # всё, что ниже y, закрыто столом
    clip[0] += 1; i = f'cut{clip[0]}'; m.DEF.append(f'<clipPath id="{i}"><rect x="-60" y="-130" width="120" height="{130+y}"/></clipPath>'); return f'<g clip-path="url(#{i})">{s}</g>'
def guest(*a, cup=0): # за столом: видно до пояса; рог или чаша в руке
    s = seated(*a)
    if cup == 1: s += P('M39,-64C46,-70 50,-80 47,-88L42,-85C42,-76 39,-70 35,-66Z', '#efe2c4', INK, .7)+f'<path d="M42,-85l5,-3" stroke="{GD}" stroke-width="2.500"/>'
    if cup == 2: s += P('M20,-36C20,-44 32,-44 32,-36C32,-31 20,-31 20,-36Z', GD, INK, .6)
    return cut(s, -27)
def burka(felt, inner, sash, h, beard, pose=0, skin='#e9bd92', long=0):
    d = mix(felt, INK, .5); s = P('M-37,0C-38,-22 -37,-46 -33,-58C-28,-63 -18,-63 -10,-65L12,-65C20,-63 28,-63 32,-57C37,-44 41,-20 40,0C20,4 -20,4 -37,0Z', grad(felt, d))
    R.seed(len(beard)*7+pose); s += ''.join(f'<path d="M{f(x)},{f(y)}l{f(R.uniform(-1, 1))},{f(R.uniform(4, 7))}" stroke="{mix(felt, "#ffffff", .2)}" stroke-width=".6" opacity=".7"/>' for x, y in ((R.uniform(-34, 36), R.uniform(-54, -6)) for _ in range(52)))
    s += P('M-4,-65C-9,-44 -12,-20 -13,2C-2,4 12,4 20,2C18,-20 14,-44 9,-65C5,-61 0,-61 -4,-65Z', inner, INK, .7)+f'<path d="M3,-62L4,-32" stroke="{INK}" stroke-width=".6"/>'+''.join(f'<path d="M{x},-50v7" stroke="#d9dde0" stroke-width="1.800"/>' for x in (-5, -2.500, 7.500, 10))+P('M-10,-33C-2,-31 8,-31 15,-33L15,-29C8,-27 -2,-27 -11,-29Z', sash, INK, .6)
    s += P('M1,-34l5,-1l3,24l-3,6l-4,-6z', '#4a3526', INK, .6)+f'<path d="M2,-28l6,-1M3,-16l5,-1" stroke="#d9dde0" stroke-width="1.500"/>'+head(h, beard, skin, long)
    if pose == 1: s += '<path d="M27,-70L23,4" stroke="#3a2418" stroke-width="3.400"/><path d="M27,-70L23,4" stroke="#a87642" stroke-width="2"/>'+E(26, -48, 4.500, 3.500, skin, INK, .5)+P('M24,-72q4,-4 7,0l-3,4z', '#a87642', INK, .6)
    elif pose == 2: s += E(-2, -28, 4.500, 3.200, skin, INK, .5)+E(8, -30, 4.500, 3.200, skin, INK, .5)
    else: s += E(14, -24, 4.500, 3.200, skin, INK, .5)
    return s
def chaired(coat_, facing, vest, h='wig', skin='#f0cba6', pose=0, boots='#1f1a1c', beard=''): # офицер на стуле
    ch = '#7a3f22'; s = P('M-24,-66C-27,-50 -23,-36 -20,-27L-16,-27C-19,-38 -21,-52 -19,-66Z', ch, INK, .7)+''.join(P(f'M{x},-28l1,28h3.500l1,-28z', ch, INK, .7) for x in (-20, 14))+P('M-22,-30H20V-25H-22Z', '#a5302a', INK, .7)
    s += P('M-16,-36C-20,-22 -22,-12 -25,-4C-15,-2 -4,-8 2,-26L10,-34Z', coat_, INK, .7)+P('M-6,-36C8,-39 22,-38 27,-33C30,-24 29,-16 28,-12L19,-12C19,-18 18,-22 15,-24L-4,-24Z', '#efe6d2', INK, .7)+P('M18,-17C18,-10 18,-5 19,0H36C36,-4 31,-5 28,-6L29,-17Z', boots, INK, .7)
    s += P('M-16,-30C-20,-44 -19,-57 -10,-63C-3,-66 6,-66 11,-63C18,-58 18,-44 15,-32C4,-28 -8,-28 -16,-30Z', coat_)+P('M-1,-65L3,-32L10,-33L9,-64C6,-61 2,-61 -1,-65Z', vest, INK, .6)+P('M0,-65l5,9l4,-9q-4,3 -9,0z', '#fbf7ec', INK, .5)+f'<path d="M-3,-63L1,-33" stroke="{facing}" stroke-width="3"/>'+''.join(C(3.500, y, 1, GD) for y in (-52, -46, -40))
    s += head(h, beard, skin)
    if pose == 0: s += P('M-12,-60C-20,-54 -22,-42 -14,-36C-6,-33 4,-33 14,-37L13,-43C4,-41 -4,-42 -9,-45Z', coat_)+P('M9,-44l7,-1l1,9l-7,1z', facing, INK, .6)+E(19, -40, 4, 2.800, skin, INK, .5)
    if pose == 1: s += P('M-12,-60C-20,-54 -22,-42 -14,-36C-6,-33 0,-35 8,-40L6,-46C0,-43 -6,-43 -9,-45Z', coat_)+P('M4,-48l6,-3l4,8l-7,3z', facing, INK, .6)+E(14, -47, 4, 2.800, skin, INK, .5)+P('M12,-60l14,-3l3,15l-14,3z', '#fbf7ec', INK, .6)+'<path d="M15,-57l9,-2M16,-53l9,-2M17,-49l8,-2" stroke="#6b5236" stroke-width=".6"/>'
    if pose == 2: s += P('M-12,-60C-20,-54 -22,-42 -16,-34L-6,-32L-7,-44Z', coat_)+P('M12,-60C20,-57 28,-54 33,-60L37,-55C31,-46 20,-46 11,-49Z', coat_)+P('M31,-62l5,7l4,-4l-5,-6z', facing, INK, .6)+E(40, -62, 3.500, 3, skin, INK, .5)
    return s
def officer(coat_, facing, vest, h='tri', hold=''):
    s = P('M-7,-34L-8,2C-8,8 8,9 8,6L2,2L2,-34ZM5,-34L6,3C7,9 22,9 21,6L15,2L14,-34Z', '#1f1a1c', INK, .6)+P('M-8,-44H14V-26H-8Z', '#efe6d2', INK, .5)+P('M-13,-62C-17,-46 -21,-34 -22,-24C-14,-20 -6,-22 0,-26L4,-60ZM14,-62C17,-46 21,-34 22,-24C16,-22 12,-24 9,-28L4,-60Z', coat_)
    s += P('M-15,-58C-18,-74 -17,-86 -10,-91C-3,-94 6,-94 11,-91C17,-86 18,-74 15,-58Z', coat_)+P('M-2,-92L-1,-46L9,-46L9,-92C6,-89 1,-89 -2,-92Z', vest, INK, .6)+f'<path d="M-3,-91L-4,-50M11,-91L12,-52" stroke="{facing}" stroke-width="3.200"/>'+G(head(h, '', '#f0cba6'), 0, -28)
    if hold == 'gun': s += '<path d="M24,6L22,-140" stroke="#3a2418" stroke-width="4"/><path d="M22.500,-60L22,-146" stroke="#aeb6bd" stroke-width="2.200"/>'+P('M22,-146l1.500,-20l1.500,20z', '#dfe3e6', INK, .5)
    return s+P('M-12,-89C-23,-84 -26,-72 -17,-65L2,-63L3,-69C-4,-71 -10,-74 -9,-79Z', coat_)+E(5, -66, 4, 2.800, '#f0cba6', INK, .5)+(P('M12,-88C22,-84 28,-74 27,-66L21,-64C18,-70 14,-74 9,-77Z', coat_)+E(23, -64, 3.600, 3, '#f0cba6', INK, .5) if hold else P('M12,-88C22,-83 24,-72 18,-62L11,-64C13,-72 12,-75 9,-79Z', coat_))
def land(fn, a, b, st, W=1240, H=400, w=1): return P(f'M0,{H}L0,{f(fn(0))}'+' '.join(f'L{x},{f(fn(x))}' for x in range(0, W+1, 10))+f'L{W},{H}Z', grad(a, b), st, w)
def flowers(n, y0, fn, seed, k=.72, skip=lambda x, y: False):
    R.seed(seed); u = []; s = ''
    for i in range(n):
        x, y = R.uniform(4, 1236), R.uniform(y0, 396)
        if y > fn(x)+4 and not skip(x, y) and all((x-a)**2+((y-b)*1.5)**2 > 900 for a, b in u): u.append((x, y))
    for x, y in sorted(u, key=lambda q: q[1]): s += tuft(x, y, k+(y-200)/520)
    return s
def snow(peaks, base): # снежные вершины: изломанный гребень, синие тени, тёмный камень у подножия
    s = ''
    for x, y, w in sorted(peaks, key=lambda q: q[1]):
        R.seed(int(x+y)); h = base-y; n = 7; L = [(x-w*(1-i/n)+R.uniform(-7, 7)*(0 < i), base-h*(i/n)**1.18+R.uniform(-7, 7)*(0 < i)) for i in range(n)]; Q = [(x+w*(i+1)/n+R.uniform(-7, 7), y+h*(1-(1-(i+1)/n)**1.18)+R.uniform(-7, 7)*(i < n-1)) for i in range(n)]
        pts = L+[(x, y)]+Q; s += P('M'+'L'.join(f'{f(a)},{f(b)}' for a, b in pts)+'Z', grad('#fdfaf2', '#c3b4c6'), '#6d6684', 1.100)
        mid = [(x, y)]+[(x+R.uniform(-.09, .10)*w+(.04*w if i % 2 else -.05*w), y+h*i/6) for i in range(1, 7)]; s += P('M'+'L'.join(f'{f(a)},{f(b)}' for a, b in mid+Q[::-1])+'Z', '#7f86b4', 'none', 0, 'opacity=".5"')
        for i in range(9): # гребешки и расселины
            t = R.uniform(.18, .9); sd = R.choice((-1, 1)); u = x+sd*w*t*R.uniform(.12, .75); v = y+h*t; k = 7+10*t; s += f'<path d="M{f(u)},{f(v)}l{f(sd*k)},{f(k*1.300)}l{f(-sd*k*.45)},{f(k*.5)}l{f(sd*k*.6)},{f(k*.9)}" stroke="#6d6684" stroke-width=".9" fill="none" opacity=".75"/>'
        for i in range(6): u = x+R.uniform(-.8, .8)*w; v = base-R.uniform(4, .22*h); s += P(f'M{f(u-9)},{f(v+7)}l7,-11l6,4l7,8z', '#8d7f9c', '#5c5474', .6)
    return s
def rug(X, Y, a0, a1, d, field, border): return P(f'M{X-a1-6},{Y+d+4}L{X-a0-5},{Y-5}L{X+a0+5},{Y-5}L{X+a1+6},{Y+d+4}Z', GD, INK, 1)+P(f'M{X-a1},{Y+d}L{X-a0},{Y-2}L{X+a0},{Y-2}L{X+a1},{Y+d}Z', border, INK, .6)+P(f'M{X-a1+20},{Y+d-12}L{X-a0+8},{Y+7}L{X+a0-8},{Y+7}L{X+a1-20},{Y+d-12}Z', field, GD, 1.800)
def cushions(X, Y, seats, cs): return ''.join(G(E(3, 3, 36, 8, '#120c14', o='opacity=".35"')+P('M-27,-1C-31,-10 -25,-14 0,-14C27,-14 34,-10 30,-1C28,5 -24,5 -27,-1Z', cs[i % len(cs)])+f'<path d="M-25,1C-10,5 14,5 28,1" stroke="{GD}" stroke-width="1.400" fill="none"/>', X+x, Y+y, k, fl) for i, (x, y, k, fl) in enumerate(seats))
def wrap(s, W=1240, H=400): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="3 3 {W-6} {H-6}" width="{W}" height="{H-1.9:.0f}"><defs>{"".join(dict.fromkeys(m.DEF))}{HAND}</defs><g filter="url(#hand)">{s}</g></svg>'
# ---------- Ширван: дворец в Шемахе, айван с изразцами, сад с водоёмом, купцы с шёлком
def shr():
    X, Y = 690, 292; red, blue, green, plum, sand, white, rust, teal = palette(); cloth('king', '#f1e0b6', '#b5322b', 11, 'ros')
    pat('tile', 24, 24, '<rect width="24" height="24" fill="#1f6f8e"/><path d="M12 1l3 6 6-1-3 6 3 6-6-1-3 6-3-6-6 1 3-6-3-6 6 1z" fill="#f2e3ba" stroke="#123c55" stroke-width=".8"/><circle cx="12" cy="12" r="3" fill="#c8923f"/><path d="M0 0h4L0 4zM24 0v4l-4-4zM0 24v-4l4 4zM24 24h-4l4-4z" fill="#143f66"/>')
    pat('floor', 40, 20, '<rect width="40" height="20" fill="#ddd0b4"/><path d="M20 0L40 10 20 20 0 10z" fill="#c9b48c" stroke="#8d744c" stroke-width=".7"/><path d="M20 5l10 5-10 5-10-5z" fill="#5f9aa0" stroke="#3d6a70" stroke-width=".5"/>')
    pat('shebeke', 14, 14, '<rect width="14" height="14" fill="#c9852f"/><path d="M7 0l7 7-7 7-7-7z" fill="#a5302a"/><path d="M7 3.500l3.500 3.500L7 10.500 3.500 7z" fill="#2f6f9a"/><path d="M7 0l7 7-7 7-7-7zM7 0v3.500M7 10.500V14M0 7h3.500M10.500 7H14" stroke="#4a2a18" stroke-width="1.100" fill="none"/>')
    s = '<rect width="1240" height="400" fill="url(#gold)"/>'+cloud(560, 32, .9)+cloud(1130, 40, 1, True)+cloud(900, 26, .7)
    s += rocks(lambda x: 132+16*math.sin(x*.012+2)+9*math.sin(x*.04), 205, -10, 1250, 17, 14); fl = lambda x: 250
    s += land(lambda x: 178+4*math.sin(x*.02), '#8fae7c', '#4f7d58', '#2f4f3a')
    for x, h in ((36, 120), (74, 96), (300, 128), (338, 104), (1040, 122), (1204, 130)): s += cypress(x, 236, h, h*.15)
    s += branchy(190, 240, 118, almond, 12, 1, .1)+branchy(1128, 238, 118, almond, 15, .95, -.1)
    s += '<rect x="-2" y="236" width="1244" height="166" fill="url(#floor)" stroke="#6b5636"/>'+P('M-2,232H1242V238H-2Z', '#efe3c6', INK, .8)
    # айван
    def bay(x, w, h, inner): return P(f'M{x-w},{Y-6}V{Y-h*.55:.0f}C{x-w},{Y-h*.8:.0f} {x-w*.3:.0f},{Y-h*.84:.0f} {x},{Y-h}C{x+w*.3:.0f},{Y-h*.84:.0f} {x+w},{Y-h*.8:.0f} {x+w},{Y-h*.55:.0f}V{Y-6}Z', inner, '#f2e3ba', 4)+P(f'M{x-w},{Y-6}V{Y-h*.55:.0f}C{x-w},{Y-h*.8:.0f} {x-w*.3:.0f},{Y-h*.84:.0f} {x},{Y-h}C{x+w*.3:.0f},{Y-h*.84:.0f} {x+w},{Y-h*.8:.0f} {x+w},{Y-h*.55:.0f}V{Y-6}Z', 'none', INK, .9)
    s += P(f'M{X-262},{Y-6}V{Y-196}H{X+262}V{Y-6}Z', 'url(#tile)', INK, 1.200)+P(f'M{X-112},{Y-6}V{Y-236}H{X+112}V{Y-6}Z', 'url(#tile)', GD, 3)
    s += bay(X, 88, 212, '#f0e2c2')+bay(X, 74, 190, 'url(#cking)')+bay(X-186, 56, 158, '#efe0bd')+bay(X+186, 56, 158, '#efe0bd')
    for d in (-186, 186): s += bay(X+d, 44, 138, 'url(#shebeke)')
    s += f'<rect x="{X-274}" y="{Y-208}" width="150" height="13" fill="#143f66" stroke="{INK}"/><rect x="{X+124}" y="{Y-208}" width="150" height="13" fill="#143f66" stroke="{INK}"/><rect x="{X-122}" y="{Y-248}" width="244" height="13" fill="#143f66" stroke="{INK}"/>'+''.join(C(x, Y-201.500 if abs(x-X) > 122 else Y-241.500, 2.600, '#e6c676', INK, .5) for x in range(X-266, X+270, 14) if not 116 < abs(x-X) < 128)
    s += rug(X, Y-6, 188, 270, 100, 'url(#rug)', '#7a1f22')+cushions(X, Y, SEATS, (blue, 'url(#cking)', teal))
    s += P(f'M{X-60},{Y+10}V{Y-8}H{X+60}V{Y+10}Z', '#2f6f9a', INK, 1)+P(f'M{X-60},{Y-8}C{X-60},{Y-17} {X+60},{Y-17} {X+60},{Y-8}Z', red)+E(X-44, Y-22, 15, 11, green, INK, .9)+E(X+44, Y-22, 15, 11, green, INK, .9)+G(seated(teal, '#f0dcaa', '#a5302a', 'papk', '#8d8478', 2, '#e9e2d2', 5), X, Y-8, 1.22)
    # водоём
    s += P('M40,352L88,292H298L322,352Z', '#efe3c6', INK, 1.200)+P('M58,344L98,299H290L306,344Z', grad('#7fc0cc', '#2f6f8e'), '#1f4f66', 1)+''.join(f'<path d="M{80+i*44},{318+8*(i%2)}q9,-5 18,0t18,0" stroke="#e8f4f4" stroke-width="1.100" fill="none"/>' for i in range(5))+P('M182,322l4,-26h12l4,26z', '#efe3c6', INK, .8)+E(192, 296, 20, 5, '#efe3c6', INK, .8)+''.join(f'<path d="M192,294Q{192+d*.5},{262-abs(d)*.1} {192+d},{300}" stroke="#f4fbfb" stroke-width="1.500" fill="none"/>' for d in (-22, -12, 12, 22))
    for x, y in ((116, 330), (258, 332)): s += G(P('M-12,0C-10,-8 6,-9 14,-3C10,4 -8,5 -12,0ZM10,-4C10,-14 14,-18 19,-16C21,-13 18,-11 15,-10C14,-6 14,-3 13,-1Z', '#fbf7ec', INK, .8)+P('M19,-15l6,1l-6,2z', '#d9791f', INK, .4), x, y, 1, x > 200)
    # купцы, шёлк, писарь у входа
    s += G(standing(green, '#f0dcaa', '#a5302a', 'helm', '#2a1c17', 'spear'), X-310, Y+44, .95)+G(standing(sand, '#24406c', '#a5302a', 'shir', '#2a1c17', 'tray'), X-346, Y+84, .95)
    s += G(standing(blue, '#f0dcaa', '#c8403a', 'helm', '#2a1c17', 'spear'), X+300, Y+44, .95, True)+G(standing(rust, '#f0dcaa', '#1f3a63', 'turb', '#3a2a20'), X+346, Y+66, .96, True)+G(standing(white, '#a5302a', '#1f3a63', 'shir', '#8d8478'), X+392, Y+84, .98, True)
    for i, (x, y, c) in enumerate(((1130, 364, red), (1172, 364, teal), (1214, 364, sand), (1150, 344, plum), (1192, 344, 'url(#cking)'), (1172, 325, green))): s += P(f'M{x-21},{y-9}C{x-21},{y-20} {x+15},{y-20} {x+17},{y-9}C{x+17},{y+2} {x-21},{y+2} {x-21},{y-9}Z', c, INK, .9)+E(x+16, y-9, 5, 9, '#f2e6c8', INK, .8)+f'<path d="M{x+16},{y-14}q4,5 0,10q-3,-4 0,-7" stroke="#8a6a40" stroke-width=".8" fill="none"/><path d="M{x-9},{y-17.500}v16" stroke="{GD}" stroke-width="2"/>'
    men = [seated(rust, '#f0dcaa', '#1f3a63', 'pap', '', 0), seated(white, '#2f6f9a', '#8e1f1f', 'turb', '#d8d2c6', 2, '', 5), seated(blue, '#e6c676', '#a5302a', 'shir', '#3a2a20', 1), seated(green, '#f0dcaa', '#c8923f', 'shir', '#1c1412', 0, '#6b4a34'), seated(sand, '#a5302a', '#1f3a63', 'turb', '#2a1c17', 0), seated(plum, '#f0dcaa', '#c8923f', 'pap', '#5b4a40', 1), seated(red, '#f0dcaa', '#2f6f9a', 'shir', '#8d8478', 2, '', 3), seated(teal, '#efe6d0', '#a5302a', 'pap', '#1c1412', 0), seated(rust, '#24406c', '#f0dcaa', 'turb', '#6b3a1e', 1), seated(white, '#8e1f1f', '#2f5f45', 'shir', '', 2), seated(blue, '#f0dcaa', '#8e1f1f', 'pap', '#cfc6b6', 0, '#3a2a22', 4), seated(green, '#efe6d0', '#a5302a', 'turb', '#3a2a20', 1)]
    return s, men, X, Y, SEATS
# ---------- Грузия: застолье под лозой, храм на холме, снежный Кавказ
def geo():
    X, Y = 700, 340; red, blue, green, plum, sand, white, rust, teal = palette(); wine = cloth('wine', '#6a1c30', '#d8b25c', 12, 'plain'); grey = cloth('grey', '#8a8f94', '#e8e2d4', 13, 'plain'); black = cloth('black', '#2a2630', '#8d8478', 13, 'plain')
    pat('supra', 46, 40, '<rect width="46" height="40" fill="#1f4f8e"/><path d="M0 6h46M0 34h46" stroke="#f4efe0" stroke-width="2.400" stroke-dasharray="6 3"/><path d="M12 26c4-8 14-8 18-1l6-4v10l-6-4c-4 6-14 6-18-1z" fill="#f4efe0"/>')
    s = f'<rect width="1240" height="400" fill="url(#gold)"/>'+snow(((90, 60, 150), (300, 34, 190), (980, 40, 190), (1170, 66, 140), (560, 58, 170), (770, 50, 170)), 190)+cloud(420, 40, .8)+cloud(1080, 30, .8, True)
    s += land(lambda x: 168+22*math.sin(x*.008+.4)+6*math.sin(x*.03), '#9fb87c', '#6f9560', '#4a6b45'); hill = lambda x: 196-46*math.exp(-((x-1050)/110)**2)-20*math.exp(-((x-200)/160)**2); s += land(hill, '#7fa060', '#4f7a4a', '#345238')
    # виноградники рядами
    for y in range(204, 262, 11): s += ''.join(E(x, y+3*math.sin(x*.05), 6.500, 4.200, ('#4f7d3c', '#6b9447', '#3f6b38')[(x+y) % 3], '#2c4a28', .5)+(C(x+2, y+4, 1.700, '#5a2348') if (x+y) % 4 == 0 else '') for x in list(range(20, 372, 13))+list(range(1010, 1236, 13)))
    # храм с коническим куполом
    def church(x, y, k):
        a, b, r = '#ead3a4', '#c79f6c', '#a8452f'; q = P('M-46,0V-44H46V0Z', grad(a, b))+P('M-52,-43L-20,-62H20L52,-43Z', r)+P('M-24,0V-66L0,-84L24,-66V0Z', grad(a, b))+P('M-29,-64L0,-88L29,-64L24,-62L0,-81L-24,-62Z', r)+P('M-17,-76V-112H17V-76L0,-88Z', grad(a, b))+P('M-22,-110L0,-154L22,-110C10,-106 -10,-106 -22,-110Z', grad('#c25a3c', '#8a3423'))+f'<path d="M0,-154v-14M-5,-163h10" stroke="{GD}" stroke-width="2.200"/>'
        q += ''.join(P(f'M{u-2.5},-90v-14q2.500,-4 5,0v14z', '#3a2a30', INK, .5) for u in (-10, 0, 10))+P('M-7,0V-22Q0,-32 7,-22V0Z', '#4a2a1c')+P('M-3,-42v-14q3,-4 6,0v14z', '#3a2a30', INK, .5)+''.join(P(f'M{u-2.5},-16v-14q2.500,-4 5,0v14z', '#3a2a30', INK, .5) for u in (-35, 35))+f'<path d="M0,-72v10M-4,-69h8" stroke="{INK}" stroke-width="1"/>'; return G(q, x, y, k)
    s += church(1050, 158, .92)
    for x, h in ((965, 70), (1140, 76), (1160, 56)): s += cypress(x, 186, h, h*.16)
    s += land(lambda x: 262+5*math.sin(x*.012), '#5f8a4c', '#33573a', '#22402a')+flowers(700, 268, lambda x: 262, 5, .7, lambda x, y: 350 < x < 1050)
    # беседка из лозы
    for x in (X-352, X+352): s += f'<rect x="{x-6}" y="118" width="12" height="232" fill="{grad("#a06a3a", "#6b4526")}" stroke="{INK}"/>'
    s += f'<rect x="{X-376}" y="110" width="752" height="11" fill="#8a5a30" stroke="{INK}"/>'; R.seed(12)
    for i in range(150):
        x = X-378+756*R.random(); y = 112+R.uniform(-14, 17)*(1.3 if abs(x-X) > 300 else 1); s += G(P('M0,-9L4,-5L9,-5L6,0L8,6L2,4L0,9L-2,4L-8,6L-6,0L-9,-5L-4,-5Z', R.choice(('#4f7d3c', '#6b9447', '#8fa84a', '#c9a03c')), '#2c4a28', .7), x, y, R.uniform(.8, 1.2), rot=R.uniform(0, 360))
    for i in range(17): x = X-350+i*43.700; s += G(''.join(C(a, b, 3.100, ('#5a2348', '#7a3560', '#46183a')[(i+j) % 3], '#2a0f24', .5) for j, (a, b) in enumerate(((-6, 0), (0, 0), (6, 0), (-3.500, 5), (3.500, 5), (0, 5), (-2, 10), (2, 10), (0, 15)))), x, 128+4*(i % 2), .95)
    # царь и стол
    s += P(f'M{X-40},{Y-20}V{Y-116}C{X-40},{Y-134} {X-14},{Y-138} {X},{Y-150}C{X+14},{Y-138} {X+40},{Y-134} {X+40},{Y-116}V{Y-20}Z', wine, GD, 3)
    seats = [(x*d, 24, 1, d > 0) for x in (78, 134, 190, 246, 302) for d in (-1, 1)]+[(-40, 0, 0, 0), (40, 0, 0, 0)]
    s += ''.join(P(f'M{X+x-20},{Y-4}v-24q20,-12 40,0v24z', ('#8a5a30', '#7a4a28')[i % 2], INK, .8)+E(X+x, Y-20, 13, 5, wine, INK, .6) for i, (x, y, k, fl) in enumerate(seats[:10]))
    s += G(guest(red, '#f0dcaa', '#d8b25c', 'crown', '#3a2a20', 1, '#e9e2d2', 5, cup=1), X-4, Y+28, 1.22)
    T = Y-8; s += P(f'M{X-346},{T}H{X+346}L{X+360},{T+20}H{X-360}Z', '#f4efe0', INK, 1)+P(f'M{X-360},{T+20}H{X+360}V{T+58}'+''.join(f'q-10,7 -20,0' for _ in range(36))+'Z', 'url(#supra)', INK, 1)
    R.seed(4)
    for i in range(23):
        x = X-332+i*30.200; k = i % 6
        if k == 0: s += G(P('M-13,0C-15,-6 -8,-9 0,-9C8,-9 15,-6 13,0C8,3 -8,3 -13,0Z', '#d99a4a')+'<path d="M-7,-6l3,5M0,-7v6M7,-6l-3,5" stroke="#8a5a26" stroke-width="1"/>', x, T+12)
        if k == 1: s += G(P('M-6,0C-11,-9 -4,-14 -3,-22H3C4,-14 11,-9 6,0Z', '#a8452f')+P('M-4,-22q4,-4 8,0l1,-3h-10z', '#c96a4a', INK, .6)+'<path d="M5,-18q8,2 3,10" stroke="#a8452f" stroke-width="2" fill="none"/>', x, T+13)
        if k == 2: s += E(x, T+11, 14, 4, GD, INK, .8)+''.join(C(x+a, T+7-b, 3, c, INK, .5) for a, b, c in ((-6, 0, '#5a2348'), (0, 0, '#a5302a'), (6, 0, '#5a2348'), (-3, 4, '#d9a93e'), (3, 4, '#5a2348')))
        if k == 3: s += E(x, T+11, 16, 4.500, '#f7f0de', INK, .8)+P(f'M{x-12},{T+9}C{x-6},{T+3} {x+5},{T+3} {x+8},{T+8}l6,-4v9l-6,-3C{x+4},{T+13} {x-6},{T+13} {x-12},{T+9}Z', '#9fb0bc', INK, .7)
        if k == 4: s += P(f'M{x-4},{T+13}l1.500,-5h-3v-6h11v6h-3l1.500,5z', GD, INK, .7)
        if k == 5: s += ''.join(E(x+a, T+9-b, 9, 3, '#efd9a0', INK, .6) for a, b in ((0, 0), (1, 3), (0, 6)))
    # квеври с виночерпием и певец с пандури
    for x, y, k in ((226, 372, 1), (272, 380, .86)): s += G(P('M-12,-62C-30,-52 -30,-22 -8,0H8C30,-22 30,-52 12,-62Z', grad('#c9784a', '#7f3f26'))+E(0, -62, 13, 4, '#5a2a1a', INK, .9)+'<path d="M-24,-42C-10,-37 10,-37 24,-42M-25,-34C-10,-29 10,-29 25,-34" stroke="#7a3a22" stroke-width="1.300" fill="none"/>', x, y, k)
    s += G(standing(white, '#8e1f1f', '#8e1f1f', 'low', '#6b3a1e', 'tray'), 172, 376, .98)+G(standing(black, '#efe6d0', '#8e1f1f', 'low', '#1c1412', 'spear'), X-392, 366, .95)+G(standing(grey, '#8e1f1f', '#2a2630', 'low', '#2a1c17', 'spear'), X+398, 366, .95, True)
    s += G(standing(wine, '#efe6d0', '#d8b25c', 'low', ''), 1152, 380, .98, True)+G('<path d="M-6,-62L-52,-96" stroke="#6b3f22" stroke-width="4"/>'+P('M10,-44C-2,-42 -12,-52 -8,-62C0,-66 10,-62 14,-54Z', '#c9853f')+C(2, -54, 2.600, '#3a2418')+'<path d="M8,-50L-50,-95" stroke="#f4ead0" stroke-width=".8"/>', 1150, 380, .98)+G(horse('#e9e2d6', '#a59a8c', '#8f8576', wine), 86, 372, .92)
    M = lambda *a, **k: guest(*a, **k)
    men = [M(wine, '#f0dcaa', '#d8b25c', 'low', '', 1, cup=1), M(black, '#efe6d0', '#8e1f1f', 'low', '#1c1412', 0), M(grey, '#8e1f1f', '#2a2630', 'low', '#cfc6b6', 1, '', 5, cup=1), M(green, '#f0dcaa', '#8e1f1f', 'low', '#6b3a1e', 2), M(white, '#8e1f1f', '#8e1f1f', 'low', '#2a1c17', 1, cup=1), M(black, '#8e1f1f', '#d8b25c', 'low', '#8d8478', 0, '#4a3a30', 4), M(rust, '#f0dcaa', '#1f3a63', 'low', '#1c1412', 1, cup=1), M(blue, '#efe6d0', '#d8b25c', 'low', '', 0), M(wine, '#efe6d0', '#2a2630', 'low', '#5b4a40', 0), M(grey, '#f0dcaa', '#8e1f1f', 'low', '#2a1c17', 1, cup=1), M(green, '#efe6d0', '#d8b25c', 'low', '#cfc6b6', 1, '', 3), M(black, '#8e1f1f', '#8e1f1f', 'low', '#6b3a1e', 0)]
    # последним двум тесно за столом: сидят с краёв на траве
    seats[10:] = [(-366, 24, 1, 0)]
    return s, men, X, Y, seats
# ---------- Казикумух: каменный аул уступами, годекан, бурки
def gaz():
    X, Y = 690, 300; red, blue, green, plum, sand, white, rust, teal = palette(); st = ('#d2c2a2', '#bfae92', '#e0d2b4', '#b0a08a')
    pat('felt', 60, 40, '<rect width="60" height="40" fill="#5b3a2c"/><path d="M0 20c8-14 22-14 30 0s22 14 30 0" stroke="#d9c7a0" stroke-width="5" fill="none"/><path d="M15 32c4-6 10-6 14 0M45 8c4 6 10 6 14 0" stroke="#a5302a" stroke-width="3" fill="none"/>')
    s = f'<rect width="1240" height="400" fill="url(#gold)"/>'+snow(((60, 40, 190), (300, 18, 220), (620, 30, 230), (900, 12, 240), (1180, 36, 200)), 220)+cloud(470, 34, .8)+cloud(1060, 52, .8, True)
    s += G(P('M0,0C-12,-10 -26,-12 -40,-6C-30,-6 -24,-2 -18,4C-10,4 -4,6 0,10C4,6 10,4 18,4C24,-2 30,-6 40,-6C26,-12 12,-10 0,0Z', '#4a3a2e')+P('M-3,8l3,10l3,-10z', '#e9e2d2', INK, .5), 760, 56, .9)
    s += rocks(lambda x: 150+26*math.sin(x*.009+1)+10*math.sin(x*.03), 240, -10, 1250, 18, 9, [('#d8c3a2', '#a8875f'), ('#c9b9ae', '#927a72'), ('#b9c2a4', '#74855f'), ('#dcc4b0', '#a87c66')])
    def sakla(x, y, w, h, c):
        q = P(f'M{x},{y}V{y-h}H{x+w}V{y}Z', grad(c, mix(c, '#5b5044', .4)))+P(f'M{x-4},{y-h}h{w+8}v-5h{-w-8}Z', '#6b4f38', INK, .8)+''.join(f'<rect x="{f(x+i*8)}" y="{y-h}" width="3" height="4" fill="#4a3322"/>' for i in range(int(w/8)))
        R.seed(int(x+y)); q += ''.join(f'<path d="M{f(R.uniform(x+3, x+w-10))},{f(R.uniform(y-h+9, y-2))}h{f(R.uniform(4, 8))}" stroke="#6f665a" stroke-width=".7"/>' for _ in range(int(w*h/130)))
        for i in range(max(1, int(w/26))): u = x+13+i*26; q += P(f'M{u-3.5},{y-h*.38:.0f}v-9h7v9z', '#2f241e', INK, .6)
        return q
    R.seed(31) # уступы: крыша нижнего дома — двор верхнего
    for y, x0, x1, h in ((138, 70, 330, 28), (166, 30, 390, 28), (196, -6, 420, 30), (228, -10, 400, 32), (142, 960, 1190, 28), (170, 940, 1240, 28), (200, 950, 1250, 30), (232, 980, 1250, 32)):
        x = x0
        while x < x1: w = R.choice((38, 46, 54, 62)); s += sakla(x, y+R.choice((-3, 0, 3)), w, h, R.choice(st)); x += w+R.choice((0, 2, 8))
    def tower(x, y, h, w=34): return P(f'M{x-w/2-4},{y}L{x-w/2+3},{y-h}H{x+w/2-3}L{x+w/2+4},{y}Z', grad('#e0d2b4', '#a08c6c'))+''.join(f'<path d="M{x-w/2+3+(j%2)*5+i*11:.0f},{y-8-j*9}h7" stroke="#6f665a" stroke-width=".8"/>' for j in range(int(h/9)-1) for i in range(2))+P(f'M{x-w/2-2},{y-h}h{w+4}v-10h{-w-4}Z', '#a69c8c')+merlons(x-w/2-2, y-h-10, w+4)+''.join(P(f'M{x-2.5},{y-h*t:.0f}v-9h5v9z', '#2f241e', INK, .5) for t in (.3, .55, .8))
    def merlons(x, y, w): return ''.join(P(f'M{f(x+i*w/4)},{y}v-7h{f(w/4-2.500)}v7z', '#b9b0a0', INK, .7) for i in range(4))
    s += tower(196, 140, 112)+tower(1088, 146, 104)+tower(428, 238, 92, 30)
    # мечеть с низким минаретом
    s += sakla(890, 236, 74, 40, '#c9bfac')+P('M868,238V150H884V238Z', grad('#e0d2b4', '#a08c6c'))+P('M864,150h24v-6h-24zM870,144v-12h12v12zM867,132L876,116L885,132Z', '#8f8576', INK, .8)+f'<path d="M876,116v-8" stroke="{GD}" stroke-width="2"/>'
    fl = lambda x: 240+4*math.sin(x*.015); s += land(fl, '#cdbb93', '#96855f', '#5b5244'); R.seed(6)
    for i in range(210): x, y = R.uniform(0, 1240), R.uniform(252, 396); s += E(x, y, R.uniform(7, 17), R.uniform(2.500, 5), R.choice(('#e0d1ac', '#bba97f', '#a5946c', '#d2c29b')), '#7a6c4c', .6)
    s += flowers(260, 262, fl, 11, .6, lambda x, y: 360 < x < 1030)
    # годекан: каменная скамья полукругом
    s += P(f'M{X-258},{Y+34}V{Y-34}H{X+258}V{Y+34}Z', grad('#c4b8a4', '#8f8472'), INK, 1.200); R.seed(8)
    for j in range(5):
        x = X-256+(j % 2)*10
        while x < X+250: w = min(R.uniform(18, 36), X+257-x); s += P(f'M{f(x)},{Y-32+j*13}h{f(w-2)}v11h{f(-w+2)}z', R.choice(st), '#5b5244', .7); x += w
    s += P(f'M{X-264},{Y-34}h528v-7h-528z', '#d3c8b4', INK, 1)
    s += rug(X, Y-2, 180, 262, 92, 'url(#felt)', '#2f2a28')
    s += ''.join(G(P('M-30,2L-27,-13L-8,-16L16,-15L31,-11L33,2C20,6 -20,6 -30,2Z', st[i % 4], INK, .9)+P('M-24,-12C-10,-19 16,-18 28,-11C18,-7 -12,-7 -24,-12Z', ('#e4dac6', '#5b3a2c', '#8d806c')[i % 3], INK, .7), X+x, Y+y, k, fl) for i, (x, y, k, fl) in enumerate(SEATS))
    s += P(f'M{X-52},{Y+10}V{Y-14}H{X+52}V{Y+10}Z', '#d3c8b4', INK, 1)+P(f'M{X-56},{Y-12}C{X-50},{Y-24} {X+50},{Y-24} {X+56},{Y-12}C{X+40},{Y-4} {X-40},{Y-4} {X-56},{Y-12}Z', '#e4dac6', INK, .9)+G(burka('#efe8da', red, '#d9dde0', 'shagw', '#cfc6b6', 1, long=6), X, Y-10, 1.24)
    # очаг с котлом
    s += G(''.join(P(f'M{a},4l5,-9l8,2l2,7z', '#8f8472', INK, .7) for a in (-26, -12, 2, 14))+P('M-13,-6C-9,-20 -3,-14 0,-26C4,-15 10,-19 13,-6Z', '#e08a2c', '#a5302a', 1)+P('M-15,-30C-17,-14 17,-14 15,-30Z', '#2a2422', INK, .8)+'<path d="M-26,2L0,-52L26,2M0,-52v20" stroke="#3a2418" stroke-width="2" fill="none"/>', X, Y+58, .78)
    s += G(standing('#2f2a28', red, '#d9dde0', 'shag', '#1c1412', 'spear'), X-304, Y+58, .98)+G(standing('#6b6a66', '#f0dcaa', '#8e1f1f', 'shagw', '#5b4a40', 'falcon'), X+306, Y+56, .98, True)+G(standing('#4a3a30', '#8e1f1f', '#d9dde0', 'shag', '#6b3a1e', 'spear'), X+352, Y+76, 1, True)
    s += G(horse('#3a2c28', '#1c1412', '#120d0b', red), 206, 372, 1)+G(standing('#7a6a58', '#f0dcaa', '#8e1f1f', 'shag', ''), 306, 384, .94)
    for x, y, c in ((1128, 372, '#f4eee0'), (1164, 358, '#5a4636'), (1196, 378, '#e6dbc5'), (60, 384, '#f4eee0')): s += G(P('M-3,-1v7M3,-1v7M12,-1v7M17,-1v7', 'none', INK, 1.500)+P(smooth([(-7, -4), (-5, -12), (2, -14), (9, -15), (17, -13), (21, -6), (17, 0), (7, 2), (-3, 1)]), c, INK, .7)+P('M18,-11C19,-17 25,-17 28,-12C30,-9 27,-7 24,-8C21,-7 18,-8 18,-11Z', '#3a2a22', INK, .6), x, y, 1.250, x > 1150)
    B = burka; men = [B('#2f2a28', red, '#d9dde0', 'shag', '', 0), B('#8d806c', white, '#8e1f1f', 'turb', '#e4dac6', 1, long=6), B('#2a2624', blue, '#d9dde0', 'shag', '#1c1412', 2), B('#5b4636', sand, '#d9dde0', 'shagw', '#6b3a1e', 0), B('#e4dac6', rust, '#2a2624', 'shag', '#2a1c17', 1), B('#2f2a28', green, '#d9dde0', 'shag', '#8d8478', 0, long=4), B('#6b6a66', red, '#d9dde0', 'shagw', '#1c1412', 2), B('#2a2624', white, '#8e1f1f', 'shag', '#7a4a2a', 1), B('#4a3a30', teal, '#d9dde0', 'turb', '#5b4a40', 0), B('#2f2a28', plum, '#d9dde0', 'shagw', '', 2), B('#8d806c', blue, '#d9dde0', 'shag', '#cfc6b6', 1, long=5), B('#2a2624', sand, '#d9dde0', 'shag', '#1c1412', 0)]
    return s, men, X, Y, SEATS
# ---------- Русский наместник: присутствие в Астрахани, зелёное сукно, карта, голландская печь
def rus():
    X, Y = 700, 300; gr, rd = '#2f5a42', '#b03a2c'; red, blue, green, plum, sand, white, rust, teal = palette()
    pat('damask', 40, 52, '<rect width="40" height="52" fill="#9db59a"/><path d="M20 4c9 9 9 17 0 25-9-8-9-16 0-25zM20 29v12M8 36c6-3 10 0 12 7 2-7 6-10 12-7" stroke="#b9cbb0" stroke-width="2" fill="#a9bfa3"/>'); pat('parq', 44, 22, '<rect width="44" height="22" fill="#b98652"/><path d="M22 0L44 11 22 22 0 11z" fill="#d3a36a" stroke="#7a4f2a" stroke-width=".9"/><path d="M22 5l12 6-12 6-12-6z" fill="#8a5a30" stroke="#7a4f2a" stroke-width=".6"/>')
    pat('delft', 18, 18, '<rect width="18" height="18" fill="#f4f2ea" stroke="#9fb0c4"/><path d="M9 4c4 3 4 7 0 10-4-3-4-7 0-10zM3 9h3M12 9h3" stroke="#2f548c" stroke-width="1.200" fill="none"/>')
    s = '<rect width="1240" height="400" fill="url(#damask)"/>'+f'<rect y="0" width="1240" height="20" fill="#f1ebdc" stroke="{INK}"/><rect y="20" width="1240" height="6" fill="{GD}" stroke="{INK}" stroke-width=".7"/><rect y="214" width="1240" height="38" fill="#efe8d6" stroke="{INK}"/>'+''.join(f'<rect x="{x}" y="220" width="86" height="25" fill="#e3dac2" stroke="{GD}" stroke-width="2"/>' for x in range(-20, 1240, 104))
    s += '<rect y="252" width="1240" height="150" fill="url(#parq)" stroke="#5b3a20"/>'
    for x in (392, 1008): s += f'<rect x="{x-14}" y="26" width="28" height="226" fill="#f4efe2" stroke="{INK}"/>'+''.join(f'<path d="M{x+a},44V236" stroke="#cfc6b0" stroke-width="2"/>' for a in (-6, 0, 6))+P(f'M{x-20},26h40l-5,16h-30z', GD, INK, .9)+P(f'M{x-19},252h38v-12h-38z', '#e3dac2', INK, .9)
    # окна: Волга, снег, корабль
    for x in (478, 922):
        s += f'<rect x="{x-46}" y="52" width="92" height="150" fill="{grad("#cfe0ea", "#f3ead2")}" stroke="{INK}"/>'+P(f'M{x-46},202V166C{x-20},158 {x+20},160 {x+46},166V202Z', '#8fb0c4', INK, .6)+P(f'M{x-46},202v-14c30,-8 60,-6 92,0v14z', '#f7f5ef', '#9fb0c4', .7)
        s += G(P('M-18,0C-14,8 14,8 20,-1Z', '#7a4a28')+'<path d="M0,0v-40M-14,-1v-24" stroke="#3a2418" stroke-width="1.600"/>'+P('M1,-38C14,-30 14,-14 1,-6ZM-13,-24C-4,-18 -4,-8 -13,-4Z', '#fbf7ec', INK, .7), x-4, 166, .9) if x < 700 else P(f'M{x-34},168v-22h16v-8l6,-14l6,14v8h30v22z', '#efe8d6', INK, .8)+P(f'M{x-20},138c-4,-6 4,-12 8,-16c4,4 12,10 8,16z', '#4f8a5c', INK, .7)+f'<path d="M{x-12},122v-9M{x-15},117h6" stroke="{GD}" stroke-width="1.600"/>'
        s += f'<path d="M{x},52V202M{x-46},102h92M{x-46},152h92" stroke="#f4efe2" stroke-width="5"/><rect x="{x-49}" y="49" width="98" height="156" fill="none" stroke="#f4efe2" stroke-width="7"/><rect x="{x-53}" y="45" width="106" height="164" fill="none" stroke="{INK}"/>'
        for d in (-1, 1): s += P(f'M{x+d*2},38C{x+d*26},62 {x+d*40},96 {x+d*50},150L{x+d*48},212H{x+d*66}V38Z', grad('#a5302a', '#6d1a1c'), INK, .9)+f'<path d="M{x+d*42},122h{d*24}" stroke="{GD}" stroke-width="4"/>'
        s += P(f'M{x-68},30h136v16q-11,12 -22.700,0q-11,12 -22.700,0q-11,12 -22.700,0q-11,12 -22.700,0q-11,12 -22.700,0q-11,12 -22.700,0z', '#8e1f1f', GD, 2)
    # парадный портрет императрицы: общий образ, без сходства
    s += f'<rect x="{X-62}" y="34" width="124" height="150" fill="{GD}" stroke="{INK}" stroke-width="1.200"/><rect x="{X-52}" y="44" width="104" height="130" fill="{grad("#4a3a34", "#2a2024")}" stroke="{INK}"/>'+P(f'M{X-44},174C{X-42},138 {X-26},124 {X-14},118L{X+14},118C{X+26},124 {X+42},138 {X+44},174Z', '#d8dfe6')+P(f'M{X-16},119C{X-8},134 {X+8},134 {X+16},119L{X+8},108H{X-8}Z', '#f3d3b4', INK, .7)+P(f'M{X-30},121L{X+26},174H{X+12}L{X-36},130Z', '#4d86c0', INK, .7)+E(X, 92, 15, 19, '#f3d3b4', INK, .8)+P(f'M{X-16},94C{X-24},70 {X-8},62 {X},62C{X+8},62 {X+24},70 {X+16},94C{X+13},82 {X+8},78 {X},78C{X-8},78 {X-13},82 {X-16},94Z', '#8a6a4a')+P(f'M{X-11},68L{X-13},54L{X-6},60L{X},50L{X+6},60L{X+13},54L{X+11},68Z', '#f0cf72', INK, .7)+f'<path d="M{X-7},90h5M{X+2},90h5M{X-3},103q3,2 6,0" stroke="{INK}" stroke-width="1.200" fill="none"/>'
    s += P(f'M{X-30},36C{X-20},22 {X+20},22 {X+30},36Z', '#f0cf72', INK, .9)
    # карта Каспия, печь, часы
    s += f'<rect x="1066" y="44" width="150" height="132" fill="#efdcae" stroke="#6b4526" stroke-width="5"/>'+P('M1128,56C1150,58 1160,72 1154,88C1150,100 1164,112 1168,130C1170,152 1158,168 1140,166C1126,160 1136,140 1130,124C1124,106 1112,98 1114,78C1114,66 1118,58 1128,56Z', '#8fb8c4', '#3d6a80', 1.200)+'<path d="M1074,96c14,-8 26,4 40,-6M1080,130c16,-6 32,2 48,-4M1172,80c10,4 24,-2 36,4M1176,128c10,2 20,-6 32,0" stroke="#a8642c" stroke-width="1.300" fill="none"/>'+''.join(C(a, b, 2.200, '#a5302a', INK, .4) for a, b in ((1112, 70), (1120, 108), (1128, 134), (1150, 162), (1168, 118)))+'<path d="M1190,150l0,18M1181,159h18M1190,150l3,9l-3,9l-3,-9z" stroke="#6b4526" fill="#a5302a"/>'
    s += f'<rect x="196" y="66" width="86" height="194" fill="url(#delft)" stroke="{INK}" stroke-width="1.200"/><rect x="188" y="54" width="102" height="14" fill="#f4f2ea" stroke="{INK}"/><rect x="188" y="250" width="102" height="14" fill="#f4f2ea" stroke="{INK}"/>'+P('M222,240v-26q17,-14 34,0v26z', '#2a2422', '#7a6a58', 2)+P('M228,240c2,-14 8,-8 11,-20c4,10 10,8 11,20z', '#e08a2c', '#a5302a', .8)
    s += P('M330,252V110C330,92 366,92 366,110V252Z', grad('#8a5230', '#5b3320'), INK, 1)+C(348, 118, 13, '#f7f0de', GD, 2.500)+'<path d="M348,118v-9M348,118l6,4" stroke="#2a1a10" stroke-width="1.600"/><rect x="338" y="142" width="20" height="74" fill="#2f1c14" stroke="#e0b65a"/><path d="M348,142v50" stroke="#e0b65a" stroke-width="1.500"/>'+C(348, 196, 6, GD, INK, .7)
    # стулья и стол
    seats = [(-150, 8, .96, 0), (150, 8, .96, 1), (-224, 16, .96, 0), (224, 16, .96, 1), (-298, 26, .96, 0), (298, 26, .96, 1), (-114, 90, 1.020, 0), (114, 90, 1.020, 1), (-188, 90, 1.020, 0), (188, 90, 1.020, 1), (-262, 92, 1.020, 0)]; ch = '#7a3f22'
    s += rug(X, Y-22, 318, 366, 118, 'url(#rug)', '#20345c')
    s += ''.join(G(E(0, 1, 26, 5, '#120c14', o='opacity=".3"')+P('M-24,-66C-27,-50 -23,-36 -20,-27L-16,-27C-19,-38 -21,-52 -19,-66Z', ch, INK, .8)+P('M-20,-62C-22,-50 -20,-40 -17,-32L-13,-33C-16,-42 -17,-52 -16,-62Z', '#a5302a', INK, .6)+''.join(P(f'M{a},-28l1,28h3.500l1,-28z', ch, INK, .7) for a in (-20, 14))+P('M-22,-31C-10,-36 12,-36 22,-31V-25H-22Z', '#a5302a', INK, .8), X+x, Y+y, k, fl) for x, y, k, fl in seats)
    s += G(cut(chaired(gr, rd, '#efe6d2', 'wig', pose=2), -26), X-6, Y+26, 1.3)+f'<path d="M{X-27},{Y-46}L{X+13},{Y-14}" stroke="#4d86c0" stroke-width="6"/>'+C(X+2, Y-24, 4.500, '#f0cf72', INK, .8)
    s += P(f'M{X-92},{Y-12}H{X+92}L{X+106},{Y+8}H{X-106}Z', '#3f7a58', INK, 1)+P(f'M{X-106},{Y+8}H{X+106}V{Y+46}H{X-106}Z', grad('#2f6a48', '#1c4530'), INK, 1)+f'<path d="M{X-106},{Y+42}H{X+106}" stroke="{GD}" stroke-width="5" stroke-dasharray="2 2"/>'
    s += P(f'M{X-70},{Y+2}l8,-10h34l-4,10z', '#fbf7ec', INK, .7)+P(f'M{X+34},{Y+3}l4,-11h30l4,11z', '#fbf7ec', INK, .7)+f'<path d="M{X-58},{Y-5}h22M{X-60},{Y-1}h22M{X+40},{Y-5}h22M{X+40},{Y-1}h24" stroke="#6b5236" stroke-width=".7"/>'+P(f'M{X+8},{Y+2}v-9h14v9z', '#8fa0b0', INK, .7)+f'<path d="M{X+15},{Y-7}C{X+20},{Y-24} {X+28},{Y-34} {X+34},{Y-38}" stroke="#f7f5ef" stroke-width="3" fill="none"/>'+''.join(f'<rect x="{X+a}" y="{Y-24}" width="4" height="20" fill="#f7f0de" stroke="{INK}" stroke-width=".6"/>'+P(f'M{X+a},{Y-25}q2,-7 2,-9q3,5 2,9z', '#f0b040', '#a5302a', .5)+P(f'M{X+a-5},{Y-4}h14l-3,5h-8z', GD, INK, .6) for a in (-86, 80))
    # часовой, гонец, горский посол с толмачом
    s += G(officer(gr, rd, '#efe6d2', 'tri', 'gun'), 312, Y+66, 1.020)+G(officer(gr, rd, '#efe6d2', 'tri', 'gun'), 1088, Y+66, 1.020, True)
    s += G(standing(red, '#f0dcaa', '#1f3a63', 'pap', '#2a1c17'), 1146, Y+80, 1, True)+G(standing('#2f2a28', white, '#d9dde0', 'shag', '#6b3a1e'), 1198, Y+88, 1.020, True)+G(officer('#2f4a7a', rd, '#e9d9a8', 'wig'), 244, Y+84, 1)+G(P('M-40,0V-34C-40,-46 40,-46 40,-34V0Z', '#6b3f22')+f'<path d="M-40,-30H40M-24,-42V0M24,-42V0" stroke="{GD}" stroke-width="3"/>'+P('M-5,-32h10v9q-5,5 -10,0z', GD, INK, .7), 160, Y+84, .9)
    A = chaired; men = [A(gr, rd, '#efe6d2', 'wig'), A('#2f4a7a', rd, '#e9d9a8', 'wig', pose=1), A(gr, rd, '#c94a36', 'tri', pose=2), A('#6b2a3a', GD, '#e9d9a8', 'wig'), A(gr, '#efe6d2', '#efe6d2', 'tri', pose=1), A('#4a4038', '#8f8576', '#cfc2a4', 'wig', pose=0), A('#2f4a7a', rd, '#efe6d2', 'tri', pose=2), A('#9a7a3a', '#6b2a3a', '#efe6d2', 'wig', pose=1), A('#8e2f27', '#24406c', '#e9c95e', 'pap', '#e9bd92', 0, beard='#3a2a20'), A(gr, rd, '#efe6d2', 'wig', pose=2), A('#3a3a4a', '#8f8576', '#efe6d2', 'wig', pose=1), A('#5a6a4a', rd, '#efe6d2', 'tri', pose=0)]
    return s, men, X, Y, seats
if __name__ == '__main__':
    out = os.path.dirname(os.path.abspath(__file__))+'/out/'
    for c in sys.argv[1:] or ('shr', 'geo', 'gaz', 'rus'):
        m.DEF.clear(); setup(); bg, men, X, Y, seats = globals()[c](); sv = wrap(bg)
        for n, t in ((f'scene_{c}.svg', sv), (f'men_{c}_w.svg', sheet(men, '#fff')), (f'men_{c}_b.svg', sheet(men, '#000'))): open(out+n, 'w').write(t); print(n, len(t)//1024, 'KB')
        m.meta(c, X, Y, [[*q[:3], int(q[3])] for q in seats])
