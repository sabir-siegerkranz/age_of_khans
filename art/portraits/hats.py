# Headgear. Every hat is built around the measured ellipse of the head at the hat line,
# in the un-posed head frame, and moved with the head by M.pose(..., rigid=True).
import math
import numpy as np
import bpy
from mh import *


def _subs(o, lv=2):
    q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = lv


def lathe(M, name, prof, hz, tilt, n=128, dr=0., sq=0., mod=None):
    """prof: [(radial offset, height)]. sq>0 squares the section. mod(a, j) -> extra radius."""
    cy = M.hcy; rx = M.hrx + .035 + dr; ry = M.hry + .035 + dr

    def hp(a, rr, z):
        ca, sa = math.cos(a), math.sin(a)
        if sq: k = (abs(ca) ** (2 + sq * 6) + abs(sa) ** (2 + sq * 6)) ** (-1 / (2 + sq * 6)); ca, sa = ca * k, sa * k
        x = (rx + rr) * ca; y = (ry + rr) * sa
        return np.array([x, cy + y * math.cos(tilt) - z * math.sin(tilt), hz + y * math.sin(tilt) + z * math.cos(tilt)])
    v = [hp(i / n * 2 * math.pi, r + (mod(i / n * 2 * math.pi, j) if mod else 0), z) for j, (r, z) in enumerate(prof) for i in range(n)]
    f = [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(len(prof) - 1) for i in range(n)]
    v = M.pose(np.array(v), True); o, _ = mesh(name, v, f); M.hat_top = max(getattr(M, 'hat_top', 0), v[:, 2].max()); return o, hp


def clothmat(M, name, c, rough=.8, scale=7, st=.5, dist=.05, sheen=.3, **k):
    m = M.mat(name, c, rough, Sheen_Weight=sheen, **k); nt = m.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 5
    w = nt.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 90
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = st; bp.inputs['Distance'].default_value = dist; b2 = nt.nodes.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = .15; b2.inputs['Distance'].default_value = .008
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); nt.links.new(tc.outputs['Object'], w.inputs['Vector']); nt.links.new(nz.outputs[0], bp.inputs['Height']); nt.links.new(w.outputs[0], b2.inputs['Height'])
    nt.links.new(bp.outputs[0], b2.inputs['Normal']); nt.links.new(b2.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal']); return m


def tube(M, P, r, material, cyclic=False, radii=None, res=4, rigid=True):
    P = M.pose(np.array(P), rigid) if rigid is not None else np.array(P)
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = res; cu.use_fill_caps = True; sp = cu.splines.new('POLY'); sp.points.add(len(P) - 1); sp.use_cyclic_u = cyclic
    for i, pp in enumerate(P): sp.points[i].co = (*pp, 1); sp.points[i].radius = 1 if radii is None else radii[i]
    ob = bpy.data.objects.new('t', cu); cu.materials.append(material); M.sc.collection.objects.link(ob); return ob


def ball(M, c, r, material, scale=(1, 1, 1), rigid=True):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=r); me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free()
    v = get_co(me) * np.array(scale) + np.array(c); set_co(me, M.pose(v, True) if rigid is not None else v); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new('b', me); me.materials.append(material); M.sc.collection.objects.link(o); return o


def kaima(M, c, c2):
    """Расшитая полоса чалмы: мелкие цветы и золотая нить по тому же полотну (портрет Теймураза II, Антропов, 1761: вышивка по белому)."""
    import bpy
    if 'kaima' in bpy.data.materials: return bpy.data.materials['kaima']
    m = clothmat(M, 'kaima', c, .8, 7, .4, .04, .3); nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); v = nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 9.; r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements
    e[0].position = 0; e[0].color = (*lin('d8b050'), 1); e[1].position = .12; e[1].color = (*lin(c2), 1); q = e.new(.34); q.color = (*lin('5a6a3a'), 1); q = e.new(.42); q.color = (*c, 1); q = e.new(.66); q.color = (*lin('b08a3a'), 1); q = e.new(.72); q.color = (*c, 1)
    nt.links.new(tc.outputs['Object'], v.inputs['Vector']); nt.links.new(v.outputs['Distance'], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); return m


