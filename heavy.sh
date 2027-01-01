#!/bin/bash
# Очередь для тяжёлых команд (Chrome с игрой, рендер, tools/check.sh quick): одновременно идут две, кто раньше встал, тот раньше начал.
#   bash ../khanates-team/heavy.sh node tools/ui-test.js
# Лёгкие снимки, где игры нет (макеты, листы): отдельное место, тяжёлых они не ждут:
#   LIGHT=1 bash ../khanates-team/heavy.sh node shoot.js ...
# Рендер картин и портретов: ART=1 — своя очередь и второе место; пока в khanates-heavy-art-until стоит время из будущего, другие это место не берут.
# Замер скорости или времени (perf, load) — один на всей машине. Он ждёт, не занимая места: остальные идут мимо него, пока не освободится всё сразу.
# Прождал десять минут — новые команды не начинаются, пока он не пройдёт. Сам замер не дольше пяти минут:
# Поэтому и обычная команда не дольше пятнадцати минут: длинный расчёт дели на куски, каждый своим запуском.
#   ALONE=1 bash ../khanates-team/heavy.sh node tools/perf.js
# ALONE=1 даётся только замерам скорости и полной проверке. Съёмка, тесты окон и партии с ним идут как обычные: иначе они останавливают рендер.
# Проверка выпуска: WANT_AFTER=0 ALONE=1 — своя очередь, не стоит за терпеливыми замерами; новые команды ждут, пока она не пройдёт.
# Остальные шаги выпуска, запущенные из khanates-vypusk, встают первыми в обычной очереди: ноль перед временем билета.
# FIRST=1 — впереди всех в обычной очереди, даже выпуска. Только по слову продакта и только для билета короче четырёх минут.
case "$*" in *perf*|*load.js*|*fly*|*zhivo*|*lag*|*ryvki*|*para.sh*|*check.sh*) ;; *) [ -n "$ALONE" ] && { echo "ALONE снят: это не замер скорости, рендер идёт рядом"; ALONE=; } ;; esac
B="${TMPDIR:-/tmp}"; B="${B%/}/khanates-heavy"; mine=(); said=""; Q="$B-q"; [ -n "$LIGHT" ] && Q="$B-ql"; [ -n "$ALONE" ] && { Q="$B-qa"; [ "${WANT_AFTER:-}" = 0 ] && Q="$B-qw"; }; [ -n "$ART" ] && Q="$B-qart"; mkdir -p "$Q"; p=; if [ "$Q" = "$B-q" ]; then case "$PWD" in */khanates-vypusk) p=0 ;; esac; [ -n "$FIRST" ] && p=00; fi; T="$Q/$p$(date +%s)-$$"
free() { [ -d "$1" ] && rm -f "$1/pid" "$1/what" && rmdir "$1" 2>/dev/null; }
drop() { [ "$(cat "$1/pid" 2>/dev/null)" = "$$" ] && free "$1"; } # отдаём только своё: бронь мог уже взять следующий
dead() { local p; p=$(cat "$1/pid" 2>/dev/null); [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; } # хозяин умер, место осталось занятым
take() { mkdir "$1" 2>/dev/null || { dead "$1" && mv "$1" "$1.old.$$" 2>/dev/null && free "$1.old.$$"; mkdir "$1" 2>/dev/null; } || return 1; echo $$ > "$1/pid"; echo "$(basename "$PWD"): ${CMD:0:160}" > "$1/what"; mine+=("$1"); }
first() { local t; for t in "$Q"/*; do [ "$t" = "$T" ] && return 0; if kill -0 "${t##*-}" 2>/dev/null; then return 1; fi; rm -f "$t"; done; return 0; } # билеты лежат по времени; билет умершего убираем
art() { local t; [ "$(cat "$B-art-until" 2>/dev/null || echo 0)" -gt "$(date +%s)" ] && return 0; for t in "$B-qart"/*; do [ -e "$t" ] && kill -0 "${t##*-}" 2>/dev/null && return 0; done; return 1; } # второе место — рендеру: до названного часа и всегда, пока рендер ждёт
quiet() { local d; for d in "$B-alone" "$B-want"; do [ ! -d "$d" ] || dead "$d" || return 1; done; } # никто не меряет скорость и не заждался своей очереди мерить
whole() { local d got=(); [ -d "$B-want" ] && [ "$(cat "$B-want/pid" 2>/dev/null)" != "$$" ] && ! dead "$B-want" && return 1; for d in "$B" "$B-2" "$B-light"; do if take "$d"; then got+=("$d"); else for d in "${got[@]}"; do drop "$d"; done; mine=(); [ -n "$want" ] && mine=("$B-want"); return 1; fi; done; } # вся машина сразу или ничего
wait_msg() { [ -z "$said" ] && { echo "жду очередь: $(cat "$B/what" "$B-2/what" 2>/dev/null | tr '\n' ';')"; said=1; }; sleep 2; }
trap 'rm -f "$T"; for d in "${mine[@]}"; do drop "$d"; done' EXIT; trap 'exit 130' INT TERM; CMD="$*"; touch "$T"
until first; do wait_msg; done
if [ -n "$ALONE" ]; then
  want=""; t0=$SECONDS; until whole; do [ "$(cat "$B-want/pid" 2>/dev/null)" = "$$" ] || want=""; [ -z "$want" ] && [ $((SECONDS-t0)) -ge "${WANT_AFTER:-600}" ] && take "$B-want" && want=1; wait_msg; done; until take "$B-alone"; do wait_msg; done; [ -n "$want" ] && drop "$B-want"
elif [ -n "$LIGHT" ]; then until quiet && take "$B-light"; do wait_msg; done
elif [ -n "$ART" ]; then until quiet && take "$B-2"; do wait_msg; done
else until first && quiet && { take "$B" || { ! art && take "$B-2"; }; }; do wait_msg; done; fi
rm -f "$T"
"$@"
