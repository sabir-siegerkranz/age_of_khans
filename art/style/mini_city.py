"""Миниатюра города: крепость на скале, как Шуша.  python3 mini_city.py -> out/city.svg"""
import mini as m, math, os
from mini import *
BR, BR2 = '#e2c79a', '#c79f6c'
def merl(x0, x1, y, w=9, h=8, c=BR):
    n = max(1, int((x1-x0)/w)); w = (x1-x0)/n; return ''.join(P(f'M{f(x0+i*w+.8)},{y}v{-h+3}l{f(w/2-.8)},-3l{f(w/2-.8)},3v{h-3}Z', c, INK, .7) for i in range(n))
def bricks(x0, x1, y0, y1): return ''.join(f'<path d="M{f(x)},{y}h6" stroke="#9a7444" stroke-width=".6"/>' for y in range(int(y0)+6, int(y1), 7) for x in range(int(x0)+3+(y % 2)*7, int(x1)-6, 15))
def tower(x, y, w, h): return P(f'M{x-w/2-2},{y}L{x-w/2},{y-h}H{x+w/2}L{x+w/2+2},{y}Z', grad(BR, BR2))+bricks(x-w/2, x+w/2, y-h, y)+P(f'M{x-w/2-3},{y-h}h{w+6}v-6h{-w-6}Z', '#8e2f27', INK, .8)+merl(x-w/2-3, x+w/2+3, y-h-6)+P(f'M{x-3},{y-h*.45}v-10q3,-5 6,0v10Z', '#2a1a14')
def house(x, y, w, h, c, kind=0):
    s = P(f'M{x},{y}V{y-h}H{x+w}V{y}Z', grad(c, mix(c, '#8a6238', .35)))+P(f'M{x-3},{y-h}h{w+6}v-4h{-w-6}Z', '#7a4a2e', INK, .7)
    n = max(1, int(w/14)); s += ''.join(P(f'M{f(x+(i+.5)*w/n-3.500)},{y-h*.35}v-9q3.500,-6 7,0v9Z', ('#24406c', '#8e2f27', '#2f5f45')[(i+kind) % 3], INK, .6) for i in range(n))
    if kind == 1: s += P(f'M{x+w*.2},{y-h-4}C{x+w*.15},{y-h-26} {x+w*.45},{y-h-24} {x+w/2},{y-h-36}C{x+w*.55},{y-h-24} {x+w*.85},{y-h-26} {x+w*.8},{y-h-4}Z', grad('#3f86a8', '#1f4f7a'))+f'<path d="M{x+w/2},{y-h-36}v-8" stroke="#8f6420" stroke-width="1.500"/>'
    return s
def minaret(x, y, h): return P(f'M{x-6},{y}L{x-4.500},{y-h}H{x+4.500}L{x+6},{y}Z', grad(BR, BR2))+''.join(f'<path d="M{x-5.5},{f(y-h*t)}l11,-4" stroke="{c}" stroke-width="2"/>' for t, c in ((.3, '#2f6f9a'), (.45, '#8e2f27'), (.6, '#2f6f9a'), (.75, '#8e2f27')))+P(f'M{x-8},{y-h}h16v-5h-16Z', '#2f6f9a', INK, .7)+P(f'M{x-4},{y-h-5}v-9h8v9Z', BR, INK, .7)+P(f'M{x-6},{y-h-14}Q{x},{y-h-20} {x},{y-h-27}Q{x},{y-h-20} {x+6},{y-h-14}Z', '#2f6f9a', INK, .7)
def scene(W=1060, H=230):
    setup(); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'+cloud(120, 36, .8)+cloud(900, 44, .9, True)
    s += rocks(lambda x: 88+26*math.sin(x*.012+1.500)+12*math.sin(x*.035), H, -10, W+10, 17, 12); top = 142
    for x, y, w, h, c, k in ((330, 118, 62, 30, '#ead6ae', 0), (400, 112, 54, 34, '#e0b88a', 2), (610, 110, 60, 32, '#ead6ae', 0), (676, 118, 66, 28, '#e3c190', 2), (300, 142, 70, 34, '#e3c190', 2), (374, 142, 58, 30, '#f0dfbd', 0), (590, 142, 64, 34, '#f0dfbd', 1), (660, 142, 56, 28, '#ddb584', 0), (722, 142, 50, 34, '#ead6ae', 2)): s += house(x, y, w, h, c, k)
    s += minaret(462, top, 84)+minaret(562, top, 84)+house(474, top, 76, 44, '#efd9a8', 1)
    for x, h in ((446, 58), (580, 54), (290, 46), (784, 50)): s += cypress(x, top, h, h*.16)
    s += rocks(lambda x: (158 if 235 < x < 835 else 158+min(abs(x-235), abs(x-835))*.42), H+20, 90, 980, 17, 5)
    s += P('M250,172V138H820V172Z', grad(BR, BR2))+bricks(250, 820, 138, 172)+merl(250, 820, 138, 10, 9)
    for x in (250, 350, 445, 625, 720, 820): s += tower(x, 176, 28, 44)
    s += P('M500,178V122H570V178Z', grad('#efd9a8', BR2))+merl(500, 570, 122, 10, 9)+P('M517,178V152C517,138 530,138 535,130C540,138 553,138 553,152V178Z', '#1f3f7a', '#e2b851', 2)+P('M522,178V154C522,144 531,143 535,137C539,143 548,144 548,154V178Z', '#3a2018', INK, .8)+P(f'M512,178C500,196 470,205 452,{H}H560C556,205 566,192 558,178Z', '#e3cdb0', '#a08055', .8)
    low = lambda x: 206+7*math.sin(x*.011)+3*math.sin(x*.05); d = lambda a, b: P(f'M{a},{H}L{a},{f(low(a))}'+' '.join(f'L{x},{f(low(x))}' for x in range(a, b+1, 10))+f'L{b},{H}Z', grad('#3f6b4a', '#1f4534'), '#1a3527', 1)
    s += d(0, 450)+d(562, W); m.R.seed(9)
    for i in range(70):
        x = m.R.uniform(8, W-8); y = m.R.uniform(low(x)+6, H-3)
        if not 440 < x < 572: s += tuft(x, y, .75)
    s += branchy(120, 218, 96, almond, 7, .9, .1)+branchy(930, 220, 100, chinar, 15, .8, -.1)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="3 3 {W-6} {H-6}" width="{W}" height="{H-1}"><defs>{"".join(m.DEF)}{HAND}</defs><g filter="url(#hand)">{s}</g></svg>'
if __name__ == '__main__': open(os.path.dirname(os.path.abspath(__file__))+'/out/city.svg', 'w').write(scene())
