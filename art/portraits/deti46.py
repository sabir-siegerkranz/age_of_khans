"""ART-46. Дети двора: мальчик и девочка до 6 и до 13 лет, четыре лица. Голова — детские цели MakeHuman, своё здесь: плечи ребёнка, гладкие волосы прядью по черепу, чёлка, косы, вышитый арахчын, келагаи.
KHAN_WS=../ws python deti46.py k_az_1 [lo|ser] -> ws/out/<id>.jpg ; карточки: --card [ids] ; лист: --list куда.jpg [lo]"""
import sys, os, json, time, hashlib, math
import numpy as np
import bpy
from mathutils import Vector
from scipy.ndimage import gaussian_filter
from people import spec, ALIAS, BLACK, DBROWN, BROWN
from masters import HERE, suk
from mh import lin, mesh, sm, vnoise
from hats import tube, ball, clothmat
import dress as DR
OT = lambda w: {'X:eye-left-opened-up': w, 'X:eye-right-opened-up': w}
UL = lambda w: {'mouth/mouth-angles-up': w, 'X:mouth-corner-puller': w * .35, 'LR:cheek/cheek-trans-up': w * .4}
BARE = dict(_replace=True, k='none')
PAPAQ = dict(_replace=True, k='papaq', h=.66, c='17120f', fl=.07, taper=0, z=.50, tilt=-9)
# id: лет, пол, доля младенца, нрав, черты, мимика, кожа, глаз, взгляд, бровь, волосы, платье, поза, плечи (ширина, скат), фон, шапка, причёска
D = {
 # мальчик лет пяти: круглые щёки, нос пуговкой, глаза вверх, улыбка; синий вышитый арахчын, вихор
 'k_az_1': dict(y=5, sex='m', t=.42, ex='merry', F=dict(hround=.35, cvol=.45, nup=.45, nshort=.3, esc=.35, earw=.55, lipl=.2), P={**OT(.18), **UL(.55)}, skin='d2a07c', eye='brown', gaze=(1.0, 0, 1.3), brow=dict(z=.165, arch=.045, tilt=-.005, lift=-.01, thick=.36), hc='3a2416',
   dress=suk('8a3226', 'c9a860', 'b8975a', buttons='8a6a3a', btop=6.35), pose=dict(yaw=-13, cam=-1, pitch=-4, roll=-5, bot=2.1), sh=(.62, .24), up=.22, tint=(44, 66, 62), vid='skull', pr='vihor'),
 # девочка лет пяти: овал сердечком, зелёные глаза в упор, чёлка, две тонкие косички с красными лентами, бусы
 'd_az_1': dict(y=5, sex='f', t=.34, ex='sly', F=dict(hinv=.35, cvol=.3, nnarrow=.3, nshort=.35, esc=.5, eup=.3, lipu=.3, lipl=.3, **{'mw-': .35, 'chw-': .3}), P={**OT(.26), **UL(.2)}, skin='d8a684', eye='green', gaze=(0, 0, .4), brow=dict(z=.160, arch=.055, tilt=.0, lift=-.01, thick=.30), hc='54331c',
   dress=suk('3f6a58', 'd9a13c', 'c48f34', buttons='b9b4a4', btop=6.35), pose=dict(yaw=14, cam=2, pitch=-3, roll=5, bot=2.1), sh=(.60, .26), up=.22, tint=(82, 58, 40), vid='none', pr='chelka'),
 # мальчик лет двенадцати: лицо вытянулось, нос с горбинкой, прямые брови, серьёзен; чёрная каракулевая папаха, синий кафтан
 'b_az_1': dict(y=11, sex='m', t=.08, ex='firm', F=dict(hlong=.45, hoval=.3, nlong=.25, hump=.35, chprom=.35, cbone=.35, esc=.15, chw=.2, **{'cvol-': .3}), P={**OT(.02), **UL(.12)}, skin='b98660', eye='brown', gaze=(-.9, 0, .3), brow=dict(z=.130, arch=.028, tilt=.020, lift=.0, thick=.52), hc=BLACK,
   dress=suk('24405c', '7a2a24', '6a241f', buttons='a98a4a', btop=6.4), pose=dict(yaw=16, cam=3, pitch=1, roll=-1, bot=2.1), sh=(.78, .12), up=.13, tint=(84, 64, 42), vid='black', pr='viski'),
 # девочка лет двенадцати: узкое лицо, тёмные глаза миндалём в сторону, бровь дугой, спокойна; косы на груди, красное келагаи с каймой
 'd_az_2': dict(y=11, sex='f', t=0, ex='proud', F=dict(hoval=.55, hnarrow=.15, ngreek=.35, nnarrow=.3, nlong=.15, esc=.35, eup=.22, lipl=.45, lipu=.3, cbone=.25, **{'chw-': .35}), P={**OT(.12), **UL(.25)}, skin='cf9f7c', eye='brown', gaze=(1.5, 0, .1), brow=dict(z=.150, arch=.060, tilt=.0, lift=-.015, thick=.38), hc='1e120c',
   dress=suk('5a2a4a', '3f6f74', '386468', buttons='b9b4a4', btop=6.4), pose=dict(yaw=-15, cam=-2, pitch=-4, roll=3, bot=2.1), sh=(.74, .16), up=.16, tint=(50, 62, 80), vid='none', pr='kosy'),
}


