"""Шесть миниатюр для окна события, стоячий лист: двор, вера, торговля, война, природа, послы.  python3 mini_hadise.py [имя ...] -> out/ev_*.svg"""
import mini as m, math, os, sys
from mini import *
from scenes import officer, cut
from mini_divan import camel, chest, sack, scales, book
from mini_city import house, minaret, merl, tower, bricks, BR, BR2
from mini_city4 import gate, wall, sheep
W, H = 340, 470
GOLD = '#e0b65a'
def ground(fn, a, b, st): return P(f'M-4,{H+4}L-4,{f(fn(-4))}'+' '.join(f'L{x},{f(fn(x))}' for x in range(-4, W+9, 8))+f'L{W+4},{H+4}Z', grad(a, b), st, 1)
def flowers(n, y0, y1, seed, skip=lambda x, y: False, k=.85):
    m.R.seed(seed); u = []; s = ''
    for i in range(n):
        x, y = m.R.uniform(6, W-6), m.R.uniform(y0, y1)
        if not skip(x, y) and all((x-a)**2+((y-b)*1.4)**2 > 700 for a, b in u): u.append((x, y))
    for x, y in sorted(u, key=lambda q: q[1]): s += tuft(x, y, k)
    return s
def arch(x, w, y0, y1, fill, st=GOLD): h = y1-y0; d = f'M{x-w},{y1}V{y0+h*.36:.0f}C{x-w},{y0+h*.16:.0f} {x-w*.3:.0f},{y0+h*.12:.0f} {x},{y0}C{x+w*.3:.0f},{y0+h*.12:.0f} {x+w},{y0+h*.16:.0f} {x+w},{y0+h*.36:.0f}V{y1}Z'; return P(d, fill, st, 5)+P(d, 'none', INK, 1)
def carpet(x, y, w, h, field='url(#rug)', b='#1f3a63'): return P(f'M{x-w},{y+h}L{x-w*.86},{y}H{x+w*.86}L{x+w},{y+h}Z', b, GOLD, 2.500)+P(f'M{x-w+16},{y+h-9}L{x-w*.86+12},{y+8}H{x+w*.86-12}L{x+w-16},{y+h-9}Z', field, GOLD, 1.200)
def pats():
    pat('tile', 24, 24, '<rect width="24" height="24" fill="#1f6f8e"/><path d="M12 1l3 6 6-1-3 6 3 6-6-1-3 6-3-6-6 1 3-6-3-6 6 1z" fill="#f2e3ba" stroke="#123c55" stroke-width=".8"/><circle cx="12" cy="12" r="3" fill="#c8923f"/>', 'scale(.8)')
    pat('wall', 46, 46, '<rect width="46" height="46" fill="#efdcb4"/><path d="M23 5c5 6 5 11 0 16c-5-5-5-10 0-16zM23 21v9M23 30q-7-1-8-7M23 30q7-1 8-7" fill="none" stroke="#d3b076" stroke-width="1.300"/>', 'scale(.8)')
    pat('shebeke', 14, 14, '<rect width="14" height="14" fill="#c9852f"/><path d="M7 0l7 7-7 7-7-7z" fill="#a5302a"/><path d="M7 3.500l3.500 3.500L7 10.500 3.500 7z" fill="#2f6f9a"/><path d="M7 0l7 7-7 7-7-7zM7 0v3.500M7 10.500V14M0 7h3.500M10.500 7H14" stroke="#4a2a18" stroke-width="1.100" fill="none"/>')
    pat('floor', 34, 15, '<rect width="34" height="15" fill="#c98f5c"/><path d="M17 0L34 7.500 17 15 0 7.500z" fill="#b87b48" stroke="#7a4a28" stroke-width=".7"/>'); cloth('king', '#f1e0b6', '#b5322b', 11, 'ros')
