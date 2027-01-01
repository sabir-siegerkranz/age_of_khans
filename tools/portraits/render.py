# Batch driver. Renders every person of cast.everyone() that has no finished file yet,
# one Blender process per person, and rewrites manifest.json after each one.
#   KHAN_WS=<workspace> python render.py            # everything that is missing
#   python render.py r_kar p_az_                    # ids or id prefixes
#   python render.py --force r_kar                  # redo
#   python render.py --sheet NAME id id ...         # contact sheet of finished masters into docs/portraits
import sys, os, json, subprocess, time, hashlib

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'src', 'img', 'por'); DOCS = os.path.join(ROOT, 'docs', 'portraits')
SIZE = (420, 525, 40)   # render size and samples; the card is 300x375


def one(pid):
    from khan import Man
    from mh import WS
    import post, cast
    C = [c for c, m in cast.everyone() if m['id'] == pid][0]; seed = int(hashlib.md5(pid.encode()).hexdigest()[:6], 16)
    md = os.path.join(WS, 'out'); os.makedirs(md, exist_ok=True); png = os.path.join(md, pid + '.png')
    t = time.time(); M = Man(C, seed).build(); fc = M.shoot(png, *SIZE)
    im = post.oil(png, C.get('tint', (74, 58, 42)), seed, C.get('light', {}).get('side', -1), fc); im.save(os.path.join(md, pid + '.jpg'), quality=93)
    os.makedirs(OUT, exist_ok=True)
    post.save_card(im, os.path.join(OUT, pid + '.jpg'))
    print('DONE %s %.0fs' % (pid, time.time() - t))


def manifest():
    import cast
    E = [m for c, m in cast.everyone() if os.path.exists(os.path.join(OUT, m['id'] + '.jpg'))]
    mf = os.path.join(OUT, 'manifest.json'); old = json.load(open(mf)) if os.path.exists(mf) else []; ids = {m['id'] for m in E}; hats = {m['id']: {k: m[k] for k in ('hat', 'beard') if k in m} for m in old}
    for m in E:   # the hat and the beard are written by hand, by the finished picture: the court is dressed by it (src/faces.js)
        m.update(hats.get(m['id'], {}))
    E += [m for m in old if m['id'] not in ids and m['id'].startswith('m_')]   # the masters are painted elsewhere
    json.dump(E, open(os.path.join(OUT, 'manifest.json'), 'w'), ensure_ascii=False, indent=0); return E


def sheet(name, ids, cols=8, w=225):
    from PIL import Image, ImageDraw
    from mh import WS
    h = int(w * 1.25); g = 6; rows = (len(ids) + cols - 1) // cols; S = Image.new('RGB', (cols * (w + g) + g, rows * (h + g + 12) + g), (24, 19, 16)); d = ImageDraw.Draw(S)
    for i, pid in enumerate(ids):
        f = os.path.join(WS, 'out', pid + '.jpg')
        if not os.path.exists(f): continue
        x = g + (i % cols) * (w + g); y = g + (i // cols) * (h + g + 12); S.paste(Image.open(f).resize((w, h), Image.LANCZOS), (x, y)); d.text((x + 2, y + h), pid, fill=(190, 170, 130))
    os.makedirs(DOCS, exist_ok=True); p = os.path.join(DOCS, name + '.jpg'); S.save(p, quality=86); print(p)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--one': one(a[1]); sys.exit()
    import cast
    ids = [m['id'] for c, m in cast.everyone()]
    if a and a[0] == '--sheet':
        sel = [i for i in ids if any(i == q or (q.endswith('_') and i.startswith(q)) for q in a[2:])] if len(a) > 2 else ids; sheet(a[1], sel, cols=int(os.environ.get('COLS', 8))); sys.exit()
    force = '--force' in a; a = [x for x in a if x != '--force']
    sel = [i for i in ids if not a or any(i == q or (q.endswith('_') and i.startswith(q)) for q in a)]
    for pid in sel:
        if os.path.exists(os.path.join(OUT, pid + '.jpg')) and not force: continue
        r = subprocess.run(['nice', '-n', '15', sys.executable, os.path.abspath(__file__), '--one', pid], capture_output=True, text=True)
        tail = [l for l in r.stdout.splitlines() if l.startswith('DONE')] or ['FAIL ' + pid + ' ' + r.stderr.strip()[-600:]]
        print(tail[0], flush=True); manifest()
