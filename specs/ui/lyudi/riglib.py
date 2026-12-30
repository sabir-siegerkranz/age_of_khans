import os,sys
_cw=os.getcwd();os.chdir(HERE+'data')
from geo import *
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
import base64
from PIL import Image
sm=lambda a,b,x: np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def Rax(ax,d): return np.array(Matrix.Rotation(np.radians(d),3,Vector(ax)))
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
def arc(a,b):
    a=np.array(a,float);b=np.array(b,float); return np.array(Vector(a).rotation_difference(Vector(b)).to_matrix())
def per(vals): 
    n=len(vals); c=CubicSpline(np.arange(n+1)/n,list(vals)+[vals[0]],bc_type='periodic'); return lambda t: float(c(t%1))
class Sk:
    def __init__(s,b): s.n=[x[0] for x in b]; s.p=[s.n.index(x[1]) if x[1] else -1 for x in b]; s.h=np.array([x[2] for x in b],float)
    def fk(s,rot,root=(0,0,0),extra={}):
        M=[]
        for i,n in enumerate(s.n):
            R=rot.get(n,np.eye(3)); T=np.eye(4); T[:3,:3]=R; T[:3,3]=s.h[i]-R@s.h[i]
            if n in extra: T[:3,3]+=extra[n]
            if s.p[i]<0: T[:3,3]+=root; M.append(T)
            else: M.append(M[s.p[i]]@T)
        return np.array(M)
def skin(M,W,P): return np.einsum('vb,bij,vj->vi',W,M[:,:3],np.c_[P,np.ones(len(P))])
# ================= MAN =================
z=np.load('man_mesh.npz'); mP,mN,mU,mI,mp,mn=z['P'],z['N'],z['U'],z['I'],z['part'],z['names']; mn=list(mn)
B_=[('root','',h('root')*[0,1,1]),('spine','root',(0,.1,1.9)),('chest','spine',(0,.2,3.3)),('neck','chest',h('neck01')),('head','neck',(0,-.35,7.2))]
for L in 'LR': B_+=[('clav'+L,'chest',h('clavicle.'+L)),('uarm'+L,'clav'+L,h('upperarm01.'+L)),('farm'+L,'uarm'+L,h('lowerarm01.'+L)),('hand'+L,'farm'+L,h('wrist.'+L)),('thigh'+L,'root',h('upperleg01.'+L)),('shin'+L,'thigh'+L,h('lowerleg01.'+L)),('foot'+L,'shin'+L,h('foot.'+L))]
B_+=[('gun','',(0,0,0))]
S=Sk(B_); ix={n:i for i,n in enumerate(S.n)}
def grp(b):
    L=b[-1] if b[-2:] in('.L','.R') else ''; b0=b.split('.')[0]
    if b0.startswith(('finger','metac','wrist')): return 'hand'+L
    if b0.startswith('lowerarm'): return 'farm'+L
    if b0.startswith('upperarm'): return 'uarm'+L
    if b0.startswith(('clavicle','shoulder')): return 'clav'+L
    if b0.startswith('upperleg'): return 'thigh'+L
    if b0.startswith('lowerleg'): return 'shin'+L
    if b0.startswith(('foot','toe')): return 'foot'+L
    if b0.startswith('neck'): return 'neck'
    if b0 in('spine01','spine02','breast'): return 'chest'
    if b0 in('spine03','spine04'): return 'spine'
    if b0 in('spine05','root','pelvis'): return 'root'
    return 'head'
bi=np.array(sorted({v for i,g in enumerate(G) if g=='body' for v in F[i]})); Wb=np.zeros((len(BV),len(S.n)))
for b,l in bw.items():
    for i,w in l: Wb[int(i),ix[grp(b)]]+=w
Wb/=Wb.sum(1,keepdims=True)+1e-9; tr=cKDTree(BV[bi]); d,q=tr.query(mP,k=14); w_=1/(d+.06)**2; w_/=w_.sum(1,keepdims=True); mW=(Wb[bi][q]*w_[...,None]).sum(1)
def only(m,names):
    a=np.zeros(len(S.n)); a[[ix[n] for n in names]]=1; mW[m]*=a; s=mW[m].sum(1,keepdims=True); mW[m]=np.where(s>1e-6,mW[m]/np.maximum(s,1e-9),a/a.sum())
pt=lambda *n: np.isin(mp,[mn.index(k) for k in n])
def one(m,**k):
    mW[m]=0
    for n,v in k.items(): mW[np.ix_(np.where(m)[0],[ix[n]])]=v
