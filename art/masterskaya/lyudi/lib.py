import bpy,json,base64,io,math,random,sys,os,numpy as np
from mathutils import Vector,Matrix
from PIL import Image
HERE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'');sys.path.insert(0,HERE)
TMP=os.path.join(__import__('tempfile').gettempdir(),'ly_')
GAME=os.environ.get('GAME',os.path.join(HERE,'../../../..'))  # the folder of the game, where src/ is
exec(open(HERE+'riglib.py').read())
import camel as CM
HJ=json.load(open(os.path.join(GAME,'src/model/host.json')));DEC=lambda s,t:np.frombuffer(base64.b64decode(s),t)
def load(k):
    d=HJ[k];p=DEC(d['pos'],np.float32).reshape(-1,3);n=d['nb'];W=np.zeros((len(p),n));si=DEC(d['si'],np.uint8).reshape(-1,4);sw=DEC(d['sw'],np.uint8).reshape(-1,4)/255.
    for j in range(4):np.add.at(W,(np.arange(len(p)),si[:,j]),sw[:,j])
    return dict(P=np.stack([p[:,0],-p[:,2],p[:,1]],1).astype(float),U=DEC(d['uv'],np.float32).reshape(-1,2),I=DEC(d['idx'],np.uint16).reshape(-1,3),W=W,part=DEC(d['part'],np.uint8),names=d['names'],**{'t'+t:np.asarray(Image.open(io.BytesIO(base64.b64decode(d['t'+t].split(',')[1]))).convert('RGB')).astype(float)/255 for t in'amn'})
MAN=load('man');HRS=load('horse')
D=bpy.data
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def obm():   # обмотки: светлая шерсть, перевитая ремешком, вместо сапога
    if 'obm' in D.materials:return D.materials['obm']
    a=pm('obm','#a8946c',.95,0,9,.25,.8,.10,.3);t=a.node_tree;L=t.links.new;b=t.nodes['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;w=t.nodes.new('ShaderNodeTexWave');w.wave_type='BANDS';w.bands_direction='DIAGONAL';w.inputs['Scale'].default_value=.55;w.inputs['Distortion'].default_value=.6;co=t.nodes.new('ShaderNodeTexCoord');L(co.outputs['Object'],w.inputs['Vector']);r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.80;r.color_ramp.elements[1].position=.86;L(w.outputs[0],r.inputs[0]);m=t.nodes.new('ShaderNodeMix');m.data_type='RGBA';L(r.outputs[0],m.inputs[0]);L(src,m.inputs[6]);m.inputs[7].default_value=(.045,.022,.012,1);L(m.outputs[2],b.inputs['Base Color']);return a
def lin(h):h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return np.array([x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c])
SR=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);EN=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,0,None)**(1/2.4)-.055)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def img(n,a,srgb=True):
    if n in D.images:return D.images[n]
    p=TMP+n+'.png'
    if a is not None:Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(p)
    i=D.images.load(p);i.name=n
    if not srgb:i.colorspace_settings.name='Non-Color'
    return i
def tmat(n,al,k,rough=None):
    if n in D.materials:return D.materials[n]
    m=D.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];L=t.links.new
    i=t.nodes.new('ShaderNodeTexImage');i.image=img(n,EN(al));L(i.outputs[0],b.inputs['Base Color']);g=t.nodes.new('ShaderNodeTexImage');g.image=img(k+'_m',MAN['tm'] if k=='man' else HRS['tm'],False);s=t.nodes.new('ShaderNodeSeparateColor');L(g.outputs[0],s.inputs[0]);L(s.outputs[1],b.inputs['Roughness']);L(s.outputs[2],b.inputs['Metallic'])
    q=t.nodes.new('ShaderNodeTexImage');q.image=img(k+'_n',MAN['tn'] if k=='man' else HRS['tn'],False);nm=t.nodes.new('ShaderNodeNormalMap');nm.inputs[0].default_value=1.4;L(q.outputs[0],nm.inputs[1]);L(nm.outputs[0],b.inputs['Normal'])
    if k=='man':b.inputs['Sheen Weight'].default_value=.25;b.inputs['Sheen Roughness'].default_value=.5
    return m
