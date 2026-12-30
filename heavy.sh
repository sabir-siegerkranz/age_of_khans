#!/bin/bash
# Очередь для тяжёлых команд (Chrome с игрой, рендер, tools/check.sh quick): одновременно идут две, кто раньше встал, тот раньше начал.
#   bash ../khanates-team/heavy.sh node tools/ui-test.js
# Лёгкие снимки, где игры нет (макеты, листы): отдельное место, тяжёлых они не ждут:
#   LIGHT=1 bash ../khanates-team/heavy.sh node shoot.js ...
# Замер скорости или времени (perf, load) — один на всей машине, остальные ждут:
#   ALONE=1 bash ../khanates-team/heavy.sh node tools/perf.js
B="${TMPDIR:-/tmp}"; B="${B%/}/khanates-heavy"; mine=(); said=""; Q="$B-q"; [ -n "$LIGHT" ] && Q="$B-ql"; mkdir -p "$Q"; T="$Q/$(date +%s)-$$"
free() { [ -d "$1" ] && rm -f "$1/pid" "$1/what" && rmdir "$1" 2>/dev/null; }
dead() { local p; p=$(cat "$1/pid" 2>/dev/null); [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; } # хозяин умер, место осталось занятым
take() { mkdir "$1" 2>/dev/null || { dead "$1" && mv "$1" "$1.old.$$" 2>/dev/null && free "$1.old.$$"; mkdir "$1" 2>/dev/null; } || return 1; echo $$ > "$1/pid"; echo "$(basename "$PWD"): ${CMD:0:160}" > "$1/what"; mine+=("$1"); }
first() { local t; for t in "$Q"/*; do [ "$t" = "$T" ] && return 0; if kill -0 "${t##*-}" 2>/dev/null; then return 1; fi; rm -f "$t"; done; return 0; } # билеты лежат по времени; билет умершего убираем
quiet() { [ ! -d "$B-alone" ] || dead "$B-alone"; } # никто не меряет скорость
wait_msg() { [ -z "$said" ] && { echo "жду очередь: $(cat "$B/what" "$B-2/what" 2>/dev/null | tr '\n' ';')"; said=1; }; sleep 2; }
trap 'rm -f "$T"; for d in "${mine[@]}"; do free "$d"; done' EXIT; trap 'exit 130' INT TERM; CMD="$*"; touch "$T"
until first; do wait_msg; done
if [ -n "$ALONE" ]; then
  for d in "$B-alone" "$B" "$B-2"; do until take "$d"; do wait_msg; done; done # сначала заявка: пока она есть, новые обычные команды не начинаются
elif [ -n "$LIGHT" ]; then until quiet && take "$B-light"; do wait_msg; done
else until quiet && { take "$B" || take "$B-2"; }; do wait_msg; done; fi
rm -f "$T"
"$@"