mW[pt('gazyr','gazcap')]=0; mW[np.ix_(np.where(pt('gazyr','gazcap'))[0],[ix['chest']])]=1.
one(pt('papaq','beard','stache'),head=1.); one(pt('sheath','silver','hilt','belt','sabre','sabmet','sabhilt'),root=.75,spine=.25); g_=pt('silver')&(mP[:,2]>2.6); one(pt('collar'),chest=.85,neck=.15); one(pt('stock','barrel','bands'),gun=1.)
hd=pt('head'); hh=sm(6.55,7.0,mP[:,2]); mW[hd]*=(1-hh[hd])[:,None]; mW[hd,ix['head']]+=hh[hd]
for L in 'LR':
    only(pt('und'+L),['farm'+L,'hand'+L]); only(pt('boot'+L),['shin'+L,'foot'+L]); only(pt('leg'+L),['root','thigh'+L,'shin'+L]); only(pt('hand'+L),['hand'+L,'farm'+L])
# the skirts hang from the belt and are carried by both thighs, softly shared across the middle
sk_=pt('coat')&(mP[:,2]<2.0); p=mP[sk_]; k=.90*sm(1.7,-2.0,p[:,2]); l=sm(-1.6,1.6,p[:,0]); w=np.zeros((len(p),len(S.n))); w[:,ix['thighL']]=k*l; w[:,ix['thighR']]=k*(1-l); w[:,ix['root']]=1-k; b=sm(2.0,1.3,p[:,2])[:,None]; mW[sk_]=mW[sk_]*(1-b)+w*b
co_=pt('coat')&(mP[:,2]>2)&(abs(mP[:,0])<1.2); 
for n in S.n: 
    if n[:4] in('uarm','farm','hand'): mW[co_,ix[n]]*=sm(1.0,1.25,abs(mP[co_,0]))
