#!/bin/bash
# Миниатюры события: рисунок, растр, краска.  bash ev.sh [имя ...]   PY — python с numpy, pillow, resvg_py
cd "$(dirname "$0")"; PY=${PY:-python3}; L=${*:-dvor din kilse ticaret ceng tebiet elci}; $PY mini_hadise.py $L
for k in $L; do nice $PY rast.py out/ev_$k.svg out/ev_$k.png 2.4 && for q in 74 68 62 56 50 44; do nice $PY paint.py out/ev_$k.png out/ev_$k.webp 620 $q; [ $(stat -f%z out/ev_$k.webp) -le 80000 ] && break; done; done; ls -la out/ev_*.webp
