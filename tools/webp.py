# Pictures go into the game as webp: half the weight, the eye sees no difference. The sources stay as they are (jpg, png);
# build.sh asks here for each. Made once and kept in .cache/webp/ under a name taken from the bytes, so the next build is quick.
# On a machine without cwebp the source itself goes in: the game is the same, only heavier.
import base64, hashlib, os, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor
CACHE, TOOL = '.cache/webp', shutil.which('cwebp')
MIME = {'jpg': 'image/jpeg', 'png': 'image/png', 'webp': 'image/webp'}
def _one(path):
    raw, kind = open(path, 'rb').read(), path.rsplit('.', 1)[1]
    if TOOL and kind != 'webp':
        how = ['-lossless', '-z', '9'] if kind == 'png' else ['-q', '85', '-m', '6', '-sharp_yuv']
        out = '%s/%s.webp' % (CACHE, hashlib.sha1(raw + ' '.join(how).encode()).hexdigest())
        if not os.path.exists(out):
            os.makedirs(CACHE, exist_ok=True); tmp = '%s.%d.tmp' % (out, os.getpid())
            subprocess.run([TOOL, '-quiet'] + how + [path, '-o', tmp], check=True); os.replace(tmp, out)
        small = open(out, 'rb').read()
        if len(small) < len(raw): raw, kind = small, 'webp'
    return 'data:' + MIME[kind] + ';base64,' + base64.b64encode(raw).decode()
def uris(paths):  # data urls in the order of the paths
    with ThreadPoolExecutor(os.cpu_count() or 4) as p: return list(p.map(_one, paths))
def named(pairs):  # {name: data url} out of [(name, path)]
    return dict(zip([n for n, _ in pairs], uris([f for _, f in pairs])))
if not TOOL: print('  no cwebp on this machine: pictures go in as they are, the game is about 10 MB heavier')
