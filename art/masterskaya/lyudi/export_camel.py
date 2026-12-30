# camel in the format of src/model/host.json: same 32 bones, same 24 steps as the horse, three finenesses, colour by vertex
import bpy,pickle,numpy as np,base64,json,sys,math
from scipy.spatial import cKDTree
import camel as CM
R=CM.R;nm=R['hnm'];nb=len(nm)
def warp(P):
    x,y,z=P.T;lo=np.minimum(z,7.6);z2=lo*1.5+np.maximum(z-7.6,0);leg=np.clip((8.2-z)/2.5,0,1);x2=x*(1-.10*leg)*.92
    z2=z2-np.clip((y-3)/7,0,1)**1.3*1.3*np.clip((z-8)/5,0,1);z2+=np.clip((y-1)/6,0,1)*.9*np.clip((11-z)/3,0,1)*np.clip((z-7)/1.5,0,1);return np.stack([x2,y*.98,z2],1)
bpy.ops.wm.read_factory_settings(use_empty=True)
R['rest']=np.array([[np.eye(4)]*nb]);o,h=CM.camel_mesh('rest',0,0.,.13)
keep=np.isin(R['hp'],[R['hn'].index('hbody'),R['hn'].index('hoof')]);W0=R['hW'][keep].copy();NK=[nm.index(b) for b in('Neck1','Neck2','Neck3','Head','Jaw','Ear_L','Ear_R')];body=W0[:,NK].sum(1)<.12
src=warp(R['hP'][keep][body]);W0=W0[body];W0[:,NK]=0;W0/=W0.sum(1,keepdims=True);tr=cKDTree(src)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def weights(V):
    d,q=tr.query(V,k=8);w=1/(d+.08)**2;w/=w.sum(1,keepdims=True);W=(W0[q]*w[...,None]).sum(1);y,z=V[:,1],V[:,2]
    n=sm(-5.0,-7.6,y)*sm(11.,13.,z);n1=1-sm(-8.2,-10.6,y);hd=sm(19.6,20.9,z);n3=sm(16.2,18.6,z)*(1-hd);N=np.zeros_like(W);ch=nm.index('Chest');W=W*(1-n)[:,None];rest=(1-n1)*(1-hd)-n3*(1-n1);N[:,nm.index('Neck1')]=n1;N[:,nm.index('Neck2')]=np.clip(rest,0,1);N[:,nm.index('Neck3')]=n3*(1-n1);N[:,nm.index('Head')]=hd*(1-n1);N/=np.maximum(N.sum(1,keepdims=True),1e-6);return W+N*n[:,None]
# the steps: each bone's own movement carried over to the stretched body by the best rigid fit
HP=R['hP'][keep][body]
def clip(c):
    out=np.zeros((24,nb,3,4))
    for f in range(24):
        Q=warp(np.einsum('vb,bij,vj->vi',W0,R[c][f][:,:3],np.c_[HP,np.ones(len(HP))]))
        for b in range(nb):
            w=W0[:,b];s=w>.45
            if s.sum()<12:continue
            a,b2,ww=src[s],Q[s],w[s][:,None];ca,cb=(a*ww).sum(0)/ww.sum(),(b2*ww).sum(0)/ww.sum();U,_,Vt=np.linalg.svd(((a-ca)*ww).T@(b2-cb));D_=np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))]);Rm=Vt.T@D_@U.T;out[f,b,:,:3]=Rm;out[f,b,:,3]=cb-Rm@ca
        ch=out[f,nm.index('Chest')];done=[b for b in range(nb) if np.abs(out[f,b]).sum()>0]
        def turn(M,p,deg):
            a=math.radians(deg);Rx=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);T=np.eye(4);T[:3,:3]=Rx;T[:3,3]=np.array(p)-Rx@np.array(p);return (np.vstack([M,[0,0,0,1]])@T)[:3]
        k=math.sin(4*math.pi*f/24)*(1 if c!='idle' else .25);N1=turn(ch,(0,-5.5,15.5),1.6*k);N2=turn(N1,(0,-10.8,15.2),2.0*k);N3=turn(N2,(0,-13,18.2),-1.5*k);Hd=turn(N3,(0,-13.5,20.9),-2.6*k)
        for n_,M in(('Neck1',N1),('Neck2',N2),('Neck3',N3),('Head',Hd),('Jaw',Hd),('Ear_L',Hd),('Ear_R',Hd)):out[f,nm.index(n_)]=M
        for b in range(nb):
            if np.abs(out[f,b]).sum()==0:out[f,b]=ch
    return out
C=np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1.]]);Ci=np.linalg.inv(C)
clips={'cw':clip('walk'),'cs':clip('idle'),'ct':clip('trot')}
def noise(P,s=1.6):
    r=np.random.RandomState(4);v=np.zeros(len(P))
    for o_ in range(4):
        for _ in range(6):k=r.randn(3)*s*2**o_;v+=np.sin(P@k+r.rand()*6.28)*.6**o_/6
    return v
def colour(V,N):
    z=V[:,2]/22;b=np.interp(z,[0,.12,.45,.70,.86,1],[.60,1.08,1.12,.95,.62,.46]);b=b*(1+.35*noise(V))*(.80+.20*np.clip(N[:,2]*.5+.6,0,1));c=np.clip(b,0.05,1.25)[:,None]*np.array([.80,.72,.64]);return np.clip(c*255,0,255).astype(np.uint8)
