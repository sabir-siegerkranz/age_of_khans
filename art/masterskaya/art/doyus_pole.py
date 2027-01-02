"""Бой: та же сборка, что у pole.py, со своей сценой из doyus.py. python3 doyus_pole.py battle 720 405 12 [экспозиция или -] [проход/всего] -> ev_battle.png"""
import os
_p = os.path.dirname(os.path.abspath(__file__)) + '/'; _k = "E_ = globals()[NAME]()"; _t0 = open(_p + 'pole.py').read(); assert _k in _t0
exec(compile(_t0.replace(_k, "for f_ in ('mugam.py', 'ohota.py', 'doyus.py'): exec(compile(open(H0 + f_).read(), f_, 'exec'))\n" + _k), 'pole', 'exec'))
