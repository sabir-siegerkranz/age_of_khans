# Third generation of the portrait builder: one person = one spec dict C (see people.py).
# Layers: face (morphs) -> person (age, build, hair, expression, pose) -> role (hat, dress).
import math, os
import numpy as np
import bpy
from mathutils import Vector, Matrix, Euler, Quaternion
from mathutils.bvhtree import BVHTree
from mh import *
import hats, dress

SKINS = {  # (young, middle, old) diffuse textures per family, all CC0 MakeHuman system assets
    'cau': ('young_caucasian_male/young_lightskinned_male_diffuse.png', 'middleage_caucasian_male/middleage_lightskinned_male_diffuse.png', 'old_caucasian_male/old_lightskinned_male_diffuse.png'),
    'asi': ('young_asian_male/young_lightskinned_male_diffuse3.png', 'middleage_asian_male/middleage_lightskinned_male_diffuse2.png', 'old_asian_male/old_lightskinned_male_diffuse2.png'),
    'afr': ('young_african_male/young_darkskinned_male_diffuse.png', 'middleage_african_male/middleage_darkskinned_male_diffuse.png', 'old_african_male/old_darkskinned_male_diffuse.png'),
}


class Man:
    def __init__(self, C, seed=1, fresh=True):
        """fresh=False adds the man to the current scene (court scenes); C['lod'] < 1 thins hair and mesh for small figures."""
        self.C = C; self.rng = np.random.default_rng(seed); self.seed = seed; self.lod = C.get('lod', 1.)
        if fresh: bpy.ops.wm.read_factory_settings(use_empty=True)
        self.sc = bpy.context.scene

    # ---------------------------------------------------------------- pose
    def set_pose(self, yaw=0, pitch=0, roll=0):
        R = Euler((math.radians(-pitch), math.radians(roll), math.radians(yaw)), 'YXZ').to_matrix()
        q = R.to_quaternion(); self.R = np.array(R); k = np.array(q.axis); ang = q.angle; pv = np.array([0, -.15, 6.75]); self.pivot = pv

        def f(P, rigid=False):
            P = np.asarray(P, float); sh = P.shape; P = P.reshape(-1, 3)
            w = np.ones(len(P)) if rigid else sm(6.45, 7.05, P[:, 2] - .3 * (P[:, 1] + .2))
            th = (ang * w)[:, None]; v = P - pv
            out = v * np.cos(th) + np.cross(k, v) * np.sin(th) + k * (v @ k)[:, None] * (1 - np.cos(th))
            return (out + pv).reshape(sh)
        self.pose = f
        self.unpose_pt = lambda c: pv + self.R.T @ (np.asarray(c) - pv)

    # ---------------------------------------------------------------- hair primitives
    def hairs(self, name, roots, dirs, length, npts, radius, material, curl=None, grav=.0, jit=.15, freq=3., tip=.25, follow=None, rigid=False, root_r=1.0):
        rng = self.rng; n = len(roots)
        if n == 0: return None
        if self.lod < 1 and n > 60:   # fewer, thicker hairs for small figures
            keep = rng.random(n) < self.lod; sub = lambda a: a[keep] if np.ndim(a) and len(a) == n else a
            roots, dirs, length, radius, curl = sub(roots), sub(dirs), sub(length), sub(radius), (sub(curl) if curl is not None else None); radius = radius * self.lod ** -.5; n = len(roots)
        hc = bpy.data.hair_curves.new(name); hc.add_curves([npts] * n)
        d = dirs + rng.normal(0, jit, (n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; L = (length if np.ndim(length) else np.full(n, length))[:, None]
        P = np.zeros((n, npts, 3)); P[:, 0] = roots; ph = rng.uniform(0, 6.28, n); side = np.cross(d, [0, 0, 1.]); side /= np.linalg.norm(side, axis=1)[:, None] + 1e-9; up = np.cross(side, d)
        c = d.copy()
        for i in range(1, npts):
            c = c + np.array([0, 0, -grav]); c /= np.linalg.norm(c, axis=1)[:, None]; P[:, i] = P[:, i - 1] + c * L / (npts - 1)
            if follow is not None: P[:, i] = follow(P[:, i])
        if curl is not None:
            for i in range(npts):
                a = ph + freq * 6.28 * i / (npts - 1); r = curl * (min(1, i / (npts * .35)))
                P[:, i] += side * (np.cos(a) * r)[:, None] + up * (np.sin(a) * r)[:, None]
        if rigid is not None: P = self.pose(P, rigid)
        hc.points.foreach_set('position', P.reshape(-1).astype(np.float32))
        prof = (root_r + (1 - root_r) * np.minimum(1, np.linspace(0, 1, npts) * 4)) * (1 - (1 - tip) * np.linspace(0, 1, npts) ** 1.5)
        rad = (radius if np.ndim(radius) else np.full(n, radius))[:, None] * prof[None]
        at = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); at.data.foreach_set('value', rad.reshape(-1).astype(np.float32))
        o = bpy.data.objects.new(name, hc); hc.materials.append(material); self.sc.collection.objects.link(o); return o

    def hairmat(self, name, rgb, var=.3, grey=0, rough=.32, greyc=(.62, .6, .57)):
        """Principled hair; `grey` = share of grey strands."""
        m = bpy.data.materials.new(name); m.use_nodes=True; nt = m.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
        h = nt.nodes.new('ShaderNodeBsdfHairPrincipled'); h.parametrization = 'COLOR'; h.inputs['Roughness'].default_value = rough; h.inputs['Radial Roughness'].default_value = .55
        try: h.inputs['Random Roughness'].default_value = .3
        except Exception: pass
        hi = nt.nodes.new('ShaderNodeHairInfo'); r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
        e[0].position = 0; e[0].color = (*[c * (1 - var) for c in rgb], 1); e[1].position = max(.02, 1 - grey - .001); e[1].color = (*[min(1, c * (1 + var)) for c in rgb], 1)
        if grey > 0:
            a = r.color_ramp.elements.new(min(.999, 1 - grey + .03)); a.color = (*greyc, 1); b = r.color_ramp.elements.new(1.0); b.color = (*[min(1, c * 1.25) for c in greyc], 1)
        nt.links.new(hi.outputs['Random'], r.inputs[0]); nt.links.new(r.outputs[0], h.inputs['Color']); nt.links.new(h.outputs[0], nt.nodes['Material Output'].inputs['Surface']); return m

    def mat(self, name, rgb, rough=.6, **k):
        m = bpy.data.materials.new(name); m.use_nodes=True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
        for a, v in k.items(): b.inputs[a.replace('_', ' ')].default_value = v
        return m

    def sample(self, cond, n):
        """n random points on the front of the head skin, accepted with probability cond(p, normal)."""
        rng = self.rng; T, A, BV, vn = self.T, self.TA, self.p2, self.vn; out = []; no = []; tot = 0; tries = 0
        while tot < n and tries < 60:
            tries += 1
            i = rng.choice(len(T), size=n * 3, p=A); r = rng.random((n * 3, 2)); s = r.sum(1) > 1; r[s] = 1 - r[s]; w = np.stack([1 - r.sum(1), r[:, 0], r[:, 1]], 1)
            p = (BV[T[i]] * w[:, :, None]).sum(1); q = (vn[T[i]] * w[:, :, None]).sum(1); d = cond(p, q); k = rng.random(len(p)) < d; out.append(p[k]); no.append(q[k]); tot += k.sum()
        if tot == 0: return np.zeros((0, 3)), np.zeros((0, 3))
        p = np.concatenate(out)[:n]; q = np.concatenate(no)[:n]; return p, q / (np.linalg.norm(q, axis=1)[:, None] + 1e-9)

    def front(self, x, z):
        h = self.bvh.ray_cast(Vector((x, -6, z)), Vector((0, 1, 0))); return (np.array(h[0]), np.array(h[1])) if h[0] else None

    # ---------------------------------------------------------------- build
    def build(self):
        C = self.C; rng = self.rng; sc = self.sc
        po = C.get('pose', {}); self.set_pose(po.get('yaw', 0), po.get('pitch', 0), po.get('roll', 0))
        V, UV, F, FU, G = person(C['P'])
        if C.get('kid'):   # голова ребёнка меньше взрослой: весь человек увеличен до её ширины, иначе шапка и платье не сядут
            e_ = eyes(V)[0].mean(0); hw = V[(V[:, 1] > e_[1]) & (abs(V[:, 0]) < 1.5)][:, 0].max(); V = e_ + (V - e_) * (.865 * C.get('kidk', 1.) / hw)
        V[:, 1] += 8.08 - B(eyes(V)[0])[:, 2].mean(); BV = B(V)
        if C.get('kid'):   # шея ребёнка короткая, а платье скроено по взрослому плечу: туловище опускается до этой высоты, ворот закрывает шею
            ib_ = np.array(sorted({i for k_, g in enumerate(G) if g == 'body' for i in F[k_]})); q_ = BV[ib_]; pl = q_[(abs(abs(q_[:, 0]) - 1.1) < .12) & (q_[:, 2] < 7.2)][:, 2].max(); dz_ = max(0, pl - C.get('kidz', 6.46)); print('плечо ребёнка %.2f, ниже на %.2f' % (pl, dz_), flush=True)
            BV[:, 2] -= dz_ * (1 - sm(pl - .1, 7.15, BV[:, 2] + .25 * np.maximum(0, -BV[:, 1] - .2)))
        side = BV[:, 2] > 5.2 - 1.05 * abs(BV[:, 0]); self.arm = side & (abs(BV[:, 0]) > 2.0); self.hand = side & (abs(BV[:, 0]) > 4.42)   # arm and hand vertices, taken in the rest pose
        X0 = BV[:, 0].copy()
        for s in (1, -1):  # lower the arms
            x = BV[:, 0] * s; w = sm(1.2, 2.1, x) * side; a = math.radians(C.get('arms', 50)) * w; dx = x - 1.45; dz = BV[:, 2] - 5.7
            nx = 1.45 + dx * np.cos(a) + dz * np.sin(a); nz_ = 5.7 - dx * np.sin(a) + dz * np.cos(a); m = x > 1.2; BV[m, 0] = nx[m] * s; BV[m, 2] = nz_[m]
        self.muff = None; self.nocloth = None
        if C.get('fold'):   # standing at court: the forearms turned in at the elbow so that the wrists meet before the belt; one arm may hang instead
            zt = 3.25 + C.get('foldz', 0.); tor = ~self.arm & (abs(BV[:, 0]) < .8) & (abs(BV[:, 2] - zt) < .35); yt = BV[tor][:, 1].min() - .42; W_ = {}
            for s in (1, -1):
                side_ = side & (X0 * s > 0); el = BV[side_ & (abs(X0 * s - 3.12) < .16)].mean(0); wr_ = BV[side_ & (abs(X0 * s - 4.4) < .14)].mean(0); a_ = wr_ - el; L_a = np.linalg.norm(a_)
                hang = C['fold'] == ('right' if s < 0 else 'left'); tg = np.array([s * (el[0] * s + .12), el[1] - .5, el[2] - 3.]) if hang else np.array([s * (.16 if C['fold'] == 'both' else .5), yt + (0 if C['fold'] == 'both' else .3), zt + (0 if C['fold'] == 'both' else .5)])
                u_ = Vector(a_ / L_a); v_ = Vector((tg - el) / np.linalg.norm(tg - el)); q_ = u_.rotation_difference(v_); ix = np.where(side_ & (X0 * s > 2.75))[0]; w_ = sm(2.8, 3.45, X0[ix] * s)
                for i, w in zip(ix, w_): BV[i] = el + np.array(Quaternion().slerp(q_, float(w)) @ Vector(BV[i] - el))
                W_[s] = (el, BV[side_ & (abs(X0 * s - 4.3) < .16)].mean(0), hang)
            self.muff = W_
            self.nocloth = side & np.array([not W_[1 if x_ > 0 else -1][2] for x_ in X0]) & (abs(X0) > 3.3)   # the folded forearm wears a sleeve of its own
        self.BV = BV; ib = [i for i, g in enumerate(G) if g == 'body']; bf = [F[i] for i in ib]; self.bf = bf
        hf_ = [k for k in ib if min(BV[i, 2] for i in F[k]) > 5.2 or (C.get('hands') and all(self.hand[i] for i in F[k]) and (not self.muff or self.muff[1 if X0[F[k][0]] > 0 else -1][2]))]
        ev, euv, ef, efu = eyes(V); EV = B(ev); ez = EV[:, 2].mean(); L_ = EV[:, 0] > 0
        ec = {1: (EV[L_].min(0) + EV[L_].max(0)) / 2, -1: (EV[~L_].min(0) + EV[~L_].max(0)) / 2}; ex = ec[1][0]
        for s in (1, -1): ec[s][1] = EV[:, 1].min() + (EV[L_][:, 0].max() - EV[L_][:, 0].min()) / 2
        # soften the large forms on a coarse level (cheeks, forehead, jaw), keep eyes, nose, lips and ears crisp
        body, u = mesh('body', BV, [F[i] for i in hf_], UV, [FU[i] for i in hf_], sub=1); me = fine(body); p = get_co(me); n = len(p)
        E0 = np.zeros(len(me.edges) * 2, int); me.edges.foreach_get('vertices', E0); E0 = E0.reshape(-1, 2); dg0 = np.bincount(E0.ravel(), minlength=n)[:, None]; ps = p.copy()
        for _ in range(C.get('soft_it', 5)):
            t = np.zeros_like(ps); np.add.at(t, E0[:, 0], ps[E0[:, 1]]); np.add.at(t, E0[:, 1], ps[E0[:, 0]]); ps = ps * .4 + .6 * t / np.maximum(dg0, 1)
        X = abs(p[:, 0]); Z = p[:, 2]; nz0 = ez - C.get('nosz', .46); mz0 = self._guby(BV, F, UV, FU, hf_, ez - C.get('rotz', .9)); kr = (sm(.5, .78, X), sm(-.55, -.2, p[:, 1]), 1 - sm(6.6, 6.9, Z)) if C.get('kid') else ((X > .66) * 1., p[:, 1] > -.3, Z < 6.7)   # у ребёнка граница сглаживания плавная, иначе вокруг лица шов
        keep = np.clip(np.exp(-((X - ex) / .32) ** 4 - ((Z - ez) / .2) ** 4) * 1.6 + np.exp(-(X / .32) ** 4 - ((Z - mz0) / .12) ** 2) + np.exp(-(X / .22) ** 4 - ((Z - nz0) / .2) ** 2) + kr[0] + kr[1] + kr[2], 0, 1)[:, None]
        set_co(me, p + (ps - p) * (1 - keep) * C.get('soft', .75)); s_ = body.modifiers.new('s', 'SUBSURF'); s_.levels = s_.render_levels = 2 if self.lod >= 1 else 1
        me = fine(body); n = len(me.vertices); p = get_co(me); nr = get_no(me)
        md = p[(abs(p[:, 0]) < .03) & (p[:, 2] > 6.5) & (p[:, 2] < ez + .3) & (p[:, 1] < -.6)]; nt_ = md[md[:, 1].argmin()]; nz = nt_[2]
        zz = np.linspace(nz - .12, nz - .62, 120); prof = np.array([md[np.abs(md[:, 2] - z) < .012][:, 1].min() if (np.abs(md[:, 2] - z) < .012).any() else np.nan for z in zz])
        ok = ~np.isnan(prof); zz, prof = zz[ok], prof[ok]; fit = np.polyval(np.polyfit(zz, prof, 2), zz); mz = zz[np.argmax((prof - fit) * ((zz < nz - .2) & (zz > nz - .45)))]
        if C.get('bezrta'):   # линия губ точно: шов между кожей и полостью рта (по профилю она у спокойных губ находилась не там, и усы пропадали)
            isl = [k for k in hf_ if (lambda u: u[0] > .74 and u[1] < .15)(np.mean([UV[i] for i in FU[k]], 0))]; si = set(isl); iv = {v for k in isl for v in F[k]} & {v for k in hf_ if k not in si for v in F[k]}
            sh_ = np.array([BV[v] for v in iv if abs(BV[v, 0]) < .1]); mz_ = float(sh_[:, 2].mean()) if len(sh_) else mz; print('губы: %.3f вместо %.3f, нос %.3f' % (mz_, mz, nz), flush=True); mz = mz_
        chin = md[md[:, 1] < md[md[:, 2] < mz - .2][:, 1].min() + .25][:, 2].min() if (md[:, 2] < mz - .2).any() else nz - .7
        chin = float(np.clip(chin, mz - .62, mz - .3))
        self.ez, self.ex, self.nz, self.mz, self.chin, self.nt = ez, ex, nz, mz, chin, nt_; self.glaz = ec[1]
        age = C.get('age', .5); X = abs(p[:, 0]); Z = p[:, 2]; fr = (p[:, 1] < -.7); d = np.zeros(n)

        # ---- wrinkles: soft folds in the relief, deeper with age
        def line(pts, w, dep, side=0):
            pts = np.array(pts); best = np.full(n, 9.); xx = X if side == 0 else p[:, 0] * side
            for a, b in zip(pts[:-1], pts[1:]):
                ab = b - a; t = np.clip(((xx - a[0]) * ab[0] + (Z - a[1]) * ab[1]) / (ab @ ab), 0, 1); best = np.minimum(best, np.hypot(xx - a[0] - t * ab[0], Z - a[1] - t * ab[1]))
            return -dep * .8 * np.exp(-(best / (w * 1.9)) ** 2)
        wr = C.get('wr', 1.) * age ** 1.3
        d += line([(.14, nz + .03), (.24, nz - .05), (.31, nz - .2), (.335, mz - .02)], .024, .026 * (wr * .8 + .12 * C.get('naso', 1)))
        for k, (a, b) in enumerate([(.06, .13), (0., .15), (-.06, .12), (-.12, .1)]): d += line([(ex + .2, ez + a * .6), (ex + .2 + b, ez + a * 1.5)], .013, .0055 * wr)
        d += line([(ex - .15, ez - .12), (ex, ez - .17), (ex + .14, ez - .13)], .018, .016 * wr); d += line([(ex - .13, ez - .19), (ex + .02, ez - .25)], .016, .011 * wr)
        for k in range(3): d += line([(0, ez + .42 + k * .1), (.25, ez + .45 + k * .1), (.5, ez + .40 + k * .1)], .016, .012 * wr * C.get('brow_lines', 1))
        d += line([(.05, ez + .12), (.065, ez + .27)], .014, .016 * wr * C.get('frown', 1))
        d += line([(.36, mz - .05), (.4, mz - .2), (.36, mz - .34)], .02, .012 * wr)
        if C.get('scar'):
            s_ = C['scar']; sd = s_.get('side', 1); a_, b_ = s_.get('a', (.3, ez + .32)), s_.get('b', (.42, nz - .05))
            d += line([a_, b_], .012, .02, sd) - .5 * line([a_, b_], .03, .012, sd)
        E_ = np.zeros(len(me.edges) * 2, int); me.edges.foreach_get('vertices', E_); E_ = E_.reshape(-1, 2); dg_ = np.bincount(E_.ravel(), minlength=n)[:, None]; self.E_ = E_

        def blur(a, k):
            for _ in range(k):
                t = np.zeros_like(a); np.add.at(t, E_[:, 0], a[E_[:, 1]]); np.add.at(t, E_[:, 1], a[E_[:, 0]]); a = a * .4 + .6 * t / np.maximum(dg_, 1)
            return a
        d = blur(np.where(fr, d, 0)[:, None], 7)[:, 0] * 1.25
        # slight asymmetry of the soft tissue
        asy = C.get('asym', 1.) * .012; p = p + nr * (asy * vnoise(p, 1.6, self.seed) * sm(-.45, -1., p[:, 1]) * (1 - np.exp(-(X / .40) ** 4 - ((Z - mz) / .17) ** 4)))[:, None]   # без ступеньки у края лица и мимо губ: иначе шов по щеке и щель во рту
        p2 = p + nr * d[:, None]; self.p2 = p2

        # ---- skin: photo texture tinted to the person's tone, zones of red/dark on top
        fam = C.get('fam', 'cau'); tex = [bpy.data.images.load(SYS + 'skins/' + t) for t in SKINS[fam]]
        ta = C.get('texage', age); i0 = 0 if ta < .5 else 1; mixf = float(np.clip(ta * 2 - i0, 0, 1))
        gg = lambda x, z, rx, rz: np.exp(-((X - x) / rx) ** 2 - ((Z - z) / rz) ** 2) * fr
        fl = C.get('flush', 1.); tone = np.ones((n, 3))
        rd = .55 * gg(.42, nz + .08, .26, .2) + .5 * gg(0, nz + .02, .13, .12) + .3 * (X > .7) * sm(nz - .2, nz + .1, Z) * (Z < ez + .35)
        tone *= 1 + np.clip(rd * fl, 0, 1)[:, None] * (np.array([1.04, .87, .85]) - 1)
        dk = .55 * gg(ex, ez - .13, .2, .07) * (.5 + age) + .28 * gg(ex, ez + .1, .22, .06) + .25 * gg(0, ez + .03, .06, .1) + np.clip(-d * 13, 0, .3)
        tone *= 1 + np.clip(dk, 0, 1)[:, None] * (np.array([.72, .62, .64]) - 1)
        if C.get('nosok'): tone *= 1 + np.clip(C['nosok'] * (gg(.32, mz + .25, .15, .16) + .5 * gg(.36, mz + .10, .15, .14)), 0, 1)[:, None] * (np.array([.70, .92, .94]) - 1)   # без красного клина между усом и бородой
        zone = sm(ez + .1, ez + .5, Z)[:, None] * np.array([.03, .03, -.01]) + sm(nz - .1, nz - .5, Z)[:, None] * np.array([-.03, -.01, .0]); tone *= 1 + zone * fr[:, None]
        lipz = np.clip(np.exp(-(X / .27) ** 4 - ((Z - (mz - .005)) / .08) ** 4), 0, 1) * fr; lc = np.array(C.get('lip', (.92, .74, .74))); tone *= 1 + lipz[:, None] * (lc - 1)
        tone *= (1 + .04 * vnoise(p, 2.3, 5) + .03 * vnoise(p, 9., 6))[:, None]
        if C.get('scar'): tone *= 1 + np.clip(-line([a_, b_], .012, .02, sd) * 60, 0, 1)[:, None] * (np.array([1.1, .78, .78]) - 1)
        self.tone_n = n; self._tone = tone; self._fr = fr; self._X = X; self._Z = Z; self.me = me

        # ---- geometry helpers for hair
        nl = len(me.loops); lv = np.zeros(nl, int); me.loops.foreach_get('vertex_index', lv); Q = lv.reshape(-1, 4)
        T = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]); a, b, c = p2[T[:, 0]], p2[T[:, 1]], p2[T[:, 2]]; cen = (a + b + c) / 3; N = np.cross(b - a, c - a); A = np.linalg.norm(N, axis=1)
        vn = np.zeros_like(p2)
        for k in range(3): np.add.at(vn, T[:, k], N)
        vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-12; self.vn = vn
        ok = (cen[:, 2] > 6.3) & (abs(cen[:, 0]) < 1.2); self.T = T[ok]; A = A[ok]; self.TA = A / A.sum()
        self.bvh = BVHTree.FromPolygons([tuple(q) for q in p2], [tuple(q) for q in Q])
        # head ellipse at the hat line
        band = p2[(p2[:, 2] > ez + .5) & (p2[:, 2] < ez + .85)]; self.hrx = abs(band[:, 0]).max(); self.hcy = (band[:, 1].min() + band[:, 1].max()) / 2; self.hry = (band[:, 1].max() - band[:, 1].min()) / 2
        self.top = p2[:, 2].max()

        # ---- eyes
        cam = self.camera_pos(); look = self.unpose_pt(cam) + np.array(C.get('gaze', (0, 0, 0)))
        for s in (1, -1):
            k = L_ if s == 1 else ~L_; dv = look - ec[s]; yaw = math.atan2(dv[0], -dv[1]) * .9; pit = math.atan2(dv[2], math.hypot(dv[0], dv[1])) * .8; q = EV[k] - ec[s]
            cy_, sy_ = math.cos(yaw), math.sin(yaw); q = np.stack([q[:, 0] * cy_ - q[:, 1] * sy_, q[:, 0] * sy_ + q[:, 1] * cy_, q[:, 2]], 1)
            cp, sp = math.cos(pit), math.sin(pit); q = np.stack([q[:, 0], q[:, 1] * cp + q[:, 2] * sp, -q[:, 1] * sp + q[:, 2] * cp], 1); EV[k] = q + ec[s]
        eo, _ = mesh('eyes', self.pose(EV, True), ef, euv, efu, sub=1); em = self.mat('eye', (1, 1, 1), .06); et = em.node_tree
        im = et.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(SYS + 'eyes/materials/' + C.get('eye', 'brown') + '_eye.png'); hs = et.nodes.new('ShaderNodeHueSaturation')
        hs.inputs['Hue'].default_value, hs.inputs['Saturation'].default_value, hs.inputs['Value'].default_value = C.get('eyehsv', (.5, .85, .62))
        bs = et.nodes['Principled BSDF']; et.links.new(im.outputs[0], hs.inputs['Color']); et.links.new(hs.outputs[0], bs.inputs['Base Color']); et.links.new(im.outputs[1], bs.inputs['Alpha'])
        bs.inputs['Coat Weight'].default_value = .8; bs.inputs['Coat Roughness'].default_value = .02; bs.inputs['Subsurface Weight'].default_value = .0; eo.data.materials.append(em)
        li = [i for i, g_ in enumerate(G) if 'eyelashes' in g_]; lm_ = self.mat('lash', (.012, .008, .006), .6); lo, _ = mesh('lash', self.pose(BV), [F[i] for i in li]); lo.data.materials.append(lm_)
        lt = lm_.node_tree; al = lt.nodes.new('ShaderNodeValue'); al.outputs[0].default_value = .42; lt.links.new(al.outputs[0], lt.nodes['Principled BSDF'].inputs['Alpha'])

        self.do_hair()
        hats.make(self, C.get('hat', {'k': 'none'}))
        dress.make(self, C.get('dress', {}))
        self.finish_skin()
        return self

    # ---------------------------------------------------------------- hair
    def _guby(self, BV, F, UV, FU, hf_, mz):   # высота линии губ: шов между кожей и полостью рта
        isl = {k for k in hf_ if (lambda u: u[0] > .74 and u[1] < .15)(np.mean([UV[i] for i in FU[k]], 0))}; iv = {v for k in isl for v in F[k]} & {v for k in hf_ if k not in isl for v in F[k]}
        z = [BV[v][2] for v in iv if abs(BV[v][0]) < .1]; return float(np.mean(z)) if z else mz

    def moustache(self, H, hm):
        """Усы: каждый волос растёт к своему кончику, поэтому прядь сужается сама. tip = (вбок, вверх от линии рта), mo = сила уса"""
        rng = self.rng; nz, mz = self.nz, self.mz; nz = max(nz, mz + H.get('guba', 0)); mw = H.get('mow', .3); tx, tz = H.get('tip', (.46, -.06)); thick = H.get('mothick', 1.); bor = H.get('len', 0) > .15 and H.get('kind', 'full') == 'full'
        # guba: наименьшая высота верхней губы; у крючковатого носа кончик низко, и без неё полоса усов пустая
        if bor: tx, tz = max(.36, min(tx, .46)), min(tz, -.24)   # при бороде концы усов уходят в неё

        def st_(q, _):
            x = abs(q[:, 0]); z = q[:, 2]; hi = nz - .085 - .10 * (x / mw) ** 1.5; lo = mz + .075 - .05 * sm(.12, mw, x)
            return sm(hi + .015, hi - .03, z) * sm(lo - .012, lo + .02, z) * (x < mw) * sm(.0, .03, x) * (q[:, 1] < -1.) * (1 - .55 * sm(mw * .45, mw, x))
        V_ = self.C.get('volos'); pt, no = self.sample(st_, int((7600 if V_ and bor else 3600 if V_ else 7000) * thick)); s = np.sign(pt[:, 0]); ax = abs(pt[:, 0]); n = len(pt); T = np.zeros_like(pt)
        h = self.front(tx, mz + tz) or self.front(tx * .8, mz + tz); y = h[0][1] - .05 if h else -1.2
        reach = np.clip(ax / mw, 0, 1) ** .8                      # волос у носа ложится на губу, крайний уходит в кончик
        T[:, 0] = s * (ax + (tx - ax) * (.25 + .75 * reach)); T[:, 1] = pt[:, 1] * (1 - reach) + y * reach - .05; T[:, 2] = (mz + .035) * (1 - reach) + (mz + tz) * reach
        if V_:   # волосом, а не пластиной: пряди расходятся веером, концы разной длины, между прядями просвет
            kl = np.floor((pt[:, 2] - mz) * 42) + np.floor(ax * 26) * 17; hh = np.sin(kl * 12.9898) * 43758.5; hh -= np.floor(hh); h2 = np.sin(kl * 78.233) * 24634.6; h2 -= np.floor(h2)
            T[:, 2] += (hh - .5) * (.05 + .05 * reach) + ((pt[:, 2] - mz - .11) * .55) * reach; T[:, 0] += s * (h2 - .6) * .11 * reach; T += rng.normal(0, .030 if bor else .012, T.shape) * [1, .5, 1]
        d = T - pt; L = np.linalg.norm(d, axis=1); d /= L[:, None]; bow = H.get('bow', .5); dr = d + no * .28 + np.stack([0 * s, 0 * s, bow * .5 * (tz > 0) * -1. + .12 + 0 * s], 1); L *= rng.uniform(.35 if V_ else .55, 1.04, n)
        npts = 12; hc = bpy.data.hair_curves.new('mo'); hc.add_curves([npts] * n); t = np.linspace(0, 1, npts)[None, :, None]; dr /= np.linalg.norm(dr, axis=1)[:, None]
        E = pt + (T - pt) * (L / np.maximum(np.linalg.norm(T - pt, axis=1), 1e-6))[:, None] + rng.normal(0, .009, (n, 3)); M_ = pt + dr * (L * .5)[:, None] + rng.normal(0, .012, (n, 3))
        P = (1 - t) ** 2 * (pt - no * .004)[:, None] + 2 * t * (1 - t) * M_[:, None] + t ** 2 * E[:, None]
        if V_: fl_ = mz + .050 + rng.normal(0, .022, (n, 1)) - .5 * np.maximum(0, abs(P[..., 0]) - (.19 if bor else mw * .6)) * (2.6 if bor else 1); k_ = P[..., 2] < fl_; P[..., 2] = np.where(k_, fl_ + (P[..., 2] - fl_) * .35, P[..., 2])   # край рваный, волос разной длины
        if V_: f1, f2 = rng.uniform(0, 6.28, (2, n, 1)); am = H.get('curl', .02) * (1. if bor else .5) * t[..., 0]; P[..., 0] += am * np.sin(t[..., 0] * 9 + f1); P[..., 2] += am * .6 * np.sin(t[..., 0] * 8 + f2)   # та же волна, что у бороды
        P = self.pose(P, True)
        hc.points.foreach_set('position', P.reshape(-1).astype(np.float32)); rad = (.0018 if V_ and bor else .0024 if V_ else .0016) * (1 - .85 * t[0, :, 0] ** 1.6)[None] * rng.uniform(.7, 1.15, n)[:, None]
        at = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); at.data.foreach_set('value', rad.reshape(-1).astype(np.float32)); o = bpy.data.objects.new('mo', hc); hc.materials.append(hm); self.sc.collection.objects.link(o)

    def do_hair(self):
        C = self.C; E_ = self.E_; dg_ = np.bincount(E_.ravel(), minlength=len(self.p2))

        def blurf(a, k=10):
            for _ in range(k): t = np.bincount(E_[:, 0], a[E_[:, 1]], len(a)) + np.bincount(E_[:, 1], a[E_[:, 0]], len(a)); a = a * .4 + .6 * t / np.maximum(dg_, 1)
            return a
        H = C['hair']; rng = self.rng; ez, ex, nz, mz, chin = self.ez, self.ex, self.nz, self.mz, self.chin; p2 = self.p2
        hc = lin(H['c']); grey = H.get('grey', 0); hm = self.hairmat('beard', hc, H.get('var', .35), grey); self.hm = hm
        mxw = .27; dens = H.get('dens', 1.); ck = H.get('cheek', 0.); shadow = np.zeros(len(p2)); X, Z, fr = self._X, self._Z, self._fr
        edge_x = [0, mxw, .42, .6, .74]; edge_z = [mz - .12, mz - .0, mz + .13 + ck, ez - .38 + ck * .5, ez + .0]
        if H.get('len', 0) > 0 or H.get('side', 0) > 0:
            kind = H.get('kind', 'full'); nwob = lambda x, z: .035 * np.sin(x * 23 + self.seed) + .025 * np.sin(x * 51 + 1.3 * self.seed + z * 9)

            def reg(q):
                x = abs(q[:, 0]); z = q[:, 2]; y = q[:, 1]; ln = np.interp(x, edge_x, edge_z) + nwob(q[:, 0], z)
                w = (sm(ln + .07, ln - .42, z) ** 1.9 if C.get('v4') else sm(ln + .1, ln - .3, z) ** 1.6) * (y < -.3) * sm(chin - .42, chin - .12, z + (-.9 - y) * -.12)
                w = w * (1 - np.exp(-((x / .25) ** 4 + ((z - mz + .005) / .068) ** 4))) * (x < .82) * (z < ez + .12)
                if H.get('thin'): w = w * (1 - H['thin'] * sm(.40, .56, x) * sm(chin - .10, mz - .02, z))   # щёки: редкий волос, между ним кожа
                if kind == 'chin': w = w * np.exp(-(x / H.get('chinw', .34)) ** 4) * (z < mz + .02)
                if kind == 'strap': w = w * np.clip(1 - np.exp(-(x / .3) ** 2) * (z > chin - .02), 0, 1)
                return w, ln
            N0 = int(C.get('nbeard', 95000 if C.get('v4') else 46000) * dens * (1 if kind != 'chin' else .45))
            pt, no = self.sample(lambda q, _: reg(q)[0], N0); x = pt[:, 0]; _, ln = reg(pt); ed = ln - pt[:, 2]
            ch = np.exp(-((x / .36) ** 2)) * sm(mz + .1, chin, pt[:, 2])
            Ln = (H['side'] + (H['len'] - H['side']) * ch) * rng.uniform(.45, 1.1, len(x)) * np.clip(.15 + ed / .36, .15, 1)
            dr = no * .35 + np.array([0, -.08, -1.]); dr[:, 0] += -x * .3 * ch * (1 - H.get('fork', 0) * 2.2)
            cl = np.stack([np.round(x * 14), np.round(pt[:, 2] * 9)], 1); h = np.sin(cl @ np.array([12.9, 78.2])) * 43758.5; h -= np.floor(h); dr[:, 0] += (h - .5) * (.45 if kind != 'chin' else .12)
            rad = (.0017 if C.get('v4') else .0025) * np.clip(.35 + ed / .3, .35, 1)
            self.hairs('beard', pt - no * .004, dr, Ln, 10, rad, hm, curl=H.get('curl', .02) * np.ones(len(x)), grav=.12, jit=.14, freq=1.4, tip=.1)
            if C.get('v4'):   # редкие короткие волоски за краем бороды: граница не прочерчена
                pf, nf = self.sample(lambda q, _: np.exp(-((q[:, 2] - reg(q)[1] - .01) / .09) ** 2) * (q[:, 1] < -.3) * (abs(q[:, 0]) < .8) * (abs(q[:, 0]) > .2) * (q[:, 2] < ez - .02) * (kind != 'chin'), int(7000 * dens))
                self.hairs('fuzz', pf - nf * .003, nf * .3 + np.array([0, -.05, -1.]), rng.uniform(.03, .08, len(pf)), 5, .0012, hm, grav=.1, jit=.3, tip=.1)
                shadow += np.clip(blurf(reg(p2)[0]) * .5, 0, .42) * min(1, dens + .3)
            else: shadow += np.clip(reg(p2)[0] * .75, 0, .75) * min(1, dens + .3)
        else:
            st = H.get('stubble', .35)
            if st and C.get('volos'):   # щетина волосками: без неё подбородок кукольный; в ухе её нет
                pf, nf = self.sample(lambda q, _: sm(np.interp(abs(q[:, 0]), edge_x, edge_z) + .06, np.interp(abs(q[:, 0]), edge_x, edge_z) - .12, q[:, 2]) * (q[:, 1] < .1) * (q[:, 2] > chin - .30) * (1 - np.exp(-((q[:, 0] / .25) ** 4 + ((q[:, 2] - mz) / .08) ** 4))) * (1 - sm(-.68, -.60, q[:, 1]) * sm(nz - .24, nz - .14, q[:, 2])), int(15000 * st))
                self.hairs('shet', pf - nf * .004, nf * .6 + np.array([0, -.05, -.8]), rng.uniform(.016, .034, len(pf)), 4, .0013, hm, grav=.05, jit=.3, tip=.3)
            if st:
                x = X; ln = np.interp(x, edge_x, edge_z); shadow += st * sm(ln + .1, ln - .15, Z) * fr * (Z > chin - .35) * (1 - np.exp(-((x / .25) ** 4 + ((Z - mz) / .08) ** 4)))
        if H.get('pushok'):   # первый пушок: редкий тонкий волос над губой, сквозь него видна кожа
            mw = H.get('mow', .24); pf, nf = self.sample(lambda q, _: sm(nz - .07, nz - .12, q[:, 2]) * sm(mz + .035, mz + .07, q[:, 2]) * (abs(q[:, 0]) < mw) * (abs(q[:, 0]) > .03) * (q[:, 1] < -1.) * (.45 + .55 * sm(.05, .17, abs(q[:, 0]))), int(900 * H['pushok']))
            self.hairs('pushok', pf - nf * .003, nf * .25 + np.stack([np.sign(pf[:, 0]) * .75, 0 * pf[:, 0], -.6 + 0 * pf[:, 0]], 1), rng.uniform(.03, .065, len(pf)), 5, .0011, hm, grav=.1, jit=.2, tip=.1)
            shadow += .10 * H['pushok'] * np.exp(-(X / mw) ** 4) * sm(nz - .07, nz - .13, Z) * (Z > mz + .03) * fr
        if H.get('mo', 0) and C.get('v4'): self.moustache(H, hm); shadow += .3 * np.exp(-(X / (H.get('mow', .3))) ** 4) * sm(nz - .06, nz - .15, Z) * (Z > mz + .03) * fr
        elif H.get('mo', 0):
            mw = H.get('mow', .3); thick = H.get('mothick', 1.)

            def st_(q, _):
                x = abs(q[:, 0]); z = q[:, 2]; lo = mz + .085 - .09 * sm(.2, .34, x)
                return sm(nz - .08, nz - .15, z) * sm(lo - .01, lo + .03, z) * (x < mw) * (x > .006) * (q[:, 1] < -1.) * (1 - .6 * sm(mw * .5, mw, x))
            pt, no = self.sample(st_, int(3200 * min(1.2, dens + .3) * thick)); s = np.sign(pt[:, 0]); up = H.get('moup', 0); ax = abs(pt[:, 0])
            dr = no * .25 + np.stack([s * (1.0 + ax * 2.5) * (1 - .35 * up), 0 * s - .05 + .1 * up, -.38 + up * .35 - ax * .5 + 0 * s], 1)
            Ln = (.07 + (min(H['mo'], .4) - .07) * sm(.02, mw * .8, ax)) * rng.uniform(.5, 1.1, len(s))
            self.hairs('st', pt - no * .004, dr, Ln, 10, .0019 * (1 - .3 * sm(.15, mw, ax)), hm, curl=.005 * np.ones(len(s)), grav=.14 - up * .42, jit=.1, freq=1, tip=.06)
            shadow += .5 * np.exp(-(X / (mw * 1.05)) ** 6) * sm(nz - .08, nz - .15, Z) * (Z > mz + .03) * fr
        self._tone *= 1 + np.clip(shadow, 0, .8)[:, None] * (np.array(hc) * .35 + np.array([.42, .42, .45]) - 1) * (1 - grey * .5)
        # brows
        bw = C.get('brow', {}); b0, b1, b2 = bw.get('z', .16), bw.get('arch', .06), bw.get('tilt', .02); R = []; Dv = []; Ln = []; th = bw.get('thick', 1.); x0 = bw.get('x0', .1)
        for _ in range(int(bw.get('n', 820) * th)):
            t = rng.beta(1.45, 1.5); s = rng.choice([-1, 1]); xx = x0 + t * (bw.get('x1', .6) - x0) + rng.normal(0, .016) + (.01 if s > 0 else 0); z = ez + b0 + b1 * math.sin(min(1, t ** bw.get('pik', 1.) * 1.15) * bw.get('spad', 2.3)) - b2 * (1 - t) + bw.get('lift', .03) * t + rng.normal(0, .02 * th ** .5 * (.55 + .65 * sm(0, .28, t)) * (1.2 - t * .8)) + (bw.get('asym', .0) if s > 0 else 0)
            r = self.front(s * xx, z)
            if r is None: continue
            R.append(r[0] - r[1] * .003); Dv.append(r[1] * .22 + np.array([s * (.45 + t * .75), 0, .75 * (1 - t) ** 1.5 - .35 * t])); Ln.append(rng.uniform(.06, .11) * (1.1 - t * .4) * (1 - .55 * sm(.7, 1., t)) * bw.get('len', 1.))
        bm = self.hairmat('bm', lin(H.get('b', H['c'])), .3, grey * H.get('browgrey', .5))
        self.hairs('brow', np.array(R), np.array(Dv), np.array(Ln), 7, .0019, bm, grav=.05, jit=.13, tip=.1)
        x1_ = bw.get('x1', .6); bx = np.clip((X - x0) / (x1_ - x0), 0, 1); bz = ez + b0 + b1 * np.sin(np.clip(bx ** bw.get('pik', 1.) * 1.15, 0, 1) * bw.get('spad', 2.3)) - b2 * (1 - bx) + bw.get('lift', .03) * bx
        self._tone *= 1 + (.3 * th * np.exp(-((Z - bz) / .035) ** 2) * (X > x0 - .01) * sm(x1_ + .01, x1_ - .12, X) * fr)[:, None] * (np.array([.55, .5, .5]) - 1)
        # hair of the head: temples under a hat, or a full head of hair
        hs = H.get('head', 'temples'); cy = self.hcy; top = self.top

        def scalp(q, _):
            y = q[:, 1]; z = q[:, 2]; x = abs(q[:, 0]); el = (z - (ez + .2)) / np.sqrt((x * 1.1) ** 2 + (y - cy) ** 2 + (z - (ez + .2)) ** 2 + 1e-9)
            az = np.arctan2(x, -(y - cy))  # 0 at the front, pi at the back
            hl = np.interp(az, [0, .5, 1.0, 1.35, 1.75, 2.4, 3.15], [.62 + H.get('recede', 0), .6 + H.get('recede', 0) * 1.3, .42, .1, -.2, -.55, -.62])
            hl = hl + H.get('hedge', 0) * (.05 * np.sin(x * np.sign(q[:, 0]) * 19 + self.seed) + .035 * np.sin(q[:, 0] * 47 + 1.7 * self.seed)); w = sm(hl - .04 - .08 * H.get('hedge', 0), hl + .1 + .06 * H.get('hedge', 0), el); ear = np.exp(-(((y + .42) / .2) ** 4 + ((z - (nz + .24)) / .36) ** 4)); return w * (1 - ear)
        if C.get('v4') and hs == 'temples' and H.get('temple', 1):   # виски: волосы от шапки до уха и дальше в бороду
            tv = H.get('tonvis', 0)   # тонкий висок: короче, реже, край сходит на нет

            def temple(q, _):
                x = abs(q[:, 0]); y = q[:, 1]; z = q[:, 2]; fe = -.86 + .12 * tv + .1 * np.sin(z * 9 + self.seed); ear = np.exp(-(((y + .42) / .17) ** 4 + ((z - (nz + .24)) / .34) ** 4))
                return (x > .5) * sm(fe - .03, fe + .1 + .1 * tv, y) * sm(nz + .02 + .26 * tv, nz + .2 + .40 * tv, z) * (z < ez + .85) * (1 - ear) * np.where(z < nz + .58, sm(-.5, -.6, y), 1)
            pt, no = self.sample(temple, int((9000 if C.get('volos') else 26000) * (1 - .6 * tv))); self.hairs('temple', pt - no * .003, no * .12 + np.array([0, .42, -.9]), rng.uniform(.07, .2, len(pt)) * (1 - .45 * tv), 7, .0024 if C.get('volos') else .0019, hm if not H.get('hc') else self.hairmat('tm', lin(H['hc']), .3, grey), curl=.006 * np.ones(len(pt)), grav=.08, jit=.1, tip=.15)
            self._tone *= 1 + (.55 * (1 - .5 * tv) * blurf(temple(p2, None).astype(float), 6))[:, None] * (np.array(hc) * .4 + .32 - 1) * (1 - grey * .4)
        if H.get('wig'): hats.wig(self, lin(H.get('hc', H['c']))); hs = 'none'
        if hs != 'none':
            Ls = {'temples': (.1, .28), 'short': (.12, .3), 'mid': (.6, 1.0), 'long': (1.3, 1.9)}[hs]; nh = {'temples': 16000, 'short': 30000, 'mid': 34000, 'long': 34000}[hs]
            pt, no = self.sample(scalp, int(nh * H.get('hdens', 1)))
            hfreq = H.get('hfreq', 2)
            if hs == 'temples': k = pt[:, 2] < ez + .75; pt, no = pt[k], no[k]
            back = np.array([0, .55, -.75]); side = np.stack([np.sign(pt[:, 0]) * .25, 0 * pt[:, 0], 0 * pt[:, 0]], 1)
            cen = np.array([0, cy, ez + .2]); rr = np.array([self.hrx + .09, self.hry + .1, top - ez - .2 + .08])

            def keep_out(P):
                v = (P - cen) / rr; r = np.linalg.norm(v, axis=1); k = (r < 1) & (P[:, 2] > nz - .5); P = P.copy(); P[k] = cen + v[k] / r[k][:, None] * rr
                # neck and shoulders
                rn = np.hypot(P[:, 0], P[:, 1] - .1); k2 = (P[:, 2] < nz - .2) & (rn < .7); P[k2, 0] *= (.7 / np.maximum(rn[k2], 1e-3)); P[k2, 1] = .1 + (P[k2, 1] - .1) * (.7 / np.maximum(rn[k2], 1e-3))
                return P
            if H.get('hlen'): Ls = H['hlen']
            hmat = hm if not H.get('hc') else self.hairmat('head', lin(H['hc']), .3, H.get('hgrey', grey))
            flow = no * .15 + np.array([0, .75, .28]) + side * 2.4
            self.hairs('scalp', pt, (no * .04 + back) if hs == 'temples' else (no * .42 + np.array([.30, -.42, -.30]) + side * .5) if H.get('chelka') else (no * .7 + np.array([0, .3, -.35]) + side) if hs == 'short' else flow, rng.uniform(Ls[0], Ls[1], len(pt)) * (1 if hs in ('temples', 'short') or H.get('wig') else rng.beta(3, 1.4, len(pt)) * 1.15), 7 if hs in ('temples', 'short') else 14, .003, hmat,
                       curl=H.get('hcurl', .01) * np.ones(len(pt)), grav=.1 if hs in ('temples', 'short') else .3, jit=.06 if hs == 'temples' else .1, tip=.2, follow=keep_out if hs in ('mid', 'long') else None, freq=hfreq)

    # ---------------------------------------------------------------- skin shader
    def finish_skin(self):
        C = self.C; me = self.me; n = self.tone_n; age = C.get('age', .5)
        set_co(me, self.pose(self.p2))
        col = me.color_attributes.new('tone', 'FLOAT_COLOR', 'POINT'); col.data.foreach_set('color', np.concatenate([np.clip(self._tone * .5, 0, 1), self.visok()[:, None]], 1).reshape(-1).astype(np.float32))
        fam = C.get('fam', 'cau'); ta = C.get('texage', age); i0 = 0 if ta < .5 else 1; mixf = float(np.clip(ta * 2 - i0, 0, 1))
        sk = bpy.data.materials.new('skin'); sk.use_nodes=True; nt = sk.node_tree; b = nt.nodes['Principled BSDF']; N = nt.nodes.new; Lk = nt.links.new
        t0 = N('ShaderNodeTexImage'); t0.image = bpy.data.images[os.path.basename(SKINS[fam][i0])]; t1 = N('ShaderNodeTexImage'); t1.image = bpy.data.images[os.path.basename(SKINS[fam][i0 + 1])]
        mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[0].default_value = mixf; Lk(t0.outputs[0], mx.inputs[6]); Lk(t1.outputs[0], mx.inputs[7])
        if C.get('rovno'):   # в фотографии кожи складка у носа красная и читается раной: красное сверх обычного приглушаем, губы красит self._tone
            for im in {t0.image, t1.image}:
                self._texmean(im); px = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(px); q = px.reshape(-1, im.channels); r = q[:, 0] / np.maximum(q[:, 1], .02); m_ = np.median(r[q[:, 1] > .15]); k = r > m_
                q[k, 0] = q[k, 1] * (m_ + (r[k] - m_) * (1 - C['rovno'])); im.pixels.foreach_set(px); im.update()
        # tint: multiply by target/mean, then by the painted zones (stored at half value)
        base = np.array(lin(C['skin'])); tm = self._texmean(t0.image) * (1 - mixf) + self._texmean(t1.image) * mixf; gain = base / tm
        g = N('ShaderNodeVectorMath'); g.operation = 'MULTIPLY'; g.inputs[1].default_value = tuple(gain); Lk(mx.outputs[2], g.inputs[0]); bez = not (C.get('hair') or {}).get('len') and C.get('volos')
        a = N('ShaderNodeVertexColor'); a.layer_name = 'tone'; vm = None
        if bez: vm = N('ShaderNodeMix'); vm.data_type = 'RGBA'; vm.inputs[6].default_value = (*map(float, tm), 1); Lk(a.outputs[1], vm.inputs[0]); Lk(mx.outputs[2], vm.inputs[7]); Lk(vm.outputs[2], g.inputs[0])   # на виске фотография кожи растянута в полосы: там её ровный тон
        g2 = N('ShaderNodeVectorMath'); g2.operation = 'MULTIPLY'; Lk(g.outputs[0], g2.inputs[0]); Lk(a.outputs[0], g2.inputs[1])
        g3 = N('ShaderNodeVectorMath'); g3.operation = 'SCALE'; g3.inputs['Scale'].default_value = 2.0; Lk(g2.outputs[0], g3.inputs[0])
        hs = N('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = C.get('skinsat', .78); Lk(g3.outputs[0], hs.inputs['Color']); nk = N('ShaderNodeTexNoise'); nk.inputs['Scale'].default_value = 7; nk.inputs['Detail'].default_value = 9; nk.inputs['Roughness'].default_value = .72; mk = N('ShaderNodeMapRange'); mk.inputs[1].default_value = .3; mk.inputs[2].default_value = .7; mk.inputs[3].default_value = 1 - .13 * C.get('pory', 0); mk.inputs[4].default_value = 1 + .09 * C.get('pory', 0); tk = N('ShaderNodeTexCoord'); Lk(tk.outputs['Object'], nk.inputs['Vector']); Lk(nk.outputs[0], mk.inputs[0]); Lk(mk.outputs[0], hs.inputs['Value']); Lk(hs.outputs[0], b.inputs['Base Color'])
        b.subsurface_method = 'BURLEY'; b.inputs['Subsurface Weight'].default_value = .4; b.inputs['Subsurface Radius'].default_value = (.11, .042, .022); b.inputs['Subsurface Scale'].default_value = C.get('sss_scale', 1.0); b.inputs['Specular IOR Level'].default_value = C.get('blik', .42)
        tc = N('ShaderNodeTexCoord'); f = N('ShaderNodeTexNoise'); f.inputs['Scale'].default_value = 26; f.inputs['Detail'].default_value = 6; Lk(tc.outputs['Object'], f.inputs['Vector'])
        vo = N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 260; Lk(tc.outputs['Object'], vo.inputs['Vector']); bp = N('ShaderNodeBump'); po_ = C.get('pory', 0); bp.inputs['Strength'].default_value = .22 + .30 * po_; bp.inputs['Distance'].default_value = .002 + .002 * po_; Lk(vo.outputs[0], bp.inputs['Height'])
        b2 = N('ShaderNodeBump'); b2.inputs['Strength'].default_value = .04; b2.inputs['Distance'].default_value = .006; Lk(f.outputs[0], b2.inputs['Height']); Lk(bp.outputs[0], b2.inputs['Normal']); Lk(b2.outputs[0], b.inputs['Normal'])
        if C.get('bezrta'):   # внутренняя стенка рта проступала сквозь щёку розовым клином у носа: на развёртке это красный остров справа внизу, делаем его прозрачным
            uvm = N('ShaderNodeUVMap'); se = N('ShaderNodeSeparateXYZ'); Lk(uvm.outputs[0], se.inputs[0]); A_ = []
            for q, op, v in ((0, 'GREATER_THAN', .74), (1, 'LESS_THAN', .15)): x = N('ShaderNodeMath'); x.operation = op; x.inputs[1].default_value = v; Lk(se.outputs[q], x.inputs[0]); A_.append(x)
            x = N('ShaderNodeMath'); x.operation = 'MULTIPLY'; Lk(A_[0].outputs[0], x.inputs[0]); Lk(A_[1].outputs[0], x.inputs[1]); y = N('ShaderNodeMath'); y.operation = 'SUBTRACT'; y.inputs[0].default_value = 1; Lk(x.outputs[0], y.inputs[1]); Lk(y.outputs[0], b.inputs['Alpha'])
        mr = N('ShaderNodeMapRange'); mr.inputs[3].default_value = .43 + C.get('mat', 0); mr.inputs[4].default_value = .55 + C.get('mat', 0); Lk(f.outputs[0], mr.inputs[0]); Lk(mr.outputs[0], b.inputs['Roughness']); me.materials.append(sk)

    def visok(self):   # 1 — кожа из фотографии, меньше — ровный тон: висок и щека перед ухом
        q = self.p2; x = abs(q[:, 0]); y = q[:, 1]; z = q[:, 2]; ez = self.ez
        return (1 - .8 * sm(.60, .74, x) * sm(-1.12, -.92, y) * (1 - sm(-.60, -.52, y)) * sm(ez - .95, ez - .65, z) * (1 - sm(ez + .5, ez + .8, z))).astype(np.float32)

    _tm = {}
    def _texmean(self, im):
        ck = os.path.join(CACHE, 'texmean_' + im.name + '.npy')
        if im.name not in Man._tm and os.path.exists(ck): Man._tm[im.name] = np.load(ck)
        if im.name not in Man._tm:
            V, UV, F, FU, G = load_obj(MH + '3dobjs/base.obj'); BV = B(V); px = np.array(im.pixels[:]).reshape(im.size[1], im.size[0], -1)[:, :, :3]
            fu = np.array([UV[uu] for f, fu_ in zip(F, FU) for uu, vv in zip(fu_, f) if 7.0 < BV[vv, 2] < 7.9 and BV[vv, 1] < -.9 and abs(BV[vv, 0]) < .55])
            Man._tm[im.name] = px[np.clip((fu[:, 1] * im.size[1]).astype(int), 0, im.size[1] - 1), np.clip((fu[:, 0] * im.size[0]).astype(int), 0, im.size[0] - 1)].mean(0)
            np.save(ck, Man._tm[im.name])
        return Man._tm[im.name]

    # ---------------------------------------------------------------- camera, light, render
    def frame(self):
        """Top and bottom of the picture. The game crops a circle round the face, so the eye line is kept
        between 42% and 55% of the height; a very tall hat may run out of the top edge."""
        C = self.C; po = C.get('pose', {}); bot = self.ez - po.get('bot', 2.25); d = self.ez - bot
        top = getattr(self, 'hat_top', self.top) + .2; top = min(max(top, self.ez + d * .42 / .58), self.ez + d * .55 / .45); return top, bot

    def camera_pos(self):
        po = self.C.get('pose', {}); az = math.radians(po.get('cam', 14)); el = math.radians(po.get('el', 1)); D = 14.
        hx = self.pose(np.array([[0, -.45, self.ez]]), True)[0]; aim = np.array([hx[0] * .75, -.45, self.ez - .1])
        return aim + D * np.array([math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)])

    def shoot(self, path, w=600, h=750, samples=64):
        sc = self.sc; C = self.C; ez = self.ez; po = C.get('pose', {}); Lg = C.get('light', {})
        sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.use_denoising = True; sc.render.resolution_x = w; sc.render.resolution_y = h; sc.render.film_transparent = True
        sc.cycles.transparent_max_bounces = 12; sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
        sc.render.threads_mode = 'FIXED'; sc.render.threads = 4
        wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes=True; bg = wd.node_tree.nodes['Background']; bg.inputs[0].default_value = (*Lg.get('amb', (.55, .5, .45)), 1); bg.inputs[1].default_value = Lg.get('ambe', .09)
        az = math.radians(po.get('cam', 14)); top, bot = self.frame(); D = 14.
        hx = self.pose(np.array([[0, -.45, ez]]), True)[0]; aim = Vector((hx[0] * .75 + po.get('dx', 0), -.45, (top + bot) / 2)); cp = Vector(self.camera_pos()); cp.z = aim.z + D * math.sin(math.radians(po.get('el', 1)))

        def area(aoff, elev, dist, e, size, c):
            a = az + math.radians(aoff); l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = size; l.color = c; o = bpy.data.objects.new('l', l); sc.collection.objects.link(o)
            o.location = (hx[0] + dist * math.sin(a) * math.cos(math.radians(elev)), -.45 - dist * math.cos(a) * math.cos(math.radians(elev)), ez + dist * math.sin(math.radians(elev)))
            o.rotation_euler = (Vector((hx[0], -.6, ez - .25)) - o.location).to_track_quat('-Z', 'Y').to_euler()
        s = Lg.get('side', -1); ke = Lg.get('key', 1500)
        area(s * Lg.get('ka', 36), Lg.get('kel', 30), 10.5, ke, Lg.get('ksize', 5.2), Lg.get('kc', (1, .90, .78)))
        area(-s * 38, 3, 11, ke * Lg.get('fill', .2), 8, Lg.get('fc', (.9, .92, 1.)))
        area(-s * 150, 28, 8, ke * Lg.get('rim', .35), 3, Lg.get('rc', (1, .85, .68)))
        c = bpy.data.cameras.new('c'); c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.lens = 36 * D / (top - bot); co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); sc.camera = co
        co.location = cp; co.rotation_euler = (aim - cp).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = path; bpy.ops.render.render(write_still=True)
        from bpy_extras.object_utils import world_to_camera_view as w2c
        bpy.context.view_layer.update(); fc = self.pose(np.array([[0, -1.2, ez - .25], [self.hrx, -.6, ez - .25], [0, -1.2, ez + .45]]), True); q = [w2c(sc, co, Vector(v)) for v in fc]
        return (q[0].x * w, (1 - q[0].y) * h, max(abs(q[1].x - q[0].x) * w * 1.15, .1 * w), abs(q[2].y - q[0].y) * h * 1.25)
