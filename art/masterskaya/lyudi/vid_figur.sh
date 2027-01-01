#!/bin/zsh
# ART-51. Весь вид фигур карты одной командой: zsh art/masterskaya/lyudi/vid_figur.sh папка_игры     (один раз, на чистую папку; нужен python с numpy, свой: PY=python3)
# Меняет: src/gfx/host.js (бурая шерсть и тёмная грива верблюда, дымчатый конь, глубокий цвет державы на ткани, серо-синяя чоха пешего),
#         src/gfx/caravan.js (цвета одежды погонщиков), src/model/host.json (ружьё на ремне за спиной, одна кость в движении «mi»).
# Размеров не трогает, они в krupnee.py; порядок между ними любой.
set -e; H=${0:a:h}; P=${PY:-$HOME/khanates-blender/bin/python}; [[ -f $1/src/gfx/host.js ]] || { echo "нет папки игры: $1"; exit 1; }
grep -q HO_WOOL $1/src/gfx/host.js && { echo "вид уже внесён"; exit 1; }
$P $H/host_js_pravki4.py $1; $P $H/host_js_pravki5.py $1
