"""Женщины, сидячие позы, работа (ART-33). python zhen.py W H проходов [имена] [кадр 0..1] -> zhen.png
Одежда — сетки в покое тела с весами костей, поэтому печётся в host.json тем же путём, что пола всадника.
Женщина: короткий арxалыг поверх широкой юбки до земли, кялагаи на голове и плечах; на улице чадра с открытым лицом. Лицо, руки и ступни общие с мужчиной."""
from roli import *
import roli,lib
nb=MAN['W'].shape[1];P_=MAN['P'];I_=MAN['I'];pn=MAN['names'];part=MAN['part']
def bw(n,**k):   # веса: bw(n, root=массив, chest=...), сумма 1
    w=np.zeros((n,nb))
    for b,v in k.items():w[:,ix[b]]=v
    return w/np.maximum(w.sum(1,keepdims=True),1e-9)
def grid(A):n,m=A.shape[:2];q=lambda i,j:i*m+j;return [(q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1)) for i in range(n-1) for j in range(m-1)]
def curve1(T,x):T=np.array(T,float);return np.array([np.interp(x,T[:,0],T[:,k]) for k in range(1,T.shape[1])])
def sm(T,x):   # плавно по точкам
    T=np.array(T,float);from scipy.interpolate import PchipInterpolator as Pc
    return [Pc(T[:,0],T[:,k])(x) for k in range(1,T.shape[1])]
# ---------- голова под платком: (доля, z, rx, ry вперёд, ry назад, cy, раскрытие лица в градусах)
HEAD=[(0,9.24,.04,.04,.04,-.52,0),(.10,9.17,.46,.46,.46,-.50,0),(.22,8.98,.80,.78,.80,-.48,0),(.33,8.74,.97,1.06,.98,-.48,2),(.40,8.56,1.03,1.22,1.02,-.48,34),(.50,8.25,1.07,1.26,1.06,-.48,50),(.62,7.85,1.10,1.26,1.08,-.48,54),(.74,7.42,1.10,1.24,1.06,-.46,48),(.84,7.05,1.08,1.20,1.02,-.42,32),(.92,6.80,1.12,1.18,1.04,-.38,9),(1,6.55,1.32,1.22,1.14,-.34,3)]
def hood(open_=1.,big=1.,n=44,m=22):
    v=np.linspace(0,1,m);z,rx,rf,rb,cy,op=sm(HEAD,v);u=np.linspace(0,1,n);R=np.zeros((m,n,3))
    for j in range(m):
        f0=np.radians(max(0,op[j])*open_);f=f0+(2*np.pi-2*f0)*u;c=np.cos(f);k=1+(big-1)*min(1,v[j]*2);R[j]=np.stack([rx[j]*k*np.sin(f),cy[j]-np.where(c>0,rf[j],rb[j]*k)*c,z[j]+(big-1)*.35+.10*c*(v[j]>.3)*0+0*f],1)
    return R
def headw(V):z=V[:,2];h=ss(6.45,6.95,z);return bw(len(V),head=h,chest=1-h)
VEIL=[0,0,0,16,42,60,66,64,60,56,52]   # раскрытие кялагаи: лоб, виски и шея открыты
def kelagayi(big=1.):   # кялагаи по снимкам из Шемахи: с темени на плечи, спереди открыт, сзади угол, края свисают на грудь
    H0=[list(r) for r in HEAD];sv=HEAD[:]
    for k,r in enumerate(H0):r[6]=VEIL[k];r[2]*=1.05 if k>4 else 1.
    HEAD[:]=[tuple(r) for r in H0];H=hood(1.,big);HEAD[:]=sv;m,n=H.shape[:2];u=np.linspace(0,1,n);g0,g1=np.radians(52),np.radians(34);S=[]
    for t in np.linspace(0,1,14)[1:]:
        q=t**.6;f0=g0+(g1-g0)*t;f=f0+(2*np.pi-2*f0)*u;c,s=np.cos(f),np.sin(f);end=np.where(c>.3,3.75,np.where(c>-.2,3.75+(.3-c)*2.7,5.1))-np.where(c<-.2,3.3*np.clip((-.2-c)/.8,0,1)**1.25,0)
        rx=1.36+1.12*q;rf=1.20+.66*q;rb=1.14+.44*q;fo=(.05+.16*t)*(np.sin(f*10+.6)*.6+np.sin(f*6+2+t)*.5)*(.4+.6*(c<.2));S.append(np.stack([(rx+fo)*s,-.32-np.where(c>0,rf+fo,rb+fo)*c,6.55+(end-6.55)*t],1))
    A=np.concatenate([H,np.array(S)]);V=A.reshape(-1,3);return V,grid(A),headw(V),len(H)*n