def spec_of(pid):
    d = D[pid]; t = d['t']; yaw = d['pose']['yaw']
    C = spec(pid, 'az', 2, 12, 'child', d['ex'], ruler=False, idn=0, hat=PAPAQ if d['vid'] == 'black' else BARE, pose=dict(d['pose'], el=1), hair=dict(c=d['hc'], b=d['hc'], grey=0, head='none', len=0, side=0, mo=0, stubble=0), dress={**d['dress'], 'folds': .9})
    P = {}; g = 'female' if d['sex'] == 'f' else 'male'
    for kind, w in (('child', 1 - t), ('baby', t)):
        if w: P[f'macrodetails/caucasian-{g}-{kind}'] = w; P[f'macrodetails/universal-{g}-{kind}-averagemuscle-averageweight'] = w
    for k, v in {**{ALIAS[k]: v for k, v in d['F'].items()}, **d['P']}.items(): P[k] = P.get(k, 0) + v
    C.update(P=P, kid=1, nosz=.33 - .13 * t, rotz=.63 - .2 * t, years=d['y'], age=0., texage=0., naso=0, wr=0, flush=1.1 if d['y'] < 6 else .8, soft=.6, bezrta=1, role='child', skin=d['skin'], eye=d['eye'], fam='cau', gaze=d['gaze'], tint=d['tint'], skinsat=.95, lip=(1.0, .66, .63), deti=pid, v4=1)
    C['hair'] = dict(c=d['hc'], b=d['hc'], grey=0, head='none', len=0, side=0, mo=0, stubble=0)
    C['brow'] = dict(dict(x0=.10, x1=.47, pik=1., len=.75, asym=0, spad=2.3, n=1900), **d['brow']); C['light'] = {**C.get('light', {}), 'side': -1, 'fill': .46, 'ka': 28}; return C


