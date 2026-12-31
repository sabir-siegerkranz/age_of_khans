"""Лист ART-34 без Blender: пара волов в ярме, овца, баран, собака, кочевница с ребёнком, рядом человек и лошадь. python list34.py [поворот°] -> list34.png"""
import json,base64
from zveri import *
from PIL import Image
S0=open(H+'zhen.py').read();nb=20;names=['root','spine','chest','neck','head','clavL','uarmL','farmL','handL','thighL','shinL','footL','clavR','uarmR','farmR','handR','thighR','shinR','footR','gun'];ix={n:i for i,n in enumerate(names)}
J=json.load(open(H+'host_new.json'));m=J['man'];D=lambda s,t:np.frombuffer(base64.b64decode(s),t);zup=lambda a:np.stack([a[:,0],-a[:,2],a[:,1]],1).astype(float)
def model(d,nb):
    P=zup(D(d['pos'],np.float32).reshape(-1,3));si,sw=D(d['si'],np.uint8).reshape(-1,4),D(d['sw'],np.uint8).reshape(-1,4)/255.;W=np.zeros((len(P),nb));[np.add.at(W,(np.arange(len(P)),si[:,k]),sw[:,k]) for k in range(4)];return P,D(d['idx'],np.uint16).reshape(-1,3).astype(int),W,D(d['part'],np.uint8),D(d['col'],np.uint8).reshape(-1,3).astype(float) if d.get('col') else np.full((len(P),3),255.)
C_=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])
def anim(d,clip,f):A=D(d['anim'],np.float32).reshape(-1,d['nf'],d['nb'],12)[d['clips'].index(clip),f].reshape(-1,3,4);A=np.concatenate([A,np.tile([[[0,0,0,1.]]],(len(A),1,1))],1);return C_@A@np.linalg.inv(C_)
MP,MI,MW,Mp,Mc=model(m['lod'][0],20);HP,HI,HW,Hp,Hc=model(J['horse']['lod'][0],J['horse']['nb'])
MAN=dict(P=MP,W=MW,U=np.zeros((len(MP),2)),I=MI,part=Mp,names=m['names']);P_=MP;I_=MI;pn=m['names'];part=Mp
a=S0.index('def bw(');b=S0.index('# ---------- сидя');exec(S0[a:b])
tri=lambda F:np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]);full=lambda n,c:np.full((n,3),c,float)
def man_(keep_drop,clip,f,tint):
    k=~np.isin(Mp[MI[:,0]],[pn.index(x) for x in keep_drop if x in pn]);c=Mc.copy();t=np.isin(Mp,[pn.index(x) for x in('coat','pola','polas')]);c[t]=np.array(tint)*(.6+.4*Mc[t].mean(1,keepdims=True)/255);return posed(MP,MW,anim(m,clip,f)),MI[k],c
drop=['turban','tricorn','shako','stcap','stock','barrel','bands','belts','epaul','burka','polas','v_kryuk','v_posoh','v_uzel','v_shtuka','v_otrez','sheath','silver','hilt','sabre','sabmet','sabhilt','gazyr','gazcap','shtyk']
def horse_(clip,f,tint=(.55,.40,.30)):
    hn=J['horse']['names'];k=~np.isin(Hp[HI[:,0]],[hn.index(x) for x in('shabrack','holsters','caparison','felt','arch','zin') if x in hn]);return posed(HP,HW,anim(J['horse'],clip,f)),HI[k],Hc.copy()
def ditya():   # ребёнок за спиной в шали
    P=[((0,1.9,4.0),(0,2.05,5.4),.95,.88,.5,(1,.85,1)),((0,1.95,5.4),(0,1.8,6.2),.80,.5,.4),((0,1.75,6.75),(0,1.75,6.95),.62,.62,.12),((0,1.8,7.15),(0,1.8,7.35),.64,.48,.06)]
    V,F=solid(P,.13,.4);c=np.where((V[:,2]>6.35)[:,None],[214.,164,128],[150.,62,48]);c[V[:,2]>7.12]=[58,92,104];f=(V[:,2]>6.35)&(V[:,1]>1.95);c[f&(V[:,2]<7.12)]=[60,44,34];return V,F[:,::-1],bw(len(V),chest=np.ones(len(V))),c
