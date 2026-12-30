"""Тезхип: унван, арочная ниша, кайма, печать и строки насталиком. tezhip.py -> out/*.svg"""
import math, os, random
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
here = os.path.dirname(os.path.abspath(__file__)); OUT = here+'/out/'
GOLD, GOLDD, LAPIS, LAPISD, RED, CREAM, ROSE, GREEN, INK = '#d8ab4b', '#8f6420', '#1f3f7a', '#142a55', '#a32a24', '#f4e8ca', '#e2a08c', '#5f8a5c', '#2a1a10'
def f(x): return ('%.1f' % x).rstrip('0').rstrip('.')
_font = {}
def nast(text, size, fill, wght=600, anchor='middle'):
    """строка насталика как контур: (svg, ширина)"""
    if wght not in _font:
        p = f'{OUT}nast{wght}.ttf'
        if not os.path.exists(p): instantiateVariableFont(TTFont(here+'/fonts/NotoNastaliqUrdu.ttf'), {'wght': wght}).save(p)
        t = TTFont(p); _font[wght] = (t, t.getGlyphSet(), hb.Font(hb.Face(open(p, 'rb').read())))
    t, gs, hf = _font[wght]; b = hb.Buffer(); b.add_str(text); b.guess_segment_properties(); hb.shape(hf, b); k = size/t['head'].unitsPerEm; x = y = 0; pen = SVGPathPen(gs, ntos=lambda v: f(v))
    for g, p in zip(b.glyph_infos, b.glyph_positions): gs[t.getGlyphName(g.codepoint)].draw(TransformPen(pen, (k, 0, 0, -k, (x+p.x_offset)*k, -(y+p.y_offset)*k))); x += p.x_advance; y += p.y_advance
    w = x*k; dx = {'middle': -w/2, 'start': 0, 'end': -w}[anchor]; return f'<path transform="translate({f(dx)} 0)" d="{pen.getCommands()}" fill="{fill}"/>', w
def flower(x, y, r, c, c2=GOLD, n=6, rot=0):
    s = f'<g transform="translate({f(x)} {f(y)}) rotate({f(rot)})">'
    for i in range(n): a = 360/n*i; s += f'<path transform="rotate({f(a)})" d="M0,0C{f(-r*.62)},{f(-r*.35)} {f(-r*.55)},{f(-r)} 0,{f(-r*.86)}C{f(r*.55)},{f(-r)} {f(r*.62)},{f(-r*.35)} 0,0Z" fill="{c}" stroke="{CREAM}" stroke-width="{f(max(.35, r*.07))}"/>'
    return s+f'<circle r="{f(r*.3)}" fill="{c2}" stroke="{GOLDD}" stroke-width=".4"/><circle r="{f(r*.12)}" fill="{RED}"/></g>'
def lotus(x, y, r, rot=0, a=ROSE, b=RED, c=CREAM):
    s = f'<g transform="translate({f(x)} {f(y)}) rotate({f(rot)}) scale({f(r/10)})">'
    for t, col in ((-62, a), (62, a), (-34, c), (34, c), (0, a)): s += f'<path transform="rotate({t})" d="M0,3C-6,-1 -5,-9 0,-14C5,-9 6,-1 0,3Z" fill="{col}" stroke="{GOLDD}" stroke-width=".6"/>'
    return s+f'<path d="M0,2C-3,-1 -2.600,-6 0,-9C2.600,-6 3,-1 0,2Z" fill="{b}"/><path d="M-6,1C-4,6 4,6 6,1C3,2.500 -3,2.500 -6,1Z" fill="{GREEN}" stroke="{GOLDD}" stroke-width=".5"/></g>'
