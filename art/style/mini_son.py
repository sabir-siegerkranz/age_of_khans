"""Две большие миниатюры конца партии: опустевший шатёр и торжество.  python3 mini_son.py [suqut bayram] -> out/son_*.svg, дальше son.sh"""
import mini as m, math, os, sys
from mini import *
from mini_hadise import pats, arch, GOLD
from mini_city import house, minaret, tower, merl
from mini_city4 import gate, wall
from mini_know import rahle
from scenes import rug, cut
import mini_ev2 as e
W, H = 480, 740
def ground(fn, a, b, st): return P(f'M-4,{H+4}L-4,{f(fn(-4))}'+' '.join(f'L{x},{f(fn(x))}' for x in range(-4, W+9, 8))+f'L{W+4},{H+4}Z', grad(a, b), st, 1)
def bare(u, v): return ''.join(f'<path d="M{f(u)},{f(v)}l{f(m.R.uniform(-9, 9))},{f(-m.R.uniform(5, 13))}" stroke="#5a3d28" stroke-width="1"/>' for _ in range(2))
def leaf(x, y, c, r): return G(P('M0,4L-1,1L-5,2.500L-3.500,-.5L-5.500,-3.500L-2,-3L0,-7L2,-3L5.500,-3.500L3.500,-.5L5,2.500L1,1Z', c, INK, .4), x, y, 1.2, rot=r)
def crow(x, y, k=1, flip=False): return G('<path d="M-2,-3v6M3,-3v6" stroke="#1a1414" stroke-width="1.300"/>'+P('M-19,1L-8,-7C-5,-13 3,-15 8,-13C10,-19 17,-20 19,-15L26,-12L18,-11C17,-5 10,-1 2,-2C-5,-2 -11,0 -19,1Z', '#241c22', '#0e0a0c', .8)+P('M-14,-2C-8,-9 0,-10 6,-8C1,-4 -7,-2 -14,-2Z', '#4a3f4c', 'none')+C(15.5, -15, 1, '#f0dcaa'), x, y, k, flip)
def smoke(x, y, k, o=.6): return G(f'<g opacity="{o}">'+P('M-4,0C-12,-14 6,-22 -2,-38C-10,-54 12,-62 4,-80C-2,-96 20,-104 16,-122C30,-106 12,-92 20,-76C28,-58 8,-52 14,-36C20,-20 6,-14 6,0Z', '#6d6478', '#4a4256', .8)+'</g>', x, y, k)
def banner(x, y, h, c, c2, k=1): return f'<path d="M{x},{y}V{y-h}" stroke="{INK}" stroke-width="4"/><path d="M{x},{y}V{y-h}" stroke="#c1893e" stroke-width="2.400"/>'+C(x, y-h-4, 4.5, '#e0b65a', INK, .8)+G(P('M0,0C14,-9 28,8 52,-2L44,14L54,32C30,40 16,24 0,33Z', c, INK, 1)+P('M7,7C17,2 26,14 40,7L36,18L40,26C27,29 17,18 7,25Z', c2, INK, .6), x, y-h+3, k)
def suqut():
    red, blue, green, plum, sand, white, rust, teal = palette(); cold = (('#7f7a9c', '#5a5678'), ('#a08aa0', '#6e5c78'), ('#b98f86', '#7a5a62'), ('#8a92a8', '#5c6480'), ('#a89a9c', '#6f6270'))
    s = f'<rect width="{W}" height="{H}" fill="{grad("#39406e", "#e0945c")}"/>'+C(356, 232, 40, '#f3c274')+C(356, 232, 32, '#f8dc9c')
    m.R.seed(4); s += ''.join(C(m.R.uniform(6, W-6), m.R.uniform(8, 110), m.R.choice((.8, 1.1, 1.5)), '#fbeab0') for _ in range(34))
    for a in ((40, 74, 1.1, 0), (300, 52, .9, 1), (196, 128, .8, 0)): s += '<g opacity=".55">'+cloud(*a[:3], bool(a[3]))+'</g>'
    s += rocks(lambda x: 214+26*math.sin(x*.018+1)+12*math.sin(x*.05), 330, -10, W+10, 18, 21, cold)
    # взятая крепость дымит, победители уходят с добычей и знамёнами
    s += smoke(78, 262, 1.15, .75)+smoke(140, 250, .9, .6)+wall(24, 178, 322, 40, (24, 178), 30, 66)+gate(104, 326, 62, 62)
    s += P('M52,322V296L60,302L66,286L76,300L84,292V322Z', '#2a1c1c', 'none')+P('M150,284l10,8l6,-6l6,12v24h-24z', '#2a1c1c', 'none')
    s += ground(lambda x: 330+7*math.sin(x*.012+2), '#c2a196', '#93747a', '#6a5060')
    s += P('M104,328C120,344 230,344 300,352C370,360 430,356 486,364L486,378C420,370 350,374 290,366C220,358 120,360 92,328Z', '#dcbd9c', '#9a7560', .8)
    for i, x in enumerate((262, 300, 338, 376, 414, 452)):
        y = 358+(i % 2)*5+i*1.2; s += (banner(x-4, y, 62, '#5b4a86', '#d9c06a', .5) if i in (1, 4) else '')+G(e.rider(horse(('#4a3428', '#6b4430', '#3a2f2c')[i % 3], '#201612', '#141010', '#5b4a86'), ('#4b3f78', '#6a5a94')[i % 2], '#d9c06a', '#2a1c2c', 'helm', '#241712', 'spear'), x, y, .36)
    s += ground(lambda x: 432+9*math.sin(x*.013+.5), '#6d7158', '#3a4438', '#26302a')
    # голая чинара с вороной
    s += branchy(418, 512, 330, bare, 19, .95, -.08)+crow(352, 268, 1, True)+crow(446, 226, .9)
    # шатёр: кровля просела, полог сорван, внутри пусто
    X, Y = 214, 566
    for d, yy in ((1, 14), (-1, 16)): s += f'<path d="M{X+d*150},{Y-120}L{X+d*204},{Y+yy}" stroke="{INK}" stroke-width="2"/><path d="M{X+d*150},{Y-120}L{X+d*204},{Y+yy}" stroke="#efe0b6" stroke-width=".9"/>'
    t = marquee(290, 142)
    t += P('M-145,0V-142H-96L-104,-96L-90,-70L-108,-38L-98,0Z', '#2a1a1c', INK, 1)+P('M-96,-142L-104,-96L-90,-70L-108,-38L-98,0H-88C-92,-20 -84,-40 -80,-66C-84,-90 -90,-120 -86,-142Z', '#7e1f20', INK, .9)
    t += P('M46,-160L60,-171L78,-163L92,-150L78,-146L70,-154Z', '#2a1a1c', INK, .9)+P('M-74,-160L-62,-170L-52,-158L-60,-149Z', '#2a1a1c', INK, .9)+P('M78,-146L70,-154L62,-130L74,-112L80,-126Z', '#a5302a', INK, .9)
    t += '<path d="M104,-132L112,-84L106,-60M20,-120L26,-96" stroke="#2a1a1c" stroke-width="3" fill="none"/>'
    s += G(t, X, Y, 1, rot=-2)+crow(X-52, Y-172, 1.15)
    s += rug(X, Y-2, 150, 214, 124, 'url(#rug)', '#5a1a22')
    # пустая тахта, подушки вразброс
    s += P(f'M{X-60},{Y+14}V{Y-8}H{X+60}V{Y+14}Z', '#8a6a34', INK, 1)+P(f'M{X-56},{Y+11}V{Y-4}H{X+56}V{Y+11}Z', blue, INK, .6)+P(f'M{X-62},{Y-8}C{X-62},{Y-20} {X+62},{Y-20} {X+62},{Y-8}Z', 'url(#cking)')+E(X-40, Y-26, 19, 13, green, INK, .9)+G(E(0, 0, 19, 13, green, INK, .9), X+70, Y+22, 1, rot=28)
    cu = lambda c: E(3, 3, 32, 8, '#120c14', o='opacity=".35"')+P('M-27,-1C-31,-10 -25,-14 0,-14C27,-14 34,-10 30,-1C28,5 -24,5 -27,-1Z', c)
    s += G(cu(red), X-128, Y+54, 1.1, rot=-16)+G(cu(blue), X+132, Y+72, 1.1, rot=12)+G(cu(sand), X-60, Y+34, .95, rot=8)
    # на ковре: папаха хана, сломанная сабля, опрокинутый кувшин с разлитым шербетом
    s += E(X-14, Y+86, 42, 9, '#120c14', o='opacity=".4"')+G(G(hat('papk'), 0, 92), X-8, Y+80, 2.3, rot=-74)
    s += G(P('M0,0C26,-3 48,-10 62,-20L66,-14C50,-2 26,6 0,6Z', '#dfe4e6', INK, .9)+P('M-20,-2L0,-3V8L-20,7C-26,6 -26,-1 -20,-2Z', '#7a4522', INK, .8)+'<path d="M0,-9V14" stroke="#e0b65a" stroke-width="4"/>', X-136, Y+102, 1.05, rot=10)+G(P('M0,0C10,-6 18,-14 24,-26C24,-12 18,2 6,10Z', '#dfe4e6', INK, .9), X-46, Y+108, 1.05, rot=46)
    s += P(f'M{X+66},{Y+104}C{X+80},{Y+96} {X+104},{Y+100} {X+112},{Y+106}C{X+104},{Y+114} {X+76},{Y+114} {X+66},{Y+104}Z', '#6b1620', '#3a0c12', .8)+G(P('M-6,0C-14,-11 -5,-17 -5,-29H5C5,-17 14,-11 6,0ZM7,-9C18,-10 17,-20 20,-25', '#dfe6ea', INK, .9)+P('M-5,-29L0,-37L5,-29Z', '#e0b65a'), X+56, Y+100, 1.15, rot=-82)
    # поваленное знамя дома
    s += f'<path d="M298,716L446,640" stroke="{INK}" stroke-width="6"/><path d="M298,716L446,640" stroke="#c1893e" stroke-width="3.600"/><path d="M452,634l10,-14l2,10l9,-4l-12,16z" fill="#c1893e" stroke="{INK}" stroke-width=".9"/>'+C(296, 717, 6, '#e0b65a', INK, .9)
    s += P('M312,709L402,662C408,680 398,690 412,704L396,700L392,716L378,706L366,724L354,712C340,722 326,716 312,709Z', '#a5302a', INK, 1.1)+P('M340,704L386,680C388,690 384,694 388,700L376,698L366,708L356,702Z', '#d9ab45', INK, .7)
    # осёдланный конь без хозяина, голова опущена
    hs = horse('#ece4d6', '#a89a86', '#5a4a40', 'url(#cred)')
    s += E(408, 632, 62, 8, '#120c14', o='opacity=".35"')+G(hs, 412, 626, 1.0, True)+'<path d="M344,526C334,552 350,574 338,604" stroke="#8d2b22" stroke-width="2" fill="none"/>'
    s += crow(256, 722, 1.05)
    m.R.seed(9); s += ''.join(leaf(m.R.uniform(6, W-6), m.R.uniform(596, 734), m.R.choice(('#c9822f', '#a5502a', '#c9a24a')), m.R.randrange(360)) for _ in range(30))
    return s
