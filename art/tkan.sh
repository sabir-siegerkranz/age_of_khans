#!/bin/zsh
# Ткань людей зала, по три человека на билет; готовые пропускает. zsh art/tkan.sh gurcu khan heir ulema …
A=${0:a:h}; z=$1; shift; cd $A/masterskaya/lyudi/dvor; n=0; need=()
for i in $@; do [[ -f cache/${z}_$i.npz ]] || need+=($i); done
while (( $#need )); do
  ART=1 bash $A/../../khanates-team/heavy.sh zsh -c 'z=$1; shift; for i in $@; do nice ~/khanates-blender/bin/python lyudi_$z.py sim $i 2>&1 | grep "SIM\|rror"; done' tkan $z ${need[1,3]}
  for i in ${need[1,3]}; do [[ -f cache/${z}_$i.npz ]] || { echo "НЕТ ТКАНИ $i"; n=1 }; done; need=(${need[4,-1]})
done
exit $n
