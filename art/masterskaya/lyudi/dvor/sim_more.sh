#!/bin/zsh
cd /Users/orkhangaribov/Desktop/Khanates_project/khanates-art/art/masterskaya/lyudi/dvor; for n in $@; do nice ~/khanates-blender/bin/python -W ignore -B lyudi_more.py sim $n 2>&1 | grep -E "SIM|Error|line|Err"; done
