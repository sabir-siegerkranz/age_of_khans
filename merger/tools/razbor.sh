#!/bin/bash
# bash razbor.sh <commit>: builds the page of a commit aside and lets node read its scripts. A page that cannot be read is a game that does not start. Exit 1 then.
D=$(cd "$(dirname "$0")" && pwd); V="$D/../../../khanates-vypusk"; W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
git -C "$V" archive "$1" build.sh src tools/model | tar x -C "$W" && (cd "$W" && sh build.sh | tail -1) || exit 1
node -e "const vm=require('vm');let n=0,bad=0;for(const m of require('fs').readFileSync(process.argv[1],'utf8').matchAll(/<script(?![^>]*src=)[^>]*>([\s\S]*?)<\/script>/g)){n++;try{new vm.Script(m[1])}catch(e){bad++;console.log('STOP script',n,e.name+': '+e.message)}}console.log('scripts',n,'broken',bad);process.exit(bad||!n?1:0)" "$W/Khanates.dev.html"
