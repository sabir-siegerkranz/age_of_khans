"""Пола чохи у всадника. Стоячая пола в седле торчит колоколом, поэтому у всадника своя: разрезана спереди и сзади, лежит на бёдрах, кайма ровная.
python poly.py            -> data/poly.npz: сетка левой половины, система кости root
python poly.py show W H s -> poly.png: было и стало рядом, спереди и сбоку"""
from lib import *
import bmesh
K_=.1;OUT=HERE+'data/poly.npz';TOP=1.25;CUT=.75
nm=MAN['names'];co=MAN['part']==nm.index('coat')
def slerp(M,t):   # поза между стойкой и посадкой
    rot={}
    for i,n in enumerate(S.n):
        if n=='gun':continue
        R=M[i][:3,:3] if S.p[i]<0 else M[S.p[i]][:3,:3].T@M[i][:3,:3];q=Matrix(R.tolist()).to_quaternion();rot[n]=np.array(q.__class__((1,0,0,0)).slerp(q,t).to_matrix())
    return S.fk(rot)
def skirt():   # нижняя часть кафтана: сварена по месту, разрезана по x=0, помнит номер вершины man
    I=MAN['I'];T=I[co[I[:,0]]];P=MAN['P'];T=T[(P[T][:,:,2]<2.6).all(1)];key={};pos=[];who=[];F=[]
    for t in T:
        f=[]
        for v in t:
            k=tuple(np.round(P[v],3))
            if k not in key:key[k]=len(pos);pos.append(P[v]);who.append([])
            who[key[k]].append(v);f.append(key[k])
        if len(set(f))==3:F.append(f)
    # отдельные клочки без пояса (швы под кантом) выбросить: упадут
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    F=np.array(F);n=len(pos);e=np.r_[F[:,:2],F[:,1:]];l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),directed=False)[1];F=F[l[F[:,0]]==np.bincount(l).argmax()].tolist()
    return np.array(pos),F,[sorted(set(w)) for w in who]
# Пять линий ткани от пояса до низа, левая половина (x>0), система кости root у всадника. Правая — зеркало.
LIN=[[(.03,-1.95,1.75),(.40,-2.30,.85),(1.10,-2.80,.42),(1.85,-3.28,.00),(2.40,-3.42,-.9),(2.62,-3.32,-2.1),(2.75,-3.20,-3.3)],
 [(1.05,-1.68,1.75),(1.55,-2.02,1.05),(2.30,-2.62,.58),(3.15,-3.25,.02),(3.75,-3.45,-1.0),(3.92,-3.35,-2.2),(3.98,-3.28,-3.42)],
 [(1.72,-.45,1.75),(2.12,-.55,1.05),(2.85,-1.02,.38),(3.80,-1.65,-.35),(4.42,-2.00,-1.3),(4.58,-2.02,-2.4),(4.62,-2.05,-3.5)],
 [(1.18,.80,1.75),(1.70,.90,.85),(2.35,.75,-.15),(3.05,.25,-1.0),(3.62,-.35,-1.8),(3.98,-.75,-2.6),(4.12,-.90,-3.45)],
 [(.03,1.10,1.75),(.45,1.42,.75),(1.20,1.42,-.25),(2.00,1.20,-1.15),(2.62,.75,-1.95),(2.98,.35,-2.7),(3.12,.15,-3.35)]]
NU,NT=21,13
def catm(P,t):   # гладкая линия через точки, t 0..1
    P=np.asarray(P,float);n=len(P)-1;t=np.asarray(t)*n;i=np.clip(t.astype(int),0,n-1);f=(t-i).reshape((-1,)+(1,)*(P.ndim-1));Q=np.concatenate([2*P[:1]-P[1:2],P,2*P[-1:]-P[-2:-1]]);a,b,c,d=(Q[i+k] for k in range(4));return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
