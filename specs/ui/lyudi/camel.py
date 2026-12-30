import bpy,pickle,numpy as np,sys,math
import os;HERE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'');sys.path.insert(0,HERE)
from sdf import solid
R=pickle.load(open(HERE+'data/rig.pkl','rb'))
def skin(M,W,P):return np.einsum('vb,bij,vj->vi',W,M[:,:3],np.c_[P,np.ones(len(P))])
def camel_mesh(clip='walk',fr=0,neck=0.,vox=.13):
    """horse body in its step, stretched to a camel; neck, head and hump added; one skin over all"""
    keep=np.isin(R['hp'],[R['hn'].index('hbody'),R['hn'].index('hoof')]);nm=R['hnm']
    P=skin(R[clip][fr],R['hW'],R['hP']);W=R['hW']
    nk=W[:,[nm.index(b) for b in('Neck1','Neck2','Neck3','Head','Jaw','Ear_L','Ear_R')]].sum(1);tl=W[:,[nm.index(f'Tail{i}') for i in range(1,6)]].sum(1)
    t=np.clip((nk-.12)/.5,0,1)[:,None];P=P*(1-t)+np.array([0,-4.6,12.2])*t+(P-P.mean(0))*t*.12
    x,y,z=P.T
    lo=np.minimum(z,7.6);z2=lo*1.5+np.maximum(z-7.6,0)*1.0
    leg=np.clip((8.2-z)/2.5,0,1);x2=x*(1-.10*leg)*.92
    # belly drawn up behind, the back sloping to the croup
    z2=z2-np.clip((y-3)/7,0,1)**1.3*1.3*np.clip((z-8)/5,0,1);z2+=np.clip((y-1)/6,0,1)*.9*np.clip((11-z)/3,0,1)*np.clip((z-7)/1.5,0,1)
    P=np.stack([x2,y*.98,z2],1)
    I=R['hI'][keep[R['hI']].all(1)]
    bob=neck
    nkp=[(0,-4.4,16.2),(0,-6.9,14.9),(0,-9.6,14.7),(0,-11.9,15.9),(0,-13.1,18.2+bob*.3),(0,-13.5,20.9+bob)];r=[2.5,2.05,1.68,1.42,1.2,1.02]
    pr=[(nkp[i],nkp[i+1],r[i],r[i+1],.9,(.82,1,1)) for i in range(5)]
    h=np.array(nkp[-1])
    q=lambda a,b,r1,r2,k=.35,sc=(1,1,1):(tuple(h+a),tuple(h+b),r1,r2,k,sc)
    pr+=[q((0,.15,.35),(0,-1.1,.75),1.0,.9,.5),q((0,-1.0,.65),(0,-3.0,-.05),.86,.60,.5,(.86,1,1)),q((0,-2.9,.0),(0,-3.55,-.35),.60,.50,.3,(1.05,1,1)),q((0,-3.3,-.55),(0,-3.6,-.75),.38,.32,.2),q((0,-.6,-.15),(0,-2.7,-.75),.62,.36,.4),q((.62,-1.0,1.05),(.55,-1.6,.95),.26,.2,.2),q((-.62,-1.0,1.05),(-.55,-1.6,.95),.26,.2,.2)]
    for s in(-1,1):pr+=[q((s*.62,.35,1.05),(s*1.05,.75,1.55),.30,.17,.15),q((s*.30,-3.45,.02),(s*.34,-3.75,-.1),.15,.12,-.12),q((s*.78,-1.35,.72),(s*.80,-1.45,.72),.17,.17,-.1)]
    # hump, withers, wool under the neck
    pr+=[((0,.9,17.4),(0,1.1,21.3),3.1,.75,1.1,(.74,1.25,1)),((0,-3.4,17.4),(0,.2,18.4),2.3,2.4,1.,(.8,1,1)),((0,4.4,17.6),(0,1.6,18.6),2.2,2.4,1.,(.85,1,1)),((0,-8.2,13.4),(0,-11.2,14.2),.8,.7,.8,(.6,1,1)),((0,-12.6,16.2),(0,-13.3,18.6),.7,.5,.8,(.6,1,1))]
    kinds=[('Front',True),('Hind',False)]
    hoof=R['hp']==R['hn'].index('hoof')
    for f in('Front','Hind'):
        for sd in'LR':
            w=R['hW'][:,nm.index(f'{f}_Hoof_{sd}')]>.6;q_=P[hoof&w]
            if len(q_):c_=q_.mean(0);lo_=q_[:,2].min();pr+=[((c_[0],c_[1]+.35,lo_+.42),(c_[0],c_[1]-.65,lo_+.40),.62,.66,.35,(1,1,.62))]
            kn=(R['hW'][:,nm.index(f'{f}_Lower_{sd}')]>.35)&(R['hW'][:,nm.index(f'{f}_Cannon_{sd}')]>.35);k_=P[kn]
            if len(k_):c_=k_.mean(0);pr+=[(tuple(c_+[0,-.12,.35]),tuple(c_+[0,-.12,-.35]),.72,.66,.4)]
    V2,F2=solid(pr,.16,.7)
    bpy.ops.object.select_all(action='DESELECT')
    def ob(n,V,F):
        me=bpy.data.meshes.new(n);me.from_pydata(np.asarray(V,float).tolist(),[],np.asarray(F).tolist());o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o);o.select_set(True);return o
    a=ob('body',P,I);b=ob('neck',V2,F2);bpy.context.view_layer.objects.active=a;bpy.ops.object.join();o=a
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.004);bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m.use_smooth_shade=True;bpy.ops.object.modifier_apply(modifier='r')
    s=o.modifiers.new('s','CORRECTIVE_SMOOTH') if 0 else o.modifiers.new('s','SMOOTH');s.factor=.5;s.iterations=5;bpy.ops.object.modifier_apply(modifier='s')
    # drop loose crumbs: keep the largest island
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT');L=[x for x in bpy.context.selected_objects];L.sort(key=lambda x:-len(x.data.vertices))
    for x in L[1:]:bpy.data.objects.remove(x,do_unlink=True)
    o=L[0];o.name='camel';bpy.context.view_layer.objects.active=o;return o,h
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
    o,h=camel_mesh('walk',int(sys.argv[1]) if len(sys.argv)>1 else 4);print('verts',len(o.data.vertices),[round(x,1) for x in o.dimensions])
    m=bpy.data.materials.new('c');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.42,.27,.14,1);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.95;o.data.materials.append(m)
    bpy.ops.mesh.primitive_plane_add(size=300)
    from mathutils import Vector
    def look(c,loc,t):c.location=loc;c.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    l=bpy.data.lights.new('s','SUN');l.energy=4;x=bpy.data.objects.new('s',l);sc.collection.objects.link(x);look(x,(30,-30,40),(0,0,0))
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.6,.8,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
    c=bpy.data.cameras.new('c');c.lens=60;co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
    sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.use_denoising=True;sc.render.resolution_x=700;sc.render.resolution_y=620
    for i,l in enumerate(((52,-4,14),(34,-42,16))):look(co,l,(0,-3,11));sc.render.filepath=HERE+f'cam{i}.png';bpy.ops.render.render(write_still=True)
