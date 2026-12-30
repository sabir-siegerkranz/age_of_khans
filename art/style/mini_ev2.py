"""Миниатюры к частым событиям, у которых была только общая картинка.  python3 mini_ev2.py [имя ...] -> out/ev_*.svg, дальше ev2.sh"""
import mini as m, math, os, re, sys
import mini_hadise as h
from mini import *
from mini_hadise import ground, flowers, arch, carpet, pats, rider, W, H, GOLD
from mini_divan import camel, chest, sack, book
from mini_city import house, minaret, merl, tower, bricks, BR, BR2
from mini_city4 import gate, wall, sheep
from mini_know import rahle, astro, globe, musket
from scenes import cut
HAT0 = m.hat; m.hat = lambda k: '' if k == 'bare' else HAT0(k)
def sky(k='gold'): return f'<rect width="{W}" height="{H}" fill="{ {"gold": "url(#gold)", "night": grad("#16264f", "#4a4f86"), "dusk": grad("#3a3f78", "#d98a5a"), "hot": grad("#d8b45a", "#ecd9a0"), "dull": grad("#a89a6a", "#e0c98a")}[k] }"/>'
def shawl(c): return P('M-10,-80C-14,-94 -8,-104 1,-104C11,-104 15,-93 12,-80C15,-70 17,-60 15,-50C11,-56 10,-62 9,-68C10,-76 10,-84 8,-91C3,-94 -3,-94 -6,-91C-9,-82 -8,-74 -6,-68C-9,-60 -13,-54 -17,-50C-18,-60 -14,-70 -10,-80Z', c, INK, .8)
def braid(s): return s.replace('url(#wool)', '#2a1c16')
def lady(robe, inner, sash, veil, sit=False, pose=0, hold=''):
    s = seated(robe, inner, sash, 'bare', '', pose) if sit else standing(robe, inner, sash, 'bare', '', hold); up = -28+28 if sit else -28
    s = re.sub(r'<path d="M1\.500,-74\.300C4,[^>]*/>', '', s)  # без усов
    return s+G(P('M-9,-84C-10,-96 -4,-102 1,-102C7,-102 11,-95 10.500,-85C6,-92 -3,-93 -9,-84Z', '#2a1c16', INK, .5)+shawl(veil), 0, up)
def saz(k=1): return G(P('M-26,8C-34,2 -34,-10 -24,-14C-14,-17 -6,-9 2,-5L2,-1C-6,2 -16,13 -26,8Z', '#a5602c', INK, .9)+P('M0,-5L56,-21L57,-17L1,-1Z', '#6b3a1e', INK, .7)+C(-21, -3, 2.600, '#3a2018')+'<path d="M-28,-1L56,-19M-27,1L56,-18" stroke="#f3e6c2" stroke-width=".6"/>'+''.join(f'<path d="M{50+i*3},{-19-i}v-5M{50+i*3},{-16-i}v5" stroke="{INK}" stroke-width="1.300"/>' for i in range(3)), 0, 0, k)
def gaval(): return C(0, 0, 13, '#8a5330', INK, 1)+C(0, 0, 10.500, '#f4ead0', INK, .6)+''.join(C(11.800*math.cos(a), 11.800*math.sin(a), 1.500, GOLD, INK, .3) for a in (0, 1.05, 2.1, 3.14, 4.19, 5.24))
def fire(x, y, k=1):
    fl = lambda s, c: P(f'M{-15*s},0C{-22*s},{-16*s} {-8*s},{-22*s} {-12*s},{-40*s}C{-2*s},{-32*s} {-2*s},{-46*s} {3*s},{-58*s}C{5*s},{-44*s} {14*s},{-40*s} {11*s},{-26*s}C{20*s},{-22*s} {21*s},{-8*s} {14*s},0Z', c, INK if s == 1 else 'none', .9)
    return G('<path d="M-26,4L22,-8M-24,-7L24,5M-16,6L10,-12" stroke="#3a2418" stroke-width="7" stroke-linecap="round"/><path d="M-26,4L22,-8M-24,-7L24,5M-16,6L10,-12" stroke="#8a5a34" stroke-width="4.500" stroke-linecap="round"/>'+fl(1, '#c8392f')+fl(.76, '#ea8a2e')+fl(.48, '#fbe08a'), x, y, k)
def stars(n, y1, seed):
    m.R.seed(seed); s = ''
    for i in range(n): x, y, r = m.R.uniform(6, W-6), m.R.uniform(8, y1), m.R.choice((1.2, 1.6, 2.6)); s += C(x, y, r*.7, '#fbeab0') if r < 2 else P(f'M{f(x)},{f(y-5)}l1.500,3.500 3.500,1.500 -3.500,1.500 -1.500,3.500 -1.500,-3.500 -3.500,-1.500 3.500,-1.500z', '#fbe08a', 'none')
    return s
def crowd(x0, x1, y, n, k, seed, cs):
    m.R.seed(seed); return ''.join(G(standing(cs[i % len(cs)], '#f0dcaa', cs[(i+2) % len(cs)], ('pap', 'grey', 'turb', 'papk')[(i*3+seed) % 4], ('#1c1412', '#6b3a1e', '', '#d8d2c6', '#3a2a20')[(i+seed) % 5]), x0+(x1-x0)*i/max(1, n-1), y+m.R.uniform(-3, 3), k, i > n/2) for i in range(n))
