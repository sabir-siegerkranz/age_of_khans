"""Запечь ART-33: python zapech_zhen.py откуда.json куда.json   (откуда — host.json с ролями ART-31, после zapech.py: git show 07e193b:art/masterskaya/lyudi/host_new.json). Потом kochevnica.py куда.json папка_игры
man получает: вещи v_chay v_motyga v_meshok v_koromyslo v_molot (номера 6…10 после v_otrez), lapc и lape — полы сидящего (по-турецки, на краю), движения.
zhen — отдельная модель женщины на тех же костях и движениях, цвет в вершинах: мужчинам она ничего не стоит.
  части zhen: telo (лицо, кисти, обувь; свой цвет), arx (архалыг, красится iD), yubka и yubsid — стоя и на ковре (iF), plat и chadra (iC), kant (кайма), podnos, kuvshin."""
from zhen import *
IN,TO=[os.path.abspath(p) for p in sys.argv[1:3]];J=json.load(open(IN));m=J['man'];enc=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
if 'zhen' in J:sys.exit('уже запечено')
yup=lambda P:np.stack([P[:,0],P[:,2],-P[:,1]],1);C=np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1.]])
# ---- движения: на месте и на ходу с ношей
def walk(t,name):   # шаг ног прежний, руки держат ношу
    rot=gait_man(t,.8);q=POSE[name];bd=q.get('bend',0);rot['chest']=Rax(X,bd*.35);rot['spine']=Rax(X,1+bd*.45);rot['head']=Rax(X,-bd*.35);M=S.fk(rot)
    for L,s in(('L',1),('R',-1)):
        if name=='jug' and L=='L':continue
        base=M[ix['clav'+L]];s0=base[:3,:3]@T0('uarm'+L)+base[:3,3];arm(rot,L,s0+np.array(q[L])*[s,1,1],np.array(q.get('pole',(.8,1,-.4)))*[s,1,1],base)
    M=S.fk(rot);M[:,2,3]+=ground(M);M[ix['gun']]=np.eye(4);return M
row=lambda M:np.array([(C@k@C.T)[:3].ravel() for k in lift(M)]);an=DEC(m['anim'],np.float32).reshape(-1,m['nf'],m['nb'],12)
CL=[('sit',pose),('weave',pose),('edge',pose),('moty',pose),('udar',pose),('tray',pose),('jug',pose),('mesh',pose),('koro',pose)]+[('h_'+n,lambda t,k,n=n:walk(t,n)) for n in('tray','jug','mesh','koro','belt')]
ANG={'udar':lambda t:.25+(.5-abs(t-.62)/.62 if t<.62 else .5-(t-.62)/.38)*1.}   # молот: вверх долго, вниз быстро
m['anim']=enc(np.concatenate([an]+[np.array([row(f(ANG[n](i/m['nf']) if n in ANG else i/m['nf'],n)) for i in range(m['nf'])])[None] for n,f in CL]).astype(np.float32));m['clips']+=[n for n,_ in CL]
def tri_of(o):
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=e.to_mesh();me.calc_loop_triangles();V=np.array([(o.matrix_world@v.co)[:] for v in me.vertices]);T=np.array([t.vertices[:] for t in me.loop_triangles]);e.to_mesh_clear();return V,T
def simp(V,T,want):
    if len(T)<=want:return V,T
    me=D.meshes.new('d');me.from_pydata(V.tolist(),[],T.tolist());o=D.objects.new('d',me);bpy.context.scene.collection.objects.link(o);w=o.modifiers.new('w','WELD');w.merge_threshold=.004;q=o.modifiers.new('q','DECIMATE');q.ratio=want/len(T);v,t=tri_of(o);D.objects.remove(o);return v,t
