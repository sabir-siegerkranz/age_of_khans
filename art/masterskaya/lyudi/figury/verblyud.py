from risunok import *
P,X,F,c,p=part(C); nrm=D(C['nor'],np.int16) if 0 else None
# нормали по граням
def normals(V,F):
    n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); N=np.zeros_like(V); [np.add.at(N,F[:,k],n) for k in range(3)]; 
    key=np.round(V,3); _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); S=np.zeros((inv.max()+1,3)); np.add.at(S,inv,N); N=S[inv]; return N/(np.linalg.norm(N,axis=1)[:,None]+1e-9)
def maski(P):
    x,y,z=P.T; r=.35*np.sin(x*3.1+z*2.3)*np.sin(y*2.7+z*1.1)
    head=ss(19.0,19.9,y+(z-13.)*.25+r*.5)*ss(11.4,12.2,z)
    neck=ss(6.6,8.4,z+r)*(1-head)*ss(11.2,12.2,y)             # грива: вся шея от холки до затылка и горло
    crown=ss(21.4,22.0,y)*ss(11.,11.6,z)*ss(15.2,14.2,z)
    hump=ss(20.1,21.0,y+r)*ss(7.,5.,z)
    arm=ss(9.4,10.4,y+r)*ss(13.8,12.8,y)*ss(.5,1.3,z)*ss(1.0,1.5,abs(x))*(1-neck)
    muz=head*ss(15.2,16.6,z)
    return head,neck,crown,hump,arm,muz
def nov(P,c,coat):
    d=star(P,c,coat); g=(d@[.3,.59,.11])[:,None]; head,neck,crown,hump,arm,muz=maski(P)
    base=coat*(.85+.35*np.clip(c.mean(1)/.31,.5,1.3))[:,None]; base=mix(base,np.array([.40,.255,.13])*np.ones_like(base),np.full(len(P),.45))
    dark=np.array([.075,.036,.016])*(1+.35*np.sin(P[:,0]*5+P[:,1]*4)*np.sin(P[:,2]*3.3))[:,None]
    k=np.clip(np.maximum.reduce([neck*.92,crown*.9,hump*.9,arm*.7]),0,1); base=mix(base,dark,k); return mix(base,np.array([.50,.37,.23])*np.ones_like(base),muz*.5)
N=normals(P,F)
def obyem(P):
    head,neck,crown,hump,arm,muz=maski(P); w=1+.35*np.sin(P[:,1]*4.1+P[:,2]*3.3)*np.sin(P[:,0]*4.); d=(.62*neck+.35*crown+.55*hump+.30*arm)*w; ring=np.exp(-((P[:,1]-RY)*NY+(P[:,2]-RZ)*NZ)**2/.5)*(P[:,2]>11)*(P[:,1]<19.2); return d*(1-.9*ring)
 
h=(p==1)&(P[:,1]<18.5); hp=P[h]; hp=hp[hp[:,1]>np.percentile(hp[:,1],35)]; c0=hp.mean(0); u,s_,vt=np.linalg.svd((hp-c0)[:,1:]-0); NY,NZ=vt[1]; RY,RZ=c0[1:]; print('ошейник',c0.round(2),'нормаль',NY.round(2),NZ.round(2),P[h].min(0).round(1),P[h].max(0).round(1))
M=A[0,5]; si=D(C['si'],np.uint8).reshape(-1,4); sw=D(C['sw'],np.uint8).reshape(-1,4)/255.
def poza(P): return np.einsum('nk,nkij,nj->ni',sw,M[si],np.c_[P,np.ones(len(P))])
P2=P+N*(obyem(P)*(p==0))[:,None]; X2=poza(P2)
if __name__=='__main__':
    im=Image.new('RGB',(1500,1120))
    for r,(XX,f) in enumerate(((X,star),(X2,nov))):
        for k,(y,pi_,sc,pkn,co) in enumerate(((0,.72,14,'pack1',0),(40,.72,14,'pack0',1),(90,.15,12.5,'pack2',3))):
            pk=part(H[pkn]); im.paste(ris([(XX,F,np.where((p==0)[:,None],f(P,lin(c),COAT[co]),lin(c))),(pk[1],pk[2],lin(pk[3]))],y,pi_,sc,500,560,250,400),(k*500,r*560))
    # размер игры
    for r,(XX,f) in enumerate(((X,star),(X2,nov))):
        pk=part(H['pack1']); t=ris([(XX,F,np.where((p==0)[:,None],f(P,lin(c),COAT[0]),lin(c))),(pk[1],pk[2],lin(pk[3]))],0,.72,4.2,100,130,50,90); im.paste(t,(0,r*560))
    im.save('verblyud.png')