def rider(h, robe, inner, sash, hat_, beard, arm='', flip=False):
    """конник: лошадь, пола халата поверх седла, сапог в стремени, стан и голова"""
    s = h+P('M-22,-86C-26,-70 -20,-56 -8,-50C4,-50 12,-54 16,-62C20,-72 16,-84 10,-90Z', robe)+P('M-2,-60L0,-40L-4,-34L10,-33L9,-38L8,-60Z', '#3a2a22', INK, .7)+'<path d="M-6,-32h18" stroke="#e0b65a" stroke-width="2"/>'
    s += G(cut(seated(robe, inner, sash, hat_, beard, 1 if arm in ('point', 'sabre') else 0), -29), -6, -56, .96)
    if arm == 'spear': s += '<path d="M34,-150L-2,-34" stroke="#3a2418" stroke-width="3"/><path d="M34,-150L-2,-34" stroke="#b8803f" stroke-width="1.600"/>'+P('M41,-172L39,-150L30,-153Z', '#dfe3e6')+P('M33,-146l20,-2l-8,7l7,8l-22,-1z', '#a5302a', INK, .6)
    if arm == 'sabre': s += P('M36,-111C50,-122 58,-138 56,-156C50,-140 42,-126 32,-116Z', '#e4e8ea', INK, .7)+'<path d="M30,-117l9,8" stroke="#e0b65a" stroke-width="2.600"/>'
    return G(s, 0, 0, 1, flip)
def dvor():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="url(#wall)"/><rect x="-2" y="-2" width="{W+4}" height="20" fill="#143f66" stroke="{INK}"/>'+''.join(C(x, 9, 3, '#e6c676', INK, .5) for x in range(10, W, 18))
    s += f'<rect x="-2" y="150" width="{W+4}" height="72" fill="url(#tile)" stroke="{INK}"/><rect x="-2" y="144" width="{W+4}" height="6" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/>'
    for x in (42, 298): # окна в сад
        m.DEF.append(f'<clipPath id="w{x}"><path d="M{x-24},134V74C{x-24},56 {x-8},52 {x},40C{x+8},52 {x+24},56 {x+24},74V134Z"/></clipPath>'); s += arch(x, 27, 36, 136, '#dcb55c')+f'<g clip-path="url(#w{x})">'+rocks(lambda q: 96+5*math.sin(q*.1), 134, x-28, x+30, 9, x)+f'<rect x="{x-30}" y="122" width="60" height="14" fill="#4f7d58" stroke="{INK}"/>'+cypress(x-8, 130, 64, 10)+cypress(x+12, 130, 48, 8)+'</g>'
    s += arch(170, 84, 28, 226, 'url(#shebeke)')+arch(170, 64, 50, 226, '#efe0bd')+arch(170, 55, 62, 226, 'url(#cking)')
    s += f'<rect x="-2" y="222" width="{W+4}" height="{H-216}" fill="url(#floor)" stroke="{INK}"/>'+carpet(170, 238, 150, 168)
    s += P('M104,232V212H236V232Z', '#8e1f1f', INK, 1)+'<path d="M106,222H234" stroke="#e0b65a" stroke-width="2" stroke-dasharray="6 5"/>'+P('M104,212C104,202 236,202 236,212Z', blue)+E(124, 200, 16, 13, green, INK, .9)+E(216, 200, 16, 13, green, INK, .9)
    s += G(seated('url(#cking)', '#2f6f9a', '#8e1f1f', 'papk', '#1c1412', 0, '#6b4a34'), 170, 212, 1.180)
    s += G(seated(green, '#e8b05a', '#1f3a63', 'turb', '#d8d2c6', 2, '', 5), 74, 306, 1.060)+G(seated(plum, '#e6c676', '#2f6a55', 'pap', '#6b3a1e', 1), 266, 306, 1.060, True)+G(seated(rust, '#24406c', '#f0dcaa', 'grey', '#5b4a40', 0), 62, 392, 1.120)+G(seated(teal, '#f0dcaa', '#a5302a', 'pap', '#1c1412', 0), 278, 392, 1.120, True)
    s += G(standing(sand, '#a5302a', '#1f3a63', 'grey', '#3a2a20'), 164, 444, 1.080, True)
    return s
