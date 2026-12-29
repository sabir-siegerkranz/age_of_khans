#!/bin/sh
# The whole battery in one go. Nothing is called finished until this ends with ALL CLEAN on a fresh build.
#   tools/check.sh          — everything (about 6 minutes)
#   tools/check.sh quick    — build + simulation + the still world only
cd "$(dirname "$0")/.." || exit 2
fail=0
T="${TMPDIR:-/tmp}"; T="${T%/}"
./build.sh || exit 1
if [ "$1" != quick ]; then echo "== T4 frame time on a 2880x1800 screen (measured first, on a cool machine: a fanless laptop slows by half after ten minutes of tests) =="; node tools/perf.js > $T/kh-perf.log 2>&1; tail -1 $T/kh-perf.log; grep -q "PERF OK" $T/kh-perf.log || { echo "  (another program may be using the graphics card: one more try after a rest)"; sleep 90; node tools/perf.js > $T/kh-perf.log 2>&1; tail -1 $T/kh-perf.log; grep -q "PERF OK" $T/kh-perf.log || fail=1; }; fi
echo "== T5 simulation =="; node test.js ai 5 | tail -1 | grep -q "NaN count 0" || { echo "SIMULATION FAILED"; fail=1; }
node test.js flav | tail -1 | grep -q "errors 0" || { echo "EVENTS FAILED"; fail=1; }
if [ "$1" = quick ]; then node tools/eval.js "auditStatic().concat(auditScene(),auditArmies(),auditRigs(),auditMeshes()).length" | grep -q "^0$" || { echo "STILL WORLD HAS FAULTS"; fail=1; }
else
  echo "== T1 T7 T8 T9 inspector (towns, villages, roads) =="; for seed in 1 2; do node tools/inspect.js --noshots --seed $seed | tail -3 | grep -q "CLEAN: 0 faults" || { echo "INSPECTOR FOUND FAULTS (run: node tools/inspect.js --seed $seed)"; fail=1; }; done
  echo "== T3 T4 interface, in real time =="; node tools/ui-test.js > $T/kh-ui.log 2>&1; grep -E "frame rate|UI TEST" $T/kh-ui.log; grep -q "UI TEST CLEAN" $T/kh-ui.log || fail=1
fi
[ $fail = 0 ] && [ "$1" != quick ] && cp Khanates.dev.html Khanates.html.tmp && mv Khanates.html.tmp Khanates.html && echo "released to Khanates.html"
[ $fail = 0 ] && echo "ALL CLEAN" || echo "NOT CLEAN"; exit $fail
