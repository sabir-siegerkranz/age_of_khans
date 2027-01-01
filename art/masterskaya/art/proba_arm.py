"""купцы: верблюд, сумка, тюки и пломба крупно, без рендера (точки в буфер глубины)   python proba_arm.py"""
import sys, os
_h = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, _h); from vid import vid
sys.argv = [_h + 'pole.py', 'armenians', '1600', '900', '8']; s = open(_h + 'pole.py').read(); exec(compile(s[:s.index("if os.environ.get('SUHO')")].replace('os.path.abspath(__file__)', repr(_h + 'pole.py')), 'pole', 'exec'), globals())
A = [o for o in D.objects if o.type in ('MESH', 'CURVE')]; bpy.context.view_layer.update()
def kusok(n, x0, x1, y0, y1, k): f = 1600 * LN / 36; X, Y = (x0 + x1) / 2 - 800, 450 - (y0 + y1) / 2; d = (sc.camera.matrix_world.to_3x3() @ Vector((X, Y, -f))).normalized(); w, h = x1 - x0, y1 - y0; vid(_h + f'vid_{n}.png', A, tuple(CAM), tuple(Vector(CAM) + d), (f * f + X * X + Y * Y) ** .5 * 36 / w, int(w * k), int(h * k), (-.74, -.58, .40)); print('ВИД', n)
kusok('golova', 700, 860, 50, 300, 5); kusok('sumka', 400, 620, 120, 310, 4); kusok('tyuki', 70, 450, 320, 510, 3); kusok('plomba', 210, 620, 480, 670, 3)