def sim():   # ткань по линиям, складки книзу, потом вытолкнуть из ног, седла и коня и чуть разгладить
    from mathutils.bvhtree import BVHTree
    reset();R=ride(0);M=np.linalg.inv(R[ix['root']]);rf=lambda V:(M[:3,:3]@V.T).T+M[:3,3];u=np.linspace(0,1,NU);t=np.linspace(0,1,NT)
    G=np.stack([catm(l,t) for l in LIN]);G=catm(G,u);uu,tt=np.meshgrid(u,t,indexing='ij');G+=((.15*np.sin(uu*23+.6+tt*1.6)+.07*np.sin(uu*41+1-tt))*ss(.25,1,tt))[...,None]*np.stack([np.sin(uu*np.pi),np.cos(uu*np.pi)*-1,0*uu],-1);G0=G.copy()
    I=MAN['I'];T=[]
    lg=np.isin(MAN['part'][I[:,0]],[nm.index(x) for x in('legL','bootL')]);T.append((BVHTree.FromPolygons(rf(skin(R,MAN['W'],MAN['P'])).tolist(),I[lg].tolist()),.17))
    hm=HRS['names'];HV=skin(hidle[0],HRS['W'],HRS['P']);Ti=np.linalg.inv(seat([np.eye(4)],hidle[0])[0]);HV=rf((Ti[:3,:3]@HV.T).T+Ti[:3,3]);I=HRS['I'];T.append((BVHTree.FromPolygons(HV.tolist(),I[np.isin(HRS['part'][I[:,0]],[hm.index(x) for x in('hbody','saddle','scloth')])].tolist()),.14))
    for it in range(14):
        for a in range(NU):
            for b in range(2,NT):
                for tr,g in T:
                    c,n,_,d=tr.find_nearest(Vector(G[a,b]))
                    if c is not None and d<1.3 and (Vector(G[a,b])-c).dot(n)<g:G[a,b]=np.array(c+n*g)
        if it<13:
            D_=G-G0;E_=np.pad(D_,((1,1),(1,1),(0,0)),'edge');A=(E_[:-2,1:-1]+E_[2:,1:-1]+E_[1:-1,:-2]+E_[1:-1,2:])/4;D_[:,2:]=np.maximum(np.abs(D_),0)[:,2:]*np.sign(D_[:,2:])*.35+A[:,2:]*.65;G=G0+D_
    np.savez(OUT,G=G);print('ГОТОВО пола',G.reshape(-1,3).min(0).round(2),G.reshape(-1,3).max(0).round(2),'сдвиг',np.abs(G-G0).max().round(2))
_p=[None]
def uvspot():   # гладкое место сукна (квадрат) и точка каймы на развёртке кафтана
    import lib;g=lambda a:np.asarray(a)[...,0] if np.asarray(a).ndim==3 else np.asarray(a)
    kb,kc,lm=g(lib.kb),g(lib.kc),g(lib.lm);N=len(kb);I=MAN['I'];t=I[co[I[:,0]]];cen=MAN['U'][t].mean(1);px=np.clip(np.stack([(1-cen[:,1])*N,cen[:,0]*N],1).astype(int),0,N-1);w=kb[px[:,0],px[:,1]]*np.minimum(lm[px[:,0],px[:,1]],.45);a=cen[w.argmax()]
    q=[];r=24
    for (y,x),c in zip(px,cen):
        if r<y<N-r and r<x<N-r:
            c_=kc[y-r:y+r,x-r:x+r];q.append((c_.min()-kb[y-r:y+r,x-r:x+r].max()-lm[y-r:y+r,x-r:x+r].std()*3-abs(lm[y-r:y+r,x-r:x+r].mean()-.38),*c))
    q=max(q);print('кайма',w.max().round(2),'сукно',np.round(q[0],2));return np.array(q[1:]),2*r/N*.9,a
