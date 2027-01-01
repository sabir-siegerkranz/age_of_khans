#!/bin/bash
# KADRY=<folder> bash fit.sh 1280|2880|1366|1366-1748|1440-1790: ui-fit on stalo.html at one size, each its own ticket of the queue.
# A bare size is the first day of Karabakh, size-1790 the great realm of late-1790.json: the fault of UI-70 is seen only there.
# 1366 is among the sizes of the test only together with save=: the realm of 1790 there, and with 1366-1748 a game of Karabakh in its second year (save-kar.json of staroe.js)
cd "$(dirname "$0")/../../../khanates-vypusk" || exit 2; export KH_FILE=$KADRY/stalo.html; O=$KADRY/okna/fit-$1; mkdir -p "$O"
case $1 in 1366) a="size=1366 save=1790" ;; 1366-1748) a="size=1366 save=$KADRY/save-kar.json"; [ -f "$KADRY/save-kar.json" ] || { echo "no save-kar.json: staroe.js first"; exit 2; } ;; 1280|1440|1600|1920|2880) a="size=$1" ;; 1280-1790|1440-1790|1600-1790|1920-1790|2880-1790) a="size=${1%-*} save=1790" ;; *) echo "which size?"; exit 2 ;; esac
node tools/ui-fit-test.js "$O" $a > "$KADRY/okna/fit-$1.log" 2>&1; c=$?; n=$(ls "$O" | grep -c jpg); echo "fit $1 code $c, screens $n: $(tail -1 "$KADRY/okna/fit-$1.log" | cut -c1-200)"
[ "$n" -gt 20 ] || { echo "too few screens: nothing was really tested"; exit 1; }; exit $c
