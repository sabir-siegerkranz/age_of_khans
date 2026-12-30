"""Маленькие миниатюры построек для книги: одна вещь в кадре, крупно, узнаётся на 64 точках.  python3 mini_bina.py -> out/bina/*.svg"""
import mini as m, math, os
from mini import *
from mini_divan import camel
S1, S2, RED, BLU, GRN, SAND = '#ecd3a2', '#c79a62', '#a5302a', '#2b4f8e', '#2f5f45', '#f3e3bd'
W_ = 1.3
def p(d, c='none', w=W_, st=INK, o=''): return P(d, c, st, w, o)
def box(x0, y0, x1, y1, c, w=W_): return p(f'M{x0},{y0}H{x1}V{y1}H{x0}Z', c, w)
def wall(x0, y0, x1, y1): return box(x0, y0, x1, y1, grad(S1, S2))
def arch(x, y, w, h, c, rim=None, w_=W_): return p(f'M{x-w/2},{y}V{y-h*.6}C{x-w/2},{y-h*.86} {x-w*.14},{y-h*.88} {x},{y-h}C{x+w*.14},{y-h*.88} {x+w/2},{y-h*.86} {x+w/2},{y-h*.6}V{y}Z', c, w_, rim or INK)
def merl(x0, x1, y, w=8, h=8, c=S1): n = round((x1-x0)/w); w = (x1-x0)/n; return ''.join(p(f'M{f(x0+i*w+.8)},{y}v{-h+2.500}l{f(w/2-.8)},-3l{f(w/2-.8)},3v{h-2.500}Z', c, 1) for i in range(n))
def dome(x, y, w, h, a='#4f9cc0', b='#1e4f82'): return p(f'M{x-w*.42},{y}C{x-w*.62},{y-h*.45} {x-w*.2},{y-h*.66} {x},{y-h}C{x+w*.2},{y-h*.66} {x+w*.62},{y-h*.45} {x+w*.42},{y}Z', grad(a, b))+f'<path d="M{x-w*.24},{y-3}C{x-w*.36},{y-h*.4} {x-w*.12},{y-h*.58} {x-w*.04},{y-h*.74}" stroke="#fff" stroke-width="1.300" opacity=".45" fill="none"/><path d="M{x},{y-h}v-7" stroke="#8f6420" stroke-width="2"/>'+C(x, y-h-3, 1.900, '#e8bf5c', INK, .8)
def sky(k='gold'): return '<rect width="96" height="96" fill="%s"/>' % {'gold': 'url(#gold)', 'pink': grad('#e9cdc6', '#dba99b'), 'blue': grad('#a9c8cf', '#dfe0c4'), 'night': grad('#1b356b', '#34599a'), 'sand': grad('#f0dcae', '#e0bd7d')}[k]
def ground(y=78, a='#4f7f52', b='#214a37'): return p(f'M-3,{y}C20,{y-4} 38,{y+2} 56,{y-1}C74,{y-4} 86,{y+1} 99,{y-1}V99H-3Z', grad(a, b))
def flag(x, y, h, c, k=1): return f'<path d="M{x},{y}V{y-h}" stroke="{INK}" stroke-width="1.700"/>'+p(f'M{x},{y-h}q{7*k},-3 {13*k},1q-{3*k},4 0,8q-{6*k},-3 {-13*k},0Z', c, 1)
def pile(x, y, r, c, n=3):
    s = ''
    for j in range(n):
        for i in range(n-j): s += C(x+(i-(n-j-1)/2)*r*1.9, y-j*r*1.55, r, c, INK, .9)
    return s
