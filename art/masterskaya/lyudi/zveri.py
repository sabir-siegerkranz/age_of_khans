"""Животные для карты (ART-34): вол, овца, баран, пастушья собака. Без Blender: тело из капсул одной кожей (sdf.py), у каждой капсулы своя кость.
python zveri.py [имена] [поворот°] [клип кадр]  -> zveri.png, быстрый черновик рядом с человеком и лошадью
Оси и размер как у людей: x вбок, y вперёд отрицательный, z вверх, человек 16,6."""
import os,sys,math,pickle,numpy as np
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'');sys.path.insert(0,H)
from sdf import solid
V3=lambda *a:np.array(a,float);ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
BONES=['hips','chest','neck','head','jaw','tail1','tail2']+[f+s+k for f in 'FH' for s in 'LR' for k in('u','l','c')];BI={n:i for i,n in enumerate(BONES)}
PAR=dict(hips=None,chest='hips',neck='chest',head='neck',jaw='head',tail1='hips',tail2='tail1');
for f_,p_ in(('F','chest'),('H','hips')):
    for s_ in 'LR':PAR.update({f_+s_+'u':p_,f_+s_+'l':f_+s_+'u',f_+s_+'c':f_+s_+'l'})
def rx(d):a=math.radians(d);c,s=math.cos(a),math.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def rz(d):a=math.radians(d);c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
# ---------- тела. каждая капсула: (кость, a, b, r1, r2, слияние, сжатие, цвет)   цвет: 0 шкура (красит игра), иначе свой
def legs(F,Hn,r,hoof,col,k=.5):   # F, Hn: суставы одной ноги сверху вниз (4 точки) и радиусы
    P=[];J={}
    for f,(pts,rs) in(('F',(F,r[0])),('H',(Hn,r[1]))):
        for s,q in(('L',1),('R',-1)):
            p=[V3(a*q,b,c) for a,b,c in pts];b_=[f+s+x for x in 'ulc'];J[f+s]=p
            for i in range(3):P.append((b_[i],p[i],p[i+1],rs[i],rs[i+1],k if i==0 else k*.5,(.78,1,1) if i==0 else (1,1,1),0))
            t=p[3];P.append((b_[2],t+[0,.05,-t[2]+hoof*.62],t+[0,-hoof*.75,-t[2]+hoof*.55],hoof,hoof*1.02,.12,(1,1,.75),col))
    return P,J
