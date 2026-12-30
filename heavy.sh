#!/bin/bash
# Очередь для тяжёлых команд (Chrome, замеры, рендер, tools/check.sh): одновременно на машине идёт одна.
# Запуск из своей папки: bash ../khanates-team/heavy.sh node tools/ui-test.js
L="${TMPDIR:-/tmp}"; L="${L%/}/khanates-heavy"; said=""
until mkdir "$L" 2>/dev/null; do
  p=$(cat "$L/pid" 2>/dev/null)
  if [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; then mv "$L" "$L.old.$$" 2>/dev/null && rm -f "$L.old.$$/pid" "$L.old.$$/what" && rmdir "$L.old.$$"; continue; fi # хозяин очереди умер
  [ -z "$said" ] && { echo "жду очередь: $(cat "$L/what" 2>/dev/null)"; said=1; }
  sleep 2
done
echo $$ > "$L/pid"; echo "$(basename "$PWD"): $*" > "$L/what"
trap 'rm -f "$L/pid" "$L/what"; rmdir "$L"' EXIT; trap 'exit 130' INT TERM
"$@"
