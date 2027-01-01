"""ART-51. Правки src/gfx/host.js: белый конь с тёмной гривой, мордой, глазами и дымчатыми ногами; грудь и поддёвка тёмной крашеной ткани, а не розовые. python host_js_pravki4.py папка_игры"""
import sys
p = sys.argv[1] + '/src/gfx/host.js'; s = open(p).read()
def z(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
# конь: яблоки заметнее, ноги и морда темнее, глаз у любой масти
z("gr = mix(gr, vec3(.52, .43, .32), .5 * smoothstep(6.5, .8, vOb.y)); diffuseColor.rgb = mix(mix(vec3(lm), diffuseColor.rgb, .55) * vD.rgb * vC.x * .75, gr * .8, vC.y); }",
  "gr *= 1. - .22 * smoothstep(.2, .8, dap) * smoothstep(9., 12., vOb.y) * smoothstep(9., 5., vOb.z); gr = mix(gr, vec3(.10, .09, .083), .80 * smoothstep(7.5, 2.2, vOb.y)); gr = mix(gr, vec3(.06, .052, .05), .85 * smoothstep(12.7, 14., vOb.z) * smoothstep(17., 15., vOb.y)); diffuseColor.rgb = mix(mix(vec3(lm), diffuseColor.rgb, .55) * vD.rgb * vC.x * .75, gr * .60, vC.y); float ey = length((vec3(abs(vOb.x), vOb.yz) - vec3(.95, 16.9, 11.8)) / vec3(.5, .34, .40)); diffuseColor.rgb = mix(vec3(.012, .009, .008), diffuseColor.rgb, smoothstep(.7, 1., ey)); } // a grey horse: dappled, smoky legs, dark muzzle; every horse has eyes")
z("vD.rgb * (.30 + lm * 7.), vC.y * .85);", "vec3(.07, .064, .06) * (.6 + lm * 5.), vC.y * .95);")
# люди: цвет державы на ткани глубже и насыщеннее, любой, не только красный: грудь, кант, обшлага, чепрак
RL = "vec3 rl = max(mix(vec3(dot(vF.rgb, vec3(.333))), vF.rgb, 1.45), vec3(0.)) * .40; /* dyed wool: the realm's colour deep, not pastel */ "
z("vec3 trim = mix(vF.rgb, mix(", RL + "vec3 trim = mix(rl, mix(")
z("vF.rgb * (lm / .5), kb);", "rl * (.55 + .9 * min(lm, .6)), kb);")
z("vF.rgb * (.55 + lm * 1.5), vC.z);", "max(mix(vec3(dot(vF.rgb, vec3(.333))), vF.rgb, 1.45), vec3(0.)) * .45 * (.55 + lm * 1.5), vC.z);")
open(p, 'w').write(s); print('host.js поправлен')