def ox():
    P=[('hips',(0,.2,9.7),(0,4.8,9.7),3.15,2.95,1,(.80,1,1),0),('chest',(0,-4.9,9.5),(0,.2,9.6),2.95,3.2,1,(.80,1,1.03),0),('hips',(0,5.0,10.5),(0,7.0,10.2),2.35,1.75,1,(.95,1,.9),0),('chest',(0,-5.6,11.5),(0,-3.0,11.7),1.5,1.35,1.1,(.75,1,1),0),
       ('chest',(0,-6.2,8.9),(0,-6.0,7.6),1.9,1.35,1,(.7,1,1),0),('neck',(0,-6.0,10.7),(0,-9.9,11.6),2.25,1.45,1,(.72,1,1),0),('neck',(0,-6.2,6.9),(0,-8.4,8.0),1.35,1.15,.35,(.20,1,1),0),('neck',(0,-8.4,8.0),(0,-10.3,9.9),1.15,.55,.35,(.20,1,1),0),('hips',(0,1.5,12.55),(0,7.2,11.75),.62,.62,.45,(.7,1,1),0),
       ('head',(0,-10.4,12.1),(0,-11.9,11.0),1.28,1.08,.5,(.92,1,1),0),('head',(0,-11.9,11.0),(0,-13.7,9.5),1.05,.74,.4,(.88,1,1),0),('head',(0,-13.6,9.55),(0,-14.0,9.15),.78,.70,.2,(1.08,1,1),(46,38,36)),('jaw',(0,-11.2,10.2),(0,-13.4,8.95),.70,.42,.35,(.8,1,1),0)]
    for s in(1,-1):
        P+=[('head',(s*.95,-10.3,13.0),(s*1.85,-10.2,13.4),.52,.42,.08,(1,1,1),(206,190,160)),('head',(s*1.75,-10.2,13.35),(s*2.6,-10.7,14.2),.42,.29,.1,(1,1,1),(206,190,160)),('head',(s*2.6,-10.7,14.2),(s*2.75,-11.3,15.3),.29,.10,.1,(1,1,1),(58,50,46)),
            ('head',(s*1.05,-10.1,12.35),(s*2.35,-9.75,12.15),.30,.42,.2,(1,.5,1),0),('head',(s*.93,-11.75,11.65),(s*.95,-11.8,11.62),.20,.20,.05,(1,1,1),(18,14,12))]
        P+=[('chest',(s*1.55,-3.8,11.7),(s*2.05,-5.3,8.9),.62,1.05,.55,(.62,1,1),0),('hips',(s*1.55,4.3,12.05),(s*1.95,4.7,11.75),.60,.55,.35,(1,1,1),0),('hips',(s*.95,7.6,11.0),(s*1.0,7.8,10.7),.62,.55,.35,(1,1,1),0),('hips',(s*3.35,2.9,10.7),(s*3.25,3.1,9.7),.95,.8,-.9,(1,1,1),0)]
        P+=[('hips',(s*1.35,5.6,9.4),(s*1.55,4.6,7.6),2.0,1.5,.9,(.72,1,1),0),('chest',(s*1.35,-4.6,9.6),(s*1.5,-4.6,7.6),1.7,1.25,.9,(.65,1,1),0)]
    L,J=legs([(1.6,-4.9,8.2),(1.65,-4.1,6.3),(1.6,-4.6,3.5),(1.6,-4.45,1.0)],[(1.6,5.0,8.6),(1.75,3.9,6.3),(1.6,6.4,4.0),(1.6,6.0,1.0)],((1.25,.95,.60,.44),(1.5,1.1,.66,.44)),.64,(44,36,32));P+=L
    P+=[('tail1',(0,7.9,11.0),(0,8.7,8.4),.42,.34,.3,(1,1,1),0),('tail2',(0,8.7,8.4),(0,8.7,5.2),.34,.32,.1,(1,1,1),0),('tail2',(0,8.7,5.3),(0,8.65,4.1),.42,.26,.2,(1,1,1),(40,30,26))]
    return dict(P=P,J=J,neck=V3(0,-6.2,10.9),head=V3(0,-10.0,12.0),jaw=V3(0,-11.0,10.7),tail=(V3(0,7.8,11.1),V3(0,8.7,8.4)),hips=V3(0,4,9.8),chest=V3(0,-3,9.8),step=9.2,duty=.66,lift=.9,graze=(58,-8),res=.21,tint=(.62,.44,.30))
def sheep(ram=0):
    k=1.08 if ram else 1.;P=[('hips',(0,.3,4.75),(0,2.6,4.85),2.0,1.85,.8,(.86,1,.96),0),('chest',(0,-2.4,4.7),(0,.3,4.75),1.85,2.0,.8,(.84,1,.98),0),('chest',(0,-2.0,3.75),(0,2.3,3.75),1.62,1.62,.7,(.95,1,.80),0),('tail1',(-.72,3.95,4.75),(-.78,4.45,3.25),1.12,.98,.28,(1,.72,1),0),('tail1',(.72,3.95,4.75),(.78,4.45,3.25),1.12,.98,.28,(1,.72,1),0),
       ('neck',(0,-2.8,5.5),(0,-4.1,6.7),1.35,.95,.7,(.85,1,1),0),('head',(0,-4.3,7.05),(0,-5.0,6.75),.70,.60,.25,(.88,1,1),(150,128,104)),('head',(0,-5.0,6.75),(0,-6.0,6.0),.56,.40,.2,(.84,1,1),(150,128,104)),('jaw',(0,-4.8,6.35),(0,-5.8,5.75),.36,.27,.2,(.8,1,1),(140,118,96)),('head',(0,-3.95,7.45),(0,-4.45,7.5),.62,.5,.35,(.95,1,.8),0)]
    for s in(1,-1):
        P+=[('head',(s*.50,-4.35,7.0),(s*1.35,-4.25,6.35),.20,.26,.12,(1,.55,1),(128,104,84)),('head',(s*.47,-5.0,6.95),(s*.49,-5.02,6.94),.13,.13,.03,(1,1,1),(16,12,10))]
        if ram:
            c=V3(s*.75,-4.1,7.15);Q=[c+[s*(.18+.10*i),-.72*math.sin(.2+i*.72)*(1-.03*i)*-1*-1,.72*math.cos(.2+i*.72)*(1-.03*i)] for i in range(8)];Q=[V3(p[0],c[1]+(c[1]-p[1])*-1,p[2]) for p in Q]
            for i in range(7):P.append(('head',Q[i],Q[i+1],.33-.034*i,.33-.034*(i+1),.05,(1,1,1),(150,126,92)))
    L,J=legs([(.95,-2.3,4.0),(.95,-2.0,2.9),(.92,-2.25,1.7),(.92,-2.15,.45)],[(.95,2.5,4.2),(1.05,1.9,3.0),(.95,3.1,1.95),(.95,2.9,.45)],((.62,.42,.27,.21),(.85,.52,.29,.21)),.27,(40,32,28),.3);P+=[(b,a,c,r1,r2,kk,sc,cl if cl else ((140,118,96) if b[-1] in 'lc' else 0)) for b,a,c,r1,r2,kk,sc,cl in L]
    dn=lambda q:(lambda v:np.array([v[0],v[1],v[2]*.86 if v[2]<3.6 else v[2]-.504]))(np.array(q,float))   # ноги короче
    P=[(b,dn(a)*k,dn(c)*k,r1*k,r2*k,kk,sc,cl) for b,a,c,r1,r2,kk,sc,cl in P];J={n:[dn(p)*k for p in q] for n,q in J.items()}
    return dict(P=P,J=J,neck=dn(V3(0,-2.6,5.3))*k,head=dn(V3(0,-4.1,6.8))*k,jaw=dn(V3(0,-4.6,6.5))*k,tail=(dn(V3(0,3.8,5.2))*k,dn(V3(0,4.4,4.4))*k),hips=dn(V3(0,2,4.8))*k,chest=dn(V3(0,-1.6,4.8))*k,step=4.4,duty=.64,lift=.5,graze=(86,-20),res=.15,tint=(.80,.72,.60),wool=.16)