class Cherep:   # поверхность головы в полярных координатах вокруг точки у темени: по ней ложатся волосы, шапочка, платок
    NA, NE, E0 = 180, 90, -1.25
    def __init__(s, M):
        s.M = M; s.c = np.array([0, M.hcy, M.ez + .2]); R = np.zeros((s.NE, s.NA)); E = np.linspace(s.E0, math.pi / 2, s.NE)
        for j, e in enumerate(E):
            for i in range(s.NA):
                v = s.v(i / s.NA * 2 * math.pi, e); h = M.bvh.ray_cast(Vector(s.c + v * 2.2), Vector(-v)); R[j, i] = np.linalg.norm(np.array(h[0]) - s.c) if h[0] else 1.1
        k = E < -.5; R[k] = np.minimum(R[k], 1.15); R = np.hstack([R, R, R]); s.R = gaussian_filter(R, 1.6)[:, s.NA:2 * s.NA]; s.E = E
    @staticmethod
    def v(a, e): return np.stack([np.sin(a) * np.cos(e), -np.cos(a) * np.cos(e), np.sin(e) + 0 * a], -1)   # a=0 лицо, pi затылок
    def r(s, V):
        V = V / np.linalg.norm(V, axis=-1, keepdims=True); a = np.arctan2(V[..., 0], -V[..., 1]) % (2 * math.pi); e = np.arcsin(np.clip(V[..., 2], -1, 1))
        x = a / (2 * math.pi) * s.NA; y = np.clip((e - s.E0) / (math.pi / 2 - s.E0) * (s.NE - 1), 0, s.NE - 1.001); i = np.floor(x).astype(int); j = y.astype(int); u = x - i; w = y - j; R = s.R; i0 = i % s.NA; i1 = (i + 1) % s.NA
        return (R[j, i0] * (1 - u) + R[j, i1] * u) * (1 - w) + (R[j + 1, i0] * (1 - u) + R[j + 1, i1] * u) * w
    def p(s, V, off): V = V / np.linalg.norm(V, axis=-1, keepdims=True); return s.c + V * (s.r(V) + off)[..., None]


def slerp(A, B, t):
    o = np.arccos(np.clip((A * B).sum(-1), -.9999, .9999))[..., None]; return (np.sin((1 - t) * o) * A + np.sin(t * o) * B) / np.sin(o)


def volosy(M, name, P, r0, mat, tip=.3):   # P: n × точек × 3, уже в мире
    n, k, _ = P.shape; hc = bpy.data.hair_curves.new(name); hc.add_curves([k] * n); hc.points.foreach_set('position', P.reshape(-1).astype(np.float32)); rad = r0 * M.rng.uniform(.75, 1.2, (n, 1)) * (1 - (1 - tip) * np.linspace(0, 1, k)[None] ** 2)
    at = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); at.data.foreach_set('value', rad.reshape(-1).astype(np.float32)); hc.materials.append(mat); o = bpy.data.objects.new(name, hc); M.sc.collection.objects.link(o)


LINIA = ([0, .45, .85, 1.15, 1.45, 1.75, 2.4, 3.15], [.66, .63, .48, .22, .02, -.25, -.55, -.62])   # край волос: угол от лица, высота


def korni(M, S, n):
    def f(q, _):
        V = q - S.c; a = np.arctan2(abs(V[:, 0]), -V[:, 1]); e = V[:, 2] / np.linalg.norm(V, axis=1); hl = np.sin(np.interp(a, *LINIA)) + .03 * np.sin(q[:, 0] * 31 + M.seed); ear = np.exp(-(((q[:, 1] + .42) / .2) ** 4 + ((q[:, 2] - (M.nz + .24)) / .34) ** 4)); return sm(hl - .05, hl + .07, e) * (1 - ear)
    M._tone *= 1 + (.9 * f(M.p2, None))[:, None] * (np.array(lin(M.C['hair']['c'])) * 1.2 + .10 - 1)   # кожа под волосами тёмная: не просвечивает
    p, _ = M.sample(f, n); V = p - S.c; return V / np.linalg.norm(V, axis=1)[:, None]


