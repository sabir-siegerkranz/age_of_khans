import peshiy as p; from risunok import *
from PIL import ImageFilter,ImageEnhance
T=G+'../khanates-team/'
C_,Tg,fo=(1.15,-1.55,1.68),(-.10,5,1.42),26.5; W,H_=1440,810
nz=lambda v:np.array(v,float)/np.linalg.norm(v); Fw=nz(np.subtract(Tg,C_)); Rx=nz(np.cross(Fw,[0,0,1])); Up=np.cross(Rx,Fw)
def pr(q): d=np.asarray(q)-np.array(C_); z=d@Fw; k=fo/36*W/z; return W/2+(d@Rx)*k,H_/2-(d@Up)*k,z
PL={'khan':(0,5.70,.385,.06),'heir':(-1.72,4.92,.03,.55),'ulema':(1.98,5.05,.03,-.55),'general':(-3.,5.20,0,.55),'bek':(-3.10,4.55,0,.85),'poet':(-3.02,3.62,0,1.1),'bazaar':(2.78,3.55,.03,-1.05),'scribe':(1.38,2.60,.03,-1.75),'petitioner':(-.60,3.45,.03,math.pi+.16),'guard1':(-2.75,6.3,0,.4),'guard2':(2.6,4.45,0,-.75)}
K=dict(khan=('b08a34','t','efe7d6','7a2420'),heir=('2f5f40','t','d9c48e','8e2a26'),ulema=('17141a','k','121012','17141a'),general=('5e1626','p','3a2618','c8a860'),bek=('2a3f66','p','8a7c6a','9a3a2a'),poet=('4a3a5a','p','7a4a24','d6c090'),bazaar=('6a4a2c','p','241c18','4a6a72'),petitioner=('3c4a3a','p','8a7a62','b8a884'),guard1=('3a4a3a','p','1b1613','8a2a2a'),guard2=('8e3a2a','p','2a1c14','e0d2aa'),scribe=('3c4a5c','p','4a3626','d0bf96'))
hx=lambda s:lin(np.array([int(s[i:i+2],16) for i in(0,2,4)])/255.)
nm=p.nm; stoyat={'general','bek','poet','petitioner','guard1','guard2'}; sc=.0985
base=[n for n in nm if n in('coat','undL','undR','legL','legR','head','handL','handR','beard','stache','bootL','bootR','collar','belt','sash')]
def chel(n,PL=PL):
    x,y,z,a=PL[n]; co,hat,hc,ro=K[n]; cl='sb' if n in stoyat else 'sit'; X=p.mpose(cl,3).copy(); pk=lambda q:p.pt==nm.index(q)
    use=base+(['pola'] if n in stoyat else ['lapc'])+(['turban'] if hat=='t' else ['papaq']); col=np.zeros((len(X),3))+.1
    for q in('coat','pola','lapc'): col[pk(q)]=hx(co)
    for q in('undL','undR','collar','sash','belt'): col[pk(q)]=hx(ro)
    for q in('head','handL','handR'): col[pk(q)]=hx('c89c7c')
    for q in('beard','stache','bootL','bootR','legL','legR'): col[pk(q)]=hx('2a1d14')
    if n=='bek': 
        for q in('beard','stache'): col[pk(q)]=hx('c8c0b2')
    k=pk('turban' if hat=='t' else 'papaq'); col[k]=hx(hc)
    if hat=='k': c=X[k].mean(0); X[k]=c+(X[k]-c)*[.95,1.7,.95]+[0,.9,0]
    kp=np.isin(p.pt[p.F[:,0]],[nm.index(q) for q in use]); F=p.F[kp]; v=np.unique(F); X=X-[X[v][:,0].mean(),X[v][:,1].min(),X[v][:,2].mean()]; X=X*sc
    Q=np.c_[X[:,0],-X[:,2],X[:,1]]; ca,sa=math.cos(a),math.sin(a); Q=np.c_[Q[:,0]*ca-Q[:,1]*sa,Q[:,0]*sa+Q[:,1]*ca,Q[:,2]]+[x,y,z]; return Q,F,col
def risuy(bg,PL=PL,sun=(-.78,.52,.37)):
    S=2; im=bg.resize((W*S,H_*S),Image.LANCZOS); sh=Image.new('L',im.size,0); ds=ImageDraw.Draw(sh); G={}
    for n,(x,y,z,a) in PL.items():
        for r,o in((.42,60),(.30,90)): 
            pts=[pr((x+.18+r*math.cos(t),y-.1+r*math.sin(t),z+.01))[:2] for t in np.linspace(0,6.28,30)]; ds.polygon([(u*S,v*S) for u,v in pts],fill=o+60)
    im=Image.composite(Image.new('RGB',im.size,(18,10,8)),im,sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.8))); dr=ImageDraw.Draw(im); s=nz(sun)
    for n in sorted(PL,key=lambda n:-pr(PL[n][:3])[2]):
        Q,F,col=chel(n,PL); u,v,z=pr(Q); t=Q[F]; N=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; cen=t.mean(1); vis=((np.array(C_)-cen)*N).sum(1)>0
        L=.20+.20*np.clip(N[:,2],0,1)+1.15*np.clip(N@s,0,1)+.38*np.clip(N@nz((.3,-1,.5)),0,1); c=np.clip(srgb(col[F].mean(1)*L[:,None]*[1.06,.97,.84]),0,1)*255
        for i in sorted(np.where(vis)[0],key=lambda i:-z[F[i]].mean()): dr.polygon([(S*u[j],S*v[j]) for j in F[i]],fill=tuple(int(q) for q in c[i]))
        G[n]=(u[np.unique(F)].min(),v[np.unique(F)].min(),u[np.unique(F)].max(),v[np.unique(F)].max())
    return im.resize((W,H_),Image.LANCZOS),G
if __name__=='__main__':
    a=Image.open(T+'shots/art-40-gurcu-proba.jpg').convert('RGB'); im,G=risuy(a); im.save('zal1.png'); print({k:tuple(int(q) for q in v) for k,v in G.items()})
