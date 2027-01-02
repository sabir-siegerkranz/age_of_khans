#!/bin/bash
# чистовая купцов тремя рамками по три прохода (целый кадр не влезает в предел памяти), потом сшить и свести: bash kupcy_chist.sh -> ev_armenians.png
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; PY=~/khanates-blender/bin/python; HV=../../../../khanates-team/heavy.sh
for f in a:0,.38 b:.33,.71 c:.66,1; do m=${f%%:*}; for k in 1 2 3; do [ -f kr_armenians_${m}_p$k.png ] && continue
  KRUPNO=${f#*:},0,1 ART=1 nice -n 10 bash $HV $PY -W ignore kupcy_pole.py armenians 1600 900 32 0 $k/3 > /tmp/khanates-kupcy-$m-$k.log 2>&1 && mv kr_armenians.png kr_armenians_${m}_p$k.png || { echo "рамка $m проход $k упала"; grep -iE 'error|line |ПАМЯТЬ' /tmp/khanates-kupcy-$m-$k.log | tail -3; exit 1; }
done; done
$PY sshit.py armenians a 0,.38 b .33,.71 ab && $PY sshit.py armenians ab 0,.71 c .66,1 vse && $PY - <<'PYEOF'
import numpy as np; from PIL import Image
im = np.mean([np.asarray(Image.open('kr_armenians_vse_p%d.png' % k).convert('RGB')).astype(float) for k in (1, 2, 3)], axis=0); assert im.shape[:2] == (900, 1600), im.shape
xx = np.linspace(0, 1, 1600)[None, :, None]; yy = np.linspace(0, 1, 900)[:, None, None]; st = lambda a, b, t: (lambda k: k * k * (3 - 2 * k))(np.clip((t - a) / (b - a), 0, 1)); L0 = im.min(axis=2, keepdims=True)   # то же затемнение под текст, что в sobytie.py, с ten=.90
m = (1 - .90 * st(.34, 1.02, xx)) * (1 - .30 * st(.10, 0, xx)) * (1 - .30 * st(.82, 1, yy)) * (1 - .12 * st(.16, 0, yy)); m = m + (1 - m) * st(225, 250, L0); im *= m * (1 - np.array([0, .07, .30]) * st(225, 250, L0)); Image.fromarray(im.clip(0, 255).astype('uint8')).save('ev_armenians.png'); print('ГОТОВО armenians')
PYEOF
