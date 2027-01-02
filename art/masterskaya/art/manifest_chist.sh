#!/bin/bash
# чистовой картины «манифест о Грузии», проходы по 32 на процессоре (на видеокарте сцена не влезает в 5 ГБ): ART=1 bash <khanates-team>/heavy.sh bash <полный путь>/manifest_chist.sh K  (K = 1, 2 или 3; готовый проход не пересчитывает)
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; export GAME="$(cd ../../.. && pwd)"; k=$1; [ -f ev_manifest_p$k.png ] && exit 0; s=$(date +%s)
METAL=0 ~/khanates-blender/bin/python -W ignore manifest_pole.py manifest 1600 900 32 - $k/3 > /tmp/khanates-sob-manifest-$k.log 2>&1; r=$?
grep -iE 'error|line |ГОТОВО|ПРОХОД|ПАМЯТЬ пик|ПАМЯТЬ больше' /tmp/khanates-sob-manifest-$k.log | cut -c1-200; echo "manifest $k/3 код $r, $(( $(date +%s)-s )) с"; exit $r