# ---- 1. Новруз: костёр, прыжок, семени
def novruz():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = sky('dusk')+stars(34, 100, 3)+rocks(lambda x: 116+18*math.sin(x*.03+1), 210, -10, W+10, 15, 41)
    s += house(8, 226, 78, 46, '#e3c190', 0)+house(256, 226, 82, 50, '#ead6ae', 1)+ground(lambda x: 216+4*math.sin(x*.025), '#7e8f58', '#4a7552', '#2a5540')
    s += branchy(296, 262, 130, almond, 7, .7, -.05)
    s += crowd(24, 318, 276, 8, .82, 2, [red, green, sand, blue, rust, plum])
    s += ground(lambda x: 262+4*math.sin(x*.02), '#3f6b4a', '#1f4534', '#1a3527')+flowers(36, 300, 462, 6, lambda x, y: 90 < x < 250 and y < 390)
    s += E(170, 380, 74, 14, '#f0a64a', o='opacity=".45"')
    # летит над огнём: поджатые ноги, руки в стороны
    j = P('M-14,-30C-20,-16 -30,-8 -34,2L-22,8C-14,0 -6,-10 2,-16C12,-14 22,-12 28,-4L38,-12C30,-26 18,-32 10,-34Z', '#24406c', INK, .9)+P('M-34,2l-6,8l6,5l12,-7zM28,-4l6,10l10,-6l-6,-12z', '#3a2a22', INK, .7)+P('M-15,-28C-19,-46 -17,-60 -9,-64C-2,-67 6,-66 11,-63C17,-58 18,-44 15,-28C8,-20 -8,-20 -15,-28Z', red)+P('M-3,-65L2,-30L7,-30L8,-65C5,-62 0,-62 -3,-65Z', '#f0dcaa', INK, .6)+P('M-16,-34C-6,-31 6,-31 16,-34L15,-28C6,-25 -6,-25 -15,-28Z', '#1f3a63', INK, .7)+P('M-11,-62C-22,-62 -34,-70 -42,-80L-37,-85C-30,-76 -20,-72 -9,-72Z', red)+P('M12,-62C22,-62 34,-72 40,-84L35,-88C30,-78 20,-72 9,-72Z', red)+E(-41, -84, 4, 3.200, '#efc9a0', INK, .5)+E(39, -88, 4, 3.200, '#efc9a0', INK, .5)
    s += fire(170, 388, 1.350)+G(j+head('pap', '#1c1412'), 174, 306, 1.160)
    # скатерть с семени, крашеными яйцами и свечами
    s += carpet(170, 414, 96, 46, '#f4e8c8', '#8e1f1f')+E(170, 432, 24, 7, '#d9ab45', INK, .9)+''.join(f'<path d="M{170+i*3},{430}q{i*.6},-10 {i*1.300},{-18+abs(i)}" stroke="{c}" stroke-width="2" fill="none"/>' for i in range(-6, 7) for c in (('#4f8f3e', '#7db84a')[i % 2],))+P('M150,428h40v5h-40z', '#a5302a', INK, .6)
    s += ''.join(E(x, y, 4.600, 5.800, c, INK, .7) for x, y, c in ((118, 442, '#c8392f'), (130, 446, '#e6b03a'), (124, 436, '#3e63a8'), (212, 446, '#c8392f'), (222, 440, '#7d4a9a')))+''.join(f'<path d="M{x},444v-16" stroke="#f7f0de" stroke-width="4"/><path d="M{x},427q-3,-5 0,-10q3,5 0,10" fill="#f0a030" stroke="#8a4a1a" stroke-width=".6"/>' for x in (104, 236))
    s += G(lady(teal, '#f0dcaa', '#a5302a', '#f7f1e3', True), 42, 456, 1.080)+G(lady(plum, '#e6c676', '#2f6a55', '#e6a23c', True), 300, 456, 1.080, True)
    return s
# ---- 2. Звездочёт на башне
def ulduz():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = sky('night')+stars(90, 250, 11)
    # круг созвездий и красный Марс
    s += C(218, 112, 82, 'none', '#d8ab4b', 1.600)+C(218, 112, 66, 'none', '#d8ab4b', 1)+C(218, 112, 34, 'none', '#d8ab4b', .8)+''.join(f'<path d="M{f(218+34*math.cos(a))},{f(112+34*math.sin(a))}L{f(218+82*math.cos(a))},{f(112+82*math.sin(a))}" stroke="#d8ab4b" stroke-width=".9"/>' for a in (i*math.pi/6 for i in range(12)))
    s += ''.join(C(218+74*math.cos(a+.26), 112+74*math.sin(a+.26), 3, '#fbe08a', '#8f6420', .6) for a in (i*math.pi/6 for i in range(12)))+C(218, 112, 13, '#fbe08a', '#a5702a', 1)+''.join(f'<path d="M{f(218+16*math.cos(a))},{f(112+16*math.sin(a))}L{f(218+25*math.cos(a))},{f(112+25*math.sin(a))}" stroke="#fbe08a" stroke-width="2.200"/>' for a in (i*math.pi/6 for i in range(12)))
    s += C(262, 74, 14, '#e0553a', '#fbe08a', 1.600)+C(258, 70, 4.500, '#f6a07a')+C(262, 74, 21, 'none', '#e0553a', 1.300)
    s += P('M50,34C32,40 28,66 46,78C54,83 66,80 70,74C56,76 44,64 48,48C50,42 54,38 60,36C57,33 53,33 50,34Z', '#fbe6a0', '#a5702a', .9)
    s += rocks(lambda x: 262+14*math.sin(x*.03+2), 322, -10, W+10, 14, 9, [('#5d6494', '#2f3564'), ('#6b5f8e', '#372f5e'), ('#54708e', '#27405f')])
    # площадка башни
    s += P(f'M-4,{H+4}V336H{W+4}V{H+4}Z', grad(BR, BR2), INK, 1)+bricks(0, W, 372, H)+merl(-4, W+4, 338, 24, 26)+f'<rect x="-4" y="352" width="{W+8}" height="20" fill="url(#tile)" stroke="{INK}"/>'
    s += carpet(150, 366, 142, 86)
    s += G(standing('url(#cking)', '#2f6f9a', '#8e1f1f', 'papk', '#1c1412'), 58, 432, 1.200)
    s += G(standing(blue, '#e6c676', '#a5302a', 'turb', '#e2dccf', 'tray').replace('#d9ab45', '#d9ab45'), 150, 430, 1.260)
    s += '<path d="M182,336L214,296" stroke="#3a2418" stroke-width="2.600"/>'+G(astro(), 192, 342, 1.150)
    s += G(rahle(), 262, 440, 1.500)+G(book(), 262, 408, 1.350)+G(globe(), 316, 446, 1.100)+G(seated(rust, '#f0dcaa', '#1f3a63', 'grey', '#3a2a20', 2), 226, 456, .001)
    return s
