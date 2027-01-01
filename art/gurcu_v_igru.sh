#!/bin/zsh
# ART-40: готовый зал Грузии в игру. zsh art/gurcu_v_igru.sh zal.png zal.json  (после kuski.sh). Сдвиги подписей писца, бека, наследника и просителя посчитал podpisi.py
set -e; A=${0:a:h}; O=$A/../src/img/court_geo
python=~/khanates-blender/bin/python; $python $A/masterskaya/art/gotovo.py $1 $2 $O
$python - $O.json <<'P'
import json, sys
f = sys.argv[1]; J = json.load(open(f)); S = J['SEATS']
for k, d in (('ledger', 19.3), ('bek', -10.5), ('heir', -14.0), ('petitioner', -10.5)):
    if k in S: l, t, h, w = S[k]; S[k] = [l, round(t + d, 1), round(min(90 - t - d, h - min(0, d)), 1), w]
open(f, 'w').write(json.dumps(J, separators=(', ', ': '))); print(S)
P
