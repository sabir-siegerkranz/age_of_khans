#!/bin/bash
# KADRY=<folder with bylo.html and stalo.html> bash para.sh zagruzka|kadry|zhivo: both builds in mirrored order, so that a busy machine weighs on both alike
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../khanates-vypusk" || exit 2; K=$KADRY; L=$K/$1.log; : > "$L"; r() { echo "### $1 $(uptime | sed 's/.*averages*: //')" | tee -a "$L"; }
case $1 in
zagruzka) for b in stalo bylo bylo stalo stalo bylo bylo stalo; do r $b; KH_FILE=$K/$b.html node tools/load.js 2>&1 | tee -a "$L"; done; node "$D/schet.js" | tee -a "$L" ;;
kadry) for b in bylo stalo stalo bylo; do r $b; KH_FILE=$K/$b.html node tools/perf.js places=Şuşa,Bakı 2>&1 | tee -a "$L"; done ;;
zhivo) for b in bylo stalo stalo bylo; do r $b; KH_FILE=$K/$b.html node "$D/../../tools/zhivo.js" 2>&1 | tee -a "$L"; done ;;
*) echo "zagruzka, kadry or zhivo"; exit 2 ;; esac; exit 0