# ---- 3. Саранча
def cek(x, y, k, r): return G(P('M-12,0C-8,-6 6,-6 12,-1C8,4 -6,4 -12,0Z', '#8a9a3a', INK, .8)+C(12, -1, 3.400, '#6f7f2a', INK, .7)+P('M-2,-3C-12,-16 -24,-14 -28,-8C-18,-8 -8,-4 2,-1Z', '#efe2ae', INK, .7, 'opacity=".9"')+P('M2,-3C-2,-17 -12,-24 -18,-20C-10,-14 -2,-8 5,-2Z', '#e0cf8a', INK, .7, 'opacity=".9"')+'<path d="M-2,2l-8,8l-6,-9M4,2l-3,8M14,-4l6,-6M14,-3l8,-3" stroke="#3a2418" stroke-width="1.100" fill="none"/>', x, y, k, rot=r)
def cekirtke():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = sky('dull')+rocks(lambda x: 150+16*math.sin(x*.03), 236, -10, W+10, 14, 19)
    m.R.seed(5); s += ''.join(E(m.R.gauss(170, 120), m.R.gauss(78, 34), m.R.uniform(1.500, 3.200), 1.200, m.R.choice(('#5b5a2a', '#6f6a30', '#3f4020')), o=f'transform="rotate(-18 170 80)"') for i in range(620))
    s += house(14, 250, 74, 42, '#e3c190', 0)+house(64, 262, 60, 36, '#ead6ae', 2)+cypress(300, 262, 84, 12)
    s += ground(lambda x: 246+4*math.sin(x*.02), '#d9b860', '#b98f3c', '#8a6a2a')
    # пшеница: слева ещё стоит, справа объедена до стеблей
    m.R.seed(8)
    for r in range(9):
        y = 274+r*21
        for i in range(27):
            x = i*13+(r % 2)*6+m.R.uniform(-2, 2); eaten = x > 120+r*6; s += f'<path d="M{f(x)},{y}q{f(m.R.uniform(-2, 3))},-12 {f(m.R.uniform(-3, 3))},{-15 if eaten else -25}" stroke="{"#8a7434" if eaten else "#c99a2e"}" stroke-width="1.900" fill="none"/>'
            if not eaten: s += E(x, y-29, 3.200, 7, '#e8b93e', '#8f6420', .7)
        for i in range(3): q = m.R.uniform(150, 335); s += cek(q, y-12, m.R.uniform(.62, .95), m.R.uniform(-30, 10)) if q > 150+r*6 else ''
    s += ''.join(cek(x, y, k, r) for x, y, k, r in ((60, 44, 1.500, -20), (148, 96, 1.150, -12), (246, 34, 1.700, -28), (298, 128, 1.300, -8), (196, 168, 1, -20), (24, 128, 1, -30), (110, 176, .9, -10)))
    s += G(standing(rust, '#f0dcaa', '#1f3a63', 'grey', '#d8d2c6'), 60, 452, 1.260)+'<path d="M84,454L112,296" stroke="#3a2418" stroke-width="4"/><path d="M84,454L112,296" stroke="#b8803f" stroke-width="2.400"/>'+P('M112,296C128,284 142,304 166,292L172,326C148,338 132,318 107,332Z', '#a5302a', INK, 1)+'<path d="M113,303C128,292 142,312 167,300" stroke="#e6c676" stroke-width="2" fill="none"/>'
    s += G(lady(teal, '#e6c676', '#a5302a', '#f7f1e3'), 24, 462, 1.180)+cek(236, 398, 2.500, -14)+cek(296, 452, 2.200, 8)+cek(168, 456, 1.700, -20)
    return s
# ---- 4. Состязание ашугов
def asiq():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = sky()+cloud(30, 40, .7)+cloud(320, 64, .6, True)+rocks(lambda x: 124+16*math.sin(x*.03+2), 214, -10, W+10, 14, 29)
    s += house(6, 232, 80, 50, '#ead6ae', 1)+house(258, 232, 80, 46, '#e3c190', 0)+ground(lambda x: 220+4*math.sin(x*.02), '#e6d6bd', '#d3bd96', '#a08a5c')
    s += branchy(170, 288, 250, chinar, 33, .8, .02)+crowd(22, 122, 296, 4, .86, 1, [green, rust, blue, sand])+crowd(220, 320, 296, 4, .86, 3, [plum, teal, red, sand])
    s += ground(lambda x: 288+5*math.sin(x*.02+1), '#3f6b4a', '#1f4534', '#1a3527')+flowers(30, 306, 336, 4)+carpet(170, 322, 164, 96)
    pl = lambda rb, i, sh, ht, bd: standing(rb, i, sh, ht, bd)+G(saz(.92), 2, -62)+E(-13, -63, 4, 3, '#efc9a0', INK, .5)+E(38, -72, 4, 3, '#efc9a0', INK, .5)+P('M12,-88C24,-84 34,-80 37,-74L33,-70C24,-74 16,-76 10,-78Z', rb)
    s += G(pl(red, '#f0dcaa', '#1f3a63', 'papk', '#1c1412'), 78, 404, 1.400)+G(pl(blue, '#e6c676', '#a5302a', 'grey', '#d8d2c6'), 262, 404, 1.400, True)
    s += G(seated(sand, '#a5302a', '#1f3a63', 'turb', '#d8d2c6', 0), 170, 462, 1.040)+G(seated(green, '#e8b05a', '#a5302a', 'pap', '#6b3a1e', 0), 52, 466, 1.060)+G(seated(rust, '#24406c', '#f0dcaa', 'grey', '', 0), 288, 466, 1.060, True)
    return s
