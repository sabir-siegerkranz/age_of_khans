"""Миниатюра: мастерская писарей (китабхане). Слева оружейники, в середине мирза с учениками, справа ремёсла и чужая наука.  python3 mini_know.py -> out/know.svg"""
import scenes as S
from scenes import *
W, H = 1240, 262
def rahle(): return P('M-15,0L9,-22L13,-22L-9,0ZM15,0L-9,-22L-13,-22L9,0Z', '#7a4522', INK, .7)+P('M-24,-24C-14,-31 -4,-29 0,-24C4,-29 14,-31 24,-24L21,-20C12,-25 4,-23 0,-19C-4,-23 -12,-25 -21,-20Z', '#fbf5e2', INK, .8)+'<path d="M-18,-25q7,-3 14,1M4,-24q7,-4 14,-1" stroke="#6b5236" stroke-width=".8" fill="none"/>'
def books(x, y, n, seed): # стопка книг в нише, корешками наружу
    R.seed(seed); s = ''
    for i in range(n):
        w = R.uniform(24, 34); c = R.choice(('#8e2a22', '#1f4f6a', '#2f5f45', '#6a3a5a', '#b5702a', '#23355f')); s += P(f'M{x-w/2},{y}h{w}v-7h{-w}z', c, INK, .6)+f'<path d="M{x-w/2+4},{y-3.500}h5M{x+w/2-9},{y-3.500}h5" stroke="{GD}" stroke-width="1.600"/>'; y -= 7
    return s
