#!/bin/bash
# чистовые картин событий, три прохода по 32: sob_kuski.sh имя имя …; готовые проходы ev_имя_pK.png не пересчитывает
# запуск: ART=1 nice -n 10 bash <khanates-team>/heavy.sh bash <полный путь>/sob_kuski.sh meliks kehriz
set -o pipefail; cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; export GAME="$(cd ../../.. && pwd)"; PY=~/khanates-blender/bin/python; bad=0
for n in "$@"; do for k in 1 2 3; do
  [ -f ev_${n}_p$k.png ] && continue; s=$(date +%s)
  $PY -W ignore pole.py $n 1600 900 32 - $k/3 > /tmp/khanates-sob-$n-$k.log 2>&1; r=$?
  grep -iE 'error|line |ГОТОВО|ПРОХОД|ПАМЯТЬ пик|ПАМЯТЬ больше' /tmp/khanates-sob-$n-$k.log | cut -c1-200; echo "$n $k/3 код $r, $(( $(date +%s)-s )) с"; [ $r = 0 ] || { bad=1; break; }
done; done; exit $bad
