"""python3 podpisi.py — расчёт подписей дивана для всех залов без рендера: чьё лицо под чьей подписью, какие подписи задевают друг друга, кто за краем, что растёт из головы"""
import math,re,sys,os,itertools
A=os.path.dirname(os.path.abspath(__file__))+'/masterskaya/'; pi=math.pi
sub=lambda a,b:[x-y for x,y in zip(a,b)]; nrm=lambda a:[x/math.sqrt(sum(q*q for q in a)) for x in a]; cr=lambda a,b:[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]; dt=lambda a,b:sum(x*y for x,y in zip(a,b))
def zal(f):
    s=open(A+'art/'+f).read(); e=dict(math=math,HP=0,AB=0,YB=0)
    for m in re.finditer(r'^(HP) = ([\d.]+)|\b(HP) = ([\d.]+)',s,re.M): e['HP']=float(m[2] or m[4]); break
    k=re.search(r'KH = (\(.*?\));',s); e['KH']=eval(k[1]) if k else None
    return eval(re.search(r'^PLACES = (\{.*?\})\s*(#.*)?$',s,re.M)[1],e),eval(re.search(r'CAM = (\(.*?\)); FOG',s)[1])
d=open(A+'lyudi/dvor/divan.py').read(); K=eval(re.search(r"^T=(\[.*?\])$",d,re.M)[1]); Z={'Карабах новый':({n:p for n,*p in K},((0,-1.35,1.66),(0,5,1.16),27)),**{n:zal(f) for n,f in (('Шеки','hall_seki.py'),('Грузия','hall_gurcu.py'),('Иран','hall_iran.py'),('Баку новый','hall_more.py'))}}
stoit={'Грузия':{'general','bek','poet'},'Иран':{'heir','general','bek','poet','ulema','bazaar','scribe'}}
TX=dict(khan=("The khan’s seat","offices of the realm","three offices stand empty"),scribe=("The ledger","Mirzə Məhəmməd, treasurer","+183 every season"),bazaar=("The bazaar","favour 62","content"),ulema=("The ulema","favour 41","displeased"),bek=("The nobles","favour 48","content"),poet=("Protégés","Molla Pənah","lives in want"),general=("The army","Mehrəli bəy, general","his loyalty is failing"),heir=("The heir","İbrahim Xəlil","the seat is empty"),petitioner=("A petition","three matters to hear","waits for your word"))
IGR=dict(ledger='scribe',petition='petitioner')
def proverka(im,G):   # G: имя -> (x головы, верх места, лицо верх, лицо низ, пол-лица, левый край, правый край), точки 1600x900
    out=[]; L={}
    for n,g in G.items():
        if n not in TX: continue
        w=max(.43*29*len(TX[n][0]),*(.42*20*len(t) for t in TX[n][1:])); h=29*1.05+2*20*1.22; dx={'bek':.08,'poet':-.10}.get(n,0)*(g[6]-g[5]) if g[7] else 0; c=g[0]+dx; l=c-w/2
        l=max(10,min(l,1550-w)); b=g[1]-10-5; L[n]=(l,b-h,l+w,b)
        if g[5]<-.25*(g[6]-g[5]) or g[6]>1600+.25*(g[6]-g[5]): out.append('за краем: %s (%d..%d)'%(n,g[5],g[6]))
    for n,(l,t,r,b) in L.items():
        for m,g in G.items():
            if m!=n and l<g[0]+g[4] and r>g[0]-g[4] and t<g[3] and b>g[2]: out.append('подпись %s на лице %s'%(n,m))
    N=list(L)
    for i,a in enumerate(N):
        for c in N[i+1:]:
            p,q=L[a],L[c]
            if p[0]<q[2]+6 and p[2]>q[0]-6 and p[1]<q[3] and p[3]>q[1]: out.append(('ПОСТОЯННЫЕ ' if {a,c}=={'khan','scribe'} else 'всегда при зове ' if {a,c}&{'khan','scribe'} else 'редко ')+'подписи вместе: %s и %s, на %d точек'%(a,c,min(p[2]-q[0],q[2]-p[0])))
    print('==',im); [print('  ',o) for o in out] or print('   чисто')