def dog():   # кавказская овчарка: крупная голова, короткая морда, грива, густой хвост кольцом, уши под корень
    P=[('hips',(0,.2,5.0),(0,2.4,5.2),1.24,1.26,.6,(.86,1,1),0),('chest',(0,-2.1,4.85),(0,.2,5.0),1.70,1.32,.6,(.78,1,1.08),0),('chest',(0,-2.7,4.3),(0,-1.2,3.75),1.05,.85,.6,(.72,1,1),0),('neck',(0,-2.5,5.9),(0,-3.8,7.0),1.45,1.10,.6,(.95,1,1),0),
       ('head',(0,-4.0,7.6),(0,-4.75,7.5),.88,.80,.25,(1.0,1,.86),0),('head',(0,-4.8,7.22),(0,-6.10,6.92),.62,.47,.22,(.96,1,.88),(62,50,42)),('head',(0,-6.50,7.12),(0,-6.57,7.09),.20,.17,.04,(1.15,1,.9),(14,12,12)),('jaw',(0,-4.7,6.80),(0,-5.85,6.52),.42,.33,.12,(.85,1,.7),(62,50,42)),
       ('tail1',(0,3.3,5.7),(0,4.5,6.4),.34,.50,.25,(.8,1,1),0),('tail1',(0,4.5,6.4),(0,4.75,7.5),.52,.60,.2,(.7,1,1),0),('tail2',(0,4.75,7.5),(0,3.9,8.45),.60,.56,.2,(.7,1,1),0),('tail2',(0,3.9,8.45),(0,2.85,8.1),.56,.42,.2,(.7,1,1),0),('tail2',(0,2.85,8.1),(0,2.75,7.35),.42,.22,.2,(.7,1,1),0)]
    for t in np.linspace(0,1,9):a=-.5+3.9*t;q=('tail1' if t<.35 else 'tail2');P.append((q,(0,3.75+.72*math.cos(a),7.4+.80*math.sin(a)),(.10*(-1)**int(t*8),3.75+1.38*math.cos(a+.18),7.4+1.46*math.sin(a+.18)),.30,.06,.10,(1,1,1),0))   # пряди по кольцу хвоста
    for s in(1,-1):P+=[('head',(s*.62,-3.8,8.12),(s*.74,-3.76,8.34),.25,.17,.08,(1,.7,1),(70,58,48)),('head',(s*.40,-4.98,7.68),(s*.41,-5.01,7.67),.11,.11,.03,(1,1,1),(12,9,8)),('hips',(s*.70,2.7,4.8),(s*.85,2.0,3.7),1.05,.70,.5,(.72,1,1),0)]
    L,J=legs([(.95,-2.2,4.2),(1.0,-1.8,3.0),(.95,-2.15,1.65),(.95,-2.1,.45)],[(.95,2.3,4.4),(1.05,1.6,3.1),(.95,2.8,1.9),(.95,2.55,.45)],((.70,.46,.31,.27),(.86,.52,.32,.27)),.34,(176,158,132),.35);P+=L
    return dict(P=P,J=J,neck=V3(0,-2.4,5.4),head=V3(0,-3.8,7.2),jaw=V3(0,-4.6,6.95),tail=(V3(0,3.2,5.6),V3(0,4.7,7.4)),hips=V3(0,2,5.0),chest=V3(0,-1.6,5.0),step=5.4,duty=.60,lift=.7,graze=(75,-10),res=.14,tint=(.66,.58,.47),wool=.055,plash=1)