def ride_coat(mm):   # man, у которого пола заменена посадочной: новые вершины в конце, часть coat, вес у root
    if _p[0] is None:
        G=np.load(OUT)['G'];P=mm['P'];I=mm['I'];low=co[I[:,0]]&(P[I][:,:,2]<2.05).all(1);tr=cKDTree(P[co]);ci=np.where(co)[0];C,sz,A=uvspot();V=[];U=[];W=[];T=[];tm_=[];n0=len(P);root=np.zeros(mm['W'].shape[1]);root[ix['root']]=1
        dn=np.gradient(G,axis=1);du=np.gradient(G,axis=0);nr=np.cross(dn,du);nr/=np.linalg.norm(nr,axis=2)[...,None]+1e-9
        if (nr[NU//2,NT//2]@[1,0,0])<0:nr=-nr
        for sx in(1,-1):
            f=np.array([sx,1,1]);o=n0+len(V);fl=lambda t:t if sx>0 else t[::-1]
            for a in range(NU):
                for b in range(NT):
                    v=G[a,b]*f;k=max(0,1-b/2);V.append(v);tm_.append(0);U.append(C+(np.array([a/(NU-1),b/(NT-1)])-.5)*sz);W.append(root*(1-k)+(mm['W'][ci[tr.query(v)[1]]]*k if k else 0))
            q=lambda a,b:o+a*NT+b
            for a in range(NU-1):
                for b in range(NT-1):T+=[fl([q(a,b),q(a,b+1),q(a+1,b+1)]),fl([q(a,b),q(a+1,b+1),q(a+1,b)])]
            # кайма: полоса по переднему краю и по низу
            wd=.30;path=[(0,b) for b in range(1,NT)]+[(a,NT-1) for a in range(1,NU)]
            for m,(a,b) in enumerate(path):
                ia=du[a,b]/np.linalg.norm(du[a,b]);ib=-dn[a,b]/np.linalg.norm(dn[a,b]);inn=(ia if m<NT-2 else ib if m>NT-2 else ia+ib);e=(ib*0 if m<NT-2 else 0);g=G[a,b];N_=nr[a,b]
                for x in(g-inn*.03-N_*.05,g-inn*.03+N_*.07,g+inn*wd+N_*.07):V.append(x*f);tm_.append(1);U.append(A);W.append(root)
                if m:h=n0+len(V)-6;T+=[fl(z) for z in([h,h+3,h+4],[h,h+4,h+1],[h+1,h+4,h+5],[h+1,h+5,h+2])]
        T=np.array(T);V=np.array(V);x=np.cross(V[T[0,1]-n0]-V[T[0,0]-n0],V[T[0,2]-n0]-V[T[0,0]-n0])
        if x@nr[0,0]<0:T=T[:,::-1]
        n=len(V);_p[0]=dict(mm,kaima=np.array(tm_,bool),P=np.r_[P,V],U=np.r_[mm['U'],U],W=np.r_[mm['W'],W],part=np.r_[mm['part'],np.full(n,nm.index('coat'),mm['part'].dtype)],I=np.r_[I[~low],T]);print('вершин добавлено',n,'граней',len(T))
    return _p[0]
if __name__=='__main__':
    if sys.argv[1:2]!=['show']:sim();sys.exit()
    import lib
    W,H,SM=map(int,sys.argv[2:5]);reset();old=lib.MAN;x=-33
    for new in(0,1):
        lib.MAN=ride_coat(old) if new else old
        for yaw in(.0,1.45,2.6):O=rider(0,0,new,dict(grey=(.78,.75,.70)) if new else dict(mul=.62),coatc='#5e1219',acc='#d0a040',hatc='#8f897f');group(O,x,0,yaw);x+=13.2 if yaw else 14
    g=pm('ground','#7d6743',1,0,.12,.18,.7,.6);bpy.ops.mesh.primitive_plane_add(size=1600);link(bpy.context.object,g);sun((.80,.62,-.60),6.2,(1,.70,.42));area((40,-170,80),(0,0,10),150000,80,(.55,.68,1));sky((.17,.16,.17),1);shoot(HERE+'poly.png',W,H,SM,(0,-150,42),(0,0,14),62,.35)
