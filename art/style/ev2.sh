#!/bin/bash
# Миниатюры частых событий: рисунок, растр, краска, сразу в src/img/ev.  bash ev2.sh [имя ...]   PY — python с numpy, pillow, resvg_py
cd "$(dirname "$0")"; PY=${PY:-python3}; D=../../src/img/ev; mkdir -p $D; L=${*:-novruz ulduz cekirtke asiq toy ov kahriz hekim xettat xalca qurban qacaq}; $PY mini_ev2.py $L
for k in $L; do nice $PY rast.py out/ev_$k.svg out/ev_$k.png 2.4 && for q in 70 62 56 50 44 38; do nice $PY paint.py out/ev_$k.png $D/ev_$k.webp 620 $q; [ $(stat -f%z $D/ev_$k.webp) -le 72000 ] && break; done; done; ls -la $D