def konec():   # один конец перекинут под подбородком через грудь за другое плечо
    from scipy.interpolate import PchipInterpolator as Pc
    P=np.array([(-1.22,-1.05,6.25),(-.75,-1.62,5.85),(.05,-1.95,5.55),(.95,-1.90,5.75),(1.70,-1.35,6.10),(2.05,-.35,6.25),(1.95,.70,5.75),(1.80,1.28,4.6),(1.75,1.42,3.4)]);T=np.linspace(0,1,len(P));t=np.linspace(0,1,26);c=np.stack([Pc(T,P[:,k])(t) for k in range(3)],1);d=np.gradient(c,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];o=c-[0,-.3,5.2];o[:,2]=np.interp(t,[0,.5,.65,1],[0,.9,.9,0]);o/=np.linalg.norm(o,axis=1)[:,None];b=np.cross(d,o);b/=np.linalg.norm(b,axis=1)[:,None];w=np.interp(t,[0,.2,.5,.75,1],[.34,.62,.66,.60,.85]);A=[]
    for k in range(9):v=k/8*2-1;A.append(c+b*(v*w)[:,None]+o*(.10+.07*np.cos(v*7+t*3)-.12*v*v)[:,None])
    A=np.array(A).transpose(1,0,2);V=A.reshape(-1,3);return V,grid(A),bw(len(V),chest=np.ones(len(V))),0
def araxcin():   # шапочка под платком: видна надо лбом
    v=[(8.30,.985,1.16,1.0),(8.42,1.0,1.18,1.0),(8.66,.93,1.02,.92),(8.86,.74,.74,.72),(9.00,.40,.40,.40),(9.04,.03,.03,.03)];f=np.linspace(0,2*np.pi,33);A=np.array([np.stack([rx*np.sin(f),-.48-np.where(np.cos(f)>0,rf,rb)*np.cos(f),np.full(33,z)],1) for z,rx,rf,rb in v]);V=A.reshape(-1,3);return V,grid(A),bw(len(V),head=np.ones(len(V))),0
def chadra():   # чадра: одна ткань от темени до земли, края сведены спереди и держатся изнутри
    H=hood(.92,1.04,n=60);m,n=H.shape[:2];u=np.linspace(0,1,n);T=[(6.55,1.36,1.27,1.18),(6.1,2.15,1.52,1.42),(5.5,2.72,1.85,1.62),(4.4,2.92,2.30,1.72),(3.0,2.90,2.52,1.75),(1.0,2.84,2.40,1.95),(-2,2.98,2.45,2.20),(-5,3.18,2.62,2.42),(-7.65,3.40,2.85,2.65)];S=[]
    T=np.array(T[::-1])
    for z in np.linspace(6.55,-7.65,26)[1:]:
        rx,rf,rb=[np.interp(z,T[:,0],T[:,k]) for k in(1,2,3)];t=ss(6.2,-6,z);f=np.radians(3)*(1-u)-np.radians(9)*t*(1-u)+(2*np.pi+np.radians(9)*ss(6.5,5.6,z))*u;c,s=np.cos(f),np.sin(f);k_=np.exp(-((z-4.3)/1.1)**2);ff=lambda a:1-2*np.abs(np.sin(a))**.7;fo=(.05+.24*t)*(ff(f*5.5+.6*t+1)*.55+ff(f*3.5+2+.8*t)*.6)+(.05+.05*k_)*np.sin(f*17+t*2);rf=rf-.42*k_;rx=rx-.10*k_;S.append(np.stack([(rx+fo)*s,-.32-np.where(c>0,rf,rb)*c-fo*c,np.full(n,z)],1)+np.stack([0*f,-.16*ss(.90,.96,u),0*f],1))
    A=np.concatenate([H,np.array(S)]);V=A.reshape(-1,3);z=V[:,2];h=ss(6.45,6.95,z);r=ss(3.2,1.2,z);side=np.clip(.5+V[:,0]/6,0,1);l=.38*ss(0,-7,z);return V,grid(A),bw(len(V),head=h,chest=(1-h)*(1-r),root=r*(1-l),thighL=r*l*side,thighR=r*l*(1-side)),0
def loft(T,nz,n=48,folds=(0,0),lift=None):
    T=np.array(T,float);t=np.linspace(0,1,nz);z=T[0,0]+(T[-1,0]-T[0,0])*t;o=np.argsort(T[:,0]);f=np.linspace(0,2*np.pi,n);A=[]
    for k,zz in enumerate(z):
        rx,ry,cy=[np.interp(zz,T[o,0],T[o,j]) for j in(1,2,3)];a=folds[0]+(folds[1]-folds[0])*t[k];g=np.sin(f*13+.8*t[k])*.55+np.sin(f*8+2-.6*t[k])*.5+np.sin(f*21+1)*.2;A.append(np.stack([(rx+a*g)*np.sin(f),cy-(ry+a*g)*np.cos(f),np.full(n,zz)],1))
    return np.array(A)
