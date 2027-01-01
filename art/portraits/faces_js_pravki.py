"""ART-35. Образец правки выбора лиц: python3 faces_js_pravki.py папка_игры. Меняет src/faces.js и src/ui/court.js; правит их владелец файла."""
import sys, os
G = sys.argv[1]
def F(p, L):
    f = os.path.join(G, p); s = open(f).read()
    for a, b in L: assert s.count(a) == 1, (p, s.count(a), a[:60]); s = s.replace(a, b)
    open(f, 'w').write(s)
F('src/ui/court.js', [("born: x.born, tr: [], alive: true, face: x.face }", "born: x.born, tr: [], alive: true, face: x.face, craft: x.role }")])
F('src/faces.js', [
 ("function pickFace(c) {", """// a master of a craft is known by his dress: the portraits m_<craft>_<n> of the manifest; one after another, so that two men in a row never share a face
const CRAFT = { dervis: 'dervis', shaykh: 'dervis', khoja: 'dervis', asiq: 'asiq', teller: 'asiq', jyrau: 'asiq', xanende: 'xanende', axund: 'axund', qadi: 'axund', mulla: 'axund', xettat: 'xettat', alim: 'alim', munaccim: 'alim' };
function pickMaster(c) {
  const l = PORM.filter(m => !m.ruler && m.role === CRAFT[c.craft]); if (!l.length || ['ge', 'ru', 'st'].includes(FACTIONS[c.f][3])) return null;
  const own = c.face && l.find(m => m.id === c.face.m); if (own) return own;
  const used = G.mface || (G.mface = {}), left = l.filter(m => !(used[l[0].role] || []).includes(m.id)), from = left.length ? left : l.filter(m => m.id !== used[l[0].role].slice(-1)[0]), m = from[faceHash(String(c.id) + c.n) % from.length];
  used[m.role] = (left.length ? used[m.role] || [] : []).concat(m.id); c.face = { m: m.id, k: m.people + m.face, r: m.role }; return m;
}
function pickFace(c) {"""),
 ("  if (c.face && yrs >= 16) {", "  if (c.craft) { const m = pickMaster(c); if (m) return m; }\n  if (c.face && yrs >= 16) {"),
 ("if (m.ruler || m.name || m.role === 'child' ||", "if (m.ruler || m.name || m.role === 'child' || m.id.startsWith('m_') ||"),
])
print('ok')
