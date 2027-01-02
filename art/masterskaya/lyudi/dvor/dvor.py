# the people of the court, close enough to be looked at: full MakeHuman bodies, heads with real hair, clothes laid by a cloth simulation
import sys,os,json,math
HERE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'');sys.path[:0]=[HERE]
import bpy,numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
import person as PS
src=open(HERE+'p2.py').read().replace("bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; global rng","sc=bpy.context.scene; global rng")
src=src.replace("Sheen_Weight=.12","Sheen_Weight=0.").replace("sub=3); me=fine(body)","sub=2); me=fine(body)")
src=src.split("if __name__=='__main__'")[0]
P2={'__name__':'p2x'};exec(compile(src,'p2','exec'),P2)
P2['clothes']=lambda *a:None
_h=P2['hairs']
def _hairs(name,roots,dirs,length,npts,radius,material,**k):return _h(name,roots,dirs,length,max(5,npts-3),radius*HAIRK,material,**k)
HAIRK=1.7;P2['hairs']=_hairs
B,person_,D_=PS.B,PS.person,PS.D;D=bpy.data
CACHE=HERE+'cache/';os.makedirs(CACHE,exist_ok=True)
SK=json.load(open(D_+'rigs/default.mhskel'));BW=json.load(open(D_+'rigs/default_weights.mhw'))['weights']
BONES=[];_p={b:v['parent'] for b,v in SK['bones'].items()}
while len(BONES)<len(_p):
    for b in _p:
        if b not in BONES and (_p[b] is None or _p[b] in BONES):BONES.append(b)