def poyas():   # пояс: серебряные бляхи на талии
    A=loft([(2.62,1.58,1.56,-.36),(2.5,1.66,1.64,-.36),(2.12,1.68,1.66,-.36),(2.0,1.58,1.58,-.36)],7,40);V=A.reshape(-1,3);k=ss(1.4,2.4,V[:,2]);return V,grid(A),bw(len(V),root=1-k,spine=k),0
def yubka(low=-7.55):   # широкая юбка сборками от пояса до земли
    A=loft([(2.15,1.40,1.38,-.35),(1.2,1.72,1.68,-.35),(.2,2.35,2.15,-.33),(-3,2.90,2.55,-.28),(low,3.38,2.95,-.22)],20,60,(.03,.17));V=A.reshape(-1,3);t=ss(1.5,-7,V[:,2]);side=np.clip(.5+V[:,0]/6.5,0,1);l=.42*t;return V,grid(A),bw(len(V),root=1-l,thighL=l*side,thighR=l*(1-side)),0
def baska():   # короткие полы архалыга поверх юбки, верх уходит под пояс
    A=loft([(2.45,1.38,1.36,-.36),(1.75,1.62,1.62,-.36),(.45,2.44,2.32,-.34)],7,48,(.0,.07));V=A.reshape(-1,3);k=ss(1.4,2.4,V[:,2]);return V,grid(A),bw(len(V),root=1-k,spine=k),0
def kant(V,F,W,i0,n,w=.26,out=.05):pass
def lif():   # верх архалыга: кафтан мужчины выше пояса, уже в плечах, с грудью и талией
    co=part==0;T=I_[co[I_[:,0]]];T=T[(P_[T][:,:,2]>1.35).any(1)&~(P_[T][:,:,2]<.9).any(1)];u,inv=np.unique(T,return_inverse=True);V=P_[u].copy();x,y,z=V.T;ax=np.abs(x);arm_=ss(1.55,2.3,ax)
    V[:,0]=x*(1-.17*(1-arm_)*np.exp(-((z-2.3)/1.1)**2));bu=np.exp(-((ax-.72)/.55)**2-((z-4.35)/.62)**2)*(y<-.6);V[:,1]-=.42*bu;V[:,1]*=1-.13*(1-arm_)*np.exp(-((z-2.3)/1.1)**2)
    return V,inv.reshape(-1,3).tolist(),MAN['W'][u],0,MAN['U'][u]
# ---------- сидя: ткань поверх ног, система таза
def lap_cross():   # по-турецки: пола лежит на бёдрах до середины, между ними провисает, сзади на полу; колени в стороны и сапоги видны
    n,m=61,13;f=np.linspace(0,2*np.pi,n);a=np.degrees(np.minimum(f,2*np.pi-f));c,s=np.cos(f),np.sin(f);out=np.interp(a,[0,20,44,70,95,120,180],[2.8,3.2,4.05,3.5,2.75,2.45,2.2]);rid=np.exp(-((a-46)/25)**2);A=[]
    for k in range(m):
        t=k/(m-1);r=1.70+(out-1.70)*t;mid=np.interp(t,[0,.3,1],[1.80,1.35,.35]);top=np.interp(t,[0,.25,.85,1],[1.80,1.72,1.48,1.02]);bac=1.80-2.75*t**1.1;low=np.where(a<46,mid,np.where(a>95,bac,mid+(bac-mid)*np.clip((a-46)/49,0,1)));z=top*rid+low*(1-rid);fo=(.07*np.sin(f*15+1)+.05*np.sin(f*8+t*3))*t;A.append(np.stack([r*s*(1+fo*.2),-.38-r*c*(1+fo*.2),z+fo*.6],1))
    A=np.array(A);V=A.reshape(-1,3);return V,grid(A),bw(len(V),root=np.ones(len(V))),0
def lap_zh():   # женщина на ковре: юбка целиком накрывает ноги и лежит вокруг кругом
    n,m=61,15;f=np.linspace(0,2*np.pi,n);a=np.degrees(np.minimum(f,2*np.pi-f));c,s=np.cos(f),np.sin(f);out=np.interp(a,[0,25,58,85,115,180],[5.0,5.4,5.75,4.7,3.4,2.9]);fr=np.clip((125-a)/45,0,1);kn=np.exp(-((a-50)/24)**2);A=[]
    for k in range(m):
        t=k/(m-1);r=1.55+(out-1.55)*t**.85;z=np.interp(t,[0,.12,.35,.62,.80,.92,1],[2.10,1.72,1.45,1.25,.80,-.35,-1.10])*fr+(2.10-3.2*t**.8)*(1-fr)+kn*np.exp(-((t-.60)/.2)**2)*.45-(1-kn)*fr*.45*np.exp(-((t-.55)/.25)**2);fo=(.20*np.sin(f*15+1+t)+.13*np.sin(f*9+t*3))*t;A.append(np.stack([r*s*(1+fo*.16),-.36-r*c*(1+fo*.16),z+fo*.55*(1-t**6)],1))
    A=np.array(A);V=A.reshape(-1,3);return V,grid(A),bw(len(V),root=np.ones(len(V))),0
