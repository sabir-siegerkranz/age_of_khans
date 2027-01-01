#!/bin/zsh
# Чистовые портреты правителей и двора, по два на билет (место рендера общее). zsh art/chistovye.sh p_az_09 p_az_25 …
A=${0:a:h}; export SCR=${SCR:-praviteli.py}; n=0
while (( $# )); do
  touch $A/ws/.nachalo; zsh $A/ryad.sh hi $1 $2
  for i in $1 $2; do [[ $A/ws/out/$i.png -nt $A/ws/.nachalo ]] && echo "$(date +%H:%M) готово $i" || { echo "НЕ ВЫШЕЛ $i"; n=1 }; done
  shift; (( $# )) && shift
done
exit $n
