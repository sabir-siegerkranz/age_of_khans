"""Макет картины без Blender: те же sceny*.py, но вещи — простые грани, свет один. Видно, что где стоит, что висит и что торчит.
python maket.py pohod [ш в]  -> mk_pohod.png. Нужны numpy и PIL. Годится сценам из veshi.py и простых тел; фактуры и теней нет."""
import sys, os, math, random, re, numpy as np
from unittest.mock import MagicMock
from PIL import Image
H0 = HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; NAME = sys.argv[1]; W, H = [int(a) for a in sys.argv[2:4]] or (960, 540); random.seed(3)
class Vector:
    def __init__(s, p=(0, 0, 0)): s.x, s.y, s.z = map(float, p)
    def __iter__(s): return iter((s.x, s.y, s.z))
    def __len__(s): return 3
    def __getitem__(s, i): return (s.x, s.y, s.z)[i]
    def __add__(s, o): return Vector(a + b for a, b in zip(s, o))
    __radd__ = __add__
    def __sub__(s, o): return Vector(a - b for a, b in zip(s, o))
    def __mul__(s, k): return Vector(a * k for a in s)
    __rmul__ = __mul__
    def __truediv__(s, k): return s * (1 / k)
    def __neg__(s): return s * -1
    def dot(s, o): return sum(a * b for a, b in zip(s, o))
    length = property(lambda s: math.sqrt(s.dot(s)))
    def normalized(s): return s * (1 / (s.length or 1))
    def lerp(s, o, t): return s + (o - s) * t
    def cross(s, o): return Vector(np.cross(tuple(s), tuple(o)))
    def orthogonal(s): return s.cross(Vector((0, 0, 1) if abs(s.z) < .9 * s.length else (1, 0, 0)))
class Mat:
    def __init__(s, c, e=0, tex=None): s.c = np.array(c, float); s.e = e; s.tex = tex; s.node_tree = MagicMock(); s.name = ''
ALL = []
def eul(r): (a, b, c) = r; ca, sa, cb, sb, cc, sc_ = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c); return np.array([[cc, -sc_, 0], [sc_, cc, 0], [0, 0, 1]]) @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]) @ np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]])
class Obj:
    def __init__(s, n='', V=None, F=(), m=None, uv=None): s.name = n + str(len(ALL)); s.V = None if V is None else np.array([tuple(v) for v in V], float); s.F = F; s.m = m; s.uv = uv; s.location = Vector(); s.rotation_euler = (0, 0, 0); s.scale = (1, 1, 1); s.parent = None; s.modifiers = MagicMock(); s.data = MagicMock(); s.hide_render = False; ALL.append(s)
    def world(s, P): q = (P * np.array(tuple(s.scale))) @ eul(tuple(s.rotation_euler)).T + np.array(tuple(s.location)); return q if s.parent is None else s.parent.world(q)
sc = MagicMock(); sc.objects = ALL; D = MagicMock(); D.objects = MagicMock(); D.objects.__iter__ = lambda s: iter(list(ALL)); D.objects.new = lambda n, d: Obj(n); bpy = MagicMock()
def mat(n, c, r=.7, m=0, bump=0, scale=30, var=.25, emit=None, sss=0): return Mat(emit[0] if emit else c, 1 if emit else 0)
def imat(n, f, r=.9, bump=.3, mul=1): return Mat((200, 180, 140), 0, np.asarray(Image.open(HERE + f).convert('RGB')).astype(float)[::-1])
def ob(n, v, f, m, uv=None, smooth=False): return Obj(n, v, f, m, uv)
def grid(n, m, f): return [f(i, j) for i in range(n + 1) for j in range(m)], [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n) for j in range(m)]
def sph(x, y, z, r, m, sq=1): v, f = grid(7, 12, lambda i, j: (r * math.sin(math.pi * i / 7) * math.cos(j * math.pi / 6), r * math.sin(math.pi * i / 7) * math.sin(j * math.pi / 6), -r * math.cos(math.pi * i / 7))); o = ob('s', v, f, m); o.location = Vector((x, y, z)); o.scale = (1, 1, sq); return o
def pillow(x, y, z, sx, sy, sz, m, rot=(0, 0, 0)): o = sph(x, y, z, .5, m); p = o.V * 2; o.V = np.sign(p) * np.abs(p) ** .55 * .46; o.scale = (sx, sy, sz); o.rotation_euler = rot; return o
def tube(P, r, m, k=8):
    P = np.array([tuple(p) for p in P], float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; v = []
    for p, t, q in zip(P, T, r): a = np.cross(t, (0, 0, 1) if abs(t[2]) < .9 else (1, 0, 0)); a /= np.linalg.norm(a); b = np.cross(t, a); v += [p + q * (a * math.cos(j * 2 * math.pi / k) + b * math.sin(j * 2 * math.pi / k)) for j in range(k)]
    n = len(P); return ob('t', v, [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n - 1) for j in range(k)] + [tuple(range(k)), tuple(range((n - 1) * k, n * k))], m)
