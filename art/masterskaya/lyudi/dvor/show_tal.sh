#!/bin/zsh
# показать людей галереи рядом, серый фон: show_tal.sh имя,имя ширина высота проходы
cd ${0:a:h}; ~/khanates-blender/bin/python -W ignore -B lyudi_tal.py show $1 $2 $3 $4 ${6:-48} ${7:--2.2} ${5:-.25} 2>&1 | grep -E "ГОТОВО|Error|line |пояс"
