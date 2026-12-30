"""Миниатюра: казна хана. Мирза с книгой, весы, сундуки, караван и сельчане с податью.  python3 mini_divan.py -> out/divan.svg"""
import mini as m, math, os
from mini import *
def camel(c, dark, cloth_):
    leg = lambda x, b, o=0: P(f'M{x-5},-48C{x-6+b},-30 {x-3+b},-24 {x-3+b},-18L{x-4+b*.6},0L{x+5+b*.6},0L{x+3+b},-18C{x+5+b},-28 {x+8},-38 {x+9},-50Z', mix(c, dark, .35) if o else c, INK, .8)
    s = leg(-28, -5, 1)+leg(34, 5, 1)+P('M-42,-58C-50,-50 -48,-40 -50,-32', 'none', INK, 2)
    s += P('M-42,-52C-46,-66 -36,-74 -26,-76C-20,-93 -8,-94 -2,-78C6,-75 10,-93 20,-90C28,-86 28,-76 34,-68C41,-62 46,-66 50,-77C54,-91 56,-101 64,-105C70,-110 80,-108 88,-102C92,-99 90,-95 84,-95C76,-94 73,-92 71,-86C67,-70 60,-52 46,-46C38,-40 30,-40 24,-42C4,-36 -20,-38 -30,-42C-38,-42 -42,-46 -42,-52Z', grad(c, mix(c, dark, .3)))+P('M50,-77C46,-66 48,-56 54,-52C60,-58 66,-72 70,-84C64,-72 58,-70 50,-77Z', dark, 'none', 0, 'opacity=".35"')
    s += leg(-20, 3)+leg(26, 0)+P('M66,-106q-2,-6 3,-7q2,4 0,6Z', dark, INK, .5)+C(76, -103, 1.300, INK)+'<path d="M88,-99q-4,2 -8,1" stroke="#3a2418" stroke-width=".6" fill="none"/>'
    s += P('M-22,-78C-14,-72 8,-72 16,-80L24,-46C10,-38 -16,-38 -30,-46Z', cloth_, INK, .8)+'<path d="M-29,-50C-14,-42 10,-42 23,-50" stroke="#e2b851" stroke-width="2.200" fill="none"/>'+P('M-24,-74C-30,-60 -24,-50 -10,-50C2,-52 2,-68 -6,-78Z', 'url(#rug)', INK, .8)+P('M-12,-80C-16,-94 6,-96 6,-82C2,-76 -8,-76 -12,-80Z', '#d9c79c', INK, .7)
    s += '<path d="M72,-107L70,-92M71,-99L86,-97" stroke="#a5302a" stroke-width="1.500" fill="none"/>'+''.join(C(x, y, 2.300, '#e2b851', INK, .5) for x, y in ((57, -62), (62, -68)))+'<path d="M52,-62Q60,-58 66,-72" stroke="#a5302a" stroke-width="1.600" fill="none"/>'
    return s
def scales():
    s = '<path d="M-22,0L0,-78L22,0M0,-78L4,2" stroke="#3a2418" stroke-width="3.400" fill="none"/><path d="M-22,0L0,-78L22,0M0,-78L4,2" stroke="#b8803f" stroke-width="2" fill="none"/><path d="M0,-76v8" stroke="#3a2418"/>'+P('M-27,-66Q0,-73 27,-68L27,-65.500Q0,-70 -27,-63.500Z', '#e0b65a')
    for x, y, h in ((-26, -65, 32), (26, -67, 26)): s += f'<path d="M{x},{y}L{x-10},{y+h}M{x},{y}L{x+10},{y+h}M{x},{y}V{y+h}" stroke="{INK}" stroke-width=".6"/>'+P(f'M{x-12},{y+h}H{x+12}C{x+10},{y+h+8} {x-10},{y+h+8} {x-12},{y+h}Z', '#e0b65a')+(''.join(C(x+a, y+h-b, 2.600, '#f0cf72', '#8f6420', .6) for a, b in ((-5, 2), (0, 2), (5, 2), (-2.500, 5.500), (2.500, 5.500))) if x < 0 else P(f'M{x-5},{y+h}v-7h10v7Z', '#6d6a66'))
    return s
