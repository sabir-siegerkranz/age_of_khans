"""Животные для игры (ART-34) в формате camel.json, без Blender: python zveri_json.py <папка игры с tools/model/mesh.js> [куда zveri.json]
Кадры и оси как у верблюда: y вверх, z вперёд, 24 шага. Части: shkura (цвет множится на цвет шкуры из игры), svoj (свой цвет: копыта, рога, морда, глаза).
yarmo: ярмо с дышлом в осях левого вола, правый стоит на GAP вправо и шагает с ним в одну ногу."""
import json,base64,subprocess,tempfile
from zveri import *
LOD=dict(ox=(5200,1500,420),sheep=(1500,420,130),ram=(1900,560,170),dog=(2200,640,180),yarmo=(700,260,110));CL=['walk','stand','graze'];SHORT=dict(ox='o',sheep='s',ram='r',dog='d',yarmo='o')
b64=lambda a:base64.b64encode(a.tobytes()).decode();C=np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1.]]);Ci=np.linalg.inv(C)
def light(game,V,F,want):   # облегчение тем же способом, что в игре
    with tempfile.TemporaryDirectory() as d:
        json.dump(dict(P=V.round(5).tolist(),T=F.tolist(),want=want),open(d+'/a.json','w'));js="const f=require('fs'),{simplify}=require(process.argv[1]),a=JSON.parse(f.readFileSync(process.argv[2]));f.writeFileSync(process.argv[3],JSON.stringify(simplify(a.P,a.T,a.want)))"
        subprocess.run(['node','-e',js,os.path.abspath(game)+'/tools/model/mesh.js',d+'/a.json',d+'/b.json'],check=True);return np.array(json.load(open(d+'/b.json')))
def smooth(V,F):
    n=np.zeros_like(V);f=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);[np.add.at(n,F[:,k],f) for k in range(3)];return n/(np.linalg.norm(n,axis=1)[:,None]+1e-9)
def pack(V,F,W,col,part):
    u,inv=np.unique(F,return_inverse=True);F=inv.reshape(-1,3);V,W,col,part=V[u],W[u],col[u],part[u];n=smooth(V,F);o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True);q=np.round(w*255).astype(int);q[:,0]+=255-q.sum(1)
    return dict(nv=len(V),pos=b64((V@C[:3,:3].T).astype(np.float32)),nor=b64(np.round(n@C[:3,:3].T*127).astype(np.int8)),col=b64(col.astype(np.uint8)),idx=b64(F.astype(np.uint16)),si=b64(o.astype(np.uint8)),sw=b64(q.astype(np.uint8)),part=b64(part.astype(np.uint8)))
def step(K):   # на сколько вперёд уходит зверь за один круг шага
    return round(K['step'],2)
if __name__=='__main__':
    game=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else H+'zveri.json';J={}
    for n in LOD:
        if n=='yarmo':
            K=KIND['ox']();V,F=yarmo();W=np.zeros((len(V),len(BONES)));W[:,BI['chest']]=1;col=np.array([[118,86,56.]])*(.86+.14*noise(V,1.5))[:,None];part=np.ones(len(V))
        else:
            K=KIND[n]();V,F,W,c,fx,_=mesh(K);part=fx;col=np.where(fx[:,None]==1,c,np.clip(c*1.42,0,255))
        Ls=[light(game,V,F,t) for t in LOD[n]];P=[pack(V,f,W,np.clip(col,0,255),part) for f in Ls];J[n]=dict(P[0],lod=P[1:],names=['shkura','svoj'])
        if n!='yarmo':
            A=np.array([[(C@M@Ci)[:3] for M in frame(K,q,t/24)] for q in CL for t in range(24)]);g=lambda v:[round(float(x),2) for x in (C@np.r_[v,1])[:3]]
            J[n].update(nb=len(BONES),nf=24,clips=[SHORT[n]+x for x in 'wsg'],anim=b64(A.reshape(-1,12).astype(np.float32)),stride=step(K),tint=list(K['tint']),points=dict(neck=g(K['neck']),head=g(K['head'])))
        else:J[n].update(bones='ox',gap=GAP,tongue=[GAP/2,round(13-3.2,2),-17])
        # проверка: копыта на земле и не под землёй, в каждой копии
        if n!='yarmo':
            low=[min((posed(V[np.unique(f)],W[np.unique(f)],frame(K,q,t/24))[:,2].min()) for t in range(0,24,3) for q in CL) for f in Ls];print(n,'граней',[len(f) for f in Ls],'ниже земли',np.round(low,2),'рост',round(V[:,2].max(),1),'шаг',K['step'])
        else:print(n,'граней',[len(f) for f in Ls])
    json.dump(J,open(out,'w'));print('КБ',os.path.getsize(out)//1024)
