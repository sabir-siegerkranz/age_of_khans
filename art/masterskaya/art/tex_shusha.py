"""Узоры картины «убийство в Шуше»: роспись стены покоя по тёмной бирюзе, ночь над Шушой с полной луной, ночное шебеке, полосатый шёлк одеяла. python3 tex_shusha.py -> shusha/*.png
Рисует кистями tex_mugam.py, свои только краски и луна."""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; s_ = open(H + 'tex_mugam.py').read(); s_ = s_[:s_.index('S_ = Image.new')]
for a, b in (("O = H + 'mugam/'", "O = H + 'shusha/'"), ("reshetka('stena', (126, 26, 30, 255), (206, 156, 72, 255), (84, 14, 22, 255)", "reshetka('stena', (22, 74, 82, 255), (206, 156, 72, 255), (10, 42, 50, 255)"),
             ("g.polygon([(a * T, b * T) for a, b in kr], fill=(255, 244, 214))", "g.ellipse(((mx - mr) * T, (my - mr) * T, (mx + mr) * T, (my + mr) * T), fill=(255, 244, 214))")): assert a in s_, a; s_ = s_.replace(a, b)
s_ = '\n'.join(l for l in s_.split('\n') if not l.startswith(("reshetka('parcha_a'", "kusty('parcha_b'")))
exec(compile(s_, 'tex_mugam', 'exec'))