def pm(n,c,r=.8,m=0,sc=20,var=.25,bump=.3,dist=.05,sheen=0):
    if n in D.materials:return D.materials[n]
    a=D.materials.new(n);a.use_nodes=True;t=a.node_tree;b=t.nodes['Principled BSDF'];L=t.links.new;c=tuple(lin(c));b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Sheen Weight'].default_value=sheen
    ns=t.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=sc;ns.inputs['Detail'].default_value=6;co=t.nodes.new('ShaderNodeTexCoord');L(co.outputs['Object'],ns.inputs['Vector']);cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.7;cr.color_ramp.elements[0].color=tuple(x*(1-var) for x in c)+(1,);cr.color_ramp.elements[1].color=tuple(min(1,x*(1+var)) for x in c)+(1,);L(ns.outputs[0],cr.inputs[0]);L(cr.outputs[0],b.inputs['Base Color'])
    if bump:bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=dist;L(ns.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    return a
ta=SR(MAN['ta']);mk=MAN['tm'][...,0];lm=(ta@[.3,.59,.11])[...,None];kc=ss(.70,.85,mk)[...,None];kb=(ss(.22,.38,mk)[...,None])*(1-kc)
def _plain():
    H_,W_=ta.shape[:2];nm=MAN['names'];P=MAN['P'];c=(MAN['part']==nm.index('coat'))&(P[:,2]>2.0)&(P[:,2]<6.1)&(np.abs(P[:,0])>.22)&(np.abs(P[:,0])<2.6)&(P[:,1]<.1)
    from PIL import ImageDraw,ImageFilter
    m=Image.new('L',(W_,H_));dr=ImageDraw.Draw(m);uv=MAN['U']*[W_,H_]
    for a,b,d in MAN['I']:
        if c[a]+c[b]+int(c[d])>=2:dr.polygon([(uv[q,0],H_-uv[q,1]) for q in(a,b,d)],fill=255)
    m=np.asarray(m.filter(ImageFilter.GaussianBlur(3))).astype(float)/255
    return m[...,None]
PLAIN=_plain()
def coat(c,acc,skin=1.,hue=(1,1,1),plain=0):
    n=f'coat{c}{acc}{skin}{hue[2]}{plain}';a=ta*np.array(hue)*skin if (skin!=1 or hue!=(1,1,1)) else ta
    lm_=lm*(1-PLAIN*plain)+np.clip(lm,.30,.42)*PLAIN*plain;kc_=np.maximum(kc,PLAIN*plain);a=a*(1-kc_)+lin(c)*(lm_/.38)*kc_;kb_=kb*(1-PLAIN*plain);a=a*(1-kb_)+lin(acc)*(lm/.36)*kb_;return tmat(n,a,'man')
ha=SR(HRS['ta']);hl=(ha@[.3,.59,.11])[...,None]
def mesh_obj(n,V,I,U,mats,slot,M=None):
    me=D.meshes.new(n);me.from_pydata(V.tolist(),[],I.tolist())
    if U is not None:me.uv_layers.new().data.foreach_set('uv',U[I.ravel()].ravel().astype(np.float32))
    for m in mats:me.materials.append(m)
    me.polygons.foreach_set('material_index',slot);me.polygons.foreach_set('use_smooth',np.ones(len(I),bool));me.validate();o=D.objects.new(n,me);bpy.context.scene.collection.objects.link(o);return o
GUN=['stock','barrel','bands'];ARMS=['sabre','sabmet','sabhilt','sheath','silver','hilt'];GAZ=['gazyr','gazcap'];HATS=['papaq','tricorn','shako','stcap']
FACES=[dict(w=1,nose=0,jaw=0,brow=0),dict(w=1.07,nose=-.10,jaw=.10,brow=.0),dict(w=.93,nose=.16,jaw=-.05,brow=.05),dict(w=1.02,nose=.08,jaw=.14,brow=.08),dict(w=.96,nose=-.04,jaw=-.10,brow=-.03),dict(w=1.05,nose=.20,jaw=.04,brow=.10)]
SKIN=[(1,(1,1,1)),(.84,(1,.95,.88)),(1.12,(1,1.02,1.03)),(.72,(1,.93,.85)),(.95,(1.03,.97,.92)),(.88,(1,.98,.94))]
HAIR=['#17110d','#3a2616','#8d8478','#5a2f18','#241a14','#c9c1b2']
def man(M,face=0,coatc='#4a3022',acc='#a3202c',hat='papaq',hatc=None,gun=0,arms=1,gaz=1,beard=1,hair=0,burka=0,sash='#7d1f1a',name='man',hatk=1.,skirt=1.,build=1.,tall=1.,legs=0,young=0):
    mm=MAN;nm=mm['names'];pt=lambda *n:np.isin(mm['part'],[nm.index(k) for k in n]);P=mm['P'].copy();f=FACES[face]
    hd=pt('head','beard','stache');z=P[:,2];y=P[:,1];c=np.array([0,-.35,8.4]);x=P[:,0]
    if hd.any():
        P[hd,0]*=1+(f['w']-1)*ss(6.6,7.2,z[hd])
        g=np.exp(-((x[hd]/.22)**2+((z[hd]-8.15)/.34)**2))*(y[hd]<-.9);P[hd,1]-=g*f['nose']*1.2
        j=np.exp(-(((z[hd]-7.35)/.3)**2))*(y[hd]<-.4);P[hd,1]-=j*f['jaw'];P[hd,0]*=1+j*f['jaw']*.6
        b=np.exp(-(((z[hd]-8.62)/.16)**2))*(y[hd]<-.8);P[hd,1]-=b*f['brow']
    if young:q=pt('head','papaq','beard','stache');k=ss(6.7,7.3,z[q])[:,None]*.09;P[q]+=(P[q]-[0,-.35,7.2])*k*[1.05,1,.85];P[q,1]+=k[:,0]*1.2*np.exp(-((P[q,2]-7.4)/.4)**2)
    pq=pt('papaq');P[pq,2]=8.6+(P[pq,2]-8.6)*hatk
    ct=pt('coat')&(z<1.5);P[ct,2]=1.5+(P[ct,2]-1.5)*skirt
    if skirt>1:fl_=np.clip((1.5-P[ct,2])/9,0,1);P[ct,0]*=1+fl_*.10*(skirt-1)*4;P[ct,1]*=1+fl_*.06*(skirt-1)*4
    bd=pt('coat','collar','belt','sash')&(z<6.4);P[bd,0]*=1+(build-1)*.9;P[bd,1]*=1+(build-1)*1.3
    V=skin(M,mm['W'],P)
    if tall!=1:V=V*np.array([1,1,tall])
    drop=['turban']+[h for h in HATS if h!=hat]+([] if gun else GUN)+([] if arms else ARMS+['belt'])+([] if gaz else GAZ)+([] if beard else['beard'])+(['stache'] if young else [])+['belts','epaul']+([] if sash else['sash'])+([] if burka else['burka'])
    if burka:drop+=GAZ+['collar']
    I=mm['I'];I=I[~np.isin(mm['part'][I[:,0]],[nm.index(d) for d in drop if d in nm])]
    s,h=SKIN[face];base=coat(coatc,acc,s,h,0 if gaz else 1);wool=pm('hat'+(hatc or 'k'),hatc or '#1a1512',.95,0,9,.5,.9,.12,.3) ;hm=pm('hair'+HAIR[hair],HAIR[hair],.6,0,30,.4,.5,.03)
    tb=lm/np.maximum(np.median(lm[lm>.01]),.02);bt=tmat('beard'+HAIR[hair],lin(HAIR[hair])*np.clip(.55+tb*.9,.4,2.2),'man');bt.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=0;mats=[base,wool,bt,pm('turban'+(hatc or 'w'),hatc or '#d8cbb0',.9,0,6,.18,.4,.05,.3),pm('sash'+(sash or ''),sash or '#7d1f1a',.75,0,10,.3,.3,.04,.4),pm('burka','#1b1714',1,0,5,.45,1,.25,.4),obm()]
    pp=mm['part'][I[:,0]];sl=np.zeros(len(I),int)
    for k,v in(('papaq',1 if hatc else 0),('turban',3),('sash',4),('burka',5),('beard',2),('stache',2)):sl[pp==nm.index(k)]=v
    if legs==4:sl[np.isin(pp,[nm.index('bootL'),nm.index('bootR')])]=6
    if hatc is None:sl[pp==nm.index('papaq')]=1
    o=mesh_obj(name,V,I,mm['U'],mats,sl)
    if burka or not(arms and gaz and beard):close_holes(o)
    if hat=='turban':
        v,f,nc=turban_mesh(face,1.12 if build>1 else 1.);Mh=M[ix['head']];v=(Mh[:3,:3]@v.T).T+Mh[:3,3]
        if tall!=1:v=v*np.array([1,1,tall])
        k=bare(name+'_t',v,f,[mats[3],pm('cap'+acc,acc,.85,0,8,.3,.3,.03,.3)],[0]*nc+[1]*(len(f)-nc));k.parent=o
    if beard:
        bi=I[np.isin(I[:,0],np.where(pt('beard'))[0])];v,f=beard_mesh(V,bi,face);k=bare(name+'_b',v,f,[pm('lock'+HAIR[hair],{'#c9c1b2':'#9f978a','#8d8478':'#6f675d'}.get(HAIR[hair],HAIR[hair]),.55,0,30,.35,.5,.02)]);k.parent=o
    return o
def turban_mesh(seed=0,big=1.,n1=48,n2=8,N=9):
    """a real turban in the rest pose of the head: a quilted cap and a long cloth wound over it, every turn at its own tilt"""
    r_=np.random.default_rng(seed);nm=MAN['names'];q=MAN['P'][MAN['part']==nm.index('turban')];hp=MAN['P'][MAN['part']==nm.index('head')]
    top=hp[:,2].max();s_=hp[hp[:,2]>top-1.1];cx,cy=0.,(s_[:,1].min()+s_[:,1].max())/2;a=(s_[:,0].max()-s_[:,0].min())/2+.05;b=(s_[:,1].max()-s_[:,1].min())/2+.05
    V=[];F=[];top+=.68
    for k in range(N):
        t=k/(N-1);R=(.16+.17*math.sin(math.pi*min(1,t*1.15+.12)))*big;zz=top-.98+t*1.30*big;gr=.10+.30*math.sin(math.pi*(t*.86+.10))*big-.42*max(0,t-.62)*1.9
        ax=r_.uniform(0,6.28);tl=r_.uniform(.10,.24)*(1 if k%2 else -1);i0=len(V);ph=r_.uniform(0,6.28,3)
        for i in range(n1):
            u=2*math.pi*i/n1;rr=1+.018*math.sin(3*u+ph[0])+.012*math.sin(7*u+ph[1]);w=R*(1+.16*math.sin(2*u+ph[2]))
            for j in range(n2):
                v=2*math.pi*j/n2;d=gr+w*.80*math.cos(v)*(1+.10*math.sin(5*v+u*4));h=w*1.05*math.sin(v)
                x=(a+d)*rr*math.cos(u);y=(b+d)*rr*math.sin(u);V.append((cx+x,cy+y,zz+h+tl*(x*math.cos(ax)+y*math.sin(ax))*.45-y*.16))
        F+=[(i0+i*n2+j,i0+((i+1)%n1)*n2+j,i0+((i+1)%n1)*n2+(j+1)%n2,i0+i*n2+(j+1)%n2) for i in range(n1) for j in range(n2)]
    nc=len(F);i0=len(V);m1=24;m2=7   # the cap that shows on top
    for j in range(m2):
        f=j/(m2-1)*math.pi/2
        for i in range(m1):u=2*math.pi*i/m1;V.append((cx+(a-.02)*math.cos(u)*math.cos(f),cy+(b-.02)*math.sin(u)*math.cos(f),top-.55+1.0*big*math.sin(f)))
    F+=[(i0+j*m1+i,i0+j*m1+(i+1)%m1,i0+(j+1)*m1+(i+1)%m1,i0+(j+1)*m1+i) for j in range(m2-1) for i in range(m1)]
    return np.array(V),F,nc
def beard_mesh(P,I,seed=0,n=520,L=.34,wd=.055):
    """locks over the plain beard, so that its edge is hair and not cardboard; P: points already posed, I: its triangles"""
    r_=np.random.default_rng(seed);T=P[I];cr=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);ar=np.linalg.norm(cr,axis=1)+1e-9;N=cr/ar[:,None];k=r_.choice(len(I),n,p=ar/ar.sum());u=r_.random((n,2));w=u.sum(1)>1;u[w]=1-u[w]
    p=T[k,0]+(T[k,1]-T[k,0])*u[:,:1]+(T[k,2]-T[k,0])*u[:,1:];c=P[I].reshape(-1,3).mean(0);d=N[k];o=p-c;o[:,2]=0;o/=np.linalg.norm(o,axis=1)[:,None]+1e-9;d=np.where((d*o).sum(1)[:,None]<0,-d,d)
    q=d*.30+np.array([0,0,-1.])+r_.normal(0,.16,(n,3));q/=np.linalg.norm(q,axis=1)[:,None];l=L*r_.uniform(.55,1.15,n);sd=np.cross(q,d);sd/=np.linalg.norm(sd,axis=1)[:,None]+1e-9;V=[];F=[]
    for i in range(n):
        a=p[i]-d[i]*.03;w=wd*r_.uniform(.7,1.3);i0=len(V);m=a+q[i]*l[i]*.5+d[i]*.05;V+=[a-sd[i]*w,a+sd[i]*w,a+d[i]*w*1.2,m-sd[i]*w*.8,m+sd[i]*w*.8,m+d[i]*w,a+q[i]*l[i]]
        F+=[(i0,i0+3,i0+5,i0+2),(i0+2,i0+5,i0+4,i0+1),(i0+3,i0+6,i0+5),(i0+5,i0+6,i0+4)]
    return np.array(V),F
