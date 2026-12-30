"""Четыре крепости для страницы провинции: горы, равнина, берег, степь. Видна середина картины, x от 185 до 875.  python3 mini_city4.py -> out/city_{m,p,k,s}.svg"""
import mini as m, math, os, sys
from mini import *
from mini_city import BR, BR2, merl, bricks, tower, house, minaret
from mini_divan import camel
W, H = 1060, 230
def ground(fn, a, b, st, x0=0, x1=W): return P(f'M{x0},{H}L{x0},{f(fn(x0))}'+' '.join(f'L{x},{f(fn(x))}' for x in range(x0, x1+1, 10))+f'L{x1},{H}Z', grad(a, b), st, 1)
def flowers(n, y0, fn, seed, skip=lambda x, y: False, k=.7):
    m.R.seed(seed); u = []; s = ''
    for i in range(n):
        x, y = m.R.uniform(6, W-6), m.R.uniform(y0, H-3)
        if y > fn(x)+5 and not skip(x, y) and all((x-a)**2+((y-b)*1.6)**2 > 500 for a, b in u): u.append((x, y))
    for x, y in sorted(u, key=lambda q: q[1]): s += tuft(x, y, k+(y-150)/500)
    return s
def gate(x, y, w=70, h=56, c='#1f3f7a'): a = w/2; return P(f'M{x-a},{y}V{y-h}H{x+a}V{y}Z', grad('#efd9a8', BR2))+merl(x-a, x+a, y-h, 10, 9)+P(f'M{x-18},{y}V{y-26}C{x-18},{y-40} {x-5},{y-40} {x},{y-48}C{x+5},{y-40} {x+18},{y-40} {x+18},{y-26}V{y}Z', c, '#e2b851', 2)+P(f'M{x-13},{y}V{y-24}C{x-13},{y-34} {x-4},{y-35} {x},{y-41}C{x+4},{y-35} {x+13},{y-34} {x+13},{y-24}V{y}Z', '#3a2018', INK, .8)
def wall(x0, x1, y, h, ts, tw=28, th=44): return P(f'M{x0},{y}V{y-h}H{x1}V{y}Z', grad(BR, BR2))+bricks(x0, x1, y-h, y)+merl(x0, x1, y-h, 10, 9)+''.join(tower(x, y+4, tw, th) for x in ts)
def sheep(x, y, c, flip=False, k=1): return G(P('M-3,-1v7M3,-1v7M12,-1v7M17,-1v7', 'none', INK, 1.500)+P(smooth([(-7, -4), (-5, -12), (2, -14), (9, -15), (17, -13), (21, -6), (17, 0), (7, 2), (-3, 1)]), c, INK, .7)+P('M18,-11C19,-17 25,-17 28,-12C30,-9 27,-7 24,-8C21,-7 18,-8 18,-11Z', mix(c, '#3a2a22', .55), INK, .6), x, y, k, flip)
def mountains():
    """замок на утёсе: скала до неба, тропа петлёй, водопад"""
    s = cloud(210, 40, .75)+cloud(800, 34, .8, True)+rocks(lambda x: 74+30*math.sin(x*.017+.4)+14*math.sin(x*.043), H, -10, W+10, 18, 22)
    peak = lambda x: 98+max(0, abs(x-530)-118)*.92+7*math.sin(x*.05)
    s += rocks(peak, H+20, 330, 730, 16, 6)
    for x, y, w, h, c, k in ((455, 84, 46, 34, '#e3c190', 0), (560, 82, 48, 30, '#ead6ae', 2), (500, 78, 60, 46, '#efd9a8', 1)): s += house(x, y+12, w, h, c, k)
    s += tower(606, 104, 30, 78)+wall(428, 632, 108, 26, (428, 632), 26, 46)+gate(530, 110, 50, 44)
    s += '<path d="M530,110C546,124 610,126 606,142C600,158 476,152 470,170C466,188 566,186 560,204C556,216 520,222 512,232" stroke="#a08055" stroke-width="13" fill="none"/><path d="M530,110C546,124 610,126 606,142C600,158 476,152 470,170C466,188 566,186 560,204C556,216 520,222 512,232" stroke="#ead9b8" stroke-width="10.500" fill="none"/>'
    s += P('M690,96C686,130 700,160 692,214L716,214C722,170 708,130 708,98Z', grad('#eef4f4', '#7fa9c4'), '#4a7396', 1)+''.join(f'<path d="M{x},104C{x-3},140 {x+8},170 {x+2},210" stroke="#fff" stroke-width="1.500" fill="none"/>' for x in (696, 702))
    s += blob(684, 100, 13, *ROCK[2])+blob(716, 98, 14, *ROCK[4])+blob(700, 90, 12, *ROCK[0])+blob(722, 116, 10, *ROCK[3])
    for x, y, h in ((300, 196, 62), (326, 202, 48), (770, 200, 66), (796, 204, 50), (398, 168, 38), (664, 160, 36)): s += cypress(x, y, h, h*.17)
    low = lambda x: 206+6*math.sin(x*.012)+3*math.sin(x*.05); s += ground(low, '#3f6b4a', '#1f4534', '#1a3527')+P(f'M684,{H}C688,218 690,214 694,206L716,206C722,216 730,222 738,{H}Z', grad('#cfe2ea', '#6f9dbc'), '#4a7396', 1)+P(f'M494,{H}C500,220 508,214 522,208L546,208C540,218 536,222 534,{H}Z', '#ead9b8', '#a08055', .8)
    return s+flowers(60, 208, low, 4, lambda x, y: 676 < x < 744 or 486 < x < 552)
