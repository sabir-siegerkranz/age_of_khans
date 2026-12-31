"""Запечь роли в host.json: python zapech.py откуда.json куда.json
Человеку (man) прибавляет, ничего прежнего не трогая, кроме треугольников нижней полы:
  части  pola  — прежняя пола кафтана ниже пояса, отдельной частью: у всадника её прячут;
         polas — пола всадника, разрезана и лежит на бёдрах (poly.py), кость root; настоящее место на кройке лежит в цвете: vOb = (col - .5) * 12;
         latka — ткань под снятыми газырями, ремнём и кинжалом; видна всегда;
         v_kryuk v_posoh v_uzel v_shtuka v_otrez — вещи в руках: посох пастуха, посох, узел, штука ткани, отрез;
  движения talk think lean staff show belt (24 кадра, тот же вид, что mi).
Лёгкие копии (lod) получают то же."""
from roli import *
from poly import co
import bmesh
IN,TO=[os.path.abspath(p) for p in sys.argv[1:3]];J=json.load(open(IN));m=J['man'];enc=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
CLIPS=['talk','think','lean','staff','show','belt'];PROPS=[('v_kryuk','lean',crook,'R'),('v_posoh','staff',staff,'R'),('v_uzel','think',bundle,'L'),('v_shtuka','talk',cloth,'R'),('v_otrez','show',aba,'R')]
yup=lambda P:np.stack([P[:,0],P[:,2],-P[:,1]],1);C=np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1.]])
if 'polas' in m['names']:sys.exit('уже запечено')
# ---- движения
an=DEC(m['anim'],np.float32).reshape(-1,m['nf'],m['nb'],12);row=lambda M:np.array([(C@k@C.T)[:3].ravel() for k in lift(M)]);d=abs(row(stand(0))-an[m['clips'].index('mi'),0]);print('вид записи сходится со стойкой до',d.max().round(4));assert d.max()<.02
add=[n for n in CLIPS if n not in m['clips']];m['anim']=enc(np.concatenate([an]+[np.array([row(pose(i/m['nf'],n)) for i in range(m['nf'])])[None] for n in add]).astype(np.float32));m['clips']+=add
# ---- сетки: вершины в осях мастерской (z вверх)
N0=len(m['names']);NEW=['pola','polas','latka']+[p[0] for p in PROPS];m['names']+=NEW;pid={n:N0+i for i,n in enumerate(NEW)}
def tri_of(o):
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=e.to_mesh();me.calc_loop_triangles();V=np.array([(o.matrix_world@v.co)[:] for v in me.vertices]);T=np.array([t.vertices[:] for t in me.loop_triangles]);e.to_mesh_clear();return V,T
def simp(V,T,want):   # упростить: Blender, Decimate
    if len(T)<=want:return V,T
    me=D.meshes.new('d');me.from_pydata(V.tolist(),[],T.tolist());o=D.objects.new('d',me);bpy.context.scene.collection.objects.link(o);w=o.modifiers.new('w','WELD');w.merge_threshold=.004;q=o.modifiers.new('q','DECIMATE');q.ratio=want/len(T);v,t=tri_of(o);D.objects.remove(o);return v,t
reset();W4=lambda w:(lambda i:(i,np.take_along_axis(w,i,1)))(np.argsort(-w,1)[:,:4])
def bone(n,k):w=np.zeros((n,m['nb']));w[:,ix[k]]=1;return w
# вещи
things={}
COL={'v_kryuk':'#5b3b20','v_posoh':'#5b3b20','v_uzel':'#a07a3a','v_shtuka':'#8a3230','v_otrez':'#2f5a6e'}
for n,p,f,h in PROPS:
    M=pose(0,p);bpy.context.view_layer.update();o=f(M);vs=[];ts=[];k=0
    for q in o:bpy.context.view_layer.update();v,t=tri_of(q);vs.append(v);ts.append(t+k);k+=len(v)
    V,T=np.concatenate(vs),np.concatenate(ts);b='hand'+h;Mi=np.linalg.inv(lift(M)[ix[b]]);things[n]=((Mi[:3,:3]@V.T).T+Mi[:3,3],T,b);print(n,len(T))
