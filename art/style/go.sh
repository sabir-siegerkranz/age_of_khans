#!/bin/bash
# Сцена и три варианта: сборка картинок и снимки. PY — python с numpy, pillow, fonttools, uharfbuzz.  bash go.sh [mini|pages]
cd "$(dirname "$0")"; PY=${PY:-python3}; Q="bash ../../../khanates-team/heavy.sh nice"
[ "$1" != "" -a "$1" != mini ] || { $PY mini.py && $Q node shoot.js out/mini.svg,out/mini.png,1240,398,2 && nice $PY paint.py out/mini.png out/mini.jpg 1840 80; }
[ "$1" != "" -a "$1" != pages ] || $Q node shoot.js court-a.html,out/court-a.png,1366,768,1.5 court-a.html?few,out/court-a-few.png,1366,768,1.5 court-b.html,out/court-b.png,1366,768,1.5 court-b.html?few,out/court-b-few.png,1366,768,1.5 court-c.html,out/court-c.png,1366,768,1.5 states.html,out/states.png,1366,215,1.5 court-c.html?few,out/court-c-few.png,1366,768,1.5
[ "$1" = divan ] && { $PY mini_divan.py && $Q node shoot.js out/divan.svg,out/divan.png,1240,261,2 && nice $PY paint.py out/divan.png out/divan.jpg 1840 80; }
[ "$1" = realm ] && for t in fin prov; do $Q node shoot.js realm-bk.html?$t,out/realm-bk-$t.png,1366,768,1.5 realm-mn.html?$t,out/realm-mn-$t.png,1366,768,1.5 realm-cp.html?$t,out/realm-cp-$t.png,1366,768,1.5; done
true
