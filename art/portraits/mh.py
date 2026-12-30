# MakeHuman data access: base mesh, morph targets, eyes. No Blender scene logic here.
import os, pickle, math
import numpy as np
import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.environ.get('KHAN_WS') or os.path.join(HERE, 'ws')          # workspace with mh/ and mhdl/sys/
MH = os.path.join(WS, 'mh', 'makehuman', 'data') + os.sep          # MakeHuman repository data
SYS = os.path.join(WS, 'mhdl', 'sys') + os.sep                     # CC0 system asset pack (skins, eyes)
CACHE = os.path.join(WS, 'cache'); os.makedirs(CACHE, exist_ok=True)


def load_obj(path):
    ck = os.path.join(CACHE, os.path.basename(path) + '.pkl')
    if os.path.exists(ck):
        return pickle.load(open(ck, 'rb'))
    V = []; UV = []; F = []; FU = []; G = []; g = ''
    for l in open(path):
        t = l.split()
        if not t: continue
        if t[0] == 'v': V.append([float(x) for x in t[1:4]])
        elif t[0] == 'vt': UV.append([float(x) for x in t[1:3]])
        elif t[0] == 'g': g = t[1]
        elif t[0] == 'f':
            a = [x.split('/') for x in t[1:]]
            F.append([int(x[0]) - 1 for x in a]); FU.append([int(x[1]) - 1 if len(x) > 1 and x[1] else 0 for x in a]); G.append(g)
    r = (np.array(V), np.array(UV), F, FU, G)
    pickle.dump(r, open(ck, 'wb'))
    return r


_tc = {}
def target(V, name, w):
    """Add morph target `name` (path under targets/, no extension) with weight w."""
    if not w: return
    if name not in _tc:
        ck = os.path.join(CACHE, name.replace('/', '__') + '.npz')
        if os.path.exists(ck):
            d = np.load(ck); _tc[name] = (d['i'], d['d'])
        else:
            I = []; Dl = []
            for l in open(MH + 'targets/' + name + '.target'):
                t = l.split()
                if len(t) == 4 and t[0][0] != '#':
                    I.append(int(t[0])); Dl.append([float(x) for x in t[1:]])
            _tc[name] = (np.array(I, int), np.array(Dl).reshape(-1, 3))
            np.savez(ck, i=_tc[name][0], d=_tc[name][1])
    i, d = _tc[name]
    if len(i): V[i] += w * d


def B(P):
    """MakeHuman (x, up, front) -> Blender (x, -front, up): the face looks along -Y."""
    return np.stack([P[..., 0], -P[..., 2], P[..., 1]], -1)


def person(params):
    """params: {target: weight}. 'LR:dir/name' applies l- and r- targets; 'L:'/'R:' one side;
    'X:name' is an expression unit."""
    V, UV, F, FU, G = load_obj(MH + '3dobjs/base.obj')
    V = V.copy()
    for k, w in params.items():
        if not w: continue
        if k.startswith('LR:'):
            d, n = k[3:].split('/'); target(V, f'{d}/l-{n}', w); target(V, f'{d}/r-{n}', w)
        elif k.startswith('L:'):
            d, n = k[2:].split('/'); target(V, f'{d}/l-{n}', w)
        elif k.startswith('R:'):
            d, n = k[2:].split('/'); target(V, f'{d}/r-{n}', w)
        elif k.startswith('X:'):
            target(V, 'expression/units/caucasian/' + k[2:], w)
        else:
            target(V, k, w)
    return V, UV, F, FU, G


def eyes(V):
    ev, euv, ef, efu, _ = load_obj(MH + 'eyes/high-poly/high-poly.obj'); out = []; sc = [1, 1, 1]; on = False
    for l in open(MH + 'eyes/high-poly/high-poly.mhclo'):
        t = l.split()
        if not t: continue
        if t[0] in ('x_scale', 'y_scale', 'z_scale'):
            i = 'xyz'.index(t[0][0]); sc[i] = abs(V[int(t[1])][i] - V[int(t[2])][i]) / float(t[3])
        elif t[0] == 'verts': on = True
        elif on and len(t) == 9:
            a = [int(x) for x in t[:3]]; w = [float(x) for x in t[3:6]]; o = np.array([float(x) for x in t[6:]]) * sc
            out.append(sum(V[a[i]] * w[i] for i in range(3)) + o)
        elif on and len(t) == 1 and t[0].isdigit(): out.append(V[int(t[0])])
        elif on: on = False
    return np.array(out), euv, ef, efu


def mesh(name, V, F, UV=None, FU=None, smooth=True, sub=0):
    used = sorted({i for f in F for i in f}); m = {v: i for i, v in enumerate(used)}
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(V[i]) for i in used], [], [[m[i] for i in f] for f in F]); me.update()
    if UV is not None:
        l = me.uv_layers.new(name='UV'); k = 0
        for f in FU:
            for u in f: l.data[k].uv = UV[u]; k += 1
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if sub: s = o.modifiers.new('s', 'SUBSURF'); s.levels = sub; s.render_levels = sub
    return o, used


def fine(o):
    """Apply modifiers so the vertices can be edited directly."""
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me
    return me


def get_co(me):
    n = len(me.vertices); p = np.zeros(n * 3); me.vertices.foreach_get('co', p); return p.reshape(-1, 3)


def get_no(me):
    n = len(me.vertices); p = np.zeros(n * 3); me.vertices.foreach_get('normal', p); return p.reshape(-1, 3)


def set_co(me, p):
    me.vertices.foreach_set('co', np.ascontiguousarray(p, dtype=np.float64).reshape(-1)); me.update()


def lin(h):
    """'rrggbb' sRGB -> linear rgb tuple."""
    return tuple(((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (0, 2, 4))


def sm(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def vnoise(P, f, seed=0):
    """Cheap smooth 3D noise in about [-1,1] from summed sines (fully vectorised)."""
    r = np.random.default_rng(seed + 77); out = np.zeros(len(P))
    for _ in range(6):
        d = r.normal(0, 1, 3); d /= np.linalg.norm(d); out += np.sin(P @ d * f * r.uniform(.6, 1.6) + r.uniform(0, 6.28))
    return out / 3.0
