"""Правки src/gfx/host.js к новым частям и движениям host.json (для dev-map): python host_js_pravki.py папка_игры
Что меняют: pola/polas — стоячая пола и пола в седле, показывается одна; вещь в руке — iE.y = краска шапки + 10 * номер (1 крюк, 2 посох, 3 узел, 4 штука ткани, 5 отрез);
обмотки вместо сапог — iE.z % 10 = 4; без усов — бит 256 в iC.w. Роли готовыми строками лежат в HOST.roli."""
import sys
p=sys.argv[1]+'/src/gfx/host.js'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b,1)
r("p.xz = ax + (p.xz - ax) * f; } }\n","p.xz = ax + (p.xz - ax) * f; } }\n    { bool ride = iA.x > 1.5 && iA.x < 7.5; if (${is('pola')}) gone = ride; if (${is('polas')}) gone = !ride; } if (aPart > ${D.names.indexOf('polas') + .5}) gone = abs(aPart - floor(iE.y / 10. + .01) - ${D.names.indexOf('polas')}.) > .5; // the skirts: standing or lying on the saddle; a thing in the hand\n")
r("vPart = aPart; vCl = aCol;","vPart = aPart; vCl = aCol; ${man ? `if (${is('polas')}) vOb = (aCol - .5) * 12.;` : ''}")
r("bool coat = vPart < .5, skirt","bool coat = vPart < .5 || vPart > ${D.names.indexOf('pola') - .5} && vPart < ${D.names.indexOf('polas') + .5}, skirt")
s=s.replace("if (vPart > ${extra - .5})","if (vPart > ${extra - .5}${man ? ` && !(vPart > ${D.names.indexOf('pola') - .5} && vPart < ${D.names.indexOf('polas') + .5})` : ''})")
r("float lm = dot(diffuseColor.rgb, vec3(.3, .59, .11)); '","float lm = dot(diffuseColor.rgb, vec3(.3, .59, .11)); ' + (man && lv ? `if (${fis('polas')}) { lm = .42; mk = vec3(1., .8, 0.); }` : '')")
r("vE.y < .5 ? vec3(1.)","mod(vE.y, 10.) < .5 ? vec3(1.)")
s=s.replace("vE.y < 1.5 ? vec3(17.","mod(vE.y, 10.) < 1.5 ? vec3(17.").replace("vE.y < 2.5 ? vec3(5.2","mod(vE.y, 10.) < 2.5 ? vec3(5.2").replace("diffuseColor.rgb = vE.y < .5 ?","diffuseColor.rgb = mod(vE.y, 10.) < .5 ?")
r(": vec3(.16, .2, .34)) * (.75 + lm * 1.2); }",": vec3(.16, .2, .34)) * (.75 + lm * 1.2); }\n        if (legc > 3.5 && (${fis('bootL', 'bootR')})) { float wr = fract(vOb.y * .62 + atan(vOb.x - sign(vOb.x) * 1.3, vOb.z) * .16); diffuseColor.rgb = mix(vec3(.50, .42, .29) * (.8 + lm * 1.5), vec3(.09, .05, .03), smoothstep(.74, .80, wr) * smoothstep(1., .94, wr)); } // wool wrappings with a thong")
r("if (legc > .5) diffuseColor","if (legc > .5 && legc < 3.5) diffuseColor")
r("if (${is('beard', 'locks')}) gone = !hoBit(wr, 1.);","if (${is('beard', 'locks')}) gone = !hoBit(wr, 1.); if (${is('stache')}) gone = hoBit(wr, 256.); /* a boy */")
r("(hm * vec4(p, 1.)).xyz * iD.w)","(hm * vec4(p, 1.)).xyz * iD.w${man ? ' * (gone ? 0. : 1.)' : ''})")   # спрятанное сжать в точку уже после костей: иначе стоячая пола всадника тянется полосой по спине
open(p,'w').write(s)
