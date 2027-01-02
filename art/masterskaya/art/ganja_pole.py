"""Штурм Гянджи: та же сборка, что у pole.py, но со своей сценой из ganja.py. python3 ganja_pole.py ganja 720 405 8 [экспозиция или -] [проход/всего]  -> ev_ganja.png"""
import os
_p = os.path.dirname(os.path.abspath(__file__)) + '/'; _k = "E_ = globals()[NAME]()"; _t0 = open(_p + 'pole.py').read(); assert _k in _t0
exec(compile(_t0.replace(_k, "for f_ in ('mugam.py', 'dervish.py', 'telebe.py', 'ganja.py'): exec(compile(open(H0 + f_).read(), f_, 'exec'))\n" + _k), 'pole', 'exec'))
