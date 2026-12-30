"""Пола чохи у всадника. Стоячая пола в седле торчит колоколом, поэтому у всадника своя: разрезана спереди и сзади, упала тканью на бёдра, седло и круп.
python poly.py            -> data/poly.npz: какие вершины man (часть coat, ниже пояса) куда легли; координаты покоя для кости root, вес 1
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
def sim():
    reset();sc=bpy.context.scene;R=ride(0);R[ix['gun']]=np.eye(4);pos,F,who=skirt();N=95;KF=(1,14,28,42)
    b=bmesh.new();ly=b.verts.layers.int.new('src');vs=[b.verts.new(p) for p in pos];[v.__setitem__(ly,i+1) for i,v in enumerate(vs)]
    for f in F:
        try:b.faces.new([vs[i] for i in f])
        except ValueError:pass
    bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,0),plane_no=(1,0,0),dist=.02);b.edges.ensure_lookup_table();e=[x for x in b.edges if all(abs(v.co.x)<.03 and v.co.z<CUT for v in x.verts)];print('разрез',len(e),'рёбер');bmesh.ops.split_edges(b,edges=e)
    b.verts.ensure_lookup_table();b.faces.ensure_lookup_table();side=b.verts.layers.int.new('side')
    for v in b.verts:v[side]=int(np.sign(np.mean([f.calc_center_median().x for f in v.link_faces]))) if v.link_faces else 0
    base=np.array([v.co[:] for v in b.verts]);src=np.array([v[ly]-1 for v in b.verts]);sd=np.array([v[side] for v in b.verts]);fc=np.array([[v.index for v in f.verts] for f in b.faces if len(f.verts)==3]);bmesh.ops.triangulate(b,faces=[f for f in b.faces if len(f.verts)>3]);b.verts.index_update();fc=np.array([[v.index for v in f.verts] for f in b.faces]);n0=len(b.verts)
    for v in b.verts:
        if abs(v.co.x)<.03 and v.co.z<CUT:v.co.x+=v[side]*.04
    bmesh.ops.subdivide_edges(b,edges=b.edges[:],cuts=1,use_grid_fill=True);me=D.meshes.new('sk');b.verts.index_update();b.to_mesh(me);P0=np.array([v.co[:] for v in b.verts]);b.free();o=D.objects.new('sk',me);sc.collection.objects.link(o)
    me.vertices.foreach_set('co',(P0*K_).ravel());top=ss(TOP-.5,TOP,P0[:,2]);g=o.vertex_groups.new(name='pin');[g.add([i],float(w),'REPLACE') for i,w in enumerate(top) if w>0]
    def keys(ob_,fr):   # fr: [(кадр, вершины)]
        ob_.shape_key_add(name='B')
        for f_,V in fr:
            k=ob_.shape_key_add(name=str(f_));k.data.foreach_set('co',(V*K_).ravel())
        for j,(f_,V) in enumerate(fr):
            k=ob_.data.shape_keys.key_blocks[str(f_)]
            for i,(g_,_) in enumerate(fr):k.value=1. if i==j else 0.;k.keyframe_insert('value',frame=g_)
    A=[slerp(R,t) for t in (0,.33,.67,1)];rt=ix['root'];keys(o,[(f_,(M[rt][:3,:3]@P0.T).T+M[rt][:3,3]) for f_,M in zip(KF,A)])
    I=MAN['I'];lg=np.isin(MAN['part'][I[:,0]],[nm.index(x) for x in('legL','legR','bootL','bootR')]);u,inv=np.unique(I[lg],return_inverse=True);L=mesh_obj('legs',MAN['P'][u]*K_,inv.reshape(-1,3),None,[],np.zeros(lg.sum(),int));keys(L,[(f_,skin(M,MAN['W'][u],MAN['P'][u])) for f_,M in zip(KF,A)])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=1);hp=bpy.context.object;hp.scale=(1.62*K_,1.25*K_,1.5*K_);hp.location=(0,.05*K_,.4*K_)   # таз: у модели его под кафтаном нет
    hm=HRS['names'];HV=skin(hidle[0],HRS['W'],HRS['P']);Ti=np.linalg.inv(seat([np.eye(4)],hidle[0])[0]);HV=(Ti[:3,:3]@HV.T).T+Ti[:3,3];I=HRS['I'];I=I[np.isin(HRS['part'][I[:,0]],[hm.index(x) for x in('hbody','saddle','scloth')])];u,inv=np.unique(I,return_inverse=True);h=mesh_obj('h',HV[u]*K_,inv.reshape(-1,3),None,[],np.zeros(len(I),int));h.location.z=-1.1;h.keyframe_insert('location',frame=22);h.location.z=0;h.keyframe_insert('location',frame=46)
    for q,t in((L,.006),(hp,.004),(h,.006)):m=q.modifiers.new('c','COLLISION');q.collision.thickness_outer=t;q.collision.cloth_friction=60;q.collision.damping=.5
    m=o.modifiers.new('cl','CLOTH');s=m.settings;s.quality=14;s.mass=.6;s.tension_stiffness=30;s.compression_stiffness=30;s.shear_stiffness=12;s.bending_stiffness=.7;s.air_damping=1.5;s.vertex_group_mass='pin';s.pin_stiffness=1;c=m.collision_settings;c.collision_quality=5;c.distance_min=.006;c.use_self_collision=True;c.self_distance_min=.005;m.point_cache.frame_end=N;sc.frame_end=N
    for f_ in range(1,N+1):sc.frame_set(f_)
    V=np.array([v.co[:] for v in o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices])/K_;V=V[:n0];M=np.linalg.inv(R[rt]);rest=(M[:3,:3]@V.T).T+M[:3,3]
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    e_=np.r_[fc[:,:2],fc[:,1:]];l=connected_components(coo_matrix((np.ones(len(e_)),(e_[:,0],e_[:,1])),(n0,n0)),directed=False)[1];fc=fc[l[fc[:,0]]==np.bincount(l).argmax()];V=np.where((l==np.bincount(l).argmax())[:,None],V,0)
    np.savez(OUT,rest=rest,base=base,src=src,side=sd,F=fc,who=np.array([who[s_][0] if s_>=0 else -1 for s_ in src]),posed=V);print('ГОТОВО пола',V.min(0).round(2),V.max(0).round(2),'вершин',n0,'граней',len(fc))
_p=[None]
def ride_coat(mm):   # man, у которого пола заменена посадочной: новые вершины в конце, часть coat, вес у root
    if _p[0] is None:
        z=np.load(OUT);base,rest,F=z['base'],z['rest'],z['F'];P=mm['P'];I=mm['I'];low=co[I[:,0]]&(P[I][:,:,2]<2.6).all(1);old=I[low];tr=cKDTree(P[co]);ci=np.where(co)[0]
        # uv: у каждого нового угла свой остров — берём его из старой грани того же места
        cen=cKDTree(P[old].mean(1));V=[];U=[];W=[];T=[];mp_={}
        for f in F:
            c=base[f].mean(0);d,q=cen.query(c,k=4);best=None
            for j in np.atleast_1d(q):
                a,b_,e=P[old[j]];M2=np.stack([b_-a,e-a,np.cross(b_-a,e-a)],1)
                try:w=np.linalg.solve(M2,(base[f]-a).T).T
                except np.linalg.LinAlgError:continue
                bad=np.maximum(0,-w[:,:2]).sum()+np.maximum(0,w[:,:2].sum(1)-1).sum()+abs(w[:,2]).sum()
                if best is None or bad<best[0]:best=(bad,j,w)
            bad,j,w=best;ua=mm['U'][old[j]];t=[]
            for k,v in enumerate(f):
                uv=ua[0]+(ua[1]-ua[0])*w[k,0]+(ua[2]-ua[0])*w[k,1];key=(int(v),*np.round(uv,3))
                if key not in mp_:mp_[key]=len(P)+len(V);V.append(rest[v]);U.append(uv);wt=np.zeros(mm['W'].shape[1]);s_=float(ss(TOP-.6,TOP+.3,base[v][2]));wt[ix['root']]=1-s_;o_=ci[tr.query(base[v])[1]];wt+=mm['W'][o_]*s_;W.append(wt);V[-1]=rest[v]*(1-s_)+base[v]*s_
                t.append(mp_[key])
            T.append(t)
        n=len(V);_p[0]=dict(mm,P=np.r_[P,V],U=np.r_[mm['U'],U],W=np.r_[mm['W'],W],part=np.r_[mm['part'],np.full(n,nm.index('coat'),mm['part'].dtype)],I=np.r_[I[~low],T]);print('вершин добавлено',n)
    return _p[0]
if __name__=='__main__':
    if sys.argv[1:2]!=['show']:sim();sys.exit()
    import lib
    W,H,SM=map(int,sys.argv[2:5]);reset();old=lib.MAN;x=-33
    for new in(0,1):
        lib.MAN=ride_coat(old) if new else old
        for yaw in(.0,1.45,2.6):O=rider(0,0,new,dict(grey=(.78,.75,.70)) if new else dict(mul=.62),coatc='#5e1219',acc='#d0a040',hatc='#8f897f');group(O,x,0,yaw);x+=13.2 if yaw else 14
    g=pm('ground','#7d6743',1,0,.12,.18,.7,.6);bpy.ops.mesh.primitive_plane_add(size=1600);link(bpy.context.object,g);sun((.80,.62,-.60),6.2,(1,.70,.42));area((40,-170,80),(0,0,10),150000,80,(.55,.68,1));sky((.17,.16,.17),1);shoot(HERE+'poly.png',W,H,SM,(0,-150,42),(0,0,14),62,.35)
