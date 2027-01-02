#!/bin/bash
# deti46.sh lo k_az_1 … : каждый портрет отдельным билетом в очереди рендера
cd "$(dirname "$0")"; export KHAN_WS="$PWD/../ws"; m=$1; shift
for p in "$@"; do ART=1 bash ../../../khanates-team/heavy.sh ~/khanates-blender/bin/python deti46.py $p $m 2>&1 | grep -vE '^Saved|^Fra|^$' | tail -9 ; done
