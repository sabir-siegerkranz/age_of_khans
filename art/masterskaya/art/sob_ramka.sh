#!/bin/bash
# кусок чистовой тремя проходами по 32, для вклейки: sob_ramka.sh имя#место:x0,x1,y0,y1 -> kr_имя_место_p1..3.png, потом vkleit.py
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; export GAME="$(cd ../../.. && pwd)"; PY=~/khanates-blender/bin/python; i=${1%%:*}; n=${i%%#*}; m=${i#*#}
for k in 1 2 3; do L=/tmp/khanates-ramka-$n-$k.log; s=$(date +%s)
  KRUPNO=${1#*:} $PY -W ignore pole.py $n 1600 900 32 0 $k/3 > $L 2>&1; r=$?; [ $r = 0 ] && mv kr_$n.png kr_${n}_${m}_p$k.png || r=1
  grep -iE 'error|line |КУСОК|ПАМЯТЬ' $L | cut -c1-200; echo "$n $m $k/3 код $r, $(( $(date +%s)-s )) с"; [ $r = 0 ] || exit 1
done