def bazaar():
    s = sky('pink')+box(-3, 74, 99, 99, grad('#d8b27c', '#b3834e'))
    s += box(10, 34, 86, 72, grad('#5b3222', '#341a12'))
    for i, (c, h) in enumerate(((BLU, 20), (GRN, 24), ('#d08a2c', 18), ('#7a2f5e', 23))): s += box(17+i*16.500, 62-h, 28.500+i*16.500, 64, c, 1.100)+f'<path d="M{20+i*16.500},{62-h+5}h5.500M{20+i*16.500},{62-h+10}h5.500" stroke="#f0dca0" stroke-width="1.300"/>'
    s += p('M6,64H90L86,86H10Z', grad('#a8683a', '#7a4524'))
    s += pile(21, 60, 4.200, '#c93a2b')+pile(48, 60, 4.200, '#f0c341')+pile(75, 60, 4.200, '#6d9a3c')
    n = 7; w = 88/n
    for i in range(n): x = 4+i*w; s += p(f'M{f(x+(48-x)*.12)},12H{f(x+w+(48-x-w)*.12)}L{f(x+w)},34a{f(w/2)},6 0 0 1 {f(-w)},0Z', RED if i % 2 == 0 else '#f7ecd0', 1.200)
    return s+f'<path d="M6,36V86M90,36V86" stroke="{INK}" stroke-width="3.600"/><path d="M6,36V86M90,36V86" stroke="#b8803f" stroke-width="1.700"/>'
def karvan():
    s = sky()+wall(4, 26, 92, 80)+merl(4, 92, 26, 11, 9)+wall(26, 12, 70, 80)+merl(26, 70, 12, 11, 8)
    s += arch(48, 80, 34, 56, BLU, '#e2b851', 2)+arch(48, 80, 27, 48, '#341a12')
    for x in (15, 81): s += arch(x, 56, 11, 20, '#5b3222')
    s += ground(80, '#d9b27a', '#b98a52')
    return s+G(camel('#cf9c60', '#7d5630', RED), 45, 88, .62)
def mescid():
    s = sky('gold')
    for x in (13, 83): s += p(f'M{x-6},80L{x-4.500},22H{x+4.500}L{x+6},80Z', grad(S1, S2))+''.join(f'<path d="M{x-5},{y}l10,-4" stroke="{c}" stroke-width="3"/>' for y, c in ((70, BLU), (60, '#2f8f8a'), (50, BLU), (40, '#2f8f8a')))+box(x-7.500, 18, x+7.500, 24, '#f6e7c0')+box(x-4, 11, x+4, 18, S1)+p(f'M{x-5},11L{x},0L{x+5},11Z', grad('#4f9cc0', '#1e4f82'))
    s += dome(48, 44, 48, 34)+box(28, 42, 68, 50, '#2f8f8a')+wall(22, 50, 74, 80)+arch(48, 80, 26, 30, BLU, '#e2b851', 2)+arch(48, 80, 17, 22, '#341a12')
    for x in (29, 67): s += arch(x, 74, 8, 16, '#2f8f8a')
    return s+ground(80)
def medrese():
    s = sky('blue')+wall(3, 40, 93, 82)
    for y in (60, 80):
        for x in (12, 84): s += arch(x, y, 13, 17, '#5b3222')
    s += box(20, 8, 76, 82, grad('#2f6fa8', '#1d3f78'))+arch(48, 82, 46, 68, '#f3e3bd', '#e2b851', 2.400)
    s += G(seated(ROBE, '#f3e3bd', RED, 'turb', '#8c8378', 2), 45, 82, .62)
    s += box(3, 82, 93, 99, grad('#c9584a', '#7e211f'), 1.400)
    return s+p('M58,76l10,-12l8,5l7,-7l-3,14Z', '#8a5a34')+p('M59,66C64,60 69,61 72,65C76,60 82,58 87,61L86,70C81,68 76,69 72,73C69,69 64,68 60,73Z', '#fdf6e2')+'<path d="M63,66q4,-2 7,1M75,67q4,-3 8,-2" stroke="#6b5236" stroke-width="1"/>'
def qala():
    s = sky('pink')+flag(48, 24, 20, RED, 1.200)+wall(8, 46, 88, 80)+merl(8, 88, 46, 10, 9)
    s += wall(32, 26, 64, 80)+merl(29, 67, 26, 9.500, 9)
    for x in (13, 83): s += p(f'M{x-14},82L{x-11},38H{x+11}L{x+14},82Z', grad(S1, S2))+box(x-13, 33, x+13, 39, '#8e2f27')+merl(x-13, x+13, 33, 8.700, 9)+arch(x, 62, 6, 12, '#341a12')
    s += ''.join(f'<path d="M{x},{y}h6" stroke="#9a7444" stroke-width="1.100"/>' for x, y in ((34, 42), (55, 48), (28, 58), (62, 66), (6, 70), (80, 74), (12, 50), (82, 48)))
    return s+arch(48, 81, 20, 34, '#341a12', '#5b3a20', 2)+'<path d="M42,80V58M48,80V50M54,80V58M39,66H57M39,73H57" stroke="#b8803f" stroke-width="1.300"/>'+p('M-3,82C20,76 30,82 48,81C66,82 78,77 99,82V99H-3Z', grad('#b98f7a', '#7d5a5c'))
