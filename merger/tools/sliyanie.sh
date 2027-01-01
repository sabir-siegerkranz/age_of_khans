#!/bin/bash
# bash sliyanie.sh <commit> "<words of the merge>": dev first, then the head as one merge that can be taken back with git revert -m 1; stops at the first thing that is not as it should be
set -e; D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../khanates-vypusk"; [ -z "$(git status --porcelain --untracked-files=no)" ] || { echo "the folder is not clean"; exit 1; }
[ "$(git branch --show-current)" = work/vypusk ] || { echo "not work/vypusk"; exit 1; }; git fetch -q; git merge -q --ff-only origin/dev
bash "$D/razbor.sh" "$1"; git merge --no-ff -m "$2" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" "$1" | tail -3; git push -q; git log --oneline -1; git status -sb | head -1