# ---- 5. Свадьба: невеста под красным на коне, зурна и нагара
def toy():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = sky()+cloud(26, 46, .7)+rocks(lambda x: 116+18*math.sin(x*.028+1), 214, -10, W+10, 14, 23)
    s += wall(150, 344, 200, 34, (150, 344), 30, 60)+gate(262, 206, 74, 66)+ground(lambda x: 204+4*math.sin(x*.02), '#e6d6bd', '#d3bd96', '#a08a5c')+cypress(30, 226, 100, 15)
    s += crowd(150, 326, 262, 5, .8, 4, [green, sand, rust, blue, plum])+ground(lambda x: 254+5*math.sin(x*.02+2), '#e3cdd3', '#c9a9b4', '#a07f92')
    # невеста на белом коне, балдахин
    s += ''.join(f'<path d="M{x},392V{y}" stroke="#3a2418" stroke-width="4"/><path d="M{x},392V{y}" stroke="#d8ab4b" stroke-width="2.400"/>' for x, y in ((94, 168), (246, 168)))
    s += G(horse('#f4ecdf', '#b8a893', '#8a7a68', '#a5302a'), 170, 372, 1.250)
    v = P('M-20,2C-26,-20 -20,-56 -12,-72C-6,-86 8,-86 14,-72C22,-54 28,-20 22,2C10,8 -10,8 -20,2Z', '#c22f26', INK, 1)+P('M-11,-68C-4,-60 8,-60 13,-68', 'none', GOLD, 1.800)+'<path d="M-17,-34C-6,-26 10,-26 20,-34M-20,-10C-8,-2 12,-2 23,-10" stroke="#e0b65a" stroke-width="1.600" fill="none"/>'+''.join(C(x, y, 1.500, '#fbe08a') for x, y in ((-8, -48), (2, -44), (12, -48), (-12, -22), (0, -16), (14, -22), (2, -58)))+P('M-9,-76C-6,-86 8,-86 11,-76C6,-80 -4,-80 -9,-76Z', GOLD, INK, .8)+''.join(C(-7+i*4.200, -75-math.sin(i*.8)*4, 1.700, '#d23a35', INK, .3) for i in range(5))
    s += G(v, 160, 272, 1.200)
    s += P('M78,172C78,140 262,140 262,172L254,190L240,176L226,192L210,177L194,193L178,177L162,193L146,177L130,192L114,176L100,190L86,176Z', '#a5302a', INK, 1)+'<path d="M80,171C110,162 230,162 260,171" stroke="#e0b65a" stroke-width="3" fill="none"/>'+C(94, 164, 4, GOLD, INK, .8)+C(246, 164, 4, GOLD, INK, .8)
    s += ground(lambda x: 384+4*math.sin(x*.025), '#3f6b4a', '#1f4534', '#1a3527')+flowers(24, 398, 466, 12)
    s += G(standing(green, '#e8b05a', '#a5302a', 'papk', '#1c1412'), 288, 396, 1.140, True)
    zur = P('M0,0L34,8L42,1L44,18L34,14L0,4Z', '#b8803f', INK, .8)
    s += G(standing(blue, '#f0dcaa', '#a5302a', 'pap', '#1c1412'), 52, 456, 1.240)+G(zur, 62, 366, 1.150)
    nag = P('M-16,-12H16V12H-16Z', '#a5302a', INK, 1)+E(0, -12, 16, 5, '#f4ead0', INK, .9)+'<path d="M-16,-8L-8,12L0,-7L8,12L16,-8" stroke="#f0dcaa" stroke-width="1.500" fill="none"/>'
    s += G(standing(plum, '#e6c676', '#2f6a55', 'grey', '#6b3a1e'), 150, 460, 1.240)+G(nag, 156, 392, 1.250)+'<path d="M142,364L156,378M182,362L166,378" stroke="#3a2418" stroke-width="3"/>'
    s += G(lady(red, '#f0dcaa', '#1f3a63', '#f7f1e3', hold='tray'), 236, 458, 1.200)
    return s
