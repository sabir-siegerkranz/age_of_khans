"""ART-51. Правки src/gfx/host.js: белый конь с тёмной гривой, мордой, глазами и дымчатыми ногами; грудь и поддёвка тёмной крашеной ткани, а не розовые. python host_js_pravki4.py папка_игры"""
import sys
p = sys.argv[1] + '/src/gfx/host.js'; s = open(p).read()
def z(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
# конь: яблоки заметнее, ноги и морда темнее, глаз у любой масти
z("gr = mix(gr, vec3(.52, .43, .32), .5 * smoothstep(6.5, .8, vOb.y)); diffuseColor.rgb = mix(mix(vec3(lm), diffuseColor.rgb, .55) * vD.rgb * vC.x * .75, gr * .8, vC.y); }",
  "gr *= 1. - .22 * smoothstep(.2, .8, dap) * smoothstep(9., 12., vOb.y) * smoothstep(9., 5., vOb.z); gr = mix(gr, vec3(.20, .18, .165), .78 * smoothstep(7.5, 2.2, vOb.y)); gr = mix(gr, vec3(.13, .115, .11), .85 * smoothstep(12.7, 14., vOb.z) * smoothstep(17., 15., vOb.y)); diffuseColor.rgb = mix(mix(vec3(lm), diffuseColor.rgb, .55) * vD.rgb * vC.x * .75, gr * .7, vC.y); float ey = length((vec3(abs(vOb.x), vOb.yz) - vec3(.95, 16.9, 11.8)) / vec3(.5, .34, .40)); diffuseColor.rgb = mix(vec3(.012, .009, .008), diffuseColor.rgb, smoothstep(.7, 1., ey)); } // a grey horse: dappled, smoky legs, dark muzzle; every horse has eyes")
z("vD.rgb * (.30 + lm * 7.), vC.y * .85);", "vec3(.15, .14, .135) * (.55 + lm * 5.), vC.y * .9);")
# люди: поддёвка цвета державы светилась, потому что ткань под ней в текстуре почти белая
z("vF.rgb * (lm / .5), kb);", "vF.rgb * vec3(1., .86, .86) * (.35 + .75 * min(lm, .5)), kb); // the cloth under it is near white in the picture: dyed wool, not pink")
open(p, 'w').write(s); print('host.js поправлен')
