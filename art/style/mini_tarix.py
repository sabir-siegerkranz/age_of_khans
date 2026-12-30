"""Миниатюра летописи: мирза пишет под чинарой, мимо идёт поход к крепости.  python3 mini_tarix.py -> out/tarix.svg"""
import mini as m, math, os
from mini import *
from scenes import rug, wrap
from mini_know import rahle, books
from mini_hadise import rider, pats, camel
from mini_city import house, minaret
from mini_city4 import wall, gate
W, H = 1000, 250
def flag(x, y, h, c, c2, k=1): return f'<path d="M{x},{y}V{y-h}" stroke="{INK}" stroke-width="3.400"/><path d="M{x},{y}V{y-h}" stroke="#c1893e" stroke-width="2"/>'+C(x, y-h-3, 3.500, '#e0b65a', INK, .7)+G(P('M0,0C-14,-7 -26,8 -46,0L-40,13L-48,28C-28,36 -16,22 0,30Z', c, INK, .9)+P('M-7,7C-16,3 -24,12 -36,8L-34,20C-24,25 -16,16 -7,22Z', c2, INK, .5), x, y-h+2, k)
def scene():
    setup(); pats(); red, blue, green, plum, sand, white, rust, teal = palette(); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'
    for a in ((330, 30, .8, 0), (640, 24, .8, 1), (770, 48, .6, 0)): s += cloud(*a[:3], bool(a[3]))
    s += rocks(lambda x: 92+16*math.sin(x*.012+1)+9*math.sin(x*.035)-max(0, 90-abs(x-890))*.30, 152, -10, W+10, 15, 41)
    s += G(house(838, 78, 42, 24, '#ead6ae', 0)+house(884, 78, 46, 32, '#efd9a8', 1)+minaret(828, 82, 44)+wall(808, 956, 100, 22, (808, 956), 24, 40)+gate(882, 102, 46, 40), -12, 22)
    low = lambda x: 168+6*math.sin(x*.009+1)+3*math.sin(x*.04); mead = lambda x: 134+5*math.sin(x*.01+2); line = lambda q: ' '.join(f'L{x},{f(q(x))}' for x in range(0, W+1, 20))
    s += P(f'M0,{H}L0,{f(mead(0))}{line(mead)}L{W},{H}Z', grad('#e3cdd3', '#c9a9b4'), '#a07f92', .8)
    s += P('M860,124C858,130 905,132 900,146C892,160 850,164 840,178H884C900,166 928,160 926,142C922,130 882,132 880,124Z', '#ead9b8', '#a08055', .8)
    s += P(f'M0,{H}L0,{f(low(0))}{line(low)}L{W},{H}Z', grad('#3f6b4a', '#1f4534'), '#1a3527', 1); m.R.seed(6); used = []
    for i in range(560):
        x, y = m.R.uniform(4, W-4), m.R.uniform(152, H-3)
        if all((x-a)**2+((y-b)*1.5)**2 > (30 if y > low(x) else 60)**2 for a, b in used): used.append((x, y))
    for x, y in sorted(used, key=lambda q: q[1]): s += tuft(x, y, .7+(y-150)/480)
    for x, h in ((976, 92), (960, 66)): s += cypress(x, 176, h, h*.15)
    # летописец с учеником под чинарой
    s += branchy(52, 216, 168, chinar, 33, .8, .06)+rug(140, 196, 78, 104, 46, 'url(#rug)', '#1f3a63')+G(books(0, 0, 4, 12), 66, 234, 1)
    s += G(seated(white, '#2f6f9a', '#8e1f1f', 'turb', '#e2dccf', 2, '', 6), 116, 230, 1.080)+G(rahle(), 172, 234, 1.050)+G(seated(rust, '#24406c', '#f0dcaa', 'pap', '', 0), 214, 222, .92, True)
    # поход: обоз, знамёна, хан впереди
    s += G(camel('#c99a62', '#7d5630', 'url(#cgreen)'), 318, 224, .86)+G(standing(sand, '#24406c', '#a5302a', 'grey', '#3a2a20'), 384, 226, .8)
    s += flag(452, 214, 142, '#2f5f45', '#e6c676')+G(rider(horse('#8a4a2c', '#3f2018', '#241814', 'url(#cblue)'), plum, '#e6c676', '#2f6a55', 'helm', '#241712', 'spear'), 474, 226, .84)
    s += flag(566, 214, 146, '#1f3a63', '#e6c676')+G(rider(horse('#5a4a44', '#241c1a', '#141010', 'url(#cred)'), teal, '#f0dcaa', '#a5302a', 'grey', '#6b3a1e'), 586, 230, .84)
    s += flag(680, 214, 152, '#a5302a', '#d9ab45', 1.080)+G(rider(horse('#ece4d6', '#a89a86', '#5a4a40', 'url(#cred)'), 'url(#cking)', '#2f6f9a', '#8e1f1f', 'papk', '#1c1412', 'point'), 704, 232, .94)
    for x in (806, 834, 862): s += G(standing(blue if x != 834 else red, '#f0dcaa', '#1f3a63', 'helm' if x != 834 else 'pap', '#241712', 'spear'), x, 214, .52)
    return s
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__)); open(here+'/out/tarix.svg', 'w').write(wrap(scene(), W, H)); print('tarix.svg')