def curve(P, r, m, cyc=False, taper=None, res=3):   # грубо: сглаживание NURBS через среднее соседей
    P = [np.array(tuple(p), float) for p in P]; Q = [P[0]] + [(P[i - 1] + 4 * P[i] + P[i + 1]) / 6 for i in range(1, len(P) - 1)] + [P[-1]]; n = len(Q); return tube(Q, [r * (taper(i / max(1, n - 1)) if taper else 1) for i in range(n)], m)
def rod(a, b, r, m, r2=None): return tube([a, b], [r, r if r2 is None else r2], m, 14)
def ring(x, y, z, R, r, m, rot=(0, 0, 0), sx=1): v, f = grid(1, 1, lambda i, j: (0, 0, 0)); n, k = 28, 6; v = [((R + r * math.cos(j * 2 * math.pi / k)) * math.cos(i * 2 * math.pi / n), (R + r * math.cos(j * 2 * math.pi / k)) * math.sin(i * 2 * math.pi / n), r * math.sin(j * 2 * math.pi / k)) for i in range(n) for j in range(k)]; o = ob('r', v, [(i * k + j, ((i + 1) % n) * k + j, ((i + 1) % n) * k + (j + 1) % k, i * k + (j + 1) % k) for i in range(n) for j in range(k)], m); o.location = Vector((x, y, z)); o.rotation_euler = rot; o.scale = (sx, 1, 1); return o
h = open(H0 + 'hall.py').read(); cut = lambda s, n: re.search(r'(?ms)^def %s\(.*?(?=^\S)' % n, s).group(0)
exec(cut(h, 'box') + cut(h, 'quad') + cut(h, 'lathe') + cut(h, 'cyl')); exec(h[h.index('wood=mat('):h.index("if mode=='hall'")])
v_ = open(H0 + 'veshi.py').read(); exec(v_[v_.index('silver = mat('):v_.index('def curve(')]); exec(v_[v_.index('def coin('):])
def ear(p, a, tilt, L=.55, s=1., bare=0, m=None):   # макет колоса: стебель и толстый конец
    d = (math.cos(a) * math.cos(tilt), math.sin(a) * math.cos(tilt), math.sin(tilt)); Q = [(p[0] + d[0] * L * t, p[1] + d[1] * L * t, max(.006, p[2] + d[2] * L * t - .10 * L * t ** 3)) for t in (0, .3, .6, .8, .9, 1)]; tube(Q, [.0042 * s] * 3 + [.012 * s, .013 * s, .004 * s], m or straw)
