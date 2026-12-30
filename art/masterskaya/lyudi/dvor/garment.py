from dvor import *
from collections import Counter
rs=np.random.default_rng(5)
lin=PS.lin;sm=PS.sm
def mobj(n,V,F,smooth=True):
    me=D.meshes.new(n);me.from_pydata([tuple(map(float,v)) for v in V],[],[list(map(int,f)) for f in F]);me.update()
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=D.objects.new(n,me);bpy.context.scene.collection.objects.link(o);return o
def neigh(F):
    nb={}
    for f in F:
        for i in range(len(f)):nb.setdefault(f[i],set()).update((f[i-1],f[(i+1)%len(f)]))
    ec=Counter(tuple(sorted((f[i-1],f[i]))) for f in F for i in range(len(f)));bd={}
    for e,c in ec.items():
        if c==1:bd.setdefault(e[0],[]).append(e[1]);bd.setdefault(e[1],[]).append(e[0])
    return nb,bd
def vnorm(V,F):
    n=np.zeros_like(V)
    for f in F:q=V[f];n[f]+=np.cross(q[1]-q[0],q[2]-q[0])
    return n/(np.linalg.norm(n,axis=1)[:,None]+1e-9)
def shell(b,off,zlo,cut=.93,neck=.56,ztop=6.62,it=14):
    """a coat grown out of the body: off(v) is the slack; anatomy is smoothed away"""
    V=b.V;bf=[b.F[i] for i in b.bf];W=b.W;arm=np.zeros(len(V));hand=np.zeros(len(V))
    for L in 'LR':
        e,w=b.H('lowerarm01.'+L),b.H('wrist.'+L);t=((V-e)@(w-e))/((w-e)@(w-e));low=W[:,[IX[n+'.'+L] for n in('lowerarm01','lowerarm02')]].sum(1);hd=W[:,[i for n,i in IX.items() if n.endswith('.'+L) and n.startswith(('wrist','finger','metac'))]].sum(1)
        hand=np.maximum(hand,((low+hd>.5)&(t>cut)).astype(float));up=W[:,[IX[n+'.'+L] for n in('upperarm01','upperarm02')]].sum(1);arm=np.maximum(arm,np.clip(up*.35+(low+hd)*(.45+.55*np.clip(t,0,1)),0,1))
    r=np.hypot(V[:,0],V[:,1]+.35);ok=(V[:,2]>zlo)&(hand<.5)&~((r<neck)&(V[:,2]>5.7))&((V[:,2]<ztop))
    fs=[f for f in bf if all(ok[i] for i in f)];vn=vnorm(V,bf);o=off(arm);S=V+vn*o[:,None];nb,bd=neigh(fs)
    idx=sorted(nb)
    for _ in range(it):
        S2=S.copy()
        for i in idx:q=bd[i] if i in bd else list(nb[i]);S2[i]=S[i]*.4+.6*S[q].mean(0)
        S=S2
    S=S+vn*np.maximum(0,o*.85-((S-V)*vn).sum(1))[:,None];m={v:i for i,v in enumerate(idx)};return S[idx],[[m[i] for i in f] for f in fs],W[idx],arm[idx],{m[i] for i in bd}
def subdiv(V,F,A,k=1):
    """Catmull–Clark on the rest mesh, carrying the attributes"""
    o=mobj('t',V,F);n=A.shape[1]
    for j in range(n):a=o.data.attributes.new(f'a{j}','FLOAT','POINT');a.data.foreach_set('value',A[:,j].astype(np.float32))
    s=o.modifiers.new('s','SUBSURF');s.levels=k;dg=bpy.context.evaluated_depsgraph_get();me=o.evaluated_get(dg).data;P=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',P);out=np.zeros((len(me.vertices),n))
    for j in range(n):t=np.zeros(len(me.vertices));me.attributes[f'a{j}'].data.foreach_get('value',t);out[:,j]=t
    F2=[list(p.vertices) for p in me.polygons];P=P.reshape(-1,3).copy();D.objects.remove(o,do_unlink=True);return P,F2,out