def plain():
    """город в садах: низкая стена, река с мостом, поля полосами, чинары"""
    s = cloud(250, 44, .9)+cloud(790, 36, .8, True)+rocks(lambda x: 104+7*math.sin(x*.012), 130, -10, W+10, 12, 3)
    s += ground(lambda x: 118+3*math.sin(x*.01), '#d9c98a', '#b9ae62', '#8d8040')
    cs = ('#c9b45c', '#7f9a55', '#dcc67a', '#5f8a55', '#b7a04c'); vx, vy = 530, 60 # поля веером
    for i in range(22): a, b = -300+i*76, -300+(i+1)*76; t = (122-vy)/(200-vy); s += P(f'M{a},200L{f(vx+(a-vx)*t)},122L{f(vx+(b-vx)*t)},122L{b},200Z', cs[i % 5], '#7d7440', .6)
    for x, y, w, h, c, k in ((386, 128, 52, 26, '#ead6ae', 0), (444, 128, 44, 32, '#e0b88a', 2), (572, 128, 50, 30, '#ead6ae', 0), (628, 128, 50, 24, '#e3c190', 2), (490, 128, 80, 40, '#efd9a8', 1)): s += house(x, y, w, h, c, k)
    s += minaret(480, 128, 78)+minaret(580, 128, 78)
    for x, h in ((370, 42), (690, 44), (436, 36), (624, 34)): s += cypress(x, 128, h, h*.2)
    s += wall(340, 720, 154, 24, (340, 435, 625, 720), 26, 38)+gate(530, 156, 62, 46, '#2f5f45')
    for x in (232, 268, 304, 756, 792, 828): s += branchy(x, 172+(x % 3)*3, 52, almond if x % 8 else chinar, x, .62, 0)
    for x in (196, 864): s += branchy(x, 186, 92, chinar, x, .8, 0)
    low = lambda x: 178+4*math.sin(x*.012); s += ground(low, '#3f6b4a', '#2a5540', '#1a3527')
    riv = lambda x: 194+5*math.sin(x*.012+1); s += P(f'M0,{f(riv(0))}'+' '.join(f'L{x},{f(riv(x))}' for x in range(0, W+1, 10))+' '.join(f'L{x},{f(riv(x)+20)}' for x in range(W, -1, -10))+'Z', grad('#a9cbd8', '#5f93b4'), '#3f6a8c', 1)
    s += ''.join(f'<path d="M{x},{f(riv(x)+6+(x*7 % 9))}q6,-4 12,0t12,0" stroke="#eef6f6" stroke-width="1.200" fill="none"/>' for x in range(14, W, 47))
    s += P('M520,158C516,170 498,178 494,186H566C562,178 544,170 542,158Z', '#ead9b8', '#a08055', .8)+P('M468,216C472,196 500,184 530,184C560,184 588,196 592,216H576C576,206 566,200 558,200C550,200 543,206 543,216H517C517,206 510,200 502,200C494,200 484,206 484,216Z', grad(BR, BR2), INK, 1)+P('M464,199C490,182 570,182 596,199L596,193C570,175 490,175 464,193Z', '#efd9a8', INK, .8)
    return s+flowers(60, 221, lambda x: 217, 7, k=.6)
