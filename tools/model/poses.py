# Bakes the poses of the people of the road out of the workshop (walker and stander of lyudi/lib.py) into the man of the map:
#   GAME=<this folder> <python with bpy> tools/model/poses.py <folder lyudi of the workshop> src/model/host.json
# ml he leads a camel, the hand behind him · mf he walks with a staff · mt he walks and talks · mw he walks, arms swinging
# sl he holds a halter before him · sh he waits with the rope in the hand behind him · sf he leans on a staff · st he talks, the hand open · sb his hands are on his belt
import sys, os, json, base64
import numpy as np
sys.modules['camel'] = type(sys)('camel')  # the camel's own maker is not wanted here
work, host = sys.argv[1:3]; __file__ = os.path.join(os.path.abspath(work), 'lib.py'); exec(open(__file__).read())
H = json.load(open(host)); D_ = H['man']; NF_, NB = D_['nf'], D_['nb']; old = np.frombuffer(base64.b64decode(D_['anim']), np.float32).reshape(-1, NF_, NB, 3, 4)
C = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1.]]); Ci = np.linalg.inv(C)  # the workshop looks along -y with z up, the game along +z with y up
out = lambda M: np.array([(C @ m @ Ci)[:3] for m in M], np.float32)
chk = np.array([out(M) for M in mc]); a = old[D_['clips'].index('mc')]; print('the march of the workshop against that of the game:', np.abs(chk[:, :19] - a[:, :19]).max().round(3), ' lifted', np.abs(np.array([out(lift(M)) for M in mc])[:, :19] - a[:, :19]).max().round(3))
man = lambda M, face=0, **k: M  # only the bones are wanted
fk0, arm0, breath, talk, back = S.fk, arm, 0., np.zeros(3), np.zeros(3)
def fk1(rot, *q, **k): r = dict(rot); r['chest'] = r.get('chest', np.eye(3)) @ Rax(X, -1.2 * breath); r['head'] = r.get('head', np.eye(3)) @ Rax(X, 1.0 * breath); return fk0(r, *q, **k)
def arm(rot, L, tg, pole, base): return arm0(rot, L, np.array(tg) + (talk if L == 'L' else back), pole, base)
S.fk = fk1; clips = {}
for name, f, pose in (('ml', walker, 'lead'), ('mf', walker, 'staff'), ('mt', walker, 'talk'), ('mw', walker, 'swing'), ('sl', stander, 'halter'), ('sh', stander, 'halter'), ('sf', stander, 'staff'), ('st', stander, 'talk'), ('sb', stander, 'belt')):
    fr = []; back = np.array({'sh': [-.1, 6.2, -3.1], 'ml': [-1.5, 1.7, 0.]}.get(name, [0., 0, 0]))  # the hand with the rope is held out behind and clear of the back, so that it is seen from the side and from above; for sh from the target of the halter
    for i in range(NF_):
        t = i / NF_; breath = 0. if f is walker else np.sin(2 * np.pi * t); talk = np.array([.25 * np.sin(2 * np.pi * t), -.2 * np.sin(4 * np.pi * t), .45 * np.sin(4 * np.pi * t)]) if pose == 'talk' else np.zeros(3)
        fr.append(out((f(t, 0, pose, .82) if f is walker else f(t, 0, pose))[0][0]))
    clips[name] = np.array(fr)
A = [old[i] for i in range(len(D_['clips'])) if D_['clips'][i] not in clips]; names = [c for c in D_['clips'] if c not in clips]
for k, v in clips.items(): A.append(v); names.append(k)
D_['clips'] = names; D_['anim'] = base64.b64encode(np.array(A, np.float32).tobytes()).decode(); s0 = os.path.getsize(host); open(host, 'w').write(json.dumps(H, separators=(',', ':'), ensure_ascii=False)); print('clips', names, 'KB', s0 // 1024, '->', os.path.getsize(host) // 1024)
