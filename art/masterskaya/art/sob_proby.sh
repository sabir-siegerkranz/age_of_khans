#!/bin/bash
# пробы картин событий: sob_proby.sh имя имя:x0,x1,y0,y1 …; с рамкой — кусок чистовой в её размере (kr_имя.png), без рамки — вся картина 720 на 405 (ev_имя_proba.png)
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; export GAME="$(cd ../../.. && pwd)"; PY=~/khanates-blender/bin/python; bad=0
for a in "$@"; do n=${a%%:*}; L=/tmp/khanates-proba-$n.log; s=$(date +%s)
  if [ "$a" != "$n" ]; then KRUPNO=${a#*:} $PY -W ignore pole.py $n 1600 900 12 > $L 2>&1; r=$?
  else [ -f ev_$n.png ] && mv ev_$n.png ev_$n.bylo.png; $PY -W ignore pole.py $n 720 405 12 > $L 2>&1; r=$?; [ $r = 0 ] && mv ev_$n.png ev_${n}_proba.png; [ -f ev_$n.bylo.png ] && mv ev_$n.bylo.png ev_$n.png; fi
  grep -iE 'error|line |ГОТОВО|КУСОК' $L | cut -c1-200; echo "$n код $r, $(( $(date +%s)-s )) с"; [ $r = 0 ] || bad=1
done; exit $bad