def burst(x, y, r, c, c2, n=16):
    s = C(x, y, r*1.15, c, o='opacity=".13"')
    for i in range(n):
        a = i*2*math.pi/n; q = r*(1 if i % 2 else .72); u, v = x+math.cos(a)*q, y+math.sin(a)*q+q*.10; s += f'<path d="M{f(x+math.cos(a)*r*.2)},{f(y+math.sin(a)*r*.2)}Q{f(x+math.cos(a)*q*.7)},{f(y+math.sin(a)*q*.62)} {f(u)},{f(v)}" stroke="{c}" stroke-width="{1.9 if i % 2 else 1.3}" fill="none" stroke-linecap="round"/>'+C(u, v, 3 if i % 2 else 2.2, c2, INK, .4)
    return s+C(x, y, 3.5, '#fff6d8')
def lamps(x0, y0, x1, y1, sag, n):
    p = lambda t: (x0+(x1-x0)*t, y0+(y1-y0)*t+sag*4*t*(1-t)); s = f'<path d="M{x0},{y0}Q{(x0+x1)/2},{(y0+y1)/2+2*sag} {x1},{y1}" stroke="#e6c676" stroke-width="1.400" fill="none"/>'
    for i in range(1, n): x, y = p(i/n); c = ('#d23a35', '#e6b03a', '#2f8a6a', '#3e78b8')[i % 4]; s += C(x, y+8, 13, '#f8d078', o='opacity=".22"')+P(f'M{f(x-4.5)},{f(y+3)}C{f(x-7)},{f(y+9)} {f(x-4)},{f(y+14)} {f(x)},{f(y+16)}C{f(x+4)},{f(y+14)} {f(x+7)},{f(y+9)} {f(x+4.5)},{f(y+3)}Z', c, INK, .7)+C(x, y+9, 2.2, '#fff0b8')
    return s