def wrap(M, h, hz, tilt, c, turns, lev0=.08, lev1=.7, bulk=1., thick=(.1, .135), sl=(.10, .2), dr=0.):
    """Turban: crossed bands, each a flattened tube with its own slant."""
    rng = M.rng; cl = clothmat(M, 'wrap', c, .78, 7, .5, .05, .4); ct, st = math.cos(tilt), math.sin(tilt); n = 90; cy = M.hcy; rx = M.hrx + .035 + dr; ry = M.hry + .035 + dr
    for j in range(turns):
        s = (-1) ** j; lev = lev0 + (lev1 - lev0) * j / max(1, turns - 1); slj = s * rng.uniform(*sl); ph = rng.uniform(-.3, .3); R0 = .06 + .13 * math.sin(math.pi * (j + 1) / (turns + 1)) * bulk; P = []; rad = []
        for i in range(n):
            a = i / n * 2 * math.pi; x = (rx + R0) * math.cos(a); y = (ry + R0) * math.sin(a); z = lev + slj * math.cos(a + ph) + .02 * math.sin(5 * a + j); P.append((x, cy + y * ct - z * st, hz + y * st + z * ct)); rad.append(1 + .16 * math.sin(3 * a + j * 1.7))
        o = tube(M, P, rng.uniform(*thick), kaima(M, c, h['c2']) if h.get('c2') and j % 3 == 1 else cl, True, rad, 5); M.hat_top = max(M.hat_top, np.array(M.pose(np.array(P), True))[:, 2].max() + .12)
    return cl


def jiqqa(M, hp, z, gem='8a1220', plume='e8e2d2', size=1., out=.03):
    """Jewelled aigrette on the front of the hat: the mark of a ruler."""
    a = -math.pi / 2; c = hp(a, out, z); gold = M.mat('jg', lin('c99a3a'), .3, Metallic=.9)
    ball(M, c, .085 * size, gold, (1, .5, 1.25)); ball(M, c + np.array([0, -.035, 0]), .05 * size, M.mat('gem', lin(gem), .08, Coat_Weight=1.), (1, .6, 1.3))
    for k in (-1, 1): ball(M, c + np.array([k * .1 * size, -.01, -.02]), .028 * size, M.mat('pearl', (.85, .82, .75), .25), (1, .7, 1))
    if plume:
        m = 900; R = c + np.array([0, -.02, .08 * size]) + M.rng.normal(0, .012, (m, 3)); d = np.stack([M.rng.normal(0, .22, m), -.25 + M.rng.normal(0, .08, m), np.ones(m)], 1)
        M.hairs('plume', R, d, M.rng.uniform(.35, .75, m) * size, 9, .0035, M.hairmat('pl', lin(plume), .15, 0, .5), grav=-.02, jit=.05, tip=.2, rigid=True)
        M.hat_top = max(M.hat_top, M.pose(np.array([c]), True)[0][2] + .8 * size)