def globe(): return P('M-13,0H13L9,-5H-9ZM-2.500,-5v-9h5v9z', '#7a4522', INK, .7)+C(0, -32, 18, '#d9b355', INK, 1)+C(0, -32, 15.500, grad('#3f7fa0', '#1f466e'), INK, .7)+'<path d="M-15,-36Q0,-28 15,-36M-15,-28Q0,-20 15,-28M0,-47.500Q-9,-32 0,-16.500M0,-47.500Q9,-32 0,-16.500" stroke="#e8d6a6" stroke-width=".8" fill="none"/>'+''.join(C(x, y, 1.100, '#f6e7b4') for x, y in ((-8, -40), (5, -42), (10, -33), (-10, -29), (3, -24), (-3, -34)))+P('M-22,-34L22,-40L22,-37L-22,-31Z', GD, INK, .6)
def astro(): return C(0, 0, 13, GD, INK, 1)+C(0, 0, 9.500, '#f0d68c', INK, .6)+'<path d="M-9,-3L9,3M-4,8Q-6,-2 6,-7M0,-9.500V9.500" stroke="#6b4a17" stroke-width="1" fill="none"/>'+C(0, 0, 1.800, '#8e1f1f', INK, .4)+'<circle cx="0" cy="-16" r="3" fill="none" stroke="#8f6420" stroke-width="1.500"/>'
def musket(): return P('M-58,5C-60,-2 -50,-4 -40,-3L-16,-3L-16,2L-34,3C-44,4 -50,9 -58,5Z', '#7a4522', INK, .8)+P('M-18,-3H58V1H-18Z', '#aeb6bd', INK, .7)+P('M-18,1H34V3.500H-18Z', '#7a4522', INK, .5)+P('M-22,-3l2,-7l5,1l-1,6z', '#d8dde0', INK, .6)+''.join(f'<path d="M{x},-3.500v7.500" stroke="{GD}" stroke-width="2"/>' for x in (-6, 14, 32))
def cannon(): return P('M-30,-14L18,-21L20,-9L-30,-4C-35,-6 -35,-12 -30,-14Z', grad('#e0b865', '#9c6f2a'), INK, .9)+P('M17,-23h5v16h-5zM-14,-17h4v12h-4z', '#c8923f', INK, .7)+P('M-34,0L-6,-10L2,-8L-20,3Z', '#7a4522', INK, .8)+C(-6, -2, 11, '#8a5330', INK, 1)+C(-6, -2, 7.500, '#caa878', INK, .6)+''.join(f'<path d="M-6,-2l{f(9*math.cos(a))},{f(9*math.sin(a))}" stroke="#6b3a1e" stroke-width="2"/>' for a in (0, .785, 1.571, 2.356, 3.142, 3.927, 4.712, 5.498))+C(-6, -2, 2.500, GD, INK, .5)
def loom(): return P('M-34,0V-84H-29V0ZM29,0V-84H34V0Z', '#7a4522', INK, .8)+P('M-38,-84H38V-78H-38ZM-34,-14H34V-9H-34Z', '#8a5330', INK, .7)+''.join(f'<path d="M{x},-78V-46" stroke="#efe3c6" stroke-width="1"/>' for x in range(-26, 28, 4))+P('M-28,-46H28V-14H-28Z', 'url(#rug)', GD, 1.500)
def sheetmap(k=1): return P('M-26,2L-22,-34L30,-38L28,-2Z', '#f7edd2', INK, .8)+'<path d="M-16,-8L-12,-26H10L16,-10ZM-12,-26L-18,-30M10,-26L18,-32M16,-10L23,-6M-16,-8L-21,-3" stroke="#8e1f1f" stroke-width="1.200" fill="none"/><path d="M-8,-14h12M-6,-19h10" stroke="#1f3f7a" stroke-width="1"/>'
def tools(x, y): return ''.join(E(x+i*13, y, 5.500, 3, '#f4ecd9', INK, .6)+E(x+i*13, y-.6, 3.600, 1.700, c) for i, c in enumerate(('#b5322b', '#1f5f8e', '#d9a93e', '#2f6a45')))
def scene():
    setup(); red, blue, green, plum, sand, white, rust, teal = palette(); cloth('king', '#f1e0b6', '#b5322b', 11, 'ros')
    pat('tile', 24, 24, '<rect width="24" height="24" fill="#1f6f8e"/><path d="M12 1l3 6 6-1-3 6 3 6-6-1-3 6-3-6-6 1 3-6-3-6 6 1z" fill="#f2e3ba" stroke="#123c55" stroke-width=".8"/><circle cx="12" cy="12" r="3" fill="#c8923f"/>', 'scale(.8)')
    pat('wall', 46, 46, '<rect width="46" height="46" fill="#efdcb4"/><path d="M23 5c5 6 5 11 0 16c-5-5-5-10 0-16zM23 21v9M23 30q-7-1-8-7M23 30q7-1 8-7" fill="none" stroke="#d3b076" stroke-width="1.300"/><path d="M0 28c5 6 5 11 0 16M46 28c-5 6-5 11 0 16" fill="none" stroke="#d3b076" stroke-width="1.300"/>')
    pat('shebeke', 14, 14, '<rect width="14" height="14" fill="#c9852f"/><path d="M7 0l7 7-7 7-7-7z" fill="#a5302a"/><path d="M7 3.500l3.500 3.500L7 10.500 3.500 7z" fill="#2f6f9a"/><path d="M7 0l7 7-7 7-7-7zM7 0v3.500M7 10.500V14M0 7h3.500M10.500 7H14" stroke="#4a2a18" stroke-width="1.100" fill="none"/>')
    pat('floor', 34, 15, '<rect width="34" height="15" fill="#c98f5c"/><path d="M17 0L34 7.500 17 15 0 7.500z" fill="#b87b48" stroke="#7a4a28" stroke-width=".7"/>')
    F = 150; s = f'<rect width="{W}" height="{H}" fill="url(#wall)"/><rect x="-2" y="112" width="{W+4}" height="{F-110}" fill="url(#tile)" stroke="{INK}"/><rect x="-2" y="107" width="{W+4}" height="6" fill="{GD}" stroke="{INK}" stroke-width=".7"/><rect x="-2" y="{F}" width="{W+4}" height="{H-F+4}" fill="url(#floor)" stroke="{INK}"/><rect x="-2" y="-2" width="{W+4}" height="13" fill="#143f66" stroke="{INK}"/>'+''.join(C(x, 5, 2.400, '#e6c676', INK, .5) for x in range(10, W, 16))
    def arch(x, w, y0, y1, fill, st=GD): h = y1-y0; d = f'M{x-w},{y1}V{y0+h*.42:.0f}C{x-w},{y0+h*.18:.0f} {x-w*.3:.0f},{y0+h*.13:.0f} {x},{y0}C{x+w*.3:.0f},{y0+h*.13:.0f} {x+w},{y0+h*.18:.0f} {x+w},{y0+h*.42:.0f}V{y1}Z'; return P(d, fill, st, 5)+P(d, 'none', INK, 1)
    # окна в сад и ниши с книгами
    for x in (120, 1096): # сад виден только в проёме
        m.DEF.append(f'<clipPath id="win{x}"><path d="M{x-41},103V56C{x-41},38 {x-14},34 {x},25C{x+14},34 {x+41},38 {x+41},56V103Z"/></clipPath>')
        s += arch(x, 44, 22, 104, '#dcb55c')+f'<g clip-path="url(#win{x})">'+rocks(lambda q: 72+6*math.sin(q*.1), 103, x-44, x+46, 9, int(x))+f'<rect x="{x-44}" y="92" width="90" height="14" fill="#4f7d58" stroke="{INK}"/>'+cypress(x-20, 100, 56, 10)+cypress(x+24, 100, 46, 9)+'</g>'
    for i, x in enumerate((250, 352, 888, 990)): s += arch(x, 38, 24, 104, '#24476f')+f'<path d="M{x-37},66H{x+37}" stroke="{INK}" stroke-width="5"/><path d="M{x-37},66H{x+37}" stroke="#b8803f" stroke-width="3.200"/>'+books(x-12, 64, 3, i)+books(x-16, 102, 4, i+9)+books(x+18, 102, 2+i % 2, i+20)+(G(astro(), x+18, 50, .7) if i in (1, 2) else P(f'M{x+12},64c-5,-6 -3,-14 2,-16l-1,-5h8l-1,5c5,2 7,10 2,16z', '#2f7f9a', INK, .7))
    s += arch(620, 118, 14, 150, 'url(#shebeke)')+arch(620, 86, 34, 150, '#efe0bd')+arch(620, 74, 44, 150, 'url(#cking)')
    s += rug(620, F+4, 246, 306, 92, 'url(#rug)', '#1f3a63')
    # середина: мирза пишет, ученики слушают, трут краску и лощат бумагу
    s += P(f'M556,{F+22}V{F+6}H684V{F+22}Z', '#8e1f1f', INK, 1)+P(f'M556,{F+6}C556,{F-3} 684,{F-3} 684,{F+6}Z', blue)+E(572, F-6, 15, 12, green, INK, .9)+E(668, F-6, 15, 12, green, INK, .9)
    s += G(seated(white, '#2f6f9a', '#8e1f1f', 'turb', '#e2dccf', 2, '', 6), 616, F+6, 1.140)
    s += G(rahle(), 676, F+42, 1.100)+tools(560, F+40)
    s += G(seated(rust, '#24406c', '#f0dcaa', 'pap', '', 0), 512, F+46, .94)+G(sheetmap(), 566, F+72, .9)+G(seated(green, '#f0dcaa', '#a5302a', 'shir', '#3a2a20', 1), 454, F+78, .98)
    s += G(seated(sand, '#a5302a', '#1f3a63', 'pap', '', 1), 740, F+46, .94, True)+G(seated(plum, '#e6c676', '#2f5f45', 'turb', '#8d8478', 2, '', 3), 800, F+78, .98, True)
    s += G(books(0, 0, 4, 77), 700, F+92, 1)+G(globe(), 640, F+94, .96)
    # слева оружие: мастер с кремнёвым ружьём, пушка, русский офицер с чертежом крепости
    s += G(cannon(), 96, F+88, 1.250)+G(standing(blue, '#f0dcaa', '#c8403a', 'pap', '#1c1412'), 206, F+76, .96)+G(musket(), 214, F+13, .9, False, -12)+E(200, F+17, 4, 3, '#efc9a0', INK, .5)+E(226, F+11, 4, 3, '#efc9a0', INK, .5)
    s += G(officer('#2f6a45', '#b5322b', '#e9d9a8', 'tri'), 322, F+80, .96, True)+G(sheetmap(), 282, F+24, .78)+E(301, F+15, 3.500, 3, '#f0cba6', INK, .5)
    s += G(standing(red, '#f0dcaa', '#1f3a63', 'helm', '#3a2a20', 'spear'), 34, F+78, .94)
    # справа ремёсла: ткацкий стан, шёлк, купец с весами
    s += G(loom(), 1010, F+62, 1.050)+G(seated(teal, '#f0dcaa', '#a5302a', 'grey', '#4a3a2e', 1), 948, F+88, .94)
    for x, y, c in ((1078, F+92, red), (1114, F+94, teal), (1096, F+76, sand)): s += P(f'M{x-20},{y-8}C{x-20},{y-18} {x+13},{y-18} {x+15},{y-8}C{x+15},{y+2} {x-20},{y+2} {x-20},{y-8}Z', c, INK, .9)+E(x+14, y-8, 4.500, 8, '#f2e6c8', INK, .8)
    s += G(standing(plum, '#f0dcaa', '#2f6a55', 'turb', '#3a2a20'), 1156, F+74, .96, True)+G(standing(sand, '#24406c', '#a5302a', 'shir', '#cfc8ba', 'tray'), 1206, F+82, .96, True)
    return s
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__)); open(here+'/out/know.svg', 'w').write(wrap(scene(), W, H)); print('know.svg')
