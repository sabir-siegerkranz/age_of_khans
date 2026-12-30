#!/bin/bash
# Сцена и три варианта: сборка картинок и снимки. PY — python с numpy, pillow, fonttools, uharfbuzz.  bash go.sh [mini|pages]
cd "$(dirname "$0")"; PY=${PY:-python3}; export LIGHT=1; Q="bash ../../../khanates-team/heavy.sh nice"
[ "$1" != "" -a "$1" != mini ] || { $PY mini.py && bash scene.sh kar; }
[ "$1" != "" -a "$1" != pages ] || $Q node shoot.js court-a.html,out/court-a.png,1366,768,1.5 court-a.html?few,out/court-a-few.png,1366,768,1.5 court-b.html,out/court-b.png,1366,768,1.5 court-b.html?few,out/court-b-few.png,1366,768,1.5 court-c.html,out/court-c.png,1366,768,1.5 states.html,out/states.png,1366,215,1.5 court-c.html?few,out/court-c-few.png,1366,768,1.5
[ "$1" = realm ] && $Q node shoot.js $(for v in bk fm mn; do for t in fin prov; do echo "realm-$v.html?$t,out/realm-$v-$t.png,1366,768,1.5"; done; done)
[ "$1" = scene ] && $Q node shoot.js $(for c in shr geo gaz rus; do for n in 4 12; do echo "dvor.html?n=$n&c=$c,out/dvor-$c-$n.png,1366,768,1.5"; done; done)
[ "$1" = dvor ] && $Q node shoot.js dvor.html?n=1,out/dvor-1.png,1366,768 dvor.html?n=4,out/dvor-4.png,1366,768,1.5 dvor.html?n=7,out/dvor-7.png,1366,768,1.5 dvor.html?n=12,out/dvor-12.png,1366,768,1.5 "dvor.html?n=12&long&noheir",out/dvor-long.png,1366,768 dvor.html?n=12,out/dvor-1440.png,1440,900 dvor.html?n=12,out/dvor-2880.jpg,2880,1800
[ "$1" = kniga ] && $Q node shoot.js "realm-bk.html?t=prov,out/bk-10.png,1366,768,1.5" "realm-bk.html?t=prov&n=1,out/bk-1.png,1366,768,1.5" "realm-bk.html?t=prov&n=40&marks=4,out/bk-40.png,1366,768,1.5" "realm-bk.html?t=prov&bey,out/bk-bey.png,1366,768,1.5" "realm-bk.html?t=prov&low,out/bk-low.png,1366,768,1.5" "realm-bk.html?t=fin&bey,out/bk-fin.png,1366,768,1.5" "realm-bk.html?t=prov&n=40&leaf=2,out/bk-1440.png,1440,900,1.5" "realm-bk.html?t=prov&n=40&marks=4,out/bk-2880.jpg,2880,1800"
[ "$1" = know ] && $Q node shoot.js "know.html?v=sh,out/know-sh.png,1440,900,1.5" "know.html?v=sh&off&teach,out/know-off.png,1366,768,1.5" "know.html?v=sh&idle,out/know-idle.png,1440,900,1.5" "know.html?v=sh&idle,out/know-2880.jpg,2880,1800"
true
