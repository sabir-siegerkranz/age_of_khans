"""python3 art/podpisi_json.py Грузия зал.json — подписи дивана по настоящим местам голов из рендера, а не по расчёту"""
import json, sys, os, io, contextlib
A = os.path.dirname(os.path.abspath(__file__)); s = open(A + '/podpisi.py').read().replace('os.path.abspath(__file__)', repr(A + '/podpisi.py'))
with contextlib.redirect_stdout(io.StringIO()): exec(s)
im, f = sys.argv[1:3]; J = json.load(open(f)); G0 = iz_mest(*Z[im], stoit.get(im, set())); G = {}
for n, b in J.items():
    k = G0[n][4] / .11; u = b['head'][0] * 10; v = b['top'] * 10; w = b['width'] * 5; c = b['left'] * 10; G[n] = (u, v, v + .10 * k, v + .32 * k, .11 * k, c - w, c + w, 0)
podbor(im, G)
