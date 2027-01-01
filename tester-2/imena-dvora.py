import json,glob,re
from PIL import ImageFont
import sys; S=sys.argv[1].rstrip('/')+'/'  # папка: alm.woff2 (src/ui/fonts/almendra-400-az.woff2) и сохранения
N=set()
def walk(o):
    if isinstance(o,dict):
        if isinstance(o.get('n'),str) and ('cmd' in o or 'adm' in o or 'loy' in o): N.add(o['n'])
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
fs=sorted(set(glob.glob(S+'late*.json')+glob.glob(S+'merger/save*.json')+glob.glob(S+'*1790*.json')))
for f in fs:
    try: walk(json.load(open(f)))
    except Exception as e: print(f,e)
print(len(fs),'files',len(N),'names, longest',sorted(N,key=len)[-3:])
def cls(n):
    def fits(w,m):
        l,x=1,0
        for t in re.split(r'(?<=[\s-])',n):
            k=len(t.strip())
            if k>w: return False
            if x+k>w: l+=1;x=0
            x+=len(t)
        return l<=m
    return '' if fits(11,2) else 'l1' if fits(12,2) else 'l2' if fits(13,2) else 'l3'
def lines(n,f,w):
    l,cur=1,''
    for t in re.split(r'(?<=[\s-])',n):
        if f.getlength((cur+t).rstrip())<=w: cur+=t; continue
        if cur: l+=1;cur=''
        while f.getlength(t.rstrip())>w:
            k=len(t)
            while f.getlength(t[:k])>w:k-=1
            t=t[k:];l+=1
        cur=t
    return l
T='Məhəmmədhəsən ağa Sarıcalı-Cavanşir Qarabaği'
for W,rem,col in ((1280,8,82),(1366,8.5375,87.5),(1600,10,102.5)):
    res={}
    for n in N|{T}:
        c=cls(n); s={'':2*rem,'l1':1.85*rem,'l2':max(1.7*rem,14),'l3':max(1.6*rem,14)}[c]
        res[n]=lines(n,ImageFont.truetype(S+'alm.woff2',round(s*8)),col*8)
    print(W,'test name',res.pop(T),'real max',max(res.values()),[n for n in res if res[n]>=4][:12])