IX={b:i for i,b in enumerate(BONES)}
def Rax(ax,d):return np.array(Matrix.Rotation(math.radians(d),3,Vector(ax)))
X,Y,Z=[np.array(v,float) for v in((1,0,0),(0,1,0),(0,0,1))]
def arc(a,b):return np.array(Vector(a).rotation_difference(Vector(b)).to_matrix())
unit=lambda v:np.asarray(v,float)/np.linalg.norm(v)
class Body:
    def __init__(s,P):
        V,UV,F,FU,G=person_(P);V[:,1]+=8.08-B(PS.eyes(V)[0])[:,2].mean();s.V=B(V);s.UV,s.F,s.FU,s.G=UV,F,FU,G
        s.J={k:s.V[v].mean(0) for k,v in SK['joints'].items()};s.h=np.array([s.J[SK['bones'][b]['head']] for b in BONES]);s.t=np.array([s.J[SK['bones'][b]['tail']] for b in BONES])
        W=np.zeros((len(s.V),len(BONES)),np.float32)
        for b,l in BW.items():
            for i,w in l:W[int(i),IX[b]]+=w
        s.W=W/np.maximum(W.sum(1,keepdims=True),1e-9);s.bf=[i for i,g in enumerate(G) if g=='body']
        s.hand={}
        for L,q in(('L',1),('R',-1)):
            w=s.H('wrist.'+L);k2,k3,k5=s.H('finger2-1.'+L),s.H('finger3-1.'+L),s.H('finger5-1.'+L);d=unit(k3-w);n=unit(np.cross(k2-k5,d));n=n if n@np.array([-q*.75,.25,-.35])>0 else -n;s.hand[L]=(d,n,unit(np.cross(d,n)))
    def H(s,b):return s.h[IX[b]]
    def fk(s,rot,root=(0,0,0)):
        M=[]
        for i,b in enumerate(BONES):
            R=rot.get(b,np.eye(3));T=np.eye(4);T[:3,:3]=R;T[:3,3]=s.h[i]-R@s.h[i];p=_p[b]
            if p is None:T[:3,3]+=root;M.append(T)
            else:M.append(M[IX[p]]@T)
        return np.array(M)
    def pt(s,M,b,p=None):p=s.H(b) if p is None else p;return M[IX[b]][:3,:3]@p+M[IX[b]][:3,3]
    def skin(s,M,P,W):return np.einsum('vb,bij,vj->vi',W,M[:,:3],np.c_[P,np.ones(len(P))])
    def reach(s,rot,root,L,target,pole,fdir,palm):
        """the wrist to the target, the elbow toward the pole, fingers along fdir, palm toward palm"""
        M=s.fk(rot,root);b=M[IX[_p['upperarm01.'+L]]];a,e,w=[s.H(n+'.'+L) for n in('upperarm01','lowerarm01','wrist')];sh=b[:3,:3]@a+b[:3,3];l1,l2=np.linalg.norm(e-a),np.linalg.norm(w-e)
        t=np.array(target,float)-sh;d=min(np.linalg.norm(t),l1+l2-.03);u=unit(t);A=math.acos(np.clip((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1));pl=np.array(pole,float);pl=unit(pl-u*(pl@u));el=sh+(u*math.cos(A)+pl*math.sin(A))*l1;wr=sh+u*d
        B0=b[:3,:3];R1=arc(B0@(e-a),el-sh)@B0;R2=arc(R1@(w-e),wr-el)@R1;f0,n0,c0=s.hand[L];f=unit(fdir);n=np.array(palm,float);n=unit(n-f*(n@f));R3=np.stack([f,n,np.cross(f,n)],1)@np.stack([f0,n0,np.cross(f0,n0)],1).T
        # half of the turn of the hand is made by the forearm
        rot['upperarm01.'+L]=B0.T@R1;rot['lowerarm01.'+L]=R1.T@R2;q=Matrix((R2.T@R3).tolist()).to_quaternion();ax=unit(w-e);tw=2*math.atan2(np.dot([q.x,q.y,q.z],ax),q.w);tw=(tw+math.pi)%(2*math.pi)-math.pi;Rt=np.array(Matrix.Rotation(tw*.7,3,Vector(ax)))
        rot['lowerarm02.'+L]=Rt;rot['wrist.'+L]=Rt.T@R2.T@R3;return wr
    def fingers(s,rot,L,c,spread=0.,thumb=(8,14,18)):
        """c: bend of every finger, 0 straight, 1 a fist"""
        d,n,_=s.hand[L];ac=unit(np.cross(d,n))   # turning about it takes the fingers toward the palm
        if (Rax(ac,30)@d)@n<0:ac=-ac
        for k,f in enumerate((2,3,4,5)):
            ck=c[k] if hasattr(c,'__len__') else c
            for j,a in((1,66),(2,78),(3,50)):rot[f'finger{f}-{j}.{L}']=Rax(ac,a*ck)@(Rax(n,spread*(k-1.5)*(1 if L=='L' else -1)) if j==1 else np.eye(3))
        td=unit(s.t[IX['finger1-3.'+L]]-s.H('finger1-1.'+L));ta=unit(np.cross(td,n*.7+d*.2-(s.H('finger2-1.'+L)-s.H('finger5-1.'+L))*.6))
        for j in(1,2,3):rot[f'finger1-{j}.{L}']=Rax(ta,thumb[j-1])
POZY={}   # позы со стороны: имя -> f(at, rest, cp); музыканты в lyudi_mugam.py
LEGS={'heels':dict(t=(.17,-.94,-.29),s=(-.05,1,-.02),f=(-.05,.75,-.66),z=-7.42),'stand':dict(t=(.05,-.03,-1),s=(.03,.05,-1),f=(.25,-1,-.12),z=.02),'cross':dict(t=(.80,-.60,-.02),s=(-.97,-.20,-.09),f=(-.75,-.6,.1),z=-8.02)}
def pose(b,legs='heels',hands='knees',t=1.,lean=5,nod=6,turn=0,tilt=0,seat=0.,bow=0):
    """t: 0 standing, 1 seated"""
    q=LEGS[legs];rot={'root':Rax(Y,tilt*t),'spine05':Rax(X,(bow-4)*t),'spine04':Rax(X,lean*.4*t),'spine03':Rax(X,lean*.4*t),'spine02':Rax(X,lean*.5*t),'spine01':Rax(X,lean*.4*t)@Rax(Z,turn*.2*t),'neck01':Rax(X,nod*.2*t)@Rax(Z,turn*.2*t),'neck02':Rax(X,nod*.2*t)@Rax(Z,turn*.2*t),'head':Rax(X,nod*.6*t)@Rax(Z,turn*.4*t)}
    for L,s in(('L',1),('R',-1)):
        dt=unit(np.array(q['t'])*[s,1,1]);ds=unit(np.array(q['s'])*[s,1,1]+(np.array([0,.32,.10]) if legs=='cross' and s<0 else 0));hg=unit(np.cross(dt,ds));A=[b.H(n+'.'+L) for n in('upperleg01','lowerleg01','foot')];fr=lambda d,h:np.stack([d,h,np.cross(d,h)],1)
        r0=fr(unit(A[1]-A[0]-X*np.dot(A[1]-A[0],X)),np.array(X,float));R1=fr(dt,hg)@r0.T;r1=fr(unit(A[2]-A[1]-X*np.dot(A[2]-A[1],X)),np.array(X,float));R2=fr(ds,hg)@r1.T;f0=unit(b.t[IX['foot.'+L]]-A[2]);R3=arc(R2@f0,unit(np.array(q['f'])*[s,1,1]))@R2
        Id=Matrix.Identity(3).to_quaternion();sl=lambda R:np.array(Id.slerp(Matrix(R.tolist()).to_quaternion(),t).to_matrix());rot['upperleg01.'+L]=sl(R1);rot['lowerleg01.'+L]=sl(R1.T@R2);rot['foot.'+L]=sl(R2.T@R3)
    root=np.array([0,0,(q['z']+seat)*t]);M=b.fk(rot,root);kn={L:b.pt(M,'lowerleg01.'+L) for L in 'LR'};hp={L:b.pt(M,'upperleg01.'+L) for L in 'LR'};ch=M[IX['spine02']];cp=lambda x,y,z:ch[:3,:3]@np.array([x,y,z])+ch[:3,3]
    if t<.999:  # on the way down the hands come from the sides
        M1,r1,_=pose(b,legs,hands,1.,lean,nod,turn,tilt,seat,bow);H0=b.fk({});out=dict(rot)
        for n in('upperarm01','lowerarm01','lowerarm02','wrist'):
            for L in 'LR':
                a=Matrix(np.eye(3).tolist()).to_quaternion();c=Matrix(r1[n+'.'+L].tolist()).to_quaternion();out[n+'.'+L]=np.array(a.slerp(c,t).to_matrix())
        return b.fk(out,root),out,root
    def rest(L,s,u=.66,inw=.35,c=.16,lift=1.0,out=0.):
        p=hp[L]*(1-u)+kn[L]*u+np.array([s*(.05+out),.0,lift]);d=unit(kn[L]-hp[L])*np.array([1,1,.3])+np.array([-s*inw,0,-.12]);b.reach(rot,root,L,p-unit(d)*.55,(s*.9,.75,-.15),d,(0,0,-1));b.fingers(rot,L,c,2.5)
    def at(L,s,p,d,n,c,pole=(.8,.7,-.5),**k):b.reach(rot,root,L,p,(s*pole[0],pole[1],pole[2]),d,n);b.fingers(rot,L,c,**k)
    if hands=='knees':rest('L',1);rest('R',-1,.60,.45,.2)
    if hands=='khan':rest('L',1,.72,.15,.22,.9);at('R',-1,cp(-.75,-2.0,3.15),(.95,-.35,.05),(.1,.9,-.35),(.45,.5,.55,.6))
    if hands=='talk':rest('L',1);at('R',-1,cp(-1.45,-2.6,4.0),(.15,-.9,.42),(.45,.1,.9),(.14,.2,.3,.36),thumb=(0,4,6),spread=5)
    if hands=='beads':rest('L',1,.6,.5,.2);at('R',-1,cp(-.55,-2.25,3.0),(.55,-.75,-.05),(.55,.25,-.75),(.55,.62,.7,.78),thumb=(14,20,20))
    if hands=='chest':rest('L',1);at('R',-1,cp(-.95,-1.62,4.75),(.95,-.12,.28),(.05,1,0),(.12,.14,.18,.22),spread=3)
    if hands=='write':at('L',1,cp(.15,-2.75,2.35),(-.75,-.7,-.12),(0,0,-1),.12);at('R',-1,cp(-.75,-2.75,2.6),(.55,-.85,-.28),(.45,.1,-.85),(.42,.5,.62,.7),thumb=(16,22,12))
    if hands=='beard':rest('L',1,.62,.4);at('R',-1,cp(-.42,-2.05,5.0),(.45,.25,.85),(.35,.9,-.1),(.5,.55,.62,.7),pole=(.5,.2,-.9))
    if hands=='bow':
        for L,s in(('L',1),('R',-1)):at(L,s,cp(s*.62,-1.75,2.55+(.16 if s<0 else 0)),(-s*.95,-.25,.05),(0,1,-.1),.22)
    if hands=='guard':at('L',1,cp(1.9,-.75,.35),(-.1,-.35,-1),(-.9,.1,0),.3,pole=(.9,.8,0));at('R',-1,cp(-1.95,-1.7,2.6),(.35,-.6,.5),(.9,.2,-.2),.62,pole=(.9,.8,-.3))
    if hands=='lap':
        for L,s in(('L',1),('R',-1)):at(L,s,cp(s*.55,-2.35,2.0+(.12 if s<0 else 0)),(-s*.92,-.35,-.1),(0,.35,-.9),.3)
    if hands in POZY:POZY[hands](at,rest,cp)
    return b.fk(rot,root),rot,root
