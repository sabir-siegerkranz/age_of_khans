#!/bin/bash
# Сцена двора целиком без Chrome: bash scene.sh kar|shr|geo|gaz|rus.  PY — python с numpy, pillow, resvg_py
cd "$(dirname "$0")"; PY=${PY:-python3}; C=$1; O=out
if [ "$C" = kar ]; then $PY mini.py; S=mini M=men; else $PY scenes.py $C; S=scene_$C M=men_$C; fi
nice $PY rast.py $O/$S.svg $O/$S.png 2 $O/${M}_w.svg $O/${M}_w.png 2 $O/${M}_b.svg $O/${M}_b.png 2 && nice $PY paint.py $O/$S.png $O/$S.webp 1840 $([ "$C" = shr ] && echo 70 || echo 74) && nice $PY men.py $O/${M}_w.png $O/${M}_b.png $O/$M.webp 972 80 && $PY look.py $C 11 $O/look-$C.jpg