def lap_edge(low=-2.3):   # на краю: пола лежит на бёдрах и свисает с колен
    n,m=29,18;U=np.linspace(-1,1,n);t=np.linspace(0,1,m);y,z=sm([(0,-1.70,1.95),(.14,-2.5,2.25),(.42,-4.3,2.32),(.55,-5.25,1.75),(.68,-5.50,.45),(1,-5.35,low)],t);A=[]
    ty,tz=np.gradient(y),np.gradient(z);l=np.hypot(ty,tz);ny,nz=tz/l,-ty/l
    for j in range(m):
        hw=np.interp(t[j],[0,.14,.42,1],[1.55,2.0,2.35,2.45]);d=np.maximum(0,np.abs(U)-.62)/.38;dep=d**1.35*np.interp(t[j],[0,.42,.7,1],[1.5,1.95,1.7,1.4]);x=np.sign(U)*np.minimum(np.abs(U)/.72,1)**.9*hw;fo=(.09*np.sin(U*15+1)+.06*np.sin(U*8+t[j]*2))*np.interp(t[j],[0,.4,1],[.2,.5,1.6]);valley=.18*np.exp(-(U/.22)**2)*np.interp(t[j],[0,.2,.5,1],[0,.9,1,.5]);q=-dep+fo-valley;A.append(np.stack([x,y[j]+ny[j]*q,z[j]+nz[j]*q],1))
    A=np.array(A);V=A.reshape(-1,3);F=grid(A);f=np.linspace(np.radians(97),np.radians(263),25);B=[]
    for zz,r in((2.05,1.70),(1.2,1.84),(.45,2.0),(.05,2.08)):B.append(np.stack([r*np.sin(f),-.35-r*.86*np.cos(f),np.full(25,zz)],1))
    B=np.array(B);return np.r_[V,B.reshape(-1,3)],F+[tuple(len(V)+i for i in q) for q in grid(B)],bw(len(V)+B.shape[0]*25,root=np.ones(len(V)+B.shape[0]*25)),0
# ---------- позы
def aim(a,b):
    a=np.array(a,float);b=np.array(b,float);a/=np.linalg.norm(a);b/=np.linalg.norm(b);return np.array(Vector(a).rotation_difference(Vector(b)).to_matrix())
POSE.update({
 'tray': dict(L=(-.45,-2.75,-2.35),R=(-.45,-2.75,-2.35),mv={},turn=3,nod=2),                       # несёт поднос
 'jug':  dict(L=(.35,-.5,-4.2),R=(.55,-1.15,.95),mv={},turn=6),                                     # кувшин на плече
 'mesh': dict(L=(-1.7,-1.75,-.55),R=(.05,-1.45,.05),mv={},turn=6,bend=24,nod=4),                       # мешок за спиной
 'koro': dict(L=(2.1,-.75,1.25),R=(2.1,-.75,1.25),mv={},turn=3,nod=2),                              # коромысло на плечах
 'udar': dict(L=(-.35,-2.6,-2.6),R=(.25,-2.35,-.75),mv=dict(R=(.35,.95,2.15)),turn=4,bend=16,nod=9), # кузнец бьёт молотом
 'moty': dict(L=(-.55,-2.75,-2.1),R=(-.95,-2.15,-.9),mv=dict(L=(0,-.15,.85),R=(0,.1,1.05)),turn=5,bend=26,nod=8),
 'sit':  dict(L=(.55,-2.35,-3.35),R=(-.35,-2.7,-2.15),mv=dict(R=(.1,.2,.45)),turn=14,nod=4,seat='cross',pole=(1.,.5,-.6)),
 'weave':dict(L=(-.25,-3.1,-.75),R=(-.25,-3.0,-1.35),mv=dict(L=(.1,-.1,.35),R=(-.1,.1,-.55)),turn=5,nod=9,seat='cross',pole=(1.,.4,-.8)),   # ткёт: руки у основы, одна бьёт гребнем
 'edge': dict(L=(.0,-2.75,-3.05),R=(-.1,-2.85,-3.0),mv={},turn=-10,nod=3,seat='edge',pole=(1.,.6,-.6)),
})
def pose(t,name):
    q=POSE.get(name,{});st=q.get('seat')
    if not st:return roli.pose(t,name)
    b=np.sin(2*np.pi*t);rot={'root':Rax(X,2),'spine':Rax(X,3),'chest':Rax(X,2-1.2*b),'neck':Rax(X,-3),'head':Rax(X,q.get('nod',0))@Rax(Z,q['turn']+4*np.sin(2*np.pi*t+1))}
    for L,s in(('L',1),('R',-1)):
        d=T0('shin'+L);g=T0('foot'+L);a,c=((.72*s,-.68,-.10),(-.95*s,-.22,-.16)) if st=='cross' else ((.10*s,-1,-.02),(.02*s,.06,-1));A=aim(d,a);rot['thigh'+L]=A;rot['shin'+L]=A.T@aim(g,c)
        if st=='cross':rot['foot'+L]=Rax(X,30)
    M=S.fk(rot)
    for L,s in(('L',1),('R',-1)):base=M[ix['clav'+L]];s0=base[:3,:3]@T0('uarm'+L)+base[:3,3];arm(rot,L,s0+np.array(q[L])*[s,1,1]+np.array(q['mv'].get(L,(0,0,0)))*[s,1,1]*b,np.array(q['pole'])*[s,1,1],base)
    M=S.fk(rot);M[:,2,3]+=(-6.98 if st=='cross' else ground(M));M[ix['gun']]=np.eye(4);return M
