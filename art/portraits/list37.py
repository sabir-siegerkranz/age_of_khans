"""list37.py <куда.jpg> [bylo] [2]: пятёрка в ряд из ws/out; bylo — сверху прежние карточки, снизу новые и плитки 120×150."""
import sys, io, subprocess
from PIL import Image
I = ('r_geo r_qaj r_eri r_tal r_urm' if '2' in sys.argv else 'r_kar r_qub r_shk r_shr r_gan').split(); O = lambda n: Image.open(f'../ws/out/{n}.jpg').convert('RGB')
if 'bylo' in sys.argv:
    W = Image.new('RGB', (1500, 920), '#1a1410')
    for i, n in enumerate(I):
        old = Image.open(io.BytesIO(subprocess.check_output(['git', 'show', f'origin/dev:src/img/por/{n}.jpg']))); new = Image.open(f'../../src/img/por/{n}.jpg')
        W.paste(old, (i * 300, 0)); W.paste(new, (i * 300, 385)); W.paste(new.resize((120, 150), 1), (i * 300 + 90, 768))
else:
    W = Image.new('RGB', (1800, 450)); [W.paste(O(n).resize((360, 450), 1), (i * 360, 0)) for i, n in enumerate(I)]
W.save(sys.argv[1], quality=90)
