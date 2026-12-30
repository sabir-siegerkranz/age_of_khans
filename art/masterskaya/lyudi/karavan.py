from lib import *
from lib import camel as mk
import sys
W,H,SM=map(int,sys.argv[1:4]);out=sys.argv[4];rnd=random.Random(7);reset()
yaw=1.02;d=np.array([math.sin(yaw),-math.cos(yaw)]);n=np.array([math.cos(yaw),math.sin(yaw)])
def path(s):  # the road bends away behind
    b=max(0,-s-20);return d*s+n*(b**1.55*.018),yaw-0.0-min(.55,b*.0042)
def at(s,o=0):p,y=path(s);q=np.array([math.cos(y),math.sin(y)]);return p+q*o,y
R1=dict(grey=(.78,.75,.70));BAY=dict(mul=1.15);DK=dict(mul=.55);GR=dict(grey=(.30,.29,.28))
def put(O,s,o,dy=0,sc=1):p,y=at(s,o);return group(O,p[0],p[1],y+dy,0,sc),p,y+dy
# head: a guard, the merchant on his grey horse
put(rider(.15,1,3,GR,coatc='#5a261f',acc='#c99a3a',hatc='#241c16',hatk=1.12,gun=1),66,-5,-.06)
put(rider(.55,1,1,R1,coatc='#27466e',acc='#d8b45a',hat='turban',arms=0,gaz=0,hair=2,sash='#9a6a1c',skirt=1.12,build=1.12),47,6,.05)
L=[]
# drover on foot with the first camel
a,w=walker(.12,4,'lead',coatc='#6b5338',acc='#8a7a55',hatc='#4a3826',hatk=.7,arms=0,gaz=0,hair=1,beard=0,sash='#5b4a30',skirt=.62)
_,p,y=put(a,31,-1);prev=world(p[0],p[1],y,w)
loads=[0,1,3,2,1,0];tones=[0,2,1,3,0,2];frs=[3,15,9,21,6,12]
for i in range(6):
    s=10-i*34;O,h,bk=mk(frs[i],tones[i],loads[i],i+1,[.3,-.4,0,.5,-.2,0][i]);sc=[1,.97,1.03,.95,1,.96][i];g,p,y=put(O,s,rnd.uniform(-1,1),0,sc);rope(prev,world(p[0],p[1],y,h,0,sc),2.6 if i else 1.4);prev=world(p[0],p[1],y,bk,0,sc)
    if i==2: # a boy up on the load
        m=man(seat(ride(.3),np.array(R_walk[9])),2,coatc='#7a6a52',acc='#7d1f1a',hatc='#2a201a',hatk=.62,arms=0,gaz=0,beard=0,sash='#7d1f1a',skirt=.7);group([m],p[0]+0,p[1]+0,y,7.4,.88)