def normals(P,I):n=np.zeros_like(P);f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);[np.add.at(n,I[:,k],f) for k in range(3)];return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
def w4(w):i=np.argsort(-w,1)[:,:4];s=np.take_along_axis(w,i,1);s=np.round(s/s.sum(1,keepdims=True)*255).astype(int);s[:,0]+=255-s.sum(1);return i.astype(np.uint8),s.astype(np.uint8)
def bone(n,k):w=np.zeros((n,m['nb']));w[:,ix[k]]=1;return w
def tris(F):T=[];[T.extend([(f[0],f[i],f[i+1]) for i in range(1,len(f)-1)]) for f in F];return np.array(T)
hx=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)])
def thing(f,p,b):   # вещь в оси кости; цвет — по материалу
    M=pose(0 if p!='udar' else .1,p);o=f(M);R=[];Mi=np.linalg.inv(lift(M)[ix[b]])
    for q in o:
        bpy.context.view_layer.update();v,t=tri_of(q);c=TINT.get(q.data.materials[0].name.split('.')[0],'#8a6a4a');R.append(((Mi[:3,:3]@v.T).T+Mi[:3,3],t,np.tile(hx(c),(len(v),1))))
    k=0;V=[];T=[];K=[]
    for v,t,c in R:V.append(v);T.append(t+k);K.append(c);k+=len(v)
    return np.concatenate(V),np.concatenate(T),np.concatenate(K),b
TINT={'packwood':'#5b3b20','stakan':'#b8762e','med':'#a8602c','chay':'#8a9aa0','meshok':'#a08a5c','vedro':'#6e4a2a','obruch':'#3a3632','voda':'#2c4a50','zhel':'#565250'}
reset();MT=[('v_chay','sit',tea_,'handR'),('v_motyga','moty',hoe_,'handR'),('v_meshok','mesh',sack_,'chest'),('v_koromyslo','koro',yoke_,'chest'),('v_molot','udar',hammer_,'handR')]
men=[(n,)+thing(f,p,b) for n,p,f,b in MT];assert m['names'][-1]=='v_otrez',m['names'][-6:]
N0=len(m['names']);m['names']+=[x[0] for x in men]+['lapc','lape'];pid={n:i for i,n in enumerate(m['names'])}
def put(out,part,V,T,W,c,sheet=0):
    i,s=w4(W);k=sum(map(len,out['P']));out['P'].append(V);out['nor'].append(np.round(yup(normals(V,T))*127).astype(np.int8));out['si'].append(i);out['sw'].append(s);out['part'].append(np.full(len(V),part,np.uint8));out['col'].append(np.asarray(c).astype(np.uint8));out['idx'].append(T+k)
def near(V,v,A):return A[cKDTree(V).query(v)[1]]
new=lambda:{k:[] for k in('P','nor','si','sw','part','col','idx')}
def addman(L,lv):
    n=len(DEC(L['part'],np.uint8));o=new()
    for name,V,T,K,b in men:v,t=simp(V,T,[420,150,40][lv]);put(o,pid[name],v,t,bone(len(v),b),near(V,v,K))
    for name,f in(('lapc',lap_cross),('lape',lap_edge)):
        V,F,W=f()[:3];T=tris(F);v,t=simp(V,T,[1000,260,80][lv]);a=np.arctan2(v[:,0],-(v[:,1]+.35));zz=np.clip(1.4-np.hypot(v[:,0],v[:,1]+.35)+1.8,-3.4,1.3);B=np.stack([2.3*np.sin(a),-(.45+1.5*np.cos(a)),zz],1)   # место на кройке для краски игры
        put(o,pid[name],v,t,near(V,v,W),np.clip(np.round((yup(B)/12+.5)*255),0,255))
    J_=lambda k,t,a:enc(np.concatenate([DEC(L[k],t)]+[a.astype(t).ravel()]));P=np.concatenate(o['P']);q=len(P);assert n+q<65536
    L['pos']=J_('pos',np.float32,yup(P));L['idx']=J_('idx',np.uint16,np.concatenate(o['idx'])+n)
    for k,t in(('nor',np.int8),('si',np.uint8),('sw',np.uint8),('part',np.uint8),('col',np.uint8)):L[k]=J_(k,t,np.concatenate(o[k]))
    if lv:L['msk']=J_('msk',np.uint8,np.tile([0,200,0],(q,1)))
    else:m['uv']=J_('uv',np.float32,np.zeros((q,2)));m['nv']=n+q
    print('man слой',lv,'прибавка граней',sum(map(len,o['idx'])))