def perevyaz():   # шаль, которой он привязан: крест-накрест через плечо
    t=np.linspace(0,2*np.pi,49);A=[]
    for w in(-.42,0,.42):A.append(np.stack([2.05*np.sin(t),-.15-1.95*np.cos(t)*np.where(np.cos(t)<0,1.35,1),4.55+1.15*np.sin(t+.35)+w],1))
    A=np.array(A);V=A.reshape(-1,3);return V,tri(grid(A)),bw(len(V),chest=np.ones(len(V))),full(len(V),(150,62,48))
def nomad(f):
    A=anim(m,'rw',f);O=[]
    k=np.isin(Mp[MI[:,0]],[pn.index(x) for x in('head','handL','handR','undL','undR','legL','legR','bootL','bootR')]);c=Mc.copy();h=Mp==pn.index('head');c[h]=np.clip(c[h]*1.25,0,255);O.append((posed(MP,MW,A),MI[k],c))
    for fn,cl in((lif,(62,78,104)),(baska,(62,78,104)),(kelagayi,(206,188,150)),(konec,(206,188,150)),(araxcin,(140,47,42)),(poyas,(143,138,128))):
        q=fn();O.append((posed(q[0],q[2],A),tri(q[1]) if isinstance(q[1][0],tuple) else np.array(q[1]),full(len(q[0]),cl)))
    k=Mp[MI[:,0]]==pn.index('polas');O.append((posed(MP,MW,A),MI[k],full(len(MP),(140,70,40))))
    for fn in(ditya,perevyaz):V,F,W,c=fn();O.append((posed(V,W,A),F,c))
    return O+[horse_('rw' if 'rw' in J['horse']['clips'] else J['horse']['clips'][0],f)]
move=lambda O,dx,dy=0:[(V+[dx,dy,0],F,c) for V,F,c in O]
def zver(n,clip,t,tint=None):K=KIND[n]();V,F,W,c,fx,_=mesh(K,K['res']*1.25);return[(posed(V,W,frame(K,clip,t)),F,paint(K,c,fx,tint))]
if __name__=='__main__':
    yaw=float(sys.argv[1]) if len(sys.argv)>1 else 58;print(J['horse']['clips'],m['clips']);W,HH=1700,520;ims=[]
    ty=yarmo();par=zver('ox','walk',.1)+move(zver('ox','walk',.1,(.50,.47,.42)),GAP)+[(ty[0],ty[1],full(len(ty[0]),(112,80,50)))]
    ims.append(rast([],1,1,1,0,0,0) if 0 else np.concatenate([rast(par,820,HH,19,400,HH-60,yaw),rast(man_(drop,'mi',0,(120,96,66)) and [man_(drop,'mi',0,(120,96,66))],300,HH,19,150,HH-60,yaw-30),rast([horse_(J['horse']['clips'][0],4)],580,HH,19,280,HH-60,yaw)],1))
    ims.append(np.concatenate([rast(nomad(4),560,HH,18,280,HH-50,yaw),rast(nomad(4),560,HH,18,280,HH-50,-140),rast(zver('ram','stand',.2,(.42,.31,.22)),290,HH,19,150,HH-60,yaw),rast(zver('dog','walk',.45),290,HH,19,150,HH-60,yaw)],1))
    ims.append(np.concatenate([rast(zver('sheep','walk',.1),425,HH-160,30,215,HH-200,yaw),rast(zver('sheep','graze',.3,(.42,.31,.22)),425,HH-160,30,215,HH-200,yaw),rast(zver('ox','graze',.3),425,HH-160,17,215,HH-200,yaw),rast(zver('dog','stand',.3),425,HH-160,30,215,HH-200,yaw-90)],1))
    Image.fromarray(np.concatenate(ims).clip(0,255).astype('uint8')).save(H+'list34.png')
