"""быстрый вид вещей без рендера: точки в буфер глубины. vid(out, objs, cam, tgt, lens, W, H)"""
import bpy, numpy as np, math
from mathutils import Vector
from PIL import Image
def vid(out, objs, cam, tgt, lens, W=700, H=700, L=(-.5,-.6,.6), k0=3.):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); M=np.array((Vector(tgt)-Vector(cam)).to_track_quat('-Z','Y').to_matrix()); cp=np.array(cam); f=W*lens/36; Z=np.full(W*H,1e9); C=np.full((W*H,3),.12); rg=np.random.RandomState(1); L=np.array(L)/np.linalg.norm(L)
    for o in objs:
        if o.type not in ('MESH','CURVE'): continue
        e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); nt=len(me.loop_triangles)
        if not nt: continue
        v=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',v); w=np.array(o.matrix_world); v=v.reshape(-1,3)@w[:3,:3].T+w[:3,3]; t=np.zeros(nt*3,int); me.loop_triangles.foreach_get('vertices',t); t=t.reshape(-1,3); a,b,d=(v[t[:,i]] for i in range(3)); nn=np.cross(b-a,d-a); ar=np.linalg.norm(nn,axis=1)/2; nn/=ar[:,None]*2+1e-15
        c=(v-cp)@M; dist=np.maximum(.01,-c[t][:,:,2].max(1)); k=np.minimum(200000,np.ceil(ar*(f/dist)**2*k0)).astype(int)+1; ix=np.repeat(np.arange(nt),k); u,q=rg.rand(len(ix)),rg.rand(len(ix)); s=u+q>1; u[s],q[s]=1-u[s],1-q[s]; p=a[ix]+(b-a)[ix]*u[:,None]+(d-a)[ix]*q[:,None]; pc=(p-cp)@M; z=-pc[:,2]; X=(W/2+f*pc[:,0]/np.maximum(z,.01)).astype(int); Y=(H/2-f*pc[:,1]/np.maximum(z,.01)).astype(int); ok=(z>.01)&(X>=0)&(X<W)&(Y>=0)&(Y<H)
        m=o.material_slots[0].material if o.material_slots else None; bs=m and m.use_nodes and m.node_tree.nodes.get('Principled BSDF'); bc=np.array(bs.inputs['Base Color'].default_value[:3])**(1/2.2) if bs else np.full(3,.7); col=np.tile(bc,(len(ix),1))
        im=[x for x in m.node_tree.nodes if x.type=='TEX_IMAGE'] if bs else []
        ca=me.color_attributes.get('Col') if me.color_attributes else None
        if im and me.uv_layers:
            A=np.array(im[0].image.pixels[:]).reshape(im[0].image.size[1],im[0].image.size[0],-1)[...,:3]; mp=[x for x in m.node_tree.nodes if x.type=='MAPPING']; sx,sy=(mp[0].inputs['Scale'].default_value[:2] if mp else (1,1)); ox,oy=(mp[0].inputs['Location'].default_value[:2] if mp else (0,0)); uv=np.zeros(len(me.loops)*2); me.uv_layers[0].data.foreach_get('uv',uv); tl=np.zeros(nt*3,int); me.loop_triangles.foreach_get('loops',tl); uv=uv.reshape(-1,2)[tl.reshape(-1,3)]; U=uv[ix,0]+(uv[ix,1]-uv[ix,0])*u[:,None]+(uv[ix,2]-uv[ix,0])*q[:,None]; col=A[((U[:,1]*sy+oy)%1*(A.shape[0]-1)).astype(int),((U[:,0]*sx+ox)%1*(A.shape[1]-1)).astype(int)]
        sh=nn[ix]; fl=np.sum(sh*(cp-p),1)<0; sh=np.where(fl[:,None],-sh,sh); col=(col*(.35+.75*np.clip(sh@L,0,1))[:,None])[ok]; I=(Y*W+X)[ok]; z=z[ok]; od=np.argsort(-z); I,z,col=I[od],z[od],col[od]; g=z<Z[I]; C[I[g]]=col[g]; Z[I[g]]=z[g]; e.to_mesh_clear()
    Image.fromarray((np.clip(C.reshape(H,W,3),0,1)*255).astype('uint8')).save(out)
