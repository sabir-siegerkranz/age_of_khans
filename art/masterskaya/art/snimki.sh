#!/bin/bash
# картины из src/img в утверждённом экране события рядом с эталоном 7: snimki.sh лист.jpg имя[:событие] … (событие — id из flavor.js, если не совпадает с именем); через heavy.sh, без LIGHT
cd "$(dirname "${BASH_SOURCE[0]}")/../../.." || exit 1; T="$PWD/../khanates-team"; PY=$T/.venv/bin/python; D="${TMPDIR:-/tmp}/khanates-se"; mkdir -p "$D"; L=$1; shift; A=(); S=()
for a in "$@"; do f=${a%%:*}; id=${a#*:}; $PY art/masterskaya/art/sobytie_ekran.py src/img/ev-$f.jpg $id "$D/$f" || exit 1; A+=("$D/$f/index.html?a#event,$D/$f.png,1600,900"); S+=("$D/$f.png"); done
node art/style/shoot.js "${A[@]}" && $PY art/masterskaya/art/zaly_list.py "$L" "$T/specs/ui/etalon/7-sobytie.jpg" "${S[@]}"
