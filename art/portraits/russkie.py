"""ART-45. Русские начальники 1802-1830 без париков. Знание: znaniya/namestnik.md, «Одежда по годам».
KHAN_WS=../ws python russkie.py r_rus_2 [lo] ; серая проба: ser.py russkie r_rus_2 g_rus_1 ; карточки: russkie.py --card"""
import sys, os, time, hashlib, json
import numpy as np
import molodye53 as M5
from masters import HERE
from praviteli37 import OT, ROV
BRIT = dict(len=0, side=0, mo=0, wig=False, head='short')
M_ = dict(_replace=True, k='mundir', v4=1, shirt='1b3426', cravat=0, stoyka=0, stgap=.17, stz=7.06, btop=6.3, gold='a97c30')
# id: ((народ, лицо, лет, нрав, черты, правки, роль), свои: P мимика и веки, gaze взгляд, brow бровь, tint фон, bak бакенбарды, galun шитьё воротника; годы
N = {
 # начальник с 1802: сухой статский ум в мундире. Вытянутое лицо, высокий лоб с залысинами, прямой тонкий нос, светлые открытые глаза, дуги бровей, поджатая полуулыбка; серебряные волосы начёсаны на виски; зелёный воротник в золотом галуне
 'r_rus_2': (('ru', 2, 56, 'sly', dict(hoval=.5, hinv=.35, ngreek=.6, nnarrow=.35, fhh=.35, chprom=.3, cbone=.45, eh2=.25, earw=.3, hump=.3, nlong=.25, jaw=.2, **{'lipu-': .3, 'cvol-': .35}), dict(weight=.28, skin='d8b098', eye='blue', hat=dict(_replace=True, k='none'), hair=dict(BRIT, c='4a4038', b='4a4038', grey=.80, hgrey=.85, hc='4a4038', hdens=1.9, hlen=(.16, .34), hcurl=.020, recede=.10, hedge=.6, chelka=1, stubble=.06), dress=dict(M_, coat='1d3628', stc='1c3226', thick=0), pose=dict(yaw=-17, cam=-2, pitch=3, roll=2, bot=2.6)), 'ruler'),
   dict(P={**OT(.22), 'X:eyebrows-right-up': .25, 'X:mouth-compression': .2, 'X:mouth-corner-puller': .08, 'mouth/mouth-angles-up': .1}, gaze=(0, 0, .5), brow=dict(z=.165, arch=.060, pik=1.2, tilt=.0, lift=-.01, thick=1.1, len=1.3, x0=.11, x1=.52), tint=(74, 50, 46), bak=dict(niz=.30, ln=(.05, .12), n=4200), pryad=dict(n=230, ln=(.20, .36), vpered=1., vih=.25, hi=.05), galun=1), (1802, 1899)),
 # генерал: широкое обветренное лицо, нос картошкой вздёрнут, ямка на подбородке, прищур со смешинкой вбок, густые брови; тёмно-русые кудри, пышные бакенбарды; красный воротник, дубовые листья, густые эполеты
 'g_rus_1': (('ru', 3, 43, 'merry', dict(hsquare=.6, hwide=.35, jaw=.3, chw=.5, chcleft=.55, nvol=.6, nshort=.35, nup=.35, nwide=.3, cvol=.35, nkw=.5, lipl=.3), dict(weight=.62, muscle=1., skin='c08c6c', eye='brown', hat=dict(_replace=True, k='none'), hair=dict(BRIT, c='38241a', b='2c1c14', grey=.06, hc='38241a', hdens=1.9, hlen=(.16, .36), hcurl=.055, recede=.0, hedge=.5, stubble=.22), dress=dict(M_, coat='1a3325', stc='8a1c1e', oak=1, thick=1), pose=dict(yaw=16, cam=2, pitch=3, roll=-4, bot=2.6)), 'general'),
   dict(P={**OT(.06), **ROV, 'X:mouth-corner-puller': .32, 'mouth/mouth-angles-up': .6, 'LR:cheek/cheek-trans-up': .25}, gaze=(-3.0, 0, .4), brow=dict(z=.135, arch=.055, pik=1.5, tilt=.012, lift=.0, thick=1.2, len=1.2, x0=.11, x1=.54), tint=(50, 66, 78), bak=dict(niz=.06, ln=(.06, .17), n=9000, curl=.02), pryad=dict(n=210, ln=(.24, .42), vpered=.35, vih=1., hi=.10), aksel=1), (1802, 1899)),
}


