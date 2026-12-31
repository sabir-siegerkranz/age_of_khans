"""Правки src/gfx/host.js к ART-33 (женщины, сидячие, вещи 6-10), поверх host_js_pravki.py: python host_js_pravki2.py папка_игры
Мужчины: вещь iE.y = краска шапки + 10 * номер (6 армуд, 7 мотыга, 8 мешок, 9 коромысло, 10 молот); на движениях sit, weave и edge пола лежит на коленях сама.
Женщина: hostAdd('zhen', lv, {iA, iB, iC: [платок rgb, вещь + 10 * вид], iD: [архалыг rgb, размер], iE: [лицо, 0, 0, idle], iF: [юбка rgb, 0]}); вид 0 платье, 1 чадра, 2 кочевница (ребёнок за спиной, движения rw и rs); вещь 1 поднос, 2 кувшин. Кости и движения мужские; на sit и weave (ткёт) юбка сама ложится вокруг на ковёр."""
import sys
p=sys.argv[1]+'/src/gfx/host.js'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80]; s=s.replace(a,b) if not n else s.replace(a,b,n)
assert "indexOf('pola')" in s,'сначала host_js_pravki.py'
# сидячие
r("if (${is('polas')}) gone = !ride; }","if (${is('polas')}) gone = !ride; bool sitC = abs(iA.x - ${D.clips.indexOf('sit')}.) < .5 || abs(iA.x - ${D.clips.indexOf('weave')}.) < .5, sitE = abs(iA.x - ${D.clips.indexOf('edge')}.) < .5; if (sitC || sitE) { if (${is('pola')}) gone = true; } }")
r("- ${D.names.indexOf('polas')}.) > .5;","- ${D.names.indexOf('polas')}.) > .5; if (${is('lapc')}) gone = abs(iA.x - ${D.clips.indexOf('sit')}.) > .5 && abs(iA.x - ${D.clips.indexOf('weave')}.) > .5; if (${is('lape')}) gone = abs(iA.x - ${D.clips.indexOf('edge')}.) > .5;")
r("`if (${is('polas')}) vOb = (aCol - .5) * 12.;`","`if (${is('polas', 'lapc', 'lape')}) vOb = (aCol - .5) * 12.;`")
r("&& vPart < ${D.names.indexOf('polas') + .5}, skirt","&& vPart < ${D.names.indexOf('polas') + .5} || vPart > ${D.names.indexOf('lapc') - .5}, skirt")
r("&& vPart < ${D.names.indexOf('polas') + .5})","&& vPart < ${D.names.indexOf('polas') + .5}) && vPart < ${D.names.indexOf('lapc') - .5}",0)
r("`if (${fis('polas')}) { lm = .42;","`if (${fis('polas', 'lapc', 'lape')}) { lm = .42;")
# женщина
r("  const pk = kind.startsWith('pack'), k0","  if (kind === 'zhen') return hostPoses('man'); const pk = kind.startsWith('pack'), k0")
r("beast = pk || kind === 'camel', D = beast ? Object.assign({}, HOST.camel, HOST[kind]) : HOST[kind], baked = lv || beast,","beast = pk || kind === 'camel', zh = kind === 'zhen', D = beast ? Object.assign({}, HOST.camel, HOST[kind]) : zh ? Object.assign({}, HOST.man, HOST.zhen) : HOST[kind], baked = lv || beast || zh,")
r("const pre = beast ? '' : !man ? HX","const pre = beast ? '' : zh ? `bool gone = false; float ch = floor(iC.w / 10. + .01), it = iC.w - 10. * ch; if (${is('chadra')}) gone = abs(ch - 1.) > .5; bool no = abs(ch - 1.) < .5, rideZ = iA.x > 1.5 && iA.x < 7.5; if (${is('arx', 'yubka', 'plat', 'kant')}) gone = no; bool sitC = abs(iA.x - ${D.clips.indexOf('sit')}.) < .5 || abs(iA.x - ${D.clips.indexOf('weave')}.) < .5; if ((${is('yubka')}) && (sitC || rideZ)) gone = true; if (${is('yubsid')}) gone = no || !sitC; if (${is('baska', 'tesma')}) gone = no || sitC; if (${is('obuv')}) gone = sitC || rideZ; if (${is('obuvv', 'yubver')}) gone = !rideZ; if (${is('ditya')}) gone = ch < 1.5; if (${is('podnos')}) gone = abs(it - 1.) > .5; if (${is('kuvshin')}) gone = abs(it - 2.) > .5;` : !man ? HX")
r("iD.w${man ?","iD.w${man || zh ?")
r("      : man ? `float kc","      : zh ? `{ float wv = .93 + .07 * sin(vOb.x * 19. + vOb.y * 13.) * sin(vOb.z * 17.), fold = .90 + .10 * sin(atan(vOb.x, vOb.z + .3) * 13.); vec3 c0 = diffuseColor.rgb; if (${fis('arx', 'baska')}) diffuseColor.rgb = c0 * vD.rgb * wv; if (${fis('yubka', 'yubsid', 'yubver')}) { diffuseColor.rgb = c0 * vF.rgb * wv * fold; diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.30, .24, .17) * .6, .35 * smoothstep(-5., -7.6, vOb.y)); } if (${fis('plat', 'chadra')}) diffuseColor.rgb = c0 * vC.rgb * wv * mix(1., fold, step(vOb.y, 5.)); if (${fis('telo')}) diffuseColor.rgb *= 1. + .25 * fract(vE.x * .618); }`\n      : man ? `float kc")
r("const hostClip = (kind, c) => HOST[kind.startsWith('pack') ? 'camel' : kind]","const hostClip = (kind, c) => HOST[kind.startsWith('pack') ? 'camel' : kind === 'zhen' ? 'man' : kind]")
r("function hostBone(kind, clip, ph, b, p) { const D = HOST[kind]","function hostBone(kind, clip, ph, b, p) { if (kind === 'zhen') kind = 'man'; const D = HOST[kind]")
open(p,'w').write(s)
