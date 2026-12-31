"""Быстрый черновик без рендера (секунды, не занимает очередь): python bystro.py модуль имена [поворот°] [кадр] -> bystro.png. Только форма и цвет."""
import sys,re,importlib;A=sys.argv;sys.argv=[A[0]]
from lib import *;MOD=importlib.import_module(A[1])
N=A[2].split(',') if len(A)>2 and A[2] else list(MOD.KTO);yaw=float(A[3]) if len(A)>3 else 20;t=float(A[4]) if len(A)>4 else .25
from PIL import Image
cw,ch,cols=300,440,5;rows=-(-len(N)//cols);IM=np.full((rows*ch,min(len(N),cols)*cw,3),(120,104,80),np.uint8)
def rast(V,T,C,W,H,s,cx,cy):
    z=np.full((H,W),1e9);im=np.full((H,W,3),(120,104,80.));P=np.stack([cx+V[:,0]*s,cy-V[:,2]*s,V[:,1]],1);q=V[T];n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;l=np.array([.5,-.62,.6]);n*=np.where(n[:,1]>0,-1,1)[:,None];sh=.42+.62*np.clip(n@l,0,1)
    for k,(a,b,c) in enumerate(P[T]):
        x0,x1=int(max(0,min(a[0],b[0],c[0]))),int(min(W-1,max(a[0],b[0],c[0])+1));y0,y1=int(max(0,min(a[1],b[1],c[1]))),int(min(H-1,max(a[1],b[1],c[1])+1))
        if x1<x0 or y1<y0:continue
        X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-9:continue
        u=((b[1]-c[1])*(X-c[0])+(c[0]-b[0])*(Y-c[1]))/d;v=((c[1]-a[1])*(X-c[0])+(a[0]-c[0])*(Y-c[1]))/d;w=1-u-v;zz=u*a[2]+v*b[2]+w*c[2];ok=(u>=-.01)&(v>=-.01)&(w>=-.01)&(zz<z[y0:y1+1,x0:x1+1]);z[y0:y1+1,x0:x1+1][ok]=zz[ok];im[y0:y1+1,x0:x1+1][ok]=C[k]*sh[k]
    return im
for i,n in enumerate(N):
    reset();O,h=MOD.figure(n,t);bpy.context.view_layer.update();V=[];T=[];C=[];k=0;dg=bpy.context.evaluated_depsgraph_get()
    for o in O:
        e=o.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();v=np.array([(o.matrix_world@q.co)[:] for q in me.vertices]);f=np.array([q.vertices[:] for q in me.loop_triangles]);mi=np.array([q.material_index for q in me.loop_triangles]);cl=[]
        for mt in o.data.materials:
            nm=mt.name if mt else '';g=re.search('#[0-9a-f]{6}',nm);im=None
            if g:cl.append([int(g[0][j:j+2],16) for j in(1,3,5)])
            else:cl.append(dict(packwood=(91,59,32),med=(180,104,50),chay=(138,154,160),stakan=(201,180,138),meshok=(154,132,88),vedro=(110,74,42),serebro=(150,146,136),obruch=(58,54,50),voda=(44,74,80),zhel=(94,90,86),otr=(47,90,110),zg=(168,128,58)).get(nm.split('.')[0],(150,120,100)))
        c=np.array(cl or [(150,120,100)],float)[np.minimum(mi,max(0,len(cl)-1))]
        tx=next((x for x in o.data.materials[0].node_tree.nodes if x.type=='TEX_IMAGE'),None) if o.type=='MESH' and o.data.uv_layers and o.data.materials[0].use_nodes else None
        if tx is not None:
            ii=tx.image;px=np.array(ii.pixels[:]).reshape(ii.size[1],ii.size[0],-1)[...,:3];uv=np.array([[me.uv_layers.active.data[j].uv[:] for j in q.loops] for q in me.loop_triangles]).mean(1);s0=mi==0;c[s0]=px[(uv[s0,1]%1*(ii.size[1]-1)).astype(int),(uv[s0,0]%1*(ii.size[0]-1)).astype(int)]*255
        V.append(v);T.append(f+k);C.append(c);k+=len(v);e.to_mesh_clear()
    V=np.concatenate(V);T=np.concatenate(T);C=np.concatenate(C);a=np.radians(yaw);x,y,z=V.T;V=np.stack([x*np.cos(a)-y*np.sin(a),x*np.sin(a)+y*np.cos(a),z],1);b=.16;y,z=V[:,1].copy(),V[:,2].copy();V[:,1]=y*np.cos(b)-z*np.sin(b);V[:,2]=z*np.cos(b)+y*np.sin(b)*-1*0+y*np.sin(b)
    print(n,'граней',len(T),'низ',round(z.min(),2),'верх',round(z.max(),2));r,c_=i//cols,i%cols;IM[r*ch:(r+1)*ch,c_*cw:(c_+1)*cw]=np.clip(rast(V,T,C,cw,ch,20,cw/2,ch-35),0,255).astype(np.uint8)
Image.fromarray(IM).save(HERE+'bystro.png')