def keys(o,seq,fr):
    o.shape_key_add(name='B')
    for i,(P,f) in enumerate(zip(seq,fr)):
        k=o.shape_key_add(name=f'k{i}');k.data.foreach_set('co',P.astype(np.float32).reshape(-1))
        for j,g in((i-1,0.),(i,1.),(i+1,0.)):
            if 0<=j<len(fr):k.value=g;k.keyframe_insert('value',frame=fr[j])
    act=o.data.shape_keys.animation_data.action;fc=[c for l in act.layers for s in l.strips for bag in s.channelbags for c in bag.fcurves]
    for c in fc:
        for p in c.keyframe_points:p.interpolation='LINEAR'
def simulate(b,leg,kw,coat_off,skirt_len,floor,nk=9,settle=45,flare=1.15,seedp=0):
    sc=bpy.context.scene;sc.gravity=(0,0,-48);T=np.linspace(0,1,nk);T=T*T*(3-2*T);fr=[1+int(i*44/(nk-1)) for i in range(nk)];end=fr[-1]+settle
    Ms=[pose(b,leg,t=float(t),**kw)[0] for t in T];zw=b.H('spine04')[2]
    # collider: the body
    bv=sorted({v for i in b.bf for v in b.F[i]});m={v:i for i,v in enumerate(bv)};BF=[[m[i] for i in b.F[j]] for j in b.bf];WB=b.W[bv];VB=b.V[bv]
    arms=[i for n,i in IX.items() if n[:-2] in('upperarm01','upperarm02','lowerarm01','lowerarm02','wrist') or n.startswith(('finger','metac'))];AW=WB[:,arms].sum(1)
    def collider(name,F,extra=0):
        o=mobj(name,VB,F);keys(o,[b.skin(M,VB,WB) for M in Ms],fr);c=o.modifiers.new('c','COLLISION');o.collision.thickness_outer=.05;o.collision.cloth_friction=9;o.collision.damping=.6;return o
    C1=D.collections.new('c1');C2=D.collections.new('c2');[sc.collection.children.link(c) for c in(C1,C2)]
    body=collider('cb',BF);legs=collider('cl',[f for f in BF if AW[f].max()<.4]);fl=mobj('fl',[(-30,-30,floor),(30,-30,floor),(30,30,floor),(-30,30,floor)],[(0,1,2,3)],False);fl.modifiers.new('c','COLLISION');fl.collision.thickness_outer=.03;fl.collision.cloth_friction=20
    C1.objects.link(body);C2.objects.link(legs);C2.objects.link(fl)
    def cloth(o,goal,coll,mass,bend,stiff):
        g=o.vertex_groups.new(name='pin')
        for w in np.unique(np.round(goal,2)):
            if w>0:g.add(np.where(np.round(goal,2)==w)[0].tolist(),float(w),'REPLACE')
        c=o.modifiers.new('cl','CLOTH');s=c.settings;s.vertex_group_mass='pin';s.quality=7;s.mass=mass;s.tension_stiffness=s.compression_stiffness=stiff;s.shear_stiffness=stiff*.35;s.bending_stiffness=bend;s.tension_damping=s.compression_damping=8;s.shear_damping=6;s.bending_damping=.8;s.air_damping=2.5;s.pin_stiffness=1.2
        q=c.collision_settings;q.collision_quality=4;q.distance_min=.03;q.use_self_collision=False;q.collection=coll;c.point_cache.frame_start=1;c.point_cache.frame_end=end
    # the coat above the belt
    S,F,W,arm,bd=shell(b,coat_off,zw-.5);A=np.c_[S,arm,[1. if i in bd else 0. for i in range(len(S))]];P,F2,A2=subdiv(S,F,np.c_[A,W[:, :]],1);WT=A2[:,5:];WT/=WT.sum(1,keepdims=True);A2=A2[:,:5]
    top=mobj('top',P,F2);keys(top,[b.skin(M,P,WT) for M in Ms],fr);R=np.hypot(A2[:,0],A2[:,1]+.35);goal=np.where(P[:,2]<zw+.15,1.,0);goal=np.maximum(goal,np.where((R<.95)&(P[:,2]>5.3),1.,0)*1.);goal=np.maximum(goal,.02*(A2[:,3]<.05));cloth(top,goal,C1,.35,1.1,14)
    # the skirts: gathered at the belt
    ring=[S[(abs(S[:,2]-(zw-.1))<.25)]][0];rx=abs(ring[:,0]).max()*1.0;y0,y1=ring[:,1].min(),ring[:,1].max();cy=(y0+y1)/2;ry=(y1-y0)/2;n1,n2=200,54;r2=np.random.default_rng(seedp);ph=r2.uniform(0,6.28,4);V=[];FF=[]
    for j in range(n2):
        u=j/(n2-1)
        for i in range(n1):
            a=2*math.pi*i/n1;f=.075*math.sin(22*a+ph[0])*(1+1.2*u)+.10*u*math.sin(9*a+ph[1]);e=(1.55*u**.8+.25*u)*flare;V.append(((rx+e+f)*math.sin(a),cy-(ry+e*1.02+f)*math.cos(a),zw+.05-skirt_len*u))
    FF=[(j*n1+i,(j+1)*n1+i,(j+1)*n1+(i+1)%n1,j*n1+(i+1)%n1) for j in range(n2-1) for i in range(n1)];V=np.array(V);sk=mobj('skirt',V,FF);WS=np.zeros((len(V),len(BONES)));WS[:,IX['spine05']]=1
    keys(sk,[b.skin(M,V,WS) for M in Ms],fr);g=np.zeros(len(V));g[:2*n1]=1;cloth(sk,g,C2,.32,.9,12)
    for f in range(1,end+1):sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    def grab(o):me=o.evaluated_get(dg).data;q=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',q);return q.reshape(-1,3).copy()
    out=dict(top=grab(top),topF=F2,topA=A2,skirt=grab(sk),skF=FF,skU=np.array([(i/n1,j/(n2-1)) for j in range(n2) for i in range(n1)]),zw=zw,body=grab(body),bodyF=BF)
    for o in(top,sk,body,legs,fl):D.objects.remove(o,do_unlink=True)
    for c in(C1,C2):D.collections.remove(c)
    sc.frame_set(1);return out,Ms[-1]
