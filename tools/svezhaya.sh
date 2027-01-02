#!/bin/bash
# Кладёт самую свежую игру из dev рядом с папкой игры: Khanates-dev.html на рабочем столе. bash svezhaya.sh
set -euo pipefail
T="$(cd "$(dirname "$0")/.." && pwd)"; O="$(dirname "$T")/Khanates-dev.html"
git -C "$T" fetch -q origin dev; git -C "$T" cat-file -e FETCH_HEAD:Khanates.html
git -C "$T" show FETCH_HEAD:Khanates.html > "$O.new" && mv "$O.new" "$O"
echo "$O: сборка от $(git -C "$T" log -1 --format='%cd, %h' --date=format:'%d.%m %H:%M' FETCH_HEAD -- Khanates.html)"