def strizhka(M, S, mat, n=30000, L=(.26, .5)):   # мальчик: от макушки во все стороны, чёлка на лоб
    V = korni(M, S, n); rng = M.rng; n = len(V); a0 = np.arctan2(abs(V[:, 0]), -V[:, 1]); c = Cherep.v(np.array(2.9), np.array(1.12)); U = V - (V @ c)[:, None] * c; U /= np.linalg.norm(U, axis=1)[:, None] + 1e-9; W = np.cross(c, U); kl = np.sin(np.round(V[:, 0] * 11) * 12.9 + np.round(V[:, 1] * 11) * 78.2) * 43758.5; kl -= np.floor(kl)
    th = np.arccos(np.clip(V @ c, -1, 1)); ln = rng.uniform(*L, n) * (1 - .55 * sm(1.0, 1.5, a0)) * (.85 + .3 * kl); k = 9; t = np.linspace(0, 1, k); P = np.zeros((n, k, 3)); sw = (kl - .5) * .35 + rng.normal(0, .07, n) + .10
    for i, u in enumerate(t): Q = np.cos(th + ln * u)[:, None] * c + np.sin(th + ln * u)[:, None] * U + W * (sw * ln * u)[:, None]; P[:, i] = S.p(Q, .008 + (.05 + .03 * kl) * math.sin(min(1, u * 1.5) * math.pi / 2) + .012 * u * rng.uniform(0, 1, n))
    volosy(M, 'str', M.pose(P, True), .0032, mat)


def prichoska(M, S, mat, chelka=False, n=42000):   # девочка: прямой пробор, волосы гладко за уши к косам; возвращает начала кос
    V = korni(M, S, n); rng = M.rng; n = len(V); s = np.where(V[:, 0] >= 0, 1., -1.); k = 15; t = np.linspace(0, 1, k); G = {q: Cherep.v(np.array(q * 1.95), np.array(-.62)) for q in (1, -1)}; B = np.where(s[:, None] > 0, G[1], G[-1]) + rng.normal(0, .045, (n, 3)); B /= np.linalg.norm(B, axis=1)[:, None]
    mid = Cherep.v(np.array(1.30), np.array(.32)); mid = np.stack([s * mid[0], 0 * s + mid[1], 0 * s + mid[2]], 1); fr = sm(.2, -.5, V[:, 1])[:, None]   # передняя прядь идёт дугой через висок
    lift = rng.uniform(.015, .075, n); kl = np.sin(np.round(np.arctan2(V[:, 2], V[:, 1]) * 9) * 12.9 + s) * 43758.5; kl -= np.floor(kl); P = np.zeros((n, k, 3))
    for i, u in enumerate(t):
        Q = slerp(V, B, u); m = slerp(V, mid, u * .9); m = slerp(m, B, u); w = fr * .55 * math.sin(u * math.pi); Q = Q * (1 - w) + m * w; P[:, i] = S.p(Q, .006 + (lift + .02 * (kl - .5)) * math.sin(min(1, u * 3) * math.pi / 2) + .05 * u)
    volosy(M, 'glad', M.pose(P, True), .0033, mat, .8)
    f = rng.choice(n, 260); W = P[f][:, :8] + rng.normal(0, .02, (260, 1, 3)) * t[None, :8, None] * 6; volosy(M, 'puh', M.pose(W, True), .0016, mat)   # выбившиеся волоски
    if chelka:
        m = 5200; a = rng.normal(0, .36, m).clip(-.78, .78); e = rng.uniform(.70, 1.05, m); kl = np.sin(np.round(a * 15) * 12.9) * 43758.5; kl -= np.floor(kl); e1 = .215 + .03 * kl + .16 * (abs(a) / .78) ** 2 + rng.normal(0, .022, m); a1 = a * 1.12 + (kl - .5) * .03; k = 11; P = np.zeros((m, k, 3))
        for i, u in enumerate(np.linspace(0, 1, k)): P[:, i] = S.p(Cherep.v(a + (a1 - a) * u, e + (e1 - e) * u), .035 + .075 * math.sin(min(1, u * 1.6) * math.pi / 2) - .045 * u ** 3 + .02 * kl)
        volosy(M, 'chel', M.pose(P, True), .0031, mat, .35)
    return {q: M.pose(S.p(G[q][None], .06), True)[0] for q in (1, -1)}