def din():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'+cloud(20, 40, .7)+rocks(lambda x: 112+16*math.sin(x*.03+1), 200, -10, W+10, 14, 5)
    s += minaret(66, 214, 142)+minaret(214, 214, 142)+f'<path d="M92,214V120H188V214Z" fill="{grad(BR, BR2)}" stroke="{INK}"/>'+bricks(92, 188, 120, 214)
    s += P('M96,116C88,84 122,80 140,52C158,80 192,84 184,116Z', grad('#3f86a8', '#1f4f7a'), INK, 1)+'<path d="M106,112C104,92 128,84 140,58M174,112C176,92 152,84 140,58M140,54V114" stroke="#e6c676" stroke-width="1.200" fill="none"/><path d="M140,54v-14" stroke="#8f6420" stroke-width="2"/>'+C(140, 40, 3.500, GOLD, INK, .6)+f'<rect x="88" y="114" width="104" height="8" fill="#1f6f8e" stroke="{INK}" stroke-width=".8"/>'
    s += f'<rect x="106" y="128" width="68" height="86" fill="url(#tile)" stroke="{INK}"/>'+arch(140, 24, 140, 216, '#3a2018')
    s += ground(lambda x: 212+3*math.sin(x*.03), '#e6d6bd', '#d3bd96', '#a08a5c')+ground(lambda x: 290+7*math.sin(x*.02), '#3f6b4a', '#1f4534', '#1a3527')
    s += flowers(60, 304, 462, 5)+branchy(292, 330, 205, chinar, 21, .62, -.05)
    s += carpet(110, 372, 100, 74)
    # дервиш под чинарой, слушатели, мулла у ворот
    cap = P('M-9,-83C-8,-96 -3,-112 2,-118C7,-110 11,-96 10.500,-83C4,-80 -4,-80 -9,-83Z', '#c9b08a', INK, .8)+'<path d="M-6,-92L8,-90M-4,-101L7,-99" stroke="#a5302a" stroke-width="1.600"/>'
    pat('patch', 18, 18, '<rect width="18" height="18" fill="#8a6a48"/><rect width="9" height="9" fill="#a5302a"/><rect x="9" y="9" width="9" height="9" fill="#2f5f45"/><rect x="9" width="9" height="9" fill="#d9b355"/><path d="M0,9H18M9,0V18" stroke="#3a2418" stroke-width=".7" stroke-dasharray="2 1.500"/>')
    s += G(seated('url(#patch)', '#e6d2a4', '#6b4a34', 'turb', '#8d8478', 1, '', 7)+cap, 248, 372, 1.280, True)+G(P('M-13,-6C-10,5 10,5 13,-6C8,-3 -8,-3 -13,-6Z', '#6b4327', INK, .9)+'<path d="M-13,-6Q0,-24 13,-6" stroke="#8f6420" stroke-width="1.200" fill="none"/>', 206, 372, 1)
    s += G(seated(blue, '#f0dcaa', '#a5302a', 'pap', '#1c1412', 0), 62, 412, 1.060)+G(seated(rust, '#efe6d0', '#2f5f45', 'grey', '', 0), 138, 428, 1.060)
    s += G(standing(white, '#2f5f45', '#1f3a63', 'turb', '#d8d2c6'), 40, 318, .92)+G(standing(plum, '#e6c676', '#2f6a55', 'turb', '#3a2a20'), 88, 312, .9)
    return s
