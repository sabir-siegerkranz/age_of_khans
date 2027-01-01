#!/bin/zsh
# Чистовой зал кусками: четыре рендера по отдельности, потом склейка. Запуск: HALL=hall_baku.py GAME=папка_игры zsh art/kuski.sh имя [проходов] [очередь]
cd ${0:a:h}/../lyudi/dvor; n=$1; s=${2:-48}; q=(${@:3}); y=~/khanates-blender/bin/python
export KUSKI=${KUSKI:-0,.48,.52,1 .48,.48,1,1 0,0,.52,.52 .48,0,1,.52}   # свои куски: x0,y0,x1,y1 долями кадра, y снизу, через пробел, внахлёст на .04
i=0; for c in ${=KUSKI}; do i=$((i+1)); [ -f $n-$i.png ] || $q nice $y -B divan.py 1920 1080 $s $n-$i.png $c > $n-$i.log 2>&1; done
$y - $n <<'P'
import os, sys, numpy as np; from PIL import Image
n = sys.argv[1]; W, H = 1920, 1080; A = np.zeros((H, W, 3)); w = np.zeros((H, W, 1))
for i, (x0, y0, x1, y1) in enumerate([tuple(map(float, c.split(','))) for c in os.environ['KUSKI'].split()]):
    a = np.asarray(Image.open(f'{n}-{i+1}.png').convert('RGB')).astype(float); h, b = a.shape[:2]; X = min(int(x0 * W), W - b); Y = min(H - int(y1 * H), H - h)
    rx = np.minimum((np.arange(b) + 1) / 70 if x0 else 9, (b - np.arange(b)) / 70 if x1 < 1 else 9); ry = np.minimum((np.arange(h) + 1) / 70 if y1 < 1 else 9, (h - np.arange(h)) / 70 if y0 else 9)
    m = np.clip(np.broadcast_to(rx, b), 0, 1)[None, :, None] * np.clip(np.broadcast_to(ry, h), 0, 1)[:, None, None]; A[Y:Y+h, X:X+b] += a * m; w[Y:Y+h, X:X+b] += m
Image.fromarray((A / np.maximum(w, 1e-6)).clip(0, 255).astype('uint8')).save(n + '.png'); print('ГОТОВО', n)
P
