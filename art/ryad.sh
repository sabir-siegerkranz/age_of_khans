#!/bin/zsh
# Портреты мастеров списком, по одному. zsh art/ryad.sh lo m_axund_1 m_asiq_1 …  (hi — чистовые)
H=${0:a:h}; cd $H/portraits; export KHAN_WS=$H/ws ART=1; q=$1; shift
P=${KHAN_PY:-../../../Khanates/.claude/portraits-ws/venv/bin/python}
for i in $@; do bash ../../../khanates-team/heavy.sh nice $P -B masters.py $i $q 2>&1 | grep -v "^Saved\|^Time\|^Fra:\|^$" | tail -4; done