def bare(name,V,F,mats,sl=None):
    me=D.meshes.new(name);me.from_pydata([tuple(v) for v in V],[],F);[me.materials.append(m) for m in mats];me.polygons.foreach_set('use_smooth',[True]*len(F))
    if sl is not None:me.polygons.foreach_set('material_index',sl)
    o=D.objects.new(name,me);bpy.context.scene.collection.objects.link(o);return o
def close_holes(o):
    # the kit has no cloth under the parts that are always worn: where a part is taken off, the gap is sewn up
    import bmesh
    b=bmesh.new();b.from_mesh(o.data);uv=b.loops.layers.uv.active
    good=[f for f in b.faces if f.material_index==0];vs=list({v for f in good for v in f.verts});bmesh.ops.remove_doubles(b,verts=vs,dist=.004)
    ed=[e for e in b.edges if e.is_boundary and e.link_faces and e.link_faces[0].material_index==0]
    # closed loops only, not the hems: a hem is long
    left=set(ed);loops=[]
    while left:
        st=[left.pop()];L=[st[0]]
        while st:
            e=st.pop()
            for v in e.verts:
                for q in v.link_edges:
                    if q in left:left.remove(q);st.append(q);L.append(q)
        loops.append(L)
    for L in loops:
        n=sum(e.calc_length() for e in L);c=sum((v.co for e in L for v in e.verts),Vector())/(2*len(L))
        if n>7.5 or len(L)<3:continue
        try:res=bmesh.ops.holes_fill(b,edges=L,sides=0)
        except Exception:continue
        nf=res['faces']
        if not nf or(len(L)>7 and c.z<11.5):   # петля вывернута восьмёркой: одна грань её не закрывает, зашить веером от середины
            nf=list(nf)
            vs=list({v for e in L for v in e.verts});nn=sum((f.normal for v in vs for f in v.link_faces),Vector()).normalized();cc=sum((v.co for v in vs),Vector())/len(vs);u=nn.orthogonal().normalized();w=nn.cross(u);vs.sort(key=lambda v:math.atan2((v.co-cc).dot(w),(v.co-cc).dot(u)));cv=b.verts.new(cc)
            for i in range(len(vs)):
                try:nf.append(b.faces.new((cv,vs[i],vs[(i+1)%len(vs)])))
                except ValueError:pass
            for f in nf:f.normal_update()
        for f in nf:
            f.material_index=0;f.smooth=True
            for l in f.loops:
                o_=[m for m in l.vert.link_loops if m.face not in nf]
                if o_:l[uv].uv=o_[0][uv].uv
        # the patch takes its colour from clean cloth on the side of the skirt, not from the dark edge of the gap
        q=np.where(MAN['part']==MAN['names'].index('coat'))[0];u=MAN['U'][q[np.argmin(((MAN['P'][q]-[1.7,-1.0,-2.5])**2).sum(1))]]
        for f in nf:
            for l in f.loops:l[uv].uv=u
    b.to_mesh(o.data);b.free();o.data.update()