# ---------- вещи
def at(M,V,b):return (M[ix[b]][:3,:3]@np.asarray(V,float).T).T+M[ix[b]][:3,3]+[0,0,8.15]
def lathe_(pts,x,y,z,m,n=20,name='tok'):
    V=[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z+h) for r,h in pts for i in range(n)];return bare(name,V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pts)-1) for i in range(n)],[m])
med=lambda:pm('med','#a8602c',.38,1,6,.15,.2,.03)
def tray_(M):
    a,b=hand(M,'L'),hand(M,'R');x,y,z=(a+b)/2;y-=1.35;z+=.25;o=[lathe_([(0,0),(1.75,0),(1.95,.16),(1.98,.18),(1.9,.12),(1.7,.05),(0,.05)],x,y,z,med(),28)]
    o.append(lathe_([(0,0),(.42,0),(.62,.35),(.55,.75),(.25,.95),(.28,1.05),(.12,1.12),(.12,1.25),(0,1.3)],x-.45,y+.35,z+.06,pm('chay','#8a9aa0',.3,1,6,.1,.1)));cp=pm('stakan','#c9b48a',.3,0,6,.1,.1)
    for i,(dx,dy) in enumerate(((.55,.55),(.95,-.1),(.35,-.7),(-.5,-.85))):o.append(lathe_([(0,0),(.17,0),(.13,.2),(.2,.42),(.17,.42),(0,.3)],x+dx,y+dy,z+.06,cp,12))
    return o
def jug_(M):   # медный сехенг на плече
    c=at(M,[(-2.25,-.25,6.35)],'chest')[0];pts=[(0,-.1),(.55,-.1),(.95,.35),(1.1,1.0),(.9,1.6),(.42,2.05),(.34,2.5),(.5,2.85),(.42,2.85),(.28,2.4),(0,2.3)];o=lathe_(pts,0,0,0,med(),24);o.rotation_euler=(math.radians(-6),math.radians(-20),0);o.location=c;h=tube([(.95,0,1.2),(1.35,0,1.8),(1.05,0,2.5),(.45,0,2.65)],.10,med());h.parent=o;return [o]
def sack_(M):   # мешок зерна на спине наискось, горловина через правое плечо, в руках
    m=pm('meshok','#9a8458',.95,0,9,.3,.7,.1,.2);h=hand(M,'R');g=at(M,[(.9,2.9,2.0),(.55,2.75,3.6),(.0,2.35,5.2),(-.75,1.25,6.45),(-1.35,-.35,6.35)],'chest');g=np.r_[g,[h+[0,-.05,.25]],[h+[.1,-.45,-.35]]];T=np.linspace(0,1,len(g));t=np.linspace(0,1,22);from scipy.interpolate import PchipInterpolator as Pc;c=np.stack([Pc(T,g[:,k])(t) for k in range(3)],1);R=np.interp(t,[0,.04,.15,.33,.5,.62,.75,.86,.9,1],[.2,1.35,1.95,2.0,1.6,.95,.55,.34,.30,.55]);d=np.gradient(c,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];V=[];n=22
    for k in range(len(t)):
        a=np.cross(d[k],[0,1,.2]);a/=np.linalg.norm(a);b=np.cross(d[k],a)
        for i in range(n):f=2*np.pi*i/n;w=1+.05*np.sin(f*5+k*.6)+.04*np.sin(f*3-k*.9);V.append(c[k]+R[k]*w*(a*np.cos(f)*1.08+b*np.sin(f)*.80))
    F=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(t)-1) for i in range(n)]+[tuple(range(n))[::-1]];return [bare('meshok',V,F,[m])]