def iz_mest(P,cam,st):
    C,T,f=cam; F=nrm(sub(T,C)); X=nrm(cr(F,[0,0,1])); U=cr(X,F); G={}
    def pr(p): d=sub(p,C); z=dt(d,F); k=f/36*1600/z; return 800+dt(d,X)*k,450-dt(d,U)*k,k
    for n,(x,y,z,a) in P.items(): s=n in st or n in('petitioner','guard1','guard2'); u,v,k=pr((x,y,z+(1.76 if s else .90))); w=(.27 if s else .42)*k; G[n]=(u,v,v+.10*k,v+.32*k,.11*k,u-w,u+w,0)
    return G
STOLB={'Грузия':[(k,6.75) for k in(-3.55,-1.42,1.22,3.45)],'Баку новый':[(k,6.7) for k in(-1.95,0,1.95)]+[(-7.0,52),(-4.9,52.6)]}
def korob(n,g,up):
    w=max(.43*29*len(TX[n][0]),*(.42*20*len(t) for t in TX[n][1:])); h=29*1.05+2*20*1.22; l=max(10,min(g[0]-w/2,1550-w)); b=(g[3]+6+h if up=='грудь' else g[1]-15-up); return (l,b-h,l+w,b)
def hit(p,q,d=6): return p[0]<q[2]+d and p[2]>q[0]-d and p[1]<q[3] and p[3]>q[1]
def podbor(n_,G,fix=()):
    N=[n for n in TX if n in G]; op={n:(['грудь',0] if n=='scribe' else [0,35,70,105,140]) for n in N}; lic={m:(g[0]-g[4],g[2],g[0]+g[4],g[3]) for m,g in G.items()}; B={}; C1={}
    for n in N:
        for u in op[n]:
            b=korob(n,G[n],u); B[n,u]=b; C1[n,u]=sum(100 for m,f in lic.items() if hit(b,f,0) and m!=n)+(0 if u in(0,'грудь') else u/35)+(1 if n=='scribe' and u==0 else 0)+(200 if b[1]<100 else 0)
    C2={}
    for a,c in itertools.combinations(N,2):
        ves=60 if {a,c}=={'khan','scribe'} else 30 if {a,c}&{'khan','scribe'} else 6
        for u in op[a]:
            for v in op[c]: C2[a,u,c,v]=ves*hit(B[a,u],B[c,v])
    best=(1e9,)
    def idti(i,cur,c):
        nonlocal best
        if c>=best[0]: return
        if i==len(N): best=(c,dict(cur)); return
        n=N[i]
        for u in op[n]: idti(i+1,cur+[(n,u)],c+C1[n,u]+sum(C2[a,v,n,u] for a,v in cur))
    idti(0,[],0); c,R=best; print('==',n_,'цена %.0f'%c,{k:v for k,v in R.items() if v!=0})
    for n in N:
        for m,f in lic.items():
            if m!=n and hit(B[n,R[n]],f,0): print('   ОСТАЛОСЬ: подпись',n,'на лице',m)
    for a,c_ in itertools.combinations(N,2):
        if C2[a,R[a],c_,R[c_]]: p,q=B[a,R[a]],B[c_,R[c_]]; print('   ОСТАЛОСЬ: подписи',a,'и',c_,'на %d точек'%min(p[2]-q[0],q[2]-p[0]))
    for n,u in R.items():   # на сколько сдвинуть верх места в court_<двор>.json, единицы 160x90: минус вверх
        if u: print('   SEATS %s: верх %+.1f'%(n,(korob(n,G[n],u)[3]-korob(n,G[n],0)[3])/10))
    return R
if __name__=='__main__':
    for n,(P,c) in Z.items():
        G=iz_mest(P,c,stoit.get(n,set())); podbor(n,G)
        for X,Y in STOLB.get(n,()):
            q=iz_mest({'guard1':(X,Y,0,0)},c,set())['guard1']; w=max(8,.22*(q[6]-q[5])); [print('   из головы растёт столб:',m) for m,g in G.items() if abs(g[0]-q[0])<w+g[4] and g[1]<560]
