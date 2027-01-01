import sys,math,time; sys.path.insert(0,'.')
import numpy as np,bpy
from mathutils.bvhtree import BVHTree
from mh import *; import khan, hats, shlem
bpy.ops.wm.read_factory_settings(use_empty=True)
class M: pass
m=M(); m.sc=bpy.context.scene; m.C=dict(dress=dict(k='mail')); m.rng=np.random.default_rng(1); m.hat_top=0
m.mat=lambda *a,**k: khan.Man.mat(m,*a,**k); khan.Man.set_pose(m,-18,-3,1.5)
m.ez,m.nz,m.mz=8.08,7.62,7.30; m.hrx,m.hry,m.hcy=.80,.98,-.05
def ell(c,r,n=48):
    V=[];F=[]
    for j in range(n+1):
        for i in range(n): t=math.pi*j/n; a=2*math.pi*i/n; V.append((c[0]+r[0]*math.sin(t)*math.cos(a),c[1]+r[1]*math.sin(t)*math.sin(a),c[2]+r[2]*math.cos(t)))
    for j in range(n):
        for i in range(n): F.append([j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n])
    return V,F
V1,F1=ell((0,-.05,8.1),(.78,.95,1.15)); V2,F2=ell((0,-1.0,7.72),(.14,.22,.30)); V3,F3=ell((0,.05,6.6),(.52,.55,1.2))
V=V1+V2+V3; F=F1+[[i+len(V1) for i in f] for f in F2]+[[i+len(V1)+len(V2) for i in f] for f in F3]; m.bvh=BVHTree.FromPolygons(V,F)
Vc,Fc=ell((0,.1,5.0),(2.3,1.05,1.45)); o,_=mesh('coat',np.array(Vc),Fc); mesh('golova',m.pose(np.array(V),True),F)
hz=8.62; 
st=m.mat('s',(.5,.5,.5)); ob,hp=hats.lathe(m,'bowl',[(.02,0),(.03,.1),(.0,.45),(-.14,.78),(-.42,1.0),(-.72,1.1),(-.79,1.12)],hz,math.radians(-8)); m.obod=hp
t=time.time(); shlem.shlem(m); print('сек %.1f'%(time.time()-t),{o.name:len(o.data.polygons) for o in m.sc.objects if o.type=='MESH'})
# свой растр: ортографический вид спереди и чуть сбоку
from PIL import Image
def vid(yaw,fn):
    W,H=900,1000; zb=np.full((H,W),1e9); im=np.zeros((H,W,3))+.16; ca,sa=math.cos(yaw),math.sin(yaw); dg=bpy.context.evaluated_depsgraph_get(); col=dict(coat=(.3,.12,.12),golova=(.75,.55,.42),bowl=(.5,.5,.52),barmica=(.72,.72,.7),kolchuga=(.6,.6,.58),kaima=(.8,.6,.2),kaima2=(.8,.6,.2),podbarm=(.05,.05,.05),nanosnik=(.85,.85,.85),b=(.8,.6,.2),t=(.8,.6,.2))
    for o in m.sc.objects:
        e=o.evaluated_get(dg)
        me=e.to_mesh(); n=len(me.vertices); v=np.zeros(n*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); me.calc_loop_triangles(); t=np.zeros(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('vertices',t); t=t.reshape(-1,3)
        x=v[:,0]*ca-v[:,1]*sa; y=v[:,0]*sa+v[:,1]*ca; u=W/2+x*200; w=H-(v[:,2]-4.9)*200; T=np.stack([u,w,y],1)[t]; nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9
        c=np.array(col.get(o.name.split('.')[0],(.9,.1,.9)))
        for (q,nr) in zip(T,nn):
            x0,x1=int(max(0,q[:,0].min())),int(min(W-1,q[:,0].max()+1)); y0_,y1=int(max(0,q[:,1].min())),int(min(H-1,q[:,1].max()+1))
            if x0>=x1 or y0_>=y1: continue
            X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0_,y1+1)); d=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
            if abs(d)<1e-9: continue
            a=((q[1,1]-q[2,1])*(X-q[2,0])+(q[2,0]-q[1,0])*(Y-q[2,1]))/d; b=((q[2,1]-q[0,1])*(X-q[2,0])+(q[0,0]-q[2,0])*(Y-q[2,1]))/d; g=1-a-b; z=a*q[0,2]+b*q[1,2]+g*q[2,2]; k=(a>=-.02)&(b>=-.02)&(g>=-.02)&(z<zb[Y,X]); zb[Y[k],X[k]]=z[k]; im[Y[k],X[k]]=c*(.25+.75*abs(nr@np.array([-.4,-.5,-.77])))
    Image.fromarray((np.clip(im,0,1)**.6*255).astype('uint8')).save(fn)
vid(0,sys.argv[1]+'/b0.png')
