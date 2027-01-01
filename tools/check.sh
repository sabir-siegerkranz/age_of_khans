#!/bin/sh
# The whole battery in one go. Nothing is called finished until this ends with ALL CLEAN on a fresh build.
#   tools/check.sh          — everything (about 3 minutes)
#   tools/check.sh quick    — build + simulation + the still world only
main() { # the whole script is read before it starts, so that it may be edited while it runs
cd "$(dirname "$0")/.." || exit 2
fail=0
T="${TMPDIR:-/tmp}"; T="${T%/}/kh-check-$(pwd | cksum | cut -d' ' -f1)"; mkdir -p "$T" || exit 1 # a place of its own for every working copy: two agents checking at once once tested each other's build
if [ -f "$T/pid" ] && kill -0 "$(cat "$T/pid")" 2>/dev/null; then echo "another check of this copy is running (process $(cat "$T/pid")): not started"; exit 3; fi; echo $$ > "$T/pid"
node tools/lint-comments.js || exit 1
node tools/lint-names.js || exit 1
./build.sh || exit 1
# what is tested and released is a copy of this build, so that work on the next one can go on meanwhile (the simulation is run from the sources as they stand at the start)
KH_FILE="$T/kh-candidate.html"; export KH_FILE; cp Khanates.dev.html "$KH_FILE" || exit 1; SUM=$(cksum < "$KH_FILE")
if [ "$1" != quick ]; then echo "== T4 frame time on a 2880x1800 screen (measured first, on a cool machine: a fanless laptop slows by half after ten minutes of tests) =="; node tools/perf.js > $T/kh-perf.log 2>&1; tail -1 $T/kh-perf.log; grep -q "PERF OK" $T/kh-perf.log || { echo "  (another program may be using the graphics card: one more try after a rest)"; sleep 15; node tools/perf.js > $T/kh-perf.log 2>&1; tail -1 $T/kh-perf.log; grep -q "PERF OK" $T/kh-perf.log || { echo "FRAMES TOO LONG, the three worst views:"; grep " @" $T/kh-perf.log | sort -t: -k2 -nr | head -3; fail=1; }; }; fi
if [ "$1" != quick ]; then echo "== T4 opening time and memory =="; node tools/load.js > $T/kh-load.log 2>&1 || { sleep 10; node tools/load.js > $T/kh-load.log 2>&1 || fail=1; }; tail -1 $T/kh-load.log; fi
if [ "$1" != quick ]; then echo "== T4 a low flight across the map: no freeze on coming close, towns let go behind, armies in their places =="; node tools/fly.js > $T/kh-fly.log 2>&1 || { sleep 10; node tools/fly.js > $T/kh-fly.log 2>&1 || fail=1; }; tail -2 $T/kh-fly.log; fi
# why a step failed: the first three lines of its log that name a fault, or its last three if none does
why() { local L; L=$(grep -E '^ *"?(AN? |NO |THE )?[A-Z]{3,}[A-Z ]*|Error|NaN|undefined' "$1" | grep -vE '^ *"?(STILL|LEVELS) |NaN count 0|^ *at |^OVER|^GAME ' | head -3); [ -n "$L" ] || L=$(tail -3 "$1"); [ -n "$L" ] || L="the tool printed nothing"; echo "$L" | cut -c1-240 | sed 's/^ */  /'; echo "  (whole log: $1)"; }
# what needs no Chrome runs beside all the rest; the browser steps that do not depend on one another nor on the clock run side by side, three Chromes at once
ai() { node test.js ai 5 > $T/kh-ai.log 2>&1; }
flav() { node test.js flav $1 > $T/kh-flav.log 2>&1; }
heirs() { node test.js heirs 2 > $T/kh-heirs.log 2>&1; }
# the browser may take the graphics card away and give it back: the map must come back as it was
lost() { node tools/lost.js "$T/kh-lost" > $T/kh-lost.log 2>&1; }
# the second tour ends with every building at every level: the world is already there
tour() { node tools/inspect.js --noshots --seed $1 $([ $1 = 2 ] && echo --levels) --out "$T/kh-inspect-$1" > $T/kh-inspect-$1.log 2>&1; }
ends() { node tools/ui-end-test.js "$T/kh-ui" > $T/kh-end.log 2>&1; }
mkdir -p "$T/kh-ui"
if [ "$1" = quick ]; then
  LV=$T/kh-still.log; ai & flav & heirs & { node tools/eval.js "(()=>{const a=auditStatic().concat(auditScene(),auditArmies(),auditRigs(),auditMeshes());return ['STILL '+(a.length?'FAULTS ':'CLEAN ')+a.length].concat(a.slice(0,3).map(q=>q.t+': '+q.s+' '+q.v+' at '+q.x+','+q.y),(b=>['LEVELS '+(b.length?'FAULTS ':'CLEAN ')+b.length].concat(b.slice(0,12).map(x=>'  '+x.t+' '+x.s+' '+x.v)))(auditLevels(9)))})()" > $T/kh-still.log 2>&1; grep -q "STILL CLEAN 0" $T/kh-still.log || { echo "STILL WORLD HAS FAULTS"; grep -q "STILL FAULTS" $T/kh-still.log && grep -E "STILL FAULTS|: " $T/kh-still.log | head -4 | cut -c1-240 || why $T/kh-still.log; fail=1; }; }; wait
else echo "== T5 simulation, T1 T7 T8 T9 inspector (towns, villages, roads; seeds 1 and 2), side by side =="; free=$(memory_pressure 2>/dev/null | sed -n 's/.*free percentage: \([0-9]*\)%.*/\1/p')
  if [ "${free:-50}" -lt 30 ]; then echo "  (only $free% of memory is free: one after another, so as not to choke the machine)"; ai; flav all; heirs; lost; tour 1; tour 2; S=; else ai & S=$!; flav & S="$S $!"; heirs & S="$S $!"; lost & B=$!; tour 1 & B="$B $!"; tour 2 & wait $B $!; fi; LV=$T/kh-inspect-2.log
  grep -q "LOST AND FOUND OK" $T/kh-lost.log || { echo "  (the map after the loss of the graphics card: once more, alone)"; lost; grep -q "LOST AND FOUND OK" $T/kh-lost.log || { echo "THE MAP DOES NOT COME BACK AFTER THE LOSS OF THE GRAPHICS CARD"; cat $T/kh-lost.log; fail=1; }; }
  for seed in 1 2; do grep -q "INSPECT FAILED" $T/kh-inspect-$seed.log && { echo "  (the tool itself failed for seed $seed, not the game: once more)"; tour $seed; }; tail -3 $T/kh-inspect-$seed.log | grep -q "CLEAN: 0 faults" || { echo "INSPECTOR FOUND FAULTS, seed $seed (full log: $T/kh-inspect-$seed.log)"; grep -E "^ +[a-z-]+ → |^JS ERRORS|^FAULTS" $T/kh-inspect-$seed.log | head -8 | cut -c1-400 | grep . || why $T/kh-inspect-$seed.log; fail=1; }; done
fi
echo "== T9 every building at every level =="; grep -q "LEVELS CLEAN 0" $LV || { echo "BUILDINGS OF SOME LEVEL HAVE FAULTS"; grep -A12 "LEVELS FAULTS" $LV | cut -c1-240 || why $LV; fail=1; }
if [ "$1" != quick ]; then
  echo "== T3 T4 interface, in real time =="; if [ -n "$S" ]; then ends & S="$S $!"; else ends; fi; node tools/ui-test.js "$T/kh-ui" --noend > $T/kh-ui.log 2>&1; grep -E "frame rate|UI TEST" $T/kh-ui.log; grep -q "UI TEST CLEAN" $T/kh-ui.log || { echo "INTERFACE FAILED"; why $T/kh-ui.log; fail=1; }
  wait $S; grep -q "END TEST CLEAN" $T/kh-end.log || { echo "  (the end of a house: once more, alone)"; ends; grep -q "END TEST CLEAN" $T/kh-end.log || { echo "THE END OF A HOUSE IS TOLD WRONG"; grep FAIL $T/kh-end.log | head -3 | cut -c1-240 | grep . || why $T/kh-end.log; fail=1; }; }
fi
tail -1 $T/kh-ai.log | grep -q "NaN count 0" || { echo "SIMULATION FAILED"; why $T/kh-ai.log; fail=1; }
tail -1 $T/kh-flav.log | grep -q "errors 0" || { echo "EVENTS FAILED"; why $T/kh-flav.log; fail=1; }
tail -1 $T/kh-heirs.log | grep -q "faults 0$" || { echo "A DEAD, A CAPTIVE OR A MAN WHO LEFT THE THRONE IS HEIR"; grep "A WRONG HEIR" $T/kh-heirs.log | head -3 | cut -c1-240 | grep . || why $T/kh-heirs.log; fail=1; }
node test.js pictures > $T/kh-pictures.log 2>&1 || { echo "AN EVENT AND ITS LINE IN docs/event-pictures.md DISAGREE"; grep -vE "^world ms|^events " $T/kh-pictures.log | head -5 | cut -c1-240; fail=1; }
[ "$(cksum < "$KH_FILE")" = "$SUM" ] || { echo "THE BUILD UNDER TEST WAS CHANGED BY SOMEBODY DURING THE CHECK: nothing is released"; fail=1; }
[ $fail = 0 ] && [ "$1" != quick ] && cp "$KH_FILE" Khanates.html.tmp && mv Khanates.html.tmp Khanates.html && echo "released to Khanates.html"
[ $fail = 0 ] && echo "ALL CLEAN" || echo "NOT CLEAN"; exit $fail
}
main "$@"; exit