def spec_of(pid):
    M5.N[pid] = N[pid][:2]; C = M5.spec_of(pid); h = N[pid][0][5]['hair']; C['hair'].update(h); C['bak'] = N[pid][1]['bak']; C['pryad'] = N[pid][1]['pryad']; C['galun'] = N[pid][1].get('galun'); C['aksel'] = N[pid][1].get('aksel'); C['hair']['head'] = 'none'; C['texage'] = .5 if pid == 'r_rus_2' else .3; return C


def chelovek(C, seed):   # khan.Man и два своих дела: бакенбарды и галун по воротнику
    import khan
    from khan import sm

    class Man(khan.Man):
        def do_hair(self):
            super().do_hair(); self.pryadi(); b = self.C['bak']; ez, nz, mz = self.ez, self.nz, self.mz; z0 = mz + b['niz']; rng = self.rng

            def w(q, _):   # полоса перед ухом, книзу шире и вперёд, край рваный
                x = abs(q[:, 0]); y = q[:, 1]; z = q[:, 2]; u = sm(ez + .1, z0, z); fe = -.72 - .20 * u * min(1, (ez - z0) / .5) + .03 * np.sin(z * 19 + self.seed)
                return (x > .45) * sm(fe - .07, fe + .13, y) * sm(-.44, -.54, y) * sm(z0 - .10, z0 + .16, z) * sm(ez + .34, ez + .18, z)
            pt, no = self.sample(w, b['n']); d = no * .35 + np.array([0, -.28, -.85])
            hm = self.hairmat('bak', khan.lin(self.C['hair']['hc']), .3, self.C['hair'].get('hgrey', self.C['hair']['grey']))
            self.hairs('bak', pt - no * .003, d, rng.uniform(*b['ln'], len(pt)), 8, .0022, hm, curl=b.get('curl', .008) * np.ones(len(pt)), grav=.1, jit=.16, tip=.12)

        def pryadi(self):   # короткая стрижка прядями: у каждой свой конец, волосы сходятся к нему, между прядями тень
            H = self.C['hair']; q_ = self.C['pryad']; rng = self.rng; ez = self.ez; cy = self.hcy; rec = H.get('recede', 0)

            def scalp(q, _):
                y = q[:, 1]; z = q[:, 2]; x = abs(q[:, 0]); el = (z - (ez + .2)) / np.sqrt((x * 1.1) ** 2 + (y - cy) ** 2 + (z - (ez + .2)) ** 2 + 1e-9); az = np.arctan2(x, -(y - cy))
                hl = np.interp(az, [0, .35, .65, 1.0, 1.35, 1.75, 2.4, 3.15], [.64 + rec * .5, .68 + rec * 1.6, .58 + rec, .42, .1, -.2, -.55, -.62]) + .04 * np.sin(q[:, 0] * 17 + self.seed) + .025 * np.sin(q[:, 0] * 41)
                return sm(hl - .06, hl + .08, el) * (1 - np.exp(-(((y + .42) / .2) ** 4 + ((z - (self.nz + .24)) / .36) ** 4)))
            c, cn = self.sample(scalp, q_['n']); m = len(c); cen = np.array([0, cy, ez + .2])
            pole = np.array([.12, .45, 1.]); v = c - cen; f = np.stack([v[:, 0] * .35, -np.ones(m) * .9, -np.abs(v[:, 0]) * .9 - .15], 1) * q_['vpered'] + (v / np.linalg.norm(v, axis=1)[:, None] - pole * .6) * (1 - q_['vpered'])
            f += rng.normal(0, .55 * q_['vih'] + .12, (m, 3)); f -= (f * cn).sum(1)[:, None] * cn; f /= np.linalg.norm(f, axis=1)[:, None] + 1e-9
            L = rng.uniform(*q_['ln'], m); tip = c + f * L[:, None] + cn * (q_['hi'] + rng.uniform(0, .07, m))[:, None]
            pt, no = self.sample(scalp, 42000); from_ = ((pt[:, None] - c[None]) ** 2).sum(2).argmin(1)
            t = tip[from_] + rng.normal(0, .022, pt.shape); d = t - pt; ln = np.linalg.norm(d, axis=1); d = d / ln[:, None] + no * .45
            hm = self.hairmat('head', khan.lin(H['hc']), .35, H.get('hgrey', H['grey'])); self.hairs('scalp', pt - no * .003, d, np.clip(ln, .08, .5) * rng.uniform(.7, 1.12, len(pt)), 9, .0026, hm, curl=.006 * np.ones(len(pt)), grav=.07, jit=.07, tip=.15, freq=1.5)
            under = scalp(self.p2, None); self._tone *= 1 - .6 * under[:, None]
    import dress
    from hats import tube
    import inspect
    src = inspect.getsource(dress._mundir); a = "        m_ = C_.mean(0) + [0, 0, .05]"; b = "[q * 1.3 for q in lin(d.get('gold', 'b98f3c'))]"; assert a in src and b in src   # эполет лежит ровной плоскостью, а не седлом по плечу; бахрома золотая
    exec(src.replace(a, "        C_[:, 2] = ploskost(C_)\n" + a).replace(b, "lin('d08a30')"), dress.__dict__)

    def ploskost(C_):
        x = abs(C_[:, 0]); return np.quantile(C_[:, 2], .72) + .03 - .16 * (x - x.mean())
    dress.ploskost = ploskost
    st = {}; m0 = dress.mesh

    def mesh(name, V, *a, **k):
        if name == 'stoyka': V = np.array(V); c_ = V[:120].mean(0); e_ = V[:120] - c_; e_[:, 2] = 0; V[:120] += e_ / np.linalg.norm(e_, axis=1)[:, None] * .09 - [0, 0, .13]; st['V'] = V   # низ воротника заходит за ворот мундира
        if name == 'epol': V = np.array(V); V[40:80, 2] += .06; V[80, 2] += .08   # поле выпуклое, сукно его не пробивает
        return m0(name, V, *a, **k)
    dress.mesh = mesh; M = Man(C, seed).build(); dress.mesh = m0
    import bmesh
    b = bmesh.new(); b.from_mesh(M.me); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z < 6.74], context='VERTS'); b.to_mesh(M.me); b.free()   # шея ниже воротника не выходит сбоку из-под него
    n = 120; R_ = st['V'][:5 * n].reshape(5, n, 3); f = (np.arange(n) * 2 * np.pi / n - 1.5 * np.pi + np.pi) % (2 * np.pi) - np.pi; o_ = np.argsort(f); o_ = o_[abs(f[o_]) < 1.9]; c = R_[2].mean(0); V = []
    for k, off, up in ((0, -.02, -.10), (1, .0, 0), (2, -.02, 0), (3, .0, 0), (4, -.025, .0), (4, -.045, .05), (4, -.10, .04)):   # белый галстук в складку, чуть выше воротника
        for i in o_: p = R_[k, i].copy(); e = p - c; e[2] = 0; p += e / np.linalg.norm(e) * (off - .03 + .008 * np.sin(f[i] * 21 + k * 2)); p[2] += up + .012 * np.sin(f[i] * 9 + k); V.append(p)
    w = len(o_); o, _ = dress.mesh('galstuk', np.array(V), [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(6) for i in range(w - 1)], sub=2); o.data.materials.append(M.mat('galstuk', khan.lin('e2ddd0'), .85))
    if C.get('aksel'):   # аксельбант: витые шнуры от эполета к борту
        import bpy
        from mathutils import Vector
        co = bpy.data.objects['coat']; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); g = M.mat('aks', khan.lin('b98a38'), .45, Metallic=.75); s = -1
        for a, b_, sag, r in (((1.10, 6.62), (.42, 5.62), .55, .030), ((1.20, 6.55), (.42, 5.55), .95, .030), ((1.0, 6.66), (.44, 5.7), .25, .024)):
            P_ = []
            for t in np.linspace(0, 1, 60):
                x = s * (a[0] + (b_[0] - a[0]) * t); z = a[1] + (b_[1] - a[1]) * t - sag * 4 * t * (1 - t) * .5; h = co.evaluated_get(dg).ray_cast(Vector((x, -7, z)), Vector((0, 1, 0)))
                if h[0]: P_.append(np.array(h[1]) + [0, -.035, 0])
            for ph in (0, np.pi): tube(M, [tuple(p + r * .7 * np.array([np.cos(i * .9 + ph) * .6, -abs(np.sin(i * .9 + ph)) * .5, np.sin(i * .9 + ph)])) for i, p in enumerate(P_)], r * .75, g, rigid=None)
    if C.get('galun'):   # золотое шитьё: кайма по краю воротника, волна и бутоны между
        g = M.mat('galun', khan.lin('c49a42'), .42, Metallic=.85); gap = C['dress']['stgap']
        order = np.argsort(f)

        def at(u, k, off=.022):   # точка воротника: угол от застёжки u, высота k от 0 до 1
            i = np.interp(u, f[order], np.arange(n)); a, b_ = order[int(i)], order[min(n - 1, int(i) + 1)]; t = i - int(i); j = min(3, int(k * 4)); q = k * 4 - j
            p = (R_[j, a] * (1 - t) + R_[j, b_] * t) * (1 - q) + (R_[j + 1, a] * (1 - t) + R_[j + 1, b_] * t) * q; e = p - c; e[2] = 0; return tuple(p + e / np.linalg.norm(e) * off)
        for s in (1, -1):
            u0, u1 = s * (gap + .07), s * 2.0; U = np.linspace(u0, u1, 90)
            for k, r in ((.94, .020), (.84, .009), (.16, .014)): tube(M, [at(u, k) for u in U], r, g, rigid=None)
            tube(M, [at(u0, k) for k in np.linspace(.16, .94, 9)], .020, g, rigid=None)
            tube(M, [at(u, .5 + .20 * np.sin(abs(u - u0) * 15)) for u in U], .011, g, rigid=None)
            for i in range(9):
                u = u0 + s * (np.pi / 2 + i * np.pi) / 15
                for du, dk in ((0, 0), (.035, .05), (-.035, .05), (0, .10)): khan_ball(M, at(u + du, .5 + (-1) ** i * (-.06 - dk)), .018, g)
    return M