# заплатки: петли в кафтане, которые закрывали снятые части
def patches():
    P=MAN['P'];I=MAN['I'];T=I[co[I[:,0]]];key={};inv=np.zeros(len(P),int);pos=[]
    for v in np.unique(T):k=tuple(np.round(P[v]/.004).astype(int));inv[v]=key.setdefault(k,len(pos));pos+=[P[v]] if inv[v]==len(pos) else []
    pos=np.array(pos);t=inv[T];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])];b=bmesh.new();vs=[b.verts.new(p) for p in pos]
    for f in t:
        try:b.faces.new([vs[i] for i in f])
        except ValueError:pass
    b.verts.index_update();left={e for e in b.edges if e.is_boundary};V=[];F=[]
    while left:
        st=[left.pop()];L=[st[0]]
        while st:
            e=st.pop()
            for v in e.verts:
                for q in v.link_edges:
                    if q in left:left.remove(q);st.append(q);L.append(q)
        if len(L)<3 or sum(e.calc_length() for e in L)>7.5:continue
        vv=list({v for e in L for v in e.verts});nn=sum((f.normal if f.normal.length else f.calc_center_median()*0 for v in vv for f in v.link_faces),Vector());[f.normal_update() for v in vv for f in v.link_faces];nn=sum((f.normal for v in vv for f in v.link_faces),Vector()).normalized();cc=sum((v.co for v in vv),Vector())/len(vv);u=nn.orthogonal().normalized();w=nn.cross(u);vv.sort(key=lambda v:math.atan2((v.co-cc).dot(w),(v.co-cc).dot(u)));k=len(V);V+=[cc[:]]+[v.co[:] for v in vv];F+=[(k,k+1+i,k+1+(i+1)%len(vv)) for i in range(len(vv))]
    V=np.array(V)-0;print('заплаток',len(F),'граней');return V,np.array(F)