def arx():
    s = sky('blue')+p('M-3,40C20,28 40,34 56,30C74,26 88,32 99,28V60H-3Z', grad('#caa7bd', '#9a7ba0'))
    s += p('M-3,42C30,36 66,38 99,40V99H-3Z', grad('#7fae58', '#3e7a45'))
    for a, b, c in ((8, 58, 0), (6, 74, 2), (10, 90, 4)):
        for i in range(4-(c > 2)): s += f'<path d="M{a+i*9-c},{b}v-9" stroke="#8f6420" stroke-width="1.300"/>'+E(a+i*9-c, b-10, 2.300, 4.500, '#f0c341', INK, .8)
    for x, y in ((78, 56), (88, 70), (80, 88)): s += C(x, y, 6.500, '#2f6a3c', INK, 1)+C(x-2, y-1, 1.500, '#e0452f')+C(x+3, y+2, 1.500, '#e0452f')+C(x+1, y-4, 1.500, '#e0452f')
    r = 'M50,36C40,44 66,52 56,62C44,72 34,76 40,99H72C64,84 70,76 74,66C78,54 54,48 60,36Z'
    s += p(r, '#c79a62', 1.300)+p('M52,36C44,45 70,52 60,63C49,73 41,80 46,99H66C60,84 65,76 69,66C74,54 51,48 57,36Z', grad('#7fc4e0', '#2b6fae'), 1.100)
    return s+'<path d="M58,50q5,5 4,11M55,74q-4,6 -3,14M61,72q-3,7 -2,14" stroke="#fff" stroke-width="1.700" fill="none" opacity=".85"/>'+G(cypress(0, 0, 32, 5.500), 20, 38)+G(cypress(0, 0, 26, 4.500), 31, 37)
def tovle():
    s = sky('gold')+box(6, 30, 90, 84, grad('#7a4524', '#4a2616'))+''.join(f'<path d="M{x},32V82" stroke="#341a12" stroke-width="1.200"/>' for x in range(16, 90, 10))
    s += p('M0,32L14,10H82L96,32Z', grad('#e6bd5a', '#b98434'))+''.join(f'<path d="M{x},{y}l-3,7" stroke="#8f6420" stroke-width="1.200"/>' for y in (13, 21) for x in range(18, 86, 8))
    s += ground(82, '#d9b27a', '#b98a52')+G(horse('#f4efe2', '#b9ab98', '#4a3a30', SADDLE), 44, 91, .60)
    return s+p('M74,92C72,80 80,76 86,78C94,76 98,84 96,93Z', '#e8c052', 1.200)+'<path d="M80,82l-2,8M86,81v9M91,83l1,7" stroke="#8f6420" stroke-width="1.200"/>'
def emal():
    s = sky('sand')+box(-3, 80, 99, 99, grad('#9a5d34', '#6f3c20'))
    s += box(18, 12, 78, 76, '#f7ecd0', 1.200)+''.join(f'<path d="M{x},12V42" stroke="#a99a80" stroke-width="1"/>' for x in range(22, 78, 4))
    s += box(18, 38, 78, 76, 'url(#rugb)', 1.400)+p('M48,42L62,57L48,72L34,57Z', '#20345c', 1.300, '#f0c96a')+p('M48,49L55,57L48,65L41,57Z', '#c93a2b', 1.300, '#f0c96a')
    s += ''.join(p(f'M{x},38v38h4v-38Z', '#20345c', .8, '#e2b851') for x in (20, 72))
    for x in (8, 80): s += box(x, 6, x+8, 86, grad('#b8803f', '#7a4a22'))
    for y in (8, 74): s += box(4, y, 92, y+7, grad('#c99350', '#8a5528'))
    return s+C(12, 90, 6, '#c93a2b', INK, 1.200)+C(26, 91, 5.500, BLU, INK, 1.200)+C(39, 91, 5, '#f0c341', INK, 1.200)+'<path d="M8,89q4,-3 8,1M22,90q4,-3 8,1" stroke="#fff" stroke-width="1" opacity=".6" fill="none"/>'
