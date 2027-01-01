"""Люди для карты: роли, позы, вещи в руках (UI-ТЗ 6.4–6.6). Одна строка ROLES — один человек.
python roli.py W H проходов [имена через запятую] [кадр 0..1] -> roli.png, ряд фигур спереди в три четверти
Позы: 24 кадра, start любой; bake() отдаёт их тем же видом, что anim в host.json."""
from lib import *
T0=lambda n:hr[ix[n]]
#            цель кисти от плеча: (наружу-внутрь x, вперёд -y, вверх z); x дан для левой руки, правая зеркально
POSE={
 'talk': dict(L=(.9,-2.8,-.7),R=(.9,-1.9,-2.9),mv=dict(L=(.25,.15,.35)),turn=10,palm=dict(L=Rax(X,-38))),            # говорит, левая раскрыта, правая прижимает товар
 'think':dict(L=(-1.0,-2.0,-2.7),R=(-1.32,-1.72,.75),mv=dict(R=(0,0,.06)),turn=-8,nod=7,pole=(.35,.5,-1.6)),    # торгуется: рука у бороды, другая держит узел
 'lean': dict(L=(-1.25,-2.45,-1.25),R=(-1.35,-2.35,-.75),mv={},turn=16,bend=9,nod=2),         # опёрся на посох обеими руками
 'staff':dict(L=(.6,-.4,-4.4),R=(1.1,-2.4,-1.0),mv={},turn=12,bend=6),
 'belt': dict(L=(-.9,-1.7,-3.6),R=(-.9,-1.7,-3.6),mv={},turn=12),
 'halter':dict(L=(.6,-.4,-4.4),R=(.9,-2.6,.2),mv={},turn=12),
 'show': dict(L=(-.35,-2.9,-1.9),R=(-.35,-2.9,-1.9),mv=dict(L=(0,0,.10),R=(0,0,.10)),turn=4,nod=6), # держит на руках отрез ткани
}
def pose(t,name):
    if name=='gun':return stand(t)
    q=POSE[name];b=np.sin(2*np.pi*t);bd=q.get('bend',0);rot={'root':Rax(Y,1.5)@Rax(X,bd*.3),'spine':Rax(X,1+bd*.5),'chest':Rax(X,-1.2*b+bd*.3),'neck':Rax(X,-bd*.5),'head':Rax(X,q.get('nod',0)-bd*.3)@Rax(Z,q['turn']+3*np.sin(2*np.pi*t+1))}
    for L,s in(('L',1),('R',-1)):rot['thigh'+L]=Rax(Y,3*s)@Rax(X,(-4 if L=='L' else 2)-bd*.3);rot['shin'+L]=Rax(X,4 if L=='L' else 1)
    M=S.fk(rot)
    for L,s in(('L',1),('R',-1)):
        base=M[ix['clav'+L]];s0=base[:3,:3]@T0('uarm'+L)+base[:3,3];g=np.array(q[L])*[s,1,1]+np.array(q['mv'].get(L,(0,0,0)))*[s,1,1]*b;arm(rot,L,s0+g,q.get('pole',(.8,1,-.4))*np.array([s,1,1]),base)
    for L,r in q.get('palm',{}).items():rot['hand'+L]=r
    M=S.fk(rot);M[:,2,3]+=ground(M);M[ix['gun']]=np.eye(4);return M
def hand(M,L,o=(-.3,-.5,-.5)):s=1 if L=='R' else -1;return (M[ix['hand'+L]]@np.r_[T0('hand'+L)+np.array(o)*[s,1,1],1])[:3]+[0,0,8.15]
# ---------- вещи: в осях фигуры, земля z=0
wood_=lambda:pm('packwood','#5b3b20',.7,0,4,.35,.4)
def crook(M):   # посох пастуха: чуть кривой, с загнутым верхом
    a,b=hand(M,'L'),hand(M,'R');c=(a+b)/2;x,y,z=c;y-=.1;P=[(x+.3,y-1.6,0),(x+.12,y-.7,4),(x,y,z),(x-.1,y+.35,z+3.4),(x-.05,y+.4,z+4.6),(x+.45,y+.35,z+5.3),(x+1.05,y+.3,z+5.0),(x+1.15,y+.3,z+4.3)];o=tube(P,.17,wood_());return [o]
def staff(M):x,y,z=hand(M,'R');return [tube([(x,y,0),(x,y,z+3.4)],.16,wood_())]
def bundle(M,c='#a07a3a'):   # узел покупателя под рукой
    x,y,z=hand(M,'L');return [soft(x-.1,y+.25,z-.85,1.25,1.0,1.05,pm('uz'+c,c,.95,0,7,.35,.6,.1,.3)),tube([(x-.45,y+.2,z-.1),(x-.1,y,z+.35),(x+.3,y+.2,z-.1)],.13,pm('uz'+c,c,.95,0,7,.35,.6,.1,.3))]