def yoke_(M):
    w=wood_();a=at(M,[(-6.2,-.35,6.35),(-3.4,.1,6.95),(0,.35,7.0),(3.4,.1,6.95),(6.2,-.35,6.35)],'chest');o=[tube([tuple(p) for p in a],.17,w)];bk=pm('vedro','#6e4a2a',.8,0,5,.3,.4);ob_=pm('obruch','#3a3632',.5,1,6,.2,.2);vd=pm('voda','#2c4a50',.15,0,2,.1,.1)
    for p in(a[0],a[-1]):
        x,y,z=p;zb=z-5.6;o+=[tube([(x,y,z+.05),(x,y,z-2.9)],.05,ob_),tube([(x-.88,y,zb+1.75),(x-.6,y,zb+2.5),(x,y,z-2.9),(x+.6,y,zb+2.5),(x+.88,y,zb+1.75)],.05,ob_),lathe_([(0,0),(.72,0),(.95,1.8),(.87,1.8),(.8,1.5),(0,1.5)],x,y,zb,bk),lathe_([(0,1.52),(.8,1.52)],x,y,zb,vd)]
        for h,r in((.35,.79),(1.35,.92)):o.append(tube([(x+r*math.cos(t),y+r*math.sin(t),zb+h) for t in np.linspace(0,2*np.pi,17)[:-1]],.055,ob_,True))
    return o
def hammer_(M):   # молот в правой руке: рукоять вдоль предплечья вперёд
    h=hand(M,'R');e=(M[ix['farmR']]@np.r_[T0('farmR')*0+T0('farmR'),1])[:3]+[0,0,8.15];d=h-e;d/=np.linalg.norm(d);up=np.array([0,-.35,1.]);k=up-d*(up@d);k/=np.linalg.norm(k);k=k*.92+d*.40;k/=np.linalg.norm(k);a=h-k*.7;b=h+k*2.5;o=[tube([tuple(a),tuple(b)],.13,wood_())];s=np.cross(k,d);v=np.cross(s,k);v/=np.linalg.norm(v);hd=roll(*b,1.55,.40,pm('zhel','#4a4643',.45,1,6,.2,.2),pm('zhel','#4a4643',.45,1,6,.2,.2),tuple(v));return o+[hd]
def hoe_(M):
    a,b=hand(M,'R'),hand(M,'L');d=b-a;d/=np.linalg.norm(d);p=a-d*1.6;q=b+d*4.6;o=[tube([tuple(p),tuple(q)],.14,wood_())];s=np.array([1.,0,0]);n=np.cross(s,d);n/=np.linalg.norm(n);n=n if n[2]<0 else -n;g=pm('zhel','#4a4643',.45,1,6,.2,.2);V=[];
    for k,(l,w) in enumerate(((-.1,.20),(.5,.42),(1.35,.62))):
        for sx in(-1,1):
            for e in(-.05,.05):V.append(q+n*l+s*sx*w+d*(e-.10*k*k*.5))
    F=[(0,2,3,1),(8,9,11,10)]+[t for i in(0,4) for t in((i,i+4,i+6,i+2),(i+1,i+3,i+7,i+5),(i,i+1,i+5,i+4),(i+2,i+6,i+7,i+3))];return o+[bare('tyapka',[tuple(v) for v in V],F,[g])]
def tea_(M):   # армуд в правой руке
    x,y,z=hand(M,'R');return [lathe_([(0,0),(.17,0),(.13,.2),(.21,.45),(.18,.45),(0,.32)],x,y-.25,z+.05,pm('stakan','#c98a3a',.25,0,6,.1,.1),12)]
# ---------- фигуры
def cloth_mat(c,acc):return pm('zc'+c,c,.88,0,8,.22,.35,.05,.5)
def piece(M,q,m,name,tall=1.):
    V,F,W=q[:3];o=bare(name,skin(M,W,V)*[1,1,tall],F,[m]);return o
def band(M,V,W,idx,m,w=.24,up=1,tall=1.):   # ровная кайма: полоса вдоль ряда вершин края
    P=skin(M,W[idx],V[idx]);Q=skin(M,W[idx-up],V[idx-up]);d=Q-P;d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;t=np.gradient(P,axis=0);n=np.cross(t,d);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;c=P.mean(0);s=np.sign(((P-c)*n).sum(1).mean()) or 1;n=n*s;A=np.stack([P-d*.03-n*.03,P-d*.03+n*.05,P+d*w+n*.05]);return bare('kant',(A.reshape(-1,3)*[1,1,tall]).tolist(),grid(A),[m])