def coast():
    """крепость у моря: круглая башня, купец под парусами и лодка"""
    s = cloud(300, 36, .85)+cloud(720, 50, .8, True)
    s += ''.join(f'<path d="M{x-7},{y}q3.500,-5 7,0q3.500,-5 7,0" stroke="{INK}" stroke-width="1.100" fill="none"/>' for x, y in ((640, 34), (662, 44), (626, 50), (760, 80)))
    hz = 112; s += f'<rect x="0" y="{hz}" width="{W}" height="{H-hz}" fill="{grad("#8fbccc", "#2f6a94")}" stroke="#3f6a8c"/>'
    s += ''.join(f'<path d="M{f(x)},{y}q{k},-{f(k*.6)} {2*k},0t{2*k},0" stroke="#e6f1f0" stroke-width="1.100" fill="none" opacity=".85"/>' for y, k, st in ((124, 5, 71), (136, 6, 83), (150, 7, 79), (166, 8, 91), (184, 9, 97), (204, 10, 103)) for x in range(int(y*3 % 50), W, st))
    s += rocks(lambda x: 78+max(0, x-300)*.16+8*math.sin(x*.04), 176, -10, 520, 15, 8)
    for x, y, w, h, c, k in ((256, 116, 54, 32, '#ead6ae', 0), (318, 116, 50, 26, '#e0b88a', 2), (374, 116, 66, 38, '#efd9a8', 1), (446, 118, 44, 26, '#e3c190', 0)): s += house(x, y, w, h, c, k)
    s += minaret(364, 118, 76)
    for x in (246, 312): s += cypress(x, 118, 44, 8)
    s += wall(228, 520, 150, 32, (228, 300, 440), 28, 48)+gate(370, 152, 60, 50)
    # круглая башня у воды
    s += P('M494,176L500,58H556L562,176Z', grad(BR, BR2))+bricks(504, 554, 70, 174)+''.join(f'<path d="M{f(500-i*.55)},{70+i*11}h{f(56+i*1.100)}" stroke="#9a7444" stroke-width="1.100"/>' for i in range(1, 9))+P('M496,58h64v-7h-64Z', '#8e2f27', INK, .8)+merl(496, 560, 51, 9, 9)+''.join(P(f'M{x},{y}v-11q3.500,-5 7,0v11Z', '#2a1a14') for x, y in ((524, 92), (510, 126), (538, 126)))
    shore = lambda x: 164+max(0, x-430)*.24+3*math.sin(x*.05); s += P(f'M0,{H}L0,{f(shore(0))}'+' '.join(f'L{x},{f(shore(x))}' for x in range(0, 701, 10))+f'L720,{H}Z', grad('#ead3a2', '#c9a76c'), '#94754a', 1)
    s += P(f'M352,154C350,176 330,200 306,{H}H384C392,200 394,176 388,154Z', '#f1e2c0', '#b09060', .8)
    def ship(x, y, k, c, st): return G(P('M-62,-8C-46,10 34,12 58,-14L66,-26L42,-14H-46L-64,-22Z', grad('#9a5a30', '#5f3018'), INK, 1)+'<path d="M-52,-6C-30,3 20,4 50,-12" stroke="#e0b65a" stroke-width="2" fill="none"/><path d="M-18,-12V-92M22,-12V-78" stroke="#4a2a18" stroke-width="3"/>'+P('M-14,-90C16,-76 18,-44 -8,-22C2,-46 0,-70 -14,-90Z', c, INK, .9)+P('M-22,-88C-50,-66 -54,-42 -46,-22L-22,-22C-28,-44 -28,-66 -22,-88Z', c, INK, .9)+P('M26,-76C52,-64 54,-42 34,-24C38,-42 36,-60 26,-76Z', st, INK, .9)+P('M-18,-92l18,-5l-18,-6z', '#a5302a', INK, .6)+''.join(C(a, -1-abs(a)*.03, 2.600, '#2a1a14', '#e0b65a', .8) for a in (-34, -18, -2, 14, 30)), x, y, k)
    s += ship(796, 134, .62, '#f1e6cc', '#e6c676')+ship(690, 186, 1.050, '#f6eeda', '#c8403a')
    s += G(P('M-30,-6C-20,6 20,6 32,-8L24,-6H-24Z', '#7a4522', INK, .9), 596, 214, .9)+P('M0,0C-6,-6 -4,-14 4,-14C12,-14 14,-6 8,0Z', '#d9c39a', INK, .8, 'transform="translate(440 206)"')+G(P('M-9,0V-14H9V0Z', '#8a5330', INK, .8)+'<path d="M-9,-7H9M0,-14V0" stroke="#e0b65a" stroke-width="1.200"/>', 470, 212)
    return s+flowers(16, 180, shore, 3, lambda x, y: x > 280, .65)
