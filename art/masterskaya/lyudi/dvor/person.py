from base import *
from mathutils.bvhtree import BVHTree
rng=np.random.default_rng(4)
def mat(name,rgb,rough=.6,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def lin(h): return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
def hairs(name,roots,dirs,length,npts,radius,material,curl=None,grav=.0,jit=.15,freq=3.,tip=.25,follow=None):
    n=len(roots); hc=bpy.data.hair_curves.new(name); hc.add_curves([npts]*n)
    d=dirs+rng.normal(0,jit,(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; L=(length if np.ndim(length) else np.full(n,length))[:,None]
    P=np.zeros((n,npts,3)); P[:,0]=roots; ph=rng.uniform(0,6.28,n); side=np.cross(d,[0,0,1.]); side/=np.linalg.norm(side,axis=1)[:,None]+1e-9; up=np.cross(side,d)
    c=d.copy()
    for i in range(1,npts):
        c=c+np.array([0,0,-grav]); c/=np.linalg.norm(c,axis=1)[:,None]; P[:,i]=P[:,i-1]+c*L/(npts-1)
    if curl is not None:
        for i in range(npts):
            a=ph+freq*6.28*i/(npts-1); r=curl*(min(1,i/(npts*.35)))
            P[:,i]+=side*(np.cos(a)*r)[:,None]+up*(np.sin(a)*r)[:,None]
    if follow is not None: P=follow(P)
    hc.points.foreach_set('position',P.reshape(-1).astype(np.float32))
    rad=radius*(1-(1-tip)*np.linspace(0,1,npts)); at=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT'); at.data.foreach_set('value',np.tile(rad,n).astype(np.float32))
    o=bpy.data.objects.new(name,hc); hc.materials.append(material); bpy.context.scene.collection.objects.link(o); return o
def hairmat(name,rgb,rough=.35,var=.25,grey=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=rough
    h=nt.nodes.new('ShaderNodeHairInfo'); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*[c*(1-var) for c in rgb],1); r.color_ramp.elements[1].color=(*[min(1,c*(1+var)) for c in rgb],1)
    
    if grey:
        e=r.color_ramp.elements.new(1-grey); e.color=(*[min(1,c*(1+var)) for c in rgb],1); e=r.color_ramp.elements.new(min(.999,1-grey+.02)); e.color=(.42,.38,.34,1); r.color_ramp.elements[-1].color=(.5,.46,.42,1)
    nt.links.new(h.outputs['Random'],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color']); return m
def sample(BV,F,cond,n):
    T=[];
    for f in F:
        for a in range(1,len(f)-1): T.append((f[0],f[a],f[a+1]))
    T=np.array(T); a,b,c=BV[T[:,0]],BV[T[:,1]],BV[T[:,2]]; cen=(a+b+c)/3; N=np.cross(b-a,c-a); A=np.linalg.norm(N,axis=1); N/=A[:,None]+1e-12
    vn=np.zeros_like(BV)
    for k in range(3): np.add.at(vn,T[:,k],N*A[:,None])
    vn/=np.linalg.norm(vn,axis=1)[:,None]+1e-12
    ok=(cen[:,2]>6)&(abs(cen[:,0])<1.2); T,A=T[ok],A[ok]; out=[];no=[];tot=0
    while tot<n:
        i=rng.choice(len(T),size=n*3,p=A/A.sum()); r=rng.random((n*3,2)); s=r.sum(1)>1; r[s]=1-r[s]; w=np.stack([1-r.sum(1),r[:,0],r[:,1]],1)
        p=(BV[T[i]]*w[:,:,None]).sum(1); q=(vn[T[i]]*w[:,:,None]).sum(1); d=cond(p,q); k=rng.random(len(p))<d; out.append(p[k]);no.append(q[k]);tot+=k.sum()
        if k.sum()==0: raise SystemExit('no region')
    p=np.concatenate(out)[:n];q=np.concatenate(no)[:n]; return p,q/np.linalg.norm(q,axis=1)[:,None]
sm=lambda a,b,x: np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def build(C):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    V,UV,F,FU,G=person(C['P']); BV=B(V)
    # lower the arms
    for s in(1,-1):
        x=BV[:,0]*s; w=sm(1.35,2.1,x); a=math.radians(42)*w; dx=x-1.55; dz=BV[:,2]-5.75
        nx=1.55+dx*np.cos(a)+dz*np.sin(a); nz=5.75-dx*np.sin(a)+dz*np.cos(a); m=x>1.35; BV[m,0]=nx[m]*s; BV[m,2]=nz[m]
    ib=[i for i,g in enumerate(G) if g=='body']; bf=[F[i] for i in ib]
    body,u=mesh('body',BV,bf,UV,[FU[i] for i in ib],sub=2)
    z0=C.get('z',0)
    # landmarks
    ev,euv,ef,efu=eyes(V); EV=B(ev); ez=EV[:,2].mean(); ex=abs(EV[:,0]).mean()
    mid=BV[u]; mid=mid[(abs(mid[:,0])<.12)&(mid[:,2]>6.6)&(mid[:,2]<ez)]; nt_=mid[mid[:,1].argmin()]; nz=nt_[2]
    lm=BV[u]; 
    print('eye',ez,ex,'nose',nt_)
    # mouth: read from base index groups by nearest seam - approx proportion
    chin=C.get('chin',6.88); mz=nz-(nz-chin)*C.get('mouthk',.47); mz=C.get('mz',mz)
    print('mouth',mz)
    # ---- skin
    sk=bpy.data.materials.new('skin'); sk.use_nodes=True; nt=sk.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; Lk=nt.links.new
    b.inputs['Roughness'].default_value=.47; b.inputs['Subsurface Weight'].default_value=.22; b.inputs['Subsurface Radius'].default_value=(.1,.035,.02); b.inputs['Specular IOR Level'].default_value=.4
    me=body.data; col=me.color_attributes.new('tone','FLOAT_COLOR','POINT'); p=BV[u]; base=np.array(lin(C['skin'])); red=np.array(lin(C['skinred'])); dark=np.array(lin(C['skindark']))
    g=lambda c,r: np.exp(-(((p-np.array(c))/r)**2).sum(1))
    rd=.75*g((.38,-1.35,nz+.02),(.22,.4,.2))+.75*g((-.38,-1.35,nz+.02),(.22,.4,.2))+.7*g((0,nt_[1],nz),(.14,.25,.13))+.5*g((.75,-.5,nz+.2),(.15,.4,.3))+.5*g((-.75,-.5,nz+.2),(.15,.4,.3))+.0*p[:,0]
    dk=.7*g((ex,-1.45,ez-.02),(.2,.4,.12))+.7*g((-ex,-1.45,ez-.02),(.2,.4,.12))+.35*(sm(nz-.05,nz-.3,p[:,2]))*(p[:,1]<-.6)*C.get('stubble',1)
    lip=g((0,-1.5,mz),(.24,.3,.075))
    c=base+(red-base)*np.clip(rd,0,1)[:,None]; c=c+(dark-c)*np.clip(dk,0,1)[:,None]; c=c+(np.array(lin(C['lip']))-c)*np.clip(lip*1.1,0,1)[:,None]
    col.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).reshape(-1).astype(np.float32))
    a=N('ShaderNodeVertexColor'); a.layer_name='tone'; no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=6; no.inputs['Detail'].default_value=8; tc=N('ShaderNodeTexCoord'); Lk(tc.outputs['Object'],no.inputs['Vector'])
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='OVERLAY'; mx.inputs[0].default_value=.35; Lk(a.outputs[0],mx.inputs[6]); Lk(no.outputs[0],mx.inputs[7]); Lk(mx.outputs[2],b.inputs['Base Color'])
    n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=55; n2.inputs['Detail'].default_value=5; Lk(tc.outputs['Object'],n2.inputs['Vector']); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.02; Lk(n2.outputs[0],bp.inputs['Height']); Lk(bp.outputs[0],b.inputs['Normal']); me.materials.append(sk)
    # ---- eyes
    eo,_=mesh('eyes',EV,ef,euv,efu,sub=1); em=mat('eye',(1,1,1),.08); im=em.node_tree.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(D+'eyes/materials/brown_eye.png'); hs=em.node_tree.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Hue'].default_value=.53; hs.inputs['Saturation'].default_value=.6; hs.inputs['Value'].default_value=.8; em.node_tree.links.new(im.outputs[0],hs.inputs['Color']); em.node_tree.links.new(hs.outputs[0],em.node_tree.nodes['Principled BSDF'].inputs['Base Color']); em.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.6
    em.node_tree.links.new(im.outputs[1],em.node_tree.nodes['Principled BSDF'].inputs['Alpha']); eo.data.materials.append(em)
    li=[i for i,g_ in enumerate(G) if 'eyelashes-1' in g_ or 'eyelashes-2' in g_]
    lm_=mat('lash',(.01,.007,.005),.6); lo,_=mesh('lash',BV,[F[i] for i in li],sub=0); lo.data.materials.append(lm_)
    lt=lm_.node_tree; al=lt.nodes.new('ShaderNodeValue'); al.outputs[0].default_value=.45; lt.links.new(al.outputs[0],lt.nodes['Principled BSDF'].inputs['Alpha'])
    # ---- surface queries on the smooth skin
    dg=bpy.context.evaluated_depsgraph_get(); be=body.evaluated_get(dg).to_mesh(); bvh=BVHTree.FromPolygons([v.co[:] for v in be.vertices],[q.vertices[:] for q in be.polygons])
    def front(x,z):
        h=bvh.ray_cast(Vector((x,-6,z)),Vector((0,1,0))); return (np.array(h[0]),np.array(h[1])) if h[0] else None
    # ---- beard
    H=C['hair']; hm=hairmat('beard',lin(H['c']),.42,H.get('var',.45),H.get('grey',0))
    cx,cz=.72,ez-.18; mxw=.27
    def beard(p,q):
        x=abs(p[:,0]); z=p[:,2]; y=p[:,1]
        line=np.interp(x,[0,mxw,.45,.62,.78],[mz-.13,mz+.02,mz+.2,ez-.32,ez+.12])  # upper edge
        w=sm(line+.03,line-.07,z)*(y<-.28)*sm(6.62,6.85,z+(-.9-y)*-.12)
        lips=np.exp(-((x/.25)**4+((z-mz)/.085)**4)); return w*(1-lips)*(x<.85)*(z<ez+.2)
    pts,nor=sample(BV,bf,beard,C.get('nbeard',26000))
    x=pts[:,0]; ch=np.exp(-((x/.38)**2))*sm(mz+.1,chin,pts[:,2]); L=H['side']+(H['len']-H['side'])*ch; L=L*rng.uniform(.55,1.1,len(L))
    dr=nor*.4+np.array([0,-.1,-1.0]); dr[:,0]+=-x*.35*ch
    hairs('beard',pts-nor*.004,dr,L,9,.0042,hm,curl=.018*np.ones(len(L)),grav=.12,jit=.13,freq=1.3)
    def stache(p,q):
        x=abs(p[:,0]); z=p[:,2]; return (z<nz-.13)*(z>mz+.05-.12*sm(.2,.38,x))*(x<.31)*(x>.012)*(p[:,1]<-1.1)*1.
    pts,nor=sample(BV,bf,stache,3600); s=np.sign(pts[:,0]); dr=nor*.42+np.stack([s*(.75+abs(pts[:,0])),0*s-.05,-.5+0*s],1)
    hairs('stache',pts-nor*.004,dr,H['mo']*rng.uniform(.6,1.1,len(s)),8,.0036,hm,curl=.008*np.ones(len(s)),grav=C.get('mograv',.1),jit=.09,freq=1)
    # brows
    R=[];Dv=[]
    for _ in range(C.get('nbrow',950)):
        t=rng.random(); s=rng.choice([-1,1]); xx=.1+t*.47; zz=ez+C['brow'][0]+C['brow'][1]*math.sin(min(1,t*1.25)*2.2)-.05*t+rng.normal(0,.019*(1.15-t*.8)); r=front(s*xx,zz)
        if r is None: continue
        R.append(r[0]-r[1]*.004); Dv.append(r[1]*.35+np.array([s*(.55+t*.6),0,.55-t*.95]))
    hairs('brow',np.array(R),np.array(Dv),rng.uniform(.05,.1,len(R)),6,.0024,hairmat('browm',lin(H.get('b',H['c'])),.45,.3),grav=.08,jit=.12)
    # temples / hair under the hat
    def scalp(p,q):
        x=abs(p[:,0]); return sm(-.75,-.45,p[:,1])*(p[:,2]>nz-.1)*(p[:,2]<8.75)*(1-np.exp(-(((p[:,1]+.42)/.2)**4+((p[:,2]-(nz+.24))/.36)**4)))
    pts,nor=sample(BV,bf,scalp,9000); hairs('scalp',pts,nor*.3+np.array([0,.35,-.8]),rng.uniform(.15,.4,len(pts)),7,.0045,hm,curl=.01*np.ones(len(pts)),grav=.12,jit=.12)
    # ---- hat: karakul
    hz=ez+C['hat']['z']; hh=C['hat']['h']; n=128; ring=[]; tilt=math.radians(C['hat'].get('tilt',-7)); cy=-.52
    prof=[(-.03,.0),(.0,.02),(.02,.35),(.045,.7),(.05,.95),(.0,1.0),(-.12,1.0)]
    def hp(a,rr,t):
        rx=.80+rr+C['hat'].get('w',0)+t*C['hat'].get('fl',.04); ry=.985+rr+t*C['hat'].get('fl',.04); x=rx*math.cos(a); y=ry*math.sin(a); z=t*hh
        y2=y*math.cos(tilt)-z*math.sin(tilt); z2=y*math.sin(tilt)+z*math.cos(tilt); return np.array([x,cy+y2,hz+z2])
    hv=[];hf=[]
    for j,(rr,t) in enumerate(prof):
        for i in range(n): hv.append(hp(i/n*2*math.pi,rr,t))
    for j in range(len(prof)-1):
        for i in range(n): hf.append([j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i])
    hv.append(hp(0,-.8-.04,1.02)*np.array([0,1,1])); k=len(hv)-1; j=len(prof)-1
    for i in range(n): hf.append([j*n+i,j*n+(i+1)%n,k])
    ho,_=mesh('hat',np.array(hv),hf); hc=lin(C['hat']['c']); ho.data.materials.append(mat('hatm',[q*.5 for q in hc],.9))
    m=C['hat'].get('n',30000); a=rng.uniform(0,2*math.pi,m); t=rng.uniform(0,1.0,m); pr=np.array(prof[1:5]); rr=np.interp(t,pr[:,1],pr[:,0]); R=np.array([hp(a[i],rr[i],t[i]) for i in range(m)]); nn=np.stack([np.cos(a),np.sin(a),0*a+.05],1)
    # locks: quantised centres give karakul its rolls
    cell=np.stack([np.round(a*C['hat'].get('lk',9))/C['hat'].get('lk',9),np.round(t*11)/11],1); hsh=np.sin(cell[:,0]*91.7+cell[:,1]*47.3)*43758.5; hsh-=np.floor(hsh)
    tang=np.stack([-np.sin(a),np.cos(a),0*a],1); d=nn*.75+tang*(np.cos(hsh*6.28)*.8)[:,None]+np.array([0,0,1.])*(np.sin(hsh*6.28)*.8)[:,None]
    hairs('wool',R,d,rng.uniform(.13,.21,m),9,.0055,hairmat('wool',hc,.38,.5),curl=.032*np.ones(m),jit=.16,freq=1.6,tip=.7)
    # ---- clothes: shells grown from the body
    vn=np.zeros_like(BV)
    for f in bf:
        q=BV[f]; nn_=np.cross(q[1]-q[0],q[2]-q[0]); 
        for i in f: vn[i]+=nn_
    vn/=np.linalg.norm(vn,axis=1)[:,None]+1e-9
    def shell(name,off,top,rough,neck):
        r=np.hypot(BV[:,0],(BV[:,1]+.35)*.95); ok=(BV[:,2]>1)&(BV[:,2]<top)&~((r<neck)&(BV[:,2]>6.0))
        fs=[f for f in bf if all(ok[i] for i in f)]; S=BV+vn*off
        # soften anatomy: pull towards a smoothed copy
        nb={}
        for f in fs:
            for i in range(len(f)): nb.setdefault(f[i],set()).update((f[i-1],f[(i+1)%len(f)]))
        from collections import Counter
        ec=Counter(tuple(sorted((f[i-1],f[i]))) for f in fs for i in range(len(f))); bd={v for e,c_ in ec.items() if c_==1 for v in e}
        for _ in range(14):
            S2=S.copy()
            for i,z in nb.items():
                zz_=[q for q in z if q in bd] if i in bd else list(z); S2[i]=S[i]*.4+.6*S[zz_].mean(0)
            S=S2
        S=np.where((S-BV)@np.ones(3)[:,None]*0==0,S,S); out=((S-BV)*vn).sum(1); need=np.maximum(0,off*.8-out); S=S+vn*need[:,None]
        o,_=mesh(name,S,fs,sub=2); return o
    def cloth(m,scale=3.,st=.5,dist=.12):
        nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.,1.,.35); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=3; n.inputs['Distortion'].default_value=.8
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=dist; nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs['Vector']); nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); return m
    def cut(m,k,z1,shift=0,p=1.):  # opens the front in a V: transparent where |x-shift| < k*(z-z1)
        nt=m.node_tree; b=nt.nodes['Principled BSDF']; g=nt.nodes.new('ShaderNodeNewGeometry'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],s.inputs[0])
        def M(op,a,bv):
            q=nt.nodes.new('ShaderNodeMath'); q.operation=op
            for i,v in enumerate((a,bv)):
                if hasattr(v,'default_value'): nt.links.new(v,q.inputs[i])
                else: q.inputs[i].default_value=v
            return q.outputs[0]
        X=M('ABSOLUTE',M('SUBTRACT',s.outputs[0],shift),0); Z=M('MULTIPLY',M('MAXIMUM',M('SUBTRACT',s.outputs[2],z1),0),k[0]); W=M('ADD',Z,k[1]); inside=M('MULTIPLY',M('LESS_THAN',X,W),M('LESS_THAN',s.outputs[1],-.35)); nt.links.new(M('SUBTRACT',1,inside),b.inputs['Alpha'])
    sh=shell('shirt',.045,6.75,.8,.0); sh.data.materials.append(cloth(mat('linen',lin('e9dfca'),.85),5,.35))
    ro=shell('robe',.12,6.62,.5,.0); rm=cloth(mat('robe',(.3,.05,.06),.42,Sheen_Weight=.4),2.4,.75,.16); nt=rm.node_tree; ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=bpy.data.images.load(C['brocade']); ti.projection='BOX'; ti.projection_blend=.3; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.9,1.9,1.5); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],ti.inputs[0]); nt.links.new(ti.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    cut(rm,(.34,0),5.15,-.05); ro.data.materials.append(rm)
    co=shell('coat',.27,6.5,.8,.62); cm=cloth(mat('coat',lin(C['coat']),.8,Sheen_Weight=.35),1.8,.85,.25); cut(cm,(.09,.52),4.2,0); co.data.materials.append(cm)
    dg=bpy.context.evaluated_depsgraph_get(); dg.update()
    def edge(obj,fn,zs,rad,material,lift=.02):
        q=obj.evaluated_get(dg).to_mesh(); bv=BVHTree.FromPolygons([v.co[:] for v in q.vertices],[w.vertices[:] for w in q.polygons]); P=[];Nn=[]
        for z in zs:
            h=bv.ray_cast(Vector((fn(z),-7,z)),Vector((0,1,0)))
            if h[0] and h[0].y<.1: P.append(h[0]+h[1]*lift); Nn.append(h[1])
        if rad and len(P)>2:
            cu=bpy.data.curves.new('e','CURVE'); cu.dimensions='3D'; cu.bevel_depth=rad; cu.bevel_resolution=3; sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
            for i,pp in enumerate(P): sp.points[i].co=(*pp,1)
            ob=bpy.data.objects.new('e',cu); cu.materials.append(material); sc.collection.objects.link(ob)
        return np.array(P),np.array(Nn)
    gold=mat('gold',lin('d9a441'),.3,Metallic=.9)
    zz=np.linspace(5.15,6.62,60)
    for s in(1,-1): edge(ro,lambda z:-.05+s*.34*(z-5.15),zz,.028,gold)
    edge(ro,lambda z:-.05,np.linspace(3,5.15,30),.018,gold)
    # fur trim on the open coat
    fm=hairmat('fur',lin(C['fur']),.5,.5); 
    for s in(1,-1):
        P,Nn=edge(co,lambda z:s*(.52+.09*max(0,z-4.2)+.07),np.linspace(3.2,6.75,90),0,None,.0)
        if len(P)<5: print('trim',len(P)); continue
        i=rng.integers(0,len(P)-1,16000); f=rng.random(16000)[:,None]; q=P[i]*(1-f)+P[i+1]*f; o=rng.normal(0,.085,(16000,1)); q=q+np.array([1,0,0])*o; d=Nn[i]*.8+np.array([s*.25,0,-.55])+np.array([1,0,0])*o*5
        hairs('fur',q,d,rng.uniform(.14,.27,16000),6,.0045,fm,grav=.1,jit=.22)
    # collar fur round the neck of the coat
    q=co.evaluated_get(dg).to_mesh(); bv=BVHTree.FromPolygons([v.co[:] for v in q.vertices],[w.vertices[:] for w in q.polygons]); R=[];Dn=[]
    for _ in range(26000):
        a=rng.uniform(-.75,math.pi+.75)
        for r0 in np.arange(.6,1.5,.03):
            h=bv.ray_cast(Vector((r0*math.cos(a),-.3+r0*math.sin(a),8)),Vector((0,0,-1)))
            if h[0] and h[0].z>5.9: break
        r=r0+abs(rng.normal(0,.13)); h=bv.ray_cast(Vector((r*math.cos(a),-.3+r*math.sin(a),8)),Vector((0,0,-1)))
        if h[0]: R.append(h[0]); Dn.append(np.array(h[1])*.9+np.array([math.cos(a)*.3,math.sin(a)*.3,-.1]))
    print('fur2',len(R),P[-1] if len(P) else None)
    if R: hairs('fur2',np.array(R),np.array(Dn),rng.uniform(.15,.28,len(R)),6,.0045,fm,grav=.1,jit=.22)
    return sc,ez
def shoot(sc,ez,path,w=900,h=1125,samples=64,cam=(3.6,-13.5,.35),lens=80,aim=(.05,-.55,-.2)):
    sc.render.engine='CYCLES'; sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.film_transparent=True; sc.cycles.transparent_max_bounces=16
    try: sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes['Background']; bg.inputs[0].default_value=(.42,.5,.7,1); bg.inputs[1].default_value=.28
    def area(loc,e,size,c):
        l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=c; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector((0,-.6,ez-.3))-o.location).to_track_quat('-Z','Y').to_euler()
    area((-6,-8,ez+3.5),1500,2.6,(1,.86,.68)); area((6.5,-7,ez+.5),260,5,(.75,.85,1)); area((4.5,6,ez+3),1300,2.5,(1,.8,.55)); area((-5,5,ez+2),500,2.5,(.7,.8,1))
    c=bpy.data.cameras.new('c'); c.lens=lens; co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co; co.location=(cam[0],cam[1],ez+cam[2]); t=Vector((aim[0],aim[1],ez+aim[2])); co.rotation_euler=(t-co.location).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=path; bpy.ops.render.render(write_still=True)
