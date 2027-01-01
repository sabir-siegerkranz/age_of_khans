#!/bin/zsh
# ART-40: готовый зал Грузии в игру. zsh art/gurcu_v_igru.sh zal.png zal.json  (после kuski.sh). Сдвиги подписей: писец и бек — podpisi.py, проверены dev-ui в игре; купец проситель и место казны — расчёт dev-ui по той же пробе
set -e; A=${0:a:h}; O=$A/../src/img/court_geo
python=~/khanates-blender/bin/python; $python $A/masterskaya/art/gotovo.py $1 $2 $O
$python - $O.json <<'P'
import json, sys
f = sys.argv[1]; J = json.load(open(f)); S = J['SEATS']
for k, d in (('ledger', 19.3), ('bek', -10.5), ('bazaar', 5), ('petition', 1)):
    if k in S: l, t, h, w = S[k]; S[k] = [l, round(t + d, 1), round(min(90 - t - d, h - d), 1), w]   # нижний край места не двигается
J['head']['ledger'][0] = 125.0   # подпись казны левее: не на бороде писца, а на кувшине и ковре
open(f, 'w').write(json.dumps(J, separators=(', ', ': '))); print(S)
P