def kosa(M, mat, s, P0, z1, x1, a=.085, lenta='a02822'):   # коса из трёх прядей через плечо на грудь
    M.sc.view_layers[0].update(); dg = bpy.context.evaluated_depsgraph_get(); rng = M.rng; zs = np.linspace(P0[2] - .45, z1, 26); pts = [P0, P0 + np.array([s * .03, -.10, -.22])]
    for i, z in enumerate(zs):
        u = i / 25; x = s * (abs(P0[0]) * (1 - sm(0, .6, u)) + x1 * sm(0, .6, u)); h = M.sc.ray_cast(dg, Vector((x, -7, z)), Vector((0, 1, 0))); y = h[1].y - a * 1.0 if h[0] else -1.; y0 = P0[1] - .35; pts.append(np.array([x, min(y, y0) if u > .25 else y0 + (min(y, y0) - y0) * u / .25, z]))
    pts = np.array(pts); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; L = d[-1]; N = 170; q = np.linspace(0, L, N); C = np.stack([gaussian_filter(np.interp(q, d, pts[:, i]), 7, mode='nearest') for i in range(3)], 1); C[0] = P0
    T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; O = np.array([s * .25, -1, .1]); O = O - (T @ O)[:, None] * T; O /= np.linalg.norm(O, axis=1)[:, None]; B = np.cross(T, O); tap = (1 - .42 * (q / L))[:, None] * a; ph = q / (a * 4.6) * 2 * math.pi
    for j in range(3):
        f = ph + 2 * math.pi * j / 3; c = C + B * tap * .82 * np.sin(f)[:, None] + O * tap * .46 * np.sin(2 * f)[:, None]; m = 420; A = rng.uniform(0, 2 * math.pi, m); r = np.sqrt(rng.uniform(.2, 1, m)) * .62
        P = c[None] + tap[None] * ((r * np.cos(A))[:, None, None] * B[None] + (r * .85 * np.sin(A))[:, None, None] * O[None]) + rng.normal(0, .004, (m, 1, 3)); volosy(M, 'kosa', P, .0036, mat, .9)
    E = C[-1]; m = 500; k = 8; dr = T[-1] + rng.normal(0, .16, (m, 3)); ln = rng.uniform(.14, .30, m); u = np.linspace(0, 1, k); P = E + rng.normal(0, .03, (m, 1, 3)) + dr[:, None] * (ln[:, None] * u)[..., None]; volosy(M, 'kist', P, .0032, mat, .3)   # кисточка
    lm = clothmat(M, 'lenta', lin(lenta), .6, 30, .3, .01, .4); w = a * .62
    for z in np.linspace(-.09, .0, 5): tube(M, [tuple(E + T[-1] * z + B[-1] * w * math.cos(g) + O[-1] * w * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 20, endpoint=False)], .016, lm, True, rigid=None)
    for g in (-1, 1): tube(M, [tuple(E + B[-1] * g * x_ + O[-1] * .07 - np.array([0, 0, y_])) for x_, y_ in ((.02, .03), (.10, -.02), (.15, .03), (.08, .07), (.02, .04))], .017, lm, rigid=None); tube(M, [tuple(E + B[-1] * g * x_ + O[-1] * .08 - np.array([0, 0, y_])) for x_, y_ in ((.01, .03), (.05, .14), (.07, .26))], .015, lm, rigid=None)


def tkan(M, name, V, F, col, rough=.9, bump=(40, .5, .02)):   # сетка с росписью по вершинам
    o, used = mesh(name, V, F); me = o.data; at = me.color_attributes.new('cv', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.concatenate([col[used], np.ones((len(used), 1))], 1).reshape(-1).astype(np.float32))
    m = clothmat(M, name + 'm', (.5, .5, .5), rough, *bump, .15); nt = m.node_tree; a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'cv'; nt.links.new(a.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m); return o


def smes(col, k, c): return col * (1 - np.clip(k, 0, 1)[:, None]) + np.array(lin(c)) * np.clip(k, 0, 1)[:, None]


