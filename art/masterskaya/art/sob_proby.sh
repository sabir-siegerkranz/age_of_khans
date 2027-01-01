#!/bin/bash
# пробы картин событий: sob_proby.sh имя имя:x0,x1,y0,y1 имя#место:x0,x1,y0,y1 …; с рамкой — кусок чистовой в её размере (kr_имя.png или kr_имя_место.png), без рамки — вся картина 720 на 405 (ev_имя_proba.png)
# pered.txt рядом — пробы, которые ближайший билет посчитает раньше своих (тот же вид записи), файл при этом убирается
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; export GAME="$(cd ../../.. && pwd)"; PY=~/khanates-blender/bin/python; bad=0
[ -f pered.txt ] && { set -- $(cat pered.txt) "$@"; rm pered.txt; }
for a in "$@"; do i=${a%%:*}; n=${i%%#*}; m=""; [ "$i" != "$n" ] && m=_${i#*#}; L=/tmp/khanates-proba-$n$m.log; s=$(date +%s)
  if [ "$a" != "$i" ]; then KRUPNO=${a#*:} $PY -W ignore pole.py $n 1600 900 12 > $L 2>&1; r=$?; [ $r = 0 ] && [ -n "$m" ] && mv kr_$n.png kr_$n$m.png
  else [ -f ev_$n.png ] && mv ev_$n.png ev_$n.bylo.png; $PY -W ignore pole.py $n 720 405 12 > $L 2>&1; r=$?; [ $r = 0 ] && mv ev_$n.png ev_${n}_proba.png; [ -f ev_$n.bylo.png ] && mv ev_$n.bylo.png ev_$n.png; fi
  grep -iE 'error|line |ГОТОВО|КУСОК|ПАМЯТЬ' $L | cut -c1-200; echo "$n$m код $r, $(( $(date +%s)-s )) с"; [ $r = 0 ] || bad=1
done; exit $bad
