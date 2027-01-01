import numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
def field(prims,lo,hi,res):
    g=[np.arange(lo[i],hi[i]+res,res) for i in range(3)]; X=np.stack(np.meshgrid(*g,indexing='ij'),-1); D=np.full(X.shape[:3],9.)
    for pr in prims:
        a,b,r1,r2=np.array(pr[0],float),np.array(pr[1],float),pr[2],pr[3]; k=pr[4] if len(pr)>4 else .2; sc=np.array(pr[5] if len(pr)>5 else (1,1,1),float)
        # sc squashes the primitive about its axis midpoint
        m=(a+b)/2; P=(X-m)/sc; A=(a-m)/sc; Bb=(b-m)/sc; ab=Bb-A; L=max(ab@ab,1e-9); t=np.clip(((P-A)@ab)/L,0,1); d=(np.linalg.norm(P-A-t[...,None]*ab,axis=-1)-(r1+t*(r2-r1)))*sc.min()
        if k<0: h=np.clip(.5-.5*(d+D)/-k,0,1); D=D*(1-h)+(-d)*h+(-k)*h*(1-h); continue
        h=np.clip(.5+.5*(D-d)/k,0,1); D=D*(1-h)+d*h-k*h*(1-h)
    return D
def solid(prims,res=.1,sm=.0,pad=.6,disp=None):
    pts=np.array([p for pr in prims for p in pr[:2]]); rm=max(max(pr[2],pr[3])*max(pr[5] if len(pr)>5 else (1,)) for pr in prims)+pad
    lo,hi=pts.min(0)-rm,pts.max(0)+rm; D=field(prims,lo,hi,res)
    if sm: D=gaussian_filter(D,sm)
    v,f,_,_=marching_cubes(D,0,spacing=(res,)*3); return v+lo,f[:,::-1]