def wig(M, c):
    """Powdered 18th-century wig. The combed hair itself is grown by khan.do_hair over this close underlay (so no scalp shows
    through); here: the underlay, two rolled curls over each ear and a queue with a black ribbon."""
    m = clothmat(M, 'wig', [q * .9 for q in c], .95, 60, .8, .02, .5); cy = M.hcy; ez = M.ez; x0 = M.hrx + .05
    lod0 = M.lod; M.lod = max(lod0, .85)   # the wig keeps its strands even on the small figures of the court scenes
    o, hp = lathe(M, 'wigcap', [(-.02, -.3), (.02, -.05), (.03, .25), (-.01, .55), (-.2, .8), (-.5, .93), (-.79, .97)], ez + .34, math.radians(-40), dr=.0); _subs(o); o.data.materials.append(m)
    # combed hair lying on the underlay, drawn back from the forehead
    prof = [(-.015, -.3), (.02, -.05), (.03, .25), (-.01, .55), (-.2, .8), (-.5, .93), (-.76, .97)]; n = 36000; rng = M.rng; a = rng.uniform(0, 2 * math.pi, n); t = rng.uniform(0, 1, n) ** .8 * (len(prof) - 1)
    i0 = np.minimum(t.astype(int), len(prof) - 2); f = t - i0; pr = np.array(prof); rr = pr[i0, 0] * (1 - f) + pr[i0 + 1, 0] * f; zz = pr[i0, 1] * (1 - f) + pr[i0 + 1, 1] * f
    R = np.array([hp(a[i], rr[i] + .012, zz[i]) for i in range(n)]); cen = np.array([0, cy, ez + .35]); nn = R - cen; nn /= np.linalg.norm(nn, axis=1)[:, None]
    back = np.array([0, 1., -.3]); d = back[None] - (nn @ back)[:, None] * nn + nn * .0 + np.stack([np.sign(R[:, 0]) * .12, 0 * a, 0 * a], 1)
    M.hairs('wighair', R - nn * .004, d, rng.uniform(.26, .46, n), 8, .0032, M.hairmat('wigh', c, .14, 0, .6), curl=.002 * np.ones(n), grav=.1, jit=.014, tip=.4, rigid=True)
    wm = M.hairmat('wigh2', c, .14, 0, .6); lump = [.75, 1.1, .9, 1.12, .9, 1.12, .9, 1.1, .75]
    # the toupet: hair rolled up and back from the brow, higher in the middle
    A_ = np.linspace(-math.pi / 2 - 1.05, -math.pi / 2 + 1.05, 13); P_ = np.array([hp(q, -.045, -.235) for q in A_]); r0 = .085
    lm = np.array([.55, .8, .95, 1.05, 1.15, 1.25, 1.3, 1.25, 1.15, 1.05, .95, .8, .55]); tube(M, [tuple(q) for q in P_], r0, m, radii=list(lm), res=6)
    k_ = 9000; u = rng.uniform(0, 12, k_); j_ = np.minimum(u.astype(int), 11); f_ = (u - j_)[:, None]; C_ = P_[j_] * (1 - f_) + P_[j_ + 1] * f_; rad = r0 * 1.02 * (lm[j_] * (1 - f_[:, 0]) + lm[j_ + 1] * f_[:, 0])
    out_ = C_ - np.array([0, cy, 0]); out_[:, 2] = 0; out_ /= np.linalg.norm(out_, axis=1)[:, None]; up_ = np.array([0, 0, 1.]); ph = rng.uniform(-1.1, 1.9, k_)
    Nn = out_ * np.cos(ph)[:, None] + up_ * np.sin(ph)[:, None]; Td = -out_ * np.sin(ph)[:, None] + up_ * np.cos(ph)[:, None]
    M.hairs('toupet', C_ + Nn * rad[:, None], Td + (.1 - .1 * ph)[:, None] * Nn - .7 * np.clip(ph, 0, 2)[:, None] * out_, rng.uniform(.17, .33, k_), 9, .003, wm, jit=.012, tip=.35, rigid=True)
    for s in (1, -1):
        for z, r, y0, y1 in ((ez + .05, .105, -.3, .2), (ez - .17, .1, -.26, .23)):
            tube(M, [(s * (x0 - .03 * abs(t - .5)), cy + y0 + (y1 - y0) * t, z - .03 * t) for t in np.linspace(0, 1, 9)], r, m, radii=lump, res=6)
            k_ = 1600; u = rng.uniform(.04, .96, k_); ph = rng.uniform(0, 2 * math.pi, k_); cx_ = s * (x0 - .03 * abs(u - .5)); C_ = np.stack([cx_, cy + y0 + (y1 - y0) * u, z - .03 * u], 1)
            Rr = C_ + r * 1.02 * np.stack([np.cos(ph), 0 * ph, np.sin(ph)], 1); M.hairs('curl', Rr, np.stack([-np.sin(ph), 0 * ph, np.cos(ph)], 1) + .25 * np.stack([np.cos(ph), 0 * ph, np.sin(ph)], 1), rng.uniform(.07, .13, k_), 6, .003, wm, jit=.06, tip=.4, rigid=True)
    M.lod = lod0
    yb = cy + M.hry + .02; tube(M, [(0, yb, ez - .15), (0, yb + .1, ez - .6), (0, yb + .08, ez - 1.2), (0, yb + .04, ez - 1.6)], .09, m, radii=[1, 1, .8, .5])
    rb = M.mat('ribbon', (.008, .008, .01), .5); ball(M, (0, yb + .1, ez - .5), .12, rb, (1.8, .6, .6)); ball(M, (.16, yb + .08, ez - .72), .07, rb, (.6, .5, 1.8)); ball(M, (-.16, yb + .08, ez - .72), .07, rb, (.6, .5, 1.8))