mW/=mW.sum(1,keepdims=True)
# smooth weights over the coat
V0={}; idx=np.array([V0.setdefault(tuple(np.round(p_,4)),len(V0)) for p_ in mP]); nV=len(V0); from scipy.sparse import coo_matrix,diags
e=np.concatenate([mI[:,[0,1]],mI[:,[1,2]],mI[:,[2,0]]]); a,b=idx[e[:,0]],idx[e[:,1]]; Ad=coo_matrix((np.ones(2*len(a)),(np.r_[a,b],np.r_[b,a])),(nV,nV)).tocsr(); Ad.data[:]=1; dg=np.maximum(np.asarray(Ad.sum(1)).ravel(),1); Wg=np.zeros((nV,len(S.n))); Wg[idx]=mW; W2=Wg.copy()
for _ in range(4): W2=.5*W2+.5*(diags(1/dg)@Ad@W2)
c_=pt('coat','legL','legR'); mW[c_]=W2[idx][c_]
# --- poses
hr=S.h
def arm(rot,L,target,pole,base):
    # two-bone reach, in the space of the chest as already posed
    sh=base[:3,:3]@hr[ix['uarm'+L]]+base[:3,3]; l1=np.linalg.norm(hr[ix['farm'+L]]-hr[ix['uarm'+L]]); l2=np.linalg.norm(hr[ix['hand'+L]]-hr[ix['farm'+L]]); t_=np.array(target)-sh; d=min(np.linalg.norm(t_),l1+l2-.05); u=t_/np.linalg.norm(t_); a=np.arccos(np.clip((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1)); pl=np.array(pole,float); pl-=u*(pl@u); pl/=np.linalg.norm(pl); e=sh+(u*np.cos(a)+pl*np.sin(a))*l1; w=sh+u*d
    B=base[:3,:3]; R1=arc(B@(hr[ix['farm'+L]]-hr[ix['uarm'+L]]),e-sh)@B; R2=arc(R1@(hr[ix['hand'+L]]-hr[ix['farm'+L]]),w-e)@R1; rot['uarm'+L]=B.T@R1; rot['farm'+L]=R1.T@R2; return w
hip=per([27,24,17,8,-2,-10,-13,-4,12,24,30,30]); kne=per([6,15,17,12,7,8,20,42,58,48,22,5]); ank=per([0,-6,-2,4,8,9,-8,-16,-8,0,2,1])
ftp=per([-19,-5,0,0,0,3,20,48,40,12,-8,-20])
def gait_man(t,A=1.,run=0):
    rot={}
    for L,ph in(('L',0),('R',.5)):
        rot['thigh'+L]=Rax(X,-hip(t+ph)*A); rot['shin'+L]=Rax(X,kne(t+ph)*A); rot['foot'+L]=Rax(X,(ftp(t+ph)-1+hip(t+ph)-kne(t+ph))*A)
    s=np.cos(2*np.pi*t); rot['root']=Rax(Z,4*s)@Rax(Y,1.5*np.sin(2*np.pi*t)); rot['spine']=Rax(X,3)@Rax(Z,-4*s); rot['chest']=Rax(X,2)@Rax(Z,-5*s); rot['neck']=Rax(Z,3*s); rot['head']=Rax(X,-4)@Rax(Z,2*s); return rot
GD=np.array([-.06,.60,.80]); GD/=np.linalg.norm(GD)
def gunM(at,dr,roll=0):
    # butt at 'at', barrel along dr, the lock turned up
    zz=np.array(dr,float); zz/=np.linalg.norm(zz); y=np.array([0,1,0.]); y=Rax(Z,roll)@y; y-=zz*(y@zz); y/=np.linalg.norm(y); T=np.eye(4); T[:3,:3]=np.stack([np.cross(y,zz),y,zz],1); T[:3,3]=at; return T
def ground(M,P=None):
    f=skin(M,mW,mP); return -8.15-f[pt('bootL','bootR'),2].min()
def march(t,A=1.):
    rot=gait_man(t,A); M=S.fk(rot); cl=M[ix['clavR']]; ch=M[ix['chest']]
    hd=ch[:3,:3]@np.array([-1.62,-2.05,2.75])+ch[:3,3]; hd[2]+=.08*np.sin(4*np.pi*t); w=arm(rot,'R',hd,(-1,.5,-1.2),cl)
    a=16*np.cos(2*np.pi*t); cL=M[ix['clavL']]; s0=cL[:3,:3]@hr[ix['uarmL']]+cL[:3,3]; q=np.radians(a); tg=s0+np.array([.62,-.55+4.4*np.sin(q),-4.45*np.cos(q)+.35*max(0,np.sin(q))]); arm(rot,'L',tg,(.35,1,-.1),cL)
    rot['handR']=Rax(X,-25)@Rax(Y,-20); M=S.fk(rot); dz=ground(M); M[:,2,3]+=dz; ch=M[ix['chest']]; dr=ch[:3,:3]@GD; hp=M[ix['handR']]; g=(hp@np.r_[hr[ix['handR']]+np.array([-.18,-.55,-.45]),1])[:3]; M[ix['gun']]=gunM(g-dr*.55,dr); return M
def stand(t):
    b=np.sin(2*np.pi*t); rot={'spine':Rax(X,1),'chest':Rax(X,-1.2*b),'head':Rax(Z,10*np.sin(2*np.pi*t+1)),'root':Rax(Y,1.2)}
    for L,s in(('L',1),('R',-1)): rot['thigh'+L]=Rax(Y,-3*s*(-1)*-1); rot['shin'+L]=Rax(X,2); rot['foot'+L]=Rax(X,-3)
    M=S.fk(rot); gx=np.array([-2.75,-1.35,-8.1]); arm(rot,'R',(-2.42,-1.0,1.55+.03*b),(-1,.8,-.2),M[ix['clavR']]); s0=M[ix['clavL']][:3,:3]@hr[ix['uarmL']]+M[ix['clavL']][:3,3]; arm(rot,'L',s0+np.array([.42,-.35,-4.6]),(.4,1,0),M[ix['clavL']]); M=S.fk(rot); M[:,2,3]+=ground(M); M[ix['gun']]=gunM(gx,(.02,-.0,1.),0); return M
def ride(t,hand='rein',lead=0,bob=0.):
    k=np.sin(4*np.pi*t); rot={'root':Rax(X,4),'spine':Rax(X,-3+2.*k),'chest':Rax(X,1-1.5*k),'head':Rax(X,-2+1*k)}
    for L,s in(('L',1),('R',-1)): rot['thigh'+L]=Rax(Z,s*22)@Rax(Y,-s*20)@Rax(X,-44); rot['shin'+L]=Rax(X,50)@Rax(Y,s*20); rot['foot'+L]=Rax(X,-8)@Rax(Y,s*4)
    M=S.fk(rot); arm(rot,'L',(.42,-2.35,2.05+.05*k),(1,.7,-.7),M[ix['clavL']])
    if hand=='rein': arm(rot,'R',(-.32,-2.45,1.85+.05*k),(-1,.7,-.7),M[ix['clavR']])
    else: arm(rot,'R',(-2.6,-1.5,2.9+.08*k),(-1,.9,-.4),M[ix['clavR']])
    M=S.fk(rot); ch=M[ix['chest']]; dr=ch[:3,:3]@np.array([.45,.10,.9]); dr/=np.linalg.norm(dr); M[ix['gun']]=gunM(ch[:3,:3]@np.array([-2.1,1.55,.3])+ch[:3,3],dr,0); return M
NF=24
def rep(M,n):
    f=skin(M,mW,mP)
    for L in 'LR':
        b=f[pt('boot'+L)]; o=mP[pt('boot'+L)]; so=o[:,2]<-7.95; heel=so&(o[:,1]>-.2); toe=so&(o[:,1]<-1.5); print(n,L,'heel',b[heel,2].mean().round(2),'toe',b[toe,2].mean().round(2),'min',b[:,2].min().round(2))
mc=[march(i/NF,.82) for i in range(NF)]; mi=[stand(i/NF) for i in range(NF)]
rep(mi[0],'stand'); [rep(mc[i],i) for i in(0,4,8,12)]; f0=[skin(M,mW,mP) for M in mc]; 
# ground speed: mean backward velocity of a planted sole
def stance(fr,sel,g): 
    v=[]
    for i in range(NF):
        a,b=fr[i][sel],fr[(i+1)%NF][sel]; m=(a[:,2]<g+.10)&(b[:,2]<g+.10); 
        if m.any(): v.append(np.median(b[m,1]-a[m,1]))
    return np.median(v)*NF
# ================= HORSE =================
z=np.load('horse_mesh.npz'); hP,hN,hU,hI,hp_,hn=z['P'],z['N'],z['U'],z['I'],z['part'],list(z['names'])
c_=np.load('horse_clips.npz'); hnm=[str(q) for q in c_['names']]; hx={n:i for i,n in enumerate(hnm)}; w_=np.load('horse_w.npz'); hpt=lambda *n: np.isin(hp_,[hn.index(k) for k in n]); hW=np.zeros((len(hP),len(hnm)))
class H: n=hnm
for sel,k in((hpt('hbody','scloth','tack'),1),(hpt('hair'),2),(hpt('hoof'),3)):
    m_=w_['k']==k; d,q=cKDTree(w_['P'][m_]).query(hP[sel],k=6); a=1/(d+.03)**2; a/=a.sum(1,keepdims=True); hW[sel]=(w_['W'][m_][q]*a[...,None]).sum(1)
sp=hx['Spine']; m=hpt('saddle'); hW[m]=0; hW[m,sp]=1
irons=hpt('stir'); hW[irons]=0; hW[irons,sp]=1
m=hpt('rein'); hh_=np.load('rein.npy'); bt=np.load('bitL.npy'); u=np.clip((hP[m,1]-bt[1])/(hh_[1]-bt[1]),0,1); hW[m]=0; hW[m,hx['Head']]=1-u; hW[m,sp]=u
cl=lambda n: list(c_[n])
hw_=cl('Walk'); hs=cl('Idle'); fh=[skin(M,hW,hP) for M in hw_]
def st2(fr):
    s=hpt('hoof'); v=[]
    for i in range(NF): a,b=fr[i][s],fr[(i+1)%NF][s]; m=(a[:,2]<.25)&(b[:,2]<.25); v.append(np.median(b[m,1]-a[m,1]) if m.any() else np.nan)
    return np.nanmedian(v)*NF
HST=abs(st2(fh)); print('horse stride',HST,'lowest',min(f[:,2].min() for f in fh))
# riders sit in the saddle; men are 17.3 units tall, horse 14 at the back
SEAT=np.array([0,-.05,15.75])
def seat(M,Hm):
    T=np.eye(4); T[:3,3]=SEAT-np.array([0,.1,-.15]); return np.array([Hm[sp]@T@m_ for m_ in M])
rw=[seat(ride(i/NF),hw_[i]) for i in range(NF)]; rs=[seat(ride(i/NF*0+.0),hs[i]) for i in range(NF)]
lw=[seat(ride(i/NF,'up'),hw_[i]) for i in range(NF)]; ls=[seat(ride(0,'up'),hs[i]) for i in range(NF)]
ff=seat(ride(0),[np.eye(4)]*len(hnm)); fq=skin(ff,mW,mP); print('rider span',fq.min(0).round(1),fq.max(0).round(1))
for L,s in(('L',1),('R',-1)):
    q=fq[pt('boot'+L)]; sole=q[q[:,2]<q[:,2].min()+.45]; c0=np.array([sole[:,0].mean(),np.percentile(sole[:,1],28),sole[:,2].mean()-.05]); f0_=np.load(f'ft{L}.npy'); print('sole',L,c0.round(2)); k_=irons&(hP[:,0]*s>0); tz=15.6-1.0; u=np.clip((tz-hP[k_,2])/(tz-(f0_[2]+1.55)),0,1); hP[k_]+=u[:,None]*(c0-f0_)
hh2=fq[pt('handL')].mean(0); m=hpt('rein'); hP[m]+=hW[m][:,[sp]]*(hh2-hh_)

os.chdir(_cw)
