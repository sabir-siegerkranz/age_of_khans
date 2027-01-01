#!/bin/bash
# проба зала с людьми: proba_zala.sh hall_sirvan.py выход.png 960 540 8 [имя,имя] ; готовый кадр и json рамок рядом
cd "$(dirname "${BASH_SOURCE[0]}")/../lyudi/dvor" || exit 1; export HALL=$1 GAME="$(cd ../../../.. && pwd)"; [ -n "$6" ] && export ONLY=$6; s=$(date +%s)
~/khanates-blender/bin/python -W ignore -B divan.py $3 $4 $5 "$2" > /tmp/khanates-zal.log 2>&1; r=$?; grep -iE 'error|line |^no |ГОТОВО' /tmp/khanates-zal.log | cut -c1-220; echo "$HALL код $r, $(( $(date +%s)-s )) с"; exit $r