# ---- 6. Великая охота
def ceyran(x, y, k, flip=False): return G('<path d="M-22,-16L-34,4M-18,-16L-26,8M20,-18L38,2M16,-16L32,8" stroke="#3a2418" stroke-width="4.600"/><path d="M-22,-16L-34,4M-18,-16L-26,8M20,-18L38,2M16,-16L32,8" stroke="#c98a4a" stroke-width="2.800"/>'+P('M-28,-18C-32,-32 -18,-34 -4,-32C8,-31 16,-34 22,-42L28,-56L36,-58L46,-50L43,-47L34,-46C32,-34 30,-22 20,-16C6,-10 -18,-10 -28,-18Z', '#d99b55', INK, .9)+P('M-20,-15C-6,-10 10,-11 20,-17C8,-18 -8,-18 -20,-15Z', '#f7ecd4', 'none')+'<path d="M30,-57C26,-66 28,-74 34,-80M34,-58C32,-68 35,-74 41,-78" stroke="#2a1c16" stroke-width="1.900" fill="none"/>'+P('M28,-56l-9,-3l7,6z', '#c98a4a', INK, .6)+C(37, -53, 1.300, INK)+P('M-29,-22l-7,-5l4,9z', '#f7ecd4', INK, .6), x, y, k, flip)
def ov():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = sky()+cloud(300, 40, .7, True)+rocks(lambda x: 112+22*math.sin(x*.026), 210, -10, W+10, 15, 37)
    s += ground(lambda x: 196+7*math.sin(x*.02), '#e3cdd3', '#c9a9b4', '#a07f92')+cypress(24, 224, 92, 13)+branchy(306, 232, 120, almond, 15, .7)
    s += G(rider(horse('#8a4a2c', '#3f2018', '#241814', blue), green, '#f0dcaa', '#a5302a', 'grey', '#6b3a1e', 'spear'), 84, 286, .8)
    s += ground(lambda x: 272+7*math.sin(x*.022+2), '#4a7552', '#1f4534', '#1a3527')+flowers(46, 292, 464, 10)
    s += ceyran(214, 304, 1.080)+ceyran(290, 332, 1.180)+ceyran(262, 442, 1.320)
    # сокол бьёт сверху
    s += G(P('M0,0C-10,-6 -16,-16 -14,-24C-30,-40 -52,-46 -70,-44C-60,-36 -60,-34 -50,-30C-52,-26 -44,-22 -36,-20C-28,-14 -20,-8 -12,0Z', '#efe4cf', INK, .9)+P('M-4,-4C2,-22 14,-42 32,-52C28,-42 32,-38 26,-32C28,-26 20,-22 18,-16C14,-8 8,-2 4,2Z', '#e0d0b0', INK, .9)+P('M-18,-6C-8,-14 8,-10 18,2C20,8 14,10 8,8C-2,8 -14,6 -34,14C-32,4 -26,-2 -18,-6Z', '#f7f0de', INK, .9)+C(13, 1, 1.400, INK)+P('M19,3l7,4l-8,2z', '#d79a2e', INK, .6)+'<path d="M0,8l4,8M6,8l5,7" stroke="#d79a2e" stroke-width="2"/>', 214, 218, 1.150)
    bow = '<path d="M34,-128C56,-118 58,-90 40,-76" stroke="#3a2418" stroke-width="4" fill="none"/><path d="M34,-128C56,-118 58,-90 40,-76" stroke="#c8923f" stroke-width="2.200" fill="none"/><path d="M34,-128L14,-100L40,-76" stroke="#f4ead0" stroke-width="1" fill="none"/><path d="M10,-100L62,-104" stroke="#3a2418" stroke-width="1.600"/>'+P('M60,-108l9,3l-9,4z', '#dfe3e6', INK, .6)
    s += G(rider(horse('#ece4d6', '#a89a86', '#5a4a40', red), 'url(#cking)', '#2f6f9a', '#8e1f1f', 'papk', '#1c1412', 'point')+bow, 104, 432, 1.250)
    return s
# ---- 7. Кягриз: колодец, ворот, подземная вода в разрезе
def kahriz():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = sky('hot')+rocks(lambda x: 74+20*math.sin(x*.022+3)-max(0, x-200)*.12, 178, -10, W+10, 14, 45)
    s += ground(lambda x: 170+3*math.sin(x*.02), '#e8d5b0', '#cba873', '#94754a')
    s += ''.join(E(x, 188, 16, 5, '#a9854f', INK, .8)+E(x, 186, 9, 3, '#3a2018') for x in (232, 282, 326))
    # земля в разрезе
    s += P(f'M-4,{H+4}V250C60,246 120,254 180,250C240,246 300,254 {W+4},249V{H+4}Z', grad('#b07a48', '#6b4226'), INK, 1.200)+''.join(f'<path d="M{(i*53) % 330},{274+(i*37) % 180}q8,-6 17,-1q-3,7 -12,6z" fill="#cfa06a" stroke="#5a3420" stroke-width=".8"/>' for i in range(30))+f'<path d="M-4,300C80,292 220,312 {W+4},300" stroke="#8a5a34" stroke-width="3" fill="none" opacity=".7"/>'
    s += P('M112,246H188V392H112Z', '#3a2418', INK, 1)+P(f'M-4,376C60,370 100,360 150,362C220,362 280,370 {W+4},376V{H-24}C280,{H-22} 60,{H-26} -4,{H-22}Z', '#3f281c', INK, 1.200)
    s += P(f'M-4,430C60,424 120,436 180,430C240,424 300,436 {W+4},430V{H-24}H-4Z', grad('#a9d4e0', '#3f7ea6'), '#2f5f86', 1.200)+''.join(f'<path d="M{x},{436+(x % 3)*3}q10,-5 20,0" stroke="#f2f8f8" stroke-width="1.700" fill="none"/>' for x in range(4, 330, 34))
    # ворот с бадьёй
    s += '<path d="M104,250V166M196,250V166" stroke="#3a2418" stroke-width="8"/><path d="M104,250V166M196,250V166" stroke="#9a6d43" stroke-width="5.500"/>'+P('M96,170H204V182H96Z', '#b8803f', INK, 1)+''.join(f'<path d="M{x},169v14" stroke="#6b4a34" stroke-width="2"/>' for x in range(140, 164, 5))+'<path d="M204,176h14v-18M96,176h-14v16" stroke="#3a2418" stroke-width="4" fill="none"/>'
    s += '<path d="M150,182V318" stroke="#e6d2a4" stroke-width="2.400"/>'+P('M138,318H162L158,342H142Z', '#8a5a34', INK, 1)+'<path d="M139,325h22" stroke="#d8ab4b" stroke-width="2"/>'+P('M140,318C144,310 156,310 160,318Z', '#7a5230', INK, .8)
    s += G(standing(rust, '#f0dcaa', '#1f3a63', 'grey', '#6b3a1e'), 62, 256, 1.120)+G(standing(blue, '#e6c676', '#a5302a', 'pap', '#1c1412'), 240, 256, 1.120, True)
    # внизу двое с киркой и лампой
    s += G(standing(sand, '#a5302a', '#1f3a63', 'grey', '#1c1412'), 70, 442, .72)+'<path d="M84,390L46,376" stroke="#c8923f" stroke-width="3"/>'+P('M36,384C38,372 46,366 56,366L54,371C48,372 44,378 42,386Z', '#dfe3e6', INK, .8)+C(268, 392, 26, '#f0a64a', o='opacity=".35"')+G(standing(teal, '#f0dcaa', '#a5302a', 'pap', '#3a2a20', 'tray'), 230, 444, .72)+P('M264,398h14l-3,8h-8z', '#d9ab45', INK, .8)+P('M271,397q-5,-7 0,-14q5,7 0,14', '#fbe08a', '#a5502a', .8)
    return s