def ticaret():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'+cloud(230, 34, .7, True)+rocks(lambda x: 74+14*math.sin(x*.035), 140, -10, W+10, 14, 8)
    # караван-сарай: портал и ниши лавок
    s += P(f'M-4,232V98H{W+4}V232Z', grad(BR, BR2), INK, 1)+bricks(0, W, 98, 232)+merl(-4, W+4, 98, 12, 10)
    for x, c in ((46, '#24476f'), (294, '#24476f')): s += arch(x, 34, 122, 232, c)+f'<path d="M{x-33},182H{x+33}" stroke="#b8803f" stroke-width="4"/>'+''.join(G(P('M-6,0C-9,-5 -7,-14 -3,-16L-4,-21h8l-1,5c4,2 6,11 3,16z', q, INK, .7), x+a, 180, 1) for a, q in ((-20, '#2f7f9a'), (0, '#c9502e'), (19, '#d9ab45')))+''.join(P(f'M{x-28+i*19},230c-3,-12 14,-12 12,0z', q, INK, .7) for i, q in enumerate(('#a5302a', '#e6c676', '#2f5f45')))
    s += P('M104,236V74H236V236Z', grad('#efd9a8', BR2), INK, 1)+merl(104, 236, 74, 12, 10)+f'<rect x="112" y="84" width="116" height="152" fill="url(#tile)" stroke="{INK}"/>'+arch(170, 46, 96, 236, '#e8cf96')+arch(170, 36, 116, 236, '#3a2018')
    s += ground(lambda x: 230+2*math.sin(x*.03), '#e8d5b0', '#cba873', '#94754a')
    s += G(camel('#c99a62', '#7d5630', blue), 92, 338, 1.080)+G(standing(sand, '#24406c', '#a5302a', 'grey', '#3a2a20'), 206, 336, 1)
    s += G(standing(plum, '#f0dcaa', '#2f6a55', 'turb', '#cfc8ba'), 300, 330, .98, True)
    s += carpet(178, 372, 140, 86)+G(chest(), 176, 398, 1)
    for x, y, c in ((40, 372, red), (22, 392, teal), (58, 398, sand)): s += P(f'M{x-24},{y-9}C{x-24},{y-21} {x+15},{y-21} {x+18},{y-9}C{x+18},{y+3} {x-24},{y+3} {x-24},{y-9}Z', c, INK, .9)+E(x+17, y-9, 5, 9.500, '#f2e6c8', INK, .8)
    s += G(seated(rust, '#f0dcaa', '#1f3a63', 'turb', '#3a2a20', 1), 92, 448, 1.180)+G(scales(), 172, 448, 1.050)+G(seated(green, '#e8b05a', '#a5302a', 'pap', '#6b3a1e', 0), 262, 448, 1.180, True)+G(sack(), 318, 392, 1)
    return s
def ceng():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'+cloud(12, 34, .7)
    s += rocks(lambda x: 104+10*math.sin(x*.04)-max(0, 60-abs(x-238))*.35, 220, -10, W+10, 14, 14)
    s += house(206, 88, 44, 26, '#ead6ae', 0)+house(250, 88, 40, 32, '#efd9a8', 1)+wall(172, 306, 112, 24, (172, 306), 24, 42)+gate(240, 114, 44, 42)
    for x in (190, 212, 268, 288): s += G(cut(standing(red if x % 4 else blue, '#f0dcaa', '#1f3a63', 'helm', '#241712'), -78), x, 134, .44)
    s += ground(lambda x: 206+8*math.sin(x*.02+1), '#e3cdd3', '#c9a9b4', '#a07f92')
    # дальний ряд копий, выглядывающий из-за холма
    for i in range(7): x = 18+i*24; s += f'<path d="M{x+6},232L{x+18},150" stroke="{INK}" stroke-width="1.800"/>'+P(f'M{x+20},140l1,12l-6,-1z', '#dfe3e6', INK, .5)+G(cut(standing(green, '#f0dcaa', '#a5302a', 'helm' if i % 3 else 'pap', '#241712'), -76), x, 282, .62)
    s += '<path d="M116,250V128" stroke="#3a2418" stroke-width="3.400"/><path d="M116,250V128" stroke="#c1893e" stroke-width="2"/>'+P('M116,130C134,122 146,140 166,130L160,146L168,164C148,172 136,156 116,166Z', '#a5302a', INK, .9)+P('M124,138C136,134 144,146 156,140L154,155C142,160 134,150 124,155Z', '#d9ab45', INK, .5)
    s += ground(lambda x: 244+8*math.sin(x*.022+3), '#4a7552', '#1f4534', '#1a3527')+flowers(46, 262, 464, 9)
    s += G(rider(horse('#ece4d6', '#a89a86', '#5a4a40', red), blue, '#f0dcaa', '#a5302a', 'helm', '#241712', 'spear'), 84, 336, .92)
    s += G(rider(horse('#5a4a44', '#241c1a', '#141010', green), sand, '#a5302a', '#1f3a63', 'grey', '#6b3a1e', 'sabre'), 262, 328, .9, True)
    s += G(rider(horse('#8a4a2c', '#3f2018', '#241814', blue), rust, '#f0dcaa', '#1f3a63', 'papk', '#1c1412', 'sabre'), 156, 452, 1.180)
    return s
