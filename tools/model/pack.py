# host.json as it goes into the game: the long rows of numbers in two bytes instead of four, each column over its own span (a figure is off by less than a thousandth of a unit), and what is written twice written once. hostOpen in src/gfx/host.js opens it again. The file itself stays whole for the tools
import json, base64
from array import array
WIDE = {'pos': 3, 'uv': 2, 'anim': 12}
def thin(b, w):
    a = array('f'); a.frombytes(base64.b64decode(b)); q = array('H', bytes(2 * len(a))); lo = []; st = []
    for k in range(w):
        c = a[k::w]; m = min(c); s = (max(c) - m) / 65535 or 1.; lo.append(round(m, 7)); st.append(float('%.9g' % s)); m = lo[-1]; s = st[-1]
        q[k::w] = array('H', [min(65535, max(0, int((v - m) / s + .5))) for v in c])
    return {'q': base64.b64encode(q.tobytes()).decode(), 'lo': lo, 'st': st}
def packed(text):
    H = json.loads(text); seen = {}
    def go(o, way):
        for k in list(o) if isinstance(o, dict) else range(len(o)):
            v = o[k]; at = way + [k]
            if isinstance(v, str) and len(v) > 2000:
                if (k, v) in seen: o[k] = {'same': seen[(k, v)]}; continue
                seen[(k, v)] = at
                if k in WIDE: o[k] = thin(v, WIDE[k])
            elif isinstance(v, (dict, list)): go(v, at)
    go(H, []); return json.dumps(H, separators=(',', ':'), ensure_ascii=False)
