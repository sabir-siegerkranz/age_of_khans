from risunok import *
m=H['man']; P=arr(m['pos'],np.float32,3); F=D(m['idx'],np.uint16).reshape(-1,3).astype(int) if isinstance(m['idx'],str) else None
pt=D(m['part'],np.uint8); nm=m['names']
for n in('stock','barrel','bands','sabre','sheath','hilt','head','papaq','handR','coat'):
    k=pt==nm.index(n); print(n,k.sum(),P[k].min(0).round(1),P[k].max(0).round(1))
A2=D(m['anim'],np.float32).reshape(-1,m['nf'],m['nb'],3,4); si=D(m['si'],np.uint8).reshape(-1,4); sw=D(m['sw'],np.uint8).reshape(-1,4)/255.
def mpose(cl,f): return np.einsum('nk,nkij,nj->ni',sw,A2[m['clips'].index(cl),f][si],np.c_[P,np.ones(len(P))])
for cl in('mi','mc'):
    X=mpose(cl,4)
    for n in('stock','barrel','sheath','sabre','head','papaq','handR'): k=pt==nm.index(n); print(cl,n,X[k].min(0).round(1),X[k].max(0).round(1))
drop=['turban','tricorn','shako','stcap','bands0','belts','epaul','burka','polas','v_kryuk','v_posoh','v_uzel','v_shtuka','v_otrez','v_chay','v_motyga','v_meshok','v_koromyslo','v_molot','lapc','lape','sash','locks']
col=np.full((len(P),3),.10)
for n,c_ in dict(coat=(.10,.06,.035),pola=(.10,.06,.035),head=(.45,.27,.17),handL=(.45,.27,.17),handR=(.45,.27,.17),papaq=(.015,.012,.01),beard=(.02,.015,.01),stache=(.02,.015,.01),stock=(.30,.15,.065),barrel=(.15,.155,.165),bands=(.34,.27,.15),bootL=(.05,.03,.02),bootR=(.05,.03,.02),sheath=(.4,.05,.05),sabre=(.05,.05,.05),silver=(.6,.6,.6),sabmet=(.6,.6,.6),sabhilt=(.6,.6,.6)).items(): col[pt==nm.index(n)]=c_
keep=~np.isin(pt[F[:,0]],[nm.index(x) for x in drop if x in nm])
if __name__=='__main__':
    im=Image.new('RGB',(1500,500)); X=mpose('mi',4)
    for k,(y,p_) in enumerate(((0,.72),(30,.5),(-40,.5),(180,.5),(90,.3))): im.paste(ris([(X,F[keep],col)],y,p_,24,300,500,150,330),(k*300,0))
    im.save('pesh.png')
