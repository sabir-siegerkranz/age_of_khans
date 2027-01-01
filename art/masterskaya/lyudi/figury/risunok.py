import json,base64,numpy as np,sys,math
from PIL import Image,ImageDraw
import os; G=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../..')+'/'
H=json.load(open(G+'src/model/host.json')); D=lambda s,t:np.frombuffer(base64.b64decode(s),t)
def arr(o,t,n):
    if isinstance(o,dict):
        if 'same' in o: 
            r=H
            for q in o['same']: r=r[q]
            return arr(r,t,n)
        u=D(o['q'],np.uint16).astype(float).reshape(-1,len(o['lo'])); return (np.array(o['lo'])+u*np.array(o['st'])).reshape(-1,n)
    return D(o,t).reshape(-1,n).astype(float)
C=H['camel']; A=D(C['anim'],np.float32).reshape(-1,C['nf'],C['nb'],3,4)
def part(L,clip='cw',f=5):
    P=arr(L['pos'],np.float32,3); si=D(L['si'],np.uint8).reshape(-1,4); sw=D(L['sw'],np.uint8).reshape(-1,4)/255.
    M=A[C['clips'].index(clip),f]; Ph=np.c_[P,np.ones(len(P))]; X=np.einsum('nk,nkij,nj->ni',sw,M[si],Ph)
    return P,X,D(L['idx'],np.uint16).reshape(-1,3).astype(int),D(L['col'],np.uint8).reshape(-1,3)/255.,D(L['part'],np.uint8)
lin=lambda c:np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4); srgb=lambda c:np.where(c<.0031308,c*12.92,1.055*np.clip(c,0,9)**(1/2.4)-.055)
COAT=[lin(np.array([h>>16,h>>8&255,h&255])/255.) for h in(0x9a663a,0xb08250,0x764c2c,0xa2713e,0x885a30)]
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda a,b,k:a*(1-k[...,None])+b*k[...,None]
def star(P,c,coat):   # как сейчас в правке 4
    l=c; sh=np.maximum(.05,l.mean(1)/.31); so=.6+.5*np.minimum(sh,1.6); d=coat*so[:,None]*(1+(l/.31/sh[:,None]-1)*.35)
    g=(d@[.3,.59,.11])[:,None]; return (g+(d-g)*.62)*.74
def ris(items,yaw,pitch,sc,w,h,ox,oy,sun=(.75,.55,-.2)):
    S=3; im=Image.new('RGB',(w*S,h*S),(150,140,92)); dr=ImageDraw.Draw(im); a=math.radians(yaw); R=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]); cp,sp=math.cos(pitch),math.sin(pitch); Q=[]; s=np.array(sun)/np.linalg.norm(sun)
    for X,F,col in items:
        Y=X@R.T; u=Y[:,0]; v=Y[:,1]*cp-Y[:,2]*sp; z=Y[:,1]*sp+Y[:,2]*cp; T=Y[F]; n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; lit=.55+1.25*np.clip(n@s,0,1)+.25*np.clip(n[:,1],0,1); fc=np.clip(srgb(col[F].mean(1)*lit[:,None]),0,1)*255; front=n@np.array([0,sp,cp])>0
        for i in np.where(front)[0]: Q.append((z[F[i]].mean(),[(S*(ox+u[j]*sc),S*(oy-v[j]*sc)) for j in F[i]],tuple(int(q) for q in fc[i])))
    for _,p,c in sorted(Q,key=lambda q:q[0]): dr.polygon(p,fill=c)
    return im.resize((w,h),Image.LANCZOS)
