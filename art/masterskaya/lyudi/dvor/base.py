import bpy, numpy as np, math, sys
from mathutils import Vector
import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'')+'mh/'
def load(path):
    V=[];UV=[];F=[];FU=[];G=[];g=''
    for l in open(path):
        t=l.split()
        if not t: continue
        if t[0]=='v': V.append([float(x) for x in t[1:4]])
        elif t[0]=='vt': UV.append([float(x) for x in t[1:3]])
        elif t[0]=='g': g=t[1]
        elif t[0]=='f':
            a=[x.split('/') for x in t[1:]]; F.append([int(x[0])-1 for x in a]); FU.append([int(x[1])-1 if len(x)>1 and x[1] else 0 for x in a]); G.append(g)
    return np.array(V),np.array(UV),F,FU,G
def target(V,name,w):
    for l in open(D+'targets/'+name+'.target'):
        t=l.split()
        if len(t)==4 and t[0][0]!='#': V[int(t[0])]+=w*np.array([float(x) for x in t[1:]])
B=lambda P: np.stack([P[...,0],-P[...,2],P[...,1]],-1)
_CH=[]
def otkryt(V,g):
    """поёт: челюсть опущена на g градусов вокруг своего сустава, нижняя губа, язык и подбородок идут за ней"""
    import json
    if not _CH:
        s=json.load(open(D+'rigs/default.mhskel'));p={k:v['parent'] for k,v in s['bones'].items()};w=json.load(open(D+'rigs/default_weights.mhw'))['weights'];j=[]
        for k in p:
            q=k
            while q and q!='jaw':q=p[q]
            if q:j.append(k)
        a=np.zeros(len(V))
        for k in j:
            for i,t in w.get(k,()):a[int(i)]+=t
        _CH.append((np.clip(a,0,1),s['joints'][s['bones']['jaw']['head']]))
    w,j=_CH[0];c=V[j].mean(0);a=math.radians(g)*w;y,z=V[:,1]-c[1],V[:,2]-c[2];V[:,1],V[:,2]=c[1]+y*np.cos(a)-z*np.sin(a),c[2]+y*np.sin(a)+z*np.cos(a)
def person(params):
    V,UV,F,FU,G=load(D+'3dobjs/base.obj')
    for k,w in params.items():
        if k=='ROT':continue
        if k.startswith('LR:'):
            d,n=k[3:].split('/'); target(V,f'{d}/l-{n}',w); target(V,f'{d}/r-{n}',w)
        else: target(V,k,w)
    if params.get('ROT'):otkryt(V,params['ROT'])
    return V,UV,F,FU,G
def eyes(V):
    ev,euv,ef,efu,_=load(D+'eyes/high-poly/high-poly.obj'); out=[];sc=[1,1,1];on=False
    for l in open(D+'eyes/high-poly/high-poly.mhclo'):
        t=l.split()
        if not t: continue
        if t[0] in('x_scale','y_scale','z_scale'):
            i='xyz'.index(t[0][0]); sc[i]=abs(V[int(t[1])][i]-V[int(t[2])][i])/float(t[3])
        elif t[0]=='verts': on=True
        elif on and len(t)==9:
            a=[int(x) for x in t[:3]];w=[float(x) for x in t[3:6]];o=np.array([float(x) for x in t[6:]])*sc
            out.append(sum(V[a[i]]*w[i] for i in range(3))+o)
        elif on and len(t)==1 and t[0].isdigit(): out.append(V[int(t[0])])
        elif on: on=False
    return np.array(out),euv,ef,efu
def mesh(name,V,F,UV=None,FU=None,smooth=True,sub=0):
    used=sorted({i for f in F for i in f}); m={v:i for i,v in enumerate(used)}
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(V[i]) for i in used],[],[[m[i] for i in f] for f in F]); me.update()
    if UV is not None:
        l=me.uv_layers.new(name='UV'); k=0
        for f in FU:
            for u in f: l.data[k].uv=UV[u]; k+=1
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=sub; s.render_levels=sub
    return o,used
