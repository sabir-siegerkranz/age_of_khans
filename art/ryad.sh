#!/bin/zsh
# Портреты мастеров списком, по одному. zsh art/ryad.sh lo m_axund_1 m_asiq_1 …  (hi — чистовые). Правители: SCR=praviteli.py zsh art/ryad.sh lo r_kar …
H=${0:a:h}; cd $H/portraits; export KHAN_WS=$H/ws ART=1 SCR; q=$1; shift
P=${KHAN_PY:-../../../Khanates/.claude/portraits-ws/venv/bin/python}
bash ../../../khanates-team/heavy.sh zsh -c 'P=$1; q=$2; shift 2; for i in $@; do nice $P -B ${SCR:-masters.py} $i $q 2>&1 | grep "DONE\|rror\|губы"; done' ryad $P $q $@   # весь список одним местом в очереди: не дольше 15 минут