def po_cherepu(M, prof, hz, tilt, sq=0, zap=.06):
    """во сколько раз поднять шапку, чтобы весь череп выше края лежал внутри неё с запасом zap. Меряется по самой голове, с наклоном шапки"""
    p = M.p2; p = p[p[:, 2] > hz + .05] - np.array([0, M.hcy, hz]); c, s = math.cos(tilt), math.sin(tilt); y = p[:, 1] * c + p[:, 2] * s; z = -p[:, 1] * s + p[:, 2] * c; rx, ry = M.hrx + .035, M.hry + .035
    a = np.arctan2(y / ry, p[:, 0] / rx); q = 1.
    if sq: n = 2 + sq * 6; q = (abs(np.cos(a)) ** n + abs(np.sin(a)) ** n) ** (-1 / n)
    off = np.hypot(p[:, 0], y) - 1 / np.maximum(np.hypot(p[:, 0] / rx, y / ry), 1e-6) * q * np.hypot(p[:, 0], y)   # насколько точка уже стенки шапки; виски не в счёт: их закрывает ширина, а не высота
    ok = off < -.16; off, z = off[ok], z[ok]; i0 = max(range(len(prof)), key=lambda i: (prof[i][0], i)); R = [q_[0] for q_ in prof[i0:]][::-1]; Z_ = [q_[1] for q_ in prof[i0:]][::-1]; vys = np.interp(np.clip(off, R[0], R[-1]), R, Z_)
    return float(np.clip(((z + zap) / np.maximum(vys, .05)).max(), 1., 1.6)) if len(z) else 1.


