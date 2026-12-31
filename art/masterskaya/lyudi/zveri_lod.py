"""Лёгкие копии зверей из zveri.json: сверху вниз близкая, обычная, дальняя; каждая ещё и в размере, в каком её видно"""
from list34 import *
Z=json.load(open(H+'zveri.json'));rows=[]
for lv in range(3):
    r=[]
    for n,c in(('ox','og'),('ox','ow'),('sheep','sw'),('ram','rg'),('dog','dw')):
        d=Z[n];L=d if lv==0 else d['lod'][lv-1];V,F,W,p,col=model(L,d['nb']);C=np.where(p[:,None]==1,col,col*np.array(d['tint'])*1.1);A=anim(d,c,3);r.append(rast([(posed(V,W,A),F,C)],340,280,15 if n=='ox' else 26,170,240,58))
    rows.append(np.concatenate(r,1))
Image.fromarray(np.concatenate(rows).clip(0,255).astype('uint8')).save(H+'zveri_lod.png')
