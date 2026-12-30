#!/bin/sh
# Builds the single-file game: Khanates.html
cd "$(dirname "$0")"
python3 - <<'PY'
import re
css=open('src/style.css').read()
js='\n'.join(open('src/%s.js'%f).read() for f in ['data','sim','move','turn','gov','muster','story','estates','culture','intrigue','flavor','az','gfx/heights','gfx/occ','gfx/textures','gfx/terrain','gfx/cities','gfx/trees','gfx/props','gfx/host','gfx/armies','gfx/extra','vnames','gfx/rig','gfx/town','gfx/life','gfx/audit','gfx/day','gfx/fog','gfx/post','gfx/scene','art','portrait','faces','theme','ui/core','ui/map','ui/orders','ui/input','ui/top','ui/events','ui/works','ui/saves','ui/city','ui/realm','ui/army','ui/court','ui/diplo','ui/tech','ui/chron','ui/menu'])
js=js.replace("if (typeof module !== 'undefined') module.exports = {};","")
import os,base64,json
pics={f[:-4]:'data:image/jpeg;base64,'+base64.b64encode(open('src/img/'+f,'rb').read()).decode() for f in sorted(os.listdir('src/img')) if f.endswith('.jpg')} if os.path.isdir('src/img') else {}
texs={f[:-4]:'data:image/jpeg;base64,'+base64.b64encode(open('src/tex/'+f,'rb').read()).decode() for f in sorted(os.listdir('src/tex')) if f.endswith('.jpg')} if os.path.isdir('src/tex') else {}
flags={f[:-4]:'data:image/'+('png' if f.endswith('.png') else 'jpeg')+';base64,'+base64.b64encode(open('src/flags/'+f,'rb').read()).decode() for f in sorted(os.listdir('src/flags')) if f.endswith(('.png','.jpg'))} if os.path.isdir('src/flags') else {}
pd='src/img/por'; pman=[m for m in json.load(open(pd+'/manifest.json')) if os.path.exists(pd+'/'+m['id']+'.jpg')] if os.path.exists(pd+'/manifest.json') else []
por={m['id']:'data:image/jpeg;base64,'+base64.b64encode(open(pd+'/'+m['id']+'.jpg','rb').read()).decode() for m in pman}
js='const PORM = '+json.dumps(pman)+';\nconst POR = '+json.dumps(por)+';\n'+js
js='const HOST = '+open('src/model/host.json').read()+';\n'+js
js='const FLAGPNG = '+json.dumps(flags)+';\n'+js
js='const PICS = '+json.dumps(pics)+';\nconst TEXS = '+json.dumps(texs)+';\n'+js
three=open('src/vendor/three.min.js').read()
t=open('src/index.tpl.html').read().replace('/*CSS*/',css).replace('/*THREE*/',three.replace('</script>','<\\/script>')).replace('/*JS*/',js.replace('</script>','<\\/script>'))
import subprocess,sys,glob
bad=[f for f in sorted(glob.glob('src/*.js')+glob.glob('src/gfx/*.js')+glob.glob('src/ui/*.js')) if subprocess.run(['node','--check',f],capture_output=True).returncode]
if bad: print('SYNTAX ERROR in',bad); sys.exit(1)
import os
open('Khanates.dev.html.tmp','w').write(t); os.replace('Khanates.dev.html.tmp','Khanates.dev.html')  # the working copy; tools/check.sh moves it to Khanates.html only when everything passes
kb=lambda d: sum(len(v) for v in d.values())//1024
total=len(t)//1024; print('  weight: code',(len(js)-sum(len(v) for d in (pics,texs,flags,por) for v in d.values()))//1024,'KB, three.js',len(three)//1024,'KB, pictures',kb(pics),'KB, textures',kb(texs),'KB, flags',kb(flags),'KB, portraits',kb(por),'KB  — budget 40960 KB, used %d%%'%(total*100//40960))
if total>40960: print('OVER THE 40 MB BUDGET'); sys.exit(1)
print('Khanates.dev.html',len(t)//1024,'KB')
PY