def make(M, h):
    k = h.get('k', 'none'); M.hat_top = M.pose(np.array([[0, M.hcy, M.top]]), True)[0][2]
    if k == 'none': return
    rng = M.rng; ez = M.ez; tilt = math.radians(h.get('tilt', -7)); hz = ez + h.get('z', .40); c = lin(h.get('c', '1a1512')); hp = None
    if k in ('papaq', 'shaggy', 'furhat', 'kalmyk'):
        H = h.get('h', 1.); fl = h.get('fl', .08); tp = h.get('taper', 0.)
        if k == 'papaq':   # karakul: cylinder, flared or tapering to a cone
            pr = [(-.03, 0), (.04, .03), (.06 + fl * .3 - tp * .2, H * .35), (.06 + fl * .6 - tp * .55, H * .7), (.05 + fl - tp * .85, H * .95), (-.02 + fl - tp, H), (-.4 - tp * .3, H + .04), (-.79, H + .05)]; top = H; nside = 5
        elif k == 'shaggy':  # big highland sheepskin
            pr = [(-.02, 0), (.05, .03), (.09 + fl, H * .3), (.11 + fl, H * .6), (.06 + fl, H * .88), (-.12, H * 1.04), (-.45, H * 1.12), (-.79, H * 1.14)]; top = H * 1.02; nside = 7
        else:   # steppe hat: fur brim, cloth crown
            Hd = h.get('h', 1.); pr = [(-.03, 0), (.13, .05), (.17, .22), (.11, .42), (.0, .45), (-.02, .5), (-.12, .5 + .4 * Hd), (-.35, .5 + .62 * Hd), (-.79, .5 + .7 * Hd)]; top = .43; nside = 4
            if k == 'kalmyk': pr = [(-.03, 0), (.12, .05), (.16, .2), (.1, .36), (.0, .4), (.02, .5), (.1, .5 + .25 * Hd), (.05, .5 + .45 * Hd), (-.4, .5 + .5 * Hd), (-.79, .5 + .52 * Hd)]
        kz = po_cherepu(M, pr, hz, tilt, h.get('sq', .25 if k == 'kalmyk' else 0)); pr = [(r, z * kz) for r, z in pr]; top *= kz if k in ('papaq', 'shaggy') else 1; M.kz = kz
        o, hp = lathe(M, 'hat', pr, hz, tilt, sq=h.get('sq', .25 if k == 'kalmyk' else 0)); _subs(o)
        o.data.materials.append(M.mat('hm', [q * .45 for q in c], .85) if k in ('papaq', 'shaggy') else clothmat(M, 'hm', lin(h.get('top', '7d1c22')), .7, 5, .3, .04, .5))
        Mn = int(h.get('n', 52000 if k != 'shaggy' else 46000)); a = rng.uniform(0, 2 * math.pi, Mn); P = np.array(pr); zmax = P[nside, 1] if k in ('papaq', 'shaggy') else top
        z = rng.uniform(0, zmax, Mn); rr = np.interp(z, P[:nside + 1, 1], P[:nside + 1, 0]); R = np.array([hp(a[i], rr[i], z[i]) for i in range(Mn)]); nn = np.stack([np.cos(a), np.sin(a), 0 * a + .05], 1); tg = np.stack([-np.sin(a), np.cos(a), 0 * a], 1)
        if k == 'papaq':   # the flat top
            mt = Mn // 4; at = rng.uniform(0, 2 * math.pi, mt); rt = np.sqrt(rng.random(mt)); rtop = P[nside, 0]
            Rt = np.array([hp(at[i], (rtop + M.hrx) * rt[i] - M.hrx - .0, P[nside, 1] + .03 * (1 - rt[i])) for i in range(mt)]); R = np.concatenate([R, Rt]); nn = np.concatenate([nn, np.stack([np.cos(at) * .3, np.sin(at) * .3, 0 * at + 1], 1)]); tg = np.concatenate([tg, np.stack([-np.sin(at), np.cos(at), 0 * at], 1)])
            a = np.concatenate([a, at]); z = np.concatenate([z, rt * 3.1])
        hmw = M.hairmat('w', c, .4, h.get('grey', 0), .38)
        if k == 'papaq':
            cell = np.stack([np.round(a * 11), np.round(z * 8)], 1); u = np.sin(cell @ np.array([91.7, 47.3])) * 43758.5; u -= np.floor(u)
            M.hairs('wool', R, nn * .7 + tg * (np.cos(u * 6.28) * .8)[:, None] + np.array([0, 0, 1.]) * (np.sin(u * 6.28) * .8)[:, None], rng.uniform(.11, .19, len(R)), 10, .004, hmw, curl=.028 * np.ones(len(R)), jit=.14, freq=1.8, tip=.6, rigid=True)
            M.hat_top += .22
        elif k == 'shaggy':
            M.hairs('wool', R, nn * .9 + np.array([0, 0, -.25]) + tg * rng.normal(0, .25, (len(R), 1)), rng.uniform(.16, .4, len(R)) * h.get('shag', 1.) * np.clip(.45 + z * 1.4, .45, 1), 9, .0038, hmw, curl=.02 * np.ones(len(R)), grav=.16, jit=.25, freq=1.2, tip=.15, rigid=True)
            M.hat_top += .2
        else:
            M.hairs('wool', R, nn * .6 + tg * .5 + np.array([0, 0, -.35]), rng.uniform(.14, .26, Mn), 7, .0034, hmw, grav=.1, jit=.2, tip=.1, rigid=True)
            if k == 'kalmyk':
                tz = pr[-1][1]; ball(M, hp(0, -M.hrx - .035, tz + .05), .09, M.mat('knob', lin('b3202a'), .5)); m = 500
                M.hairs('tassel', np.tile(hp(0, -M.hrx - .035, tz + .05), (m, 1)) + rng.normal(0, .02, (m, 3)), np.stack([rng.normal(0, .5, m), rng.normal(.3, .5, m), -np.ones(m) * .3], 1), rng.uniform(.4, .6, m), 8, .004, M.hairmat('ts', lin('b3202a'), .1, 0, .5), grav=.35, jit=.1, rigid=True)
    elif k in ('turban', 'kulah', 'kavuk', 'skull'):
        cap = {'turban': [(-.05, .0), (-.02, .3), (-.05, .6), (-.2, .9), (-.45, 1.1), (-.79, 1.18)],
               'kulah': [(-.03, 0), (0, .3), (-.04, .8), (-.14, 1.3), (-.36, 1.62), (-.79, 1.72)],
               'kavuk': [(-.03, 0), (.04, .3), (.1, .8), (.12, 1.2), (-.02, 1.55), (-.42, 1.72), (-.79, 1.76)],
               'skull': [(-.02, 0), (.0, .15), (-.03, .42), (-.2, .66), (-.5, .8), (-.79, .84)]}[k]
        Hs = h.get('h', 1.)
        cap = [(r, z * Hs) for r, z in cap]; M.kz = po_cherepu(M, cap, hz, tilt, h.get('sq', 0)); Hs *= M.kz; cap = [(r, z * M.kz) for r, z in cap]   # макушка закрыта всегда
        rib = (lambda a, j: .012 + .024 * abs(math.cos(a * 6)) ** .6 * (1, 1, 1, .8, .4, 0)[min(j, 5)] + (.035 * math.sin(a * 2 + 1.1) + .022 * math.sin(a * 5 + j * 1.7)) * (0, .1, .5, 1, 1, .2)[min(j, 5)]) if k == 'skull' and h.get('rib') else (lambda a, j: .02 * math.cos(a * 14) * (j > 0)) if k == 'kavuk' or h.get('rib') else None   # тюбетейка простёгана клиньями: подушечки наружу, шов не проваливается под кожу
        o, hp = lathe(M, 'cap', cap, hz, tilt, mod=rib, sq=h.get('sq', 0)); _subs(o); o.data.materials.append(clothmat(M, 'capm', lin(h.get('top', '6d1f1f')), *((.99, 34, .75, .035, .45) if k == 'skull' else (.75, 9, .25, .03, .4))))
        for zb in h.get('bands', ()):   # flat gold bands lying on the cap
            rb_ = float(np.interp(zb * Hs, [p[1] for p in cap], [p[0] for p in cap])); tube(M, [hp(i / 64 * 2 * math.pi, rb_ + .012, zb * Hs) for i in range(64)], .03, M.mat('bandg', lin(h.get('bandc', 'c9a24a')), .4, Metallic=.85), True)
        if k == 'skull' and h.get('rib'):   # сукно: строчка вдоль каждого шва, верх примят
            nit_ = M.mat('nitk', [min(1, q_ * 2.6 + .03) for q_ in lin(h.get('top', '6d1f1f'))], .95)
            for m_ in range(12):
                for da in (-.035, .035):
                    a_ = (m_ + .5) * math.pi / 6 + da; J = np.linspace(.9, len(cap) - 1.25, 44); pt_ = []
                    for t_ in J: j0 = int(t_); w_ = t_ - j0; r0, z0 = cap[j0]; r1, z1 = cap[min(j0 + 1, len(cap) - 1)]; pt_.append(hp(a_, r0 + (r1 - r0) * w_ + rib(a_, j0) * (1 - w_) + rib(a_, min(j0 + 1, len(cap) - 1)) * w_ + .004, z0 + (z1 - z0) * w_ + .004))
                    for q_ in range(0, 42, 3): tube(M, pt_[q_:q_ + 3], .0065, nit_)
        if k == 'skull' and h.get('band'):
            bm_ = clothmat(M, 'bandm', lin(h['band']), .95, 40, .6, .02, .2)   # край обшит тесьмой, а не железным обручем
            for zb, rr in ((.03, .03), (.075, .036), (.12, .034)): tube(M, [hp(i / 60 * 2 * math.pi, rr + .012, zb) for i in range(60)], .03, bm_, True)
        if k != 'skull' or h.get('t'):
            t = h.get('t', {'turban': 9, 'kulah': 5, 'kavuk': 6}.get(k, 4))
            wrap(M, h, hz, tilt, c, t, .08, .08 + .62 * h.get('hh', {'turban': 1., 'kulah': .6, 'kavuk': .75}.get(k, .5)), h.get('bulk', {'turban': 1., 'kulah': .7, 'kavuk': 1.5}.get(k, .6)), thick=h.get('thick', (.1, .135)), sl=h.get('sl', (.10, .2)))
    elif k == 'crown':   # Georgian royal crown: gold circlet with fleurons, velvet cap, cross
        gold = M.mat('gold', lin(h.get('gold', 'c8973a')), .28, Metallic=.95); nfl = 8
        o, hp = lathe(M, 'cap', [(-.02, 0), (.0, .3), (-.06, .62), (-.3, .86), (-.79, .92)], hz, tilt); _subs(o); o.data.materials.append(clothmat(M, 'vel', lin(h.get('top', '6a1420')), .9, 12, .2, .02, .8))
        o2, hp2 = lathe(M, 'band', [(.0, .0), (.04, .0), (.045, .2), (.04, .34), (.0, .34)], hz, tilt, mod=lambda a, j: 0); o2.data.materials.append(gold)
        for i in range(nfl):
            a = i / nfl * 2 * math.pi + math.pi / nfl - math.pi / 2; base = hp2(a, .03, .34)
            for dz, r_ in ((.06, .05), (.15, .065), (.25, .04)): ball(M, hp2(a, .03 - dz * .12, .34 + dz), r_, gold, (1, .5, 1.2))
            ball(M, hp2(a, .06, .17), .042, M.mat('gem%d' % (i % 3), lin(['7a1020', '1d4a7a', '1f6a3a'][i % 3]), .08, Coat_Weight=1.), (1, .6, 1))
        for i in range(48): ball(M, hp2(i / 48 * 2 * math.pi, .05, .02), .02, M.mat('pearl', (.85, .82, .75), .25))
        top = hp(0, -M.hrx - .035, .98); ball(M, top, .07, gold)
        tube(M, [top + np.array([0, 0, .04]), top + np.array([0, 0, .36])], .022, gold); tube(M, [top + np.array([-.1, 0, .25]), top + np.array([.1, 0, .25])], .022, gold); M.hat_top = max(M.hat_top, M.pose(np.array([top]), True)[0][2] + .4)
    elif k == 'tricorne':
        o, hp = lathe(M, 'crown', [(.0, 0), (.02, .25), (-.03, .5), (-.25, .68), (-.79, .72)], hz, tilt); _subs(o); felt = clothmat(M, 'felt', c, .9, 14, .15, .02, .6); o.data.materials.append(felt)
        n = 96; rings = 7; v = []; f = []
        for j in range(rings):
            t = j / (rings - 1)
            for i in range(n):
                a = i / n * 2 * math.pi; cor = (1 + math.cos(3 * (a + math.pi / 2))) / 2   # 1 at the three corners (one in front)
                r = .0 + t * (.42 + .42 * cor); z = .02 + (1 - cor) ** 1.2 * .62 * t ** 1.3 - .04 * t * cor; rin = -(1 - cor) * .30 * t ** 2
                v.append(hp(a, r + rin, z))
        f = [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(rings - 1) for i in range(n)]
        vp = M.pose(np.array(v), True); ob, _ = mesh('brim', vp, f); s_ = ob.modifiers.new('so', 'SOLIDIFY'); s_.thickness = .03; ob.data.materials.append(felt)
        tube(M, v[(rings - 1) * n:], .022, M.mat('lace', lin(h.get('lace', 'c9a24a')), .35, Metallic=.8), True); M.hat_top = max(M.hat_top, vp[:, 2].max() + .05)
    elif k == 'helmet':  # misyurka / kulah-khud: steel bowl, spike, mail aventail
        steel = M.mat('steel', lin(h.get('c', '8a8a86')), .32, Metallic=1.); nt = steel.node_tree; nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 5; mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .22; mr.inputs[4].default_value = .5
        nt.links.new(nz.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], nt.nodes['Principled BSDF'].inputs['Roughness'])
        o, hp = lathe(M, 'bowl', [(.02, 0), (.03, .1), (.0, .45), (-.14, .78), (-.42, 1.0), (-.72, 1.1), (-.79, 1.12)], hz, tilt); _subs(o); o.data.materials.append(steel)
        gold = M.mat('gold', lin('b88a3a'), .35, Metallic=.9); tube(M, [hp(i / 60 * 2 * math.pi, .035, .06) for i in range(60)], .04, gold, True)
        top = hp(0, -M.hrx - .035, 1.12); tube(M, [top, top + np.array([0, .02, .5])], .035, steel, radii=[1.3, .25]); M.hat_top = max(M.hat_top, M.pose(np.array([top]), True)[0][2] + .55)
        M.obod = hp
        if h.get('v4'): return   # наносник и бармица из колец: shlem.py, после платья
        if h.get('nasal', 1): tube(M, [hp(-math.pi / 2, .05, .12), hp(-math.pi / 2, .08, -.5) + np.array([0, -.25, 0])], .028, steel, radii=[1, 1.6])
        # aventail: a skirt of mail hanging from the rim, open in front
        n = 96; rings = 12; v = []; f = []; op = math.radians(h.get('open', 62))
        for j in range(rings):
            t = j / (rings - 1)
            for i in range(n + 1):
                a = -math.pi / 2 + op + (2 * math.pi - 2 * op) * i / n; v.append(hp(a, .03 + .32 * t ** 1.4 + .03 * math.sin(a * 9 + j) * t, .04 - 1.75 * t))
        f = [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(rings - 1) for i in range(n)]
        ob, _ = mesh('mail', M.pose(np.array(v), True), f); _subs(ob, 1); mm = M.mat('mailm', lin('6e6e6a'), .4, Metallic=1.); nt = mm.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 60
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 1.; bp.inputs['Distance'].default_value = .03; nt.links.new(tc.outputs['Object'], vo.inputs['Vector']); nt.links.new(vo.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal'])
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .0; mr.inputs[2].default_value = .25; mr.inputs[3].default_value = .06; mr.inputs[4].default_value = .3; nt.links.new(vo.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color']); ob.data.materials.append(mm)
    if h.get('jiqqa') and hp is not None:
        j = h['jiqqa'] if isinstance(h['jiqqa'], dict) else {}; z = j.get('z', .45)
        if k in ('papaq', 'shaggy'): out = float(np.interp(z, [p[1] for p in pr[:5]], [p[0] for p in pr[:5]])) + .15
        elif k in ('furhat', 'kalmyk'): z = max(z, .62); out = float(np.interp(z, [p[1] for p in pr], [p[0] for p in pr])) + .03
        else:
            wt = .08 + .62 * h.get('hh', {'turban': 1., 'kulah': .6, 'kavuk': .75}.get(k, .5)) + .1
            out = (.08 + .13 * h.get('bulk', {'turban': 1., 'kulah': .7, 'kavuk': 1.25}.get(k, .6)) + .13) if (z < wt and h.get('t', 1)) else float(np.interp(z, [p[1] for p in cap], [p[0] for p in cap])) + .03
        jiqqa(M, hp, z, j.get('gem', '8a1220'), j.get('plume', 'e8e2d2'), j.get('size', 1.), out)