addman(m,0);[addman(L,i+1) for i,L in enumerate(m['lod'])]
# ---- женщина
ZN=['telo','arx','yubka','yubsid','plat','chadra','kant','podnos','kuvshin'];ta=MAN['ta'];hh,ww=ta.shape[:2]
def body():   # лицо, кисти, обувь: цвет с рисунка в вершины; лицо светлее, без тени бороды
    P=MAN['P'].copy();hd=part==pn.index('head');z=P[:,2];j=np.exp(-(((z[hd]-7.35)/.35)**2))*(P[hd,1]<-.4);P[hd,1]+=j*.12;P[hd,0]*=1-j*.10
    for s_,L in((1,'L'),(-1,'R')):q=np.isin(part,[pn.index('hand'+L),pn.index('und'+L)]);P[q,0]-=.30*s_
    keep=np.isin(part[I_[:,0]],[pn.index(k) for k in('head','bootL','bootR','handL','handR','undL','undR')]);T=I_[keep];u,inv=np.unique(T,return_inverse=True);uv=MAN['U'][u];c=ta[np.clip(((1-uv[:,1]%1)*hh).astype(int),0,hh-1),np.clip((uv[:,0]%1*ww).astype(int),0,ww-1)]**.72;c[hd[u]]=np.clip(c[hd[u]]*[1.12,1.10,1.08],0,1);return P[u],inv.reshape(-1,3),MAN['W'][u],c*255
def strip(q,n,w,out=.06):   # кайма полосой вдоль нижнего края
    V,F,W=q[:3];N=len(V);i=np.arange(N-n,N);P=V[i];Q=V[i-n];d=Q-P;d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;t=np.gradient(P,axis=0);nn=np.cross(t,d);nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9;nn*=np.sign(((P-P.mean(0))*nn).sum(1).mean()) or 1;A=np.stack([P-d*.03+nn*out,P+d*w+nn*out]);return A.reshape(-1,3),tris(grid(A)),np.concatenate([W[i],W[i]])
wh=lambda n:np.full((n,3),255);gr=lambda c,n:np.tile(hx(c),(n,1))
parts=[];b=body();parts.append(('telo',b[0],b[1],b[2],b[3],[2600,560,150]))
q=lif();parts.append(('arx',q[0],np.array(q[1]),q[2],wh(len(q[0])),[2600,420,110]));q=baska();parts.append(('arx',q[0],tris(q[1]),q[2],wh(len(q[0])),[600,160,40]));k=strip(q,48,.22);parts.append(('kant',)+k+(gr('#a8803a',len(k[0])),[200,60,0]))
q=yubka();parts.append(('yubka',q[0],tris(q[1]),q[2],wh(len(q[0])),[1500,360,90]));k=strip(q,60,.42);parts.append(('yubka',)+k+(gr('#b08a5a',len(k[0])),[200,90,0]))
q=lap_zh();parts.append(('yubsid',q[0],tris(q[1]),q[2],wh(len(q[0])),[1500,380,100]));k=strip(q,61,.42);parts.append(('yubsid',)+k+(gr('#b08a5a',len(k[0])),[200,90,0]))
q=kelagayi();parts.append(('plat',q[0],tris(q[1]),q[2],wh(len(q[0])),[1800,420,110]));k=strip(q,44,.34);parts.append(('plat',)+k+(gr('#8c5040',len(k[0])),[160,60,0]))
q=konec();parts.append(('plat',q[0],tris(q[1]),q[2],wh(len(q[0])),[400,120,30]));q=araxcin();parts.append(('kant',q[0],tris(q[1]),q[2],gr('#8c2f2a',len(q[0])),[320,110,24]));q=poyas();parts.append(('kant',q[0],tris(q[1]),q[2],gr('#8f8a80',len(q[0])),[300,90,20]))
q=chadra();parts.append(('chadra',q[0],tris(q[1]),q[2],wh(len(q[0])),[2600,520,140]))
for n,p,f in(('podnos','tray',tray_),('kuvshin','jug',jug_)):V,T,K,b_=thing(f,p,'handR' if n=='podnos' else 'chest');parts.append((n,V,T,bone(len(V),b_),K,[700,200,50]))
def layer(lv):
    o=new()
    for name,V,T,W,c,want in parts:
        if not want[lv]:continue
        v,t=simp(np.asarray(V,float),T,want[lv]);i=near(np.asarray(V,float),v,np.arange(len(V)));put(o,ZN.index(name),v,t,W[i],np.asarray(c)[i])
    P=np.concatenate(o['P']);r=dict(nv=len(P),pos=enc(yup(P).astype(np.float32)),idx=enc(np.concatenate(o['idx']).astype(np.uint16)))
    for k in('nor','si','sw','part','col'):r[k]=enc(np.concatenate(o[k]))
    print('zhen слой',lv,'граней',sum(map(len,o['idx'])),'вершин',len(P));return r
