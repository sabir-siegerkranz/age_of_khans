"""ART-51, второй круг, после host_js_pravki4.py. Верблюд: песочная шерсть, тёмная грива на шее, макушка горба и предплечья, светлая морда. Пеший: ружьё за плечом, серо-синяя чоха. Погонщики не в цвет зверей.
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
vec4 cmWool(vec3 p) { float r = .35 * sin(p.x * 3.1 + p.z * 2.3) * sin(p.y * 2.7 + p.z * 1.1), h = cmHead(p, r), n = cmS(5., 9.8, p.z + r) * (1. - h) * cmS(11.2, 12.2, p.y); return vec4(n, cmS(21.4, 22., p.y) * cmS(11., 11.6, p.z) * (1. - cmS(14.2, 15.2, p.z)), cmS(19.5, 21.4, p.y + r) * (1. - cmS(5., 7., p.z)), cmS(8.8, 11., p.y + r) * (1. - cmS(12.2, 14.4, p.y)) * cmS(.5, 1.3, p.z) * cmS(1., 1.5, abs(p.x)) * (1. - n)); } // the mane of the neck, the tuft of the crown, of the hump, the wool of the forearms
"""
pravka('/src/gfx/host.js', [
  ("vOb = p; mat4 hm = hoM();", "vOb = p; ${kind === 'camel' ? `if (aPart < .5) { vec4 wo = cmWool(p); float rd = (p.y - 16.51) * .92 + (p.z - 12.26) * .40, ring = p.z > 11. && p.y < 19.2 ? exp(-rd * rd * 2.) : 0.; p += normal * (.52 * wo.x + .35 * wo.y + .55 * wo.z + .12 * wo.w) * (1. + .1 * sin(p.y * 7.1 + p.z * 6.3) * sin(p.x * 7.)) * (1. - .9 * ring); } /* long wool stands off the body, tied in by the collar */` : ''} mat4 hm = hoM();"),
  ("+ HO_VS +", "+ HO_VS + (kind === 'camel' ? HO_WOOL : '') +"),
  ("varying vec3 vOb; bool hoBit(float w, float b) { return mod(floor(w / b + .001), 2.) > .5; }' +", "varying vec3 vOb; bool hoBit(float w, float b) { return mod(floor(w / b + .001), 2.) > .5; }' + (kind === 'camel' ? HO_WOOL : '') +"),
  ("diffuseColor.rgb = mix(vec3(dot(diffuseColor.rgb, vec3(.3, .59, .11))), diffuseColor.rgb, .62) * .74; }`",
   "diffuseColor.rgb = mix(vD.rgb * (.85 + .35 * clamp(sh, .5, 1.3)) * vC.x, vec3(.30, .215, .135), .62); vec4 wo = cmWool(vOb); float hd = cmHead(vOb, 0.); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.075, .036, .016) * (1. + .22 * sin(vOb.x * 9. + vOb.y * 3.) * sin(vOb.z * 7.3)), clamp(max(max(wo.x * .92, wo.y * .9), max(wo.z * .9, wo.w * .42)), 0., 1.)); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.44, .35, .24), .5 * hd * cmS(15.2, 16.6, vOb.z)); }` /* sand, a dark mane, a pale muzzle: from above the head stands off the neck and the neck off the back */"),
  ("p -= normal * .3 * smoothstep(-3.6, -2.4, p.y);", "p -= normal * .7 * smoothstep(-4.3, -3.4, p.y); if (${is('undL', 'undR')}) p -= normal * .3 * smoothstep(4.35, 4.1, abs(p.x)); // the shirt keeps inside the sleeve,"),
  ("        float wear = .93 + .14 *", "        if (coat && !skirt && hoBit(vC.w, 2.) && vOb.y > 1.3 && abs(.61 * vOb.y - .79 * vOb.x - 2.04) < .17) { ov = 1.; over = vec3(.05, .026, .013); } // the strap of the musket\n        float wear = .93 + .14 *"),
  ("  if (role === 'man' && figSarbaz(f))", "  if (role === 'man' && cul === 'az') o.coat = new THREE.Color(0x4c6478); // the man on foot in grey-blue wool: he stands off the earth, the walls and the grey horse\n  if (role === 'man' && figSarbaz(f))"),
])
s = open(G + '/src/gfx/host.js').read(); i = s.index('const HO_BIT ='); s = s[:i] + 'const HO_WOOL = `' + WOOL + '`;\n' + s[i:]; open(G + '/src/gfx/host.js', 'w').write(s)
pravka('/src/gfx/caravan.js', [("driver: m(0x6b5338,", "driver: m(0x2f4a63,"), ("driver2: m(0x3d3a2c,", "driver2: m(0x6e2c22,"), ("cvold: m(0x77695a,", "cvold: m(0xb0a78f,"), ("cvboy: m(0x7a6a52,", "cvboy: m(0x4a6a80,")])
# ружьё стоящего: за спиной, дуло над левым плечом: справа его закрывает конь полководца. Кость ружья в «mi» идёт за грудью
H = json.load(open(G + '/src/model/host.json')); m = H['man']; A = np.frombuffer(base64.b64decode(m['anim']), np.float32).copy().reshape(-1, m['nf'], m['nb'], 3, 4); k = m['clips'].index('mi')
t, c = -math.radians(33), np.array([.15, 3.1, -1.62]); n = .07
L = np.array([[1, 0, 0], [0, math.cos(n), -math.sin(n)], [0, math.sin(n), math.cos(n)]]) @ np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1.]]) @ np.array([[0, 0, 1.], [0, 1, 0], [-1, 0, 0]]) @ np.diag([1.55, 1.12, 1.55])   # прикладом плашмя к спине
S = np.r_[np.c_[L, c - L @ [0, 5.6, -.25]], [[0, 0, 0, 1]]]
for f in range(m['nf']): A[k, f, 19] = A[k, f, 2] @ S
m['anim'] = base64.b64encode(A.astype(np.float32).tobytes()).decode(); json.dump(H, open(G + '/src/model/host.json', 'w'), separators=(',', ':'), ensure_ascii=False); print('верблюд, ружьё, погонщики готовы')