def tebiet():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="{grad("#8d93b0", "#d9b98a")}"/>'
    s += rocks(lambda x: 120+22*math.sin(x*.025+2), 236, -10, W+10, 15, 17)
    # клубящаяся туча с дождём и молнией
    for x in range(6, W, 11): s += f'<path d="M{x},{62+(x*7 % 26)}l-9,{120+(x*13 % 50)}" stroke="#eaf0f4" stroke-width="1.100" opacity=".55"/>'
    for x, y, k, fl in ((-14, 36, 1.500, 0), (150, 24, 1.500, 0), (352, 44, 1.500, 1), (70, 60, 1.700, 0), (250, 74, 1.300, 0)): s += cloud(x, y, k, bool(fl)).replace('#f8f3e8', '#5f6a92').replace('#5d7eb3', '#26305c').replace('#7f9cc8', '#aab4d8')
    s += P('M206,66L184,112L200,112L176,168L226,100L208,100L228,66Z', '#f6dc7a', '#a5702a', 1)
    s += ground(lambda x: 214+8*math.sin(x*.02), '#6f8f5c', '#4a7552', '#2a5540')
    s += house(20, 262, 74, 40, '#e3c190', 0)+house(60, 292, 70, 38, '#ead6ae', 2)+house(238, 258, 72, 40, '#e0b88a', 0)
    s += P('M20,222l14,-9l10,6l16,-10l34,13z', '#7a4a2e', INK, .8)+cypress(210, 262, 80, 12)+cypress(228, 268, 58, 9)
    # река вышла из берегов
    s += ground(lambda x: 300+6*math.sin(x*.03), '#4a7552', '#1f4534', '#1a3527')
    s += P('M163,213C176,226 140,236 152,256C168,280 130,300 176,322C230,344 330,330 344,340V404C300,392 250,410 180,398C110,386 80,410 -4,396V338C40,346 96,340 104,318C112,300 134,280 126,258C118,238 152,230 151,214Z', grad('#a9cbd8', '#3f7ea6'), '#2f5f86', 1.400)
    s += ''.join(f'<path d="M{x},{y}c8,-9 18,-9 22,0c4,7 -6,9 -9,3" stroke="#f2f8f8" stroke-width="1.700" fill="none"/>' for x, y in ((14, 366), (70, 378), (126, 352), (180, 372), (236, 356), (286, 378), (142, 308), (208, 342)))
    s += G('<path d="M-44,4L40,-8M-10,-2L-22,-18M14,-5L26,-20M30,-7l12,6" stroke="#3a2418" stroke-width="8"/><path d="M-44,4L40,-8M-10,-2L-22,-18M14,-5L26,-20M30,-7l12,6" stroke="#8a5a34" stroke-width="5.500"/>', 196, 380, 1.100)+sheep(286, 344, '#f4eee0', True, 1.150)
    s += ground(lambda x: 408+5*math.sin(x*.025+1), '#3f6b4a', '#1f4534', '#1a3527')+flowers(26, 422, 466, 3)
    s += G(standing(rust, '#f0dcaa', '#1f3a63', 'grey', '#d8d2c6'), 36, 456, 1.080)+G(standing(blue, '#e6c676', '#8e1f1f', 'pap', '#1c1412'), 90, 460, 1.080)+G(sack(), 130, 462, 1.100)+G(horse('#7d4a30', '#3a2018', '#241814', red), 288, 464, .86, True)
    return s
