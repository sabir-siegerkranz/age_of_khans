#!/bin/zsh
# Проба зала 720 точек: zsh art/proba_zala.sh hall_gurcu.py вых.png [проходов] [кусок]. ONLY=имя,имя; DRAFT=1 — чужая ткань
A=${0:a:h}; o=${2:a}; export HALL=$1 ART=1 GAME=${A:h}; cd $A/masterskaya/lyudi/dvor
bash $A/../../khanates-team/heavy.sh nice ~/khanates-blender/bin/python divan.py ${W:-720} ${H:-405} ${3:-8} $o $4 2>&1 | grep "ГОТОВО\|rror\|^no \|PUT"; [[ -f $o ]]
