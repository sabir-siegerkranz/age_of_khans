"""Сетки одежды без Blender: проверка, что считаются. python proverka.py -> proverka.png (спереди, сбоку, сзади)"""
import re,os,numpy as np,math
from PIL import Image,ImageDraw
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zhen.py')).read();a=s.index('def bw(');b=s.index('def lif():');c=s.index('# ---------- сидя');d=s.index('# ---------- позы')
nb=20;names=['root','spine','chest','neck','head','clavL','uarmL','farmL','handL','thighL','shinL','footL','clavR','uarmR','farmR','handR','thighR','shinR','footR','gun'];ix={n:i for i,n in enumerate(names)};ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
exec(s[a:b]);exec(s[c:d]);L=dict(plat=[kelagayi,konec,araxcin,baska,yubka,poyas],chadra=[chadra],cross=[lap_cross],sid=[lap_zh],edge=[lap_edge])
COL=[(214,196,160),(200,170,130),(150,50,44),(60,90,100),(130,60,54),(150,146,136)];im=Image.new('RGB',(5*4*190,460),(120,104,80));k=0
for n,fs in L.items():
    P=[];
    for i,f in enumerate(fs):V,F,W=f()[:3];assert np.isfinite(V).all() and np.allclose(W.sum(1),1),n;P+=[(V[list(q)],COL[i]) for q in F]
    for y in(-25,60,150,215):
        a=np.radians(y);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);t=.2;R=np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]])@R;D=ImageDraw.Draw(im);Q=[]
        for q,c in P:v=q@R.T;nn=np.cross(v[1]-v[0],v[2]-v[0]);nn/=np.linalg.norm(nn)+1e-9;nn=nn if nn[1]<0 else -nn;Q.append((v[:,1].mean(),v,tuple(int(x*(.4+.65*max(0,nn@[.45,-.6,.66]))) for x in c)))
        for _,v,c in sorted(Q,key=lambda q:-q[0]):D.polygon([(k*190+95+x*20,235-z*20) for x,_,z in v],fill=c)
        k+=1
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'proverka.png'))
