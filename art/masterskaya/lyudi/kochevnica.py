"""Доделка модели zhen после zapech_zhen.py, без Blender: python kochevnica.py host.json папка_игры
1. ART-34: yubver (юбка на седле, цвет iF), ditya (ребёнок в шали за спиной, свой цвет).
2. ART-33: обувь — отдельной частью obuv: стоя и на ходу, шаг у неё вполовину, и каблук не пробивает юбку; obuvv — в стремени. Сидя обувь не видна.
3. ART-33: baska (низ архалыга, цвет iD) и tesma (её край, свой цвет) — отдельными частями: сидя её прячем. 4. Тень бороды с женского лица убрана. 5. Вёдра водоноса в лёгких копиях целые."""
from list34 import *
from zveri_json import light,smooth
F_,game=sys.argv[1:3];Q=json.load(open(F_));Zh,Mn=Q['zhen'],Q['man']
if 'ditya' in Zh['names']:sys.exit('уже есть')
Zh['names']+=['yubver','ditya','obuv','obuvv','baska','tesma'];N=Zh['names'];enc=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode();yup=lambda P:np.stack([P[:,0],P[:,2],-P[:,1]],1);bi=ix
def w4(W):
    o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w=w/w.sum(1,keepdims=True);q=np.round(w*255).astype(int);q[:,0]+=255-q.sum(1);return o,q
def comps(n,F):   # куски сетки, не связанные между собой
    r=np.arange(n)
    while 1:
        q=r.copy();m=q[F].min(1);[np.minimum.at(q,F[:,k],m) for k in range(3)];q=q[q]
        if (q==r).all():return r
        r=q
def add(L,Lm,lv):
    P,I,W,part,c=model(L,20);part=part.copy();c=c.copy();nr=D(L['nor'],np.int8).copy()
    # обувь: всё, что держится на голени и стопе
    leg=W[:,[bi[k] for k in('shinL','shinR','footL','footR','thighL','thighR')]].sum(1);ob_=(part==N.index('telo'))&(leg>.5);part[ob_]=N.index('obuvv')
    # баска: то, что в архалыге и кайме ниже пояса
    for nm_ in('arx','kant'):
        q=np.where(part==N.index(nm_))[0]
        if not len(q):continue
        r=comps(len(P),I[np.isin(I[:,0],q)])
        for g in np.unique(r[q]):
            k=q[r[q]==g]
            if P[k,2].max()<2.05:part[k]=N.index('baska' if nm_=='arx' else 'tesma')
    m_=(part[I[:,0]]==N.index('arx'))&(P[I][:,:,2].max(1)<1.3);I=I[~m_];L['idx']=enc(I.astype(np.uint16))   # низ лифа всегда под баской или подолом, а сидя торчал
    # лицо: темнее щеки у женщины только глаза, брови и губы
    h=(part==N.index('telo'))&(W[:,bi['head']]>.5);z=P[:,2];sk=np.median(c[h&(z>7.55)&(z<8.0)&(P[:,1]<-1.0)],0) if (h&(z>7.55)&(z<8.0)&(P[:,1]<-1.0)).any() else np.median(c[h],0)
    low=h&(z<7.42);k=ss(7.45,7.15,z[low])[:,None] if 0 else np.clip((7.45-z[low])/.25,0,1)[:,None];lum=c.mean(1);c[low]=c[low]*(1-k*.85)+sk*.97*k*.85
    guby=h&(np.abs(P[:,0])<.24)&(np.abs(z-7.25)<.075)&(P[:,1]<-1.15);c[guby]=c[guby]*.4+np.array((168,84,74))*.6
    L['part']=enc(part.astype(np.uint8));L['col']=enc(np.clip(c,0,255).astype(np.uint8))
    S=[]
    k=ob_[I[:,0]];u,inv=np.unique(I[k],return_inverse=True);w=W[u].copy()*.36;w[:,bi['root']]+=.64;V=P[u].copy();V[:,1]=V[:,1]*.92;S.append(('obuv',V,inv.reshape(-1,3),w,c[u]))
    Pm,Im,Wm,pm,_=model(Lm,20);k=pm[Im[:,0]]==Mn['names'].index('polas');u,inv=np.unique(Im[k],return_inverse=True);Vy=Pm[u].copy();f_=np.clip((Vy[:,2]-.0)/.6,0,1)[:,None];Vy[:,:2]*=1-.16*f_;S.append(('yubver',Vy,inv.reshape(-1,3),Wm[u],full(len(u),(255,255,255))))
    for f,w in((ditya,(600,170,50)),(perevyaz,(192,90,0))):
        V,T,Wd,cd=f()
        if w[lv]:T=light(game,V,T,w[lv]);u,inv=np.unique(T,return_inverse=True);S.append(('ditya',V[u],inv.reshape(-1,3),Wd[u],cd[u]))
    for name,V,T,Wv,cv in S:
        n=len(D(L['part'],np.uint8));o,q=w4(Wv)
        for key,t,a in(('pos',np.float32,yup(V)),('nor',np.int8,np.round(yup(smooth(V,T))*127)),('si',np.uint8,o),('sw',np.uint8,q),('part',np.uint8,np.full(len(V),N.index(name))),('col',np.uint8,np.clip(cv,0,255)),('idx',np.uint16,T+n)):L[key]=enc(np.concatenate([D(L[key],t),np.asarray(a).astype(t).ravel()]))
        L['nv']=n+len(V)
    p=D(L['part'],np.uint8);print('слой',lv,'вершин',L['nv'],{x:int((p==N.index(x)).sum()) for x in('obuv','obuvv','baska','tesma','yubver','ditya')})
