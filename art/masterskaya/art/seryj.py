"""Серый набросок зала без рендера: сцена собирается, поверхности сыплются точками в буфер глубины.  HALL=hall_sirvan.py python3 seryj.py out.png [ширина]"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; OUT = os.path.abspath(sys.argv[1]); W_ = int(sys.argv[2]) if len(sys.argv) > 2 else 960; H_ = W_ * 9 // 16; h = open(HERE + os.environ.get('HALL', 'hall_sirvan.py')).read(); h = h[:h.index('wd=D.worlds.new')]; h = h[h.index('\n') + 1:]; sys.argv = ['hall', 'hall', str(W_), str(H_), '1']; N = {'HERE': HERE}; exec(compile(h, 'hall', 'exec'), N)
import bpy, numpy as np, math
from mathutils import Vector
from PIL import Image
sc = bpy.context.scene; cp, ct, ln = N['CAM']; M = np.array((Vector(ct) - Vector(cp)).to_track_quat('-Z', 'Y').to_matrix()); cp = np.array(cp); f = W_ * ln / 36
for n, (x, y, z, a) in N.get('PLACES', {}).items():   # люди пока болванками: стоящий и сидящий
    st = n.startswith('guard') or n == 'petitioner' or n in N.get('STOYAT', ()); m = bpy.data.materials['vind' if n != 'khan' else 'vwine']; z = z if n != 'khan' else .36
    for p, q, r in (((0, 0, 0), (0, 0, 1.45), .20),) if st else (((0, 0, .0), (0, 0, .62), .24), ((-.30, 0, .10), (.30, 0, .10), .14)): N['cyl'](x + (p[0] + q[0]) / 2, y, z + (p[2] + q[2]) / 2, r, max(.3, math.dist(p, q)), m).rotation_euler = (0, 0, 0) if p[0] == q[0] else (0, math.pi / 2, a)
    N['sph'](x, y, z + (1.58 if st else .80), .105, bpy.data.materials['gips']); N['cyl'](x, y, z + (1.72 if st else .94), .115, .20, bpy.data.materials['sazha']).rotation_euler = (0, 0, 0)
from bpy_extras.object_utils import world_to_camera_view as wcv
import json
ca = bpy.data.cameras.new('c'); ca.lens = ln; cm = bpy.data.objects.new('c', ca); sc.collection.objects.link(cm); cm.location = cp; cm.rotation_euler = (Vector(ct) - Vector(cp)).to_track_quat('-Z', 'Y').to_euler(); sc.render.resolution_x, sc.render.resolution_y = W_, H_; bpy.context.view_layer.update(); BX = {}
for n, (x, y, z, a) in N.get('PLACES', {}).items():   # рамки людей для подписей, как пишет divan.py
    st = n.startswith('guard') or n == 'petitioner' or n in N.get('STOYAT', ()); h = 1.85 if st else 1.07; p, q, e = (wcv(sc, cm, Vector(v)) for v in ((x, y, z + h), (x, y, z), (x, y, z + h - .25))); w = (p.y - q.y) * 90 * (.42 if st else .85); BX[n] = dict(left=round(p.x * 160, 1), top=round((1 - p.y) * 90, 1), width=round(w, 1), height=round((p.y - q.y) * 90, 1), head=[round(e.x * 160, 1), round((1 - e.y) * 90, 1)], feet=round((1 - q.y) * 90, 1))
json.dump(BX, open(os.path.splitext(OUT)[0] + '.json', 'w'), indent=1); print({k: v['head'] for k, v in BX.items()}); zf = N.get('zf'); YC = N.get('YC')
if zf: print('фонарь, доля высоты сверху', [round(1 - wcv(sc, cm, Vector((0, YC + d, zf + e))).y, 3) for d, e in ((-N['RF'], 0), (N['RF'], 0), (N['RF'], .4))], 'верх стены', round(1 - wcv(sc, cm, Vector((0, N['B'], N['Z']))).y, 3))
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); Zb = np.full(W_ * H_, 1e9); C = np.zeros((W_ * H_, 3)); rg = np.random.RandomState(1); L = np.array((-.62, -.50, .60)); L /= np.linalg.norm(L); print('вещей', len(sc.objects))
img = {}
for o in sc.objects:
    if o.type not in ('MESH', 'CURVE') or not o.visible_camera: continue
    e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); nt = len(me.loop_triangles)
    if not nt: continue
    v = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); w = np.array(o.matrix_world); v = v @ w[:3, :3].T + w[:3, 3]; t = np.zeros(nt * 3, int); me.loop_triangles.foreach_get('vertices', t); t = t.reshape(-1, 3); tl = np.zeros(nt * 3, int); me.loop_triangles.foreach_get('loops', tl); tl = tl.reshape(-1, 3); c = (v - cp) @ M; a, b, d = (v[t[:, i]] for i in range(3)); nn = np.cross(b - a, d - a); ar = np.linalg.norm(nn, axis=1) / 2; nn /= ar[:, None] * 2 + 1e-12; dist = np.maximum(.3, -(c[t].max(1)[:, 2])); vis = c[t].min(1)[:, 2] < -.05; k = np.minimum(400000, np.ceil(ar * (f / dist) ** 2 * 2.2)).astype(int) * vis + vis
    ix = np.repeat(np.arange(nt), k); u, q = rg.rand(len(ix)), rg.rand(len(ix)); s = u + q > 1; u[s], q[s] = 1 - u[s], 1 - q[s]; p = a[ix] + (b - a)[ix] * u[:, None] + (d - a)[ix] * q[:, None]; pc = (p - cp) @ M; z = -pc[:, 2]; ok = z > .05; X = (W_ / 2 + f * pc[:, 0] / np.maximum(z, .05)).astype(int); Y = (H_ / 2 - f * pc[:, 1] / np.maximum(z, .05)).astype(int); ok &= (X >= 0) & (X < W_) & (Y >= 0) & (Y < H_); m = o.material_slots[0].material if o.material_slots else None; col = np.full((len(ix), 3), .7)
    if m and m.use_nodes:
        im = [x for x in m.node_tree.nodes if x.type == 'TEX_IMAGE']; bs = m.node_tree.nodes.get('Principled BSDF')
        if m.name == 'rs' and 'd' in me.attributes:   # расписной свод: узор по координатам, плитка по расстоянию до ребра
            dv = np.zeros(len(me.vertices)); me.attributes['d'].data.foreach_get('value', dv); tt = t[ix]; dd = dv[tt[:, 0]] + (dv[tt[:, 1]] - dv[tt[:, 0]]) * u + (dv[tt[:, 2]] - dv[tt[:, 0]]) * q; A2 = [np.asarray(Image.open(HERE + 'sirvan/' + f).convert('RGB')).astype(float)[::-1] / 255 for f in ('rospis.png', 'plitka.png')]
            sm = lambda A, k: A[(p[:, 1] * k % 1 * (A.shape[0] - 1)).astype(int), (p[:, 0] * k % 1 * (A.shape[1] - 1)).astype(int)]; col = np.where((dd < N['PL1'])[:, None], sm(A2[1], 1.9), sm(A2[0], .95))
        elif im and me.uv_layers:
            i = im[0].image
            if i.name not in img: img[i.name] = np.asarray(Image.open(bpy.path.abspath(i.filepath)).convert('RGB')).astype(float)[::-1] / 255
            A = img[i.name]; uv = np.zeros(len(me.loops) * 2); me.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)[tl]; U = uv[ix, 0] + (uv[ix, 1] - uv[ix, 0]) * u[:, None] + (uv[ix, 2] - uv[ix, 0]) * q[:, None]; col = A[(U[:, 1] % 1 * (A.shape[0] - 1)).astype(int), (U[:, 0] % 1 * (A.shape[1] - 1)).astype(int)]; col = .55 + .4 * col if 'rezb' in m.name or m.name in ('pn', 'fz', 'rbk') else col
        elif bs: col = np.clip(np.tile(np.array(bs.inputs['Base Color'].default_value[:3]) ** (1 / 2.2), (len(ix), 1)), 0, 1) 
    sh = nn[ix]; fl = np.sum(sh * (cp - p), 1) < 0; sh = np.where(fl[:, None], -sh, sh); lit = .50 + .42 * np.clip(sh @ L, 0, 1) + .10 * sh[:, 2]; I = (Y * W_ + X)[ok]; z = z[ok]; lit = lit + (.34 if m and m.name in ('rs', 'rbk') else 0); col = (col * lit[:, None])[ok]; od = np.argsort(-z); I, z, col = I[od], z[od], col[od]; g = z < Zb[I]; I, z, col = I[g], z[g], col[g]; C[I] = col; Zb[I] = z; e.to_mesh_clear()
Zi = Zb.reshape(H_, W_); g = np.where(Zi > 1e8, 20, Zi); e = np.zeros_like(g)
for r in (2, 5, 9): bl = np.asarray(Image.fromarray(g.astype('float32')).resize((W_ // r, H_ // r), Image.BOX).resize((W_, H_), Image.BILINEAR)); e += np.clip((g - bl) / (.06 * g), 0, 1) / 3   # тень в углах
im = C.reshape(H_, W_, 3) * (1 - .45 * e[..., None]); Image.fromarray(np.clip(im * 255, 0, 255).astype('uint8')).save(OUT); print('ГОТОВО', OUT)