def elci():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'+cloud(16, 40, .6)+cloud(326, 52, .6, True)+rocks(lambda x: 120+14*math.sin(x*.03), 200, -10, W+10, 14, 25)
    for x, h in ((18, 120), (322, 120)): s += cypress(x, 232, h, h*.15)
    s += ground(lambda x: 206+4*math.sin(x*.02), '#e3cdd3', '#c9a9b4', '#a07f92')+ground(lambda x: 270+6*math.sin(x*.02+2), '#3f6b4a', '#1f4534', '#1a3527')+flowers(60, 284, 464, 14)
    s += G(marquee(200, 138), 170, 252, 1)+carpet(170, 250, 136, 150)
    s += P('M112,262V244H228V262Z', '#8e1f1f', INK, 1)+P('M112,244C112,235 228,235 228,244Z', blue)+E(130, 233, 14, 12, green, INK, .9)+E(212, 233, 14, 12, green, INK, .9)+G(seated('url(#cking)', '#2f6f9a', '#8e1f1f', 'papk', '#d8d2c6', 0, '#3a2a22', 4), 170, 244, 1.060)
    s += G(seated(white, '#2f6f9a', '#8e1f1f', 'turb', '#e2dccf', 2, '', 5), 68, 338, 1)+G(seated(plum, '#e6c676', '#2f6a55', 'pap', '#1c1412', 0), 282, 338, 1, True)
    let = P('M-13,2C-15,-14 -11,-28 -12,-42L11,-45C13,-30 10,-16 12,-1Z', '#fbf3dc', INK, .8)+''.join(f'<path d="M-8,{y}l15,-1.600" stroke="#5b4330" stroke-width=".9"/>' for y in (-30, -25, -20, -15))+P('M-6,-40q6,-6 12,-1l-1,5l-10,1z', '#2b4a86', '#e0b65a', .8)+C(3, -6, 3.200, '#b5322b', INK, .6)
    s += G(officer('#2f6a45', '#b5322b', '#e9d9a8', 'tri'), 120, 450, 1.120)+G(let, 158, 384, .95)+G(standing(teal, '#f0dcaa', '#a5302a', 'turb', '#3a2a20'), 214, 448, 1.080, True)
    s += G(standing(rust, '#f0dcaa', '#1f3a63', 'pap', '#1c1412', 'spear'), 34, 452, 1.020)+G(standing(sand, '#24406c', '#8e1f1f', 'grey', '#6b3a1e', 'tray'), 296, 452, 1.080, True)
    return s