def horse(M,mul=1.2,grey=None,gear='scloth',name='horse'):
    mm=HRS;nm=mm['names'];V=skin(M,mm['W'],mm['P']);G={'scloth':['scloth'],'zin':['zin'],'felt':['felt','arch'],'none':[]}[gear];drop=[g for g in('scloth','shabrack','caparison','felt','zin','arch','holsters') if g not in G]+(['saddle','stir'] if gear in('none',) else [])
    I=mm['I'];I=I[~np.isin(mm['part'][I[:,0]],[nm.index(d) for d in drop])];base=tmat('hx',ha,'horse')
    if grey is None:mats=[base,tmat(f'hb{mul}',ha*mul,'horse'),tmat(f'hh{mul}',ha*1.3*min(mul,1),'horse')]
    else:g=np.array(grey);mats=[base,tmat(f'hg{grey[0]}',g*(.62+np.minimum(hl,.16)*2.4),'horse'),tmat(f'hgh{grey[0]}',g*(.30+hl*7)*.85+ha*.2,'horse')]
    pp=mm['part'][I[:,0]];sl=np.zeros(len(I),int);sl[pp==nm.index('hbody')]=1;sl[pp==nm.index('hair')]=2
    return mesh_obj(name,V,I,mm['U'],mats,sl)
