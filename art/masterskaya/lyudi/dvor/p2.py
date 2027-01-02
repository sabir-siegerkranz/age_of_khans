# second generation: applied subdivision, painted wrinkles, gaze, real brows, several hats
import person
from person import *
import bmesh
def turban_pts(): pass
def fine(o):
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; return me
def build2(C):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; global rng
    V,UV,F,FU,G=person(C['P']); V[:,1]+=8.08-B(eyes(V)[0])[:,2].mean(); BV=B(V)
    for s in(1,-1):
        x=BV[:,0]*s; w=sm(1.2,2.1,x); a=math.radians(50)*w; dx=x-1.45; dz=BV[:,2]-5.7; nx=1.45+dx*np.cos(a)+dz*np.sin(a); nz_=5.7-dx*np.sin(a)+dz*np.cos(a); m=x>1.2; BV[m,0]=nx[m]*s; BV[m,2]=nz_[m]
    ib=[i for i,g in enumerate(G) if g=='body']; bf=[F[i] for i in ib]; hf_=[k for k in ib if min(BV[i,2] for i in F[k])>5.2]
    body,u=mesh('body',BV,[F[i] for i in hf_],UV,[FU[i] for i in hf_],sub=3); me=fine(body); n=len(me.vertices); p=np.zeros(n*3); me.vertices.foreach_get('co',p); p=p.reshape(-1,3); nr=np.zeros(n*3); me.vertices.foreach_get('normal',nr); nr=nr.reshape(-1,3)
    ev,euv,ef,efu=eyes(V); EV=B(ev); ez=EV[:,2].mean(); L_=EV[:,0]>0; ec={1:(EV[L_].min(0)+EV[L_].max(0))/2,-1:(EV[~L_].min(0)+EV[~L_].max(0))/2}; ex=ec[1][0]
    md=p[(abs(p[:,0])<.03)&(p[:,2]>6.5)&(p[:,2]<ez+.3)&(p[:,1]<-.6)]; nt_=md[md[:,1].argmin()]; nz=nt_[2]
    # mouth seam: deepest concavity under the nose on the midline
    zz=np.linspace(nz-.12,nz-.62,120); prof=np.array([md[np.abs(md[:,2]-z)<.012][:,1].min() if (np.abs(md[:,2]-z)<.012).any() else np.nan for z in zz]); ok=~np.isnan(prof); zz,prof=zz[ok],prof[ok]; from_=np.polyval(np.polyfit(zz,prof,2),zz); i=np.argmax((prof-from_)*((zz<nz-.2)&(zz>nz-.45))); mz=zz[i]
    lowz=md[md[:,1]<md[:,1].min()+.42][:,2].min(); g_=C.get('rot',0.); chin=nz-.70-g_; print('eye',round(ez,2),'nose',nt_.round(2),'mouth',round(mz,2),'chin',round(chin,2))
    # ---- wrinkles as true relief
    age=C.get('age',.5); X=abs(p[:,0]); Z=p[:,2]; fr=(p[:,1]<-.7); d=np.zeros(n)
    def line(pts,w,dep):
        pts=np.array(pts); best=np.full(n,9.)
        for a,b in zip(pts[:-1],pts[1:]):
            ab=b-a; t=np.clip(((X-a[0])*ab[0]+(Z-a[1])*ab[1])/(ab@ab),0,1); q=np.hypot(X-a[0]-t*ab[0],Z-a[1]-t*ab[1]); best=np.minimum(best,q)
        return -dep*.8*np.exp(-(best/(w*1.9))**2)
    d+=line([(.14,nz+.03),(.24,nz-.05),(.31,nz-.2),(.335,mz-.02)],.022,.026*age)
    for k,(a,b) in enumerate([(.06,.13),(0.,.15),(-.06,.12),(-.12,.1)]): d+=line([(ex+.2,ez+a*.6),(ex+.2+b,ez+a*1.5)],.013,.0055*age)
    d+=line([(ex-.15,ez-.12),(ex,ez-.17),(ex+.14,ez-.13)],.016,.016*age); d+=line([(ex-.13,ez-.19),(ex+.02,ez-.25)],.016,.011*age)
    for k in range(3): d+=line([(0,ez+.42+k*.1),(.25,ez+.45+k*.1),(.5,ez+.40+k*.1)],.016,.013*age)
    d+=line([(.05,ez+.12),(.065,ez+.27)],.014,.016*age*C.get('frown',1))
    from mathutils import noise as Nz
    nn=np.array([Nz.noise(Vector(q*9))*.6+Nz.noise(Vector(q*21))*.4 for q in p[fr]]); lump=np.zeros(n); lump[fr]=nn
    E_=np.zeros(len(me.edges)*2,int); me.edges.foreach_get('vertices',E_); E_=E_.reshape(-1,2); dg_=np.bincount(E_.ravel(),minlength=n)[:,None]
    def blur(a,k):
        for _ in range(k):
            t=np.zeros_like(a); np.add.at(t,E_[:,0],a[E_[:,1]]); np.add.at(t,E_[:,1],a[E_[:,0]]); a=a*.4+.6*t/np.maximum(dg_,1)
        return a
    d=blur(np.where(fr,d,0)[:,None],7)[:,0]*1.25
    ps=blur(p,18); keep=np.clip(np.exp(-((X-ex)/.24)**2-((Z-ez)/.12)**2)*1.2+np.exp(-(X/.3)**4-((Z-mz)/(.1+g_*.6))**2)+np.exp(-(X/.2)**4-((Z-nz)/.13)**2)*.8+(X>.68)*1.,0,1)[:,None]; p=p+(ps-p)*(1-keep)*.6; p2=p+nr*d[:,None]; me.vertices.foreach_set('co',p2.reshape(-1)); me.update()
    # ---- skin tone
    base,red,dark=[np.array(lin(C[k])) for k in('skin','skinred','skindark')]; g=lambda c,r: np.exp(-(((p-np.array(c))/r)**2).sum(1)); gg=lambda x,z,rx,rz: np.exp(-((X-x)/rx)**2-((Z-z)/rz)**2)*fr
    rd=.5*gg(.4,nz+.05,.27,.22)+.5*gg(0,nz,.12,.12)+.25*gg(.75,nz+.2,.12,.3); dk=.5*gg(ex,ez-.01,.21,.085)+.3*gg(ex+.02,ez-.17,.16,.05)+.35*sm(nz-.08,nz-.3,Z)*fr*C.get('stubble',1)+.3*gg(0,ez+.03,.06,.1)+np.clip(-d*13,0,.25)
    bw=C['brow']; bx=np.clip((X-.1)/.5,0,1); bz=ez+bw[0]+bw[1]*np.sin(np.clip(bx*1.15,0,1)*2.3)-bw[2]*(1-bx); dk+=.33*np.exp(-((Z-bz)/.035)**2)*(X>.09)*(X<.62)*fr
    lip=np.clip(1.15*np.exp(-(X/.25)**4-((Z-(mz-.005))/(.075+g_*.5))**4),0,1)*fr
    zone=np.clip(sm(ez+.05,ez+.4,Z),0,1)[:,None]*np.array([.03,.03,-.02])+np.clip(sm(nz-.1,nz-.45,Z),0,1)[:,None]*np.array([-.05,-.01,.02]); c=np.clip(base*(1+lump[:,None]*.05)+zone*base.mean()*2.2*fr[:,None],0,1); c=c+(red-c)*np.clip(rd,0,1)[:,None]; c=c+(dark-c)*np.clip(dk,0,1)[:,None]; c=c+(np.array(lin(C['lip']))-c)*(lip*.8)[:,None]
    col=me.color_attributes.new('tone','FLOAT_COLOR','POINT'); col.data.foreach_set('color',np.concatenate([np.clip(c,0,1),np.ones((n,1))],1).reshape(-1).astype(np.float32))
    sk=bpy.data.materials.new('skin'); sk.use_nodes=True; nt=sk.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; Lk=nt.links.new
    b.inputs['Subsurface Weight'].default_value=.4; b.inputs['Subsurface Radius'].default_value=(.11,.042,.022); b.inputs['Specular IOR Level'].default_value=.45
    a=N('ShaderNodeVertexColor'); a.layer_name='tone'; tc=N('ShaderNodeTexCoord'); f=N('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=26; f.inputs['Detail'].default_value=6; Lk(tc.outputs['Object'],f.inputs['Vector'])
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='SOFT_LIGHT'; mx.inputs[0].default_value=.24; Lk(a.outputs[0],mx.inputs[6]); Lk(f.outputs[0],mx.inputs[7]); Lk(mx.outputs[2],b.inputs['Base Color'])
    vo=N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=260; Lk(tc.outputs['Object'],vo.inputs['Vector']); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.28; bp.inputs['Distance'].default_value=.0022; Lk(vo.outputs[0],bp.inputs['Height']); b2=N('ShaderNodeBump'); b2.inputs['Strength'].default_value=.05; b2.inputs['Distance'].default_value=.006; Lk(f.outputs[0],b2.inputs['Height']); Lk(bp.outputs[0],b2.inputs['Normal']); Lk(b2.outputs[0],b.inputs['Normal'])
    mr=N('ShaderNodeMapRange'); mr.inputs[3].default_value=.44; mr.inputs[4].default_value=.54; Lk(f.outputs[0],mr.inputs[0]); Lk(mr.outputs[0],b.inputs['Roughness']); me.materials.append(sk)
    # ---- eyes looking where he looks
    look=np.array(C.get('look',(3.0,-13.5,ez+.1)))
    for s in(1,-1):
        k=L_ if s==1 else ~L_; dv=look-ec[s]; yaw=math.atan2(dv[0],-dv[1])*C.get('gaze',.85); pit=math.atan2(dv[2]-0,math.hypot(dv[0],dv[1])); q=EV[k]-ec[s]; cy,sy=math.cos(yaw),math.sin(yaw); q=np.stack([q[:,0]*cy-q[:,1]*sy,q[:,0]*sy+q[:,1]*cy,q[:,2]],1); EV[k]=q*1.0+ec[s]
    eo,_=mesh('eyes',EV,ef,euv,efu,sub=1); em=mat('eye',(1,1,1),.05); et=em.node_tree; im=et.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(D+'eyes/materials/brown_eye.png'); hs=et.nodes.new('ShaderNodeHueSaturation'); e_=C.get('eye',(.52,.75,.55)); hs.inputs['Hue'].default_value,hs.inputs['Saturation'].default_value,hs.inputs['Value'].default_value=e_
    et.links.new(im.outputs[0],hs.inputs['Color']); et.links.new(hs.outputs[0],et.nodes['Principled BSDF'].inputs['Base Color']); et.links.new(im.outputs[1],et.nodes['Principled BSDF'].inputs['Alpha']); et.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.8; et.nodes['Principled BSDF'].inputs['Coat Roughness'].default_value=.02; eo.data.materials.append(em)
    li=[i for i,g_ in enumerate(G) if 'eyelashes' in g_]; lm_=mat('lash',(.012,.008,.006),.6); lo,_=mesh('lash',BV,[F[i] for i in li]); lo.data.materials.append(lm_); lt=lm_.node_tree; al=lt.nodes.new('ShaderNodeValue'); al.outputs[0].default_value=.38; lt.links.new(al.outputs[0],lt.nodes['Principled BSDF'].inputs['Alpha'])
    bvh=BVHTree.FromPolygons([tuple(q) for q in p2],[q.vertices[:] for q in me.polygons])
    def front(x,z):
        h=bvh.ray_cast(Vector((x,-6,z)),Vector((0,1,0))); return (np.array(h[0]),np.array(h[1])) if h[0] else None
    H=C['hair']; hm=hairmat('beard',lin(H['c']),.45,H.get('var',.45),H.get('grey',0)); fp=[q.vertices[:] for q in me.polygons]; mxw=.27; dens=H.get('dens',1.)
    if H.get('beard',1):
        def beard(q,_):
            x=abs(q[:,0]); z=q[:,2]; y=q[:,1]; ln=np.interp(x,[0,mxw,.42,.6,.74],[mz-.12-g_*.5,mz-.0-g_*.2,mz+.13,ez-.38,ez+.0]); w=sm(ln+.12,ln-.24,z)**1.3*(y<-.33)*sm(chin-.32,chin-.1,z+(-.9-y)*-.12); return w*(1-np.exp(-((x/.25)**4+((z-mz)/(.08+g_*.5))**4)))*(x<.8)*(z<ez+.12)
        N0=int(C.get('nbeard',36000)*dens); pt,no=sample(p2,fp,beard,N0); x=pt[:,0]; ch=np.exp(-((x/.36)**2))*sm(mz+.1,chin,pt[:,2]); ed=np.interp(abs(x),[0,mxw,.42,.6,.74],[mz-.12-g_*.5,mz-g_*.2,mz+.13,ez-.38,ez])-pt[:,2]; Ln=(H['side']+(H['len']-H['side'])*ch)*rng.uniform(.4,1.1,len(x))*np.clip(.35+ed/.3,.35,1); dr=no*.35+np.array([0,-.08,-1.]); dr[:,0]+=-x*.3*ch
        cl=np.stack([np.round(x*14),np.round(pt[:,2]*9)],1); h=np.sin(cl@np.array([12.9,78.2]))*43758.5; h-=np.floor(h); dr[:,0]+=(h-.5)*.45; hairs('beard',pt-no*.004,dr,Ln,10,.003,hm,curl=H.get('curl',.02)*np.ones(len(x)),grav=.12,jit=.12,freq=1.4,tip=.12)
    if H.get('mo',0) and C.get('chisto'): import chisto; chisto.usy(globals(),H,p2,fp,nz,mz,hm,rng)
    elif H.get('mo',0):
        def st(q,_):
            x=abs(q[:,0]); z=q[:,2]; return sm(nz-.1,nz-.16,z)*(z>mz+.055+g_*.5-.1*sm(.2,.36,x))*(x<.3)*(x>.01)*(q[:,1]<-1.)
        pt,no=sample(p2,fp,st,int(2600*min(1,dens+.2))); s=np.sign(pt[:,0]); up=H.get('moup',0); dr=no*.32+np.stack([s*(.8+abs(pt[:,0])),0*s-.05,-.5+up*.45-abs(pt[:,0])*.9+0*s],1); hairs('st',pt-no*.004,dr,H['mo']*rng.uniform(.3,1.1,len(s))*(.55+np.minimum(1,abs(pt[:,0])/.16)*.45),10,.0019,hm,curl=.006*np.ones(len(s)),grav=.2-up*.3,jit=.12,freq=1,tip=.1)
    R=[];Dv=[];Ln=[]
    for _ in range(C.get('nbrow',760)):
        t=rng.beta(1.2,1.35); s=rng.choice([-1,1]); xx=.1+t*.5; z=ez+bw[0]+bw[1]*math.sin(min(1,t*1.15)*2.3)-bw[2]*(1-t)+rng.normal(0,.02*(1.2-t*.75)); r=front(s*xx,z)
        if r is None: continue
        R.append(r[0]-r[1]*.003); Dv.append(r[1]*.22+np.array([s*(.45+t*.75),0,.75*(1-t)**1.5-.35*t])); Ln.append(rng.uniform(.06,.11)*(1.1-t*.4))
    hairs('brow',np.array(R),np.array(Dv),np.array(Ln),7,.0021,hairmat('bm',lin(H.get('b',H['c'])),.5,.4,H.get('grey',0)*.6),grav=.05,jit=.13,tip=.1)
    def scalp(q,_): return sm(-.62,-.4,q[:,1])*(q[:,2]>nz)*(q[:,2]<8.75)*(1-np.exp(-(((q[:,1]+.42)/.22)**4+((q[:,2]-(nz+.24))/.4)**4)))
    pt,no=sample(p2,fp,scalp,9000); hairs('scalp',pt,no*.12+np.array([0,.4,-.8]),rng.uniform(.1,.28,len(pt)),7,.003,hm,curl=.008*np.ones(len(pt)),grav=.1,jit=.08,tip=.15)
    hat(C['hat'],ez); clothes(C,BV,bf,sc); return sc,ez
def lathe(name,prof,cy,hz,tilt,rx=.80,ry=.985,n=160,wob=0):
    def hp(a,rr,z): x=(rx+rr)*math.cos(a); y=(ry+rr)*math.sin(a); return np.array([x,cy+y*math.cos(tilt)-z*math.sin(tilt),hz+y*math.sin(tilt)+z*math.cos(tilt)])
    v=[hp(i/n*2*math.pi,r,z) for r,z in prof for i in range(n)]; f=[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(len(prof)-1) for i in range(n)]
    o,_=mesh(name,np.array(v),f); return o,hp
def kaima(c,c2):   # расшитая полоса чалмы: красные цветы и золотая нить по полотну, как на портрете Теймураза II
    if 'kaima' in bpy.data.materials: return bpy.data.materials['kaima']
    m=mat('kaima',c,.8,Sheen_Weight=.4); nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); v=nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=5.5; r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements
    e[0].position=0; e[0].color=(*lin('d8b050'),1); e[1].position=.10; e[1].color=(*lin(c2),1)
    for p_,q_ in ((.36,lin('5a6a3a')),(.43,c),(.68,lin('c09a48')),(.73,c)): x=e.new(p_); x.color=(*q_,1)
    nt.links.new(tc.outputs['Object'],v.inputs['Vector']); nt.links.new(v.outputs['Distance'],r.inputs[0]); nt.links.new(r.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); return m
