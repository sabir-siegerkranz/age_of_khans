"""Ночь мугама: инструменты, тканые узоры по выкройке, ночное окно, сцена. Читает pole.py (имя mugham); mugham_proba — позы без ткани.
Узоры и небо рисует tex_mugam.py."""
def perl(n='perl'): return D.materials.get(n) or mat(n, (236, 226, 206), .22, 0, .1, 60, .10, None, .1)
def _osi(x, y, z): m = Matrix.Identity(4); [setattr(m.col[i], 'xyz', Vector([float(c) for c in v])) for i, v in enumerate((x, y, z))]; return m
def tar_(dr, dt, kozh, st, zol):   # тар: корпус восьмёркой из тута, две мембраны, длинный гриф с жильными ладами, головка с колками. Ось грифа +X, лицо +Z, метры
    xs = np.r_[-.118, np.linspace(-.117, .196, 90), .197]; big = lambda x: .092 * np.sqrt(np.clip(1 - ((x + .018) / .100) ** 2, 0, 1)); sm = lambda x: .066 * np.sqrt(np.clip(1 - ((x - .135) / .0625) ** 2, 0, 1)); w = np.maximum(np.maximum(big(xs), sm(xs)), .040 * np.exp(-((xs - .078) / .04) ** 6)); w = np.convolve(np.pad(w, 3, 'edge'), np.ones(7) / 7, 'valid'); w[[0, -1]] = .002; dp = w * 1.02 + .012 * (w > .01)
    t = np.linspace(0, math.pi, 40); P = np.stack([np.repeat(xs[:, None], 40, 1), w[:, None] * np.cos(t), -dp[:, None] * np.sin(t) ** .85], -1); setka('tar', P, dr, None, False); k = np.linspace(-1, 1, 20); setka('tar', np.stack([np.repeat(xs[:, None], 20, 1), w[:, None] * k, np.zeros((len(xs), 20))], -1), dr, None, False)
    for c, a, b in ((-.018, .084, .078), (.137, .050, .053)): u = np.linspace(0, 2 * math.pi, 73)[:-1]; R = np.array([0, .5, .92, 1.]); setka('kozh', np.stack([c + a * R[:, None] * np.cos(u), b * R[:, None] * np.sin(u), np.repeat(np.array([.0035, .0035, .003, .0005])[:, None], 72, 1)], -1), kozh); curve([(c + a * math.cos(q), b * math.sin(q), .002) for q in u[::3]], .0022, perl(), True)
    for s in (1, -1): curve([(x, s * (v + .0002), -.001) for x, v in zip(xs[2:-2:4], w[2:-2:4])], .0018, zol)   # латунная нить по ребру
    o = box(.17, -.0185, -.030, .665, .0185, .008, dt, .006); [box(.20 + .0, s * .0172 - .0011, .0076, .66, s * .0172 + .0011, .0092, perl()) for s in (1, -1)]; L_ = .70
    for i in range(20): x = .665 - L_ * (1 - 2 ** (-(i + 1) / 15)); [ring(x, 0, -.011, .0200, .0008, kozh, (0, math.pi / 2, 0), 1.02) for _ in (0,)] if x > .215 else None
    for x in (.30, .40, .50, .60): sph(x, 0, .0083, .0045, perl(), .3)
    box(.660, -.021, -.040, .700, .021, .014, dt, .006); box(.695, -.027, -.046, .805, .027, .002, dr, .008); lathe([(0, 0), (.020, .002), (.026, .014), (.016, .028), (.006, .040), (0, .044)], .803, 0, -.022, dt).rotation_euler = (0, math.pi / 2, 0); box(.664, -.019, .008, .668, .019, .0125, perl())
    for i in range(4):
        x = .712 + i * .025
        for s in (1, -1): rod((x, s * .026, -.022), (x, s * .052, -.022), .0032, dt, .0042); sph(x, s * .058, -.022, .0082, perl() if i % 2 else dr, .8)
    box(-.052, -.026, .004, -.047, .026, .0125, perl(), .001)
    for i in range(6): y = (i - 2.5) * .0052; curve([(-.112, y * .6, .003), (-.050, y * 1.4, .0135), (.30, y * 1.15, .0135), (.666, y, .0135)], .00052, zol if i % 2 else st).data.splines[0].type = 'POLY'; rod((.668, y, .0125), (.712 + (i % 4) * .025, .018 * (1 if i % 2 else -1), .002), .0005, st)
    dn = Vector((-.50, -.85, -.12)).normalized(); k0 = Vector((.79, -.028, -.022)); q_ = k0 + dn * .07; curve([tuple(k0), tuple(k0 + dn * .03 + Vector((.006, 0, 0))), tuple(q_)], .0022, zol); sph(*q_, .0095, zol); X1 = dn.orthogonal().normalized(); X2 = dn.cross(X1)
    [curve([tuple(q_), tuple(q_ + dn * .045 + (X1 * math.cos(a) + X2 * math.sin(a)) * .011), tuple(q_ + dn * .10 + (X1 * math.cos(a) + X2 * math.sin(a)) * .013)], .0016, D.materials['kist_k']) for a in np.linspace(0, 6.28, 26)]   # кисть висит вниз
