"""Звери ART-34 в игре, образец для dev-map: python host_js_pravki3.py папка_игры   (после host_js_pravki2.py)
Кладёт zveri.json в src/model/host.json и учит host.js видам ox, sheep, ram, dog, yarmo. hostAdd(вид, lv, {iA, iB, iC: [яркость,0,0,0], iD: [шкура rgb, размер], iE: [наклон земли 2, 0, 0]}).
Движения: o/s/r/d + w (шаг), s (стоит), g (ест). Ярмо: тот же iA, iB и размер, что у левого вола; правый вол стоит на gap * размер вправо и идёт в ту же ногу."""
import sys,json,os
g=sys.argv[1];p=g+'/src/gfx/host.js';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r("if (kind === 'zhen') return hostPoses('man'); const pk","if (kind === 'zhen') return hostPoses('man'); if (kind === 'yarmo') return hostPoses('ox'); const pk")
r("beast = pk || kind === 'camel', zh","zver = /^(ox|sheep|ram|dog|yarmo)$/.test(kind), beast = pk || kind === 'camel' || zver, zh")
r("D = beast ? Object.assign({}, HOST.camel, HOST[kind])","D = beast ? Object.assign({}, zver ? HOST.ox : HOST.camel, HOST[kind])")
r("      : beast ? `if (vPart < .5)","      : zver ? `if (vPart < .5) diffuseColor.rgb *= vD.rgb * vC.x * 1.7;`\n      : beast ? `if (vPart < .5)")
r(": kind === 'zhen' ? 'man' : kind]",": kind === 'zhen' ? 'man' : kind === 'yarmo' ? 'ox' : kind]")
open(p,'w').write(s);m=g+'/src/model/host.json';H=json.load(open(m));H.update(json.load(open(os.path.dirname(os.path.abspath(__file__))+'/zveri.json')));json.dump(H,open(m,'w'),separators=(',',':'))