def lico():   # рисунок мужчины, на лице закрашена борода и усы, губы мягкие
    if hasattr(lico,'a'):return lico.a
    a=MAN['ta'].copy();h,w=a.shape[:2];hd=part==pn.index('head');T=I_[hd[I_[:,0]]];sk=np.array([.80,.58,.44])
    for t in T:
        q=np.stack([MAN['U'][t][:,0]*w,(1-MAN['U'][t][:,1])*h],1);x0,y0=np.maximum(q.min(0).astype(int)-2,0);x1,y1=q.max(0).astype(int)+3;X_,Y_=np.meshgrid(np.arange(x0,min(x1,w)),np.arange(y0,min(y1,h)));d=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
        if abs(d)<1e-9:continue
        u=((q[1,1]-q[2,1])*(X_-q[2,0])+(q[2,0]-q[1,0])*(Y_-q[2,1]))/d;v=((q[2,1]-q[0,1])*(X_-q[2,0])+(q[0,0]-q[2,0])*(Y_-q[2,1]))/d;k=1-u-v;e=-.35;ok=(u>e)&(v>e)&(k>e);p=u[...,None]*P_[t[0]]+v[...,None]*P_[t[1]]+k[...,None]*P_[t[2]];z=p[...,2];x=abs(p[...,0]);y=p[...,1]
        c=a[y0:y0+X_.shape[0],x0:x0+X_.shape[1]];low=ok&(z<7.78);l=c.mean(2,keepdims=True);n=sk*(.90+.16*np.clip(l,0,.6));lip=np.exp(-(x/.24)**2-((z-7.42)/.065)**2)*(y<-1.2);n=n*(1-lip[...,None])+np.array([.66,.30,.26])*lip[...,None];c[low]=n[low];up=ok&~low;c[up]=(c[up]*[1.10,1.09,1.08]).clip(0,1)
    lico.a=a;return a
def zh_mat():   # лицо, кисти, обувь
    if 'zhkozha' in D.materials:return D.materials['zhkozha']
    return tmat('zhkozha',SR(lico()),'man')
def woman(M,face=2,sid=0,dress='#6e2f2a',coat_='#2f4a52',shawl='#c7b189',edge='#8c3a2a',kind='plat',young=0,big=1.):
    keep=['head','bootL','bootR']+(['handL','handR','undL','undR'] if kind=='plat' else []);mm=dict(MAN);P=MAN['P'].copy();hd=part==pn.index('head');z=P[:,2]
    if young:k=ss(6.7,7.3,z[hd])[:,None]*.10;P[hd]+=(P[hd]-[0,-.35,7.2])*k
    j=np.exp(-(((z[hd]-7.35)/.35)**2))*(P[hd,1]<-.4);P[hd,1]+=j*.12;P[hd,0]*=1-j*.10   # подбородок мягче
    if kind=='plat':
        pass
    I=I_[np.isin(part[I_[:,0]],[pn.index(k) for k in keep])];s,h=SKIN[face];base=coat(coat_,edge,s,h,1);o=mesh_obj('zh',skin(M,MAN['W'],P),I,MAN['U'],[base],np.zeros(len(I),int));o.data.materials[0]=zh_mat();O=[o];sh=pm('zs'+shawl,shawl,.6,0,7,.16,.25,.04,.55);eg=pm('ze'+edge,edge,.8,0,9,.2,.3,.04,.4)
    if kind=='chadra':
        q=chadra();O.append(piece(M,q,sh,'chadra'));n=44;return O
    q=lif();O.append(mesh_obj('lif',skin(M,q[2],q[0]),np.array(q[1]),q[4],[base],np.zeros(len(q[1]),int)));dr=cloth_mat(dress,edge)
    q=lap_zh() if sid else yubka();O.append(piece(M,q,dr,'yubka'));N=len(q[0]);w_=61 if sid else 60;O.append(band(M,q[0],q[2],np.arange(N-w_,N),eg,.42,w_))
    q=baska();O.append(piece(M,q,pm('zb'+coat_,coat_,.88,0,8,.22,.35,.05,.5),'baska'));N=len(q[0]);O.append(band(M,q[0],q[2],np.arange(N-48,N),pm('zg','#a8803a',.6,.3,9,.2,.3),.22,48))
    q=poyas();O.append(piece(M,q,pm('serebro','#8f8a80',.35,.9,14,.3,.4,.05),'poyas'))
    q=kelagayi(big);O.append(piece(M,q,sh,'plat'));N=len(q[0]);O.append(band(M,q[0],q[2],np.arange(N-44,N),eg,.34,44));q=konec();O.append(piece(M,q,sh,'konec'));q=araxcin();O.append(piece(M,q,pm('ar#8c2f2a','#8c2f2a',.7,.1,30,.4,.4,.04),'araxcin'));return O