hw_=R_walk=np.array(cl('Walk'));hidle=np.array(cl('Idle'))
def rider(t=0,moving=1,face=0,hs=dict(),hand='rein',**k):
    i=int(t*24)%24;Hm=(R_walk if moving else hidle)[i];h=horse(Hm,**hs);m=man(seat(ride(t if moving else 0,hand),Hm),face,name='rider',**k);return [h,m]
def lift(M):M=M.copy();M[:,2,3]+=8.15;return M
def walker(t=0,face=0,pose='swing',A=.8,**k):
    rot=gait_man(t,A);M=S.fk(rot);cL,cR=M[ix['clavL']],M[ix['clavR']]
    for L,ph,s in(('L',0,1),('R',.5,-1)):
        base=M[ix['clav'+L]];s0=base[:3,:3]@hr[ix['uarm'+L]]+base[:3,3];q=np.radians(18*np.cos(2*np.pi*(t+ph)));tg=s0+np.array([s*.62,-.55+4.4*np.sin(q),-4.45*np.cos(q)])
        if pose=='lead' and L=='R':tg=s0+np.array([.5,1.9,-2.9])   # the rope in the hand behind him
        if pose=='staff' and L=='R':tg=s0+np.array([-1.0,-2.6,-1.5])
        if pose=='talk' and L=='L':tg=s0+np.array([.9,-2.7,-.6])
        if pose=='halter' and L=='R':tg=s0+np.array([-.6,-2.2,.7])
        arm(rot,L,tg,(s*.6,1,-.3),base)
    M=S.fk(rot);M[:,2,3]+=ground(M);M[ix['gun']]=np.eye(4);w=(M[ix['handR']]@np.r_[hr[ix['handR']]+np.array([-.3,-.5,-.5]),1])[:3]+[0,0,8.15];o=man(lift(M),face,**k);return [o],w
