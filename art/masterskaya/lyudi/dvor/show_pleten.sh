#!/bin/zsh
# показать людей аула рядом, серый фон: show_pleten.sh имя,имя ширина высота проходы
cd ${0:a:h}; ~/khanates-blender/bin/python -W ignore -B lyudi_pleten.py show $1 $2 $3 $4 ${6:-48} ${7:--2.2} ${5:-.25} 2>&1 | grep -E "ГОТОВО|Error|line |пояс"
