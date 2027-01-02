"""Опоры числом, без рендера: OPORA=1 python pole.py имя. Подключает pole.py, когда сцена собрана.
ВИСИТ — вещь (или связка вещей) ни с чем не соприкасается. КРАЙ — вещь касается опоры лишь частью нижнего края, дальше зазор. Трава, листья и камни россыпью не проверяются."""
from mathutils.bvhtree import BVHTree
import numpy as np
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); KAS = .006; PRO = ('tr', 'k', 'vors', 'sherst', 'pryadi', 'runo', 'gora', 'shk', 'gryada'); W_ = []
for o in sc.objects:
    if o.type not in ('MESH', 'CURVE') or o.name.split('.')[0] in PRO or (o.name.split('.')[0] == 'l' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('list')): continue   # 'l' зовут и листья, и всё точёное из lathe: пропускаем только листья
    e = o.evaluated_get(dg); me = e.to_mesh()
    if me is None or not len(me.polygons): e.to_mesh_clear(); continue
    V = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', V); M_ = np.array(e.matrix_world); V = V.reshape(-1, 3) @ M_[:3, :3].T + M_[:3, 3]
    if len(V) > 250000: print('ПРОПУСК', o.name, len(V)); e.to_mesh_clear(); continue
    F = [tuple(p.vertices) for p in me.polygons]; e.to_mesh_clear(); W_.append((o.name, V, BVHTree.FromPolygons(V.tolist(), F), V.min(0), V.max(0), o.data.materials[0].name if o.data.materials and o.data.materials[0] else '-'))
n = len(W_); big = [max(w[4][0] - w[3][0], w[4][1] - w[3][1]) > 2.2 for w in W_]; P = list(range(n))
def koren(i):
    while P[i] != i: P[i] = P[P[i]]; i = P[i]
    return i
def rjadom(i, j): return bool(np.all(W_[i][3] - KAS <= W_[j][4]) and np.all(W_[j][3] - KAS <= W_[i][4]))
def kasanie(i, j):
    a, b = W_[i], W_[j]
    if a[2].overlap(b[2]): return True
    for p, q in ((a, b), (b, a)):
        v = p[1]; v = v[np.all((v >= q[3] - KAS) & (v <= q[4] + KAS), 1)]
        for c in v[::max(1, len(v) // 1500)]:
            if q[2].find_nearest(Vector(c), KAS)[0] is not None: return True
    return False
for i in range(n):
    for j in range(i):
        if koren(i) != koren(j) and rjadom(i, j) and kasanie(i, j): P[koren(i)] = koren(j)
op = {koren(i) for i in range(n) if big[i]}; G = {}
for i in range(n):
    if koren(i) not in op: G.setdefault(koren(i), []).append(i)
pod = lambda i, p: min((h[3] for j in range(n) if j != i and np.all(p[:2] >= W_[j][3][:2]) and np.all(p[:2] <= W_[j][4][:2]) for h in (W_[j][2].ray_cast(Vector(p) + Vector((0, 0, .03)), Vector((0, 0, -1)), 3.),) if h[0] is not None), default=9.) - .03   # зазор вниз до ближайшей другой вещи; минус — утоплено
for g in G.values():
    if W_[g[0]][5].startswith('zvezda'): continue
    i = min(g, key=lambda k: W_[k][3][2]); v = W_[i][1]; p = v[v[:, 2].argmin()]; lo = np.min([W_[k][3] for k in g], 0); hi = np.max([W_[k][4] for k in g], 0); print('ВИСИТ', NAME, ', '.join(W_[k][0] for k in g[:6]), 'вещей', len(g), 'матер.', W_[i][5], 'место', ((lo + hi) / 2).round(2).tolist(), 'размер', (hi - lo).round(2).tolist(), 'до опоры %.3f' % pod(i, p))
for i in range(n):
    if big[i]: continue
    v = W_[i][1]; c = (W_[i][3] + W_[i][4]) / 2; d = v - c; r = np.hypot(d[:, 0], d[:, 1]); s = ((np.arctan2(d[:, 1], d[:, 0]) + np.pi) / (2 * np.pi) * 16).astype(int) % 16; Z = []
    for k in range(16):
        q = np.where(s == k)[0]
        if len(q) and r[q].max() > 0: q = q[r[q] > .55 * r[q].max()]; Z.append(pod(i, v[q[v[q, 2].argmin()]]))
    Z = np.array(Z); t = (Z < .010).sum()
    if len(Z) > 8 and t >= 1 and W_[i][4][2] - W_[i][3][2] < 1.2 and Z.max() > .018 and (Z > .018).mean() > .25 and W_[i][3][2] < pod(i, W_[i][1][W_[i][1][:, 2].argmin()]) + W_[i][3][2] + .02 and max(W_[i][4][:2] - W_[i][3][:2]) > .05 and W_[i][5] not in ('rope', 'kushak', 'dratva', 'bra'): print('КРАЙ', NAME, W_[i][0], W_[i][5], 'место', c.round(2).tolist(), 'размер', (W_[i][4] - W_[i][3]).round(2).tolist(), 'касается %d из %d, зазор до %.3f' % (t, len(Z), Z.max()))
    if W_[i][0].startswith('obruch'): print('ОБРУЧ', W_[i][0], 'зазоры нижнего края, мм:', (Z * 1000).round().astype(int).tolist())
print('ОПОРЫ', NAME, 'проверено вещей', n)