def kamanca_(dr, dt, kozh, st, zol):   # кяманча: шар из клёпок с перламутром, кожа спереди, точёная шейка, колки, шпиль. Ось +Z, лицо -Y
    r = .094; n = 24
    for i in range(n):
        a = np.linspace(2 * math.pi * i / n, 2 * math.pi * (i + 1) / n, 6); t = np.linspace(.0, math.pi, 30); q = np.stack([r * np.sin(t)[:, None] * np.cos(a), np.maximum(r * np.sin(t)[:, None] * np.sin(a), -.064), -r * np.cos(t)[:, None] * 1.02 * np.ones(6)], -1); setka('sh', q, (dr, dt, dr, perl())[i % 4], None, False)
    u = np.linspace(0, 2 * math.pi, 65)[:-1]; setka('kozh', np.stack([.0705 * np.array([0, .6, 1.])[:, None] * np.cos(u), np.repeat(np.array([-.0668, -.0668, -.0645])[:, None], 64, 1), .0705 * np.array([0, .6, 1.])[:, None] * np.sin(u)], -1), kozh); ring(0, -.064, 0, .0715, .0036, perl(), (math.pi / 2, 0, 0)); ring(0, -.061, 0, .0755, .0026, zol, (math.pi / 2, 0, 0))
    rod((0, 0, -.205), (0, 0, -.085), .0032, st, .0055); sph(0, 0, -.100, .014, zol, .8); sph(0, 0, -.204, .007, zol)
    lathe([(0, .080), (.022, .082), (.026, .094), (.015, .108), (.0135, .125), (.0165, .30), (.0165, .455), (.021, .462), (.021, .470), (.018, .474), (.0235, .482), (.0245, .565), (.0200, .578), (.012, .586), (.0195, .600), (.024, .616), (.020, .634), (.009, .648), (.006, .662), (.0035, .684), (0, .690)], 0, 0, 0, dt, 1, 48)
    for z in (.112, .30, .455, .480, .568): ring(0, 0, z, .0185 if z < .47 else .0245, .0022, perl())
    for z in np.linspace(.335, .43, 4): [sph(.0155 * math.cos(a), .0155 * math.sin(a), z, .0035, perl(), 1.4) for a in np.linspace(0, 6.28, 7)[:-1]]
    for i, (z, s) in enumerate(((.497, 1), (.518, -1), (.536, 1), (.553, -1))): rod((s * .015, 0, z), (s * .060, 0, z + .004), .0042, dr, .0055); sph(s * .068, 0, z + .005, .0115, dt, .85); sph(s * .079, 0, z + .0055, .0042, perl())
    box(-.020, -.082, -.022, .020, -.066, -.017, dt, .001); [curve([(x * .6, -.066, -.070), (x, -.083, -.018), (x * .8, -.030, .30), (x * .7, -.0175, .470)], .0006, st if i % 2 else zol).__setattr__('name', 'struna') for i, x in enumerate((-.0115, -.004, .004, .0115))]
def smychok(a, b, dr, zol, volos):   # смычок кяманчи: чуть выгнутая трость, широкая лента волоса; от кисти a к концу b, волос к струнам
    a, b = Vector(a), Vector(b); d = (b - a).normalized(); up = Vector((0, -1, .15)); up = (up - d * up.dot(d)).normalized(); l = (b - a).length; P = [a + d * l * t + up * (.016 + .020 * math.sin(math.pi * t)) for t in np.linspace(-.10, 1.02, 14)]; curve([tuple(p) for p in P], .0052, dr, taper=lambda t: 1.25 - .55 * t); [sph(*P[i], .0075, zol) for i in (0, 2, -1)]
    for i in range(26): s = d.cross(up) * (i - 12.5) * .00055; curve([tuple(a + s + up * .006), tuple(a + d * l * .5 + s), tuple(b + s * .6 + up * .010)], .00042, volos, res=1)