def arahchyn(M, S, pole='22405e', zub='b8382c', svet='e6d6ac', zol='cf9f3e'):   # шапочка на темени: вышитые цветы, зубцы по краю
    NA, NV = 640, 190; a = np.tile(np.linspace(0, 2 * math.pi, NA, endpoint=False), NV); v = np.repeat(np.linspace(0, 1, NV), NA); A = np.minimum(a, 2 * math.pi - a); rim = np.interp(A, [0, .6, 1.2, 1.7, 2.4, 3.15], [.76, .73, .58, .38, .20, .14]); e = rim + (math.pi / 2 - .002 - rim) * v; gr = .010 * abs(np.cos(a * 8)) ** .5 * sm(.25, .35, v) * sm(.98, .7, v)
    P = S.p(Cherep.v(a, e), .085 + .13 * np.sin(np.minimum(1, v * 1.3) * math.pi / 2) + gr + .004 * np.sin(a * 160) * np.sin(v * 190)); col = np.tile(np.array(lin(pole)), (len(a), 1)); u = (a * 8 / (2 * math.pi)) % 1 - .5; ue = u * np.cos(e) * 1.25
    def cv(x, y, r, n, c1, c2):   # цветок
        nonlocal col; X = ue - x; Y = (v - y) * 1.05; R = np.hypot(X, Y); g = np.arctan2(Y, X); col = smes(col, sm(r * 1.08, r * .96, R / (.62 + .38 * abs(np.cos(g * n / 2)))), c1); col = smes(col, sm(r * .42, r * .36, R), c2)
    cv(0, .42, .155, 6, svet, zub); cv(0, .69, .085, 5, zol, svet)
    for q in (-1, 1): cv(q * .29, .36, .065, 4, zub, zol)
    col = smes(col, (abs(abs(u) - .5) * np.cos(e) < .012) * (v > .25), zol); col = smes(col, (v < .22) * 1., 'd8c594'); w = (a * 40 / (2 * math.pi)) % 1; col = smes(col, (abs(w - .5) * 2 < 1 - (v - .03) / .16) * (v > .03) * (v < .19), zub); col = smes(col, (abs(v - .225) < .013) | (v < .025), zol); col = smes(col, sm(.10, .08, (1 - v)), zub)
    Fc = [[j * NA + i, j * NA + (i + 1) % NA, (j + 1) * NA + (i + 1) % NA, (j + 1) * NA + i] for j in range(NV - 1) for i in range(NA)]; tkan(M, 'arah', M.pose(P, True), Fc, col, bump=(60, .6, .012))
    r = clothmat(M, 'kray', lin('7a2a20'), .95, 40, .6, .02, .2); tube(M, P[:NA:4], .026, r, True); M.hat_top = max(getattr(M, 'hat_top', 0), M.pose(P, True)[:, 2].max())


