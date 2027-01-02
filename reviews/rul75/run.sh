#!/bin/bash
# run.sh name root : 40 games in two chunks
S=/private/tmp/claude-501/s/700441686501/scratchpad/r75; cd $S
for r in "0 20" "20 40"; do set -- $1 $2 $r; bash /Users/orkhangaribov/Desktop/Khanates_kod/khanates-team/heavy.sh node p.js $2 $3 $4 > $1.$3.out 2>&1; done
