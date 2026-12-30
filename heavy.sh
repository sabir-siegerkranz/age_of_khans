#!/bin/bash
# Очередь для тяжёлых команд (Chrome, рендер, tools/check.sh quick): одновременно идут две.
#   bash ../khanates-team/heavy.sh node tools/ui-test.js
# Замер скорости или времени (perf, load, полный check.sh) — один на всей машине, остальные ждут:
#   ALONE=1 bash ../khanates-team/heavy.sh node tools/perf.js
B="${TMPDIR:-/tmp}"; B="${B%/}/khanates-heavy"; mine=(); said=""
free() { [ -d "$1" ] && rm -f "$1/pid" "$1/what" && rmdir "$1" 2>/dev/null; }
dead() { local p; p=$(cat "$1/pid" 2>/dev/null); [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; } # хозяин умер, место осталось занятым
take() { mkdir "$1" 2>/dev/null || { dead "$1" && mv "$1" "$1.old.$$" 2>/dev/null && free "$1.old.$$"; mkdir "$1" 2>/dev/null; } || return 1; echo $$ > "$1/pid"; echo "$(basename "$PWD"): ${CMD:0:160}" > "$1/what"; mine+=("$1"); }
wait_msg() { [ -z "$said" ] && { echo "жду очередь: $(cat "$B/what" "$B-2/what" 2>/dev/null | tr '\n' ';')"; said=1; }; sleep 2; }
trap 'for d in "${mine[@]}"; do free "$d"; done' EXIT; trap 'exit 130' INT TERM; CMD="$*"
if [ -n "$ALONE" ]; then
  for d in "$B-alone" "$B" "$B-2"; do until take "$d"; do wait_msg; done; done # сначала заявка: пока она есть, новые обычные команды не начинаются
else
  while :; do if [ ! -d "$B-alone" ] || dead "$B-alone"; then take "$B" && break; take "$B-2" && break; fi; wait_msg; done
fi
"$@"