KIND=dict(ox=ox,sheep=sheep,ram=lambda:sheep(1),dog=dog)
def noise(P,s,seed=4):
    r=np.random.RandomState(seed);v=np.zeros(len(P))
    for o in range(3):
        for _ in range(7):k=r.randn(3)*s*1.9**o;v+=np.sin(P@k+r.rand()*6.28)*.6**o/7
    return v
def dist(P,p):   # до капсулы
    b,a,c,r1,r2,k,sc,_=p;a,c,sc=map(lambda v:np.asarray(v,float),(a,c,sc));m=(a+c)/2;Q=(P-m)/sc;A=(a-m)/sc;B=(c-m)/sc;ab=B-A;t=np.clip(((Q-A)@ab)/max(ab@ab,1e-9),0,1);r=Q-A-t[:,None]*ab;l=np.linalg.norm(r,axis=1)+1e-9;return np.linalg.norm(r*sc,axis=1)*(1-(r1+t*(r2-r1))/l)   # настоящая длина: плоская складка не тянет к себе чужие ноги
def mesh(K,res=None):   # сетка, веса, цвет
    P=K['P'];V,F=solid([p[1:7] for p in P],res or K['res'],.55);V[:,2]=np.maximum(V[:,2],0);n=np.zeros_like(V);f=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);[np.add.at(n,F[:,k],f) for k in range(3)];n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
    if ((V-V.mean(0))*n).sum(1).mean()<0:F=F[:,::-1];n=-n
    D=np.stack([dist(V,p) for p in P],1);W=np.zeros((len(V),len(BONES)));near=np.argmin(D,1)
    wd=.30 if K['res']<.2 else .5
    for i,p in enumerate(P):W[:,BI[p[0]]]+=np.exp(-np.maximum(D[:,i]-D.min(1),0)/wd)*np.maximum(.15,p[3])
    i=np.argsort(-W,1)[:,4:];np.put_along_axis(W,i,0,1);W/=W.sum(1,keepdims=True)
    col=np.full((len(V),3),150.);fixed=np.zeros(len(V),int)
    for i,p in enumerate(P):
        if p[7]:m=near==i;col[m]=p[7];fixed[m]=1
    sh=.80+.20*np.clip(n[:,2]*.6+.6,0,1)+.13*noise(V,.9)
    if K.get('plash'):e=ss(5.0,5.9,V[:,2]+.25*noise(V,1.3,9))*ss(-3.6,-2.2,V[:,1]);sh=sh*(1-.42*e)+.10*(1-e)   # тёмный чепрак, светлые ноги и грудь
    if K.get('wool'):w=noise(V,3.2,7);V=V+n*(K['wool']*w*(fixed==0))[:,None];sh=sh+.18*w
    lo=V[:,2]/V[:,2].max();sh*=np.interp(lo,[0,.25,.5,1],[.72,.92,1.04,1.]);col=np.clip(col*sh[:,None],0,255);return V,F,W,col,fixed,n
# ---------- движения
def fk(K,rot,sh=(0,0,0)):   # rot: кость -> 3x3 относительно родителя; суставы в покое
    piv=dict(hips=K['hips'],chest=K['chest'],neck=K['neck'],head=K['head'],jaw=K['jaw'],tail1=K['tail'][0],tail2=K['tail'][1])
    for l,p in K['J'].items():piv.update({l+'u':p[0],l+'l':p[1],l+'c':p[2]})
    M={}
    for b in BONES:
        R=rot.get(b,np.eye(3));T=np.eye(4);T[:3,:3]=R;T[:3,3]=piv[b]-R@piv[b]
        if PAR[b] is None:T[:3,3]+=np.array(sh)
        M[b]=T if PAR[b] is None else M[PAR[b]]@T
    return M