def divan():
    s = sky('blue')+cypress(8, 78, 58, 7)+cypress(88, 78, 58, 7)+box(14, 30, 82, 80, SAND)
    s += p('M4,32L20,12H76L92,32Z', grad('#c9584a', '#7e211f'))+f'<path d="M6,32H90" stroke="#e2b851" stroke-width="3"/><path d="M4,34H92" stroke="{INK}" stroke-width="1.200"/>'
    cs = ('#c93a2b', '#2b6fae', '#f0c341', '#3f8a54')
    s += box(28, 38, 68, 60, '#5b3222')
    for i in range(6):
        for j in range(3): s += p(f'M{f(29.500+i*6.200+2.800)},{40+j*6.400}l2.800,2.900l-2.800,2.900l-2.800,-2.900Z', cs[(i+j*2) % 4], .7)
    for x in (21, 75): s += arch(x, 58, 9, 18, BLU, '#e2b851', 1.600)
    for x in (21, 75): s += arch(x, 80, 9, 16, '#5b3222')
    return s+arch(48, 80, 20, 18, '#341a12', '#e2b851', 2)+ground(80)+p('M40,80h16l6,18h-28Z', 'url(#rugb)', 1.200)
def kitab():
    s = sky('night')+box(-3, 84, 99, 99, grad('#9a5d34', '#6f3c20'))+box(5, 4, 91, 86, grad('#b8803f', '#7a4a22'))+arch(48, 84, 76, 78, '#341a12', '#e2b851', 2)
    m.R.seed(5); cs = (RED, BLU, '#d9a93e', GRN, '#7a2f5e', '#f3e3bd')
    for y, x0, x1 in ((40, 24, 72), (61, 13, 83), (82, 13, 83)):
        x = x0
        while x < x1-4:
            w = m.R.choice((5, 6, 7)); h = m.R.choice((12, 14, 16)); c = m.R.choice(cs); s += box(x, y-h, x+w, y, c, 1)+f'<path d="M{x+1},{y-h+4}h{w-2}M{x+1},{y-4}h{w-2}" stroke="#f0c96a" stroke-width="1.200"/>'; x += w
        s += box(x0-3, y, x1+3, y+4, '#c99350', 1)
    return s+p('M24,92C32,82 42,83 48,88C54,83 64,82 72,92L70,97C62,91 54,91 48,96C42,91 34,91 26,97Z', '#fdf6e2')+'<path d="M31,90q8,-4 14,1M52,91q7,-5 14,-1" stroke="#6b5236" stroke-width="1.100"/>'
def sikke():
    s = sky('night')+box(-3, 82, 99, 99, grad('#9a5d34', '#6f3c20'))
    au = grad('#fbe08a', '#cf9630')
    for x, n in ((14, 5), (30, 3), (82, 6), (66, 3)):
        for i in range(n): s += p(f'M{x-10},{84-i*6}v5a10,3.500 0 0 0 20,0v-5Z', '#cf9630', 1)+E(x, 84-i*6, 10, 3.500, '#fbe08a', INK, 1)
    s += C(48, 38, 31, au, INK, 1.600)+C(48, 38, 25.500, 'none', '#8f6420', 1.500)+''.join(C(48+28.200*math.cos(a*math.pi/12), 38+28.200*math.sin(a*math.pi/12), 1.200, '#8f6420') for a in range(24))
    s += ''.join(f'<g transform="translate(48 38) rotate({a})">'+p('M0,-8C6,-13 5,-19 0,-23C-5,-19 -6,-13 0,-8Z', '#b5722a' if a % 60 else '#a5302a', 1.100)+'</g>' for a in range(0, 360, 30))+C(48, 38, 9, '#fbe08a', '#6b3f14', 1.600)+C(48, 38, 3.500, '#a5302a', '#6b3f14', 1)
    return s+box(38, 80, 58, 92, '#8b949b')+p('M34,74H64L58,82H40Z', grad('#c3cbd1', '#7c868e'))