if __name__=='__main__':
    import time;bpy.ops.wm.read_factory_settings(use_empty=True);t0=time.time()
    M_=lambda age,wt='averageweight':{'macrodetails/caucasian-male-young':1-age,'macrodetails/caucasian-male-old':age,f'macrodetails/universal-male-young-averagemuscle-{wt}':1-age,f'macrodetails/universal-male-old-averagemuscle-{wt}':age}
    b=Body(M_(.4));print('body',time.time()-t0,'floor',b.V[sorted({v for i in b.bf for v in b.F[i]})][:,2].min(),{n:b.H(n).round(2).tolist() for n in('spine04','upperleg01.L','lowerleg01.L','wrist.L')})
    k=0
    for leg,h in(('heels','knees'),('cross','khan')):
        fz=b.V[sorted({v for i in b.bf for v in b.F[i]})][:,2].min();o,M=simulate(b,leg,dict(hands=h),lambda a:.13+.16*a,5.6,fz);print('sim',time.time()-t0)
        for n,F,c in(('body','bodyF',(.6,.4,.3,1)),('top','topF',(.1,.2,.5,1)),('skirt','skF',(.5,.1,.1,1))):
            q=mobj(n,o[n],o[F]);m=D.materials.new(n);m.diffuse_color=c;m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=c;q.data.materials.append(m)
            for w in(0,1):
                r=q if w==0 else D.objects.new(n,q.data)
                if w:bpy.context.scene.collection.objects.link(r)
                r.location=(k*24+w*12,0,0);r.rotation_euler=(0,0,.7*w*2)
        k+=1
    sc=bpy.context.scene;mobj('g',[(-90,-90,fz),(90,-90,fz),(90,90,fz),(-90,90,fz)],[(0,1,2,3)])
    l=D.lights.new('s','SUN');l.energy=4;x=D.objects.new('s',l);sc.collection.objects.link(x);x.rotation_euler=(.8,.3,-.5);w=D.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=.6;w.node_tree.nodes['Background'].inputs[0].default_value=(.6,.65,.7,1)
    c=D.cameras.new('c');c.lens=50;x=D.objects.new('c',c);sc.collection.objects.link(x);x.location=(18,-75,8);x.rotation_euler=(Vector((18,0,-2))-x.location).to_track_quat('-Z','Y').to_euler();sc.camera=x
    sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.use_denoising=True;sc.render.resolution_x=1600;sc.render.resolution_y=560;sc.render.filepath=HERE+'g.png';bpy.ops.render.render(write_still=True);print('all',time.time()-t0)