def qaval_(R, dr, kozh, zol, kraska):   # гавал: широкий обод с перламутровыми ромбами, рыбья кожа, внутри кольца. Ось вверх +Z, лицо -Y
    n = 120; u = np.linspace(0, 2 * math.pi, n + 1)[:-1]; c, s = np.cos(u), np.sin(u); E = lambda pr, m, nm: setka(nm, np.stack([np.stack([r * c, np.full(n, y), r * s], -1) for r, y in pr]), m)
    E([(R - .008, .0), (R, .002), (R + .0015, .006), (R + .0015, .052), (R - .002, .056), (R - .009, .054), (R - .010, .004), (R - .008, 0)], dr, 'obod'); E([(.0005, -.0022), (R * .45, -.0024), (R * .8, -.0018), (R - .006, -.0008), (R + .0022, .0012), (R + .0026, .010)], kozh, 'kozh')
    for k in range(30): a = 2 * math.pi * k / 30; o = box(-.0055, -.0055, -.0008, .0055, .0055, .0008, perl(), .0004); o.location = ((R + .0022) * math.cos(a), .030, (R + .0022) * math.sin(a)); o.rotation_euler = Vector((math.cos(a), 0, math.sin(a))).to_track_quat('Z', 'Y').to_euler(); o.rotation_euler.rotate_axis('Z', .785)
    for y in (.015, .046): ring(0, y, 0, R + .0015, .0011, zol, (math.pi / 2, 0, 0))
    for k in range(34): a = 2 * math.pi * k / 34; ring((R - .016) * math.cos(a), .034, (R - .016) * math.sin(a), .0062, .0011, zol, (0, a, 0))
def kruzhi(m, R):   # на коже гавала: потемнела от рук к краю, две кирпичные нити по кругу
    t = m.node_tree; N, L = t.nodes.new, t.links.new; i = t.nodes['Principled BSDF'].inputs['Base Color']; old = i.links[0].from_socket; g = N('ShaderNodeTexCoord'); d = N('ShaderNodeVectorMath'); d.operation = 'LENGTH'; L(g.outputs['Object'], d.inputs[0]); q = N('ShaderNodeMath'); q.operation = 'DIVIDE'; q.inputs[1].default_value = R; L(d.outputs['Value'], q.inputs[0]); r = N('ShaderNodeValToRGB'); E = r.color_ramp.elements; W = (1, 1, 1, 1); K = (.30, .050, .035, 1)
    E[0].position, E[0].color = 0, (.90, .80, .66, 1); E[1].position, E[1].color = 1, (.62, .46, .30, 1)
    for p, c in ((.28, W), (.55, (.90, .80, .64, 1)), (.795, (.86, .74, .56, 1)), (.80, K), (.825, K), (.83, (.84, .72, .54, 1)), (.865, (.82, .70, .52, 1)), (.87, K), (.88, K), (.885, (.80, .66, .48, 1))): E.new(p).color = c
    L(q.outputs[0], r.inputs[0]); x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; L(old, x.inputs[6]); L(r.outputs[0], x.inputs[7]); L(x.outputs[2], i)
def v_ruki(n, r, kak, do):   # вещь, сделанная после do, встаёт в руки человека n по месту из lyudi_mugam.MESTO
    import lyudi_mugam as LM
    b, M, o = TELO[n]; c, a, f = LM.MESTO[kak]; G = Matrix(M[LM.IX['spine02']].tolist()); a, f = Vector(a.tolist()), Vector(f.tolist()); R = _osi(a, f.cross(a), f) if kak == 'tar' else _osi(a.cross(f) * -1, -f, a)
    if R.to_3x3().determinant() < 0: R = _osi(-Vector(R.col[0][:3]), Vector(R.col[1][:3]), Vector(R.col[2][:3]))
    E = vmeste(do, (0, 0, 0)); E.parent = r; E.matrix_basis = G @ Matrix.Translation(Vector(c)) @ R @ Matrix.Scale(10, 4); return E