def steppe():
    """земляной вал и глиняные стены среди ковыля; юрты, верблюды, отара, далёкий горизонт"""
    s = cloud(180, 52, 1.1)+cloud(620, 32, 1, True)+cloud(850, 66, .8)
    s += ground(lambda x: 116+5*math.sin(x*.008+1), '#e3cdb4', '#cdb083', '#a08a5c')+ground(lambda x: 134+6*math.sin(x*.011), '#d8c07e', '#b99a55', '#94793f')
    for x, y, k, a in ((236, 152, .7, ('#f4ecdb', '#a5302a', '#c8923f')), (300, 148, .56, ('#ead9b8', '#1f3a63', '#a5302a')), (776, 150, .62, ('#ead9b8', '#2f5f45', '#a5302a')), (846, 156, .76, ('#f4ecdb', '#1f3a63', '#c8923f'))): s += G(alachig(k, *a), x, y)
    # крепость: оплывшие глиняные стены, без зелени и куполов
    s += house(470, 128, 56, 26, '#d9b27c', 0)+house(536, 128, 58, 32, '#cfa468', 2)+P('M396,170L408,116H652L664,170Z', grad('#d2a66c', '#ad7f49'), INK, 1)+''.join(f'<path d="M{402-i},{130+i*11}H{658+i}" stroke="#8a6236" stroke-width=".9" opacity=".7"/>' for i in range(4))+merl(408, 652, 116, 14, 11, '#d2a66c')
    for x in (402, 658): s += P(f'M{x-22},172C{x-18},140 {x-15},116 {x-14},94H{x+14}C{x+15},116 {x+18},140 {x+22},172Z', grad('#dcb277', '#ad7f49'), INK, 1)+merl(x-15, x+15, 94, 10, 9, '#d2a66c')+P(f'M{x-3},126v-10q3,-5 6,0v10Z', '#2a1a14')
    s += P('M504,172L508,102H552L556,172Z', grad('#e0b87e', '#b5874f'), INK, 1)+merl(507, 553, 102, 11, 9, '#d2a66c')+P('M517,172V142C517,126 543,126 543,142V172Z', '#3a2018', '#7a4522', 2.500)
    s += '<path d="M530,95V52" stroke="#4a2a18" stroke-width="2.600"/>'+C(530, 50, 3, '#e0b65a', INK, .7)+'<path d="M530,54q-9,4 -5,17M530,54q9,4 5,17M530,54v19" stroke="#1c1412" stroke-width="3" fill="none"/>'
    low = lambda x: 176+5*math.sin(x*.01+2); s += ground(low, '#c4a55a', '#93803c', '#75662e')+P(f'M508,172C500,190 470,206 452,{H}H590C580,206 562,190 552,172Z', '#e6d1a4', '#a08a5c', .8)
    m.R.seed(12)
    for i in range(150): # ковыль
        x = m.R.uniform(0, W); y = m.R.uniform(low(x)+8, H)
        if not 445 < x < 600: a = m.R.uniform(4, 11); s += f'<path d="M{f(x)},{f(y)}q1,-10 {f(a)},-15M{f(x)},{f(y)}q0,-9 {f(a*.4)},-17M{f(x)},{f(y)}q-1,-8 -3,-13" stroke="{m.R.choice(("#f4e8c2", "#e6d08c", "#6f6a34"))}" stroke-width="1.100" fill="none"/>'
    red = cloth('red', '#9e2620', '#e9c25c')
    s += G(camel('#c99a62', '#7d5630', red), 326, 216, .74)+G(camel('#b98652', '#6b4526', 'url(#rug)'), 408, 222, .74)+G(horse('#8a4a2c', '#3f2018', '#241814', red), 668, 214, .66, True)
    for x, y, c in ((744, 212, '#f4eee0'), (776, 204, '#5a4636'), (800, 216, '#f4eee0'), (832, 208, '#e6dcc6'), (214, 214, '#f4eee0'), (244, 206, '#e6dcc6')): s += sheep(x, y, c, x > 500, .95)
    return s
ALL = dict(m=mountains, p=plain, k=coast, s=steppe)
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for k in sys.argv[1:] or ALL:
        m.DEF.clear(); setup(); s = f'<rect width="{W}" height="{H}" fill="url(#gold)"/>'+ALL[k](); open(f'{here}/out/city_{k}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="3 3 {W-6} {H-6}" width="{W}" height="{H-1}"><defs>{"".join(m.DEF)}{HAND}</defs><g filter="url(#hand)">{s}</g></svg>')
