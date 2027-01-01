"""Серая проба зала лучами: без рендера и общей очереди, за минуту. Видно план, где кто сидит, куда падает свет, где висит и торчит. Фактура цветом, без отражений и отскоков света.
HALL=hall_seki.py [DRAFT=1] [ONLY=никого|имя,имя] ~/khanates-blender/bin/python seriy.py 640 360 вых.png"""
import os, sys, re
W0, H0, OUT0 = int(sys.argv[1]), int(sys.argv[2]), os.path.abspath(sys.argv[3]); here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
s = open(os.path.join(here, 'divan.py')).read(); s = s[:s.index('\nwd=D.worlds.new')]; sys.argv = ['divan.py', str(W0), str(H0), '1', OUT0]; __file__ = os.path.join(here, 'divan.py'); exec(compile(s, 'divan', 'exec'))
from mathutils.interpolate import poly_3d_calc
from PIL import Image
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); cam = sc.camera; C0 = cam.matrix_world.translation.copy(); fr = [cam.matrix_world @ v for v in cam.data.view_frame(scene=sc)]; tr, br, bl, tl = fr
ME, IM, MT = {}, {}, {}
def tex(m):   # цвет материала: картинка или ровный
    if m is None: return None, np.array([.6, .6, .6]), 0
    if m.name in MT: return MT[m.name]
    im, c, e = None, np.array([.55, .5, .45]), 0
    if m.use_nodes:
        b = next((q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'), None)
        if b: c = np.array(b.inputs['Base Color'].default_value[:3]); e = b.inputs['Emission Strength'].default_value; c = np.array(b.inputs['Emission Color'].default_value[:3]) if e else c
        t = next((q for q in m.node_tree.nodes if q.type == 'TEX_IMAGE' and q.image), None)
        if t:
            if t.image.name not in IM: w, h = t.image.size; a = np.zeros(w * h * t.image.channels, np.float32); t.image.pixels.foreach_get(a); IM[t.image.name] = a.reshape(h, w, -1)[:, :, :3] ** 2.2
            im = IM[t.image.name]
        v = [q for q in m.node_tree.nodes if q.type == 'VALTORGB']
        if b and not t and v and b.inputs['Base Color'].links: c = np.mean([np.array(k.color[:3]) for k in v[0].color_ramp.elements], 0)
    MT[m.name] = (im, c, e); return MT[m.name]
def color(o, fi, p):
    k = o.name
    if k not in ME: ME[k] = o.evaluated_get(dg).data
    me = ME[k]
    if not hasattr(me, 'polygons') or fi >= len(me.polygons): return np.array([.5, .45, .4]), 0
    f = me.polygons[fi]; m = me.materials[f.material_index] if len(me.materials) else None; im, c, e = tex(m)
    if im is not None and me.uv_layers:
        q = o.matrix_world.inverted() @ p; w = poly_3d_calc([me.vertices[i].co for i in f.vertices], q); uv = me.uv_layers[0].data; u = sum(a * uv[l].uv[0] for a, l in zip(w, f.loop_indices)); v_ = sum(a * uv[l].uv[1] for a, l in zip(w, f.loop_indices)); h, w_ = im.shape[:2]; c = im[int((v_ % 1) * h) % h, int((u % 1) * w_) % w_]
    return c, e
Ls = [(Vector(q[0]), q[2], np.array(q[4])) for q in N.get('LIGHTS', [((-1.6, .2, 2.9), 0, 95, 1.6, (1, .76, .5)), ((2.6, .3, 2.6), 0, 30, 1.4, (1, .76, .52)), ((-2.6, .3, 2.6), 0, 30, 1.4, (1, .76, .52))])]
SN = [(-(o.matrix_world.to_quaternion() @ Vector((0, 0, -1))), o.data.energy, np.array(o.data.color)) for o in sc.objects if o.type == 'LIGHT' and o.data.type == 'SUN']; print('солнц', len(SN), 'ламп', len(Ls), 'вещей', len(sc.objects), flush=True)
A = np.zeros((H0, W0, 3))
for j in range(H0):
    for i in range(W0):
        u, v = (i + .5) / W0, (j + .5) / H0; d = (tl + (tr - tl) * u + (bl - tl) * v - C0).normalized(); O = C0; T_ = np.ones(3); r = sc.ray_cast(dg, O, d)
        while r[0] and not r[4].visible_camera: r = sc.ray_cast(dg, r[1] + d * .002, d)   # стены, скрытые от камеры
        if not r[0]: A[j, i] = (.9, .8, .6); continue
        p, n = r[1], r[2]; n = -n if n.dot(d) > 0 else n; c, e = color(r[4], r[3], p)
        if e: A[j, i] = np.clip(c * min(e, 1.5), 0, 1.2); continue
        q = p + n * .01; L = np.array([.16, .15, .15]) * (.6 + .4 * max(0, n.z))
        for lp, en, lc in Ls: g = lp - q; D2 = g.length_squared; L = L + lc * en * max(0, n.dot(g.normalized())) / (12 * max(D2, .5)) 
        for sd, en, lc in SN:
            k = n.dot(sd)
            if k > 0:
                h = sc.ray_cast(dg, q, sd); far = not h[0]
                if h[0] and h[4].active_material and any(z in h[4].active_material.name for z in ('glass', 'sheb', 'steklo', 'shebeke', 'sky')): far = True
                if far: L = L + lc * k * 1.1
        A[j, i] = c * L
Image.fromarray((np.clip(A * 1.25, 0, 1) ** (1 / 2.2) * 255).astype('uint8')).save(OUT0); print('СЕРЫЙ ЗАЛ', OUT0)
