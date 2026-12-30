"""Миниатюра: встреча послов у границы. Слева их люди, справа наши, посередине послы и мирза. Два древка пустые: флаги вешает страница.  python3 mini_elchi.py -> out/elchi.svg"""
import mini as m, math, os
from mini import *
from scenes import rug, wrap
from mini_divan import chest
W, H = 1000, 250
def pole(x, y, h): return f'<path d="M{x},{y}V{y-h}" stroke="{INK}" stroke-width="4"/><path d="M{x},{y}V{y-h}" stroke="#c1893e" stroke-width="2.400"/>'+C(x, y-h-4, 4.500, '#e0b65a', INK, .8)+P(f'M{x-2.500},{y-h-8}L{x},{y-h-17}L{x+2.500},{y-h-8}Z', '#e0b65a', INK, .7)
def letter(): return P('M-13,2C-15,-14 -11,-28 -12,-42L11,-45C13,-30 10,-16 12,-1Z', '#fbf3dc', INK, .8)+''.join(f'<path d="M-8,{y}l15,-1.600" stroke="#5b4330" stroke-width=".9"/>' for y in (-30, -25, -20, -15))+P('M-6,-40q6,-6 12,-1l-1,5l-10,1z', '#2b4a86', '#e0b65a', .8)+C(3, -6, 3.200, '#b5322b', INK, .6)
def scene():
    setup(); red, blue, green, plum, sand, white, rust, teal = palette(); cloth('king', '#f1e0b6', '#b5322b', 11, 'ros'); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'
    for a in ((170, 30, .8, 0), (700, 26, .85, 1), (900, 44, .7, 0)): s += cloud(*a[:3], bool(a[3]))
    s += rocks(lambda x: 76+18*math.sin(x*.013+1)+10*math.sin(x*.031), 140, -10, W+10, 15, 12); low = lambda x: 166+6*math.sin(x*.009)+3*math.sin(x*.04); mead = lambda x: 126+6*math.sin(x*.01+1)
    line = lambda q: ' '.join(f'L{x},{f(q(x))}' for x in range(0, W+1, 20)); s += P(f'M0,{H}L0,{f(mead(0))}{line(mead)}L{W},{H}Z', grad('#e3cdd3', '#c9a9b4'), '#a07f92', .8)
    for x, h in ((24, 96), (46, 72), (978, 96), (954, 70)): s += cypress(x, 142, h, h*.15)
    for x, y, k, a in ((112, 154, .6, ('#f4ecdb', '#1f3a63', '#c8923f')), (884, 154, .6, ('#ead9b8', '#a5302a', '#1f3a63')), (196, 146, .44, ('#ead9b8', '#2f5f45', '#a5302a')), (812, 146, .44, ('#f4ecdb', '#a5302a', '#c8923f'))): s += G(alachig(k, *a), x, y)
    s += P(f'M0,{H}L0,{f(low(0))}{line(low)}L{W},{H}Z', grad('#3f6b4a', '#1f4534'), '#1a3527', 1); m.R.seed(31); used = []
    for i in range(620):
        x, y = m.R.uniform(4, W-4), m.R.uniform(146, H-3)
        if all((x-a)**2+((y-b)*1.5)**2 > (30 if y > low(x) else 50)**2 for a, b in used): used.append((x, y))
    for x, y in sorted(used, key=lambda q: q[1]): s += tuft(x, y, .7+(y-140)/500)
    X = 500; s += G(marquee(250, 112), X, 178, .94)+rug(X, 176, 168, 214, 62, 'url(#rug)', '#1f3a63')
    # древки: верх флага на высоте y-h
    s += pole(286, 214, 176)+pole(714, 214, 176)
    # послы и мирза между ними
    s += G(chest(0), X, 184, .8)+G(seated(white, '#2f6f9a', '#8e1f1f', 'turb', '#e2dccf', 2, '', 5), X-4, 214, .94)
    s += G(seated(teal, '#f0dcaa', '#a5302a', 'turb', '#3a2a20', 1), X-104, 226, 1.02)+G(letter(), X-56, 186, .8)+G(seated(rust, '#24406c', '#f0dcaa', 'pap', '#1c1412', 0), X+108, 226, 1.02, True)
    # их люди слева
    s += G(standing(green, '#f0dcaa', '#a5302a', 'helm', '#3a2a20', 'spear'), 246, 226, .9)+G(horse('#ece4d6', '#a89a86', '#5a4a40', 'url(#cblue)'), 158, 232, .92)+G(standing(sand, '#24406c', '#8e1f1f', 'grey', '#3a2a20', 'falcon'), 26, 230, .88)+G(standing(plum, '#e6c676', '#2f6a55', 'turb', '#8d8478', 'tray'), 96, 238, .9)
    # наши справа
    s += G(standing(red, '#f0dcaa', '#1f3a63', 'helm', '#1c1412', 'spear'), 754, 226, .9, True)+G(horse('#8a4a2c', '#3f2018', '#241814', 'url(#cred)'), 842, 232, .92, True)+G(standing(blue, '#f0dcaa', '#c8403a', 'pap', '#6b3a1e', 'tray'), 922, 236, .9, True)+G(standing(white, '#a5302a', '#1f3a63', 'pap', ''), 966, 230, .88, True)
    return s
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__)); open(here+'/out/elchi.svg', 'w').write(wrap(scene(), W, H)); print('elchi.svg')
