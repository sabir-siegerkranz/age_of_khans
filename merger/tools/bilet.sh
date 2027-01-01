#!/bin/bash
# KADRY=<folder with bylo.html> bash bilet.sh <commit>: the whole check of a release in one row, every step with its own ticket of heavy.sh. Start it only on the word of the product manager:
#   node ../../tools/ochered.js zapusk merger "выпуск 7: полная проверка" -- env KADRY=... SHOTS=vypusk7.js bash bilet.sh <commit>
# check.sh comes first and alone; unless it ends ALL CLEAN nothing else is run. What has passed is stalo.html. Results in $KADRY/itog.log; exit 1 when a step fails. The release itself is never made here.
D=$(cd "$(dirname "$0")" && pwd); H="$D/../../heavy.sh"; V="$D/../../../khanates-vypusk"; cd "$V" || exit 2; : "${KADRY:?}" "${SHOTS:?the script with the pictures of this release, vypusk7.js}"; export KADRY; mkdir -p "$KADRY/kadry" "$KADRY/okna"; I=$KADRY/itog.log; bad=0; say() { echo "$(date +%H:%M) $*" | tee -a "$I"; }
[ -s "$KADRY/bylo.html" ] && [ "$(git show origin/dev:Khanates.html | cksum)" = "$(cksum < "$KADRY/bylo.html")" ] || { say "STOP: bylo.html is not the build of origin/dev"; exit 2; }
same() { [ "$(git rev-parse HEAD)" = "$(git rev-parse "$1")" ] && [ -z "$(git status --porcelain --untracked-files=no -- . ':!Khanates.html')" ]; }
same "$1" || { say "STOP: the folder is not at $1 or not clean"; exit 2; }; say "=== $1, load $(uptime | sed 's/.*averages*: //')"
WANT_AFTER=0 ALONE=1 bash "$H" tools/check.sh > "$KADRY/check.log" 2>&1; c=$?; grep -E "ALL CLEAN|NOT CLEAN|FLY|PERF|ms by the clock|frames longer" "$KADRY/check.log" | tee -a "$I"
[ $c = 0 ] && grep -q "^ALL CLEAN" "$KADRY/check.log" || { say "check.sh code $c: the row stops"; tail -15 "$KADRY/check.log"; exit 1; }
same "$1" || { say "STOP: the sources changed during the check"; exit 2; }; cp Khanates.html "$KADRY/stalo.html"; say "check.sh ALL CLEAN; stalo.html $(cksum < "$KADRY/stalo.html")"
step() { local n=$1; shift; "$@" > "$KADRY/$n.out" 2>&1; local c=$?; [ $c = 0 ] || bad=1; say "$n code $c: $(tail -1 "$KADRY/$n.out" | cut -c1-200)"; }
for b in bylo stalo stalo bylo; do step "fly-$b-$((++k))" env WANT_AFTER=0 ALONE=1 bash "$H" node tools/fly.js "$KADRY/$b.html"; done # the old build is there to compare with: its fault is no fault of the release
step zagruzka-para env WANT_AFTER=0 ALONE=1 bash "$H" bash "$D/para.sh" zagruzka; step kadry-para env WANT_AFTER=0 ALONE=1 bash "$H" bash "$D/para.sh" kadry; step zhivo-para env WANT_AFTER=0 ALONE=1 bash "$H" bash "$D/para.sh" zhivo
# what measures no speed goes in tickets of its own, as many at once as heavy.sh lets in; SHOTS names the script of this release's own pictures
p=(); go() { step "$@" & p+=($!); }; row() { step staroe bash "$H" node "$D/staroe.js"; step fit-1366-1748 bash "$H" bash "$D/fit.sh" 1366-1748; } # that fit needs the save which staroe.js makes
row & p+=($!)
for b in bylo stalo; do go "${SHOTS%.js}-$b" bash "$H" node "$D/$SHOTS" $b; for z in 1600x900 1366x768; do [ $b = bylo ] && ls "$KADRY/kadry/bylo-$z-"*.jpg >/dev/null 2>&1 && continue; go "okna-$b-$z" bash "$H" node "$D/okna.js" $b $z; done; done # the old frames may be there already: they are the new ones of the last release
for t in ui-menu ui-diplo ui-court ui2 ui-events ui-first ui-realm; do go "$t" bash "$H" bash "$D/okna.sh" $t; done
for z in 1440-1790 2880-1790 1280-1790 1366 1600-1790 1920-1790; do go "fit-$z" bash "$H" bash "$D/fit.sh" $z; done
for x in "${p[@]}"; do wait $x; done; grep -qE " code [1-9]" <(sed -n '/check.sh ALL CLEAN/,$p' "$I") && bad=1
say "=== the row is over, $([ $bad = 0 ] && echo "every code 0" || echo "there are codes other than 0")"; exit $bad