PV,PF=patches();ctree=cKDTree(MAN['P'][co]);cidx=np.where(co)[0];wool=cidx[np.argmin(((MAN['P'][cidx]-[1.7,-1.0,-2.5])**2).sum(1))]
def normals(P,I):n=np.zeros_like(P);f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);[np.add.at(n,I[:,k],f) for k in range(3)];return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
from poly import ride_coat
R=ride_coat(MAN);n0=len(MAN['P']);RV,RU,RW=R['P'][n0:],R['U'][n0:],R['W'][n0:];RT=R['I'][(R['I']>=n0).all(1)]-n0
# место на кройке: сукно — бок и спина (там покрой ничего не вырезает), кайма — самый низ, где её красит игра
_a=1.8+1.2*np.clip((RV[:,1]+3.4)/4.8,0,1);_z=np.where(R['kaima'],-4.1,np.clip((RV[:,2]-1.75)/5.25,-1,0)*5.0+1.4);RB=np.stack([np.sign(RV[:,0]+1e-9)*2.3*np.sin(_a),-(.45+1.5*np.cos(_a)),_z],1)
def build(L,lv):   # L: словарь слоя; lv 0 — полный
    P=DEC(L['pos'],np.float32).reshape(-1,3);P=np.stack([P[:,0],-P[:,2],P[:,1]],1).astype(float);n=len(P);I=DEC(L['idx'],np.uint16).reshape(-1,3).astype(int);pt=DEC(L['part'],np.uint8).copy();A={k:DEC(L[k],t).reshape(n,-1) for k,t in(('nor',np.int8),('si',np.uint8),('sw',np.uint8))}
    col=DEC(L['col'],np.uint8).reshape(n,3);msk=DEC(L['msk'],np.uint8).reshape(n,3) if lv else None;uv=DEC(m['uv'],np.float32).reshape(-1,2) if not lv else None
    out=dict(P=[P],nor=[A['nor']],si=[A['si']],sw=[A['sw']],part=[pt],col=[col],msk=[msk],uv=[uv]);k=[n];IDX=[]
    def put(name,V,T,N=None,w=None,c=None,mk=None,u=None,si=None,sw=None):
        q=len(V);N=normals(V,T) if N is None else N
        if w is not None:i,s=W4(w);s=np.round(s/s.sum(1,keepdims=True)*255).astype(int);s[:,0]+=255-s.sum(1);si,sw=i.astype(np.uint8),s.astype(np.uint8)
        nn=np.round(yup(N)*127).astype(np.int8) if N.dtype!=np.int8 else N
        out['P'].append(V);out['nor'].append(nn);out['si'].append(si);out['sw'].append(sw);out['part'].append(np.full(q,pid[name],np.uint8));out['col'].append(np.full((q,3),255,np.uint8) if c is None else c.astype(np.uint8));out['msk'].append(np.tile([0,200,0],(q,1)).astype(np.uint8) if mk is None else mk);out['uv'].append(np.zeros((q,2),np.float32) if u is None else u);IDX.append(T+k[0]);k[0]+=q
    c0=pt==0;low=c0[I[:,0]]&(P[I][:,:,2]<2.05).all(1);t=I[low];u_,inv=np.unique(t,return_inverse=True);put('pola',P[u_],inv.reshape(-1,3),A['nor'][u_],None,col[u_],msk[u_] if lv else None,uv[u_] if not lv else None,A['si'][u_],A['sw'][u_]);I=I[~low]
    ci=np.where(c0)[0];ct=cKDTree(P[ci]);enc12=lambda B:np.clip(np.round((yup(B)/12+.5)*255),0,255)
    if not lv:put('polas',RV,RT,None,RW,enc12(RB),None,RU)
    else:
        v,f=simp(RV,RT,[230,84][lv-1]);j=cKDTree(RV).query(v)[1];put('polas',v,f,None,RW[j],enc12(RB[j]),np.tile(msk[ci[ct.query([[1.7,-1,-2.5]])[1][0]]],(len(v),1)))
    if len(PF) and lv<2:
        j=cidx[ctree.query(PV)[1]];put('latka',PV,PF,None,MAN['W'][j],np.full((len(PV),3),110) if lv else None,np.tile(msk[ci[ct.query([[1.7,-1,-2.5]])[1][0]]],(len(PV),1)) if lv else None,np.tile(MAN['U'][wool],(len(PV),1)).astype(np.float32))
    for n_,(V,T,b) in things.items():
        v,f=simp(V,T,[260,90,24][lv]);c=np.array([int(COL[n_][i:i+2],16) for i in(1,3,5)]);put(n_,v,f,None,bone(len(v),b),np.tile(c,(len(v),1)))
    P=np.concatenate(out['P']);I=np.concatenate([I]+IDX);assert len(P)<65536
    L['pos']=enc(yup(P).astype(np.float32));L['nor']=enc(np.concatenate(out['nor']).astype(np.int8));L['idx']=enc(I.astype(np.uint16))
    for q in('si','sw','part','col'):L[q]=enc(np.concatenate(out[q]).astype(np.uint8))
    if lv:L['msk']=enc(np.concatenate(out['msk']).astype(np.uint8))
    else:m['uv']=enc(np.concatenate(out['uv']).astype(np.float32));m['nv']=len(P)
    print('слой',lv,'граней',len(I),'вершин',len(P))
full={k:m[k] for k in('pos','nor','idx','si','sw','part','col')};build(full,0)
for i,L in enumerate(m['lod']):build(L,i+1)
m.update(full);J['roli']={n:dict(face=f,clip={'gun':'mi'}.get(p,p),tall=h,items=[{'cloth':'v_shtuka','aba':'v_otrez','bundle':'v_uzel','crook':'v_kryuk','staff':'v_posoh'}[g.__name__] for g in th],**{k:v for k,v in k_.items()}) for n,(f,p,h,th,k_) in ROLES.items()}
json.dump(J,open(TO,'w'),separators=(',',':'));print('ГОТОВО',os.path.getsize(TO)//1024,'КБ было',os.path.getsize(IN)//1024)
