"""Узор ткани, галун с пуговицами, заплата: всё рисуется здесь же, чужих картинок нет. Ключи в spec: uzor=('gvozdika'|'vetka', размер, [цвета]), galun=(сколько, цвет), zakr=1, zaplata='цвет'."""
import math, numpy as np
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def motiv(d, kind, X, Y, s, c):   # один цветок с центром X,Y; s — пол-размера
    el = lambda x, y, a, b, col, rot=0: d.polygon([(X + s * (x + a * math.cos(t) * math.cos(rot) - b * math.sin(t) * math.sin(rot)), Y + s * (y + a * math.cos(t) * math.sin(rot) + b * math.sin(t) * math.cos(rot))) for t in np.linspace(0, 2 * math.pi, 28)], fill=(*rgb(col), 255))
    if kind == 'gvozdika':   # гвоздика веером, стебель и два листа
        d.line([(X, Y + s * .1), (X + s * .05, Y + s * .5), (X, Y + s * .95)], fill=(*rgb(c[2]), 255), width=max(2, int(s * .09)))
        for k in (-1, 1): el(k * .30, .55, .34, .11, c[2], -k * .7)
        for w, col in ((1.18, c[1]), (1., c[0])):
            for a in (-1.15, -.58, 0, .58, 1.15): el(.42 * math.sin(a), .05 - .42 * math.cos(a), .15 * w, .36 * w, col, a)
        el(0, .10, .20, .15, c[2])
    else:   # ветка: гнутый лист-бута с точками
        for w, col in ((1.2, c[1]), (.85, c[0])): el(0, .15, .34 * w, .44 * w, col); el(.13, -.33, .15 * w, .34 * w, col, .5)
        el(0, .2, .13, .2, c[1])
        for a in range(5): el(.66 * math.cos(a * .8 + 2.2), .3 + .66 * math.sin(a * .8 + 2.2), .08, .08, c[0])
def kusok(kind, c, n=512):
    from PIL import Image, ImageDraw
    im = Image.new('RGBA', (n, n), (*rgb(c[1]), 0)); d = ImageDraw.Draw(im); h = n // 2
    if kind == 'gvozdika' and len(c) > 4:   # между цветами мелкая золотая ветка в тон ткани, без сетки: сетка на плечах ломалась, как трещины
        for X, Y in ((h, 0), (0, h), (h, n), (n, h)): motiv(d, 'vetka', X, Y, n * .085, [c[4], c[1]])
    elif kind == 'gvozdika':   # сетка из двух волн
        for sgn in (-1, 1):
            for ox in (-n, 0, n):
                for w, col in ((26, c[1]), (10, c[3])): d.line([(ox + h + sgn * h * .5 * (1 - math.cos(t * 2 * math.pi)), t * n) for t in np.linspace(0, 1, 60)], fill=(*rgb(col), 255), width=w)
    s = n * (.20 if kind == 'gvozdika' else .17)
    for X, Y in ((h, h), (0, 0), (n, 0), (0, n), (n, n)): motiv(d, kind, X, Y, s, c)
    return im
def tkan(D, mat, lin, kind, size, cols, met=.0, rough=None):
    """поверх готовой ткани: узор по атрибутам ua, va (размер в дециметрах)"""
    t = mat.node_tree; N = t.nodes.new; K = t.links.new; b = t.nodes['Principled BSDF']; im = kusok(kind, cols); w, h = im.size; I = D.images.new('uzor' + mat.name, w, h, alpha=True); I.pixels.foreach_set((np.asarray(im)[::-1].astype(np.float32) / 255).ravel()); I.pack()
    A = []
    for a in ('ua', 'va'):
        q = N('ShaderNodeAttribute'); q.attribute_name = a; m = N('ShaderNodeMath'); m.operation = 'DIVIDE'; m.inputs[1].default_value = size; K(q.outputs['Fac'], m.inputs[0]); A.append(m)
    x = N('ShaderNodeCombineXYZ'); K(A[0].outputs[0], x.inputs[0]); K(A[1].outputs[0], x.inputs[1]); tx = N('ShaderNodeTexImage'); tx.image = I; K(x.outputs[0], tx.inputs[0])
    _vstav(t, tx.outputs['Color'], tx.outputs['Alpha'])
    b.inputs['Metallic'].default_value = met
    if rough: b.inputs['Roughness'].default_value = rough
def _vstav(t, col, fac):   # вставить слой между цветом ткани и каймой
    mx = [n for n in t.nodes if n.bl_idname == 'ShaderNodeMix' and n.outputs[2].is_linked and n.outputs[2].links[0].to_node.bl_idname == 'ShaderNodeBsdfPrincipled'][0]; src = mx.inputs[6].links[0].from_socket; m = t.nodes.new('ShaderNodeMix'); m.data_type = 'RGBA'; t.links.new(fac, m.inputs[0]); t.links.new(src, m.inputs[6]); t.links.new(col, m.inputs[7]); t.links.new(m.outputs[2], mx.inputs[6])
def pyatno(mat, attr, a, col):   # цвет там, где атрибут больше a
    t = mat.node_tree; q = t.nodes.new('ShaderNodeAttribute'); q.attribute_name = attr; g = t.nodes.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = a; t.links.new(q.outputs['Fac'], g.inputs[0]); r = t.nodes.new('ShaderNodeRGB'); r.outputs[0].default_value = (*col, 1); _vstav(t, r.outputs[0], g.outputs[0])
def razvertka(A):   # верх кафтана: туловище по дуге, рукав вдоль и поперёк
    R = A[:, :3]; ruk = A[:, 3] > .05; u = np.arctan2(R[:, 0], -(R[:, 1] + .35)) * 1.5; v = R[:, 2].copy(); s = np.sign(R[:, 0]); u = np.where(ruk, R[:, 1] * 1.2 + 7 * s, u); v = np.where(ruk, (R[:, 2] - abs(R[:, 0])) * .707, v); return u, v
