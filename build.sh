#!/bin/sh
# Builds the single-file game: Khanates.html
cd "$(dirname "$0")"
python3 - <<'PY'
import re,os,base64
def uicss(): # the approved look: its pictures become variables, so that a picture used twice is carried once; its letters go in as they are
    s=open('src/ui/ui.css').read(); m={'webp':'image/webp','jpg':'image/jpeg','png':'image/png'}; d=lambda f,t:'url(data:'+t+';base64,'+base64.b64encode(open('src/ui/'+f,'rb').read()).decode()+')'
    v=''.join('--k-%s:%s;'%(f.rsplit('.',1)[0],d('img/'+f,m[f.rsplit('.',1)[1]])) for f in sorted(os.listdir('src/ui/img')) if f.rsplit('.',1)[-1] in m)
    s=re.sub(r'url\(img/([\w-]+)\.\w+\)',r'var(--k-\1)',s); return ':root{'+v+'}'+re.sub(r'url\((fonts/[\w.-]+)\)',lambda x:d(x.group(1),'font/woff2'),s)
css=open('src/style.css').read()+open('src/ui/dvor.css').read()+open('src/ui/know.css').read()+uicss()
js='\n'.join(open('src/%s.js'%f).read() for f in ['data','sim','move','turn','gov','muster','story','estates','culture','intrigue','flavor','az','gfx/heights','gfx/occ','gfx/textures','gfx/terrain','gfx/cities','gfx/trees','gfx/props','gfx/host','gfx/armies','gfx/extra','vnames','gfx/rig','gfx/town','gfx/life','gfx/caravan','gfx/audit','gfx/day','gfx/fog','gfx/post','gfx/scene','art','portrait','faces','theme','ui/core','ui/ui','ui/map','ui/orders','ui/input','ui/top','ui/hud','ui/town','ui/events','ui/tale','ui/works','ui/saves','ui/city','ui/realm','ui/ledger','ui/lands','ui/army','ui/dvor','ui/court','ui/divan','ui/album','ui/diplo','ui/tech','ui/chron','ui/menu'])
js=js.replace("if (typeof module !== 'undefined') module.exports = {};","")
import os,base64,json
# the frame and the letters of the older windows
dv='src/img/dvor/'; b64=lambda f,m: 'data:'+m+';base64,'+base64.b64encode(open(dv+f,'rb').read()).decode()
css=''.join("@font-face{font-family:%s;src:url(%s) format('woff2');font-weight:%s}"%(n,b64(f,'font/woff2'),w) for n,f,w in [('Khan','Cormorant.woff2','300 700'),('Mirza','Alegreya.woff2','400 900')])+open(dv+'masks.css').read()+':root{'+''.join('--d-%s:url(%s);'%(os.path.basename(f)[:-4],b64(f,'image/svg+xml' if f.endswith('.svg') else 'image/jpeg')) for f in ['border.svg','corner.svg','cushion.svg','niche.svg','seal.svg','paper.jpg','../know/know.jpg'])+'}'+css
pics={f[:-4]:'data:image/jpeg;base64,'+base64.b64encode(open('src/img/'+f,'rb').read()).decode() for f in sorted(os.listdir('src/img')) if f.endswith('.jpg') and f.startswith(('court_','ev-'))} if os.path.isdir('src/img') else {}
texs={f[:-4]:'data:image/jpeg;base64,'+base64.b64encode(open('src/tex/'+f,'rb').read()).decode() for f in sorted(os.listdir('src/tex')) if f.endswith('.jpg')} if os.path.isdir('src/tex') else {}
flags={f[:-4]:'data:image/'+('png' if f.endswith('.png') else 'jpeg')+';base64,'+base64.b64encode(open('src/flags/'+f,'rb').read()).decode() for f in sorted(os.listdir('src/flags')) if f.endswith(('.png','.jpg'))} if os.path.isdir('src/flags') else {}
pd='src/img/por'; pman=[m for m in json.load(open(pd+'/manifest.json')) if os.path.exists(pd+'/'+m['id']+'.jpg')] if os.path.exists(pd+'/manifest.json') else []
por={m['id']:'data:image/jpeg;base64,'+base64.b64encode(open(pd+'/'+m['id']+'.jpg','rb').read()).decode() for m in pman}
js='const PORM = '+json.dumps(pman)+';\nconst POR = '+json.dumps(por)+';\n'+js
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'tools/model'); from pack import packed; js='const HOST = hostOpen('+packed(open('src/model/host.json').read())+');\n'+js
js='const FLAGPNG = '+json.dumps(flags)+';\n'+js
halls={f[:-5]:json.load(open('src/img/'+f)) for f in sorted(os.listdir('src/img')) if f.startswith('court_') and f.endswith('.json')} if os.path.isdir('src/img') else {}
js='const HALLS = '+json.dumps(halls)+';\nconst PICS = '+json.dumps(pics)+';\nconst TEXS = '+json.dumps(texs)+';\n'+js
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
