#!/bin/bash
# mastera35.sh lo m_dervis_1 m_asiq_1 … : каждый портрет отдельным билетом в очереди рендера, чтобы проходить между большими картинами
cd "$(dirname "$0")"; export KHAN_WS="$PWD/../ws"; m=$1; shift
for p in "$@"; do ART=1 bash ../../../khanates-team/heavy.sh ~/khanates-blender/bin/python mastera35.py $p $m 2>&1 | grep -E 'DONE|METAL|Error|error|Traceback|MemoryError' ; done
