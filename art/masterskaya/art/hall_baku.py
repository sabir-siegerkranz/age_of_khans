# Зал бакинского хана: белый камень, шебеке слева и сзади, роспись, ковёр хиле-бута. Запуск: HALL=hall_baku.py python3 ../lyudi/dvor/divan.py 720 405 6 proba.png
import os
_h = open(HERE + 'hall.py').read(); exec(compile(_h[_h.index('\n') + 1:_h.index("if mode=='hall'")], 'hall', 'exec')); HERE = HERE + 'baku/'   # помощники и материалы общие
R, B, Z = 4.3, 7.4, 4.2; st = mat('stone', (190, 166, 124), .95, 0, .45, 5, .13); st2 = mat('stone2', (182, 160, 122), .95, 0, .5, 9, .16); tq = mat('vtq', (24, 88, 98), .9, 0, .4, 60, .25); wine = mat('vwine', (112, 26, 34), .9, 0, .4, 60, .25); gold = mat('vgold', (188, 132, 48), .9, 0, .4, 60, .25); G = glass(); G.node_tree.nodes['Gamma'].inputs[1].default_value = 2.4; [setattr(q.inputs[7], 'default_value', (1, .97, .9, 1)) for q in G.node_tree.nodes if q.type == 'MIX']; nx, ny = 6 * 200, round(5 * 2 * 200 * math.sqrt(3) / 2); UV = lambda u, v, k=.52: (u * k, v * k * nx / ny)
def carve(n, f, k=1.):   # резной камень: рисунок только рельефом
    a = imat(n, f, .95, 0); t = a.node_tree; b = t.nodes['Principled BSDF']; im = [q for q in t.nodes if q.type == 'TEX_IMAGE'][0]; bw = t.nodes.new('ShaderNodeRGBToBW'); bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 1.; bp.inputs['Distance'].default_value = .03 * k; mx = t.nodes.new('ShaderNodeMapRange'); mx.inputs['From Min'].default_value = .03; mx.inputs['From Max'].default_value = .5; rp = t.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = lin((132, 110, 78)); rp.color_ramp.elements[1].color = lin((214, 196, 158))
    t.links.new(im.outputs[0], bw.inputs[0]); t.links.new(bw.outputs[0], mx.inputs[0]); t.links.new(mx.outputs[0], bp.inputs['Height']); t.links.new(mx.outputs[0], rp.inputs[0]); t.links.new(rp.outputs[0], b.inputs['Base Color']); t.links.new(bp.outputs[0], b.inputs['Normal']); return a
cv = carve('cv', 'frieze.png'); dd = imat('dd', 'dado.png', .35, .15, .9); fz = imat('fz', 'frieze.png', .9, .15, .95); p1 = imat('p1', 'panel.png', .95, .15, .95); p2 = imat('p2', 'panel2.png', .95, .15, .95)
def ARC(ul, ur, zs, zt, n=16):   # стрельчатая арка из двух дуг
    m, w, h = (ul + ur) / 2, (ur - ul) / 2, zt - zs; r = (w * w + h * h) / (2 * w); A = math.asin(min(1, h / r)); L = [(m - (r * math.cos(A * j / n) - r + w), zs + r * math.sin(A * j / n)) for j in range(n + 1)]; return L + [(2 * m - u, z) for u, z in L[::-1][1:]]