# ---- 8. Врач
def hekim():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="url(#wall)"/><rect x="-2" y="-2" width="{W+4}" height="20" fill="#143f66" stroke="{INK}"/>'+''.join(C(x, 9, 3, '#e6c676', INK, .5) for x in range(10, W, 18))
    s += arch(92, 74, 30, 206, '#efe0bd')+f'<g>'+''.join(f'<path d="M22,{y}H162" stroke="#8a5330" stroke-width="5"/><path d="M22,{y+2.500}H162" stroke="{INK}" stroke-width=".8"/>' for y in (112, 156, 200))
    jar = lambda x, y, c, q: G(P('M-8,0C-12,-6 -10,-18 -5,-21L-6,-26H6L5,-21C10,-18 12,-6 8,0Z', c, INK, .8)+P('M-9,-10h18v4h-18z', q, 'none')+E(0, -27, 6, 2.200, '#c9a26a', INK, .6), x, y, 1.050)
    s += ''.join(jar(36+i*22, y-3, ('#2f7f9a', '#f2e6c8', '#c9502e', '#2f5f45', '#d9ab45', '#5a2f58')[(i+r*2) % 6], ('#f2e6c8', '#a5302a', '#e6c676')[(i+r) % 3]) for r, y in enumerate((112, 156, 200)) for i in range(6))+'</g>'
    s += arch(254, 60, 30, 206, 'url(#shebeke)')+f'<rect x="-2" y="212" width="{W+4}" height="40" fill="url(#tile)" stroke="{INK}"/><rect x="-2" y="206" width="{W+4}" height="6" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/><rect x="-2" y="252" width="{W+4}" height="{H-246}" fill="url(#floor)" stroke="{INK}"/>'+carpet(170, 268, 160, 178)
    s += G(lady(plum, '#e6c676', '#a5302a', '#f7f1e3', True), 292, 318, 1)
    # больной на тюфяке
    s += P('M150,380V356C150,346 330,346 332,358V384C300,394 180,394 150,380Z', '#f4ecd8', INK, 1.100)+P('M160,360C190,338 270,340 290,356L288,378C250,388 190,388 160,376Z', '#24406c', INK, 1)+'<path d="M166,364C200,348 260,350 286,362M172,374C206,364 254,366 284,372" stroke="#e6c676" stroke-width="1.500" fill="none"/>'+E(312, 352, 22, 12, '#a5302a', INK, 1)
    s += G(head('bare', '#3a2a20', '#e6c49c')+P('M-9,-84C-9,-95 -3,-99 2,-99C8,-99 11,-93 10,-84C4,-89 -3,-89 -9,-84Z', '#f7f1e3', INK, .8)+'<path d="M-9,-85C-3,-90 5,-90 10,-85" stroke="#a5302a" stroke-width="2" fill="none"/>', 384, 362, 1.050, False, -82)+P('M236,352C246,342 262,342 270,350L262,356C254,352 246,354 240,360Z', white)+E(236, 358, 5, 3.500, '#e6c49c', INK, .6)
    # врач щупает пульс
    s += G(seated(green, '#f0dcaa', '#1f3a63', 'turb', '#d8d2c6', 1, '', 7), 190, 344, 1.260)+P('M222,276C236,284 240,316 240,346L232,350C228,322 222,304 208,292Z', green)+E(237, 351, 5, 4, '#efc9a0', INK, .6)
    s += G(standing(rust, '#e6d2a4', '#24406c', 'pap', '', 'tray'), 60, 352, 1.060)+G(rahle(), 82, 446, 1.450)+G(book(), 82, 416, 1.300)
    s += G(P('M-16,-20C-18,-4 -10,0 0,0C10,0 18,-4 16,-20Z', grad('#e8c46a', '#a8752a'), INK, 1)+E(0, -20, 16, 4.500, '#7a5a2a', INK, .8)+'<path d="M4,-20L18,-44" stroke="#3a2418" stroke-width="6"/><path d="M4,-20L18,-44" stroke="#d9ab45" stroke-width="3.600"/>', 176, 446, 1.200)+''.join(jar(x, 446, c, q) for x, c, q in ((216, '#2f7f9a', '#f2e6c8'), (240, '#c9502e', '#e6c676'), (264, '#f2e6c8', '#2f5f45')))
    return s