def leg(K,rot,M,l,foot,can):   # поставить копыто в точку: пясть под углом can к покою, две верхние кости по двум сторонам треугольника
    p=K['J'][l];par=M[PAR[l+'u']];hipw=(par@np.r_[p[0],1])[:3];c=rx(can)@(p[3]-p[2]);an=foot-c;a,b=np.linalg.norm((p[1]-p[0])[1:]),np.linalg.norm((p[2]-p[1])[1:]);d=an-hipw;L=min(np.hypot(d[1],d[2]),(a+b)*.998);base=math.atan2(d[2],d[1]);q=math.acos(np.clip((a*a+L*L-b*b)/(2*a*L),-1,1));sg=1 if l[0]=='F' else -1
    # локоть назад (y+), колено вперёд (y-)
    best=None
    for s in(1,-1):
        th=base+s*q;k=hipw+[0,a*math.cos(th),a*math.sin(th)]
        if best is None or (k[1]-best[1][1])*sg>0:best=(th,k)
    th,k=best;r0=math.atan2((p[1]-p[0])[2],(p[1]-p[0])[1]);A=math.degrees(th-r0);v=an-k;B=math.degrees(math.atan2(v[2],v[1])-math.atan2((p[2]-p[1])[2],(p[2]-p[1])[1]));pr=par[:3,:3]
    rot[l+'u']=pr.T@rx(A);rot[l+'l']=rx(A).T@rx(B);rot[l+'c']=rx(B).T@rx(can)
PH=dict(HL=0,FL=.25,HR=.5,FR=.75)
def frame(K,clip,t):
    rot={};s=lambda f,p=0:math.sin(2*math.pi*(f*t+p));feet={};sh=[0,0,0]
    if clip=='walk':
        sh[2]=.012*K['step']*s(2,.1);rot['hips']=rz(1.6*s(1));rot['chest']=rz(-2.4*s(1));rot['neck']=rx(2.4*s(2,.2));rot['head']=rx(-1.5*s(2,.1));rot['tail1']=rx(3)@rz(6*s(1));rot['tail2']=rz(9*s(1,-.15))
        for l,p0 in PH.items():
            u=(t+p0)%1;d=K['duty'];S=K['step']*d;f=K['J'][l][3].copy();c=0
            if u<d:q=u/d;f[1]+=S*(q-.5);c=-16*(q-.5) if l[0]=='F' else -14*(q-.5)
            else:q=(u-d)/(1-d);e=q*q*(3-2*q);f[1]+=S*(.5-e);f[2]+=K['lift']*math.sin(math.pi*q)**.8*(1.35 if l[0]=='F' else 1.);c=(-8*(1-q)+8*q)-(46 if l[0]=='F' else 26)*math.sin(math.pi*q)**1.1
            feet[l]=(f,c)
    else:
        b=s(1);sh[2]=.02*b*(K['hips'][2]/9);rot['tail1']=rz(10*s(2))@rx(2);rot['tail2']=rz(16*s(2,-.12))
        if clip=='graze':c_,g,h=pasti(K);rot['chest']=rx(c_);rot['neck']=rx(g+2.2*s(2))@rz(6*s(1));rot['head']=rx(h+3*s(4))@rz(4*s(1,.1));rot['jaw']=rx(5*max(0,s(6)))
        else:rot['neck']=rx(1.2*b)@rz(7*s(1,.1));rot['head']=rz(9*s(1))@rx(2*s(2));rot['jaw']=rx(3*max(0,s(4)))
        for l in PH:feet[l]=(K['J'][l][3].copy(),0)
    M=fk(K,rot,sh)
    for l,(f,c) in feet.items():leg(K,rot,M,l,f,c)
    M=fk(K,rot,sh);return np.array([M[b] for b in BONES])
def pasti(K):   # углы, при которых морда у самой травы: сперва шея, потом грудь
    if 'pasti' in K:return K['pasti']
    mz=min((p for p in K['P'] if p[0]=='head' and not abs(p[1][0])>.01),key=lambda p:p[2][1]);m=np.array(mz[2],float);best=None
    for c in range(0,22,3):
        for g in range(30,112,4):
            for h in(-30,-20,-10,0,10,20):
                M=fk(K,dict(chest=rx(c),neck=rx(g),head=rx(h)));q=(M['head']@np.r_[m,1])[:3];pitch=c+g+h;e=abs(q[2]-mz[4]*.9)*3+c*.12+abs(pitch-K['graze'][0])*.03+(9 if q[2]<mz[4]*.6 else 0)
                if best is None or e<best[0]:best=(e,c,g,h)
    K['pasti']=best[1:];return best[1:]
