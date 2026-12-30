import os;HERE=os.path.dirname(os.path.abspath(__file__))+'/'
os.chdir(HERE)
# own ornament: carpet by knots, shebeke glass, wall painting
import math,random
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
random.seed(4)
RED=(128,26,24);DK=(18,24,48);IV=(226,206,164);OC=(190,126,42);GR=(44,82,62);BL=(38,70,112);RS=(176,74,58)
def carpet(o,W=240,H=384,field=RED,alt=DK):
    m=Image.new('RGB',(W,H),alt);d=ImageDraw.Draw(m)
    def frame(a,b,c):d.rectangle((a,a,W-1-a,H-1-a),fill=c);
    frame(0,0,DK);frame(3,0,OC);frame(5,0,alt);
    # main border, stepped S/leaf motif
    def bord(a,w,bg,cols,step):
        d.rectangle((a,a,W-1-a,H-1-a),fill=bg)
        def mot(cx,cy,c,v):
            r=w//2-2
            for k in range(-r,r+1):
                q=r-abs(k)
                if v:d.line((cx-q,cy+k,cx+q,cy+k),fill=c)
                else:d.line((cx+k,cy-q,cx+k,cy+q),fill=c)
            for k in range(-r//2,r//2+1):
                q=r//2-abs(k);d.line((cx-q,cy+k,cx+q,cy+k),fill=IV if c!=IV else RED)
            d.point((cx,cy),fill=DK)
        n=round((W-2*a-w)/step);s=(W-2*a-w)/n
        for i in range(n+1):
            c=cols[i%len(cols)]
            for y in(a+w//2,H-1-a-w//2):mot(round(a+w/2+i*s),y,c,0)
        n=round((H-2*a-w)/step);s=(H-2*a-w)/n
        for i in range(n+1):
            c=cols[i%len(cols)]
            for x in(a+w//2,W-1-a-w//2):mot(x,round(a+w/2+i*s),c,1)
    bord(6,9,IV,[RED,BL,GR],10);d.rectangle((15,15,W-16,H-16),fill=OC);bord(17,22,alt,[RS,OC,IV,GR],21);d.rectangle((39,39,W-40,H-40),fill=OC);bord(41,9,IV,[BL,RED],10)
    d.rectangle((50,50,W-51,H-51),fill=DK);d.rectangle((52,52,W-53,H-53),fill=field)
    # fillers
    def star(cx,cy,r,c,e):
        for k in range(-r,r+1):
            q=r-abs(k);d.line((cx-q,cy+k,cx+q,cy+k),fill=c)
        d.rectangle((cx-r*7//10,cy-r*7//10,cx+r*7//10,cy+r*7//10),fill=c)
        for k in range(-r//2,r//2+1):
            q=r//2-abs(k);d.line((cx-q,cy+k,cx+q,cy+k),fill=e)
    for y in range(62,H-60,15):
        for x in range(62,W//2+1,15):
            c=[OC,IV,BL,GR,RS][((x//15)*3+(y//15)*2)%5] if True else 0
            for xx in(x,W-1-x):star(xx,y,4,c,DK)
    # three sunburst medallions
    for cy in(H//2-92,H//2,H//2+92):
        cx=W//2
        for k in (list(range(1,16,2))+list(range(0,16,2))):
            a=k*math.pi/8
            L=50 if k%2==0 else 41
            for t in np.linspace(18,L,60):
                w=6.5*(1-(t-18)/(L-18))+1.5
                p=(cx+t*math.cos(a),cy+t*math.sin(a)*.88)
                d.rectangle((p[0]-w,p[1]-w,p[0]+w,p[1]+w),fill=DK if k%2 else IV)
            for t in np.linspace(18,L-8,40):
                w=4*(1-(t-18)/(L-18))+.6
                p=(cx+t*math.cos(a),cy+t*math.sin(a)*.88)
                d.rectangle((p[0]-w,p[1]-w,p[0]+w,p[1]+w),fill=OC if k%2 else BL)
        star(cx,cy,25,DK,DK);star(cx,cy,22,IV,RED);star(cx,cy,12,GR,IV);star(cx,cy,5,RED,OC)
    # abrash: rows vary in dye
    a=np.asarray(m).astype(float);n=np.random.RandomState(2)
    ab=np.cumsum(n.normal(0,.012,H));ab-=np.linspace(ab[0],ab[-1],H);a*=(1+np.clip(ab,-.14,.14))[:,None,None]
    a*=n.normal(1,.055,(H,W,1));m=Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((W*8,H*8),Image.NEAREST)
    k=np.asarray(m).astype(float);yy,xx=np.mgrid[0:H*8,0:W*8];kn=.9+.1*np.abs(np.sin(xx*math.pi/8))*np.abs(np.sin(yy*math.pi/8+(xx//8%2)*.6));Image.fromarray(np.clip(k*kn[...,None],0,255).astype('uint8')).save(o)
carpet('carpet1.png');carpet('carpet2.png',200,420,(34,44,82),(110,26,26))
# shebeke: 8-point stars and crosses. returns colour glass + lattice mask
def sheb(o,nx,ny,S=170):
    W,H=nx*S,ny*S;K=2
    g=Image.new('RGB',(W*K,H*K),(240,214,150));d=ImageDraw.Draw(g);l=Image.new('L',(W*K,H*K),0);e=ImageDraw.Draw(l)
    s=S*K;P=[(196,24,22),(20,62,176),(240,150,24),(18,122,72),(250,232,190)]
    def poly(p,c,w=11):
        d.polygon(p,fill=c);e.line(p+[p[0],p[1]],fill=255,width=w,joint='curve')
    for j in range(-1,ny+1):
        for i in range(-1,nx+1):
            cx,cy=(i+.5)*s,(j+.5)*s;R=s*.5;r=R*.7654
            st=[(cx+(R if k%2==0 else r)*math.cos(k*math.pi/8),cy+(R if k%2==0 else r)*math.sin(k*math.pi/8)) for k in range(16)]
            c=P[[0,1][(i+j)%2]];poly(st,c)
            q=[(cx+R*.52*math.cos(k*math.pi/4+math.pi/8),cy+R*.52*math.sin(k*math.pi/4+math.pi/8)) for k in range(8)]
            for k in range(8):
                a=q[k];b=q[(k+1)%8];t=st[(2*k+2)%16];poly([a,t,b],P[2] if k%2 else P[4],8)
                e.line([a,st[(2*k+1)%16]],fill=255,width=8)
            poly(q,P[3] if (i+j)%2 else P[2],9)
            z=[(cx+(R*.4 if k%2==0 else R*.2)*math.cos(k*math.pi/8),cy+(R*.4 if k%2==0 else R*.2)*math.sin(k*math.pi/8)) for k in range(16)];poly(z,P[4] if (i+j)%2 else P[0],6)
            # cross at the corner
            X,Y=(i+1)*s,(j+1)*s;poly([(X-s*.12,Y),(X,Y-s*.12),(X+s*.12,Y),(X,Y+s*.12)],P[(i*2+j)%2+1],7)
    g=g.resize((W,H),Image.LANCZOS);l=l.resize((W,H),Image.LANCZOS)
    n=np.random.RandomState(1);a=np.asarray(g).astype(float);b=np.asarray(Image.fromarray((n.rand(H//30,W//30)*255).astype('uint8')).resize((W,H),Image.BICUBIC)).astype(float)/255
    g=Image.fromarray(np.clip(a*(.75+.4*b[...,None]),0,255).astype('uint8'));g.save(o+'_g.png');l.save(o+'_l.png')
sheb('sheb',6,9)
# wall painting: vases with branches in a panel, own drawing, on warm plaster
def panel(o,W=900,H=1500,bg=(206,178,128)):
    m=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(m)
    for a,c in((0,(108,38,28)),(26,(214,170,84)),(36,(36,66,88)),(92,(214,170,84)),(100,bg)):d.rectangle((a,a,W-1-a,H-1-a),fill=c)
    for t in range(0,2*(W+H),62):   # border blossoms
        for (x,y) in ([(64,t)] if t<H else [])+([(W-64,t)] if t<H else [])+([(t,64)] if t<W else [])+([(t,H-64)] if t<W else []):
            for k in range(6):
                q=k*math.pi/3;d.ellipse((x+11*math.cos(q)-8,y+11*math.sin(q)-8,x+11*math.cos(q)+8,y+11*math.sin(q)+8),fill=(196,70,52) if (t//62)%2 else (226,196,140))
            d.ellipse((x-6,y-6,x+6,y+6),fill=(230,180,70))
    cx=W//2
    def leaf(x,y,a,L,c):
        p=[(x,y)]
        for s in(1,-1):
            r=[(x+L*t*math.cos(a)+s*L*.2*math.sin(math.pi*t)*-math.sin(a),y+L*t*math.sin(a)+s*L*.2*math.sin(math.pi*t)*math.cos(a)) for t in np.linspace(0,1,12)]
            p+=r if s==1 else r[::-1]
        d.polygon(p,fill=c)
    def fl(x,y,r,c):
        for k in range(8):
            q=k*math.pi/4;d.ellipse((x+r*.62*math.cos(q)-r*.42,y+r*.62*math.sin(q)-r*.42,x+r*.62*math.cos(q)+r*.42,y+r*.62*math.sin(q)+r*.42),fill=c)
        d.ellipse((x-r*.4,y-r*.4,x+r*.4,y+r*.4),fill=(228,176,70));d.ellipse((x-r*.16,y-r*.16,x+r*.16,y+r*.16),fill=(110,40,28))
    y0=H-330;random.seed(9)
    for i in range(7):
        side=-1 if i%2 else 1;yy=y0-60-i*118;L=250-i*18
        for s in(1,-1):
            pr=None
            for t in np.linspace(0,1,40):
                x=cx+s*L*math.sin(t*2.3)*.98;y=yy-L*.55*t**1.6+40*(1-t)
                if pr:d.line((pr,(x,y)),fill=(52,84,56),width=9)
                pr=(x,y)
                if int(t*39)%6==3:
                    leaf(x,y,-math.pi/2+s*(.9 if int(t*39)%12==3 else 2.2),56,(62,104,68))
            fl(pr[0],pr[1],50-i*3,[(178,44,38),(44,82,124),(206,96,60)][i%3])
    d.line((cx,y0,cx,190),fill=(52,84,56),width=12);fl(cx,215,62,(178,44,38))
    v=[(0,-40),(60,-46),(54,-10),(112,70),(120,120),(76,186),(44,204),(70,226),(0,226)]
    d.polygon([(cx+x,y0+y) for x,y in v]+[(cx-x,y0+y) for x,y in v[::-1]],fill=(38,72,104));d.line((cx-116,y0+92,cx+116,y0+92),fill=(222,176,84),width=12);d.line((cx-60,y0-34,cx+60,y0-34),fill=(222,176,84),width=8)
    a=np.asarray(m.filter(ImageFilter.GaussianBlur(1.2))).astype(float);n=np.random.RandomState(3)
    big=np.asarray(Image.fromarray((n.rand(14,9)*255).astype('uint8')).resize((W,H),Image.BICUBIC)).astype(float)/255;a*=(.8+.3*big)[...,None]*n.normal(1,.03,(H,W,1))
    Image.fromarray(np.clip(a,0,255).astype('uint8')).save(o)
panel('panel.png')
