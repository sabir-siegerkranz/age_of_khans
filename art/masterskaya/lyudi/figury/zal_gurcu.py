from zal import *
from PIL import ImageChops
N=dict(PL); N.update(petitioner=(-.74,3.72,.03,math.pi+.22),scribe=(1.16,2.55,.03,-1.9),ulema=(2.10,5.0,.03,-.55),guard2=(2.58, 4.55, 0, -.8),poet=(-3.02,3.34,0,1.05),bek=(-3.12,4.50,0,.95),general=(-3.10, 5.40, 0, .5),guard1=(1.62,6.25,0,-.25),heir=(-1.80,4.90,.03,.5))
a=Image.open(T+'shots/art-40-gurcu-proba.jpg').convert('RGB'); 
def grade(im):
    im=im.resize((W,H_),Image.LANCZOS); q=np.asarray(im).astype(float)/255
    # красная лампа долой: берём соседний столбец
    q[372:468,1140:1176]=q[372:468,1100:1136]; q[468:640,1140:1176]=q[468:640,1178:1214]
    l=lin(q); M=Image.new('L',(W,H_),0); d=ImageDraw.Draw(M); col=(-3.55,-1.42,1.22,3.45); f=lambda x,t:pr((x+.78*t,6.75-.52*t,.03))[:2]
    for i in range(3): d.polygon([f(col[i]+.13,2.4),f(col[i+1]-.13,2.4),f(col[i+1]-.13,7.6),f(col[i]+.13,7.6)],fill=255)
    m=np.asarray(M.filter(ImageFilter.GaussianBlur(5))).astype(float)/255; yy=np.arange(H_)[:,None]; m=m*ss(560,600,yy)   # свет по ковру полосами
    sky=ss(460,200,yy)*ss(.22,.45,l.mean(2))*ss(315,330,np.arange(W)[None])*ss(1318,1306,np.arange(W)[None])*(yy>60); l=l*np.array([1.05,.95,.80]); l=l*(1-.12*sky[...,None])+sky[...,None]*np.array([.16,.085,.02]); l=l*(.62+1.55*m[...,None]*np.array([1.18,.92,.62]))*(1.45-.40*ss(540,660,yy))[...,None]
    xx=np.arange(W)[None]; l=l*(1-.45*ss(1150,1440,xx)*ss(250,800,yy))[...,None]; return Image.fromarray((np.clip(srgb(l),0,1)*255).astype('uint8'))
g=grade(a); im,G=risuy(g,N); im.save('zal2.png')
lic={k:((v[0]+v[2])//2,v[1]) for k,v in G.items()}; print(N); print({k:tuple(int(q) for q in v) for k,v in G.items()})