def chest(full=1):
    s = (P('M-20,-22C-14,-34 14,-34 20,-22Z', '#f0cf72', '#8f6420')+''.join(C(a, b, 3, '#f6dc8c', '#8f6420', .6) for a, b in ((-13, -24), (-6, -28), (1, -30), (8, -27), (14, -24), (-2, -24), (5, -23)))+P('M-24,-24L-20,-48L22,-48L24,-24Z', '#6d2a1f', INK, .8).replace('<path', '<path opacity="0"') if full else P('M-24,-22C-24,-38 24,-38 24,-22Z', '#8a3a26'))
    return s+P('M-24,-22H24V0H-24Z', '#8a3a26')+'<path d="M-16,-22V0M16,-22V0M-24,-22H24M-24,-1.500H24" stroke="#e0b65a" stroke-width="2.600"/>'+P('M-4,-20h8v8q-4,5 -8,0Z', '#e0b65a')
def sack(c='#d9c39a'): return P('M-11,0C-17,-10 -12,-22 -4,-25L-6,-31L7,-31L4,-25C13,-22 17,-9 11,0Z', grad(c, mix(c, '#7a5a34', .5)))+'<path d="M-5,-25.500h10" stroke="#a5302a" stroke-width="2"/><path d="M-7,-18q-3,8 0,15M5,-20q4,8 2,16" stroke="#3a2418" stroke-width=".5" fill="none" opacity=".6"/>'
def book(): return P('M-20,0L-16,-5C-9,-9 -3,-8 0,-5C3,-8 9,-9 16,-5L20,0C10,-3 4,-2 0,1C-4,-2 -10,-3 -20,0Z', '#f7f0de')+''.join(f'<path d="M{x},{y}l9,{d}" stroke="#7a5a34" stroke-width=".6"/>' for x, y, d in ((-14, -4.500, .3), (-13, -2.500, .3), (4, -4.500, -.6), (4.500, -2.500, -.6)))
def scene(W=1240, H=262):
    setup(); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'
    for a in ((250, 34, .8, 0), (980, 30, .9, 1)): s += cloud(*a[:3], bool(a[3]))
    s += rocks(lambda x: 74+20*math.sin(x*.012+2)+11*math.sin(x*.03), 145, -10, W+10, 15, 9); low = lambda x: 178+7*math.sin(x*.008)+3*math.sin(x*.04); mead = lambda x: 128+7*math.sin(x*.009+1)
    line = lambda q: ' '.join(f'L{x},{f(q(x))}' for x in range(0, W+1, 20)); s += P(f'M0,{H}L0,{f(mead(0))}{line(mead)}L{W},{H}Z', grad('#e3cdd3', '#c9a9b4'), '#a07f92', .8)
    for x, h in ((30, 92), (54, 70), (1212, 96), (1186, 72)): s += cypress(x, 142, h, h*.15)
    for x, y, k, a in ((130, 160, .62, ('#f4ecdb', '#a5302a', '#c8923f')), (1100, 158, .66, ('#ead9b8', '#1f3a63', '#a5302a'))): s += G(alachig(k, *a), x, y)
    s += P(f'M0,{H}L0,{f(low(0))}{line(low)}L{W},{H}Z', grad('#3f6b4a', '#1f4534'), '#1a3527', 1); m.R.seed(21); used = []
    for i in range(700):
        x, y = m.R.uniform(4, W-4), m.R.uniform(150, H-3)
        if all((x-a)**2+((y-b)*1.5)**2 > (30 if y > low(x) else 50)**2 for a, b in used): used.append((x, y))
    for x, y in sorted(used, key=lambda q: q[1]): s += tuft(x, y, .7+(y-140)/500)
    red, blue, green, plum, rust, white, teal = [cloth(*a) for a in (('red', '#9e2620', '#e9c25c'), ('blue', '#2b4a86', '#f0dca0', 13, 'plain'), ('green', '#2f5f45', '#e6c676', 13, 'ros'), ('plum', '#5a2f58', '#e6c676'), ('rust', '#cf5a22', '#f4e2ac', 13, 'plain'), ('white', '#efe6d0', '#b5463a'), ('teal', '#4d86a8', '#f0dca0', 13, 'plain'))]; cloth('king', '#f1e0b6', '#b5322b', 11, 'ros')
    X, Y = 640, 196; s += G(marquee(330, 118), X, Y, .92)
    s += P(f'M{X-196},{Y+58}L{X-164},{Y-8}L{X+164},{Y-8}L{X+196},{Y+58}Z', '#20345c', '#e6c676', 2.500)+P(f'M{X-176},{Y+48}L{X-150},{Y}L{X+150},{Y}L{X+176},{Y+48}Z', 'url(#rug)', '#e6c676', 1.500)
    s += G(chest(), X-6, Y+4, 1.05)+G(chest(0), X-62, Y+6, .9)+G(chest(0), X+50, Y+5, .9)
    s += G(seated(blue, '#f0dcaa', '#a5302a', 'turb', '#d8d2c6', 2, '', 5), X-112, Y+40, 1)+G(book(), X-66, Y+46, 1.15)+G(seated(green, '#e8b05a', '#a5302a', 'pap', '#2a1c17', 0), X+118, Y+40, 1, True)+G(scales(), X+42, Y+50, .9)+G(seated(rust, '#24406c', '#f0dcaa', 'grey', '#6b3a1e', 1), X-14, Y+58, .92)
    # караван слева
    for x, y, c, d, k in ((205, 226, '#c99a62', '#7d5630', .92), (318, 236, '#b98652', '#6b4526', .96)): s += G(camel(c, d, blue if x < 250 else 'url(#cred)'), x, y, k)
    s += '<path d="M292,136Q318,150 330,172M405,146Q420,170 424,178" stroke="#7a2420" stroke-width="1.200" fill="none"/>'+G(standing(red, '#f0dcaa', '#1f3a63', 'grey', '#3a2a20'), 432, 240, .86)
    s += ''.join(G(sack(c), x, y, k) for x, y, k, c in ((498-8, 246, .9, '#d9c39a'), (470, 252, .85, '#cbb083')))
    # сельчане справа
    s += G(standing(teal, '#f0dcaa', '#a5302a', 'grey', '#4a3a2e'), 868, 240, .86, True)+G(sack(), 892, 188, .9)+G(standing(white, '#a5302a', '#1f3a63', 'pap', '#241712', 'tray'), 930, 246, .88, True)+G(standing(plum, '#e6c676', '#2f6a55', 'turb', '#cfc8ba'), 984, 240, .86, True)+G(horse('#7d4a30', '#3a2018', '#241814', 'url(#cgreen)'), 1080, 244, .92, True)
    for x, y, c in ((1160, 246, '#f4eee0'), (1190, 238, '#5a4636'), (1214, 250, '#f4eee0')): s += G(P('M-3,-1v7M3,-1v7M12,-1v7M17,-1v7', 'none', INK, 1.500)+P(smooth([(-7, -4), (-5, -12), (2, -14), (9, -15), (17, -13), (21, -6), (17, 0), (7, 2), (-3, 1)]), c, INK, .7)+P('M18,-11C19,-17 25,-17 28,-12C30,-9 27,-7 24,-8C21,-7 18,-8 18,-11Z', mix(c, '#3a2a22', .55), INK, .6), x, y, 1, True)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="3 3 {W-6} {H-6}" width="{W}" height="{H-1}"><defs>{"".join(m.DEF)}<filter id="hand" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="1.5"/></filter></defs><g filter="url(#hand)">{s}</g></svg>'
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__)); open(here+'/out/divan.svg', 'w').write(scene()); print('divan.svg', os.path.getsize(here+'/out/divan.svg')//1024, 'KB')
