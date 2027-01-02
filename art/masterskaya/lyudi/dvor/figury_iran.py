"""Фигуры в нишах айвана: наша же модель человека, снятая плоским светом и записанная по стене под старым лаком. Не портреты: вельможи при дворе, как в росписях Чехель-Сотуна.
python3 figury_iran.py            # рендер 2 фигур (через heavy.sh) и запись art/iran/fig1.png, fig2.png
python3 figury_iran.py stena      # только запись по готовым рендерам, секунды"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../art'))
A = sys.argv[:]; HERE_ = os.path.dirname(os.path.abspath(__file__)) + '/'; OUT = HERE_ + '../../art/iran/'; WHO = (('general', 'fig1', .30), ('poet', 'fig2', -.30)); W, H = 560, 1120
if 'stena' not in A:
    sys.argv = ['x']; os.environ.setdefault('DRAFT', '1')
    from lyudi_iran import *
    import lyudi_iran as LI
    _sp = LI.spec; DR = {'general': dict(coat='3f6a5c', robe='b8863a', sash='8e2a26', hat=dict(k='turban', c='d8ccb0', top='9a1e22', t=8), uzor=('vetka', 1.3, ['d8ac50', '1c3a30'])), 'poet': dict(coat='8e3226', robe='d6c090', sash='2f4a78', uzor=('gvozdika', 1.3, ['e8c070', '4a1810', '2f4a3a', 'f0dca0', 'd8b45a'], .1, .6))}   # те же позы, другие люди и платье: на стене не двойники двора
    def spec(n): c = _sp(n); c.update(DR.get(n, {})); c['hair'] = dict(c['hair'], len=.0 if n == 'poet' else .6, beard=0 if n == 'poet' else 1) if n == 'poet' else dict(c['hair'], len=.7); return c
    LI.LB.spec = LI.court.spec = spec
    for n, f, yaw in WHO:
        bpy.ops.wm.read_factory_settings(use_empty=True); r, b, M, o = build(n); r.rotation_euler = (0, 0, yaw); bpy.context.view_layer.update(); sc = bpy.context.scene
        P = np.array([x.matrix_world @ Vector(v) for x in D.objects if x.type == 'MESH' for v in x.bound_box]); lo, hi = P.min(0), P.max(0); fz = r['floor']; top = hi[2]
        wd = D.worlds.new('w'); sc.world = wd; wd.use_nodes = True; q = wd.node_tree.nodes['Background'].inputs; q[0].default_value = (1, .93, .82, 1); q[1].default_value = .75
        l = D.lights.new('s', 'SUN'); l.energy = 1.6; l.angle = .6; l.color = (1, .9, .74); x = D.objects.new('s', l); sc.collection.objects.link(x); x.rotation_euler = (.75, -.5, 0)
        c = D.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = (top - fz) * 1.16; x = D.objects.new('c', c); sc.collection.objects.link(x); x.location = (0, -60, (top + fz) / 2 + .02 * (top - fz)); x.rotation_euler = (math.pi / 2, 0, 0); c.clip_end = 300; sc.camera = x
        sc.render.engine = 'CYCLES'; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 12; sc.render.film_transparent = True; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.view_settings.view_transform = 'AgX'; sc.render.image_settings.color_mode = 'RGBA'
        sc.render.filepath = OUT + f + '_r.png'; bpy.ops.render.render(write_still=True); print('ФИГУРА', n, flush=True)
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
src = open(HERE_ + '../../art/tex_iran.py').read(); N = {'__file__': os.path.abspath(HERE_ + '../../art/tex_iran.py')}; i = src.index('def figura('); head = src[:i]
import re
head = re.sub(r'(?m)^(pismo|carpet|stena)\(.*\)$', '', head)
exec(compile(head, 'tex', 'exec'), N)
def na_stenu(f, seed, sky, low):
    r = Image.open(OUT + f + '_r.png').convert('RGBA'); al = np.asarray(r.getchannel('A').filter(ImageFilter.GaussianBlur(1.2))).astype(float) / 255
    bg = Image.new('RGB', (W, H), sky); d = ImageDraw.Draw(bg)
    for i in range(12): N['cvet'](d, 70 + (i % 3) * 210 + (i // 3 % 2) * 60, 80 + (i // 3) * 200, 26, i % 3, -1.57)
    d.rectangle((0, int(H * .84), W, H), fill=low)
    for i in range(26): x = (i * 97) % W; y = H * .86 + (i * 53) % int(H * .12); d.line([(x, y), (x - 5, y - 20)], fill=tuple(int(c * 1.35) for c in low), width=3); d.ellipse([x - 9, y - 28, x + 1, y - 18], fill=(150, 66, 40))
    im = r.convert('RGB').filter(ImageFilter.ModeFilter(7)).filter(ImageFilter.SMOOTH_MORE); a = np.asarray(im).astype(float); g = a.mean(2, keepdims=True); q = np.round(g / 26) * 26   # тон ложится слоями, как темпера
    a = a * (.45 + .55 * q / np.maximum(g, 1)); e = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(1)).filter(ImageFilter.FIND_EDGES)).astype(float) / 255; a = a * (1 - np.clip(e * 2.2, 0, .55))[..., None]
    ed = np.clip(np.hypot(*np.gradient(al)) * 5, 0, 1)[..., None]; o = np.asarray(bg).astype(float) * (1 - al[..., None]) + a * al[..., None]; o = o * (1 - ed * .75) + np.array((48, 30, 20)) * ed * .75
    o = o * .74 + np.array((138, 98, 46)) * .26; o = o * .86   # пожелтевший лак
    R = np.random.RandomState(seed); cr = Image.new('L', (W, H), 0); dc = ImageDraw.Draw(cr)   # кракелюр и осыпи
    for _ in range(150):
        x, y = R.rand() * W, R.rand() * H; t = R.rand() * 6.28; P = [(x, y)]
        for _ in range(R.randint(4, 12)): t += R.normal(0, .6); x += 11 * np.cos(t); y += 11 * np.sin(t); P.append((x, y))
        dc.line(P, fill=int(R.randint(50, 120)), width=1)
    c = np.asarray(cr).astype(float)[..., None] / 255; o = o * (1 - c) + np.array((54, 38, 26)) * c; s = np.asarray(Image.fromarray((R.rand(H // 26, W // 26) * 255).astype('uint8')).resize((W, H), Image.BICUBIC)).astype(float)[..., None]; k = np.clip((s - 240) / 12, 0, .45); o = o * (1 - k) + np.array((120, 98, 66)) * k
    N['sostar'](Image.fromarray(np.clip(o, 0, 255).astype('uint8')), seed, .4).save(OUT + f + '.png')
na_stenu('fig1', 11, (112, 96, 58), (62, 66, 40)); na_stenu('fig2', 12, (112, 96, 58), (62, 66, 40)); print('НИШИ')
