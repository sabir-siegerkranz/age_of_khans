from garment import *
def fabric(n,c,trim,weave=60,sheen=.35,rough=.85,cutv=None,pol=None):
    """wool or silk: the front is cut open and edged by the attributes sd (distance to the opening) and tr (edging)"""
    m=D.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];N=t.nodes.new;K=t.links.new;b.inputs['Roughness'].default_value=rough;b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Sheen Roughness'].default_value=.4;b.inputs['Specular IOR Level'].default_value=.25
    tc=N('ShaderNodeTexCoord');ns=N('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=1.3;ns.inputs['Detail'].default_value=6;K(tc.outputs['Object'],ns.inputs['Vector']);mr=N('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7;mr.inputs['To Min'].default_value=.78;mr.inputs['To Max'].default_value=1.18;K(ns.outputs[0],mr.inputs[0]);hs=N('ShaderNodeHueSaturation');hs.inputs['Color'].default_value=(*lin(c),1);K(mr.outputs[0],hs.inputs['Value'])
    at=N('ShaderNodeAttribute');at.attribute_name='tr';mx=N('ShaderNodeMix');mx.data_type='RGBA';gt=N('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=.5;K(at.outputs['Fac'],gt.inputs[0]);K(gt.outputs[0],mx.inputs[0]);K(hs.outputs[0],mx.inputs[6]);pol and polosy(t,hs,mx,pol);mx.inputs[7].default_value=(*lin(trim),1);K(mx.outputs[2],b.inputs['Base Color'])
    w=N('ShaderNodeTexNoise');w.inputs['Scale'].default_value=weave;w.inputs['Detail'].default_value=2;K(tc.outputs['Object'],w.inputs['Vector']);bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.25;bp.inputs['Distance'].default_value=.012;K(w.outputs[0],bp.inputs['Height']);K(bp.outputs[0],b.inputs['Normal'])
    if cutv:
        a2=N('ShaderNodeAttribute');a2.attribute_name='sd';g2=N('ShaderNodeMath');g2.operation='GREATER_THAN';g2.inputs[1].default_value=0;K(a2.outputs['Fac'],g2.inputs[0]);K(g2.outputs[0],b.inputs['Alpha'])
    return m
def polosy(t,hs,mx,c):   # полосатая ткань: атрибут st растёт поперёк полос, на четыре полосы одна узкая
    N=t.nodes.new;K=t.links.new;a=N('ShaderNodeAttribute');a.attribute_name='st';f=N('ShaderNodeMath');f.operation='FRACT';K(a.outputs['Fac'],f.inputs[0]);g=N('ShaderNodeValToRGB');e=g.color_ramp;e.interpolation='CONSTANT'
    for p,v in ((.44,1),(.66,0),(.74,1),(.79,0)):q=e.elements.new(p);q.color=(v,v,v,1)
    e.elements[0].color=(0,0,0,1);e.elements[-1].color=(0,0,0,1);K(f.outputs[0],g.inputs[0]);m=N('ShaderNodeMix');m.data_type='RGBA';K(g.outputs[0],m.inputs[0]);K(hs.outputs[0],m.inputs[6]);m.inputs[7].default_value=(*lin(c),1);K(m.outputs[2],mx.inputs[6])
def attr(o,n,v):a=o.data.attributes.new(n,'FLOAT','POINT');a.data.foreach_set('value',np.asarray(v,np.float32))
def smooth_mod(o,k=1):s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=k;return o
def solid(o,t):s=o.modifiers.new('w','SOLIDIFY');s.thickness=t;s.offset=-1;return o
AGE=lambda eth,a,wt='averageweight':{k:v for k,v in {**{f'macrodetails/{e}-male-young':w*(1-a) for e,w in eth.items()},**{f'macrodetails/{e}-male-old':w*a for e,w in eth.items()},f'macrodetails/universal-male-young-averagemuscle-{wt}':1-a,f'macrodetails/universal-male-old-averagemuscle-{wt}':a}.items() if v}
CA={'caucasian':1.};CZ={'caucasian':.86,'asian':.14}
TAN=dict(skin='c0906e',skinred='a85a44',skindark='6e4732',lip='8f4a41');DARK=dict(skin='a87858',skinred='944c38',skindark='583826',lip='7f4038');FAIR=dict(skin='d2a587',skinred='bb6650',skindark='8a5d47',lip='a05a50')
def boot(V,F,fw):   # мягкий сапог: пальцы сглажены в один нос, сверху толщина кожи
    n=len(V);nb=[set() for _ in range(n)]
    for f in F:
        for a,b_ in zip(f,f[1:]+f[:1]):nb[a].add(b_);nb[b_].add(a)
    V=V.copy();P=V.copy();w=np.clip(fw*1.3,0,1)
    for k in range(60):
        A=np.array([V[list(q)].mean(0) if q else V[i] for i,q in enumerate(nb)]);V=V+(A-V)*(w*(.6 if k%2==0 else -.42 if k<40 else .3))[:,None]
    N=vnorm(V,F);return V+N*(.10+.07*w)[:,None]
def spec(n):
    papaq=lambda c,h=.95,fl=.10:dict(k='papaq',h=h,c=c,fl=fl,n=20000,z=.33);turb=lambda c,top,t=10,**k:dict(k='turban',c=c,top=top,t=t,**k)
    S={
    'khan':dict(P={**AGE(CA,.55,'averageweight'),'nose/nose-hump-incr':.55,'nose/nose-scale-vert-incr':.25,'LR:cheek/cheek-bones-incr':.5,'head/head-oval':.3,'chin/chin-jaw-drop-incr':.2},age=.55,**TAN,hair=dict(c='1a120d',len=.55,side=.12,mo=.34,var=.45,grey=.1,curl=.02),brow=(.15,.05,.02),hat=papaq('1b1613',1.25,.12),coat='6b141b',robe='b98a3a',trim='d8b45a',sash='c99a35',gaz=1,leg='cross',boot='6e3a1c',hands='khan',nod=-3,lean=2,flare=1.3),
    'general':dict(P={**AGE(CZ,.35),'nose/nose-hump-incr':.4,'head/head-square':.45,'chin/chin-prominent-incr':.45,'LR:cheek/cheek-bones-incr':.6},age=.35,**DARK,hair=dict(c='120d0a',len=.16,side=.07,mo=.36,var=.4,curl=.012,moup=.2),brow=(.13,.04,.035),hat=papaq('17120f',1.0),coat='3b4030',robe='8a2a26',trim='b98c3e',sash='7d1f1a',gaz=1,hands='knees',turn=14),
    'bazaar':dict(P={**AGE(CA,.6,'maxweight'),'nose/nose-volume-incr':.5,'nose/nose-hump-incr':.3,'head/head-fat-incr':.4,'LR:eyes/eye-bag-incr':.4},age=.7,**TAN,hair=dict(c='7a7066',b='3c332c',len=.5,side=.12,mo=.26,var=.4,grey=.4,curl=.028),brow=(.15,.06,.02),hat=turb('ddd2b8','7d1f1a',11,bulk=1.2),coat='23446f',robe='c7a05a',trim='c9a24a',sash='a06f22',hands='talk',turn=-10),
    'bek':dict(P={**AGE(CZ,.45),'nose/nose-scale-depth-incr':.4,'nose/nose-point-down':.35,'head/head-scale-vert-incr':.25,'LR:cheek/cheek-volume-decr':.5},age=.6,**DARK,hair=dict(c='2a1a10',len=.38,side=.1,mo=.32,var=.45,curl=.02),brow=(.13,.05,.04),hat=papaq('3a2a1c',.9,.14),coat='5b4129',robe='7a1f1f',trim='8a6a3a',sash='6b2a20',gaz=1,hands='beard',turn=16),
    'heir':dict(P={**AGE(CA,.0),'nose/nose-hump-incr':.35,'head/head-oval':.4,'LR:eyes/eye-scale-incr':.2},age=.05,**FAIR,hair=dict(c='1a110c',len=0,side=0,mo=.2,var=.4,beard=0,curl=.01,moup=.25),brow=(.15,.05,.02),hat=papaq('201812',1.05),coat='1f4a44',robe='c9a860',trim='d8b45a',sash='a3202c',gaz=1,hands='lap',turn=-14),
    'ulema':dict(P={**AGE(CA,.95),'nose/nose-hump-incr':.6,'nose/nose-point-down':.3,'head/head-scale-horiz-decr':.25,'LR:cheek/cheek-volume-decr':.6,'LR:eyes/eye-bag-incr':.4},age=1.,**TAN,hair=dict(c='b9b0a2',b='8a8177',len=1.0,side=.18,mo=.3,var=.25,curl=.02),brow=(.14,.05,.02),hat=turb('ece6d8','2f4a35',12,bulk=1.35),coat='cbbf9f',robe='4d5a42',trim='8a7a52',sash='4a6348',hands='beads',turn=12),
    'poet':dict(P={**AGE(CA,.75),'nose/nose-scale-vert-incr':.35,'nose/nose-width3-decr':.3,'head/head-oval':.5,'LR:cheek/cheek-volume-decr':.4},age=.8,**FAIR,hair=dict(c='6b5a4a',b='3a2e24',len=.7,side=.13,mo=.3,var=.45,grey=.3,curl=.024),brow=(.17,.07,.0),hat=turb('b9a679','5a2438',9),coat='5e2f44',robe='d0bd8f',trim='b98c3e',sash='c0954a',hands='chest',turn=-16),
    'petitioner':dict(P={**AGE(CA,.6),'nose/nose-hump-incr':.4},age=.7,**DARK,hair=dict(c='3a2f27',len=.4,side=.1,mo=.25,var=.4,grey=.2,curl=.02),brow=(.15,.05,.02),hat=papaq('3f3022',.72,.14),coat='563628',robe='a89a78',trim='2e1e16',sash='9a7430',leg='stand',hands='bow',bow=9,lean=11,nod=10),
    'guard1':dict(P={**AGE(CZ,.3),'nose/nose-hump-incr':.5,'head/head-square':.3},age=.3,**DARK,hair=dict(c='120d0a',len=.22,side=.08,mo=.34,var=.4,curl=.012),brow=(.13,.04,.035),hat=papaq('15100d',1.1),coat='4a1a1a',robe='b98a3a',trim='c9a24a',sash='1f2a3a',gaz=1,leg='stand',hands='guard',nod=0,lean=0),
    'guard2':dict(P={**AGE(CA,.45),'nose/nose-scale-depth-incr':.4,'head/head-oval':.3},age=.5,**TAN,hair=dict(c='2a1a10',len=.3,side=.1,mo=.36,var=.4,curl=.012),brow=(.13,.04,.035),hat=papaq('15100d',1.1),coat='4a1a1a',robe='b98a3a',trim='c9a24a',sash='1f2a3a',gaz=1,leg='stand',hands='guard',nod=0,lean=0),
    'scribe':dict(P={**AGE(CZ,.7,'minweight'),'nose/nose-hump-incr':.4,'nose/nose-scale-depth-incr':.3,'head/head-scale-horiz-decr':.2},age=.8,**TAN,hair=dict(c='6f665c',b='3a322a',len=.42,side=.08,mo=.22,var=.4,grey=.35,curl=.02),brow=(.16,.05,.0),hat=papaq('2a211b',.8),coat='474a55',robe='a08a5c',trim='77705c',sash='5b4a30',hands='write',lean=15,nod=26,turn=0),
    }
    c=S[n];c['eye']=(.52,.8,.5);c['nbeard']=15000;c['nbrow']=620;c['look']=(0,-20,6.5);return c
# ---- стоящий проситель, один на все залы: спиной к зрителю, поэтому всё видно на спине. Сукно складками, шов по спине, подол выше сапог, кинжал и концы кушака
_sh=lambda q,p=1.2:(1-np.abs(np.sin(q)))**p
def prositel_tkan(C,o,zw):
    o=dict(o);R=o['topA'][:,:3];arm=o['topA'][:,3];x,y,z=R.T;N=vnorm(o['top'],o['topF']);back=np.clip((y+.45)/.35,0,1);S=lambda a_,b_,v:(lambda t:t*t*(3-2*t))(np.clip((v-a_)/(b_-a_),0,1));body=1-S(.05,.3,arm)
    a=np.arctan2(x,-(y+.35));w=.9*np.sin(x*2.3+z*1.1)+.6*np.sin(z*2.7-x*1.3+1)
    sbor=_sh(a*6.5+.35*w)*S(zw+1.9,zw+.15,z)*.17*body                                   # сборка над кушаком
    lop=_sh((z-1.15*np.abs(x))*3.1+.5*w)*np.exp(-((z-zw-2.15)/.75)**2)*back*.15*body      # заломы от лопаток к поясу
    shov=(-.085*np.exp(-(x/.06)**2)+.045*np.exp(-((np.abs(x)-.17)/.07)**2))*back*body    # шов по спине
    ruk=_sh((np.abs(x)*1.3-z*.7)*4.2+.6*w)*S(.25,.75,arm)*.13                             # рукав
    o['top']=o['top']+N*(sbor+lop+shov+ruk)[:,None]
    P=o['skirt'].copy();U=o['skU'];th=U[:,0]*2*math.pi;u=U[:,1];c=P[u<.02].mean(0);r=P[:,:2]-c[:2];r/=np.linalg.norm(r,axis=1)[:,None]+1e-9
    f=_sh(th*6.5+.5*np.sin(th*3+1)+.35*np.sin(u*3+th),.9)-.36;P[:,:2]+=r*(f*(.06+.20*u**.7))[:,None]   # тринадцать глубоких клиньев от пояса до подола
    P[:,2]=c[2]+(P[:,2]-c[2])*C.get('dlina',.86)+.05*u**3*np.sin(th*5+.7);o['skirt']=P;return o
def prositel_veshi(C,n,M,ang,rr,cy,zw,add,cm,sm_):
    Mb=M[IX['spine05']];W=lambda p:Mb[:3,:3]@np.asarray(p,float)+Mb[:3,3];at=lambda a_,d,z_:(lambda r_:np.array([r_*math.sin(a_),cy-r_*math.cos(a_),z_]))(np.interp(a_,ang,rr)+d)
    def polosa(P,wd,m,t=.03):   # лента по ломаной: ширина вдоль пояса
        P=np.array(P);V=[];F=[];k=len(P)
        for i,p in enumerate(P):
            q=np.array([p[1]-cy,-p[0],0.]);q/=np.linalg.norm(q)+1e-9
            for j in range(7):s=(j/6-.5);V.append(W(p+q*s*wd*(1+.25*i/k)+np.array([p[0],p[1]-cy,0])/np.hypot(p[0],p[1]-cy)*.035*math.cos(j*2.1+i*.25)))
        F=[(i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j) for i in range(k-1) for j in range(6)];x=mobj('konec',V,F);attr(x,'tr',[1. if i>=k-2 else 0. for i in range(k) for _ in range(7)]);attr(x,'sd',np.ones(len(V)));solid(x,t);smooth_mod(x,1);add(x,m)
    for a_,L,dx in((-2.25,1.75,.0),(-2.05,1.35,.06)):polosa([at(a_+.03*math.sin(i*.7),.30+dx+.16*(i/11),zw-.30-L*i/11) for i in range(12)],.34,sm_)   # концы кушака
    if not C.get('kinjal',1):return
    koz=PS.mat('nozhny'+n,lin('1d1512'),.45);ser=PS.mat('ser'+n,(.60,.57,.50),.3,Metallic=1.);ruk=PS.mat('rukoyat'+n,lin('3a2618'),.4);A0=at(2.15,.40,zw+.42);A1=at(1.72,.52,zw-1.65);d=A1-A0;d/=np.linalg.norm(d)
    nr=np.array([math.sin(1.95),-math.cos(1.95),0.]);nr-=d*(nr@d);nr/=np.linalg.norm(nr);q=np.cross(d,nr);K=16
    def klin(prof,m):   # сплюснутое тело вдоль ножен: (место, полуширина)
        V=[W(A0+d*t+q*w_*math.cos(2*math.pi*i/K)+nr*w_*.42*math.sin(2*math.pi*i/K)) for t,w_ in prof for i in range(K)];add(smooth_mod(mobj('kinjal',V,[(j*K+i,j*K+(i+1)%K,(j+1)*K+(i+1)%K,(j+1)*K+i) for j in range(len(prof)-1) for i in range(K)]),1),m)
    klin([(.0,.0),(.0,.17),(.10,.17),(.95,.145),(1.45,.10),(1.62,.05),(1.66,.0)],koz);klin([(-.02,.0),(-.02,.19),(.16,.19),(.17,.0)],ser);klin([(1.36,.0),(1.36,.125),(1.62,.075),(1.70,.05),(1.78,.0)],ser)
    klin([(-.62,.0),(-.62,.15),(-.52,.15),(-.44,.085),(-.18,.075),(-.10,.14),(-.02,.14),(-.02,.0)],ruk)
def build(n,fast=0):
    f=CACHE+n+'.npz';C=spec(n);b=Body(C['P']);W=b.W;bv=sorted({v for i in b.bf for v in b.F[i]});fz=b.V[bv][:,2].min();leg=C.get('leg','heels');kw=dict(hands=C['hands'],lean=C.get('lean',5),nod=C.get('nod',1),turn=C.get('turn',0),bow=C.get('bow',0));P2['rng']=PS.rng=np.random.default_rng(abs(hash(n))%999 if 0 else sum(map(ord,n)))
    if os.path.exists(f):o=np.load(f,allow_pickle=True)['o'].item();M=pose(b,leg,**kw)[0]
    else:o,M=simulate(b,leg,kw,lambda a:.17+.17*a,C.get('podol') or (6.4 if leg=='heels' else 6.7 if leg=='cross' else 7.7),fz,flare=C.get('flare',1.12),seedp=len(n));np.savez_compressed(f,o=np.array(o,dtype=object))
    before=set(D.objects);zw=o['zw'];ch=C.get('chisto');poy=None
    if ch:import chisto;o,*poy=chisto.uzhat(o,M[IX['spine05']],zw,None)
    root=D.objects.new(n,None);bpy.context.scene.collection.objects.link(root)
    # ---- the head: built at rest with its hair, then carried by the bone of the head
    P2['build2'](C);new=[x for x in D.objects if x not in before and x is not root];Mh=M[IX['neck03']]@np.eye(4);Mh=M[IX['head']];H=D.objects.new(n+'_head',None);bpy.context.scene.collection.objects.link(H);H.matrix_world=Matrix(Mh.tolist());H.parent=root
    skin=None
    for x in new:
        x.parent=H
        if x.name.startswith('body'):
            skin=x.data.materials[0];hb=x;me=x.data;q=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',q);q=q.reshape(-1,3)   # the neck bends between the head and the chest
            from scipy.spatial import cKDTree
            tr=cKDTree(b.V[bv]);dd,ii=tr.query(q,k=4);w=1/(dd+.02)**2;w/=w.sum(1,keepdims=True);WW=(W[bv][ii]*w[...,None]).sum(1);p=b.skin(M,q,WW);Mi=np.linalg.inv(Mh);p=p@Mi[:3,:3].T+Mi[:3,3];me.vertices.foreach_set('co',p.astype(np.float32).reshape(-1));me.update()
    hs=D.materials.new('handskin'+n);hs.use_nodes=True;q=hs.node_tree;pb=q.nodes['Principled BSDF'];nz=q.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=3;nz.inputs['Detail'].default_value=6;rp=q.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.35;rp.color_ramp.elements[1].position=.7;rp.color_ramp.elements[0].color=(*lin(C['skin']),1);rp.color_ramp.elements[1].color=(*[.5*x+.5*y for x,y in zip(lin(C['skin']),lin(C['skinred']))],1);q.links.new(nz.outputs[0],rp.inputs[0]);q.links.new(rp.outputs[0],pb.inputs[0]);pb.inputs['Roughness'].default_value=.55;pb.inputs['Subsurface Weight'].default_value=.3;pb.inputs['Subsurface Radius'].default_value=(.11,.042,.022)
    def add(o_,m,par=root):o_.data.materials.append(m);o_.parent=par;return o_
    # ---- hands and feet
    PB=b.skin(M,b.V,W)
    for L in 'LR':
        e,w=b.H('lowerarm01.'+L),b.H('wrist.'+L);t=((b.V-e)@(w-e))/((w-e)@(w-e));lw=W[:,[i for k,i in IX.items() if k.endswith('.'+L) and k.startswith(('lowerarm','wrist','finger','metac'))]].sum(1);fs=[b.F[i] for i in b.bf if all(lw[v]>.6 and t[v]>.55 for v in b.F[i])];u=sorted({v for f in fs for v in f});m={v:i for i,v in enumerate(u)};add(smooth_mod(mobj('hand',PB[u],[[m[v] for v in f] for f in fs]),2),hs)
        fw=W[:,[i for k,i in IX.items() if k.endswith('.'+L) and k.startswith(('foot','toe','lowerleg'))]].sum(1);fs=[b.F[i] for i in b.bf if all(fw[v]>.6 for v in b.F[i])];u=sorted({v for f in fs for v in f});m={v:i for i,v in enumerate(u)};vn=vnorm(PB,[b.F[i] for i in b.bf]);FB=PB[u]+vn[u]*.06
        if C.get('bos'):FB=PB[u]   # босой: своя ступня, без сапога
        elif leg=='stand' or C.get('sapog'):FB=boot(PB[u],[[m[v] for v in f] for f in fs],W[:,[i for k,i in IX.items() if k.endswith('.'+L) and k.startswith(('foot','toe'))]].sum(1)[u])
        x=chisto.sapog(n+L,PB[u],[[m[v] for v in f] for f in fs],W[:,[i for k,i in IX.items() if k.endswith('.'+L) and k.startswith(('foot','toe'))]].sum(1)[u],b.pt(M,'foot.'+L),b.pt(M,'foot.'+L,b.t[IX['foot.'+L]]),fz,np.percentile(o['skirt'][o['skU'][:,1]>.99][:,2],30)) if ch and leg=='stand' and not C.get('bos') else smooth_mod(mobj('boot',FB,[[m[v] for v in f] for f in fs]),1);lm=hs if C.get('bos') else PS.mat('leather'+n,lin(C.get('boot','3a2417')),.5);add(x,lm);x.hide_render=leg=='cross'   # the skirts cover them
    pros=n=='petitioner' and leg=='stand'
    if pros:o=prositel_tkan(C,o,zw)
    # ---- the coat above the belt
    A=o['topA'];R=A[:,:3];x=R[:,0];front=R[:,1]<-.25;gz=C.get('gaz',0);zv=6.05 if C.get('zakr') else zw+C.get('vyrez',1.15 if gz else 2.05);k=.30 if gz else .42;w0=.0
    sd=np.where(front,np.abs(x-.0)-(w0+k*np.maximum(0,R[:,2]-zv)),1.);sd=np.where((R[:,2]<=zv)|(~front),1,sd);sdc=np.where(front,np.abs(x)-k*np.maximum(-.05,R[:,2]-zv),1)
    tr=np.where(front,.5+8*(.055-sdc),0);arm=A[:,3];cuff=.5+ (arm-.93)*20;tr=np.maximum(tr,cuff)*1.
    top=mobj('top',o['top'],o['topF']);attr(top,'sd',np.where(front,sdc,1));attr(top,'tr',tr);solid(top,.05);smooth_mod(top,1);attr(top,'st',R[:,0]*2.6);cm=fabric('coat'+n,C['coat'],C['trim'],cutv=1,pol=C.get('polosa'));add(top,cm)
    if C.get('uzor'):import uzor;u_,v_=uzor.razvertka(A);attr(top,'ua',u_);attr(top,'va',v_);uzor.tkan(D,cm,lin,*C['uzor'])
    if C.get('zaplata'):import uzor;q=np.where(R[:,1]>0,.46-np.maximum(abs(R[:,0]-.72+.12*(R[:,2]-4.2)),abs(R[:,2]-4.2-.1*R[:,0])),-1);attr(top,'zp',q);uzor.pyatno(cm,'zp',0,lin('453a2e'));uzor.pyatno(cm,'zp',.035,lin(C['zaplata']))
    # ---- the robe under it
    S,F,WS,ar,bd=shell(b,lambda a:.055+0*a,zw-.3,cut=.99,ztop=6.85,neck=.0,it=10);tight=(R[:,2]<9)
    if C.get('zaplata'):S[:,1]-=.30*np.clip((S[:,1]-.1)/.5,0,1)*np.clip((6.3-S[:,2])/.4,0,1)   # спина рубахи не пробивает кафтан согнутого
    Pn=b.skin(M,S,WS);Pn=chisto.pod(Pn,o['top'],o['topF']) if ch else Pn;rb=mobj('robe',Pn,F);attr(rb,'tr',np.where((S[:,1]<-.2),.5+8*(.045-abs(S[:,0]-.0)),0));smooth_mod(rb,2);add(rb,fabric('robe'+n,C['robe'],C['trim'],90,.5,.55))
    if ch and C.get('zakr'):   # кафтан закрыт до горла: у шеи сукно кафтана, рубаха видна только в рукавах
        rb.data.materials.append(fabric('vorot'+n,C['coat'],C['coat'],90,.5,.55));rb.data.polygons.foreach_set('material_index',[int(max(ar[v] for v in f)<.45) for f in F])
    # a standing collar
    nk=[];nh=b.H('neck01')
    for j,(rr,dz) in enumerate(((.02,-.16),(.0,.12),(-.02,.38),(.02,.40),(.05,.12),(.07,-.18))):
        for i in range(48):a=2*math.pi*i/48;nk.append((( .60+rr)*math.sin(a),-.30-(.68+rr)*math.cos(a)+dz*.0,6.42+dz-.24*math.cos(a)))
    WN=np.zeros((len(nk),len(BONES)));WN[:,IX['neck01']]=.6;WN[:,IX['spine01']]=.4;cl=smooth_mod(mobj('collar',b.skin(M,np.array(nk),WN),[(j*48+i,j*48+(i+1)%48,(j+1)*48+(i+1)%48,(j+1)*48+i) for j in range(5) for i in range(48)]),1);attr(cl,'tr',[1. if 2<=i//48<=3 else 0 for i in range(len(nk))]);add(cl,fabric('collar'+n,C['coat' if C.get('zakr') else 'robe'],C['trim'],90,.5,.55))
    # ---- skirts
    sk=mobj('skirt',o['skirt'],o['skF']);U=o['skU'];q=np.minimum(U[:,0],1-U[:,0]);attr(sk,'tr',np.maximum(.5+90*(.0036-q),.5+30*(U[:,1]-.984)));attr(sk,'sd',np.ones(len(U)));attr(sk,'st',U[:,0]*30);attr(sk,'ua',U[:,0]*14);attr(sk,'va',-U[:,1]*8);solid(sk,.05);smooth_mod(sk,1);add(sk,cm)
    # ---- the sash, wound over the seam
    Mb=M[IX['spine05']];Mi=np.linalg.inv(Mb);loc=o['top']@Mi[:3,:3].T+Mi[:3,3];sel=loc[(abs(R[:,2]-zw-.05)<.3)&(A[:,3]<.08)];cy=(sel[:,1].min()+sel[:,1].max())/2;an=np.arctan2(sel[:,0],-(sel[:,1]-cy));rd=np.hypot(sel[:,0],sel[:,1]-cy);ang=np.linspace(-math.pi,math.pi,73)[:-1];rr=np.array([np.percentile(rd[np.abs((an-a+math.pi)%(2*math.pi)-math.pi)<.13],96) for a in ang]);rr=np.convolve(np.r_[rr[-3:],rr,rr[:3]],np.ones(5)/5,'same')[3:-3]
    if poy:cy,ang,rr=poy
    sm_=fabric('sash'+n,C['sash'],C['sash'],40,.6,.6);rg=np.random.default_rng(len(n))
    for j in range(7):
        out=[.17,.13,.07,.03,0,0,0][j];z=zw-.40+j*.13;tl=rg.uniform(-.05,.05);ph=rg.uniform(0,6.28);cu=D.curves.new('sash','CURVE');cu.dimensions='3D';cu.bevel_depth=.095;cu.bevel_resolution=4;sp=cu.splines.new('NURBS');sp.points.add(71);sp.use_cyclic_u=True
        for i,a in enumerate(ang):p=np.array([(rr[i]+C.get('kushak',.03)+out+.02*math.sin(3*a+ph))*math.sin(a),cy-(rr[i]+C.get('kushak',.03)+out+.02*math.sin(3*a+ph))*math.cos(a),z+tl*math.sin(a+ph)+.018*math.sin(4*a+ph)]);sp.points[i].co=(*(Mb[:3,:3]@p+Mb[:3,3]),1);sp.points[i].radius=1+.18*math.sin(5*a+ph*2)
        so=D.objects.new('sash',cu);bpy.context.scene.collection.objects.link(so);add(so,sm_)
    if pros:prositel_veshi(C,n,M,ang,rr,cy,zw,add,cm,sm_)
    if C.get('galun'):   # поперечный галун и крупные пуговицы по борту
        ng,gc=C['galun'];bt=BVHTree.FromPolygons([tuple(v) for v in o['top']],[f_ for f_ in o['topF'] if A[f_,3].max()<.3]);Mc=M[IX['spine02']];gm=fabric('galun'+n,gc,gc,90,.3,.45);pm=PS.mat('pugov'+n,lin('d9b45c'),.25,Metallic=1.);d=Mc[:3,:3]@np.array([0,1,0.])
        for i in range(1,ng+1):
            Pg=[]
            for x_ in np.linspace(-.86,.86,15):
                h=bt.ray_cast(Vector(Mc[:3,:3]@np.array([x_,-4,zw+.72+.56*i-.10*abs(x_)])+Mc[:3,3]),Vector(d))
                if h[0]:Pg.append(np.array(h[0])-d*.035)
            if len(Pg)<12:continue
            for dz in(-.05,.05):
                cu=D.curves.new('galun','CURVE');cu.dimensions='3D';cu.bevel_depth=.048;cu.bevel_resolution=3;sp=cu.splines.new('POLY');sp.points.add(len(Pg)-1)
                for a_,q in zip(sp.points,Pg):a_.co=(*(q+Mc[:3,:3]@np.array([0,0,dz])),1)
                go=D.objects.new('galun',cu);bpy.context.scene.collection.objects.link(go);add(go,gm)
            for q,rr_ in((Pg[len(Pg)//2],.125),(Pg[0],.075),(Pg[-1],.075)):bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=rr_,location=tuple(q-d*.05));go=bpy.context.object;bpy.ops.object.shade_smooth();add(go,pm)
    # ---- cartridge tubes on the chest of a man of the sword
    if gz and C['hands']!='beard':   # a raised arm hides them
        bt=BVHTree.FromPolygons([tuple(v) for v in o['top']],[f_ for f_ in o['topF'] if A[f_,3].max()<.3]);Mc=M[IX['spine02']];bone=PS.mat('bone'+n,lin('c9b88e'),.4);sil=PS.mat('silver'+n,(.62,.58,.5),.3,Metallic=1.)
        for s in(-1,1):
            for i in range(7):
                p=np.array([s*(.62+i*.135),-4,zw+2.05+.035*i]);p=Mc[:3,:3]@p+Mc[:3,3];d=Mc[:3,:3]@np.array([0,1,0.]);h=bt.ray_cast(Vector(p),Vector(d))
                if not h[0]:continue
                up=Vector(Mc[:3,:3]@np.array([0,0,1.]));up=(up-h[1]*up.dot(h[1])).normalized();nr=((h[1] if h[1].dot(Vector(d))<0 else -h[1])*.25-Vector(d)*.75).normalized()
                for m_,z0,ln,r in((cm,-.02,.56,.074),(bone,.30,.16,.055),(sil,.42,.11,.062)):
                    me=D.meshes.new('gz');import bmesh;bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=12,radius1=r,radius2=r*.96,depth=ln);bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));g=D.objects.new('gz',me);bpy.context.scene.collection.objects.link(g);add(g,m_);g.rotation_euler=up.to_track_quat('Z','Y').to_euler();g.location=h[0]+nr*.05+up*z0
    root['floor']=float(fz);return root,b,M,o
if __name__=='__main__':
    names=sys.argv[2].split(',');bpy.ops.wm.read_factory_settings(use_empty=True)
    if sys.argv[1]=='sim':
        for n in names:build(n);print('SIM',n);bpy.ops.wm.read_factory_settings(use_empty=True)
    else:
        for i,n in enumerate(names):
            r,b,M,o=build(n);r.location=((i-(len(names)-1)/2)*9.2,0,0);r.rotation_euler=(0,0,.35);fz=r['floor'];print('BUILT',n)
        sc=bpy.context.scene;g=mobj('g',[(-90,-90,fz),(90,-90,fz),(90,90,fz),(-90,90,fz)],[(0,1,2,3)]);g.data.materials.append(PS.mat('gr',(.25,.16,.1),.9))
        def ar(loc,e,s,c,t=(0,0,-2)):l=D.lights.new('a','AREA');l.energy=e;l.size=s;l.color=c;x=D.objects.new('a',l);sc.collection.objects.link(x);x.location=loc;x.rotation_euler=(Vector(t)-x.location).to_track_quat('-Z','Y').to_euler()
        ar((-18,-30,20),17000,9,(1,.84,.66));ar((25,-20,8),3500,14,(.75,.85,1));ar((10,25,18),9000,10,(1,.8,.6));w=D.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.25,.22,.2,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
        c=D.cameras.new('c');c.lens=float(sys.argv[6]) if len(sys.argv)>6 else 60;x=D.objects.new('c',c);sc.collection.objects.link(x);x.location=(0,-48,5);t=Vector((0,0,float(sys.argv[7]) if len(sys.argv)>7 else -1.6));x.rotation_euler=(t-x.location).to_track_quat('-Z','Y').to_euler();sc.camera=x
        sc.render.engine='CYCLES';sc.cycles.samples=int(sys.argv[5]);sc.cycles.use_denoising=True;sc.cycles.transparent_max_bounces=12;sc.render.resolution_x=int(sys.argv[3]);sc.render.resolution_y=int(sys.argv[4]);sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.filepath=HERE+'c.png';bpy.ops.render.render(write_still=True)
