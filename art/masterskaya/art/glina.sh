#!/bin/bash
# серая сцена зала: glina.sh hall_sirvan.py [ширина высота проходы]; кадр ложится рядом: glina_<зал>.png
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; s=$(date +%s); o=glina_${1%.py}.png
HALL=$1 ~/khanates-blender/bin/python -W ignore -B glina.py ${2:-480} ${3:-270} ${4:-16} $o > /tmp/khanates-glina.log 2>&1; r=$?; grep -E 'Error|line |ГОТОВО|фонарь' /tmp/khanates-glina.log | cut -c1-220; echo "$1 код $r, $(( $(date +%s)-s )) с"; exit $r
