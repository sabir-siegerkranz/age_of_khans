# Court scenes: one wide picture per court style, built from the same people as the portraits.
#   KHAN_WS=<workspace> python scenes.py nomad [lo]      -> src/img/court_nomad.jpg (1100x400)
#   python scenes.py all
# The game covers the left 45% with a gradient and text, so the ruler and his group sit between 45% and 80%
# of the width and the left side holds architecture only.
import sys, os, math, hashlib, time
import numpy as np
import bpy, bmesh
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFilter
from mh import *
from khan import Man
from hats import clothmat
import dress, post, cast

ROOT = os.path.dirname(os.path.dirname(HERE)); OUT = os.path.join(ROOT, 'src', 'img'); DOCS = os.path.join(ROOT, 'docs', 'portraits')
W, H = 1100, 400


# ---------------------------------------------------------------- generated textures (ornament, never people)
def _hx(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def tex(name, fn, size=(1024, 1024)):
    p = os.path.join(CACHE, 'sc_' + name + '.png')
    if not os.path.exists(p) or os.environ.get('RETEX'):
        im = Image.new('RGB', size); fn(im, ImageDraw.Draw(im)); im.save(p)
    return p


def carpet(bg, fg, ac, bd, kind='medallion'):
    bg, fg, ac, bd = map(_hx, (bg, fg, ac, bd))

    def fn(im, d):
        w, h = im.size; d.rectangle([0, 0, w, h], fill=bd); r = np.random.default_rng(5)
        for i, c in enumerate((ac, bd, fg, bg)): m = 14 + i * 16; d.rectangle([m, m, w - m, h - m], fill=c)
        for x in range(30, w - 30, 28):   # border rosettes
            for y in (38, h - 38): d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=ac)
        for y in range(30, h - 30, 28):
            for x in (38, w - 38): d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=ac)
        dia = lambda cx, cy, a, b, c: d.polygon([(cx - a, cy), (cx, cy - b), (cx + a, cy), (cx, cy + b)], fill=c)
        if kind == 'medallion':
            dia(w / 2, h / 2, w * .3, h * .38, fg); dia(w / 2, h / 2, w * .24, h * .31, ac); dia(w / 2, h / 2, w * .17, h * .22, bg); dia(w / 2, h / 2, w * .07, h * .1, fg)
            for cx, cy in ((90, 90), (w - 90, 90), (90, h - 90), (w - 90, h - 90)): dia(cx, cy, w * .12, h * .15, fg); dia(cx, cy, w * .07, h * .09, ac)
            for _ in range(160):
                x, y = r.uniform(90, w - 90), r.uniform(90, h - 90); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=ac if r.random() < .5 else fg)
        elif kind == 'geo':
            nx, ny = 5, 4
            for j in range(ny):
                for i in range(nx):
                    cx = 100 + (w - 200) * (i + .5) / nx; cy = 100 + (h - 200) * (j + .5) / ny; c1, c2 = (fg, ac) if (i + j) % 2 else (ac, fg)
                    for k_, c in ((1., c1), (.72, bg), (.46, c2), (.2, bg)): dia(cx, cy, (w - 200) / nx * .5 * k_, (h - 200) / ny * .5 * k_, c)
        elif kind == 'felt':   # steppe applique: ram's-horn scrolls
            for j in range(3):
                for i in range(4):
                    cx = 110 + (w - 220) * (i + .5) / 4; cy = 110 + (h - 220) * (j + .5) / 3
                    for s in (-1, 1):
                        for t in (-1, 1): d.arc([cx + s * 20 - 46 + s * 40, cy + t * 20 - 46 + t * 34, cx + s * 20 + 46 + s * 40, cy + t * 20 + 46 + t * 34], 0, 300, fill=fg, width=16)
                    dia(cx, cy, 34, 34, ac)
        else:   # kilim stripes
            for j, y in enumerate(range(70, h - 70, 46)):
                d.rectangle([70, y, w - 70, y + 46], fill=(fg, bg, ac, bg)[j % 4])
                for x in range(70, w - 70, 40): d.polygon([(x, y + 40), (x + 20, y + 8), (x + 40, y + 40)], fill=(ac, fg, bg, fg)[j % 4])
    return tex('carpet_%s_%s_%s_%s_%s' % (kind, *['%02x%02x%02x' % c for c in (bg, fg, ac, bd)]), fn, (1024, 768))