def cloth(M,c='#7d2a2a'):   # штука ткани под правой рукой торговца
    x,y,z=hand(M,'R');return [roll(x+.15,y-.1,z+.9,4.6,.58,pm('tk'+c,c,.85,0,10,.2,.3,.05,.4),pm('tk'+c,c,.85,0,10,.2,.3,.05,.4),(.10,.22,1))]
def aba(M):   # отрез на обеих руках
    a,b=hand(M,'L'),hand(M,'R');m=pm('otr','#2f5a6e',.8,0,9,.2,.3,.05,.5);n,k=30,16;V=[]
    for i in range(n+1):
        for j in range(k+1):   # висит с рук: книзу собирается в три складки, край неровный
            u=i/n;v=j/k*2-1;h=max(0,abs(v)-.32)/.68;g=h**.7;w=(u*1.5-.25-.5)*(1-.22*g)+.5+.03*math.sin(u*9)*g;p=b+(a-b)*w;f=math.sin(u*19+.7+.6*h);V.append((p[0],p[1]+np.sign(v)*(min(abs(v),.32)/.32*.42)+(.30*f+.10*math.sin(u*41))*g*(-1 if v<0 else 1),p[2]+.35-.10*math.sin(math.pi*u)*(1-g)-h*((3.2 if v<0 else 2.2)+.35*math.sin(u*5+1)+.15*f)))
    F=[(i*(k+1)+j,(i+1)*(k+1)+j,(i+1)*(k+1)+j+1,i*(k+1)+j+1) for i in range(n) for j in range(k)];return [bare('otr',V,F,[m])]
ROLES={   # роль: (лицо, поза, рост, вещи, одежда)
 'chasovoj': (3,'gun',1.03,[],dict(gun=1,coatc='#352c28',acc='#7a2a24',hatc='#2a221d',hatk=1.22,hair=0)),
 'gorec':    (5,'gun',1.0,[],dict(gun=1,coatc='#2f2a28',acc='#8a6a3a',burka=1,hatk=1.25,hatc='#5b5247',hair=3)),
 'torgovec': (1,'talk',.98,[cloth],dict(coatc='#27466e',acc='#d8b45a',hat='turban',arms=0,gaz=0,hair=2,sash='#9a6a1c',skirt=1.14,build=1.14)),
 'lavochnik':(2,'show',.97,[aba],dict(coatc='#5a5a34',acc='#c9b27a',hatc='#3a2c20',hatk=.72,arms=0,gaz=0,hair=1,sash='#7d2a2a',skirt=1.10,build=1.06)),
 'pokupatel':(4,'think',1.02,[bundle],dict(coatc='#4c5358',acc='#8c3a2a',hatc='#1f1813',hatk=.95,arms=0,gaz=0,hair=4,sash='#3a4a5c',skirt=.86)),
 'pastuh':   (0,'lean',.99,[crook],dict(coatc='#7a6a52',acc='#8a7a55',hatc='#6a5a46',hatk=1.12,arms=0,gaz=0,hair=3,sash='#5b4a30',skirt=.66,burka=1,legs=4)),
 'starik':   (3,'staff',.95,[staff],dict(coatc='#77695a',acc='#6b4a2a',hat='turban',hatc='#8f7f60',arms=0,gaz=0,hair=5,sash='#4a3a28',skirt=1.05)),
 'pogonshik':(4,'halter',.95,[],dict(coatc='#6b5338',acc='#8a7a55',hatc='#4a3826',hatk=.7,arms=0,gaz=0,hair=1,beard=0,sash='#5b4a30',skirt=.62,legs=4)),
 'malchik':  (4,'belt',.8,[],dict(young=1,coatc='#7a6a52',acc='#a3202c',hatc='#3a2c20',hatk=.7,arms=0,gaz=0,beard=0,hair=1,skirt=.7)),
}
def figure(n,t=0):f,p,h,th,k=ROLES[n];M=pose(t,p);return [man(lift(M),f,**k)]+[o for g in th for o in g(M)],h
if __name__=='__main__':
    W,H,SM=map(int,sys.argv[1:4]);N=sys.argv[4].split(',') if len(sys.argv)>4 else list(ROLES);t=float(sys.argv[5]) if len(sys.argv)>5 else .0;reset();st=11.5
    for i,n in enumerate(N):O,h=figure(n,(t+i*.37)%1);group(O,(i-(len(N)-1)/2)*st,0,.38 if i%2 else .1,0,h)
    g=pm('ground','#7d6743',1,0,.12,.18,.7,.6);bpy.ops.mesh.primitive_plane_add(size=1600);link(bpy.context.object,g);sun((.80,.62,-.60),6.2,(1,.70,.42));area((40,-170,80),(0,0,10),150000,80,(.55,.68,1));sky((.17,.16,.17),1)
    w=len(N)*st+4;d=w*1.9;shoot(HERE+'roli.png',W,H,SM,(0,-d,9+d*.16),(0,0,9.6),36*1.9*.97,.35)