def posed(V,W,M):return np.einsum('vb,bij,vj->vi',W,M[:,:3],np.c_[V,np.ones(len(V))])
# ---------- ярмо на пару: в осях левого вола (правый стоит на 7.2 вправо)
GAP=7.2
def yarmo():
    y,z=-7.4,13.0;P=[((-2.0,y,z+.35),(3.6,y,z+.75),.42,.46,.2),((3.6,y,z+.75),(9.2,y,z+.35),.46,.42,.2),((3.6,y-1.3,z+.5),(3.6,17,z-3.2),.36,.40,.2)]
    for c in(0,GAP):
        for s in(-1,1):P+=[((c+s*1.75,y,z+.7),(c+s*1.55,y+.2,z-4.0),.20,.18,.1)]
        P+=[((c-1.55,y+.2,z-4.0),(c+1.55,y+.2,z-4.0),.19,.19,.1)]
    V,F=solid(P,.2,.3);return V,F
# ---------- черновик
def rast(S,W,H_,s,cx,cy,yaw):   # S: [(V,F,C)]
    a=math.radians(yaw);R=rz(yaw);t=.20;R=np.array([[1,0,0],[0,math.cos(t),-math.sin(t)],[0,math.sin(t),math.cos(t)]])@R;z=np.full((H_,W),1e9);im=np.full((H_,W,3),(122,106,82.))
    for V,F,C in S:
        v=V@R.T;q=v[F];n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;n*=np.where(n[:,1]>0,-1,1)[:,None];sh=.40+.68*np.clip(n@V3(.5,-.6,.62),0,1);C=(C[F].mean(1) if len(C)==len(V) else C)*sh[:,None];P=np.stack([cx+v[:,0]*s,cy-v[:,2]*s,v[:,1]],1)
        for k,(a,b,c) in enumerate(P[F]):
            x0,x1=int(max(0,min(a[0],b[0],c[0]))),int(min(W-1,max(a[0],b[0],c[0])+1));y0,y1=int(max(0,min(a[1],b[1],c[1]))),int(min(H_-1,max(a[1],b[1],c[1])+1))
            if x1<x0 or y1<y0:continue
            X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
            if abs(d)<1e-9:continue
            u=((b[1]-c[1])*(X-c[0])+(c[0]-b[0])*(Y-c[1]))/d;w=((c[1]-a[1])*(X-c[0])+(a[0]-c[0])*(Y-c[1]))/d;e=1-u-w;zz=u*a[2]+w*b[2]+e*c[2];ok=(u>=-.01)&(w>=-.01)&(e>=-.01)&(zz<z[y0:y1+1,x0:x1+1]);z[y0:y1+1,x0:x1+1][ok]=zz[ok];im[y0:y1+1,x0:x1+1][ok]=C[k]
    return im
def paint(K,col,fixed,tint=None):t=np.array(tint or K['tint']);return np.where(fixed[:,None]==1,col,np.clip(col/150*np.array(t)*255*.9,0,255))
if __name__=='__main__':
    from PIL import Image
    N=(sys.argv[1] if len(sys.argv)>1 and sys.argv[1] else 'ox,sheep,ram,dog').split(',');yaw=float(sys.argv[2]) if len(sys.argv)>2 else 62;cw,ch=440,330;cl=[('walk',.10),('walk',.45),('stand',.2),('graze',.3)];im=np.zeros((ch*len(N),cw*len(cl),3))
    for i,n in enumerate(N):
        K=KIND[n]();V,F,W,c,fx,_=mesh(K);C=paint(K,c,fx);print(n,'граней',len(F),'рост',V[:,2].max().round(1));s=17 if n=='ox' else 30
        for j,(q,t) in enumerate(cl):
            S=[(posed(V,W,frame(K,q,t)),F,C)]
            if n=='ox' and j==0:S+=[(S[0][0]+[GAP,0,0],F,C*.8)];y=yarmo();S+=[(y[0],y[1],np.full((len(y[1]),3),(110,78,48.)))]
            im[i*ch:(i+1)*ch,j*cw:(j+1)*cw]=rast(S,cw,ch,s*(.72 if n=='ox' and j==0 else 1),cw/2,ch-40,yaw)
    Image.fromarray(im.clip(0,255).astype('uint8')).save(H+'zveri.png')
