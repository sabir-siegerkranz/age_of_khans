"""Чистая сборка человека вблизи: усы волосами через губу, сапог с гладким носком на полу, сукно под кушаком, рубаха под кафтаном, вещь по оси кулака.
Включается у человека ключом chisto=1 в spec; без ключа всё строится как раньше, чтобы готовые залы не менялись."""
import math
import numpy as np
import bpy, bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
unit = lambda v: np.asarray(v, float) / (np.linalg.norm(v) + 1e-9)

def usy(P2, H, p2, fp, nz, mz, hm, rng):
    """волосы идут и от середины губы: у середины короткие и вниз, к углам длинные и в сторону; верхний край рваный"""
    hi = nz - .115
    def st(q, _):
        x = abs(q[:, 0]); z = q[:, 2]; rv = .018 * np.sin(q[:, 0] * 61 + 1.3) + .012 * np.sin(q[:, 0] * 137)
        top = hi - .10 * sm(.10, .34, x) + rv; low = mz + .045 - .09 * sm(.16, .36, x)
        return sm(top + .01, top - .07, z) * (z > low) * (x < .35 + rv) * (q[:, 1] < -.95) * (1 - .55 * sm(.24, .36, x))
    pt, no = P2['sample'](p2, fp, st, int(2300 * H.get('us', 1))); x = pt[:, 0]; X = abs(x); up = H.get('moup', 0); side = np.tanh(x / .045) + rng.normal(0, .25, len(x)) * np.exp(-(x / .05) ** 2)
    puk = np.round(x * 26) + 7 * np.round(pt[:, 2] * 18); puk = np.sin(puk * 12.9898) * 43758.5; puk = puk - np.floor(puk) - .5
    dr = no * .17 + np.stack([side * (.42 + 1.9 * X), 0 * x - .05, -.62 - .25 * X + up * 2.2 * X + puk * .22], 1)
    ln = H['mo'] * (.30 + .70 * sm(.02, .24, X)) * rng.uniform(.45, 1.12, len(x)); ln = np.minimum(ln, .07 + np.maximum(0, pt[:, 2] - mz) * .8 + 1.25 * X)
    P2['hairs']('st', pt - no * .004, dr, ln, 10, .0016, hm, curl=.007 * np.ones(len(x)), grav=.10 - up * .25, jit=.13, freq=1, tip=.08)

def uzhat(o, M5, zw, arm_att):
    """кушак стягивает сукно: в поясе ни верх, ни подол не выходят дальше витков. Возвращает линию пояса для витков"""
    Mi = np.linalg.inv(M5); A = o['topA']; loc = o['top'] @ Mi[:3, :3].T + Mi[:3, 3]; sel = loc[(abs(A[:, 2] - zw - .05) < .3) & (A[:, 3] < .08)]
    cy = (sel[:, 1].min() + sel[:, 1].max()) / 2; an = np.arctan2(sel[:, 0], -(sel[:, 1] - cy)); rd = np.hypot(sel[:, 0], sel[:, 1] - cy); ang = np.linspace(-math.pi, math.pi, 73)[:-1]
    rr = np.array([np.percentile(rd[np.abs((an - a + math.pi) % (2 * math.pi) - math.pi) < .13], 96) for a in ang]); k = np.array([1, 2, 3, 2, 1]) / 9; rr = np.convolve(np.r_[rr[-2:], rr, rr[:2]], k, 'valid')
    def tisk(P, mask, soft):
        q = P @ Mi[:3, :3].T + Mi[:3, 3]; a = np.arctan2(q[:, 0], -(q[:, 1] - cy)); r = np.hypot(q[:, 0], q[:, 1] - cy); z = q[:, 2]
        lim = np.interp(a, np.r_[ang, math.pi], np.r_[rr, rr[0]]) - .05 + 2.2 * np.maximum(0, zw - .44 - z) + 1.6 * np.maximum(0, z - zw - .46) + soft; m = mask & (r > lim); f = np.where(m, lim / np.maximum(r, 1e-6), 1)
        q[:, 0] *= f; q[:, 1] = cy + (q[:, 1] - cy) * f; return q @ M5[:3, :3].T + M5[:3, 3], int(m.sum())
    o = dict(o); o['top'], n1 = tisk(o['top'], A[:, 3] < .15, 0); U = o['skU'][:, 1]; o['skirt'], n2 = tisk(o['skirt'], U < .4, np.maximum(0, U - .10) * 22); print('пояс: сукна под кушак убрано', n1, n2); return o, cy, ang, rr

