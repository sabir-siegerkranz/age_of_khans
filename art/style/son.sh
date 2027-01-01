#!/bin/bash
# Две миниатюры конца партии: рисунок, растр, краска.  bash son.sh [suqut bayram]   PY — python с numpy, pillow, resvg_py
cd "$(dirname "$0")"; PY=${PY:-python3}; D=../../src/img/son; mkdir -p $D; L=${*:-suqut bayram}; $PY mini_son.py $L
for k in $L; do nice $PY rast.py out/son_$k.svg out/son_$k.png 2.4 && nice $PY paint.py out/son_$k.png $D/$k.webp 900 72; done; ls -la $D