a,w=walker(.62,0,'swing',coatc='#3d3a2c',acc='#7a6a4a',hatc='#2a221c',arms=1,gaz=0,sash='#6b2a22',skirt=.8);put(a,-6,-10,.04)
a,w=walker(.3,5,'staff',coatc='#77695a',acc='#6b4a2a',hat='turban',hatc='#8f7f60',arms=0,gaz=0,hair=5,sash='#4a3a28',skirt=1.05);_,p,y=put(a,-58,-9);tube([world(p[0],p[1],y,(w[0],w[1],0)),world(p[0],p[1],y,(w[0]-.2,w[1]+.3,w[2]+3.2))],.16,pm('packwood','#5b3b20',.7,0,4,.35,.4))
a,w=walker(.8,2,'talk',coatc='#5a4a38',acc='#7d1f1a',hatc='#3a2c20',hatk=.7,arms=0,gaz=0,beard=0,skirt=.66,sash='#7d1f1a');put(a,-90,9,.2)
put(rider(.7,1,2,BAY,coatc='#4a3022',acc='#a3202c',hatc='#1a1512',gun=1),-205,7);put(rider(.2,1,5,DK,coatc='#2f2a28',acc='#8a6a3a',hatc='#5b5247',burka=1,hatk=1.2,hair=3),-24,17,.05)
# land
gm=D.materials.new('land');gm.use_nodes=True;t=gm.node_tree;b=t.nodes['Principled BSDF'];K=t.links.new;b.inputs['Roughness'].default_value=1
N=420;ext=420;gx=np.linspace(-420,300,N);gy=np.linspace(-260,460,N);X_,Y_=np.meshgrid(gx,gy,indexing='ij')
from scipy.ndimage import gaussian_filter as gf
rs=np.random.RandomState(3);f=lambda s:(lambda a:(a-a.mean())/a.std())(gf(rs.randn(N,N),s,mode='wrap'))
ss_=np.linspace(-420,120,700);pp=np.array([path(s)[0] for s in ss_]);from scipy.spatial import cKDTree as KD
dist=KD(pp).query(np.stack([X_.ravel(),Y_.ravel()],1))[0].reshape(N,N)
near_=X_*n[0]+Y_*n[1]<path(-40)[0]@n;off=np.clip((dist-12)/40,0,1)*np.where(near_,.22,1);Z_=(f(26)*5+f(9)*1.2)*off+f(2)*.10+f(1)*.05-.25*np.exp(-((dist-4)/1.6)**2)+np.clip((Y_-120)/340,0,1)**2*60*off
V=np.stack([X_,Y_,Z_],-1).reshape(-1,3);ix_=np.arange(N*N).reshape(N,N);F_=np.stack([ix_[:-1,:-1],ix_[1:,:-1],ix_[1:,1:],ix_[:-1,1:]],-1).reshape(-1,4)
me=D.meshes.new('land');me.from_pydata(V.tolist(),[],F_.tolist());o=D.objects.new('land',me);bpy.context.scene.collection.objects.link(o);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(gm)
road=np.exp(-(dist/11)**4)*(.75+.2*f(3));dry=np.clip(.5+.28*f(14)+.18*f(3),0,1)
col=np.array(lin('#6f6a34'))*(1-dry[...,None])+np.array(lin('#a68a4c'))*dry[...,None];col=col*(1-np.clip(road,0,1)[...,None])+np.array(lin('#b89a6c'))*np.clip(road,0,1)[...,None];col*=(1+.10*f(1))[...,None]
ca=me.color_attributes.new('Col','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.c_[np.clip(col,0,1).reshape(-1,3),np.ones(N*N)].ravel().astype(np.float32));at_=t.nodes.new('ShaderNodeVertexColor');at_.layer_name='Col';K(at_.outputs[0],b.inputs['Base Color'])
nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.5;nz.inputs['Detail'].default_value=10;co=t.nodes.new('ShaderNodeTexCoord');K(co.outputs['Object'],nz.inputs['Vector']);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.4;K(nz.outputs[0],bp.inputs['Height']);K(bp.outputs[0],b.inputs['Normal'])
zi=lambda x,y:Z_[np.clip(int((x+420)/720*(N-1)),0,N-1),np.clip(int((y+260)/720*(N-1)),0,N-1)]
# grass in tufts, stones, thistles
def tuft(k,c):
    v=[];ff=[];q=random.Random(k)
    for i in range(26):
        a=q.uniform(0,6.28);r=q.uniform(0,.9);x,y_=r*math.cos(a),r*math.sin(a);h=q.uniform(.9,2.6);lx,ly=q.gauss(0,.45),q.gauss(0,.45);w=.05;j=len(v);v+=[(x-w*math.sin(a),y_+w*math.cos(a),-.1),(x+w*math.sin(a),y_-w*math.cos(a),-.1),(x+lx*.4,y_+ly*.4,h*.6),(x+lx,y_+ly,h)];ff+=[(j,j+1,j+2),(j+1,j+3,j+2)]
    m=D.meshes.new('t');m.from_pydata(v,[],ff);m.materials.append(pm('grass'+c,c,1,0,.6,.35,0));return m
T=[tuft(1,'#8f8240'),tuft(2,'#b49a58'),tuft(3,'#6d7032')]
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);st=bpy.context.object;tx=D.textures.new('st','CLOUDS');tx.noise_scale=.9;q=st.modifiers.new('d','DISPLACE');q.texture=tx;q.strength=.7;bpy.ops.object.modifier_apply(modifier='d');link(st,pm('stone','#8a8174',.95,0,2,.3,.6));bpy.ops.object.shade_smooth();st.location=(0,0,-60)
kd=KD(pp);col_=bpy.context.scene.collection
for i in range(9000):
    x=rnd.uniform(-330,200);y=rnd.uniform(-190,240)
    dd=kd.query((x,y))[0]
    if dd<11+rnd.random()*7:continue
    o=D.objects.new('g',rnd.choice(T));col_.objects.link(o);o.location=(x,y,zi(x,y));o.rotation_euler=(0,0,rnd.uniform(0,6));s=rnd.uniform(.5,1.35);o.scale=(s,s,s)