def instrumenty(L_):   # L_: {'xanende': корень, ...}
    tut = derevo('tut', (196, 104, 44), (92, 40, 16), .28, .7); oreh = derevo('oreh_t', (96, 48, 24), (36, 17, 10), .26, .7); kozh = mat('kozh_i', (232, 208, 160), .55, 0, .25, 26, .16, None, .25); kq = mat('kozh_q', (236, 210, 160), .5, 0, .30, 18, .20, None, .35); st = mat('stal_i', (214, 210, 200), .2, 1, 0, 1, 0); zol = mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1); volos = mat('volos', (238, 228, 206), .6, 0, 0, 1, 0); mat('kist_k', (176, 26, 34), .7, 0, 0, 1, .2)
    if 'tarzen' in L_: do = set(D.objects); tar_(tut, oreh, kozh, st, zol); v_ruki('tarzen', L_['tarzen'], 'tar', do)
    if 'kamancaci' in L_:
        do = set(D.objects); kamanca_(tut, oreh, kozh, st, zol); E = v_ruki('kamancaci', L_['kamancaci'], 'kamanca', do); import lyudi_mugam as LM; b, M, o = TELO['kamancaci']; c, a, f = LM.MESTO['kamanca']; do = set(D.objects); G = M[LM.IX['spine02']]
        K = np.array(c) + a * 1.45 + f * .76; r_ = np.array(LM.RUKA_SM); d = LM.unit(K - r_); q = lambda p: tuple((G[:3, :3] @ p + G[:3, 3]) / 10); smychok(q(r_ - d * .2), q(r_ + d * 5.9), tut, zol, volos); S = vmeste(do, (0, 0, 0)); S.parent = L_['kamancaci']; S.scale = (10, 10, 10)
    if 'xanende' in L_: do = set(D.objects); kruzhi(kq, .188); qaval_(.188, oreh, kq, zol, None); v_ruki('xanende', L_['xanende'], 'qaval', do)