def stander(t=0,face=0,pose='gun',**k):
    if pose=='gun':return [man(lift(stand(t)),face,gun=1,**k)],None
    rot={'spine':Rax(X,1),'chest':Rax(X,-1),'head':Rax(Z,k.pop('turn',12)),'root':Rax(Y,1.5)}
    for L,s in(('L',1),('R',-1)):rot['thigh'+L]=Rax(Y,3*s)@Rax(X,-4 if L=='L' else 2);rot['shin'+L]=Rax(X,4 if L=='L' else 1)
    M=S.fk(rot);tgs={'talk':{'L':(.9,-2.8,-.7),'R':(-.4,-.9,-4.2)},'belt':{'L':(-.9,-1.7,-3.6),'R':(.9,-1.7,-3.6)},'staff':{'L':(.6,-.4,-4.4),'R':(-1.1,-2.4,-1.0)},'halter':{'L':(.6,-.4,-4.4),'R':(-.9,-2.6,.2)}}[pose]
    for L,s in(('L',1),('R',-1)):
        base=M[ix['clav'+L]];s0=base[:3,:3]@hr[ix['uarm'+L]]+base[:3,3];arm(rot,L,s0+np.array(tgs[L]),(s*.8,1,-.4),base)
    M=S.fk(rot);M[:,2,3]+=ground(M);M[ix['gun']]=np.eye(4);w=(M[ix['handR']]@np.r_[hr[ix['handR']]+np.array([-.3,-.5,-.5]),1])[:3]+[0,0,8.15];return [man(lift(M),face,**k)],w
# ---------- things
def link(o,m=None):
    if m is not None:o.data.materials.clear();o.data.materials.append(m)
    return o
def soft(x,y,z,sx,sy,sz,m,rot=(0,0,0),cr=.35,ns=.6,st=.12):
    bpy.ops.mesh.primitive_cube_add(size=2,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);a=o.data.attributes.new('crease_edge','FLOAT','EDGE');a.data.foreach_set('value',[cr]*len(o.data.edges));s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=4
    tx=D.textures.new('t','CLOUDS');tx.noise_scale=ns*2;d=o.modifiers.new('d','DISPLACE');d.texture=tx;d.strength=st*2;d.texture_coords='GLOBAL' if 0 else 'LOCAL';link(o,m);bpy.ops.object.shade_smooth();return o