def shebeke():
    def fn(im, d):
        w, h = im.size; d.rectangle([0, 0, w, h], fill=(30, 18, 10)); r = np.random.default_rng(3); cols = [(200, 40, 30), (30, 80, 190), (230, 170, 30), (30, 140, 70), (240, 230, 200), (150, 40, 130)]; s = 64
        for j in range(h // s + 1):
            for i in range(w // s + 1):
                cx, cy = i * s, j * s; c = cols[(i * 3 + j * 5 + (i * j) % 3) % len(cols)]
                d.regular_polygon((cx, cy, s * .36), 8, rotation=22.5, fill=c); d.regular_polygon((cx + s / 2, cy + s / 2, s * .2), 4, rotation=0, fill=cols[(i + j * 2) % len(cols)])
        for i in range(0, w, 256): d.rectangle([i - 7, 0, i + 7, h], fill=(40, 24, 12))
        d.rectangle([0, h // 2 - 6, w, h // 2 + 6], fill=(40, 24, 12))
    return tex('shebeke', fn)


def stripes(c1, c2, c3=None, n=14):
    a, b = _hx(c1), _hx(c2); c = _hx(c3) if c3 else b

    def fn(im, d):
        w, h = im.size; d.rectangle([0, 0, w, h], fill=a)
        for i in range(n):
            x = w * i / n; d.rectangle([x, 0, x + w / n * .34, h], fill=b); d.rectangle([x + w / n * .46, 0, x + w / n * .5, h], fill=c)
    return tex('stripes_%s_%s_%s_%d' % (c1, c2, c3, n), fn)


def lattice():
    def fn(im, d):
        w, h = im.size; d.rectangle([0, 0, w, h], fill=(120, 44, 30))
        for k_ in range(-20, 40):
            x = k_ * 64; d.line([(x, 0), (x + h, h)], fill=(96, 62, 30), width=14); d.line([(x + h, 0), (x, h)], fill=(110, 72, 36), width=14)
        for y, c in ((0, (170, 130, 50)), (h - 90, (40, 60, 90))): d.rectangle([0, y, w, y + 90], fill=c)
        for x in range(0, w, 60): d.polygon([(x, h - 80), (x + 30, h - 20), (x + 60, h - 80)], fill=(200, 170, 90)); d.ellipse([x + 18, 30, x + 42, 54], fill=(120, 30, 30))
    return tex('lattice', fn)


def landscape(sky1='7a8a9a', sky2='e8b890', hill='5a5a48', far='8a8490'):
    """Evening haze over the steppe: a few tents, horses. Kept soft: it is only a backdrop."""
    def fn(im, d):
        w, h = im.size; a, b = np.array(_hx(sky1)), np.array(_hx(sky2)); r = np.random.default_rng(8)
        for y in range(h): d.line([(0, y), (w, y)], fill=tuple(int(v) for v in a + (b - a) * min(1, (y / (h * .62)) ** 1.6)))
        d.ellipse([w * .55, h * .42, w * .75, h * .7], fill=tuple(min(255, int(v * 1.12)) for v in _hx(sky2)))
        for c, base, amp in ((_hx(far), .56, .18), (tuple(int(v * .82) for v in _hx(far)), .63, .1), (_hx(hill), .72, .04)):
            pts = [(0, h)]; y = base
            for x in range(0, w + 40, 30): y = base - amp * abs(math.sin(x * .0043 + r.uniform(0, .6))) + r.normal(0, .01); pts.append((x, h * y))
            d.polygon(pts + [(w, h)], fill=c)
        g = tuple(int(v * .9) for v in _hx(hill)); d.rectangle([0, h * .8, w, h], fill=g)
        for _ in range(9):
            x, y = r.uniform(0, w), r.uniform(h * .74, h * .84); s_ = r.uniform(10, 20); d.polygon([(x - s_, y), (x - s_ * .3, y - s_ * .8), (x + s_ * .3, y - s_ * .8), (x + s_, y)], fill=(196, 176, 150)); d.line([(x, y - s_ * .8), (x + 3, y - s_ * 1.8)], fill=(150, 140, 130), width=2)
        for _ in range(16):
            x, y = r.uniform(0, w), r.uniform(h * .78, h * .92); c = (60, 44, 34) if r.random() < .6 else (120, 100, 84); d.ellipse([x - 9, y - 4, x + 9, y + 4], fill=c); d.line([(x - 6, y), (x - 7, y + 9)], fill=c, width=2); d.line([(x + 6, y), (x + 7, y + 9)], fill=c, width=2); d.ellipse([x + 7, y - 9, x + 13, y - 2], fill=c)
        im.paste(im.filter(ImageFilter.GaussianBlur(2.2)))
    return tex('land2_%s_%s_%s_%s' % (sky1, sky2, hill, far), fn, (1024, 512))


def wallmap():
    def fn(im, d):
        w, h = im.size; d.rectangle([0, 0, w, h], fill=(214, 196, 150)); r = np.random.default_rng(2)
        sea = [(w * .62, h * .05), (w * .72, h * .2), (w * .66, h * .38), (w * .76, h * .55), (w * .7, h * .8), (w * .8, h * .97), (w, h), (w, 0)]; d.polygon(sea, fill=(150, 176, 180)); d.line(sea[:6], fill=(70, 80, 90), width=4)
        d.polygon([(0, h * .9), (w * .1, h * .7), (w * .2, h * .82), (0, h)], fill=(150, 176, 180))
        for _ in range(60):
            x, y = r.uniform(w * .08, w * .6), r.uniform(h * .3, h * .62); d.arc([x - 12, y - 8, x + 12, y + 14], 200, 340, fill=(120, 96, 60), width=3)
        for _ in range(5):
            pts = [(r.uniform(0, w * .3), r.uniform(0, h))]
            for k_ in range(8): pts.append((pts[-1][0] + r.uniform(30, 80), pts[-1][1] + r.uniform(-40, 40)))
            d.line(pts, fill=(90, 110, 130), width=3)
        for _ in range(14):
            x, y = r.uniform(w * .05, w * .6), r.uniform(h * .1, h * .9); d.rectangle([x - 5, y - 5, x + 5, y + 5], fill=(150, 40, 30))
        d.rectangle([8, 8, w - 8, h - 8], outline=(90, 70, 40), width=6)
    return tex('map', fn, (1024, 700))


# ---------------------------------------------------------------- scene helpers
class Scene:
    def __init__(self, vw=44., zc=.4, pitch=7., lod=.3):
        bpy.ops.wm.read_factory_settings(use_empty=True); self.sc = bpy.context.scene; self.vw = vw; self.vh = vw * H / W; self.zc = self.vh * zc; self.pitch = pitch; self.lod = lod; self.D = 80.; self.cfg = {}

    def mat(self, name, rgb, rough=.7, **k):
        m = bpy.data.materials.new(name); m.use_nodes=True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
        for a, v in k.items(): b.inputs[a.replace('_', ' ')].default_value = v
        return m

    def imat(self, path, rough=.8, emit=0., bump=.0, tint=(1, 1, 1)):
        m = bpy.data.materials.new('im'); m.use_nodes=True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path)
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; mx.inputs[7].default_value = (*tint, 1); nt.links.new(t.outputs[0], mx.inputs[6]); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
        b.inputs['Roughness'].default_value = rough
        if emit: nt.links.new(mx.outputs[2], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
        if bump:
            bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .05; nt.links.new(t.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal'])
        return m

    def stone(self, rgb, scale=.25, mortar=.5):
        m = self.mat('stone', rgb, .9); nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); br = nt.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = scale; br.inputs['Color1'].default_value = (*rgb, 1); br.inputs['Color2'].default_value = (*[c * .7 for c in rgb], 1)
        br.inputs['Mortar'].default_value = (*[c * mortar for c in rgb], 1); br.inputs['Mortar Size'].default_value = .02; br.inputs['Brick Width'].default_value = 1.2; br.inputs['Row Height'].default_value = .5
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (math.radians(90), 0, 0); nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], br.inputs['Vector'])
        nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.5; nz.inputs['Detail'].default_value = 6; mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = .5
        nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); nt.links.new(br.outputs[0], mx.inputs[6]); nt.links.new(nz.outputs[0], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .15; nt.links.new(br.outputs['Fac'], bp.inputs['Height']); bp.invert = True; nt.links.new(bp.outputs[0], b.inputs['Normal']); return m

    def plaster(self, rgb, var=.25):
        m = self.mat('plaster', rgb, .9); nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .35; nz.inputs['Detail'].default_value = 8
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*[c * (1 - var) for c in rgb], 1); r.color_ramp.elements[1].color = (*[min(1, c * (1 + var)) for c in rgb], 1); nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); nt.links.new(nz.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); return m

    def wood(self, rgb):
        m = self.mat('wood', rgb, .55); nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); wv = nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = .6; wv.inputs['Distortion'].default_value = 6; wv.inputs['Detail'].default_value = 3
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*[c * .6 for c in rgb], 1); r.color_ramp.elements[1].color = (*rgb, 1); nt.links.new(tc.outputs['Object'], wv.inputs['Vector']); nt.links.new(wv.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); return m

    def quad(self, p, mat_, rep=(1, 1), name='q'):
        """p: four corners counter-clockwise starting bottom-left; texture repeats rep times."""
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(q) for q in p], [], [[0, 1, 2, 3]]); l = me.uv_layers.new(name='UV')
        for i, uv in enumerate(((0, 0), (rep[0], 0), (rep[0], rep[1]), (0, rep[1]))): l.data[i].uv = uv
        o = bpy.data.objects.new(name, me); self.sc.collection.objects.link(o); me.materials.append(mat_); return o

    def wall(self, x0, x1, y, z0, z1, mat_, rep=(1, 1)): return self.quad([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], mat_, rep)
    def floor(self, x0, x1, y0, y1, z, mat_, rep=(1, 1)): return self.quad([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], mat_, rep)

    def box(self, c, s, mat_, bevel=.0, rot=0.):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); me = bpy.data.meshes.new('box'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('box', me); self.sc.collection.objects.link(o); o.location = c; o.scale = s; o.rotation_euler = (0, 0, math.radians(rot)); me.materials.append(mat_)
        if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3
        return o

    def cyl(self, c, r, h, mat_, axis='z', r2=None, seg=24):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h); me = bpy.data.meshes.new('cyl'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
        o = bpy.data.objects.new('cyl', me); self.sc.collection.objects.link(o); o.location = c; me.materials.append(mat_)
        if axis == 'x': o.rotation_euler = (0, math.radians(90), 0)
        if axis == 'y': o.rotation_euler = (math.radians(90), 0, 0)
        return o

    def ball(self, c, r, mat_, s=(1, 1, 1)):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r); me = bpy.data.meshes.new('ball'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
        o = bpy.data.objects.new('ball', me); self.sc.collection.objects.link(o); o.location = c; o.scale = s; me.materials.append(mat_); return o

    def arch(self, x, y, z0, w, h, mat_, depth=.8, n=16):
        """Dark pointed niche or opening frame: a filled arch shape standing in front of the wall."""
        pts = [(x - w / 2, y, z0)] + [(x - w / 2 + w / 2 * (1 - math.cos(t * math.pi / 2)), y, z0 + h * .62 + h * .38 * math.sin(t * math.pi / 2) ** .8) for t in np.linspace(0, 1, n)]
        pts += [(2 * x - p[0], p[1], p[2]) for p in pts[::-1]]; me = bpy.data.meshes.new('arch'); me.from_pydata(pts, [], [list(range(len(pts)))]); o = bpy.data.objects.new('arch', me); self.sc.collection.objects.link(o); me.materials.append(mat_)
        l = me.uv_layers.new(name='UV')
        for i, li in enumerate(me.loops): v = me.vertices[li.vertex_index].co; l.data[i].uv = ((v.x - x) / w + .5, (v.z - z0) / h)
        return o

    def cushion(self, c, s, col, rot=0.):
        o = self.ball(c, 1, clothmat(self, 'cush', lin(col), .7, 6, .3, .05, .4), s); o.rotation_euler = (0, 0, math.radians(rot)); return o

    def area(self, loc, target, energy, size, col=(1, .9, .78)):
        l = bpy.data.lights.new('l', 'AREA'); l.energy = energy; l.size = size; l.color = col; o = bpy.data.objects.new('l', l); self.sc.collection.objects.link(o); o.location = loc
        o.rotation_euler = (Vector(target) - o.location).to_track_quat('-Z', 'Y').to_euler(); return o

    def key(self, gx, e=42000, col=(1, .8, .58), src=(-26, -9, 8), size=9, fill=.07, aim=(0, 0, 4.5)):
        """The one warm low light from the side (window, tent opening, hearth), a faint cool fill and a soft light on the faces;
        corners stay dark. cfg['mirror'] puts the light on the right."""
        m = -1 if self.cfg.get('mirror') else 1; col = self.cfg.get('keycol', col); sx = gx + m * (src[0] - gx) if m < 0 else src[0]
        o = self.area((sx, src[1], src[2]), (gx + aim[0], aim[1], aim[2]), e, size, col); o.data.spread = math.radians(110)
        self.area((gx + m * 22, -34, 9), (gx, 0, 5), e * fill, 22, (.8, .87, 1)); self.area((gx - m * 4, -40, aim[2] + 5), (gx, 0, aim[2] + 2.5), e * .09, 26, (1, .9, .8))
        wd = bpy.data.worlds.new('w'); self.sc.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes['Background']; bg.inputs[0].default_value = (.5, .45, .42, 1); bg.inputs[1].default_value = .025

    def point(self, loc, energy, col=(1, .7, .4), r=.3):
        l = bpy.data.lights.new('p', 'POINT'); l.energy = energy; l.color = col; l.shadow_soft_size = r; o = bpy.data.objects.new('p', l); self.sc.collection.objects.link(o); o.location = loc; return o

    def man(self, pid, x, y, rot=0., body='sit', dz=0., turn=.5, pitch=0., over=None, scale=1.):
        """Put a man from the cast into the scene. rot: body turn in degrees (+ = towards +x); turn: how far the head turns back to the viewer."""
        C = dict([c for c, m_ in cast.everyone() if m_['id'] == pid][0]); C = {k: (dict(v) if isinstance(v, dict) else v) for k, v in C.items()}
        C['lod'] = self.lod; C['hands'] = True; C['arms'] = 24 if body != 'stand' else 50; C['dress']['body'] = body; C['pose'] = dict(yaw=-rot * turn, pitch=pitch, roll=0, cam=-rot - math.degrees(math.atan2(x, self.D)), el=3)
        if body == 'stand': h_ = int(hashlib.md5((pid + 'f').encode()).hexdigest()[:4], 16); C['fold'] = None if C['dress'].get('legs') else 'both'; C['foldz'] = (h_ // 7 % 5) * .1 - .15
        for k, v in (over or {}).items():
            if isinstance(v, dict): C[k].update(v)
            else: C[k] = v
        before = set(bpy.data.objects); M = Man(C, int(hashlib.md5(pid.encode()).hexdigest()[:6], 16), fresh=False).build(); new = [o for o in bpy.data.objects if o not in before]
        e = bpy.data.objects.new('man_' + pid, None); self.sc.collection.objects.link(e)
        for o in new: o.parent = e
        foot = M.BV[:, 2].min(); e.location = (x, y, dz - scale * (.3 if body == 'sit' else -4.2 if body == 'chair' else foot)); e.rotation_euler = (0, 0, math.radians(rot)); e.scale = (scale,) * 3; return M

    def render(self, path, q='hi', key=None):
        sc = self.sc; sc.render.engine = 'CYCLES'; sc.cycles.samples = 24 if q == 'lo' else 72; sc.cycles.use_denoising = True; k = .5 if q == 'lo' else 1
        sc.render.resolution_x = int(W * k); sc.render.resolution_y = int(H * k); sc.render.film_transparent = False; sc.cycles.transparent_max_bounces = 10; sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2
        sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4
        if not sc.world: wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes=True; bg = wd.node_tree.nodes['Background']; bg.inputs[0].default_value = (.5, .45, .4, 1); bg.inputs[1].default_value = .06
        c = bpy.data.cameras.new('c'); c.sensor_fit = 'HORIZONTAL'; c.sensor_width = 36; c.lens = 36 * self.D / self.vw; co = bpy.data.objects.new('c', c); sc.collection.objects.link(co); sc.camera = co
        p = math.radians(self.pitch); aim = Vector((0, 0, self.zc)); co.location = aim + Vector((0, -self.D * math.cos(p), self.D * math.sin(p))); co.rotation_euler = (aim - co.location).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = path; bpy.ops.render.render(write_still=True)


def finish(png, jpg, seed=1, limit=110_000):
    """Painterly pass for a whole scene, vignette, then JPEG under the size limit."""
    from scipy.ndimage import gaussian_filter
    a = np.asarray(Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS)).astype(float); r = np.random.default_rng(seed); h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    k = post.kuwa(a, 2); L = a.mean(2); det = np.clip(np.abs(L - gaussian_filter(L, 3)) / 18, 0, 1)[..., None]; a = a * (.68 + .25 * det) + k * (.32 - .25 * det)   # flat areas become paint, edges and faces stay
    v = 1 - .5 * np.clip(np.hypot((xx - w * .6) / (w * .62), (yy - h * .5) / (h * .85)) - .45, 0, 1) ** 1.3; a *= v[..., None]
    cv = gaussian_filter(r.normal(0, 1, (h, w)), (.5, 1.6)) + gaussian_filter(r.normal(0, 1, (h, w)), (1.6, .5)); a += cv[..., None] * 1.5; a = a * np.array([1.05, 1.02, .96]) + np.array([3, 2, 0])
    im = Image.fromarray(a.clip(0, 255).astype('uint8'))
    for q in (88, 84, 80, 76, 72, 68, 64):
        im.save(jpg, quality=q, optimize=True, progressive=True)
        if os.path.getsize(jpg) <= limit: break
    return im


# ---------------------------------------------------------------- the ten courts
GX = 5.7   # the ruler's place: about 63% of the width when the view is 44 units wide


ARR_SIT = [
    [(-5.3, .9, 36), (5.2, .5, -34), (-7.7, -3.9, 58), (7.9, -3.4, -56), (2.4, -5.4, -8), (-2.6, -5.6, 10)],
    [(5.4, 1., -36), (-5., .2, 34), (8., -3.6, -58), (-7.2, -4.2, 56), (8.3, 3.2, -30), (-2.2, -5.6, 12)],
    [(-5.6, -.4, 40), (6., 1.6, -30), (-8.2, -4.4, 62), (8.2, -2.2, -50), (-3.4, 4.6, 16), (3.4, -5.6, -12)],
    [(5.8, -.6, -42), (-5.8, 1.8, 30), (8.4, -4.4, -62), (-7.9, -2.4, 52), (3.6, 4.4, -16), (-3.2, -5.4, 12)],
    [(-5.2, 2.2, 28), (-7.8, -1.6, 50), (5.6, -.2, -40), (-5.4, -5., 42), (8.2, -3.8, -60), (8., 2.8, -28)],
]
ARR_STAND = [
    [(-7.4, 3., 28), (7.4, 2.6, -28), (-10.6, -1.6, 44), (10.8, -1.2, -42), (13.6, 3.4, -30), (-13.4, 3., 30)],
    [(7.2, 3.2, -28), (-7.6, 2., 30), (10.4, -.8, -42), (13.4, 2.8, -32), (-10.8, -2., 46), (-13.4, 3., 28)],
    [(-7.2, 1., 34), (-10.2, 3.8, 26), (7.8, 3.4, -26), (11., -.6, -44), (-12.6, -2.2, 48), (13.6, 3., -30)],
    [(7.4, 1., -34), (10.4, 3.8, -26), (-7.8, 3.2, 28), (-11., -.8, 44), (13., -2., -48), (-13.6, 3.2, 30)],
]


def group(S, gx, ruler, men, ry=3., dz=1.1, scale=1.1, body='sit', others='sit', over=None, rover=None):
    """The ruler raised in the middle and his men in a loose arc turned towards him, at different distances.
    S.cfg may replace the ruler, the men, the arrangement and add extra figures."""
    c = S.cfg; ruler = c.get('ruler', ruler); men = c.get('men', men); arr = (ARR_STAND if others == 'stand' else ARR_SIT); arr = arr[c.get('arr', 0) % len(arr)]
    S.man(ruler, gx, ry, 0, body, dz, scale=scale, over=rover)
    for pid, (x, y, rot) in zip(men, arr):
        S.man(pid, gx + x, y, rot, others, 0, turn=.4, over=(over or {}).get(pid, (over or {}).get('*')))
    for pid, x, y, rot, b_, dz_, sc_, ov in c.get('extra', ()): S.man(pid, gx + x, y, rot, b_, dz_, scale=sc_, over=ov)
    if c.get('detail'): c['detail'](S, gx)
    if c.get('accent'): hanging(S, gx, c['accent'], c.get('arr', 0))


def hanging(S, gx, col, arr=0):
    """A banner in the colour of the realm on the back wall, to the right of the ruler: dark cloth, gold border, a gold lozenge."""
    y = S.cfg.get('wy', 9) - .7; k = S.vw / 44.; x0 = gx + 7.6 * k; w = 3. * k; z0, z1 = 8.2 * k, 16.2 * k; gold = S.mat('fringe', lin('a87a30'), .45, Metallic=.8)
    S.wall(x0 - .14, x0 + w + .14, y, z0 - .14, z1 + .14, gold); S.wall(x0, x0 + w, y - .05, z0, z1, clothmat(S, 'realm', lin(col), .85, 5, .5, .06, .5))
    cx, cz, r = x0 + w / 2, (z0 + z1) / 2 + 1., w * .28; S.quad([(cx - r, y - .1, cz), (cx, y - .1, cz - r * 1.5), (cx + r, y - .1, cz), (cx, y - .1, cz + r * 1.5)], gold)
    S.cyl((x0 + w / 2, y - .05, z1 + .25), .12, w + .8, S.wood(lin('3a2416')), 'x')


def nomad(S):
    """Karabakh and the tribal khanates: the khan as chief, cross-legged on carpets in an open tent."""
    gx = GX; earth = S.plaster(lin('4a4030')); S.floor(-40, 40, -30, 30, 0, earth)
    cloth = S.imat(stripes('7a6c54', '5a3028', '4a4440'), .95, bump=.3, tint=(.4, .36, .33)); S.wall(-9, 40, 9, 0, 26, cloth, (2.6, 1)); S.quad([(-9, 9, 15), (40, 9, 15), (40, -30, 24), (-9, -30, 24)], cloth, (2.6, 2.5))   # back wall and roof of the tent
    S.wall(-60, -9, 30, -2, 30, S.imat(landscape(), 1, emit=1.1), (1, 1))   # the opening: steppe at evening
    S.quad([(-9, 9, 0), (-9, 9, 26), (-10.5, 4, 26), (-12.5, 6, 0)], S.imat(stripes('5a2a22', '8a7a5c', '3a3a40', 5), .9, tint=(.6, .55, .5)), (1, 1)); wood = S.wood(lin('4a3020')); S.cyl((-9.3, 7.5, 10), .25, 20, wood); S.cyl((24, 2, 10), .25, 20, wood)
    S.floor(-5, 20, -9, 8, .03, S.imat(S.cfg.get('carpet') or carpet('6a181c', '1a2844', 'b89048', '2a1a14'), .9, bump=.15, tint=(.8, .8, .8)), (1, 1)); S.floor(-11, -5.6, -6, 3, .02, S.imat(carpet('1e2e4e', '7a1c20', 'c8b890', '3a1a14', 'kilim'), .9, tint=(.7, .7, .7)), (1, 1))
    S.box((gx, 3.3, .45), (8, 4.6, .9), S.imat(carpet('1a2844', '6a181c', 'b89048', '2a1a14', 'geo'), .9), .15)   # low takht
    S.cushion((gx, 5.3, 2.), (3.2, .8, 1.3), '6a1820'); S.cushion((gx - 3.1, 4.1, 1.4), (.8, 1.5, .7), '2a4a34', 20); S.cushion((gx + 3.1, 4.1, 1.4), (.8, 1.5, .7), '9a7830', -20)
    steel = S.mat('steel', lin('8a8a86'), .3, Metallic=1.); brass = S.mat('brass', lin('b88a3a'), .35, Metallic=.9)
    o = S.cyl((gx + 10.6, 7.6, 1.9), 1.9, .2, steel, 'y'); o.rotation_euler = (math.radians(72), 0, 0); S.ball((gx + 10.6, 7.3, 2.0), .45, brass, (1, .5, 1))   # shield leaning on the tent wall
    o = S.box((gx + 9.6, 5.6, .16), (.22, 5.4, .1), steel, rot=58); S.box((gx + 11.8, 5.9, .2), (.3, 6.4, .25), wood, rot=-20)   # sabre and musket laid on the carpet
    S.cyl((gx - 9.6, 5.5, 3.2), .12, 6.4, wood); S.cyl((gx - 9.6, 5.5, 6.4), .1, 1.8, wood, 'x')   # falcon on its perch, by the opening
    fm = S.mat('falcon', lin('4a3a2a'), .8); S.ball((gx - 9.6, 5.5, 7.3), .5, fm, (.75, .8, 1.35)); S.ball((gx - 9.6, 5.4, 8.15), .3, S.mat('fh', lin('c8bca0'), .8)); S.ball((gx - 9.6, 5.9, 6.5), .25, fm, (.6, .7, 1.8))
    S.cyl((gx - 1.2, -2.6, .1), 1.5, .1, brass); S.cyl((gx - 1.6, -2.6, .75), .3, 1.2, brass, r2=.12); S.ball((gx - .7, -2.4, .4), .25, S.mat('fruit', lin('a0301e'), .5)); S.ball((gx - 1., -3.1, .4), .25, S.mat('fruit2', lin('c89a30'), .5))
    group(S, gx, 'r_kar', ('p_az_09', 'p_az_22', 'p_az_15', 'p_az_10'))
    S.key(gx, 46000, (1, .78, .55), (-22, -4, 7))


def mirror(S):
    m = S.mat('mirror', (.75, .74, .7), .2, Metallic=1.); nt = m.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 2.2; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 1.; bp.inputs['Distance'].default_value = .4
    nt.links.new(tc.outputs['Object'], vo.inputs['Vector']); nt.links.new(vo.outputs['Color'], bp.inputs['Height']); nt.links.new(bp.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal']); return m


def weapons(S, x, y, z, r=1.7):
    steel = S.mat('steel', lin('8a8a86'), .3, Metallic=1.); brass = S.mat('brass', lin('b88a3a'), .35, Metallic=.9); S.cyl((x, y - .3, z), r, .2, steel, 'y'); S.ball((x, y - .5, z), r * .28, brass, (1, .5, 1))
    for s in (-1, 1): o = S.box((x, y - .2, z), (.2, .1, r * 3.2), steel); o.rotation_euler = (0, math.radians(s * 55), 0)


def palace(S):
    """Sheki, Ganja, Baku: a hall with shebeke windows and painted walls, the khan on a divan, scribes."""
    gx = S.vw * .13; S.floor(-40, 40, -30, 12, 0, S.wood(lin('6a4a2a'))); wallp = S.plaster(lin('5a4c38')); S.wall(-40, 40, 9, 0, 30, wallp)
    sh = S.imat(S.cfg['view'], 1, emit=.9) if S.cfg.get('view') else S.imat(shebeke(), .3, emit=1.1); S.wall(-21, -3, 8.9, 2.2, 17, sh, (1, 1) if S.cfg.get('view') else (3, 2.4)); fr = S.wood(lin('4a2e18'))
    for x in (-21.4, -12, -2.6): S.box((x, 8.7, 9.6), (.8, .5, 15.6), fr)
    S.box((-12, 8.7, 17.3), (19.6, .5, .8), fr); S.box((-12, 8.7, 1.9), (19.6, .6, .8), fr)
    paint = S.imat(dress.brocade('c8b890', '7a2028', '2a4a34'), .85, tint=(.3, .27, .23))
    for x in (2.5, 9.5, 16.5, 23.5): S.arch(x, 8.85, 4.5, 5.2, 9.5, paint); S.arch(x, 8.9, 4.2, 5.9, 10.2, S.mat('gilt', lin('8a6a2a'), .5, Metallic=.6))
    S.wall(-3, 40, 8.88, 15.8, 18.2, S.imat(dress.brocade('1e3a5a', 'c9a24a', 'e8d8a0'), .8, tint=(.6, .6, .6)), (9, .5)); S.wall(-3, 40, 8.88, 0, 3.6, S.imat(dress.brocade('5c0a16', 'cd963c', 'f0d796'), .8, tint=(.55, .55, .55)), (10, .8))
    S.floor(-6, 22, -9, 7, .03, S.imat(carpet('1e2e4e', '7a1c20', 'c8a050', '2a1a14'), .9, bump=.15)); S.box((gx, 4.6, .45), (11, 6, .9), S.imat(carpet('7a1c20', 'c8a050', '1e2e4e', '2a1a14', 'kilim'), .9), .1)
    S.cushion((gx, 6.6, 2.2), (3.4, .8, 1.4), '2a4a34'); S.cushion((gx - 3.4, 5.2, 1.5), (.8, 1.5, .7), '8a6a30', 15); S.cushion((gx + 3.4, 5.2, 1.5), (.8, 1.5, .7), '7a1c24', -15)
    group(S, gx, 'r_shk', ('p_az_04', 'p_az_06', 'p_az_17', 'p_az_12'), 4.2, 1.)
    brass = S.mat('brass', lin('b88a3a'), .35, Metallic=.9); S.box((gx - 4.6, -3.2, .7), (1.6, 1.1, .25), S.wood(lin('5a3a20')), rot=20); S.box((gx - 4.6, -3.2, .86), (1.1, .8, .04), S.mat('paper', (.85, .8, .68), .9), rot=20)
    S.key(gx, 50000, (1, .8, .58), (-16, 2, 9))
    for i, c in enumerate(((1, .3, .2), (.2, .4, 1), (1, .8, .2), (.2, .9, .4))): S.point((-18 + i * 4.2, 3, 1.), 500, c, 1.5)


def persian(S):
    """Shirvan, Tabriz, Zand, Qajar: throne, mirror-work, courtiers standing by rank."""
    gx = S.vw * .13; S.floor(-50, 50, -30, 14, 0, S.mat('marble', lin('5a5248'), .3)); S.wall(-50, 50, 11, 0, 34, S.plaster(lin('1a2438'), .15)); mir = mirror(S); gilt = S.mat('gilt', lin('c8973a'), .3, Metallic=.95)
    for x in np.arange(-26, 40, 8.6):
        S.arch(x, 10.9, 3, 6.4, 17, gilt); S.arch(x, 10.8, 3.5, 5.4, 15.8, S.imat(dress.brocade('1e3a5a', 'c9a24a', 'e8d8a0'), .5, tint=(.75, .75, .75))); S.arch(x, 10.7, 7, 2.6, 7, mir)
        S.cyl((x + 4.3, 10.2, 11), .45, 22, S.mat('col', lin('d8d0c0'), .3))
    S.wall(-50, 50, 10.85, 21.5, 24.5, S.imat(dress.brocade('1e3a5a', 'c9a24a', 'e8d8a0'), .6), (14, .5))
    S.floor(gx - 7, gx + 7, -12, 9, .03, S.imat(carpet('7a1c20', '1e2e4e', 'c8a050', '2a1a14'), .9, bump=.15), (1, 1))
    S.box((gx, 5, .9), (9.5, 6.5, 1.8), gilt, .15); S.box((gx, 4.6, 1.85), (8.6, 5.6, .12), S.imat(carpet('1e2e4e', '7a1c20', 'c8a050', '2a1a14', 'geo'), .9)); S.arch(gx, 8, 1.8, 8.4, 11.5, gilt); S.arch(gx, 7.9, 2.4, 7, 10, S.imat(dress.brocade('5c0a16', 'cd963c', 'f0d796'), .7))
    for s in (-1, 1): S.cyl((gx + s * 4.5, 7.6, 5), .28, 8, gilt); S.ball((gx + s * 4.5, 7.6, 9.3), .5, gilt)
    S.cushion((gx, 6.6, 3.1), (3., .7, 1.3), '7a1c24')
    group(S, gx, 'r_znd', ('p_ir_09', 'p_ir_12', 'p_ir_02', 'p_ir_03', 'p_ir_10'), 4.4, 1.9, 1.15, 'sit', 'stand')
    S.key(gx, 120000, (1, .82, .6), (-30, -8, 13), 12, aim=(0, 2, 8)); S.point((gx, 2, 17), 2500, (1, .75, .45), 2)


def highland(S):
    """Avar, Gazikumukh, Kaitag: a bare stone hall, the khan with his murids sitting round him."""
    gx = S.vw * .13; st = S.stone(lin('6a6258'), .22); S.floor(-40, 40, -30, 12, 0, S.stone(lin('5a544c'), .18)); S.wall(-40, 40, 9, 0, 30, st)
    S.wall(-13.5, -9.5, 8.95, 7, 13.5, S.imat(landscape('6a7a9a', 'c8c0b8', '4a4a44', '7a8088'), 1, emit=.4), (.3, .6)); S.box((-11.5, 8.6, 6.7), (5, 1.2, .5), st)   # one deep window
    wood = S.wood(lin('4a3220'))
    for x in (-20, -3.5, 13, 29): S.cyl((x, 7.6, 9), .55, 18, wood)
    S.box((0, 7.6, 17.6), (80, .9, .9), wood)
    S.box((-21, 6, 2.2), (5.6, 3, 4.4), st); S.box((-21, 4.6, 1.3), (3.2, .6, 2.2), S.mat('soot', (.01, .008, .006), 1)); S.box((-21, 4.4, .5), (2.4, .5, .7), S.mat('fire', (0, 0, 0), 1, Emission_Color=(1, .28, .05, 1), Emission_Strength=5.))   # hearth
    S.floor(gx - 9, gx + 9, -8, 7, .03, S.imat(carpet('5a1a1e', '1e2a3a', 'b89a5a', '1c1512', 'geo'), .95, bump=.2)); weapons(S, gx + 7.5, 9, 11.5); weapons(S, gx - 7.5, 9, 11.5, 1.4)
    S.box((gx, 3.4, .5), (7, 3.4, 1.), wood, .08); S.cushion((gx, 3.4, 1.15), (2.6, 1.4, .35), '5a1a1e')
    group(S, gx, 'r_ava', ('p_dg_06', 'p_dg_09', 'p_dg_01', 'p_dg_13'), 3.2, 1.2)
    S.key(gx, 38000, (1, .62, .32), (-19, 2, 3.5), 5, fill=.04); S.area((-11.5, 6, 12), (gx - 4, 0, 3), 9000, 4, (.75, .85, 1))


def circassian(S):
    """Kabarda, Circassia, Chechnya: the guest house, a council of elders."""
    gx = S.vw * .13; S.floor(-40, 40, -30, 12, 0, S.plaster(lin('7a6a52'))); S.wall(-40, 40, 9, 0, 30, S.plaster(lin('6a6252'), .15)); wood = S.wood(lin('4a3220'))
    for x in np.arange(-24, 36, 7.5): S.cyl((x, 8.7, 8.5), .32, 17, wood)
    S.box((0, 8.6, 16.6), (80, .6, .7), wood); S.box((0, 8.6, 4.2), (80, .4, .4), wood)
    S.cyl((-15, 5.5, .5), 3.2, 1., S.stone(lin('5a544c'), .3)); S.cyl((-15, 5.5, 1.1), 2., .5, S.mat('fire', (0, 0, 0), 1, Emission_Color=(1, .3, .06, 1), Emission_Strength=3.)); steel = S.mat('iron', lin('2a2a2a'), .5, Metallic=1.)
    S.cyl((-15, 5.5, 10), .06, 13, steel); S.cyl((-15, 5.5, 3.4), .9, 1.2, steel, r2=1.1)   # the hearth chain and cauldron
    S.floor(gx - 9, gx + 10, -8, 7, .03, S.imat(carpet('8a8070', '3a3028', '6a2a1e', '2a221c', 'felt'), .95, bump=.2)); weapons(S, gx + 2, 9, 11.5, 1.5); S.box((gx - 6, 8.7, 10.5), (.25, .2, 7), wood, rot=0); S.box((gx + 9, 8.7, 10.5), (4.5, .15, 5.5), S.imat(carpet('5a1a1e', '1e2a3a', 'b89a5a', '1c1512', 'kilim'), .95))
    S.cyl((gx - .2, -3.6, .9), 1.5, .14, wood); [S.cyl((gx - .2 + 1.1 * math.cos(a), -3.6 + 1.1 * math.sin(a), .45), .08, .9, wood) for a in (0, 2.1, 4.2)]; S.cyl((gx - .2, -3.6, 1.15), .5, .35, S.mat('bowl', lin('8a5a2a'), .5))
    S.box((gx, 3.2, .35), (7, 3.6, .7), wood, .08); group(S, gx, 'r_kab', ('p_nc_04', 'p_nc_06', 'p_nc_10', 'p_nc_02'), 3., .9)
    S.key(gx, 34000, (1, .62, .32), (-14, 2, 3.2), 5, fill=.06)


def steppe(S):
    """Nogai and Kalmyk: a great felt tent."""
    gx = S.vw * .13; S.floor(-40, 40, -30, 12, 0, S.plaster(lin('8a7a5a'))); lat = S.imat(lattice(), .9, bump=.3, tint=(.5, .46, .42)); S.wall(-8, 40, 9, 0, 9, lat, (4, 1)); felt = S.plaster(lin('5a5040'), .15); S.wall(-8, 40, 9.05, 9, 30, felt)
    S.wall(-60, -8, 30, -2, 30, S.imat(landscape('8a94a4', 'e8c8a0', '6a6a42', '8a8a8a'), 1, emit=1.1)); red = S.mat('pole', lin('5a1c14'), .6)
    for i in range(14):   # roof poles
        x = -6 + i * 3.4; o = S.cyl((x + (8 - x) * .2, 7.2, 16.4), .16, 9, red); o.rotation_euler = (math.radians(-42), math.radians((x - 8) * 1.4), 0)   # above and behind the heads
    S.box((-8.4, 8.5, 6.5), (.7, .7, 13), red); S.quad([(-8.2, 8.6, 0), (-8.2, 8.6, 13), (-11.5, 5, 13), (-13, 7, 0)], S.imat(carpet('8a2a1e', 'c8a050', '1e2e4e', '2a1a14', 'felt'), .9), (1, 1))
    S.floor(gx - 10, gx + 11, -9, 8, .03, S.imat(carpet('8a2a1e', 'd8c8a0', '1e3a4a', '2a1a14', 'felt'), .95, bump=.2)); wood = S.wood(lin('6a3a20'))
    S.box((gx + 9.5, 7, 1.5), (5, 2.4, 3), S.imat(dress.brocade('8a2a1e', 'c9a24a', '1e4854'), .6), .08); S.box((gx + 9.5, 7, 3.6), (3.6, 1.8, 1.2), S.imat(carpet('1e3a4a', '8a2a1e', 'c8a050', '2a1a14', 'kilim'), .9), .2)
    iron = S.mat('iron', lin('2a2a2a'), .5, Metallic=1.); S.cyl((-3.5, -1, 1.4), 1.2, 1.3, iron, r2=1.5)
    for a in (0, 2.1, 4.2): o = S.cyl((-3.5 + .9 * math.cos(a), -1 + .9 * math.sin(a), 1.2), .07, 2.6, iron)
    S.ball((-3.5, -1, .3), .9, S.mat('fire', (0, 0, 0), 1, Emission_Color=(1, .4, .1, 1), Emission_Strength=8.), (1, 1, .3))
    S.cushion((gx, 5.2, 1.), (3., .8, 1.1), '1e3a4a')
    S.box((gx, 3.2, .3), (7.4, 4, .6), S.imat(carpet('1e3a4a', '8a2a1e', 'c8a050', '2a1a14', 'felt'), .9), .15); group(S, gx, 'r_nog', ('p_st_04', 'p_st_01', 'p_st_06', 'p_st_08'), 3., .8)
    S.key(gx, 46000, (1, .8, .58), (-22, -4, 7)); S.point((-3.5, -1.6, 1.6), 1500, (1, .5, .2), 1.)


def kurd(S):
    """Ardalan: the hall at Sanandaj, the Vali and the chiefs of the tribes, carpets everywhere."""
    gx = S.vw * .13; S.floor(-40, 40, -30, 12, 0, S.mat('tile', lin('8a6a4a'), .5)); wallp = S.plaster(lin('6a5e48'), .12); S.wall(-40, 40, 9, 0, 30, wallp); dark = S.mat('niche', lin('3a2a22'), .9)
    for x in (-22, -14.5, -7): S.arch(x, 8.95, 2.5, 5, 12.5, S.plaster(lin('54493a'), .1)); S.arch(x, 8.9, 3.2, 3.6, 10.6, S.imat(shebeke(), .3, emit=1.6) if x == -14.5 else dark)
    S.wall(1, 13, 8.9, 3.2, 14.5, S.imat(carpet('7a1c20', '1e2e4e', 'd8b060', '1c1512', 'geo'), .95, bump=.2, tint=(.5, .5, .5))); S.wall(15, 25, 8.9, 3.2, 14.5, S.imat(carpet('1e2e4e', '8a2a1e', 'd8b060', '1c1512', 'kilim'), .95, bump=.2, tint=(.45, .45, .45))); S.wall(-40, 40, 8.92, 16.5, 18.2, S.imat(dress.brocade('2a4a34', 'c9a24a', '7a1c24'), .8), (12, .4))
    S.floor(-5, 22, -9, 8, .03, S.imat(carpet('8a2a1e', '1e2e4e', 'd8b060', '1c1512', 'geo'), .95, bump=.2)); S.floor(-18, -6.5, -7, 5, .03, S.imat(carpet('1e2e4e', '8a2a1e', 'c8b890', '1c1512', 'medallion'), .95))
    S.box((gx, 4.4, .4), (9, 5, .8), S.imat(carpet('2a4a34', '8a2a1e', 'd8b060', '1c1512', 'kilim'), .9), .1); S.cushion((gx, 6.4, 2.), (3.2, .8, 1.3), '8a2a1e'); S.cushion((gx - 3.2, 5, 1.3), (.8, 1.5, .7), '1e2e4e', 15); S.cushion((gx + 3.2, 5, 1.3), (.8, 1.5, .7), 'b08a3a', -15)
    group(S, gx, 'r_adl', ('p_ku_04', 'p_ku_01', 'p_ku_06', 'p_ku_02'), 4., .9)
    brass = S.mat('brass', lin('b88a3a'), .35, Metallic=.9); S.cyl((gx + 1.5, -4.4, .25), 1.4, .12, brass); S.cyl((gx + 1.2, -4.4, .9), .3, 1.2, brass, r2=.12)
    S.key(gx, 50000, (1, .8, .56), (-16, 1, 8))


def georgian(S):
    """Kartli-Kakheti, Imereti, Mingrelia, Abkhazia: throne hall, princes, clergy, cross and vine."""
    gx = S.vw * .13; st = S.stone(lin('8a8070'), .2); S.floor(-50, 50, -30, 14, 0, S.stone(lin('7a7060'), .12)); S.wall(-50, 50, 11, 0, 36, S.plaster(lin('5a5042'), .18)); gilt = S.mat('gilt', lin('c8973a'), .3, Metallic=.95)
    for x in (-27, -15, -3):   # arcade on the left with one window of daylight
        S.cyl((x - 6, 9.6, 8), .9, 16, st); S.arch(x, 10.9, 0, 9.6, 19, S.mat('recess', lin('4a4238'), .9) if x != -15 else S.imat(landscape('8a94a4', 'e8c8a0', '4a5a3a', '7a8a8a'), 1, emit=.42))
    S.cyl((3, 9.6, 8), .9, 16, st); vine = S.imat(dress.brocade('b8a888', '2a4a34', '7a1c24'), .85, tint=(.55, .52, .48)); S.wall(-50, 50, 10.9, 20, 23, vine, (16, .5)); S.wall(4, 50, 10.9, 0, 4.2, S.imat(dress.brocade('5c0a16', 'cd963c', 'f0d796'), .85), (9, .7))
    S.box((gx, 8.5, 17.4), (.55, .3, 4.6), gilt); S.box((gx, 8.5, 18.2), (2.6, .3, .55), gilt)   # the cross over the throne
    wood = S.wood(lin('4a2a1a')); S.box((gx, 6.2, .5), (11, 7, 1.), S.imat(carpet('7a1c20', '1e2e4e', 'c8a050', '2a1a14', 'kilim'), .9), .1)
    S.box((gx, 7.2, 3.2), (5.6, 4.2, 4.4), wood, .12); S.box((gx, 9, 9.5), (5.6, .7, 9), wood, .12); S.arch(gx, 8.6, 5.6, 4.6, 8, S.imat(dress.brocade('5c0a16', 'cd963c', 'f0d796'), .7)); S.ball((gx - 2.8, 9, 14.3), .5, gilt); S.ball((gx + 2.8, 9, 14.3), .5, gilt)
    for s in (-1, 1): S.box((gx + s * 2.9, 6.6, 6.2), (.5, 3.6, .5), gilt, .1)
    S.floor(gx - 5, gx + 5, -12, 3, .03, S.imat(carpet('7a1c20', '1e2e4e', 'c8a050', '2a1a14'), .9, bump=.15))
    group(S, gx, 'r_ime', ('p_ge_05', 'p_ge_12', 'p_ge_03', 'p_ge_10', 'p_ge_01'), 5.6, 1.2, 1.12, 'chair', 'stand')
    S.key(gx, 120000, (1, .86, .68), (-24, -2, 14), 10, aim=(0, 2, 8))


def russian(S):
    """Russia: not the Empress's court but the study of a governor-general: map, papers, officers."""
    gx = S.vw * .13; S.floor(-50, 50, -30, 14, 0, S.wood(lin('6a4a2a'))); S.wall(-50, 50, 11, 0, 36, S.plaster(lin('2a362c'), .1)); wood = S.wood(lin('4a2a1a')); S.wall(-50, 50, 10.9, 0, 5, wood, (1, 1)); S.box((0, 10.7, 5.1), (100, .4, .4), wood)
    S.wall(-22, -9, 10.9, 4.5, 21, S.imat(landscape('8a9ab0', 'd8d4cc', '5a6a5a', '8a9098'), 1, emit=.42))   # tall window
    for x in (-22.3, -15.5, -8.7): S.box((x, 10.6, 12.7), (.5, .4, 17), S.mat('frame', lin('d8d0c0'), .6))
    for z in (4.5, 10, 15.5, 21): S.box((-15.5, 10.6, z), (14, .4, .45), S.mat('frame', lin('d8d0c0'), .6))
    cur = S.imat(stripes('5a1a1e', '4a1418', '6a2228', 9), .9, bump=.6); S.quad([(-26, 10.3, 0), (-22, 10.3, 0), (-22.5, 10.3, 24), (-27, 10.3, 24)], cur); S.quad([(-9, 10.3, 0), (-5.5, 10.3, 0), (-5, 10.3, 24), (-8.5, 10.3, 24)], cur)
    S.wall(gx - 2, gx + 14, 10.45, 8, 19, S.imat(wallmap(), .8, emit=.08, tint=(.8, .76, .68))); S.box((gx + 6, 10.75, 13.5), (16.8, .3, 11.8), wood); S.point((gx + 6, 6, 15), 700, (1, .9, .75), 2)
    S.box((-1, 9.6, 9), (4.5, 2, 18), wood, .1)   # bookcase
    for z in (3, 6.5, 10, 13.5): S.box((-1, 8.5, z), (3.8, .3, 2.6), S.imat(stripes('5a2a1e', '2a3a2a', 'b89a5a', 11), .7))
    cloth = S.mat('baize', lin('1e4a34'), .9); S.box((gx, -1.2, 2.6), (11, 4.6, 5.2), wood, .1); S.box((gx, -1.2, 5.25), (11.3, 4.9, .15), cloth)   # the desk
    paper = S.mat('paper', (.88, .84, .74), .9)
    for dx, dy, r in ((-2.6, -1.6, 12), (.4, -1.2, -8), (2.8, -2., 25), (-.6, -2.6, 40)): S.box((gx + dx, dy - .4, 5.36), (1.7, 1.2, .03), paper, rot=r)
    brass = S.mat('brass', lin('b88a3a'), .35, Metallic=.9); S.cyl((gx + 4.2, -.6, 6), .12, 1.3, brass); S.cyl((gx + 4.2, -.6, 7.2), .1, 1.2, S.mat('wax', (.9, .88, .8), .6)); S.point((gx + 4.2, -.9, 8.2), 500, (1, .7, .35), .2); S.ball((gx - 4.2, -.4, 6.3), .9, S.mat('globe', lin('5a7a8a'), .4)); S.cyl((gx - 4.2, -.4, 5.6), .5, .4, brass)
    eu = dict(dress=dict(legs=True, belt=0)); own = dict(wig=False, head='mid', hcurl=.03)
    S.box((gx, 5., 5.6), (5.4, .6, 11.2), wood, .12); S.box((gx, 4.85, 9.2), (4.4, .5, 3.4), S.mat('seat', lin('5a1a1e'), .7), .2)   # the chair back behind his shoulders
    group(S, gx, 'r_rus', ('p_ru_08', 'p_ru_01', 'p_ru_02', 'p_ru_03'), 3.4, -2.6, 1.2, 'chair', 'stand', rover=dict(dress=dict(belt=0)),
          over={'*': eu, 'p_ru_01': dict(dress=dict(legs=True, belt=0), hair=dict(own, hc='5a4030')), 'p_ru_03': dict(dress=dict(legs=True, belt=0, coat='24364a'), hat=dict(k='tricorne', c='141210', z=.52, lace='c9a24a'), hair=dict(own, hc='2a2018'))})
    S.key(gx, 110000, (.92, .93, 1), (-18, 3, 13), 9, fill=.05, aim=(0, 0, 8))


def ottoman(S):
    """The reception room of the pasha at Erzurum: tiles, a low divan under the windows."""
    gx = S.vw * .13; S.floor(-40, 40, -30, 12, 0, S.wood(lin('7a5a3a'))); tile = S.imat(dress.brocade('1e4a8a', 'e8e4d8', '2a9a9a'), .35, tint=(.5, .5, .52)); S.wall(-40, 40, 9, 0, 11, tile, (14, 2)); S.wall(-40, 40, 9, 11, 30, S.plaster(lin('6a6456'), .1))
    lat = S.imat(shebeke(), .3, emit=1.4, tint=(1, .95, .8))
    for x in (-21, -13, -5): S.arch(x, 8.95, 5.5, 5.4, 11, S.wood(lin('4a2e18'))); S.arch(x, 8.9, 6, 4.4, 9.8, S.imat(landscape('8a94a4', 'e8c8a0', '5a5a48', '8a8490'), 1, emit=.42) if x != -13 else lat)
    S.wall(-40, 40, 8.9, 17.6, 18.8, S.imat(dress.brocade('e8e4d8', '1e4a8a', '8a2a1e'), .5, tint=(.6, .6, .6)), (16, .3))
    S.box((6, 6.4, .9), (70, 5, 1.8), S.imat(stripes('7a1c24', 'c8a050', '1e3a5a', 22), .9), .15)   # the divan runs along the wall
    for x in np.arange(-26, 36, 4.4): S.cushion((x, 8.1, 3.1), (1.9, .6, 1.3), ['7a1c24', '1e3a5a', '2a5a3a', 'b08a3a'][int(x * 7) % 4])
    S.floor(-8, 24, -10, 3.6, .03, S.imat(carpet('7a1c20', '1e2e4e', 'c8a050', '2a1a14'), .9, bump=.15)); brass = S.mat('brass', lin('b88a3a'), .3, Metallic=.95)
    S.cyl((-2.5, -2.5, 1.2), 1.7, .5, brass, r2=2.2); S.cyl((-2.5, -2.5, .5), .5, 1., brass); S.cyl((-2.5, -2.5, 1.55), 1.5, .1, S.mat('fire', (0, 0, 0), 1, Emission_Color=(1, .35, .08, 1), Emission_Strength=6.))   # brazier
    S.man('r_ott', gx, 5.8, 0, 'sit', 1.9, scale=1.1); S.man('p_ot_02', gx + 6., 5.8, -26, 'sit', 1.9, turn=.4); S.man('p_ot_04', gx - 5.4, .6, 36, 'sit', turn=.4); S.man('p_ot_06', gx - 7.8, -3.8, 58, 'sit', turn=.4); S.man('p_ot_01', gx + 8.4, -2.6, -52, 'sit', turn=.4)
    S.key(gx, 36000, (1, .84, .62), (-15, 2, 10), aim=(0, 3, 5))


STYLES = {'nomad': nomad, 'palace': palace, 'persian': persian, 'highland': highland, 'circassian': circassian, 'steppe': steppe, 'kurd': kurd, 'georgian': georgian, 'russian': russian, 'ottoman': ottoman}
VIEW = {'persian': dict(vw=58., zc=.42), 'georgian': dict(vw=58., zc=.42), 'russian': dict(vw=56., zc=.42), 'ottoman': dict(vw=48.)}


WY = {'persian': 11, 'georgian': 11, 'russian': 11}


def build(style, q='hi', cfg=None, name=None, limit=110_000):
    t = time.time(); S = Scene(**VIEW.get(style, {})); S.cfg = dict(cfg or {}); S.cfg.setdefault('wy', WY.get(style, 9)); STYLES[style](S); d = os.path.join(WS, 'scenes'); os.makedirs(d, exist_ok=True); name = name or style
    png = os.path.join(d, name + ('_lo' if q == 'lo' else '') + '.png'); S.render(png, q)
    im = finish(png, os.path.join(OUT, 'court_%s.jpg' % name) if q == 'hi' else os.path.join(d, name + '_lo.jpg'), limit=limit); print('SCENE %s %.0fs' % (name, time.time() - t), flush=True); return im


if __name__ == '__main__':
    a = sys.argv[1:]; q = 'lo' if 'lo' in a else 'hi'; a = [x for x in a if x not in ('lo', 'hi')]; child = bool(os.environ.get('KHAN_CHILD'))   # a child process renders exactly one scene and never starts another
    import realms
    names = (list(STYLES) if a[0] == 'all' else list(realms.REALMS) if a[0] == 'realms' else a)
    if child: names = names[:1]
    if len(names) > 1 and not child:   # one process per scene
        import subprocess
        for n_ in names:
            if a[0] == 'realms' and os.path.exists(os.path.join(OUT, 'court_%s.jpg' % n_)) and q == 'hi' and not os.environ.get('FORCE'): continue
            r = subprocess.run(['nice', '-n', '15', sys.executable, os.path.abspath(__file__), n_, q], capture_output=True, text=True, env=dict(os.environ, KHAN_CHILD='1')); print(([l for l in r.stdout.splitlines() if l.startswith('SCENE')] or ['FAIL ' + n_ + ' ' + r.stderr.strip()[-700:]])[0], flush=True)
    elif names[0] in STYLES: build(names[0], q)
    else: st, cfg = realms.config(names[0]); build(st, q, cfg, names[0], 90_000)
