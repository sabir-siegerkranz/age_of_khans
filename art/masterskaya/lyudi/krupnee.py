"""ART-51, третий круг: верблюд с грузом крупнее в 1,6 раза, люди и всадники каравана в 1,15 (иначе погонщик выше стены дома, счёт dev-map), верблюдов меньше, шаг между ними шире; пеший выходит из-за белого коня.
python3 krupnee.py папка_игры [1.6] — после host_js_pravki5.py. Это проба, число в игру вносит dev-map."""
import sys
D = sys.argv[1] + '/src/gfx/'; B = sys.argv[2] if len(sys.argv) > 2 else '1.6'
def ed(f, L):
    s = open(D + f).read()
    for a, b in L:
        assert s.count(a) == 1, (f, s.count(a), a[:90]); s = s.replace(a, b)
    open(D + f, 'w').write(s)
ed('caravan.js', [
 ("const CVN = { K: .128, rope: null }", "const CVN = { K: .128, big: %s, men: 1.15, gap: 2.2, rope: null }" % B),
 ("function caravanList(n, o) {\n", "function caravanList(n, o) { const L = caravanOrder(n, o), g = CVN.big; return L.map(q => [q[0], (q[1] || 0) * g, typeof q[2] === 'number' ? q[2] * g : q[2], Object.assign({ big: /^camel/.test(q[0]) ? g : CVN.men }, q[3] || {})]); } // a caravan is the largest thing on the road: seen from the height at which one plays\nfunction caravanOrder(n, o) {\n"),
 ("(k === 1 ? 3 : 1) * U, { tied: 1 }]); if", "(k === 1 ? 3 : CVN.gap) * U, { tied: 1 }]); if"),
])
ed('life.js', [
 ("len = K.hl * K.bs; if (it[2]", "len = K.hl * K.bs * ((it[3] || {}).big || 1); if (it[2]"),
 ("const bs = K.host ? K.bs :", "const bs = K.host ? K.bs * (o.big || 1) :"),
 ("caravanList(4 + ((rnd() * 4) | 0),", "caravanList(3 + ((rnd() * 2) | 0),"),
 ("n = ev.lost ? 2 : ev.g >= 1200 ? 8 : ev.g >= 600 ? 6 : ev.g >= 300 ? 4 : 3,", "n = ev.lost ? 2 : ev.g >= 1200 ? 5 : ev.g >= 600 ? 4 : ev.g >= 300 ? 3 : 2,"),
])
ed('armies.js', [("L.third === 'gun' ? 5.2 : 6.2, L.third === 'gun' ? 1.2 : .2,", "L.third === 'gun' ? 5.2 : 7.6, L.third === 'gun' ? 1.2 : 2.6,")])
# то же место пешего в пределе шага на повороте и в проверке ног (в старых копиях игры их ещё нет)
import re
for f in ('armies.js', 'audit.js'):
    s = open(D + f).read(); n = 0
    for a, b in ((r'(x: )6\.2(, z: )0?\.2\b', r'\g<1>7.6\g<2>2.6'), (r'\[6\.2, 0?\.2\]', '[7.6, 2.6]'), (r"(\(?'man', )6\.2, 0?\.2\b", r'\g<1>7.6, 2.6')): s, k = re.subn(a, b, s); n += k
    open(D + f, 'w').write(s); print(f, 'мест пешего исправлено:', n)
