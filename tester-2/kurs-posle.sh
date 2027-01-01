#!/bin/bash
# Сверка курса после выпуска: восемь кадров нового dev в состояниях эталонов. Chrome берёт сам, поэтому только через очередь, из любой папки:
#   bash <khanates-team>/heavy.sh bash <khanates-team>/tester-2/kurs-posle.sh <папка проверки> <папка снимков> <метка, 0101-vypusk2> <прошлая метка, 0101-okna>
set -e; T=$(cd "$(dirname "$0")/.." && pwd); D=$1; O=$2; M=$3; B=$4; [ -n "$B" ] || { sed -n 2,3p "$0"; exit 2; }
mkdir -p "$O"; O=$(cd "$O" && pwd); cd "$D"; [ -z "$(git status --porcelain)" ] || { echo "в папке проверки есть правки"; git status --short; exit 3; }
git fetch -q; git checkout -q --detach origin/dev; git log -1 --oneline | tee "$O/hash.txt"
# снимаем вышедшую сборку, а не собранную заново: её и видит игрок
KH_FILE="$D/Khanates.html" node "$T/tester-2/kurs.js" "$O" 1,2,3,4,5,6,7,8 > "$O/zhurnal.txt" 2>&1; tail -1 "$O/zhurnal.txt"
"$T/.venv/bin/python" "$T/tester-2/kurs-list.py" "$O" "$M" "$B"
# лист сравнения на каждый кадр: куски карты заданы, потому что земля вокруг расходится целиком
mkdir -p "$O/sravni"; i=0
for c in "640,200,480,270 900,330,480,270 560,760,720,140" "0,80,500,310 640,200,480,270" "900,480,420,240 640,200,480,270" "" "" "40,250,560,315 820,200,320,180" "" ""; do i=$((i+1)); echo "== $i"
  "$T/.venv/bin/python" "$T/tools/sravni.py" "$T"/specs/ui/etalon/$i-*.jpg "$O/$i.png" "$O/sravni/$i.jpg" $c; done | tee "$O/sravni.txt"
grep errs "$O/zhurnal.txt"