def dancer(robe, inner, sash, h, beard, trousers='#24406c'):
    skin = '#efc9a0'
    return P('M-12,-34C-14,-20 -24,-12 -30,-2L-18,4C-10,-6 -2,-14 3,-22C8,-12 8,-2 6,8L18,8C22,-8 20,-22 14,-34Z', trousers, INK, .9)+P('M-30,-2l-8,7l5,6l15,-7zM6,8l0,9l19,1l-3,-6l-4,-4z', '#3a2a22', INK, .7)+P('M-15,-64C-18,-48 -24,-34 -30,-24C-14,-16 10,-16 27,-26C22,-38 17,-50 15,-64Z', robe)+P('M0,-64C2,-48 3,-32 2,-20L11,-21C11,-36 9,-50 6,-64Z', inner, INK, .6)+P('M-15,-60C-19,-76 -17,-88 -10,-93C-3,-96 6,-96 11,-93C17,-88 18,-76 15,-60Z', robe)+P('M-3,-95L2,-60L6,-60L8,-95C5,-92 0,-92 -3,-95Z', inner, INK, .6)+P('M-15.500,-64C-6,-61 6,-61 15.500,-64L15,-59C6,-56.500 -6,-56.500 -15.500,-59Z', sash, INK, .7)+P('M-11,-91C-22,-92 -34,-100 -42,-112L-36,-117C-29,-106 -20,-101 -9,-101Z', robe)+P('M12,-91C24,-90 34,-84 44,-88L43,-95C33,-92 22,-99 9,-101Z', robe)+E(-40, -116, 4, 3.200, skin, INK, .5)+E(46, -92, 4, 3.200, skin, INK, .5)+G(head(h, beard), 0, -30)
