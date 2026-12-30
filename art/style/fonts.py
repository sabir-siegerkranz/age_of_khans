"""Шрифты для игры: урезать до нужных знаков.  python3 fonts.py -> ../../src/img/dvor/*.woff2"""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools import subset
U = set(range(0x20, 0x7f)) | set(range(0xa0, 0x180)) | {0x18f, 0x259, 0x1c4, 0x1e6, 0x1e7} | set(range(0x2010, 0x2027)) | {0x2030, 0x2032, 0x2033, 0x2039, 0x203a, 0x20bc, 0x2212, 0x2190, 0x2192, 0x25b2, 0x25bc, 0x2605, 0xd7}
O = '../../src/img/dvor/'; os.makedirs(O, exist_ok=True)
for n, ax in (('Cormorant', {'wght': 700}), ('Alegreya', {'wght': (400, 800)})):
    f = inst(TTFont(f'fonts/{n}.ttf'), ax); o = subset.Options(); o.flavor = 'woff2'; o.layout_features = ['kern', 'liga', 'lnum', 'tnum', 'onum', 'ccmp', 'locl', 'mark']; s = subset.Subsetter(o); s.populate(unicodes=U); s.subset(f); p = f'{O}{n}.woff2'; f.flavor = 'woff2'; f.save(p)
    c = TTFont(p).getBestCmap(); print(p, os.path.getsize(p)//1024, 'KB', 'нет:', [x for x in 'əƏğĞıİöÖşŞüÜçÇ–−’“”' if ord(x) not in c])
