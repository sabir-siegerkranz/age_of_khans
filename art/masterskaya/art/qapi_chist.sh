#!/bin/bash
# чистовая ворот Баку рамками на процессоре (видеокарта и целый кадр не влезают в 5 ГБ): за запуск считает один недостающий кусок kr_baku1806_<рамка>_p<проход>.png; когда все есть — сшивает и сводит в ev_baku1806.png
# bash qapi_chist.sh [проходов=2]; повторять, пока не скажет ГОТОВО
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; export GAME="$(cd ../../.. && pwd)"; PY=~/khanates-blender/bin/python; HV=../../../../khanates-team/heavy.sh; N=${1:-2}
for f in a:0,.30 b:.26,.56 c:.52,1; do m=${f%%:*}; for k in $(seq 1 $N); do [ -f kr_baku1806_${m}_p$k.png ] && continue; s=$(date +%s)
  METAL=0 KRUPNO=${f#*:},0,1 ART=1 nice -n 10 bash $HV $PY -W ignore qapi_pole.py baku1806 1600 900 32 0 $k/3 > /tmp/khanates-qapi-$m-$k.log 2>&1 && mv kr_baku1806.png kr_baku1806_${m}_p$k.png || { echo "рамка $m проход $k упала"; grep -iE 'error|line |ПАМЯТЬ' /tmp/khanates-qapi-$m-$k.log | tail -3; exit 1; }
  echo "рамка $m проход $k: $(( $(date +%s)-s )) с, $(grep 'ПАМЯТЬ пик' /tmp/khanates-qapi-$m-$k.log)"; exit 0
done; done
$PY - $N <<'PYEOF'
import sys, numpy as np; from PIL import Image
N = int(sys.argv[1]); W, H = 1600, 900; A = np.zeros((H, W, 3)); w = np.zeros((1, W, 1))
for m, x0, x1 in (('a', 0, .30), ('b', .26, .56), ('c', .52, 1)):
    a = np.mean([np.asarray(Image.open('kr_baku1806_%s_p%d.png' % (m, k)).convert('RGB')).astype(float) for k in range(1, N + 1)], axis=0); b = a.shape[1]; X = min(int(round(x0 * W)), W - b); assert a.shape[0] == H, a.shape
    r = np.minimum((np.arange(b) + 1) / 50 if x0 else 9, (b - np.arange(b)) / 50 if x1 < 1 else 9).clip(0, 1)[None, :, None]; A[:, X:X + b] += a * r; w[:, X:X + b] += r
im = A / np.maximum(w, 1e-6); xx = np.linspace(0, 1, W)[None, :, None]; yy = np.linspace(0, 1, H)[:, None, None]; st = lambda a, b, t: (lambda k: k * k * (3 - 2 * k))(np.clip((t - a) / (b - a), 0, 1)); L0 = im.min(axis=2, keepdims=True)   # то же затемнение под текст, что в sobytie.py: ten=.78, verh=.05
m = (1 - .78 * st(.34, 1.02, xx)) * (1 - .30 * st(.10, 0, xx)) * (1 - .30 * st(.82, 1, yy)) * (1 - .05 * st(.16, 0, yy)); m = m + (1 - m) * st(225, 250, L0); im *= m * (1 - np.array([0, .07, .30]) * st(225, 250, L0)); Image.fromarray(im.clip(0, 255).astype('uint8')).save('ev_baku1806.png'); print('ГОТОВО baku1806')
PYEOF
