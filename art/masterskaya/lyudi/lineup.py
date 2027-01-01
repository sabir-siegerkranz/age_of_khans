from lib import *
from lib import camel as mk
import sys
W,H,SM=map(int,sys.argv[1:4]);reset();yaw=.55
def flag(p,yaw_):
    tube([p,(p[0],p[1],p[2]+23.5)],.17,pm('packwood','#5b3b20',.7,0,4,.35,.4));m=D.materials.new('fl');m.use_nodes=True;t=m.node_tree;i=t.nodes.new('ShaderNodeTexImage');i.image=D.images.load(HERE+'data/flag.png');t.links.new(i.outputs[0],t.nodes['Principled BSDF'].inputs[0]);t.nodes['Principled BSDF'].inputs['Roughness'].default_value=.8;t.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.4
    n1,n2=40,30;v=[];u=[]
    for a in range(n1):
        for b in range(n2):
            s,q=a/(n1-1),b/(n2-1);wv=math.sin(s*7+q*1.5)*.9*s;v.append((p[0]+.2+s*9.5,p[1]+wv,p[2]+23.1-q*8.6-s*s*1.4));u.append((s,1-q))
    f=[(a*n2+b,a*n2+b+1,(a+1)*n2+b+1,(a+1)*n2+b) for a in range(n1-1) for b in range(n2-1)];me=D.meshes.new('f');me.from_pydata(v,[],f);l=me.uv_layers.new();[setattr(l.data[i],'uv',u[x.vertex_index]) for i,x in enumerate(me.loops)];me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(f));o=D.objects.new('f',me);bpy.context.scene.collection.objects.link(o)
x=-72
group(rider(0,0,3,dict(grey=(.78,.75,.70),),coatc='#5e1219',acc='#d0a040',hatc='#8f897f',hatk=1.12),x,0,yaw)
O=rider(0,0,0,dict(mul=.62),hand='up',coatc='#24344f',acc='#a3202c',hatc='#1a1512');group(O,x+23,3,yaw);M=seat(ride(0,'up'),hidle[0]);w=(M[ix['handR']]@np.r_[hr[ix['handR']]+np.array([-.3,-.5,-.5]),1])[:3];q=world(x+23,3,yaw,(w[0],w[1],w[2]-6));flag((q[0],q[1],q[2]),yaw)
a,w=stander(0,1,'gun',coatc='#4a3022',hatc='#1a1512',hair=1);group(a,x+42,-1,yaw)
a,w=stander(0,5,'belt',coatc='#2f2a28',acc='#8a6a3a',burka=1,hatk=1.25,hatc='#5b5247',hair=3);group(a,x+54.5,0,yaw)
a,w=stander(0,2,'talk',coatc='#27466e',acc='#d8b45a',hat='turban',arms=0,gaz=0,hair=2,sash='#9a6a1c',skirt=1.14,build=1.14);group(a,x+68,-1,yaw)
a,w=stander(0,4,'halter',coatc='#6b5338',acc='#8a7a55',hatc='#4a3826',hatk=.7,arms=0,gaz=0,hair=1,beard=0,sash='#5b4a30',skirt=.62,tall=.95);group(a,x+121,-6,yaw+.2);rp=world(x+121,-6,yaw+.2,(w[0],w[1],w[2]*.95))
O,hh,bk=mk(3,0,0,1);group(O,x+93,6,.95);rope(world(x+93,6,.95,hh),rp,1.6)
a,w=stander(0,3,'staff',coatc='#77695a',acc='#6b4a2a',hat='turban',hatc='#8f7f60',arms=0,gaz=0,hair=5,sash='#4a3a28',skirt=1.05);group(a,x+134,-3,yaw-.4);z=world(x+134,-3,yaw-.4,w);tube([(z[0],z[1],0),(z[0],z[1],z[2]+3.4)],.16,pm('packwood','#5b3b20',.7,0,4,.35,.4))
a,w=stander(0,1,'belt',coatc='#7a6a52',acc='#a3202c',hatc='#3a2c20',hatk=.7,arms=0,gaz=0,beard=0,hair=1,skirt=.7);group(a,x+146,-3,yaw-.4,0,.8)
g=pm('ground','#7d6743',1,0,.12,.18,.7,.6);bpy.ops.mesh.primitive_plane_add(size=1600);link(bpy.context.object,g)
sun((.80,.62,-.60),6.2,(1,.70,.42));area((40,-170,80),(0,0,10),150000,80,(.55,.68,1));sky((.17,.16,.17),1)
shoot(HERE+'lineup.png',W,H,SM,(1,-205,34),(1,2,19),46,.35)
