"""Серая сцена зала: настоящий свет, без материалов, вместо людей болванки.  HALL=hall_sirvan.py python glina.py 480 270 16 выход.png"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; W_, H_, SM = map(int, sys.argv[1:4]); OUT = os.path.abspath(sys.argv[4]); h = open(HERE + os.environ.get('HALL', 'hall_sirvan.py')).read(); h = h[:h.index('wd=D.worlds.new')]; sys.argv = ['hall', 'hall', str(W_), str(H_), str(SM)]; N = {'HERE': HERE}; exec(compile(h[h.index('\n') + 1:], 'hall', 'exec'), N)
import bpy, math
from mathutils import Vector
D = bpy.data; sc = bpy.context.scene
def seryj(m, v):   # цвет долой, рельеф оставить
    for q in m.node_tree.nodes:
        if q.type == 'BSDF_PRINCIPLED':
            for k, c in (('Base Color', (v, v, v, 1)), ('Metallic', 0), ('Roughness', .8)):
                for l in list(q.inputs[k].links): m.node_tree.links.remove(l)
                q.inputs[k].default_value = c
TON = lambda n: .16 if n.startswith(('carpet', 'c1', 'c2')) else .30 if n.startswith(('v', 'sh', 'wood', 'pomost')) else .05 if n.startswith('sazha') else .55
for m in D.materials:
    if m.node_tree and m.node_tree.nodes.get('Principled BSDF'): seryj(m, TON(m.name))   # свечение углей и фонаря остаётся
bl = D.materials.new('bolvan'); bl.use_nodes = True; seryj(bl, .24)
for n, (x, y, z, a) in N['PLACES'].items():   # стоящий: столбик с головой; сидящий: туловище и колени, повёрнутые куда надо
    st = n.startswith('guard') or n == 'petitioner'
    if st: N['cyl'](x, y, z + .74, .20, 1.44, bl).rotation_euler = (0, 0, 0)
    else: N['cyl'](x, y, z + .32, .21, .62, bl).rotation_euler = (0, 0, 0); k = N['cyl'](x + math.sin(a) * .20, y - math.cos(a) * .20, z + .11, .12, .62, bl); k.rotation_euler = (0, math.pi / 2, a)
    N['sph'](x, y, z + (1.58 if st else .78), .105, bl); N['cyl'](x, y, z + (1.72 if st else .92), .115, .20, bl).rotation_euler = (0, 0, 0)
c = D.cameras.new('c'); x = D.objects.new('c', c); sc.collection.objects.link(x); CP, CT, c.lens = N['CAM']; x.location = CP; x.rotation_euler = (Vector(CT) - x.location).to_track_quat('-Z', 'Y').to_euler(); sc.camera = x; CROP = None
from bpy_extras.object_utils import world_to_camera_view as wcv
sc.render.resolution_x, sc.render.resolution_y = W_, H_; bpy.context.view_layer.update(); kadr = lambda *p: (lambda q: (round(q.x * 1600), round(900 - q.y * 900)))(wcv(sc, x, Vector(p)))   # где это в кадре 1600 на 900
MESTA = dict(N['PLACES']); print('фонарь', kadr(0, N['YC'], N['zf']), kadr(0, N['YC'], N['zf'] + .4), 'лица', {n: kadr(p[0], p[1], p[2] + (1.58 if n.startswith('guard') or n == 'petitioner' else .78)) for n, p in MESTA.items()})
t = open(HERE + '../lyudi/dvor/divan.py').read(); exec(compile(t[t.rindex("\nwd=D.worlds.new") + 1:], 'svet', 'exec'))   # свет, дымка и рендер те же, что у чистового зала
