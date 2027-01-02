"""Купцы заново: та же сборка, что у pole.py, со сценой из kupcy.py. python kupcy_pole.py armenians 720 405 12 [экспозиция или -] [проход/всего] -> ev_armenians.png"""
import os
_p = os.path.dirname(os.path.abspath(__file__)) + '/'; _k = "E_ = globals()[NAME]()"; _t0 = open(_p + 'pole.py').read(); assert _k in _t0
exec(compile(_t0.replace(_k, "exec(compile(open(H0 + 'kupcy.py').read(), 'kupcy.py', 'exec'))\n" + _k), 'pole', 'exec'))