def khan_ball(M, p, r, g):
    from hats import ball
    ball(M, p, r, g, (1, 1, 1), None)


if __name__ == '__main__':
    from mh import WS
    import post
    if sys.argv[1] == '--card':
        from PIL import Image
        D = os.path.join(HERE, '..', '..', 'src', 'img', 'por'); mf = os.path.join(D, 'manifest.json'); E = json.load(open(mf))
        for pid in sys.argv[2:] or N:
            im = Image.open(f'{WS}/out/{pid}.jpg'); assert im.width == 720, pid; d, _, years = N[pid]; q = im.width // 160; p = os.path.join(D, pid + '.jpg')
            post.save_card(im.crop((q, q * 5 // 4, im.width - q, im.height - q * 5 // 4)), p, (300, 375), 86, 20000); print(pid, os.path.getsize(p)); nach = d[6] == 'ruler'
            m = dict(id=pid, people='ru', face=d[1] + 3, age=d[2], role=d[6], expr=d[3], ruler='rus' if nach else None, name='Commander-in-Chief in Georgia' if nach else None, **(dict(also=['Governor of Astrakhan', 'Governor of Həştərxan']) if nach else {}), years=years); i = next((i for i, x in enumerate(E) if x['id'] == pid), None)   # начальника игра находит по имени должности, генерала по годам
            if i is None: E.append(m)
            else: E[i] = m
        next(x for x in E if x['id'] == 'r_rus')['years'] = [1748, 1801]   # парик только до 1802
        json.dump(E, open(mf, 'w'), ensure_ascii=False, indent=0); sys.exit()
    pid = sys.argv[1]; C = spec_of(pid); seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16); t = time.time(); png = f'{WS}/out/{pid}.png'; lo = 'lo' in sys.argv
    M = chelovek(C, seed)
    if not lo: sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'khanates-team', 'tools')); import metal; metal.vklyuchi(M.sc)
    fc = M.shoot(png, *((360, 450, 24) if lo else (720, 900, 40)))
    post.oil(png, C['tint'], seed, C['light'].get('side', -1), fc).save(png[:-3] + 'jpg', quality=94); print('DONE %s %.0fs' % (pid, time.time() - t), flush=True)