def leaf(x, y, r, rot, c): return f'<path transform="translate({f(x)} {f(y)}) rotate({f(rot)})" d="M0,0C{f(r*.35)},{f(-r*.5)} {f(r)},{f(-r*.4)} {f(r*1.25)},{f(r*.12)}C{f(r*.8)},{f(-r*.02)} {f(r*.4)},{f(r*.3)} 0,0Z" fill="{c}"/>'
def spiral(cx, cy, R, start, d=1, turns=1.55, stem=GOLD, w=1.3, seed=0, big=1, cols=None):
    """завиток ислими: стебель, листья по обе стороны, цветок в сердцевине"""
    r = random.Random(seed); n = 60; pts = []
    for i in range(n+1): t = i/n; q = R*(1-t)**.8+R*.05; a = math.radians(start)+d*t*turns*2*math.pi; pts.append((cx+math.cos(a)*q, cy+math.sin(a)*q))
    s = f'<path d="M{f(pts[0][0])},{f(pts[0][1])}'+''.join(f'L{f(x)},{f(y)}' for x, y in pts[1:])+f'" fill="none" stroke="{stem}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'; cols = cols or [ROSE, CREAM, '#7fb0d8', RED]
    for i in range(4, 50, 5):
        x, y = pts[i]; a = math.degrees(math.atan2(pts[i+1][1]-y, pts[i+1][0]-x)); q = R*(.2-.0016*i); side = 1 if (i//5) % 2 else -1; s += leaf(x, y, q, a+side*38, GREEN if i % 3 else stem)
        if i % 15 == 4: u = math.radians(a-side*80); s += flower(x+math.cos(u)*q*.9, y+math.sin(u)*q*.9, R*.085, cols[(i+seed) % len(cols)], n=5)
    x, y = pts[-1]; return s+(lotus(x, y+R*.06, R*.2*big, r.choice([0, 0, 15, -15]), *([ROSE, RED, CREAM] if seed % 2 else [CREAM, LAPIS, '#9cc0e0'])) if seed % 3 else flower(x, y, R*.22*big, cols[seed % len(cols)], n=6))
def dome(w, h, lobes=1):
    a = w/2; return f'M{-a},{h}V{f(h*.62)}C{-a},{f(h*.44)} {f(-a*.8)},{f(h*.4)} {f(-a*.66)},{f(h*.36)}C{f(-a*.5)},{f(h*.31)} {f(-a*.44)},{f(h*.2)} {f(-a*.24)},{f(h*.17)}C{f(-a*.12)},{f(h*.15)} {f(-a*.05)},{f(h*.08)} 0,0C{f(a*.05)},{f(h*.08)} {f(a*.12)},{f(h*.15)} {f(a*.24)},{f(h*.17)}C{f(a*.44)},{f(h*.2)} {f(a*.5)},{f(h*.31)} {f(a*.66)},{f(h*.36)}C{f(a*.8)},{f(h*.4)} {a},{f(h*.44)} {a},{f(h*.62)}V{h}Z'
def svg(name, x, y, w, h, body, defs=''): open(OUT+name, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f(x)} {f(y)} {f(w)} {f(h)}" width="{f(w)}" height="{f(h)}"><defs>{defs}</defs>{body}</svg>'); print(name, os.path.getsize(OUT+name)//1024, 'KB')
GR = f'<linearGradient id="lap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b55a0"/><stop offset="1" stop-color="{LAPISD}"/></linearGradient><linearGradient id="gld" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0d083"/><stop offset=".45" stop-color="{GOLD}"/><stop offset="1" stop-color="#b9862f"/></linearGradient><linearGradient id="red" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b8352c"/><stop offset="1" stop-color="#7c1a1a"/></linearGradient>'
def mirror(s): return s+f'<g transform="scale(-1 1)">{s}</g>'
def unwan(W=1180, H=196, name='unwan.svg'):
    """шапка документа: синяя полоса с золотым картушем под заголовок и куполом с шипами"""
    a = W/2; b = ''
    for i in range(41): # шипы-лучи над куполом
        x = -a+18+i*(W-36)/40; t = abs(x)/a; y = 74*min(1, max(0, (t*1.02))**.55)+(0 if t > .06 else 0); L = 22-9*(i % 2); b += f'<path d="M{f(x)},{f(y+14)}V{f(y-L+8)}" stroke="{LAPIS}" stroke-width="1.1"/><path d="M{f(x)},{f(y-L+3)}q2.600,3.500 0,8q-2.600,-4.500 0,-8Z" fill="{RED if i % 2 else LAPIS}"/><circle cx="{f(x)}" cy="{f(y-L)}" r="1.1" fill="{GOLDD}"/>'
    d = f'M{-a},{H}V92C{-a*.86:.0f},92 {-a*.82:.0f},84 {-a*.7:.0f},82C{-a*.55:.0f},80 {-a*.52:.0f},66 {-a*.38:.0f},62C{-a*.24:.0f},58 {-a*.2:.0f},40 {-a*.1:.0f},36C{-a*.05:.0f},33 {-a*.02:.0f},24 0,14C{a*.02:.0f},24 {a*.05:.0f},33 {a*.1:.0f},36C{a*.2:.0f},40 {a*.24:.0f},58 {a*.38:.0f},62C{a*.52:.0f},66 {a*.55:.0f},80 {a*.7:.0f},82C{a*.82:.0f},84 {a*.86:.0f},92 {a},92V{H}Z'
    b += f'<path d="{d}" fill="url(#gld)" stroke="{INK}" stroke-width="1"/><g transform="translate(0 5) scale(.988 .965)"><path d="{d}" fill="url(#lap)" stroke="{INK}" stroke-width=".8"/></g>'
    # завитки укладываются вплотную: каждый следующий круг — самый большой из тех, что ещё помещаются
    top = lambda x: [92, 92, 90, 84, 81, 78, 73, 64, 60, 53, 40, 35, 14][12-min(12, int(x/a*12))]+8
    free = lambda x, y, C: min([y-max(top(x), top(min(a-1, x+12))-3), 1e9 if x > 470 else H-86-y, H-9-y, a-6-x]+[math.hypot(x-u, y-v)-q for u, v, q in C]+([] if x < 440 else [math.hypot(x-440, y-(H-50))-34 if x > 455 else 0]))
    C = [(0, 62, 24)]; c = ''; n = 0
    while n < 46:
        q, x, y = max((min(27, free(x, y, C)), -abs(y-90), x, y)[::3] if 0 else (min(27, free(x, y, C)), x, y) for x in range(14, int(a)-6, 4) for y in range(24, H-8, 4))
        if q < 5: break
        C.append((x, y, q)); n += 1; c += spiral(x, y, q*.97, (200, 20, 110, 290)[n % 4], 1 if n % 2 else -1, 1.5, GOLD, max(.7, q*.05), n, 1.15) if q > 8 else flower(x, y, q*.8, (ROSE, CREAM, '#7fb0d8', RED)[n % 4], n=5)+''.join(leaf(x, y, q*1.1, t, GREEN) for t in (45, 225))
    b += '<clipPath id="uw"><path d="%s"/></clipPath><g clip-path="url(#uw)">%s</g>' % (d, mirror(c)) + lotus(0, 62, 19, 0, ROSE, RED, CREAM)
    k = f'M-452,{H-50}C-430,{H-50} -430,{H-84} -400,{H-84}H400C430,{H-84} 430,{H-50} 452,{H-50}C430,{H-50} 430,{H-14} 400,{H-14}H-400C-430,{H-14} -430,{H-50} -452,{H-50}Z'
    b += f'<path d="{k}" fill="{INK}" opacity=".35" transform="translate(0 2)"/><path d="{k}" fill="url(#gld)" stroke="{INK}" stroke-width="1"/><g transform="translate(0 {f((H-49)*.03)}) scale(.988 .97)"><path d="{k}" fill="#f7edd2" stroke="{RED}" stroke-width="1.4"/></g>'
    b += f'<path d="M{-a},{H-3}H{a}" stroke="{GOLD}" stroke-width="6"/><path d="M{-a},{H-6.5}H{a}M{-a},{H-.7}H{a}" stroke="{INK}" stroke-width="1"/>'
    svg(name, -a, -14, W, H+14, b, GR)
def unwan_small(W=552, H=112):
    """малый унван для страницы книги: синяя полоса, купол по середине, белый картуш"""
    a = W/2; b = ''.join(f'<path d="M{f(x)},{f(26+18*abs(x)/a)}V{f(9+20*abs(x)/a)}" stroke="{LAPIS if i % 2 else RED}" stroke-width="1"/><circle cx="{f(x)}" cy="{f(8+20*abs(x)/a)}" r="1.2" fill="{GOLDD}"/>' for i, x in enumerate(-a+10+j*(W-20)/36 for j in range(37)))
    d = f'M{-a},{H-2}V44C{-a*.7:.0f},44 {-a*.62:.0f},38 {-a*.4:.0f},34C{-a*.2:.0f},30 {-a*.1:.0f},22 0,10C{a*.1:.0f},22 {a*.2:.0f},30 {a*.4:.0f},34C{a*.62:.0f},38 {a*.7:.0f},44 {a},44V{H-2}Z'
    b += f'<path d="{d}" fill="url(#gld)" stroke="{INK}"/><g transform="translate(0 3) scale(.984 .945)"><path d="{d}" fill="url(#lap)" stroke="{INK}" stroke-width=".7"/></g>'+mirror(''.join(spiral(*q) for q in ((26, 40, 8, 200, 1, 1.3, GOLD, .8, 1), (252, 62, 14, 200, 1, 1.4, GOLD, .9, 4), (256, 92, 12, 20, -1, 1.4, GOLD, .9, 5), (60, 43, 6, 200, 1, 1.3, GOLD, .7, 2), (88, 44, 5, 200, -1, 1.3, GOLD, .7, 4))))
    k = 'M-232,78C-222,78 -218,53 -200,53H200C218,53 222,78 232,78C222,78 218,103 200,103H-200C-218,103 -222,78 -232,78Z'; b += f'<path d="{k}" fill="#f7edd2" stroke="{GOLDD}" stroke-width="4"/><path d="{k}" fill="#f7edd2" stroke="{GOLD}" stroke-width="2.4"/><path d="{k}" fill="none" stroke="{RED}" stroke-width=".8"/>'; svg('unwan_s.svg', -a, 0, W, H, b, GR)
def arch(W=200, H=250):
    """ниша правителя: рама-михраб, внутри место под портрет (маска arch_mask.svg)"""
    a = W/2; r = lambda k, c: f'<g transform="translate({a} {f(H*(1-k)/2)}) scale({k})"><path d="{dome(W, H)}" {c}/></g>'; m = r(.80, 'fill="#fff"')
    b = f'<rect width="{W}" height="{H}" fill="url(#gld)" stroke="{INK}"/><rect x="4" y="4" width="{W-8}" height="{H-8}" fill="url(#lap)" stroke="{INK}" stroke-width=".7"/><g transform="translate({a} 0)">'+mirror(spiral(66, 34, 27, 200, 1, 1.4, GOLD, 1.2, 1)+spiral(82, 74, 13, 160, -1, 1.3, GOLD, 1, 2)+spiral(28, 18, 11, 30, 1, 1.2, GOLD, 1, 5))+'</g>'+r(.86, f'fill="url(#gld)" stroke="{INK}" stroke-width="1"')+r(.82, f'fill="none" stroke="{RED}" stroke-width="2"')
    svg('arch.svg', 0, 0, W, H, f'<mask id="m"><rect width="{W}" height="{H}" fill="#fff"/>{r(.80, "fill=%s" % chr(34)+"#000"+chr(34))}</mask><g mask="url(#m)">{b}</g>'+r(.80, f'fill="none" stroke="{INK}" stroke-width="1.2"'), GR); svg('arch_mask.svg', 0, 0, W, H, m)
def niche(W=96, H=116):
    a = W/2; r = lambda k, c: f'<g transform="translate({a} {f(H*(1-k)/2)}) scale({k})"><path d="{dome(W, H)}" {c}/></g>'
    b = r(.985, f'fill="url(#gld)" stroke="{INK}" stroke-width="1"')+r(.93, f'fill="none" stroke="{RED}" stroke-width="1.6"'); svg('niche.svg', 0, 0, W, H, f'<mask id="m"><rect width="{W}" height="{H}" fill="#fff"/>{r(.895, "fill=%s" % chr(34)+"#000"+chr(34))}</mask><g mask="url(#m)">{b}</g>'+r(.895, f'fill="none" stroke="{INK}" stroke-width="1"'), GR); svg('niche_mask.svg', 0, 0, W, H, r(.895, 'fill="#fff"'))
    import base64; open(OUT+'masks.css', 'w').write(':root{--niche:url(data:image/svg+xml;base64,'+base64.b64encode(open(OUT+'niche_mask.svg', 'rb').read()).decode()+')}')
def border(n=96, h=30):
    """плитка каймы: чёрный извилистый стебель, синие, красные и золотые цветы на кремовом поле (кайма листа Мир Сеида Али)"""
    q = n/4; m = h/2; p = f'M0,{m}C{q*.5},{m-11} {q*1.5},{m-11} {q*2},{m}S{q*3.5},{m+11} {n},{m}'
    b = f'<rect width="{n}" height="{h}" fill="#f3e6c4"/><path d="{p}" fill="none" stroke="{INK}" stroke-width="1.1"/>'
    for x, y, d in ((q, m-1, 1), (3*q, m+1, -1)):
        b += f'<path d="M{x-14},{m-8*d}C{x-4},{m-6*d} {x-9},{m+9*d} {x},{y+4*d}" fill="none" stroke="{INK}" stroke-width=".9"/>'+(lotus(x, m+3*d+1, 5.6, 0 if d < 0 else 180, '#3f69b0', RED, CREAM) if d > 0 else flower(x, m-3, 6, RED))
        for t, c in ((-15, GOLD), (14, '#3f69b0'), (9, GREEN), (-8, GREEN)): b += leaf(x+t, m-(7 if abs(t) > 10 else -3)*d, 6, 25*d if t > 0 else 150*d, c)
    for x in (0, n, 2*q): b += flower(x, m, 3.6, GOLD if x != 2*q else '#3f69b0', RED, 5)
    b += f'<path d="M0,1.500H{n}M0,{h-1.5}H{n}" stroke="{GOLD}" stroke-width="3"/><path d="M0,3.300H{n}M0,{h-3.3}H{n}M0,.3H{n}M0,{h-.3}H{n}" stroke="{INK}" stroke-width=".6"/>'; svg('border.svg', 0, 0, n, h, b)
    g = f'<rect width="{h}" height="{h}" fill="url(#lap)" stroke="{GOLD}" stroke-width="5"/><rect x="2.800" y="2.800" width="{h-5.6}" height="{h-5.6}" fill="none" stroke="{INK}" stroke-width=".6"/>'+flower(h/2, h/2, 8.6, ROSE, GOLD, 8)+f'<rect x=".3" y=".3" width="{h-.6}" height="{h-.6}" fill="none" stroke="{INK}" stroke-width=".6"/>'; svg('corner.svg', 0, 0, h, h, g, GR)
def seal(W=132, H=150):
    """печать хана: оттиск чернилами, четырёхугольник с навершием, как на указах Надир-шаха; 1161 год хиджры — 1748"""
    ink = '#1c1a22'; o = f'M10,40H36C40,24 56,22 66,6C76,22 92,24 96,40H122V144H10Z'; a, _ = nast('پناه علی', 40, '#f1e4c4', 700); b, _ = nast('جوانشیر', 36, '#f1e4c4', 700); c, _ = nast('۱۱۶۱', 15, '#f1e4c4', 700)
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="1.300" fill="#f1e4c4"/>' for x, y in ((24, 54), (108, 54), (22, 128), (110, 128), (30, 92), (104, 96)))
    body = f'<path d="{o}" fill="{ink}"/><path d="{o}" fill="none" stroke="{ink}" stroke-width="3"/><g transform="translate(66 75) scale(.93) translate(-66 -75)"><path d="{o}" fill="none" stroke="#f1e4c4" stroke-width="1.500"/></g><g transform="translate(66 82)">{a}</g><g transform="translate(66 120)">{b}</g><g transform="translate(66 42)">{c}</g>{dots}'
    flt = '<filter id="i" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="3" seed="3" result="n"/><feColorMatrix in="n" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -4 3.5" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in" result="c"/><feDisplacementMap in="c" in2="n" scale="1.400"/></filter>'
    svg('seal.svg', 0, 0, W, H, f'<g filter="url(#i)">{body}</g>', flt)
def words():
    for n, t, z, c, w in (('w_hokm', 'حکم عالی شد', 46, GOLDD, 600), ('w_huwa', 'هو', 40, GOLDD, 700), ('w_name', 'پناه علی خان جوانشیر', 40, INK, 500), ('w_divan', 'دیوان خان قراباغ', 34, GOLDD, 600)):
        s, W = nast(t, z, c, w); svg(n+'.svg', -W/2-6, -z*2, W+12, z*3.1, s)
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); unwan(); unwan_small(); arch(); niche(); border(); seal(); words()
