#!/bin/bash
# ткань людей Ширвана, 1,5–4 минуты на человека; посчитанное в cache/sirvan_* берётся готовым: tkan_sirvan.sh khan general …
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; bad=0
for n in "$@"; do s=$(date +%s); ~/khanates-blender/bin/python -W ignore lyudi_sirvan.py sim $n > /tmp/khanates-tkan-$n.log 2>&1; r=$?; echo "$n код $r, $(( $(date +%s)-s )) с, $(ls cache | grep -c sirvan_) в кэше"; [ $r = 0 ] || { bad=1; tail -3 /tmp/khanates-tkan-$n.log | cut -c1-250; }; done; exit $bad