def bay(T, a0, a1, op, dep, rim=st2):
    """кусок стены с проёмом op=(лево, право, низ, пята, верх); T(вдоль, вглубь, вверх) -> точка"""
    if not op: return quad([T(a0, 0, 0), T(a1, 0, 0), T(a1, 0, Z), T(a0, 0, Z)], st)
    ul, ur, zb, zs, zt = op; P = ARC(ul, ur, zs, zt); f = lambda *p: quad([T(*q) for q in p], st); f((a0, 0, 0), (ul, 0, 0), (ul, 0, Z), (a0, 0, Z)); f((ur, 0, 0), (a1, 0, 0), (a1, 0, Z), (ur, 0, Z))
    if zb > 0: f((ul, 0, 0), (ur, 0, 0), (ur, 0, zb), (ul, 0, zb))
    v = [T(u, 0, z) for u, z in P] + [T(u, 0, Z) for u, z in P]; n = len(P); ob('sp', v, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], st)
    Q = [(ul, zb)] + P + [(ur, zb)]; n = len(Q); ob('rv', [T(u, 0, z) for u, z in Q] + [T(u, dep, z) for u, z in Q], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], st)
    for w, d0, m in ((.05, -.035, rim), (.17, -.02, rim)):   # два валика по краю арки
        cu = D.curves.new('r', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .03 if w < .1 else .022; q = ARC(ul - w, ur + w, zs, zt + w * 1.25); q = [(ul - w, zb)] + q + [(ur + w, zb)]; s = cu.splines.new('POLY'); s.points.add(len(q) - 1)
        for i, (u, z) in enumerate(q): s.points[i].co = (*T(u, d0, z), 1)
        cu.materials.append(m); sc.collection.objects.link(D.objects.new('r', cu))
    return P
def arched(T, op, d, m, uv):   # плоскость в форме проёма: стекло или роспись
    ul, ur, zb, zs, zt = op; P = [(ul, zb)] + ARC(ul, ur, zs, zt) + [(ur, zb)]; c = len(P); ob('g', [T(u, d, z) for u, z in P] + [T((ul + ur) / 2, d, zs)], [(i, (i + 1) % c, c) for i in range(c)], m, [uv(u, z) for u, z in P] + [uv((ul + ur) / 2, zs)])
def frame(T, op, d, nu, zz):   # деревянный переплёт
    ul, ur, zb, zs, zt = op; bar = lambda u0, u1, z0, z1: (lambda a, b: box(*[min(p, q) for p, q in zip(a, b)], *[max(p, q) for p, q in zip(a, b)], wood, .008))(T(u0, d - .05, z0), T(u1, d + .04, z1))
    for i in range(nu + 1): u = ul + (ur - ul) * i / nu; k = abs(2 * i / nu - 1); bar(u - .035, u + .035, zb, zt - .02 if k < .01 else zs + (zt - zs) * max(0, 1 - k * k) ** .5 * (1 if k < .99 else 0) - .02)
    for z in zz: bar(ul, ur, z - .035, z + .035)
BK = lambda u, d, z: (u, B + d, z); LF = lambda u, d, z: (-R - d, u, z); RT = lambda u, d, z: (R + d, u, z)
# пол и ковры
quad([(-R, -3, 0), (R, -3, 0), (R, B, 0), (-R, B, 0)], mat('fl', (150, 134, 104), .6, 0, .2, 5, .15)); c1 = imat('c1', 'carpet1.png'); c2 = imat('c2', 'carpet2.png'); box(-1.75, -.2, 0, 1.75, 5.4, .018, wood); quad([(-1.75, -.2, .022), (1.75, -.2, .022), (1.75, 5.4, .022), (-1.75, 5.4, .022)], c1)
for s in (-1, 1): quad([(s*2.95 - 1.0, .9, .014), (s*2.95 + 1.0, .9, .014), (s*2.95 + 1.0, 5.75, .014), (s*2.95 - 1.0, 5.75, .014)], c2)
# задняя стена: ниша хана с росписью и двумя окнами по сторонам
NI = (-1.35, 1.35, 0, 2.15, 3.62); bay(BK, -1.95, 1.95, NI, .85)
for i, (a, b, m) in enumerate(((-1.35, -.45, p1), (-.45, .45, p2), (.45, 1.35, p1))): quad([(a, B + .85, .55), (b, B + .85, .55), (b, B + .85, 2.06), (a, B + .85, 2.06)], m)
quad([(-1.35, B + .85, 0), (1.35, B + .85, 0), (1.35, B + .85, .55), (-1.35, B + .85, .55)], dd, ((0, 0), (.6, 0), (.6, 1), (0, 1))); LU = (-1.35, 1.35, 2.1, 2.15, 3.62); arched(BK, LU, .8, G, lambda u, z: UV(u + 4, z)); box(-1.35, B + .74, 2.04, 1.35, B + .88, 2.16, wood, .01); frame(BK, LU, .8, 4, ())
for s in (-1, 1):
    c = s * 3.12; op = (c - .68, c + .68, .95, 2.45, 3.3); bay(BK, *sorted((s * 1.95, s * R)), op, .4); arched(BK, op, .28, G, lambda u, z: UV(u + 6, z)); frame(BK, op, .28, 2, (.99, 1.7, 2.45)); quad([(min(s*1.95, s*R), B - .012, 0), (max(s*1.95, s*R), B - .012, 0), (max(s*1.95, s*R), B - .012, .78), (min(s*1.95, s*R), B - .012, .78)], dd, ((0, 0), (.62, 0), (.62, 1), (0, 1)))
    x = s * 1.72; quad([(x - .15, B - .015, 0), (x + .15, B - .015, 0), (x + .15, B - .015, 3.72), (x - .15, B - .015, 3.72)], cv, ((0, 0), (0, 1), (2.0, 1), (2.0, 0)))   # резной камень портала
quad([(-1.87, B - .016, 3.7), (1.87, B - .016, 3.7), (1.87, B - .016, 3.96), (-1.87, B - .016, 3.96)], cv, ((0, 0), (2.05, 0), (2.05, 1), (0, 1)))
# левая стена: высокие окна, отсюда солнце. правая: ниши с росписью и посудой
for i in range(4):
    a = -2.6 + i * 2.5; m = a + 1.25; op = (m - .72, m + .72, .95, 2.35, 3.3); bay(LF, a, a + 2.5, op, .45); arched(LF, op, .3, G, lambda u, z: UV(u + 5, z)); frame(LF, op, .3, 2, (.99, 1.7, 2.35)); op = (m - .62, m + .62, .95, 2.1, 2.95); bay(RT, a, a + 2.5, op, .34); quad([(R + .33, op[0], .95), (R + .33, op[1], .95), (R + .33, op[1], 2.95), (R + .33, op[0], 2.95)], (p1, p2)[i % 2]); lathe(JUG if i % 2 else POT, R + .15, m - .2, .95, (cop, cer, bra)[i % 3], 1.05); lathe(BOWL, R + .13, m + .25, .95, (cer, bra, cop)[i % 3], .95)
    for s in (-1, 1): quad([(s * (R - .012), a, 0), (s * (R - .012), a + 2.5, 0), (s * (R - .012), a + 2.5, .78), (s * (R - .012), a, .78)], dd, ((0, 0), (1.08, 0), (1.08, 1), (0, 1)))
for s in (-1, 1): box(*sorted((s * R, s * (R - .05)))[:1], -3, .78, sorted((s * R, s * (R - .05)))[1], B, .84, st2, .01); quad([(s * (R - .01), -3, 3.62), (s * (R - .01), B, 3.62), (s * (R - .01), B, 3.92), (s * (R - .01), -3, 3.92)], fz, ((0, 0), (3.6, 0), (3.6, 1), (0, 1)))
box(-R, B - .05, .78, -1.9, B, .84, st2, .01); box(1.9, B - .05, .78, R, B, .84, st2, .01); quad([(-R, B, Z), (R, B, Z), (R, -3, Z), (-R, -3, Z)], woodl); [box(-R + .1 + i * .82, -3, Z - .2, -R + .28 + i * .82, B, Z, wood, .015) for i in range(11)]; box(-R, B - .1, Z - .24, R, B, Z - .06, wood, .01)
for s in (-1, 1):
    for y, m, b in ((1.7, wine, tq), (3.6, tq, gold), (5.4, gold, wine)): pillow(s * 3.6, y, .13, 1.05, 1.85, .28, m); cyl(s * 4.02, y, .44, .18, 1.25, b, 'Y')
# тахт хана
box(-1.15, 5.15, 0, 1.15, 8.1, .36, st, .02); box(-1.2, 5.1, .33, 1.2, 8.1, .42, woodl, .02); th = imat('thr', 'carpet2.png'); quad([(-1.0, 5.13, .432), (1.0, 5.13, .432), (1.0, 7.3, .432), (-1.0, 7.3, .432)], th, ((0, 0), (1, 0), (1, .42), (0, .42))); quad([(-1.0, 5.092, .10), (1.0, 5.092, .10), (1.0, 5.092, .432), (-1.0, 5.092, .432)], th, ((0, .42), (1, .42), (1, .49), (0, .49)))
pillow(0, 5.86, .5, 1.3, 1.1, .17, gold); pillow(0, 6.55, .98, 1.25, .27, .9, wine, (-.12, 0, 0)); [cyl(s * .78, 6.2, .62, .15, .66, tq, 'Y') for s in (-1, 1)]
# поднос, кувшин, гранаты; медные лампы на нефти по сторонам тахта
lathe([(0, 0), (.4, 0), (.46, .03), (.47, .045), (.44, .035), (.38, .02), (0, .02)], .1, 3.55, .03, cop, 1.05); lathe(JUG, -.08, 3.72, .05, bra, .85); lathe(BOWL, .26, 3.45, .05, cer, .85); fr = mat('fr', (150, 26, 24), .35, 0, 0, 20, .3); [sph(.26 + .075 * math.cos(q * 1.26), 3.45 + .075 * math.sin(q * 1.26), .17, .052, fr, .93) for q in range(5)]; sph(.26, 3.45, .23, .052, fr, .93)
fl = mat('flm', (255, 190, 90), .5, 0, 0, 1, 0, ((255, 170, 70), 40))
for s in (-1, 1):
    x, y = s * 1.62, 6.35; lathe([(0, 0), (.17, 0), (.19, .03), (.07, .07), (.035, .14), (.05, .2), (.03, .26), (.028, .78), (.05, .82), (.03, .86), (.13, .92), (.17, .97), (.15, .98), (0, .94)], x, y, .02, bra, 1.05); sph(x, y, 1.1, .026, fl, 2.2); l = D.lights.new('p', 'POINT'); l.energy = 9; l.color = (1, .6, .28); l.shadow_soft_size = .04; o = D.objects.new('p', l); sc.collection.objects.link(o); o.location = (x, y - .02, 1.2)
for r in (.5, -.5): o = box(-.24, -.012, -.02, .24, .012, .42, woodl, .004); o.location = (.80, 2.22, .13); o.rotation_euler = (r, 0, -.75)
pg = mat('pg', (196, 172, 124), .9, 0, .1, 20, .08)
for r in (1, -1): o = box(-.23, 0, 0, .23, .27, .03, pg, .008); o.location = (.80, 2.22, .33); o.rotation_euler = (.62 * r if r > 0 else math.pi - .62, 0, -.75)
def txt(f):   # строки книги обращены к писцу
    m = D.materials.new(f); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; q = t.nodes.new('ShaderNodeTexImage'); q.image = D.images.load(os.path.dirname(os.path.dirname(HERE)) + '/' + f); h = t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value = .52; h.inputs['Saturation'].default_value = 1.25; t.links.new(q.outputs[0], h.inputs['Color']); t.links.new(h.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .9; return m
for r, z, v, f in ((1, .0306, (1, 0), 'tx_hesab.png'), (-1, -.0006, (0, 1), 'tx_hesab.png')): o = quad([(-.215, .012, z), (.215, .012, z), (.215, .258, z), (-.215, .258, z)], txt(f), ((1, v[0]), (0, v[0]), (0, v[1]), (1, v[1]))); o.location = (.80, 2.22, .33); o.rotation_euler = (.62 * r if r > 0 else math.pi - .62, 0, -.75)
# ---- кто где сидит (вправо, вглубь, пол, поворот), камера и свет: это читает divan.py
PLACES = {'khan': (0, 5.76, .575, .03), 'general': (-2.06, 4.95, .03, .78), 'bazaar': (-2.5, 4.0, .03, 1.02), 'bek': (-2.42, 3.05, .03, 1.28), 'heir': (2.0, 5.0, .03, -.74), 'ulema': (2.5, 4.05, .03, -1.0), 'poet': (2.42, 3.05, .03, -1.25), 'scribe': (1.32, 2.78, .03, -1.75), 'petitioner': (-1.10, 3.9, .03, math.pi + .2), 'guard1': (-1.34, 6.62, 0, .2), 'guard2': (1.98, 6.75, 0, -.2)}
PEOPLE = 'lyudi_baku'; CAM = ((.5, -1.35, 1.66), (-.04, 5, 1.14), 28.6); FOG = .008; EXP = -.12; SKY = 1.2; BACK = B - .01
LIGHTS = [((-1.3, 1.6, 2.6), (0, 5.75, 1.25), 34, .7, (1, .8, .58), 50), ((2.6, .2, 2.7), (-2.6, 3.7, .7), 24, 1.4, (1, .78, .55)), ((-2.7, .2, 2.7), (2.6, 3.7, .7), 34, 1.4, (1, .78, .55)), ((-.7, 2.7, 2.5), (-2.06, 4.9, .95), 9, .5, (1, .80, .58), 34)]
sk = mat('sky', (255, 236, 200), 1, 0, 0, 1, 0, ((255, 226, 180), 2.2)); quad([(-R - .5, B + 1.6, 0), (R + .5, B + 1.6, 0), (R + .5, B + 1.6, Z + 1), (-R - .5, B + 1.6, Z + 1)], sk)
su = D.lights.new('s', 'SUN'); su.energy = 230; su.angle = .012; su.color = (1, .82, .55); o = D.objects.new('s', su); sc.collection.objects.link(o); o.rotation_euler = Vector((1, .16, -.40)).to_track_quat('-Z', 'Y').to_euler()
wd=D.worlds.new
