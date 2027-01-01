#!/bin/bash
# Что занимает место на диске. Ничего не удаляет. bash disk.sh "<папка игры>"
G="$(cd "$1" && pwd)"; U="$(dirname "$G")"
df -h "$U" | awk 'NR==2{print "Свободно: "$4" из "$2}'
echo "Крупное, МБ:"
{ du -sxm "$G/Working folders" "$G"/.git "$U"/khanates-* ~/khanates-* ~/.claude/projects ~/.cache ~/.npm ~/.Trash ~/Downloads ~/Library/Caches ~/Library/Developer "${TMPDIR:-/tmp}" /private/tmp 2>/dev/null || true; } | sort -rn | awk '$1>=50' | head -20 | sed "s#$HOME#~#"
command -v tmutil >/dev/null && echo "Снимков Time Machine на диске: $(tmutil listlocalsnapshots / 2>/dev/null | grep -c com.apple)"
exit 0