def hat(h,ez):
    k=h['k']; tilt=math.radians(h.get('tilt',-7)); hz=ez+h.get('z',.36); cy=-.52; c=lin(h['c'])
    if k in('papaq','furhat'):
        H=h.get('h',1); fl=h.get('fl',.08); pr=[(-.03,0),(.03,.03),(.05,H*.35),(.05+fl*.5,H*.7),(.04+fl,H*.95),(-.02+fl,H),(-.4,H+.03),(-.79,H+.03)] if k=='papaq' else [(-.03,0),(.13,.05),(.16,.22),(.1,.42),(.0,.45),(-.02,.5),(-.12,.9),(-.35,1.12),(-.79,1.2)]
        vh=h.get('vh',1)   # валик выше
        if k=='furhat' and vh!=1: pr=[(r+(.03 if .1<z<.4 else 0),z*vh) if i<6 else (r,z+.5*(vh-1)) for i,(r,z) in enumerate(pr)]
        o,hp=lathe('hat',pr,cy,hz,tilt); q_=o.modifiers.new('s','SUBSURF'); q_.levels=q_.render_levels=2; m=mat('hm',[q*.5 for q in c] if k=='papaq' else lin(h['top']),.8,Sheen_Weight=.12); o.data.materials.append(m)
        top=H if k=='papaq' else .43*vh; M=h.get('n',46000); a=rng.uniform(0,2*math.pi,M); z=rng.uniform(0,top,M); P=np.array(pr); q=np.argsort(P[:,1],kind='stable'); rr=np.interp(z,P[q,1],P[q,0]) if k!='papaq' else np.interp(z,P[:6,1],P[:6,0]); R=np.array([hp(a[i],rr[i],z[i]) for i in range(M)]); nn=np.stack([np.cos(a),np.sin(a),0*a+.05],1); tg=np.stack([-np.sin(a),np.cos(a),0*a],1)
        cell=np.stack([np.round(a*11),np.round(z*8)],1); u=np.sin(cell@np.array([91.7,47.3]))*43758.5; u-=np.floor(u)
        if k=='papaq': hairs('wool',R,nn*.7+tg*(np.cos(u*6.28)*.8)[:,None]+np.array([0,0,1.])*(np.sin(u*6.28)*.8)[:,None],rng.uniform(.12,.2,M),10,.0042,hairmat('w',c,.42,.5),curl=.03*np.ones(M),jit=.14,freq=1.8,tip=.6)
        else: hairs('wool',R,nn*.6+tg*.5+np.array([0,0,-.35]),rng.uniform(.14,.26,M)*h.get('mh',1),7,.0036,hairmat('w',c,.5,.5),grav=.1,jit=.2+.25*(h.get('mh',1)-1),tip=.1)
    if k in('turban','kulah'):
        cap=[(-.05,.0),(-.02,.3),(-.05,.6),(-.2,.9),(-.45,1.1),(-.79,1.18)] if k=='turban' else [(-.03,0),(0,.3),(-.06,.8),(-.2,1.3),(-.42,1.62),(-.79,1.72)]
        o,_=lathe('cap',cap,cy,hz,tilt); q_=o.modifiers.new('s','SUBSURF'); q_.levels=q_.render_levels=2; o.data.materials.append(mat('capm',lin(h['top']),.8,Sheen_Weight=.12))
        cl=mat('wrap',c,.75,Sheen_Weight=.4); nt=cl.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=7; nz.inputs['Detail'].default_value=5; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.06; nt.links.new(tc.outputs['Object'],nz.inputs['Vector']); nt.links.new(nz.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
        ct=math.cos(tilt); st=math.sin(tilt); turns=h.get('t',9); n=90
        for j in range(turns): # crossed bands, each a flattened tube with its own slant
            s=(-1)**j; lev=.08+.62*j/turns*h.get('hh',1); sl=s*rng.uniform(.10,.2); ph=rng.uniform(-.3,.3); R0=.06+.13*math.sin(math.pi*(j+1)/(turns+1))*h.get('bulk',1); cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=rng.uniform(.1,.135); cu.bevel_resolution=5; sp=cu.splines.new('POLY'); sp.points.add(n-1); sp.use_cyclic_u=True
            for i in range(n):
                a=i/n*2*math.pi; x=(.80+R0)*math.cos(a); y=(.985+R0)*math.sin(a); z=lev+sl*math.cos(a+math.pi*.0+ph)+.02*math.sin(5*a+j); sp.points[i].co=(x,cy+y*ct-z*st,hz+y*st+z*ct,1); sp.points[i].radius=1+.16*math.sin(3*a+j*1.7)
            ob=bpy.data.objects.new('t',cu); cu.materials.append(kaima(c,h['c2']) if h.get('c2') and j%3!=0 else cl); bpy.context.scene.collection.objects.link(ob)
def clothes(C,BV,bf,sc):
    from collections import Counter
    vn=np.zeros_like(BV)
    for f in bf:
        q=BV[f]; k=np.cross(q[1]-q[0],q[2]-q[0]); vn[f]+=k
    vn/=np.linalg.norm(vn,axis=1)[:,None]+1e-9
    def shell(name,off,top,neck,it=20):
        r=np.hypot(BV[:,0],(BV[:,1]+.35)*.95); ok=(BV[:,2]>1)&(BV[:,2]<top)&~((r<neck)&(BV[:,2]>6.0)); fs=[f for f in bf if all(ok[i] for i in f)]; S=BV+vn*off; nb={}
        for f in fs:
            for i in range(len(f)): nb.setdefault(f[i],set()).update((f[i-1],f[(i+1)%len(f)]))
        ec=Counter(tuple(sorted((f[i-1],f[i]))) for f in fs for i in range(len(f))); bd={v for e,c in ec.items() if c==1 for v in e}
        for _ in range(it):
            S2=S.copy()
            for i,z in nb.items(): q=[t for t in z if t in bd] if i in bd else list(z); S2[i]=S[i]*.4+.6*S[q].mean(0)
            S=S2
        S=S+vn*np.maximum(0,off*.8-((S-BV)*vn).sum(1))[:,None]; o,_=mesh(name,S,fs,sub=2); return o
    def cloth(m,scale,st,dist):
        nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.3); a=nt.nodes.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=scale; a.inputs['Detail'].default_value=2; a.inputs['Distortion'].default_value=.6; w=nt.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=70; b1=nt.nodes.new('ShaderNodeBump'); b1.inputs['Strength'].default_value=st; b1.inputs['Distance'].default_value=dist; b2=nt.nodes.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.2; b2.inputs['Distance'].default_value=.01
        nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],a.inputs['Vector']); nt.links.new(tc.outputs['Object'],w.inputs['Vector']); nt.links.new(a.outputs[0],b1.inputs['Height']); nt.links.new(w.outputs[0],b2.inputs['Height']); nt.links.new(b1.outputs[0],b2.inputs['Normal']); nt.links.new(b2.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal']); return m
    def cut(m,k,w0,z1,sh=0):
        nt=m.node_tree; g=nt.nodes.new('ShaderNodeNewGeometry'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],s.inputs[0])
        def M(op,a,b):
            q=nt.nodes.new('ShaderNodeMath'); q.operation=op
            for i,v in enumerate((a,b)):
                if hasattr(v,'default_value'): nt.links.new(v,q.inputs[i])
                else: q.inputs[i].default_value=v
            return q.outputs[0]
        X=M('ABSOLUTE',M('SUBTRACT',s.outputs[0],sh),0); W=M('ADD',M('MULTIPLY',M('MAXIMUM',M('SUBTRACT',s.outputs[2],z1),0),k),w0); nt.links.new(M('SUBTRACT',1,M('MULTIPLY',M('LESS_THAN',X,W),M('LESS_THAN',s.outputs[1],-.35))),nt.nodes['Principled BSDF'].inputs['Alpha'])
    sh=shell('shirt',.045,6.78,0); sh.data.materials.append(cloth(mat('l',lin(C.get('shirt','d8ccb2')),.85),5,.35,.1))
    ro=shell('robe',.11,6.66,0); rm=cloth(mat('robe',lin(C['robe']),.5,Sheen_Weight=.4),3,.5,.12); nt=rm.node_tree
    if C.get('brocade'):
        ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=bpy.data.images.load(C['brocade']); ti.projection='BOX'; ti.projection_blend=.3; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2.6,2.6,2.1); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],ti.inputs[0]); nt.links.new(ti.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    cut(rm,.30,0,5.35,-.05); ro.data.materials.append(rm); co=shell('coat',.2,6.56,.6,26); cm=cloth(mat('coat',lin(C['coat']),.85,Sheen_Weight=.45),2.2,.9,.2); cut(cm,.09,.50,4.2); co.data.materials.append(cm)
    dg=bpy.context.evaluated_depsgraph_get(); dg.update()
    def tree(o): q=o.evaluated_get(dg).to_mesh(); return BVHTree.FromPolygons([v.co[:] for v in q.vertices],[w.vertices[:] for w in q.polygons])
    tr=tree(ro); tc_=tree(co); gm=mat('gold',lin(C.get('trim','a87a34')),.45,Metallic=.7)
    def tube(P,r):
        cu=bpy.data.curves.new('e','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=3; sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
        for i,pp in enumerate(P): sp.points[i].co=(*pp,1)
        ob=bpy.data.objects.new('e',cu); cu.materials.append(gm); sc.collection.objects.link(ob)
    for s in(1,-1):
        P=[h[0]+h[1]*.01 for h in (tr.ray_cast(Vector((-.05+s*.30*(z-5.35),-7,z)),Vector((0,1,0))) for z in np.linspace(5.35,6.66,60)) if h[0] and h[0].y<0]
        if len(P)>2: tube(P,.017)
    R=[];Dn=[]; fur=C.get('fur')
    if fur:
        for s in(1,-1):
            for _ in range(15000):
                z=rng.uniform(3.4,6.5); x=s*(.5+.09*max(0,z-4.2)+.06+rng.normal(0,.075)); h=tc_.ray_cast(Vector((x,-7,z)),Vector((0,1,0)))
                if h[0] and h[0].y<.1: R.append(h[0]); Dn.append(np.array(h[1])*.7+np.array([s*.3,0,-.5]))
        for _ in range(22000):
            a=rng.uniform(-.8,math.pi+.8)
            for r0 in np.arange(.55,1.5,.04):
                h=tc_.ray_cast(Vector((r0*math.cos(a),-.3+r0*math.sin(a),8)),Vector((0,0,-1)))
                if h[0] and h[0].z>5.9: break
            r=r0+abs(rng.normal(0,.12)); h=tc_.ray_cast(Vector((r*math.cos(a),-.3+r*math.sin(a),8)),Vector((0,0,-1)))
            if h[0]: R.append(h[0]); Dn.append(np.array(h[1])*.8+np.array([math.cos(a)*.35,math.sin(a)*.35,-.1]))
        hairs('fur',np.array(R),np.array(Dn),rng.uniform(.12,.25,len(R)),7,.0034,hairmat('f',lin(fur),.5,.5),grav=.1,jit=.22,tip=.1)
def shoot2(sc,ez,path,w,h,samples,C):
    sc.render.engine='CYCLES'; sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.film_transparent=True; sc.cycles.transparent_max_bounces=16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes['Background']; bg.inputs[0].default_value=(.55,.5,.45,1); bg.inputs[1].default_value=.13
    def area(loc,e,size,c):
        l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; l.color=c; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector((0,-.8,ez-.3))-o.location).to_track_quat('-Z','Y').to_euler()
    area((-5.5,-9,ez+3.4),1450,4.6,(1,.90,.78)); area((6.5,-9,ez+.4),240,8,(.93,.92,.95)); area((4.5,5,ez+3),500,3,(1,.85,.68))
    c=bpy.data.cameras.new('c'); c.lens=100; co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co; co.location=(C.get('camx',3.4),-13.6,ez+.25); t=Vector((.04,-.55,ez-.02+C.get('up',0))); co.rotation_euler=(t-co.location).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=path; bpy.ops.render.render(write_still=True)