# ---- 9. Каллиграф и летописец
def xettat():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="url(#wall)"/><rect x="-2" y="-2" width="{W+4}" height="20" fill="#143f66" stroke="{INK}"/>'+''.join(C(x, 9, 3, '#e6c676', INK, .5) for x in range(10, W, 18))
    m.DEF.append('<clipPath id="wbig"><path d="M100,222V120C100,78 152,70 170,40C188,70 240,78 240,120V222Z"/></clipPath>')
    s += arch(170, 80, 30, 226, '#dcb55c')+'<g clip-path="url(#wbig)">'+rocks(lambda x: 132+10*math.sin(x*.05), 200, 90, 250, 12, 6)+f'<rect x="90" y="190" width="160" height="40" fill="#4f7d58" stroke="{INK}"/>'+cypress(122, 214, 110, 14)+branchy(196, 216, 130, almond, 5, .7)+'</g>'
    bk = lambda x, y, sd: ''.join(P(f'M{x+i*9},{y}v{-24-(i*sd) % 7}h8v{24+(i*sd) % 7}z', c, INK, .7)+f'<path d="M{x+i*9},{y-18}h8" stroke="{GOLD}" stroke-width="1.500"/>' for i, c in enumerate(('#a5302a', '#24406c', '#2f5f45', '#6b4327', '#5a2f58', '#c9852f')))
    for x in (42, 298): s += arch(x, 34, 52, 206, '#7a4a2e')+''.join(f'<path d="M{x-32},{y}h64" stroke="#d8ab4b" stroke-width="3.500"/>'+bk(x-27, y-2, 3+y % 5) for y in (122, 162, 202))
    s += f'<rect x="-2" y="222" width="{W+4}" height="30" fill="url(#tile)" stroke="{INK}"/><rect x="-2" y="252" width="{W+4}" height="{H-246}" fill="url(#floor)" stroke="{INK}"/>'+carpet(170, 264, 162, 184)
    # мастер пишет большой лист на колене
    s += G(seated(blue, '#f0dcaa', '#a5302a', 'turb', '#e2dccf', 1, '', 8), 112, 396, 1.900)
    pg = P('M-40,0L-30,-60L40,-66L46,-8Z', '#fbf3dc', INK, 1.200)+P('M-33,-5L-25,-54L34,-59L39,-12Z', 'none', GOLD, 2)+''.join(f'<path d="M{-20+i},{-46+i*9}c8,-7 12,6 20,-1c6,-6 10,5 16,-2q6,-5 9,1" stroke="#1c1412" stroke-width="2.200" fill="none"/><path d="M{0+i*2},{-52+i*9}h3" stroke="#a5302a" stroke-width="2"/>' for i in range(4))
    s += G(pg, 212, 388, 1.250)+'<path d="M176,312L206,340" stroke="#3a2418" stroke-width="5"/><path d="M176,312L206,340" stroke="#d9a04a" stroke-width="3"/>'+E(182, 316, 7, 5, '#efc9a0', INK, .7)
    s += G(P('M-14,0V-14H14V0Z', '#24406c', INK, .9)+'<path d="M-12,-7h24" stroke="#e6c676" stroke-width="1.500"/>'+E(0, -14, 14, 4, '#1c1412', INK, .8)+'<path d="M-4,-16L-12,-40M2,-16L4,-42M8,-16L18,-38" stroke="#b8803f" stroke-width="3"/>', 292, 414, 1.200)
    s += G(standing(rust, '#f0dcaa', '#1f3a63', 'pap', ''), 300, 352, 1.100, True)
    s += ''.join(E(x, 440, 9, 5, '#f4ecd9', INK, .8)+E(x, 439, 6, 3, c) for x, c in ((180, '#b5322b'), (204, '#1f5f8e'), (228, '#d9a93e'), (252, '#2f6a45')))+G(book(), 62, 442, 1.300)+P('M108,446h44l4,-8h-44z', '#a5302a', INK, .9)
    return s
# ---- 10. Ковёр: стан и ткачихи
def xalca():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="url(#wall)"/>'+f'<rect x="-2" y="-2" width="{W+4}" height="14" fill="#7a4522" stroke="{INK}"/>'
    s += ''.join(f'<path d="M{x},12v{14+(i*7) % 12}" stroke="#6b4a34" stroke-width="1.500"/>'+G(P('M-9,0C-14,14 -10,34 0,40C10,34 14,14 9,0Z', c, INK, .9)+'<path d="M-9,8q9,6 18,0M-11,18q11,7 22,0M-8,29q8,5 16,0" stroke="#3a2418" stroke-width=".8" fill="none" opacity=".6"/>', x, 26+(i*7) % 12, .95) for i, (x, c) in enumerate(((18, '#a5302a'), (322, '#24406c'), (322-30, '#d9ab45'), (48, '#2f5f45'))))
    # стан во всю стену
    s += '<path d="M70,60V330M270,60V330" stroke="#3a2418" stroke-width="15"/><path d="M70,60V330M270,60V330" stroke="#8a5330" stroke-width="12"/>'+P('M52,58H288V72H52Z', '#a5662f', INK, 1.100)+P('M52,312H288V328H52Z', '#a5662f', INK, 1.100)+''.join(f'<path d="M{x},72V170" stroke="#f0e4c6" stroke-width="1.900"/>' for x in range(82, 262, 5))
    s += P('M78,168H262V312H78Z', '#8d1f22', INK, 1.200)+P('M84,170H256V306H84Z', '#1f3a63', GOLD, 1.600)+P('M98,170H242V292H98Z', '#9e2620', GOLD, 1.600)
    s += ''.join(P(f'M{x},{y-6}l6,6l-6,6l-6,-6z', c, '#f0dcaa', .8) for i, (x, y) in enumerate([(91, y) for y in range(182, 304, 17)]+[(249, y) for y in range(182, 304, 17)]+[(x, 299) for x in range(108, 240, 16)]) for c in (('#e0b65a', '#a5302a')[i % 2],))
    s += P('M170,186L214,232L170,278L126,232Z', '#1f3a63', GOLD, 2)+P('M170,202L200,232L170,262L140,232Z', '#f0e0b4', INK, .9)+P('M170,214L188,232L170,250L152,232Z', '#a5302a', INK, .9)+C(170, 232, 5, GOLD, INK, .8)+''.join(P(f'M{x},{y-9}l9,9l-9,9l-9,-9z', '#2f5f45', GOLD, 1.300) for x in (112, 228) for y in (188, 276))+P('M78,164h184v8h-184z', '#e8d6a6', INK, .8)
    s += f'<rect x="-2" y="336" width="{W+4}" height="{H-330}" fill="url(#floor)" stroke="{INK}"/>'+carpet(170, 366, 164, 90, '#d9c08a', '#2f5f45')
    back = lambda rb, vl, sh: P('M-33,0C-41,-10 -36,-25 -20,-30L16,-31C32,-29 45,-15 41,-2C36,3 -26,3 -33,0Z', rb)+P('M-19,-28C-23,-44 -20,-60 -8,-65C4,-67 14,-64 18,-56C22,-46 19,-36 17,-28Z', rb)+P('M-20,-34C-8,-30 8,-30 18.500,-34L18,-28C6,-25 -8,-25 -20,-28Z', sh, INK, .7)+P('M-12,-82C-13,-96 -5,-102 0,-102C8,-102 14,-94 12,-82C15,-70 18,-58 16,-44C6,-38 -8,-38 -17,-44C-18,-58 -14,-70 -12,-82Z', vl, INK, 1)+P('M12,-60C22,-64 30,-76 34,-90L40,-87C38,-70 30,-54 18,-48Z', rb)+E(37, -91, 4, 3.500, '#efc9a0', INK, .6)
    s += G(back(green, '#f7f1e3', '#a5302a'), 78, 414, 1.260)+G(back(blue, '#e6a23c', '#8e1f1f'), 176, 420, 1.260)+G(back(plum, '#f0c9c0', '#2f6a55'), 270, 414, 1.260)
    s += ''.join(C(x, y, 11, c, INK, 1)+f'<path d="M{x-9},{y-3}q9,-7 18,1M{x-10},{y+3}q10,-7 20,1M{x-4},{y-10}q8,10 1,20" stroke="#fff" stroke-width=".9" fill="none" opacity=".55"/>' for x, y, c in ((26, 446, '#c8392f'), (48, 452, '#24406c'), (296, 452, '#d9ab45'), (318, 446, '#2f7f6a'), (232, 456, '#f2e6c8')))
    return s