def qosun():
    s = sky('sand')+p('M8,82L14,48C26,40 40,26 46,14C52,26 66,40 78,48L84,82Z', grad('#c9584a', '#8a2622'))+p('M46,14C44,30 36,44 34,82H58C56,44 48,30 46,14Z', '#f3e3bd')+p('M46,34C42,50 40,62 40,82H52C52,62 50,50 46,34Z', '#341a12')
    s += p('M12,50C24,54 36,52 46,48C56,52 68,54 80,50L79,57C66,60 56,58 46,55C36,58 26,60 13,57Z', '#e2b851')+flag(46, 14, 12, GRN, 1)+ground(82)
    for a in (-15, 0, 15): s += f'<g transform="translate(77 92) rotate({a})"><path d="M0,2V-62" stroke="{INK}" stroke-width="3.600"/><path d="M0,2V-24" stroke="#b06a34" stroke-width="2.200"/><path d="M0,-24V-52" stroke="#b9c2c8" stroke-width="2"/><path d="M0,-52V-63" stroke="#eef0f0" stroke-width="1.300"/></g>'
    return s+f'<path d="M69,62h16" stroke="#8d2b22" stroke-width="3"/>'+box(8, 78, 28, 92, RED)+E(18, 78, 10, 3.500, '#f7ecd0', INK, 1.300)+'<path d="M9,82l5,9l4,-9l5,9l4,-9" stroke="#f0c96a" stroke-width="1.400" fill="none"/>'
def liman():
    s = sky('gold')+f'<path d="M46,74V8" stroke="{INK}" stroke-width="3.600"/><path d="M46,74V8" stroke="#b8803f" stroke-width="1.700"/>'+p('M50,16C74,18 82,40 76,60C68,56 58,56 50,58C58,44 58,30 50,16Z', '#fbf3dc')+p('M42,20C24,26 14,42 12,58C22,54 34,55 42,58C38,46 38,32 42,20Z', RED)+p('M46,6q9,-3 16,2q-7,1 -16,4Z', GRN, 1)
    s += p('M8,62C24,68 70,68 92,56C90,72 82,84 74,86H24C16,82 10,74 8,62Z', grad('#a8683a', '#6f3c20'))+'<path d="M11,69C30,75 70,74 89,64" stroke="#e2b851" stroke-width="2.200" fill="none"/>'+''.join(C(x, 77, 2, '#341a12') for x in (32, 44, 56, 68))
    w = lambda y, c, k: p(f'M-6,{y}'+''.join('q6,-7 12,0' for _ in range(9))+'V99H-6Z', c, 1.200, k)
    return s+w(83, '#5fa9cf', '#1b3f74')+w(91, '#2b6fae', '#dff0f4')
def ecnebi():
    s = sky('blue')+box(-3, 84, 99, 99, grad('#c9b48c', '#9c8258'))
    s += p('M14,84V38H20V30H27V22H34V14H50V22H57V30H64V38H70V84Z', grad('#c96a50', '#93392c'))+p('M34,14H50V9H34Z', SAND)
    for y in (30, 48): s += ''.join(box(x, y, x+9, y+12, '#f3efe0', 1.300)+f'<path d="M{x+4.500},{y}v12M{x},{y+6}h9" stroke="#2b4f8e" stroke-width="1.300"/>' for x in ((37.500,) if y == 30 else (20, 37.500, 55)))
    s += box(36, 66, 48, 84, GRN)+box(20, 68, 31, 80, '#f3efe0')+box(53, 68, 64, 80, '#f3efe0')
    s += f'<path d="M80,88V18" stroke="{INK}" stroke-width="2.200"/>'+p('M80,18h15l-4,9l4,9h-15z', '#f7f0de', 1.200)+'<path d="M81,24.500h11.500M81,29.500h11.500" stroke="#2f5f45" stroke-width="2.600"/>'  # вымысел, ничей флаг
    s += p('M74,92L76,68C77,62 87,62 88,68L90,92Z', '#24406c')+C(82, 58, 5, '#efc9a0', INK, 1.100)+p('M72,55C76,50 88,50 92,55C88,57 76,57 72,55Z', '#231a16', 1)+'<path d="M82,65V84" stroke="#f0c96a" stroke-width="1.800" stroke-dasharray="1.800 2.600"/>'
    return s
