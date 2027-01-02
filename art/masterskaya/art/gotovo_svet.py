"""gotovo.py для светлого зала: верх и правый край темнеют слабее, чтобы свод с фонарём и люди справа остались видны. Вызов тот же."""
import os
_s = open(os.path.dirname(os.path.abspath(__file__)) + '/gotovo.py').read()
for a, b in (('(.34 + .66 * s(.0, .30, y))', '(.60 + .40 * s(.0, .22, y))'), ('(1 - .30 * s(.62', '(1 - .12 * s(.62')): assert a in _s; _s = _s.replace(a, b)
exec(compile(_s, 'gotovo', 'exec'))