def sitter(M,kind,**k):
    c=k['coatc'];sv=MAN['I'];MAN['I']=sv[~((part[sv[:,0]]==0)&(P_[sv][:,:,2]<1.6).all(1))];O=[man(M,**k)];MAN['I']=sv;o=O[0];q={'cross':lap_cross,'edge':lap_edge}[kind]();m=cloth_mat(c,k.get('acc','#8a6a3a'));O.append(piece(M,q,m,'lap'));return O
KTO={   # имя: (поза, рост, вещи, как одеть)
 'plat_podnos':('tray',.93,[tray_],lambda M:woman(M,2)),
 'plat_kuvshin':('jug',.92,[jug_],lambda M:woman(M,4,dress='#3f5a4a',coat_='#7a4a24',shawl='#a34a34',edge='#d0b070')),
 'chadra':('belt',.92,[],lambda M:woman(M,2,kind='chadra',shawl='#2c3547')),
 'devochka':('belt',.66,[],lambda M:woman(M,4,dress='#8a5a24',coat_='#6e2f3a',shawl='#b9a36e',edge='#3f5a5e',young=1,big=1.06)),
 'tkachiha':('weave',.93,[],lambda M:woman(M,4,sid=1,dress='#7a3f2a',coat_='#3a4a5e',shawl='#cfc0a0',edge='#7a2c22')),
 'chay':('sit',.98,[tea_],lambda M:sitter(M,'cross',face=1,coatc='#4a4034',acc='#8a6a3a',hatc='#2a2019',hatk=.9,arms=0,gaz=0,hair=2,sash='#7d2a2a',legs=0)),
 'kray':('edge',.98,[],lambda M:sitter(M,'edge',face=4,coatc='#50564a',acc='#8a7a55',hatc='#4a3826',hatk=.8,arms=0,gaz=0,hair=4,sash='#5b4a30')),
 'motyga':('moty',.98,[hoe_],lambda M:[man(M,3,coatc='#7a6a52',acc='#8a7a55',hatc='#5b5247',hatk=.7,arms=0,gaz=0,hair=2,sash='#5b4a30',skirt=.62,legs=4)]),
 'meshok':('mesh',1.0,[sack_],lambda M:[man(M,0,coatc='#5b4a38',acc='#8a7a55',hatc='#3a2c20',hatk=.7,arms=0,gaz=0,hair=1,sash='#7a3a2a',skirt=.66,legs=4)]),
 'voda':('koro',.98,[yoke_],lambda M:[man(M,4,coatc='#4c5a5c',acc='#8a7a55',hatc='#6a5a46',hatk=.7,arms=0,gaz=0,hair=3,sash='#5b4a30',skirt=.66)]),
 'kuznec':('udar',1.03,[hammer_],lambda M:[man(M,5,coatc='#3c342e',acc='#6b4a2a',hatc='#241c16',hatk=.62,arms=0,gaz=0,hair=0,sash='#5b3a24',skirt=.7)]),
}
def figure(n,t=0):p,h,th,f=KTO[n];M=pose(t,p);return f(lift(M))+[o for g in th for o in g(M)],h
if __name__=='__main__':
    W,H,SM=map(int,sys.argv[1:4]);N=sys.argv[4].split(',') if len(sys.argv)>4 else list(KTO);reset();st=12.5;row=6 if len(N)>6 else len(N)
    for i,n in enumerate(N):
        O,h=figure(n,.25 if n!='kuznec' else .30);r=i//row;group(O,(i%row-(row-1)/2)*st+r*6.6-3.3,-r*19,.42 if i%2 else .12,0,h)
        if n=='kray':b=pm('skamya','#6e5236',.8,0,4,.3,.4);x=(i%row-(row-1)/2)*st+r*6.6-3.3;bpy.ops.mesh.primitive_cube_add(size=1,location=(x+.7,-r*19+1.3,4.0),rotation=(0,0,.42));q=bpy.context.object;q.scale=(8,3.4,7.9);q.data.materials.append(b)
    g=pm('ground','#7d6743',1,0,.12,.18,.7,.6);bpy.ops.mesh.primitive_plane_add(size=1600);link(bpy.context.object,g);sun((.80,.62,-.60),6.2,(1,.70,.42));area((40,-170,80),(0,0,10),150000,80,(.55,.68,1));sky((.17,.16,.17),1)
    w=row*st+9;d=w*1.9;shoot(HERE+'zhen.png',W,H,SM,(0,-d-8,20+d*.30),(0,-9 if len(N)>row else 0,7.5),36*1.9*.92,.35)