def kilse():
    s = sky('pink')+p('M-3,82C10,60 24,56 38,60C60,52 84,58 99,76V99H-3Z', grad('#b7a5c9', '#8a78a5'))
    s += p('M34,30V44H62V30Z', grad(S1, S2))+''.join(arch(x, 43, 5, 11, '#341a12', w_=1) for x in (39, 48, 57))+p('M30,31L48,6L66,31Z', grad('#c96a50', '#8a3226'))+f'<path d="M48,6V-3M44.500,1h7" stroke="{INK}" stroke-width="2.400"/>'.replace('V-3', 'V-4')
    s = s.replace('M48,6V-4M44.5', 'M48,6V-4M44.5')
    s += p('M12,82V56L30,44H66L84,56V82Z', grad(S1, S2))+p('M8,58L30,42H66L88,58L84,60L66,48H30L12,60Z', '#a5402f')+p('M30,82V60L48,46L66,60V82Z', grad('#f3e3bd', S2))+arch(48, 82, 15, 23, '#341a12', '#8f6420', 1.800)
    for x in (21, 75): s += arch(x, 74, 6, 14, '#341a12')
    return s.replace('translate', 'translate')+ground(82)
def xurul():
    s = sky('blue')+box(18, 52, 78, 82, grad('#f7ecd0', '#dcb988'))
    for y, w, h in ((52, 43, 13), (34, 31, 12), (18, 19, 11)): s += (box(48-w*.6, y-2, 48+w*.6, y+1, RED) if y < 50 else '')+p(f'M{48-w},{y}C{48-w*.8},{y-3} {48-w*.6},{y-h+2} {48-w*.5},{y-h}H{48+w*.5}C{48+w*.6},{y-h+2} {48+w*.8},{y-3} {48+w},{y}q-4,2 -8,1H{48-w+8}q-4,1 -8,-1Z', grad('#f0c341', '#c1812a'))+(box(48-w*.42, y-h-5, 48+w*.42, y-h, RED) if y > 20 else '')
    s += f'<path d="M48,7V-1" stroke="{INK}" stroke-width="3"/>'+C(48, 4, 3, '#fbe08a', INK, 1)
    for x in (22, 34, 58, 70): s += box(x, 56, x+5, 82, RED, 1.100)
    return s+box(41, 62, 55, 82, '#341a12')+ground(82, '#a9b96a', '#6b8a48')
ALL = [('farm', 'Irrigation Ditches', arx), ('market', 'Bazaar', bazaar), ('market2', 'Caravanserai', karvan), ('works', 'Workshops', emal), ('fort', 'Fortress', qala), ('barracks', 'Muster Field', qosun), ('stable', 'Pastures', tovle), ('faith', 'Mosque', mescid), ('faith_ch', 'Church', kilse), ('faith_bu', 'Khurul', xurul), ('school', 'Madrasa', medrese), ('court', 'Divankhana', divan), ('lib', 'Library', kitab), ('mint', 'Mint', sikke), ('port', 'Harbour', liman), ('mission', 'Foreign Quarter', ecnebi)]
LOW = {'faith': (.9, 'gold', '#4f7f52', '#214a37'), 'faith_ch': (.88, 'pink', '#4f7f52', '#214a37'), 'faith_bu': (.92, 'blue', '#a9b96a', '#6b8a48')}
def TALL(s): return s[s.index('/>')+2:]  # без неба
if __name__ == '__main__':
    O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'bina'); os.makedirs(O, exist_ok=True)
    for k, _, fn in ALL:
        del m.DEF[:]; setup(); m.R.seed(1748); ROBE = cloth('robe1', '#2f5f45', '#e6c676', 9, 'ros'); SADDLE = cloth('cloth1', '#9e2620', '#e9c25c', 13, 'bud')
        m.DEF.append('<pattern id="rugb" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#9e2620"/><path d="M4,1L7,4L4,7L1,4Z" fill="#e2b851"/></pattern>'); s = fn()
        if k in LOW: t = LOW[k]; s = sky(t[1])+(ground(82, *t[2:]) if len(t) > 2 else '')+f'<g transform="translate({48-48*t[0]:.2f} {96-96*t[0]:.2f}) scale({t[0]})">{TALL(s)}</g>'
        open(f'{O}/{k}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96"><defs>{"".join(m.DEF)}<clipPath id="fr"><rect width="96" height="96"/></clipPath></defs><g clip-path="url(#fr)">{s}</g></svg>')