for i in range(420):
    x=rnd.uniform(-330,200);y=rnd.uniform(-190,260);dd=kd.query((x,y))[0]
    if dd<9:continue
    o=D.objects.new('s',st.data);col_.objects.link(o);s=rnd.uniform(.15,.7)*(1 if rnd.random()<.94 else 4);o.location=(x,y,zi(x,y));o.rotation_euler=(rnd.uniform(0,6),rnd.uniform(0,6),rnd.uniform(0,6));o.scale=(s*1.3,s,s*.7)
# mountains in the haze
def ridge(y,h,seed,c,haze,hz,x0=-3200,x1=3200,rough=1.,sm_=1):
    r=np.random.RandomState(seed);n1,n2=700,60;u=np.linspace(0,1,n1);prof=np.zeros(n1)
    for o_ in range(1,9):prof+=np.abs(np.interp(u*(3*2**o_*.6),np.arange(400),r.randn(400)))*rough**o_*.62**o_*2
    prof=gf(prof,sm_);prof=prof/prof.max();XX=np.linspace(x0,x1,n1);v=[];
    det=gf(r.randn(n1,n2),(1.2,1.2))*6*.06*h+gf(r.randn(n1,n2),(5,4))*20*.03*h
    for j in range(n2):
        k=j/(n2-1);v.append(np.stack([XX,np.full(n1,y)-(1-k)*h*2.2,h*prof*k**1.25+det[:,j]*k*(1-k)*3-40*(1-k)],1))
    V=np.concatenate(v);ii=np.arange(n1*n2).reshape(n2,n1);F=np.stack([ii[:-1,:-1],ii[:-1,1:],ii[1:,1:],ii[1:,:-1]],-1).reshape(-1,4);me=D.meshes.new('r');me.from_pydata(V.tolist(),[],F.tolist());o=D.objects.new('r',me);col_.objects.link(o);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    m=D.materials.new('r');m.use_nodes=True;t=m.node_tree;K=t.links.new;out_=t.nodes['Material Output'];df=t.nodes.new('ShaderNodeBsdfDiffuse');df.inputs[0].default_value=(*lin(c),1);em=t.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*lin(haze),1);em.inputs[1].default_value=.85;mx=t.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=hz;K(df.outputs[0],mx.inputs[1]);K(em.outputs[0],mx.inputs[2]);K(mx.outputs[0],out_.inputs[0]);me.materials.append(m)