def box(x,y,z,sx,sy,sz,m,rot=(0,0,0),bev=.06):
    bpy.ops.mesh.primitive_cube_add(size=2,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2;return link(o,m)
def tube(pts,r,m,cyc=False):
    c=D.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True;s.use_cyclic_u=cyc;s.order_u=3
    for i,p in enumerate(pts):s.points[i].co=(*map(float,p),1)
    c.materials.append(m);o=D.objects.new('c',c);bpy.context.scene.collection.objects.link(o);return o
def roll(x,y,z,L,r,m,endm,axis=(0,1,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=r,depth=L,location=(x,y,z));o=bpy.context.object;o.rotation_euler=Vector(axis).to_track_quat('Z','Y').to_euler();me=o.data;me.materials.append(m);me.materials.append(endm)
    for p in me.polygons:p.material_index=1 if len(p.vertices)>4 else 0;p.use_smooth=len(p.vertices)==4
    b=o.modifiers.new('b','BEVEL');b.width=.08;b.segments=2;b.limit_method='ANGLE';return o
def carpetm(f,sx,sy,off=0):
    n=f'cp{f}{sx}{sy}{off}'
    if n in D.materials:return D.materials[n]
    m=D.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];L=t.links.new;i=t.nodes.new('ShaderNodeTexImage');i.image=D.images.load(HERE+'data/'+f.replace('.png','.jpg'),check_existing=True);co=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,sy,1);mp.inputs['Location'].default_value=(off,off,0);L(co.outputs['UV'],mp.inputs[0]);L(mp.outputs[0],i.inputs[0]);L(i.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.3;return m
CAMEL_TONE=['#7d5a36','#9a7848','#523a24','#8a693f','#684a2c']
def camelmat(i):
    n=f'camel{i}'
    if n in D.materials:return D.materials[n]
    c=lin(CAMEL_TONE[i%5]);a=D.materials.new(n);a.use_nodes=True;t=a.node_tree;b=t.nodes['Principled BSDF'];L=t.links.new;co=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');L(co.outputs['Object'],sp.inputs[0])
    n1=t.nodes.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=1.1;n1.inputs['Detail'].default_value=9;n1.inputs['Roughness'].default_value=.68;mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.6,1.6,.42);L(co.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],n1.inputs['Vector'])
    r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.30;e[1].position=.72;e[0].color=tuple(c*.42)+(1,);e[1].color=tuple(np.minimum(c*1.45,1))+(1,);L(n1.outputs[0],r.inputs[0])
    # wool is darker on the hump, the neck and the knees; the legs pale
    h=t.nodes.new('ShaderNodeMapRange');h.inputs['From Min'].default_value=0;h.inputs['From Max'].default_value=22;L(sp.outputs[2],h.inputs[0]);r2=t.nodes.new('ShaderNodeValToRGB');q=r2.color_ramp;q.elements[0].color=(.62,.55,.5,1);q.elements[1].color=(.42,.36,.32,1);
    for p,v in((.12,(1.1,1.08,1.05,1)),(.45,(1.12,1.1,1.05,1)),(.70,(.95,.92,.9,1)),(.86,(.62,.56,.52,1))):x=q.elements.new(p);x.color=v
    L(h.outputs[0],r2.inputs[0]);mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L(r.outputs[0],mx.inputs[6]);L(r2.outputs[0],mx.inputs[7]);L(mx.outputs[2],b.inputs['Base Color'])
    bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.9;bp.inputs['Distance'].default_value=.35;L(n1.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=1;b.inputs['Sheen Weight'].default_value=.12;b.inputs['Sheen Tint'].default_value=(1,.8,.5,1);return a
_cm={}
def camel(fr=0,tone=0,load=0,seed=0,bob=0.):
    """returns the objects, the ring of the halter and the ring behind the saddle"""
    r=random.Random(seed);key=(fr%24,round(bob,1))
    if key in _cm:o=D.objects.new('camel',_cm[key][0].data.copy());bpy.context.scene.collection.objects.link(o);h=_cm[key][1]
    else:o,h=CM.camel_mesh('walk',fr%24,bob);_cm[key]=(o,h)
    link(o,camelmat(tone));O=[o];wood=pm('packwood','#5b3b20',.7,0,4,.35,.4);rope=pm('rope','#a08455',.95,0,14,.35,.8,.05);felt=pm('felt'+str(seed%3),['#b9a67e','#6b2a22','#3c4652'][seed%3],1,0,5,.3,.7,.12,.4);tas=pm('tas','#8f1d16',.9,0,10,.4,.5,.05,.4);bras=pm('brass','#c0903e',.35,1,12,.2,.2)
    c1,c2=['carpet1.png','carpet2.png'][seed%2],['carpet2.png','carpet1.png'][seed%2]
    # felt laid over the back round the hump, the pack frame on it
    for s in(-1,1):
        O.append(soft(s*2.55,1.0,16.7,.42,4.3,2.5,felt,(0,s*.24,0),.3,.7,.10))
        for y in(-1.9,3.9):O.append(tube([(s*3.0,y,14.4),(s*2.7,y,17.5),(s*.5,y,20.6),(-s*.35,y,21.6)],.17,wood))
        O.append(tube([(s*3.0,-3.0,17.0),(s*3.0,5.0,17.0)],.16,wood))
    O.append(tube([(0,-5.4,18.3),(1.9,-5.3,15.5),(1.6,-5.2,12.8),(0,-5.1,12.1),(-1.6,-5.2,12.8),(-1.9,-5.3,15.5)],.12,rope,True));O.append(tube([(0,5.0,19.6),(2.8,4.6,16.5),(2.4,4.0,12.4),(0,3.8,11.5),(-2.4,4.0,12.4),(-2.8,4.6,16.5)],.13,rope,True))
    kind=load%5
    for s in(-1,1):
        if kind in(0,3): # woven saddle bags
            b=soft(s*4.25,1.0,14.9,1.15,3.3,2.35,carpetm(c1,1.0,.55,.13*seed),(0,s*.10,0),.45,.8,.16);O.append(b)
            for k in range(9):O.append(tube([(s*4.7,-2.0+k*.75,12.75),(s*4.75,-2.0+k*.75,11.9)],.11,tas))
            O.append(soft(s*3.3,1.0,18.3,1.3,2.9,1.0,pm('sack','#b59a6a',1,0,7,.25,.6,.06),(0,s*.5,0),.3,.6,.14))
        elif kind==1: # carpets in rolls
            for j,(dx,z,rr) in enumerate(((4.1,13.9,1.05),(4.2,16.0,1.1),(3.1,18.0,.95))):O.append(roll(s*dx,1.0+r.uniform(-.4,.4),z,9.4,rr,carpetm([c1,c2][j%2],1,.35,.2*j),pm('rollend','#7a2a20',1,0,3,.5,.4)))
        elif kind==2: # chests bound with iron
            O.append(box(s*4.4,1.0,15.2,1.3,3.0,1.75,pm('chest','#6d3f20',.55,0,3,.35,.3),(0,s*.06,0),.12))
            for y in(-1.2,1.0,3.2):O.append(box(s*4.4,y,15.2,1.36,.16,1.81,pm('iron','#3a332c',.45,.8,10,.3,.3),(0,s*.06,0),.03))
            O.append(soft(s*3.1,1.0,18.4,1.3,3.2,1.0,carpetm(c2,1,.4,.3),(0,s*.45,0),.35,.6,.14))
        else: # sacks
            for y in(-1.1,2.9):O.append(soft(s*4.2,y,14.7+r.uniform(-.2,.2),1.35,1.75,2.3,pm('sack','#b59a6a',1,0,7,.25,.6,.06),(r.uniform(-.1,.1),s*.1,0),.18,.5,.22))
            O.append(soft(s*3.2,1.0,18.1,1.4,3.2,1.05,carpetm(c1,1,.4,.6),(0,s*.5,0),.35,.6,.14))
        O.append(tube([(s*.4,-1.2,20.5),(s*4.4,-1.0,18.3),(s*5.5,-.9,15.2),(s*4.4,-.8,12.3),(s*2.6,-.8,12.2)],.10,rope));O.append(tube([(s*.4,3.4,20.5),(s*4.4,3.2,18.3),(s*5.5,3.1,15.2),(s*4.4,3.0,12.3),(s*2.6,3.0,12.2)],.10,rope))
    # halter, tassels, bell
    H=np.array(h);red=pm('halter','#7d1f1a',.85,0,12,.3,.4,.03,.3);g=lambda *p:tuple(H+np.array(p))
    O.append(tube([g(0,-2.35,.72),g(.72,-2.3,.1),g(.55,-2.2,-.75),g(0,-2.2,-.95),g(-.55,-2.2,-.75),g(-.72,-2.3,.1)],.10,red,True));O.append(tube([g(0,.35,1.45),g(1.05,.15,.6),g(.8,-.2,-.6),g(0,-.3,-.9),g(-.8,-.2,-.6),g(-1.05,.15,.6)],.10,red,True))
    for s in(-1,1):O.append(tube([g(s*.72,-2.3,.1),g(s*.95,-1.1,.2),g(s*1.03,.1,.4)],.09,red))
    for k in range(7):a=-1.2+k*.4;O.append(tube([(1.55*math.sin(a),-12.1-.9*math.cos(a)*1.2,16.1),(1.6*math.sin(a),-12.25-.95*math.cos(a)*1.25,15.0)],.16,tas))
    O.append(tube([(1.5,-11.6,16.6),(1.2,-13.2,16.2),(0,-13.75,16.0),(-1.2,-13.2,16.2),(-1.5,-11.6,16.6),(0,-10.6,17.6)],.12,red,True));bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=.55,radius2=.28,depth=1.1,location=(0,-13.9,14.9));O.append(link(bpy.context.object,bras));bpy.ops.object.shade_smooth()
    return O,g(0,-2.3,-.9),(0,5.4,18.6)