def locust(x, y, z, rot, s=1.):   # макет насекомого: тело и прыжковые ноги
    r = rot if hasattr(rot, '__len__') else (0, 0, rot); c, q, e, g = math.cos(r[2]), math.sin(r[2]), math.cos(r[1]), math.sin(r[1]); T = lambda u, v, w: (x + s * ((u * e + w * g) * c - v * q), y + s * ((u * e + w * g) * q + v * c), z + s * (w * e - u * g)); b, d = mat('loc', (214, 174, 88)), mat('loc2', (178, 130, 62))
    tube([T(-.074, 0, .026), T(-.04, 0, .03), T(.02, 0, .032), T(.05, 0, .036), T(.066, 0, .034), T(.082, 0, .032)], [s * k for k in (.004, .017, .018, .022, .018, .004)], b)
    for k in (1, -1): tube([T(.008, k * .014, .030), T(-.020, k * .026, .044), T(-.048, k * .029, .062)], [s * .008, s * .006, s * .003], d); tube([T(-.048, k * .029, .062), T(-.060, k * .032, .030), T(-.074, k * .036, .003)], [s * .003] * 3, d)
s_ = open(H0 + 'sobytie.py').read(); exec(s_[s_.index('CAM, TGT'):s_.index("if NAME == 'kover'")])
globals()[NAME]()
C = np.array(CAM); fw = np.array(TGT) - C; fw /= np.linalg.norm(fw); rt = np.cross(fw, (0, 0, 1)); rt /= np.linalg.norm(rt); up = np.cross(rt, fw); f_ = LN / 36 * W; zb = np.full((H, W), 1e9); im = np.full((H, W, 3), (16., 18, 26)); nT = 0
Lk = np.array((-.62, -.50, .60))
for o in ALL:
    if o.V is None or o.m is None: continue
    if not isinstance(o.m, Mat): o.m = Mat((60, 40, 36), 1)
    P = o.world(o.V); q = P - C; z = q @ fw; S = np.stack([W / 2 + f_ * (q @ rt) / np.maximum(z, .05), H / 2 - f_ * (q @ up) / np.maximum(z, .05)], 1)
    for F in o.F:
        for k in range(1, len(F) - 1):
            t = [F[0], F[k], F[k + 1]]
            if z[t].min() < .06: continue
            a, b, c = S[t]; x0, y0 = np.maximum(np.floor(np.min(S[t], 0)), 0).astype(int); x1, y1 = np.minimum(np.ceil(np.max(S[t], 0)), (W - 1, H - 1)).astype(int)
            if x1 < x0 or y1 < y0: continue
            d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
            if abs(d) < 1e-9: continue
            X, Y = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); u = ((b[1] - c[1]) * (X - c[0]) + (c[0] - b[0]) * (Y - c[1])) / d; w = ((c[1] - a[1]) * (X - c[0]) + (a[0] - c[0]) * (Y - c[1])) / d; e = 1 - u - w; iz = u / z[t[0]] + w / z[t[1]] + e / z[t[2]]; zz = 1 / np.maximum(iz, 1e-9); ok = (u >= -1e-3) & (w >= -1e-3) & (e >= -1e-3) & (zz < zb[y0:y1 + 1, x0:x1 + 1])
            if not ok.any(): continue
            n = np.cross(P[t[1]] - P[t[0]], P[t[2]] - P[t[0]]); n /= np.linalg.norm(n) + 1e-12; n *= -np.sign(n @ (P[t[0]] - C)) or 1; sh = 1 if o.m.e else .28 + .8 * max(0, n @ Lk); col = np.broadcast_to(o.m.c, (*X.shape, 3))
            if o.m.tex is not None and o.uv: T = o.m.tex; uv = np.array([o.uv[j] for j in t]); U = [(u * uv[0, j] / z[t[0]] + w * uv[1, j] / z[t[1]] + e * uv[2, j] / z[t[2]]) * zz for j in (0, 1)]; col = T[(np.nan_to_num(U[1]) % 1 * (len(T) - 1)).astype(int), (np.nan_to_num(U[0]) % 1 * (T.shape[1] - 1)).astype(int)]
            zb[y0:y1 + 1, x0:x1 + 1][ok] = zz[ok]; im[y0:y1 + 1, x0:x1 + 1][ok] = (col * sh)[ok]; nT += 1
Image.fromarray(im.clip(0, 255).astype('uint8')).save(H0 + 'mk_' + NAME + '.png'); print(NAME, 'граней', nT)