b64=lambda a:base64.b64encode(a.tobytes()).decode()
def pack(ob):
    ob.data.calc_loop_triangles();n=len(ob.data.vertices);V=np.empty(n*3);ob.data.vertices.foreach_get('co',V);V=V.reshape(-1,3);N=np.empty(n*3);ob.data.vertices.foreach_get('normal',N);N=N.reshape(-1,3);I=np.empty(len(ob.data.loop_triangles)*3,int);ob.data.loop_triangles.foreach_get('vertices',I)
    W=weights(V);o_=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o_,1);w/=w.sum(1,keepdims=True);wq=np.round(w*255).astype(int);wq[:,0]+=255-wq.sum(1);Q=(np.c_[V,np.ones(n)]@C.T)[:,:3];Nn=N@C[:3,:3].T
    return dict(nv=n,pos=b64(Q.astype(np.float32)),nor=b64((np.clip(Nn,-1,1)*127).astype(np.int8)),idx=b64(I.astype(np.uint16)),si=b64(o_.astype(np.uint8)),sw=b64(wq.astype(np.uint8)),part=b64(np.zeros(n,np.uint8)),col=b64(colour(V,N))),len(I)//3,(V,W)
base=len(o.data.polygons)*2;L=[]
for t in(9000,2600,750):
    q=o.copy();q.data=o.data.copy();bpy.context.scene.collection.objects.link(q);bpy.context.view_layer.objects.active=q;m=q.modifiers.new('d','DECIMATE');m.ratio=t/base;bpy.ops.object.modifier_apply(modifier='d');L.append(pack(q));print('fineness',t,'triangles',L[-1][1],'vertices',L[-1][0]['nv'])
J=L[0][0];J.update(nb=nb,nf=24,clips=list(clips),names=['cbody'],anim=b64(np.concatenate([np.array([(C@np.vstack([m_,[0,0,0,1]])@Ci)[:3] for fr in c for m_ in fr]) for c in clips.values()]).astype(np.float32)),lod=[L[1][0],L[2][0]],
  points=dict(halter=[0,round(20.9-.9,2),round(13.5+2.3,2)],tail=[0,18.6,-5.4],seat=[0,21.2,-1.0],loadL=[4.2,14.9,-1.0],loadR=[-4.2,14.9,-1.0]))
fw=clips['cw'];
# length of a step on the ground
V,W=L[0][2];s=V[:,2]<.5;pf=[np.einsum('vb,bij,vj->vi',W[s],fw[f],np.c_[V[s],np.ones(s.sum())]) for f in range(24)];vel=[np.median((pf[(f+1)%24]-pf[f])[(pf[f][:,2]<.45)&(pf[(f+1)%24][:,2]<.45),1]) for f in range(24)];J['stride']=round(float(abs(np.nanmedian(vel))*24),2);print('stride',J['stride'])
json.dump(J,open('camel.json','w'));import os;print('KB',os.path.getsize('camel.json')//1024)
np.savez('camel_chk.npz',**{f'V{i}':L[i][2][0] for i in range(3)},**{f'W{i}':L[i][2][1] for i in range(3)},walk=clips['cw'],**{f'I{i}':np.frombuffer(base64.b64decode(L[i][0]['idx']),np.uint16).reshape(-1,3) for i in range(3)})
# proof: three finenesses at different steps
for x in list(bpy.data.objects):bpy.data.objects.remove(x)
sc=bpy.context.scene
for i,(l,f) in enumerate(((0,0),(0,8),(0,16),(1,8),(2,8))):
    V,W=L[l][2];I=np.frombuffer(base64.b64decode(L[l][0]['idx']),np.uint16).reshape(-1,3);P=np.einsum('vb,bij,vj->vi',W,clips['cw'][f],np.c_[V,np.ones(len(V))]);me=bpy.data.meshes.new('m');me.from_pydata(P.tolist(),[],I.tolist());q=bpy.data.objects.new('m',me);sc.collection.objects.link(q);q.location=(i*4,i*32,0);me.polygons.foreach_set('use_smooth',[True]*len(I))
    c=np.frombuffer(base64.b64decode(L[l][0]['col']),np.uint8).reshape(-1,3)/255;a=me.color_attributes.new('C','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[c**2.2*[1.1,.85,.6],np.ones(len(c))].ravel().astype(np.float32));m=bpy.data.materials.new('m');m.use_nodes=True;v=m.node_tree.nodes.new('ShaderNodeVertexColor');v.layer_name='C';m.node_tree.links.new(v.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs[0]);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1;me.materials.append(m)
from mathutils import Vector
l=bpy.data.lights.new('s','SUN');l.energy=4;x=bpy.data.objects.new('s',l);sc.collection.objects.link(x);x.rotation_euler=Vector((-1,.5,-1)).to_track_quat('-Z','Y').to_euler();w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.7,1)
c=bpy.data.cameras.new('c');c.lens=58;q=bpy.data.objects.new('c',c);sc.collection.objects.link(q);q.location=(255,62,20);q.rotation_euler=(Vector((0,62,11))-Vector((255,62,20))).to_track_quat('-Z','Y').to_euler();sc.camera=q;sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=True;sc.render.resolution_x=1600;sc.render.resolution_y=300;sc.render.filepath='camel_check.png';bpy.ops.render.render(write_still=True)