add(Zh,Mn,0);[add(l,Mn['lod'][i],i+1) for i,l in enumerate(Zh['lod'])]
# коромысло: в лёгких копиях вёдра распадались, берём их заново с близкой
P,I,W,part,c=model(Mn,20);k=part[I[:,0]]==Mn['names'].index('v_koromyslo');u,inv=np.unique(I[k],return_inverse=True);V0,W0,c0,T0_=P[u],W[u],c[u],inv.reshape(-1,3)
key=np.round(V0/.02).astype(int);_,fi,wi=np.unique(key,axis=0,return_index=True,return_inverse=True);wi=wi.ravel();T1=wi[T0_];T1=T1[(T1[:,0]!=T1[:,1])&(T1[:,1]!=T1[:,2])&(T1[:,0]!=T1[:,2])];V1,W1,c1=V0[fi],W0[fi],c0[fi]
for L,want in zip(Mn['lod'],(300,130)):
    p=D(L['part'],np.uint8);I=D(L['idx'],np.uint16).reshape(-1,3);I=I[p[I[:,0]]!=Mn['names'].index('v_koromyslo')];T=light(game,V1,T1,want);u,inv=np.unique(T,return_inverse=True);T=inv.reshape(-1,3);n=len(p);o,q=w4(W1[u]);L['idx']=enc(I.astype(np.uint16))
    for key_,t,a in(('pos',np.float32,yup(V1[u])),('nor',np.int8,np.round(yup(smooth(V1[u],T))*127)),('si',np.uint8,o),('sw',np.uint8,q),('part',np.uint8,np.full(len(u),Mn['names'].index('v_koromyslo'))),('col',np.uint8,c1[u]),('msk',np.uint8,np.tile([0,200,0],(len(u),1))),('idx',np.uint16,T+n)):L[key_]=enc(np.concatenate([D(L[key_],t),np.asarray(a).astype(t).ravel()]))
    print('коромысло граней',len(T))
Q.setdefault('roli',{})['kochevnica']=dict(kind='zhen',vid=2,tall=.93,clip='rs',go='rw',arx='#3e4e68',yubka='#8c4628',plat='#cebc96');json.dump(Q,open(F_,'w'),separators=(',',':'));print('КБ',os.path.getsize(F_)//1024)
