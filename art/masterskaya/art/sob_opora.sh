#!/bin/bash
# опоры числом, без рендера: sob_opora.sh имя имя … ; что искать — в opora.py
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1; export GAME="$(cd ../../.. && pwd)"; PY=~/khanates-blender/bin/python
for n in "$@"; do s=$(date +%s); OPORA=1 $PY -W ignore pole.py $n 1600 900 1 > /tmp/khanates-opora-$n.log 2>&1; r=$?; grep -E 'Error|line |ВИСИТ|КРАЙ|ОБРУЧ|ОПОРЫ|ПРОПУСК|ПАМЯТЬ' /tmp/khanates-opora-$n.log | cut -c1-260; echo "$n код $r, $(( $(date +%s)-s )) с"; done