def mugham_proba():
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (float(os.environ.get('PX', 0)), -4.2, .95), (float(os.environ.get('PX', 0)), 0, .48), float(os.environ.get('PL', 50)), 4.; w = sys.argv[:]; sys.argv = ['x']; sys.path.insert(0, H0 + '../lyudi/dvor/'); import lyudi_mugam as LM; sys.argv = w; L_ = {}; sk = mat('telo', (200, 150, 120), .7); 
    for i, (n, yaw) in enumerate((('kamancaci', .35), ('xanende', 0), ('tarzen', -.35))):
        C = LM.spec(n); b = LM.Body(C['P']); M = LM.dvor.pose(b, 'heels', hands=C['hands'], lean=C['lean'], nod=C['nod'], turn=C['turn'])[0]; bv = [b.F[j] for j in b.bf]; r = D.objects.new('r' + n, None); sc.collection.objects.link(r); o = LM.mobj('t', b.skin(M, b.V, b.W), bv); o.data.materials.append(sk); o.parent = r; r.scale = (.1,) * 3; r.location = ((i - 1) * 1.0, 0, .84 - .0); r.rotation_euler = (0, 0, yaw); TELO[n] = (b, M, None); L_[n] = r
        print('ШЕЯ', n, {k: b.H(k).round(2).tolist() for k in ('wrist.L', 'upperarm01.L', 'lowerarm01.L', 'finger3-1.L')})
    instrumenty(L_); quad([(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], mat('p', (120, 110, 100), .9)); prozhektor((-2, -4, 4), (0, 0, .5), 900, .8, (1, 1, 1), .3); nebo(((0, (200, 200, 210)), (1, (180, 190, 210))), (190, 190, 200), .8); return dict(exp=0., f=16, ten=0, verh=0)
def uzor(n, tex, shag=1.35, sila=1., blesk=None):   # парча по выкройке: узор лёг по стану, по рукаву и по подолу, как скроено, и складывается вместе с тканью
    import lyudi_mugam as LM
    b, M, o = TELO[n]; r = L_MUG[n]; A = o['topA']; R0 = A[:, :3]; arm = A[:, 3]; U = o['skU']; im = D.images.load(H0 + 'mugam/' + tex)
    for ob_ in r.children:
        nm = ob_.name.split('.')[0]
        if nm not in ('top', 'skirt'): continue
        me = ob_.data; l = np.zeros(len(me.loops), int); me.loops.foreach_get('vertex_index', l); k = np.zeros(len(me.polygons), int); me.polygons.foreach_get('loop_total', k); pi = np.repeat(np.arange(len(k)), k)
        if nm == 'skirt': u = U[l, 0] * 15.; v = -U[l, 1] * 7.; per = 15.
        else:
            first = np.r_[0, np.cumsum(k)[:-1]]; am = np.add.reduceat(arm[l], first) / k; cx = np.add.reduceat(R0[l, 0], first) / k; side = np.where(cx > 0, 1, -1)[pi]; isarm = (am > .10)[pi]; P = R0[l]; u = np.arctan2(P[:, 0], -(P[:, 1] + .35)) * 1.55; v = P[:, 2].copy(); per = np.where(isarm, 2 * math.pi * .62, 2 * math.pi * 1.55)
            for L, s in (('L', 1), ('R', -1)):
                a, w = b.H('upperarm01.' + L), b.H('wrist.' + L); d = LM.unit(w - a); e1 = LM.unit(np.cross(d, (0, 1, 0))); e2 = np.cross(d, e1); q = P - a; g = isarm & (side == s); u = np.where(g, np.arctan2(q @ e1, -(q @ e2)) * .62, u); v = np.where(g, -(q @ d), v)
        f0 = np.repeat(u[np.r_[0, np.cumsum(k)[:-1]]], k); u = u - np.round((u - f0) / per) * per; (me.uv_layers.active or me.uv_layers.new()).data.foreach_set('uv', (np.stack([u, v], -1) / (2 * shag)).ravel().astype(np.float32))
    m = D.materials['coat' + n]; t = m.node_tree; N, L = t.nodes.new, t.links.new; x = next(q for q in t.nodes if q.type == 'MIX'); hs = next(q for q in t.nodes if q.type == 'HUE_SAT'); i = N('ShaderNodeTexImage'); i.image = im; L(i.outputs[0], hs.inputs['Color'])
    b_ = t.nodes['Principled BSDF']; rgb = N('ShaderNodeSeparateColor'); rgb.mode = 'HSV'; L(i.outputs[0], rgb.inputs[0]); b_.inputs['Roughness'].default_value = blesk or .55; b_.inputs['Sheen Weight'].default_value = .2
def prolyot(y, x0, w, zs, top, wall, gl, otk, kant, st0, st1, k=.62):   # одна арка в стене: простенки st0 и st1 по бокам, за ней пусто
    xm = x0 + w / 2; A = [(x0, 0), (x0, zs)] + [(xm - w / 2 * math.cos(t), zs + k * w * math.sin(t) ** .8) for t in [j * math.pi / 2 / 14 for j in range(1, 15)]]; A += [(2 * xm - p, q) for p, q in A[::-1][1:]]; m = len(A); uv = lambda p, q: (p / 1.1, q / 1.1)
    for a, b in zip(A[1:-2], A[2:-1]): quad([(a[0], y, a[1]), (b[0], y, b[1]), (b[0], y, top), (a[0], y, top)], wall, (uv(*a), uv(*b), uv(b[0], top), uv(a[0], top)))
    for a, b in ((x0 - st0, x0), (x0 + w, x0 + w + st1)): quad([(a, y, 0), (b, y, 0), (b, y, top), (a, y, top)], wall, (uv(a, 0), uv(b, 0), uv(b, top), uv(a, top)))
    ob('otk', [(p, y, q) for p, q in A] + [(p, y + gl, q) for p, q in A], [(j, j + 1, m + j + 1, m + j) for j in range(m - 1)], otk); curve([(p, y - .012, q) for p, q in A], .024, kant); curve([(xm + (p - xm) * (1 + .07 / w * 2), y - .008, q if q < zs else zs + (q - zs) * 1.07 + .0) for p, q in A], .008, D.materials['zol_i'])
def shamdan(x, y, z, h, m, s=1., e=14, sv=.13):   # кованый подсвечник: широкая ступенчатая нога, витой ствол с яблоками, чашечка; свеча горит
    p = [(0, 0), (.095, 0), (.098, .010), (.080, .022), (.060, .030), (.056, .045), (.024, .062), (.018, .085), (.030, .100), (.018, .116), (.0125, .135), (.0125, h * .46), (.022, h * .49), (.030, h * .52), (.022, h * .55), (.0125, h * .58), (.0125, h * .84), (.022, h * .88), (.014, h * .91), (.030, h * .95), (.060, h * .965), (.064, h * .98), (.058, h * .975), (.026, h * .97), (.024, h), (.018, h), (.018, h * .975), (0, h * .97)]
    lathe([(r * s, q if q > .14 else q) for r, q in p], x, y, z, m, 1, 64); candle(x, y, z + h * .975, sv, .0145, e); q = random.Random(int(x * 100) % 99); [curve([(x + .0155 * math.cos(a), y + .0155 * math.sin(a), z + h * .975 + sv - .004), (x + .0165 * math.cos(a), y + .0165 * math.sin(a), z + h * .975 + sv - l)], .0030, D.materials['bone'], taper=lambda t: .7 + .8 * t) for a, l in ((q.uniform(0, 6.28), q.uniform(.03, .07)) for _ in range(5))]
def svetilnik(x, y, z, r, m, zol, verh, e=10):   # висячая лампа: прорезной медный шар с цветным стеклом на трёх цепях
    n = 48; g = svet_mat('steklo_l', (255, 176, 84), 2.6); o = lathe([(0, 0), (r * .5, .01), (r * .86, r * .5), (r * .94, r), (r * .80, r * 1.5), (r * .5, r * 1.8)], x, y, z, g, 1, 48); o.visible_shadow = False
    for k in range(12): a = k * math.pi / 6; curve([(x + q * math.cos(a + tw), y + q * math.sin(a + tw), z + h) for q, h, tw in ((r * .52, 0, 0), (r * .92, r * .5, .1), (r * 1.0, r, .26), (r * .86, r * 1.5, .42), (r * .54, r * 1.82, .52))], .0042, m, res=2); curve([(x + q * math.cos(a - tw), y + q * math.sin(a - tw), z + h) for q, h, tw in ((r * .52, 0, 0), (r * .92, r * .5, .1), (r * 1.0, r, .26), (r * .86, r * 1.5, .42), (r * .54, r * 1.82, .52))], .0042, m, res=2)
    [ring(x, y, z + h, q, .006, zol) for q, h in ((r * .54, 0), (r * 1.0, r), (r * .56, r * 1.82))]; lathe([(r * .54, 0), (r * .60, .012), (r * .36, .05), (r * .12, .07), (r * .14, .10), (0, .11)], x, y, z + r * 1.82, m, 1, 48); lathe([(0, -.07), (.010, -.06), (.016, -.045), (.008, -.03), (r * .30, -.012), (r * .54, 0)], x, y, z, m, 1, 48)
    for a in (.5, 2.6, 4.7): curve([(x + r * .98 * math.cos(a), y + r * .98 * math.sin(a), z + r), (x + r * .3 * math.cos(a), y + r * .3 * math.sin(a), z + r * 3.6), (x, y, z + r * 4.6)], .0035, zol).data.splines[0].type = 'POLY'
    rod((x, y, z + r * 4.6), (x, y, verh), .0035, zol); l = D.lights.new('p', 'POINT'); l.energy = e; l.color = (1, .62, .30); l.shadow_soft_size = r * .8; o = D.objects.new('p', l); sc.collection.objects.link(o); o.location = (x, y, z + r)
L_MUG = {}
def mugham():
    """ночь мугама: меджлис у открытого окна. Ханенде поёт с гавалом у груди, слева старый кяманчист ведёт смычок, справа молодой тарист; за ними в арке ночная Шуша с месяцем, рядом синее шебеке, по гранатовой стене золотые лозы; свечи, медная лампа, серебро на ковре"""
    global CAM, TGT, LN, FOC; CAM, TGT, LN, FOC = (.62, -3.05, 1.28), (.60, 1.0, .53), 33.5, 3.5; Yw = 2.15; B = .46
    zol = mat('zol_i', (232, 176, 78), .25, 1, .1, 60, .1); med = mat('latun', (222, 158, 74), .30, .95, .3, 40, .2); ser = mat('srb', (222, 216, 204), .20, 1, .25, 50, .12); oreh = derevo('oreh', (150, 82, 38), (62, 28, 14)); biryuza = mat('biryuza', (18, 104, 116), .18, 0, .25, 9, .3); sten = imat('stena', 'mugam/stena.png', .8, .15, 1.0)
    quad([(-7, -5, -.004), (8, -5, -.004), (8, 9, -.004), (-7, 9, -.004)], kirpich('polz', (150, 74, 52), (124, 58, 42), (74, 48, 38), 1, .5, .30, .30, 'XY', .6))
    iz = imat('izraz', 'baku/dado.png', .2, .35, 1.0); quad([(-5, Yw - .012, .05), (6, Yw - .012, .05), (6, Yw - .012, B - .03), (-5, Yw - .012, B - .03)], iz, ((0, 0), (5.9, 0), (5.9, 1), (0, 1))); box(-5, Yw - .09, B - .035, 6, Yw + .1, B + .010, biryuza, .01); box(-5, Yw - .05, -.01, 6, Yw + .1, .05, biryuza, .01)
    # стена: слева синее шебеке, посередине окно открыто в ночь, правее ещё шебеке и роспись
    do = set(D.objects); gaj = mat('gaj', (226, 192, 132), .85, 0, .45, 7, .12); ot = mat('otk', (30, 96, 104), .6, 0, .3, 8, .2); X_ = ((-1.92, 1.02, .0, .17), (-.56, 1.34, .17, .17), (1.12, 1.02, .17, .17), (2.48, 1.02, .17, .17), (3.84, 1.02, .17, .6)); vn = vitrazh('vitr_n', .95); [setattr(q, 'image', D.images.load(H0 + 'mugam/sheb_n.png')) for q in vn.node_tree.nodes if q.type == 'TEX_IMAGE' and 'sheb_g' in q.image.filepath]
    for i, (x0, w, a, b_) in enumerate(X_):
        prolyot(Yw, x0, w, .80, 3.4, sten, .30, ot, biryuza, a if i else 2.5, b_)
        if i in (0, 2): quad([(x0, Yw + .22, 0), (x0 + w, Yw + .22, 0), (x0 + w, Yw + .22, 1.62), (x0, Yw + .22, 1.62)], vn, ((0, 0), (.50, 0), (.50, .55), (0, .55)))
        if i > 2: quad([(x0, Yw + .28, 0), (x0 + w, Yw + .28, 0), (x0 + w, Yw + .28, 1.62), (x0, Yw + .28, 1.62)], imat('pan%d' % i, 'baku/panel2.png', .8, .2, 1.0))
    vmeste(do, (0, 0, B)); x0 = -.56; n_ = D.materials.new('noch'); n_.use_nodes = True; t = n_.node_tree; im = t.nodes.new('ShaderNodeTexImage'); im.image = D.images.load(H0 + 'mugam/noch.png'); e = t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = .85; t.links.new(im.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], t.nodes['Material Output'].inputs[0]); s = 1.22; xn, zn = .36, .02; quad([(xn - s, 4.2, zn), (xn + s, 4.2, zn), (xn + s, 4.2, zn + 2 * s), (xn - s, 4.2, zn + 2 * s)], n_)
    rs = rezba('reshotka', (206, 140, 70), (40, 22, 16), .012); box(x0, Yw + .10, B + .24, x0 + 1.34, Yw + .16, B + .275, oreh, .006); [box(x0 + k * .1117 - .010, Yw + .12, B, x0 + k * .1117 + .010, Yw + .14, B + .25, oreh, .004) for k in range(1, 12)]   # низкие перила окна
    for c, w in ((-.73, .30), (.95, .30), (2.31, .30), (3.67, .30)):   # гипсовый простенок в золотой рамке, поверх розетка
        quad([(c - w * .36, Yw - .008, B + .05), (c + w * .36, Yw - .008, B + .05), (c + w * .36, Yw - .008, B + 1.52), (c - w * .36, Yw - .008, B + 1.52)], rezba('gajr', (244, 214, 158), (22, 92, 104), .018) if not D.materials.get('gajr') else D.materials['gajr'], ((.05, 0), (.17, 0), (.17, .76), (.05, .76))); curve([(c + s_ * w * .40, Yw - .012, B + h) for s_, h in ((-1, .04), (1, .04), (1, 1.53), (-1, 1.53))], .010, zol, True).data.splines[0].type = 'POLY'
    # ковры, тюфяк, мутаки
    kover(.05, .22, 0, 3.4, 2.15, imat('kv1', 'carpet1.png', .95, .5, 1.1), 0, 0, .003); kover(2.75, .9, 0, 2.6, 1.5, imat('kv2', 'baku/gel2.png', .95, .5, 1.1), 1.57, 0, .003, 0)
    sin = mat('bar_s', (26, 60, 118), .75, 0, .3, 120, .25); kra = mat('bar_k', (164, 22, 32), .75, 0, .3, 120, .25); ohr = mat('bar_o', (214, 142, 42), .75, 0, .3, 120, .25); zel = mat('bar_z', (22, 104, 92), .75, 0, .3, 120, .25); pillow(-.20, 1.62, .09, 2.9, .60, .16, zel); [cyl(x, 1.82, .27, .125, .74, m) for x, m in ((-1.28, kra), (-.30, ohr), (.62, kra))]
    for x, y, m in ((-.98, .62, kra), (-.31, .78, sin), (.31, .52, ohr)): pillow(x, y, .045, .74, .74, .07, m)
    # люди
    G = (('kamancaci', -.96, .62, .36, 7, 3), ('xanende', -.31, .80, .04, 13, 5), ('tarzen', .31, .54, -.34, 3, -4))
    for n, x, y, a, vv, vb in G: L_MUG[n] = chelovek(n, x, y, .078, a, vv, vb)
    if not os.environ.get('GOLO'): [uzor(n, 'parcha_%s.png' % p, s_) for n, p, s_ in (('xanende', 'a', .88), ('tarzen', 'b', .95), ('kamancaci', 'c', .84))]
    instrumenty(L_MUG)
    # на ковре: медный поднос с гранатами и чашами, серебряный кувшин, сборник газелей, розы; подсвечники
    tray(-.16, -.32, .016, .25, cop); [granat(-.16 + a, -.32 + b, .036, r, i) for i, (a, b, r) in enumerate(((-.10, .06, .050), (-.02, .11, .046), (-.06, -.01, .048)))]; [lathe(BOWL, -.16 + a, -.32 + b, .038, ser if i else cer, .33, 48) for i, (a, b) in enumerate(((.10, -.06), (.12, .08)))]
    lathe([(0, 0), (.062, 0), (.066, .010), (.040, .030), (.034, .045), (.072, .085), (.098, .140), (.092, .195), (.052, .245), (.028, .285), (.024, .340), (.034, .352), (.026, .362), (.030, .392), (.040, .405), (.034, .404), (.022, .380)], .30, -.20, .016, ser, 1, 72); curve([(.372, -.235, .13), (.43, -.262, .17), (.445, -.27, .26), (.475, -.285, .315), (.50, -.297, .325)], .0105, ser, taper=lambda t: 1.5 - .8 * t); curve([(.275, -.187, .375), (.225, -.165, .365), (.205, -.156, .28), (.225, -.165, .19)], .0070, ser)
    kniga_(-.60, -.44, .016, .30, .21, .29, .045, (28, 86, 78), zol)
    shamdan(-.86, -.14, .016, .30, med, 1.1, 6); shamdan(.71, .16, .016, .50, med, 1.15, 9); shamdan(.645, 1.62, .0, .62, med, 1., 7); [shamdan(x, Yw - .03 + .10, B + .012, .16, med, .55, 3.5, .09) for x in (-.40, .64)]
    svetilnik(-.64, 1.35, 1.63, .115, med, zol, 3.3, 9); svetilnik(1.62, 1.35, 1.58, .115, med, zol, 3.3, 6)
    # свет: тёплый верхний от большой люстры за кадром, луна из окна холодной кромкой по плечам
    prozhektor((-1.5, -2.4, 2.5), (-.35, .7, .78), 520, .62, (1, .74, .44), .22, .7); prozhektor((1.3, -2.2, 2.3), (.05, .7, .72), 210, .60, (1, .70, .42), .25, .7); prozhektor((-.5, -2.4, 2.9), (-.2, -.1, 0), 210, .62, (1, .72, .42), .2, .8)
    prozhektor((-2.2, .3, 2.9), (-.6, 2.2, 1.35), 300, .95, (1, .70, .40), .15, .8); prozhektor((2.3, .2, 2.9), (1.3, 2.2, 1.2), 190, .95, (1, .68, .40), .15, .8); prozhektor((.5, 4.0, 2.6), (-.28, .75, .75), 420, .60, (.42, .62, 1), .15, .6); myagko(-.3, -2.7, 2.3, 30, .7, (1, .72, .46)); myagko(-.4, 1.5, 2.7, 16, .5, (1, .66, .38))
    nebo(((0, (62, 54, 70)), (1, (60, 62, 92))), (70, 62, 84), .30); return dict(exp=.42, f=8, ten=.66, verh=.06)