def bayram():
    red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="{grad("#13204a", "#4a5590")}"/>'
    m.R.seed(8); s += ''.join(C(m.R.uniform(6, W-6), m.R.uniform(8, 230), m.R.choice((.9, 1.2, 1.7)), '#fbeab0') for _ in range(60))
    s += burst(110, 92, 58, '#f3b93e', '#ffe9a0', 20)+burst(366, 74, 50, '#e8604a', '#ffd0a0', 18)+burst(238, 150, 36, '#74c0a6', '#e2f6dc', 16)+burst(438, 176, 30, '#f3b93e', '#ffe9a0', 14)+burst(30, 200, 28, '#c98ad0', '#f6dcf4', 14)
    # город за стеной, огни в окнах
    night = (('#4f5f96', '#33427a'), ('#6a6aa0', '#444a82'), ('#5a7a9c', '#3a5478'), ('#7a6e9c', '#4c4478')); s += rocks(lambda x: 236+16*math.sin(x*.02+2), 330, -10, W+10, 18, 5, night)
    dome = lambda x, y, r: P(f'M{x-r*1.05},{y}V{y-10}H{x+r*1.05}V{y}Z', '#efd9a8', INK, .8)+P(f'M{x-r},{y-10}C{x-r*1.2},{y-r*.9:.0f} {x-r*.5},{y-r*1.35:.0f} {x},{y-r*1.9:.0f}C{x+r*.5},{y-r*1.35:.0f} {x+r*1.2},{y-r*.9:.0f} {x+r},{y-10}Z', grad('#3f9ab0', '#1f5f7e'), INK, 1)+C(x, y-r*1.95, 2.6, '#e0b65a', INK, .6)
    s += house(24, 326, 70, 40, '#ead6ae', 1)+dome(110, 322, 30)+house(382, 326, 76, 44, '#efd9a8', 0)+dome(352, 322, 26)+minaret(58, 330, 122)+minaret(424, 330, 122)
    s += lamps(58, 196, 140, 222, 14, 5)+lamps(340, 222, 424, 196, 14, 5)
    s += wall(-10, 490, 372, 46, (26, 454), 38, 78)
    s += banner(92, 330, 66, '#a5302a', '#d9ab45', .9)+banner(362, 330, 66, '#2f6a55', '#e6c676', .9)
    s += f'<rect x="-4" y="372" width="{W+8}" height="{H-364}" fill="url(#floor)" stroke="{INK}"/>'+P(f'M-4,372H{W+4}V380H-4Z', '#efe3c6', INK, .8)
    # горожане вдоль стены, с факелами
    s += e.crowd(18, 132, 452, 4, .92, 3, [green, sand, plum, blue])+e.crowd(348, 462, 452, 4, .92, 5, [rust, teal, red, sand])
    # айван с ханом, наследником и везиром
    X = 240
    s += P(f'M{X-104},470V232H{X+104}V470Z', 'url(#tile)', INK, 1.2)+P(f'M{X-112},234V218H{X+112}V234Z', '#143f66', INK, 1)+''.join(C(x, 226, 2.8, '#e6c676', INK, .5) for x in range(X-104, X+106, 13))
    s += arch(X, 86, 240, 470, '#f2e3ba')+arch(X, 76, 254, 470, 'url(#cking)')
    s += P(f'M{X-70},478V450H{X+70}V478Z', '#8e1f1f', GOLD, 2)+P(f'M{X-70},450C{X-70},438 {X+70},438 {X+70},450Z', blue)+E(X-52, 434, 17, 14, green, INK, .9)+E(X+52, 434, 17, 14, green, INK, .9)
    s += G(seated(red, '#f0dcaa', '#e0b65a', 'papk', '#cfc8bc', 1, '#4a2f22', 6), X, 446, 1.62)
    s += G(e.re.sub(r'<path d="M1\.500,-74\.300C4,[^>]*/>', '', standing(sand, '#a5302a', '#1f3a63', 'papk', '')), 158, 504, .98)+G(standing(plum, '#e6c676', '#2f6a55', 'turb', '#e2dccf', 'tray'), 326, 508, 1.16, True)
    # ковёр, угощение
    s += rug(X, 506, 150, 214, 214, 'url(#rug)', '#1f3a63')
    dish = lambda x, y, k: G(E(0, 2, 30, 10, '#120c14', o='opacity=".3"')+E(0, 0, 29, 9, '#e0b65a', INK, 1)+E(0, -2, 23, 6, '#c99a3c', INK, .6)+''.join(C(a, b, 5.2, c, INK, .7) for a, b, c in ((-12, -6, '#c8403a'), (0, -5, '#d9791f'), (12, -6, '#c8403a'), (-6, -12, '#e6b03a'), (6, -12, '#b5322b'), (0, -18, '#c8403a'))), x, y, k)
    s += dish(X, 536, 1.05)
    # пляшут двое, зурна, бубен, саз
    s += G(dancer(green, '#f0dcaa', '#a5302a', 'pap', '#1c1412', '#6b1f22'), 190, 652, 1.22)+G(dancer(rust, '#e6c676', '#1f3a63', 'pap', '#6b3a1e'), 298, 656, 1.22, True)
    pl = lambda rb, i, sh, ht, bd, t, x, y, k: seated(rb, i, sh, ht, bd, 0)+G(t, x, y, k)+E(4, -26, 4, 2.800, '#efc9a0', INK, .5)
    s += G(pl(blue, '#f0dcaa', '#a5302a', 'grey', '#d8d2c6', e.saz(.95), 2, -28, 1), 54, 632, 1.34)+G(pl(teal, '#f0dcaa', '#8e1f1f', 'pap', '#1c1412', e.gaval(), 26, -40, 1), 428, 636, 1.34, True)
    s += G(pl(plum, '#e6c676', '#2f6a55', 'turb', '#6b3a1e', e.gaval(), 26, -40, 1), 66, 724, 1.42)
    # мирза кончает летопись
    s += G(seated(white, '#2f6f9a', '#8e1f1f', 'turb', '#e2dccf', 0, '', 6), 424, 726, 1.42, True)+G(rahle(), 352, 728, 1.3)
    s += dish(214, 716, 1.1)
    return s
ALL = {k.__name__: k for k in (suqut, bayram)}
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for k in sys.argv[1:] or ALL:
        m.DEF.clear(); setup(); pats(); s = ALL[k](); open(f'{here}/out/son_{k}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="4 4 {W-8} {H-8}" width="{W}" height="{H}"><defs>{"".join(dict.fromkeys(m.DEF))}{HAND}</defs><g filter="url(#hand)">{s}</g></svg>')
