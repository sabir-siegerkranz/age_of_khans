"""ART-51, второй круг, после host_js_pravki4.py. Верблюд: песочная шерсть, тёмная грива на шее, макушка горба и предплечья, светлая морда. Пеший: ружьё за плечом, светлая чоха. Погонщики не в цвет зверей.
python host_js_pravki5.py папка_игры   (numpy)"""
import sys, json, base64, math
import numpy as np
G = sys.argv[1]
def pravka(f, zam):
    s = open(G + f).read()
    for a, b in zam: assert s.count(a) == 1, (f, s.count(a), a[:80]); s = s.replace(a, b)
    open(G + f, 'w').write(s)
# грива: одни и те же места красит пиксель и раздвигает вершина
WOOL = """
float cmS(float a, float b, float x) { float t = clamp((x - a) / (b - a), 0., 1.); return t * t * (3. - 2. * t); }
float cmHead(vec3 p, float r) { return cmS(19., 19.9, p.y + (p.z - 13.) * .25 + r * .5) * cmS(11.4, 12.2, p.z); }
vec4 cmWool(vec3 p) { float r = .35 * sin(p.x * 3.1 + p.z * 2.3) * sin(p.y * 2.7 + p.z * 1.1), h = cmHead(p, r), n = cmS(6.6, 8.4, p.z + r) * (1. - h) * cmS(11.2, 12.2, p.y); return vec4(n, cmS(21.4, 22., p.y) * cmS(11., 11.6, p.z) * (1. - cmS(14.2, 15.2, p.z)), cmS(20.1, 21., p.y + r) * (1. - cmS(5., 7., p.z)), cmS(9.4, 10.4, p.y + r) * (1. - cmS(12.8, 13.8, p.y)) * cmS(.5, 1.3, p.z) * cmS(1., 1.5, abs(p.x)) * (1. - n)); } // the mane of the neck, the tuft of the crown, of the hump, the wool of the forearms
"""
pravka('/src/gfx/host.js', [
  ("vOb = p; mat4 hm = hoM();", "vOb = p; ${kind === 'camel' ? `if (aPart < .5) { vec4 wo = cmWool(p); float rd = (p.y - 16.51) * .92 + (p.z - 12.26) * .40, ring = p.z > 11. && p.y < 19.2 ? exp(-rd * rd * 2.) : 0.; p += normal * (.62 * wo.x + .35 * wo.y + .55 * wo.z + .3 * wo.w) * (1. + .35 * sin(p.y * 4.1 + p.z * 3.3) * sin(p.x * 4.)) * (1. - .9 * ring); } /* long wool stands off the body, tied in by the collar */` : ''} mat4 hm = hoM();"),
  ("+ HO_VS +", "+ HO_VS + (kind === 'camel' ? HO_WOOL : '') +"),
  ("varying vec3 vOb; bool hoBit(float w, float b) { return mod(floor(w / b + .001), 2.) > .5; }' +", "varying vec3 vOb; bool hoBit(float w, float b) { return mod(floor(w / b + .001), 2.) > .5; }' + (kind === 'camel' ? HO_WOOL : '') +"),
  ("diffuseColor.rgb = mix(vec3(dot(diffuseColor.rgb, vec3(.3, .59, .11))), diffuseColor.rgb, .62) * .74; }`",
   "diffuseColor.rgb = mix(vD.rgb * (.85 + .35 * clamp(sh, .5, 1.3)) * vC.x, vec3(.40, .255, .13), .45); vec4 wo = cmWool(vOb); float hd = cmHead(vOb, 0.); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.075, .036, .016) * (1. + .35 * sin(vOb.x * 5. + vOb.y * 4.) * sin(vOb.z * 3.3)), clamp(max(max(wo.x * .92, wo.y * .9), max(wo.z * .9, wo.w * .7)), 0., 1.)); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.50, .37, .23), .5 * hd * cmS(15.2, 16.6, vOb.z)); }` /* sand, a dark mane, a pale muzzle: from above the head stands off the neck and the neck off the back */"),
  ("  if (role === 'man' && figSarbaz(f))", "  if (role === 'man' && cul === 'az') o.coat = new THREE.Color(0x8d8a82); // the man on foot in undyed grey wool: he stands off the earth and off the two before him\n  if (role === 'man' && figSarbaz(f))"),
])
s = open(G + '/src/gfx/host.js').read(); i = s.index('const HO_BIT ='); s = s[:i] + 'const HO_WOOL = `' + WOOL + '`;\n' + s[i:]; open(G + '/src/gfx/host.js', 'w').write(s)
pravka('/src/gfx/caravan.js', [("driver: m(0x6b5338,", "driver: m(0x2f4a63,"), ("driver2: m(0x3d3a2c,", "driver2: m(0x6e2c22,"), ("cvold: m(0x77695a,", "cvold: m(0xb0a78f,"), ("cvboy: m(0x7a6a52,", "cvboy: m(0x4a6a80,")])
# ружьё стоящего: за спиной, дуло над правым плечом. Кость ружья в «mi» идёт за грудью
H = json.load(open(G + '/src/model/host.json')); m = H['man']; A = np.frombuffer(base64.b64decode(m['anim']), np.float32).copy().reshape(-1, m['nf'], m['nb'], 3, 4); k = m['clips'].index('mi')
t, c = math.radians(33), np.array([-.15, 3.1, -1.95]); L = np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1.]]) @ np.diag([1.55, 1.12, 1.55]); S = np.r_[np.c_[L, c - L @ [0, 5.6, -.25]], [[0, 0, 0, 1]]]
for f in range(m['nf']): A[k, f, 19] = A[k, f, 2] @ S
m['anim'] = base64.b64encode(A.astype(np.float32).tobytes()).decode(); json.dump(H, open(G + '/src/model/host.json', 'w'), separators=(',', ':'), ensure_ascii=False); print('верблюд, ружьё, погонщики готовы')