# ---- 11. Рамазан и жертва: праздник Гурбан
def qurban():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = sky()+cloud(20, 40, .7)+rocks(lambda x: 108+16*math.sin(x*.03+4), 200, -10, W+10, 14, 51)
    s += house(196, 216, 70, 44, '#ead6ae', 1)+house(262, 222, 74, 50, '#e3c190', 0)+minaret(60, 216, 130)+P('M84,214V150H164V214Z', grad(BR, BR2), INK, 1)+bricks(84, 164, 150, 214)+P('M92,150C84,122 112,118 124,96C136,118 164,122 156,150Z', grad('#3f86a8', '#1f4f7a'), INK, 1)+arch(124, 16, 164, 214, '#3a2018')
    s += ground(lambda x: 210+4*math.sin(x*.02), '#e6d6bd', '#d3bd96', '#a08a5c')+crowd(182, 322, 282, 4, .9, 6, [sand, rust, teal, plum])
    s += ground(lambda x: 280+6*math.sin(x*.02+1), '#3f6b4a', '#1f4534', '#1a3527')+flowers(40, 300, 464, 13)
    rm = lambda x, y, c, k, fl=False: sheep(x, y, c, fl, k)
    s += ''.join(rm(x, y, c, k, fl) for x, y, c, k, fl in ((36, 316, '#f4eee0', 1.3, False), (92, 326, '#e6d9bd', 1.4, True), (30, 362, '#5a463c', 1.5, False), (110, 372, '#f4eee0', 1.6, False), (56, 414, '#f4eee0', 1.8, True), (150, 420, '#e0cfae', 1.8, False)))
    s += G(standing('url(#cking)', '#2f6f9a', '#8e1f1f', 'papk', '#1c1412'), 214, 420, 1.350)+G(standing(green, '#f0dcaa', '#1f3a63', 'turb', '#d8d2c6'), 292, 414, 1.250, True)
    s += G(seated(rust, '#e6d2a4', '#6b4a34', 'grey', '#8d8478', 1), 268, 462, 1, True)
    return s
# ---- 12. Качаги на перевале
def qacaq():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = sky('dusk')+rocks(lambda x: 60+abs(x-150)*-.02+ (0 if x < 110 or x > 210 else 120), 330, -10, W+10, 20, 61)
    s += ground(lambda x: 236+4*math.sin(x*.03), '#e6d6bd', '#cba873', '#94754a')+G(camel('#c99a62', '#7d5630', blue), 162, 330, .62)+G(camel('#b98a55', '#6d4a28', red), 212, 336, .7)
    s += rocks(lambda x: 250+max(0, 90-abs(x-170))*1.3, 470, -10, W+10, 21, 14)
    man = lambda rb, i, ht, bd: standing(rb, i, '#6b4327', ht, bd)+G(musket(), 14, -64, .95, rot=-14)+E(4, -64, 4, 3, '#efc9a0', INK, .5)+E(30, -70, 4, 3, '#efc9a0', INK, .5)
    s += G(man(red, '#f0dcaa', 'papk', '#1c1412'), 58, 296, 1.250)+G(man(blue, '#e6c676', 'pap', '#6b3a1e'), 292, 306, 1.200, True)+G(man(green, '#f0dcaa', 'grey', '#1c1412'), 96, 454, 1.450)+G(man(rust, '#24406c', 'pap', '#3a2a20'), 262, 458, 1.450, True)
    return s
ALL = {k.__name__: k for k in (novruz, ulduz, cekirtke, asiq, toy, ov, kahriz, hekim, xettat, xalca, qurban, qacaq)}
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for k in sys.argv[1:] or ALL:
        m.DEF.clear(); setup(); pats(); s = ALL[k](); open(f'{here}/out/ev_{k}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="3 3 {W-6} {H-6}" width="{W}" height="{H-1.900:.0f}"><defs>{"".join(dict.fromkeys(m.DEF))}{HAND}</defs><g filter="url(#hand)">{s}</g></svg>')