Zh=layer(0);Zh.update(names=ZN,lod=[layer(1),layer(2)]);J['zhen']=Zh
J['roli'].update({
 'zh_plat':dict(kind='zhen',vid=0,tall=.93,clip='belt',go='h_belt',arx='#2f4a52',yubka='#6e2f2a',plat='#c7b189'),'zh_podnos':dict(kind='zhen',vid=0,veshch=1,tall=.93,clip='tray',go='h_tray',arx='#2f4a52',yubka='#6e2f2a',plat='#c7b189'),
 'zh_kuvshin':dict(kind='zhen',vid=0,veshch=2,tall=.92,clip='jug',go='h_jug',arx='#7a4a24',yubka='#3f5a4a',plat='#a34a34'),'zh_chadra':dict(kind='zhen',vid=1,tall=.92,clip='belt',go='h_belt',plat='#2c3547'),
 'tkachiha':dict(kind='zhen',vid=0,tall=.93,clip='weave',arx='#3a4a5e',yubka='#7a3f2a',plat='#cfc0a0'),
 'devochka':dict(kind='zhen',vid=0,tall=.66,clip='belt',go='h_belt',arx='#6e2f3a',yubka='#8a5a24',plat='#b9a36e'),
 # одежда та же, что в KTO
 'chay':dict(clip='sit',item=6,face=1,tall=.98,coatc='#4a4034',acc='#8a6a3a',hatc='#2a2019',hatk=.9,arms=0,gaz=0,hair=2,sash='#7d2a2a',legs=0),
 'kray':dict(clip='edge',item=0,face=4,tall=.98,coatc='#50564a',acc='#8a7a55',hatc='#4a3826',hatk=.8,arms=0,gaz=0,hair=4,sash='#5b4a30'),
 'motyga':dict(clip='moty',item=7,face=3,tall=.98,coatc='#7a6a52',acc='#8a7a55',hatc='#5b5247',hatk=.7,arms=0,gaz=0,hair=2,sash='#5b4a30',skirt=.62,legs=4),
 'nosilshik':dict(clip='mesh',go='h_mesh',item=8,face=0,tall=1.0,coatc='#5b4a38',acc='#8a7a55',hatc='#3a2c20',hatk=.7,arms=0,gaz=0,hair=1,sash='#7a3a2a',skirt=.66,legs=4),
 'vodonos':dict(clip='koro',go='h_koro',item=9,face=4,tall=.98,coatc='#4c5a5c',acc='#8a7a55',hatc='#6a5a46',hatk=.7,arms=0,gaz=0,hair=3,sash='#5b4a30',skirt=.66),
 'kuznec':dict(clip='udar',item=10,face=5,tall=1.03,coatc='#3c342e',acc='#6b4a2a',hatc='#241c16',hatk=.62,arms=0,gaz=0,hair=0,sash='#5b3a24',skirt=.7)})
json.dump(J,open(TO,'w'),separators=(',',':'));print('ГОТОВО',os.path.getsize(TO)//1024,'КБ было',os.path.getsize(IN)//1024)