ridge(620,120,4,'#6b6a3c','#d8a878',.22);ridge(1300,300,9,'#5a6048','#dcb08a',.50);ridge(2500,640,14,'#7a7a80','#d9b6a2',.70,rough=.86,sm_=3);ridge(4200,980,23,'#c9c4c4','#e2c0b0',.74,-5200,5200,rough=.80,sm_=5)
# light: the sun low, behind the left shoulder of the caravan
sun((.86,.16,-.34),8.2,(1,.63,.33),.012);area((60,-230,90),(-30,0,8),170000,90,(.60,.70,1))
w=sky((.5,.6,.8),1);t=w.node_tree;K=t.links.new;b=t.nodes['Background'];tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');K(tc.outputs['Generated'],sp.inputs[0]);r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp;e.elements[0].position=0;e.elements[0].color=(*lin('#eab98a'),1);e.elements[1].position=1;e.elements[1].color=(*lin('#4f79ad'),1)
for p,c in((.07,'#f0c493'),(.18,'#d9b9a0'),(.36,'#92a3b8')):x=e.elements.new(p);x.color=(*lin(c),1)
K(sp.outputs[2],r.inputs[0]);nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=8;mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,5.5);K(tc.outputs['Generated'],mp.inputs[0]);K(mp.outputs[0],nz.inputs['Vector']);cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.50;cr.color_ramp.elements[1].position=.72;K(nz.outputs[0],cr.inputs[0]);mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';K(cr.outputs[0],mx.inputs[0]);K(r.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*lin('#f7d9b4'),1);K(mx.outputs[2],b.inputs[0]);b.inputs[1].default_value=.8
# dust that hangs in the light
if len(sys.argv)<6 or sys.argv[5]!='nodust':
    m=D.materials.new('dust');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o_=t.nodes.new('ShaderNodeOutputMaterial');v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs['Color'].default_value=(1,.86,.68,1);v.inputs['Anisotropy'].default_value=.35;K=t.links.new;K(v.outputs[0],o_.inputs['Volume']);co=t.nodes.new('ShaderNodeTexCoord');sx=t.nodes.new('ShaderNodeSeparateXYZ');K(co.outputs['Object'],sx.inputs[0])
    def ma(op,a,b=None):
        x=t.nodes.new('ShaderNodeMath');x.operation=op;x.use_clamp=op=='SUBTRACT'
        for i,q_ in enumerate((a,b)):
            if q_ is None:continue
            if isinstance(q_,(int,float)):x.inputs[i].default_value=q_
            else:K(q_,x.inputs[i])
        return x.outputs[0]
    fx=ma('SUBTRACT',1,ma('POWER',ma('ABSOLUTE',sx.outputs[0]),4));fy=ma('SUBTRACT',1,ma('POWER',ma('ABSOLUTE',sx.outputs[1]),2));fz=ma('POWER',ma('SUBTRACT',.5,ma('MULTIPLY',sx.outputs[2],.5)),1.6);nn=t.nodes.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=.05;nn.inputs['Detail'].default_value=4;ge=t.nodes.new('ShaderNodeNewGeometry');K(ge.outputs['Position'],nn.inputs['Vector']);nf=ma('SUBTRACT',ma('MULTIPLY',nn.outputs[0],2.6),.85)
    K(ma('MULTIPLY',ma('MULTIPLY',ma('MULTIPLY',fx,fy),ma('MULTIPLY',fz,nf)),.0075),v.inputs['Density'])
    p0,y0=at(-70);bpy.ops.mesh.primitive_cube_add(size=2,location=(p0[0],p0[1],4));q=bpy.context.object;q.scale=(190,26,6.5);q.rotation_euler=(0,0,y0-math.pi/2+.0);link(q,m)
cam={'pan':((14,-150,9.5),(6,6,17.5),34),'wide':((40,-190,30),(-30,10,16),38),'near':((78,-74,13.5),(26,-6,14.5),60),'men':((70,-78,14),(27,-13,14.2),70),'map':((-20,-175,205),(-32,14,0),50),'camel':((-2,-66,13),(-24,12,13.6),52)}[sys.argv[6] if len(sys.argv)>6 else 'pan']
shoot(out,W,H,SM,*cam,exp=.12,dof=None)