def pod(P, V, F, g=.07):
    """рубаха не выходит из кафтана: каждая её точка уходит под ближайшее место сукна"""
    t = BVHTree.FromPolygons([tuple(v) for v in V], [list(map(int, f)) for f in F]); P = P.copy(); n = 0
    for _ in range(2):
        for i, p in enumerate(P):
            h = t.find_nearest(Vector(p), .8)
            if h[0] is None: continue
            nr = np.array(h[1]); d = (p - np.array(h[0])) @ nr
            if d > -g: P[i] = p - nr * (d + g); n += 1
    print('рубаха: точек убрано под кафтан', n); return P

def sapog(name, V, F, fw, ank, toe, fz, hem):
    """стопа встаёт на пол пяткой и носком, пальцы закрыты одной кожей, голенище не протыкает подол"""
    d = np.array(toe - ank); d[2] = 0; d = unit(d); ax = np.cross([0, 0, 1.], d); w = sm(.15, .75, fw); foot = fw > .5; s = (V - ank) @ d; L = s[foot].max() - s[foot].min(); nos = foot & (s > s[foot].max() - .35 * L); pyat = foot & (s < s[foot].min() + .30 * L)
    def rot(a): c, n = np.cos(a), np.sin(a); q = V - ank; return ank + q * c[:, None] + np.cross(ax, q) * n[:, None] + ax * ((q @ ax) * (1 - c))[:, None]
    best = min(np.radians(np.arange(-45, 45.5, .5)), key=lambda a: abs((lambda Q: Q[nos][:, 2].min() - Q[pyat][:, 2].min())(rot(w * a)))); V = rot(w * best); dz = fz + .10 - V[foot][:, 2].min(); V = V + [0, 0, dz]; print('сапог', name, 'поворот', round(math.degrees(best), 1), 'сдвиг', round(dz, 2))
    vn = np.zeros_like(V)
    for f in F: q = V[f]; vn[f] += np.cross(q[1] - q[0], q[2] - q[0])
    vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-9; V = V + vn * .09
    up = V[:, 2] > hem - .1; c = V[up][:, :2].mean(0) if up.any() else ank[:2]; k = 1 - .22 * sm(hem - .2, hem + .7, V[:, 2]); V[:, :2] = c + (V[:, :2] - c) * k[:, None]
    F = [f for f in F if V[f][:, 2].min() < hem + .9]
    bm = bmesh.new(); vs = [bm.verts.new(v) for v in V]; [bm.faces.new([vs[i] for i in f]) for f in F]; bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
    s = (V - ank) @ d; fr = V[foot & (s > s[foot].max() - .62 * L)]; top = fr[((fr - ank) @ d) > s[foot].max() - .25 * L]; tip = top.mean(0) + d * (.16 * L); tip[2] = fz + .36; fr = np.vstack([fr, tip, tip - [0, 0, .2]]); hv = [bm.verts.new(v) for v in fr]; r = bmesh.ops.convex_hull(bm, input=hv); bmesh.ops.delete(bm, geom=[v for v in set(r['geom_interior'] + r['geom_unused']) if isinstance(v, bmesh.types.BMVert) and v.is_valid and not v.link_faces], context='VERTS'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('boot'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('boot', me); bpy.context.scene.collection.objects.link(o); q = o.modifiers.new('r', 'REMESH'); q.mode = 'VOXEL'; q.voxel_size = .075; q.use_smooth_shade = True; q = o.modifiers.new('s', 'SMOOTH'); q.factor = .5; q.iterations = 9; return o

def kulak(b, M, L):
    """середина кулака и его ось, от мизинца к указательному"""
    from dvor import IX
    c = {f: np.mean([b.pt(M, f'finger{f}-{j}.{L}') for j in (1, 2, 3)] + [b.pt(M, f'finger{f}-3.{L}', b.t[IX[f'finger{f}-3.{L}']])], 0) for f in (2, 3, 4, 5)}; return np.mean(list(c.values()), 0), unit(c[2] - c[5])