def group(O,x,y,yaw,z=0,s=1):
    e=D.objects.new('g',None);bpy.context.scene.collection.objects.link(e)
    for o in O:o.parent=e
    e.location=(x,y,z);e.rotation_euler=(0,0,yaw);e.scale=(s,s,s);return e
def world(x,y,yaw,p,z=0,s=1):c,q=math.cos(yaw),math.sin(yaw);p=[v*s for v in p];return (x+c*p[0]-q*p[1],y+q*p[0]+c*p[1],z+p[2])
def rope(a,b,sag,m=None,r=.09):
    a,b=np.array(a,float),np.array(b,float);return tube([a+(b-a)*t-np.array([0,0,4*sag*t*(1-t)]) for t in np.linspace(0,1,9)],r,m or pm('rope','#a08455',.95,0,14,.35,.8,.05))
def look(o,loc,t):o.location=loc;o.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def sun(d,e,c,ang=.02):l=D.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=ang;o=D.objects.new('s',l);bpy.context.scene.collection.objects.link(o);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();return o
def area(loc,t,e,s,c):l=D.lights.new('a','AREA');l.energy=e;l.size=s;l.color=c;o=D.objects.new('a',l);bpy.context.scene.collection.objects.link(o);look(o,loc,t);return o
def shoot(out,W,H,SM,loc,t,ln,exp=.2,dof=None,alpha=0,gpu=0):
    sc=bpy.context.scene;c=D.cameras.new('c');c.lens=ln;c.clip_end=20000;o=D.objects.new('c',c);sc.collection.objects.link(o);look(o,loc,t);sc.camera=o
    if dof:c.dof.use_dof=True;c.dof.focus_distance=dof[0];c.dof.aperture_fstop=dof[1]
    sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.film_transparent=bool(alpha);sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=exp;sc.render.filepath=out;bpy.ops.render.render(write_still=True)
def sky(c,s):w=D.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=s;return w