def kelagai(M, S, pole='a5281f', kaima='e8d8b0', tem='2c1712'):   # шёлковый платок: лежит на темени за пробором, сзади падает на плечи, у лица волосы открыты
    NA, NV = 560, 300; aa = np.linspace(.0, 2 * math.pi, NA, endpoint=False); A = np.minimum(aa, 2 * math.pi - aa); hang = sm(1.28, 1.75, A); el = np.interp(A, [0, .5, .9, 1.2, 1.45, 3.15], [.86, .80, .58, .24, -.12, -.12]); z1 = 5.55 + .25 * np.cos(aa * 2)
    V = np.zeros((NV, NA, 3)); t = np.linspace(0, 1, NV); L1 = math.pi / 2 - el; L2 = hang * 1.55; L = L1 + L2
    for j, u in enumerate(t):
        s_ = u * L; e = math.pi / 2 - .002 - np.minimum(s_, L1); P = S.p(Cherep.v(aa, e), .13 + .03 * np.sin(aa * 3 + 1) * np.sin(e)); dr = np.maximum(0, s_ - L1); k = sm(0, .9, dr); rad = Cherep.v(aa, 0 * aa)
        fold = (.055 * np.sin(aa * 17 + 1.3 * np.sin(aa * 3)) + .035 * np.sin(aa * 29 + 2)) * (sm(.9, 1.7, A)) * (.25 + k); P = P + rad * (fold * sm(.3, 1, s_ / L1) + .16 * k)[:, None]; P[:, 2] -= dr * .95; P[:, 1] += .10 * k * (A < 1.9); V[j] = P
    for j in range(NV): V[j] = np.stack([gaussian_filter(V[j][:, i], 1.2, mode='wrap') for i in range(3)], 1)
    Q = V.reshape(-1, 3); Q = M.pose(Q, True) * 1.; d = (L[None] * (1 - t[:, None])).reshape(-1); a = np.tile(aa, NV); col = np.tile(np.array(lin(pole)), (len(d), 1)); w = (a * 46 / (2 * math.pi)) % 1 - .5
    X = (((a * 30 / (2 * math.pi)) % 1) - .5) * .17; Y = d % .17 - .085; col = smes(col, sm(.021, .015, np.hypot(X, Y)) * (d > .42), kaima); col = smes(col, (d < .19) * 1., kaima); buta = np.hypot(w * .125, (d - .112) * .62 + .0) ; col = smes(col, sm(.034, .028, buta), pole); col = smes(col, sm(.016, .012, buta), kaima); col = smes(col, (abs(d - .19) < .012) | (abs(d - .03) < .012), tem)
    Fc = [[j * NA + i, j * NA + (i + 1) % NA, (j + 1) * NA + (i + 1) % NA, (j + 1) * NA + i] for j in range(NV - 1) for i in range(NA)]; o = tkan(M, 'kel', Q, Fc, col, .5, (14, .15, .02)); s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = .014; M.hat_top = max(getattr(M, 'hat_top', 0), Q[:, 2].max())


def busy(M, z0, cv, r=.034, n=34, hw=.52):   # нитка бус по вороту
    M.sc.view_layers[0].update(); dg = bpy.context.evaluated_depsgraph_get(); ms = [M.mat('bus%d' % i, lin(c), .25, Coat_Weight=.6) for i, c in enumerate(cv)]
    for i in range(n):
        u = -1 + 2 * i / (n - 1); x = u * hw; z = z0 + .42 * abs(u) ** 2.2; h = M.sc.ray_cast(dg, Vector((x, -7, z)), Vector((0, 1, 0)))
        if h[0]: ball(M, np.array(h[1]) + np.array([0, -r * .6, 0]), r, ms[i % len(ms)], (1, 1, 1), None)


_make = DR.make


