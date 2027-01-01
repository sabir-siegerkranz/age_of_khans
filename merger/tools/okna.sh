#!/bin/bash
# KADRY=<folder> bash okna.sh [test...]: the window tests that check.sh does not run, on stalo.html. Exit 1 when one of them fails; ui-fit goes by sizes, fit.sh
cd "$(dirname "$0")/../../../khanates-vypusk" || exit 2; export KH_FILE=$KADRY/stalo.html; bad=0; mkdir -p "$KADRY/okna"
for t in ${*:-ui-menu ui-diplo ui-court ui2 ui-events ui-first ui-realm ui-read}; do node tools/$t-test.js > "$KADRY/okna/$t.log" 2>&1; c=$?; echo "$t code $c: $(tail -1 "$KADRY/okna/$t.log" | cut -c1-200)"; [ $c = 0 ] || bad=1; done; exit $bad
