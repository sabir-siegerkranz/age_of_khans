"""Кочевница с ребёнком (ART-34): добавляет в модель zhen части yubver (юбка на седле, цвет iF) и ditya (ребёнок в шали за спиной, свой цвет). После zapech_zhen.py, без Blender.
python kochevnica.py host.json папка_игры"""
from list34 import *
from zveri_json import light,smooth
F_,game=sys.argv[1:3];Q=json.load(open(F_));Zh,Mn=Q['zhen'],Q['man']
if 'ditya' in Zh['names']:sys.exit('уже есть')
Zh['names']+=['yubver','ditya'];enc=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode();yup=lambda P:np.stack([P[:,0],P[:,2],-P[:,1]],1)
def add(L,Lm,lv):
    P,I,W,part,_=model(Lm,20);k=part[I[:,0]]==Mn['names'].index('polas');u,inv=np.unique(I[k],return_inverse=True);S=[('yubver',P[u],inv.reshape(-1,3),W[u],full(len(u),(255,255,255)))]
    for f,w in((ditya,(600,170,50)),(perevyaz,(192,90,0))):
        V,T,W,c=f()
        if w[lv]:T=light(game,V,T,w[lv]);u,inv=np.unique(T,return_inverse=True);S.append(('ditya',V[u],inv.reshape(-1,3),W[u],c[u]))
    for name,V,T,W,c in S:
        n=len(D(L['part'],np.uint8));o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True);q=np.round(w*255).astype(int);q[:,0]+=255-q.sum(1)
        for key,t,a in(('pos',np.float32,yup(V)),('nor',np.int8,np.round(yup(smooth(V,T))*127)),('si',np.uint8,o),('sw',np.uint8,q),('part',np.uint8,np.full(len(V),Zh['names'].index(name))),('col',np.uint8,np.clip(c,0,255)),('idx',np.uint16,T+n)):L[key]=enc(np.concatenate([D(L[key],t),np.asarray(a).astype(t).ravel()]))
        L['nv']=n+len(V)
    print('слой',lv,'граней прибавлено',sum(len(s[2]) for s in S))
add(Zh,Mn,0);[add(l,Mn['lod'][i],i+1) for i,l in enumerate(Zh['lod'])]
Q.setdefault('roli',{})['kochevnica']=dict(kind='zhen',vid=2,tall=.93,clip='rs',go='rw',arx='#3e4e68',yubka='#8c4628',plat='#cebc96');json.dump(Q,open(F_,'w'),separators=(',',':'));print('КБ',os.path.getsize(F_)//1024)