def plechi(M, d):   # плечи ребёнка уже и покатее взрослых: сужаем тело до платья; потом платье, волосы, шапочка
    pid = M.C.get('deti')
    if not pid: return _make(M, d)
    k, sk = D[pid]['sh']
    for Q in (M.BV, M.p2):
        x = abs(Q[:, 0]); w = sm(6.95, 6.55, Q[:, 2]); nx = np.where(x > .48, .48 + (x - .48) * k, x); Q[:, 2] -= w * sk * sm(.45, 1.5, x); Q[:, 0] = np.sign(Q[:, 0]) * (x + (nx - x) * w)
    X, Z, fr = M._X, M._Z, M._fr; gg = lambda x, z, rx, rz: np.exp(-((X - x) / rx) ** 2 - ((Z - z) / rz) ** 2) * fr; dk = .275 * gg(M.ex, M.ez - .13, .2, .07) + .28 * gg(M.ex, M.ez + .1, .22, .06) + .25 * gg(0, M.ez + .03, .06, .1)
    M._tone /= 1 + np.clip(dk, 0, 1)[:, None] * (np.array([.72, .62, .64]) - 1); M._tone *= 1 + .12 * gg(M.ex, M.ez - .12, .24, .10)[:, None]; M._tone *= 1 + .5 * gg(.46, M.nz - .05, .20, .17)[:, None] * (np.array([1.06, .84, .80]) - 1)   # без взрослых теней под глазами, румянец на щеках
    was = set(bpy.data.objects); _make(M, d)
    for o in set(bpy.data.objects) - was: o.location.z += D[pid]['up']   # шея ребёнка короткая: платье поднято к подбородку
    S = Cherep(M); mat = M.hairmat('detvol', lin(M.C['hair']['c']), .38, 0, .46); pr = D[pid]['pr']
    if pr == 'vihor': strizhka(M, S, mat); arahchyn(M, S)
    if pr == 'viski': strizhka(M, S, mat, 22000, (.16, .30))
    if pr == 'chelka':
        G = prichoska(M, S, mat, True); [kosa(M, mat, s, G[s], 5.55, .66, .072) for s in (1, -1)]; busy(M, 6.28 + .25, ('b8342a', 'e0d6bc', '2f6f78'))
    if pr == 'kosy':
        G = prichoska(M, S, mat); [kosa(M, mat, s, G[s], 5.0, .60, .098, 'b08c48') for s in (1, -1)]; kelagai(M, S); busy(M, 6.22 + .16, ('c9b27a', 'c9b27a', '7a1f2a'), .03, 38)


DR.make = plechi


def list_(out, lo):   # четверо, под ними 120×150 среди людей двора, и двор эталона
    from PIL import Image
    O = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); o = lambda p, s: Image.open(f'{os.environ["KHAN_WS"]}/out/{p}.jpg' if lo and p in D else f'{O}/{p}.jpg').convert('RGB').resize(s, 1); W = Image.new('RGB', (1240, 1010), '#1a1410')
    for i, p in enumerate(D): W.paste(o(p, (300, 375)), (8 + i * 308, 8)); W.paste(o(p, (120, 150)), (8 + i * 124, 391))
    for i, p in enumerate('c_az_2 p_az_27 p_az_28 m_asiq_1 r_kar'.split()): W.paste(o(p, (120, 150)), (540 + i * 124, 391))
    e = Image.open(os.path.join(HERE, '../../../khanates-team/specs/ui/etalon/6-dvor.jpg')).convert('RGB').crop((70, 255, 1170, 640)); W.paste(e.resize((1224, 428), 1), (8, 560)); W.save(out, quality=88)


if __name__ == '__main__':
    from mh import WS
    import post
    if sys.argv[1] == '--list': list_(sys.argv[2], 'lo' in sys.argv); sys.exit()
    if sys.argv[1] == '--card':
        from PIL import Image
        O = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); mf = os.path.join(O, 'manifest.json'); E = json.load(open(mf))
        for pid in sys.argv[2:] or D:
            im = Image.open(f'{WS}/out/{pid}.jpg'); assert im.width == 720, pid; d = D[pid]; q = im.width // 160; p = os.path.join(O, pid + '.jpg')
            post.save_card(im.crop((q, q * 5 // 4, im.width - q, im.height - q * 5 // 4)), p, (300, 375), 86, 20000); print(pid, os.path.getsize(p)); m = dict(id=pid, people='az', face=list(D).index(pid) + 21, age=d['y'], role='child', expr=d['ex'], ruler=None, name=None)
            if d['sex'] == 'f': m['sex'] = 'f'
            E = [x for x in E if x['id'] != pid] + [m]
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    import khan
    for pid in [a for a in sys.argv[1:] if a in D]:
        C = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/{pid}.png'; lo = 'lo' in sys.argv; M = khan.Man(C, seed).build(); print('собран %.0fs' % (time.time() - t), flush=True)
        if not lo: sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'khanates-team', 'tools')); import metal; metal.vklyuchi(M.sc)
        fc = M.shoot(png, *((360, 450, 24) if lo else (720, 900, 40))); post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
