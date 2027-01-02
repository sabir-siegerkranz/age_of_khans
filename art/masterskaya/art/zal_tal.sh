#!/bin/bash
# зал Талыша или Гиляна: zal_tal.sh tal|gil ширина высота проходы выход.png [имена]; журнал рядом с выходом
cd "$(dirname "${BASH_SOURCE[0]}")/../lyudi/dvor"; [ "$1" = gil ] && export STENA=gil; export HALL=hall_tal.py; [ -n "$6" ] && export ONLY=$6
~/khanates-blender/bin/python -W ignore -B divan.py $2 $3 $4 $5 > ${5%.png}.log 2>&1; echo "код $?"; grep -E 'Error|line |^no |ГОТОВО' ${5%.png}.log | tail -5
