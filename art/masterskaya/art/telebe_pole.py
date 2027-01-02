"""Бунт учеников медресе: та же сборка, что у pole.py, но со своей сценой из telebe.py. python3 telebe_pole.py telebe 720 405 8 [экспозиция или -] [проход/всего]  -> ev_telebe.png"""
import os
_p = os.path.dirname(os.path.abspath(__file__)) + '/'; _k = "E_ = globals()[NAME]()"; _t0 = open(_p + 'pole.py').read(); assert _k in _t0
exec(compile(_t0.replace(_k, "[exec(compile(open(H0 + f_).read(), f_, 'exec')) for f_ in ()]\nfor f_ in ('mugam.py', 'dervish.py', 'telebe.py'): exec(compile(open(H0 + f_).read(), f_, 'exec'))\n" + _k), 'pole', 'exec'))
