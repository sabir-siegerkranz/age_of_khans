#!/bin/bash
# Ткань всех, у кого её ещё нет, одним запуском: bash heavy.sh nice bash tkan.sh
cd "$(dirname "$0")/lyudi/dvor"; for n in ${@:-bek scribe general heir poet petitioner guard1 guard2}; do [ -f cache/baku_$n.npz ] || ~/khanates-blender/bin/python -B lyudi_baku.py sim $n 2>&1 | grep -E "^SIM|Error|File"; done