def kilse():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'+cloud(20, 44, .7)+cloud(326, 70, .6, True)+rocks(lambda x: 118+20*math.sin(x*.03+2), 216, -10, W+10, 14, 31); st, st2 = '#ead9b4', '#c7a678'
    cross = lambda x, y, k=1: f'<path d="M{x},{y}v{-16*k}M{x-5*k},{y-10*k}h{10*k}" stroke="{INK}" stroke-width="{4*k}"/><path d="M{x},{y}v{-16*k}M{x-5*k},{y-10*k}h{10*k}" stroke="{GOLD}" stroke-width="{2.2*k}"/>'
    # крестово-купольный храм: притвор, высокий барабан, шатёр
    s += P('M74,226V150L170,112L266,150V226Z', grad(st, st2), INK, 1)+bricks(78, 262, 156, 226)+P('M68,152L170,110L272,152L268,158L170,119L72,158Z', '#8e2f27', INK, .9)
    s += P('M134,122V64H206V122Z', grad(st, st2), INK, 1)+''.join(arch(x, 5.500, 72, 112, '#3a2018') for x in (146, 162, 178, 194)).replace('stroke-width="5"', 'stroke-width="1.800"')+P('M126,66L170,30L214,66Z', grad('#9a4636', '#6d2a22'), INK, 1)+''.join(f'<path d="M{170+i*11},65L170,31" stroke="#4a1a14" stroke-width=".9"/>' for i in (-3, -2, -1, 0, 1, 2, 3))+cross(170, 31)
    s += P('M136,226V160L170,142L204,160V226Z', grad('#f0e2c2', st2), INK, 1)+P('M130,162L170,140L210,162L207,167L170,147L133,167Z', '#8e2f27', INK, .8)+arch(170, 20, 164, 228, '#3a2018')+''.join(arch(x, 8, 172, 204, '#24476f').replace('stroke-width="5"', 'stroke-width="2.400"') for x in (100, 240))
    for x, h in ((36, 120), (306, 128)): s += cypress(x, 236, h, h*.14)
    s += ground(lambda x: 224+3*math.sin(x*.03), '#e6d6bd', '#d3bd96', '#a08a5c')+ground(lambda x: 312+6*math.sin(x*.02), '#3f6b4a', '#1f4534', '#1a3527')+flowers(50, 326, 464, 8)
    hood = P('M-10,-80C-12,-92 -9,-103 0,-105C10,-103 13,-92 11,-80L14,-66L8,-82C4,-86 -4,-86 -7,-82L-13,-62Z', '#1c1917', INK, .8); pr = lambda c, i, b: standing(c, i, '#c8a24a', 'pap', b).replace('url(#wool)', '#1c1917')
    hd = G(hood, 0, -28); chain = '<path d="M-6,-92C-4,-78 8,-78 9,-92" stroke="#e0b65a" stroke-width="1.600" fill="none"/>'+cross(2, -70, .75)
    s += G(pr('#2a2422', '#5a2f58', '#d8d2c6')+hd+chain, 170, 352, 1.160)+'<path d="M206,356V212" stroke="#3a2418" stroke-width="3.400"/><path d="M206,356V212" stroke="#c1893e" stroke-width="2"/>'+cross(206, 214, 1.300)
    s += G(pr('#3a302c', '#8e1f1f', '#3a2a20')+hd, 92, 346, 1.040)+G(pr('#2a2422', '#24406c', '#6b3a1e')+hd, 262, 346, 1.040, True)
    s += G(standing(blue, '#f0dcaa', '#a5302a', 'grey', '#3a2a20'), 60, 456, 1.080)+G(standing(red, '#e6c676', '#1f3a63', 'pap', '#6b3a1e'), 124, 462, 1.080)+G(standing(sand, '#24406c', '#8e1f1f', 'grey', ''), 226, 462, 1.080, True)+G(standing(green, '#f0dcaa', '#a5302a', 'pap', '#cfc8ba'), 288, 456, 1.080, True)
    return s
ALL = dict(kilse=kilse, dvor=dvor, din=din, ticaret=ticaret, ceng=ceng, tebiet=tebiet, elci=elci)
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for k in sys.argv[1:] or ALL:
        m.DEF.clear(); setup(); pats(); s = ALL[k](); open(f'{here}/out/ev_{k}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="3 3 {W-6} {H-6}" width="{W}" height="{H-1.900:.0f}"><defs>{"".join(dict.fromkeys(m.DEF))}{HAND}</defs><g filter="url(#hand)">{s}</g></svg>')
