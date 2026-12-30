
from lib import *
reset()
for i,(f,k) in enumerate(((0,dict(coatc='#3d3a2c',hatc='#2a221c')),(1,dict(coatc='#27466e',acc='#d8b45a',hat='turban',arms=0,gaz=0,hair=2,skirt=1.14,build=1.14)),(2,dict(coatc='#4a3022',hatc='#1a1512',hair=1)),(4,dict(coatc='#6b5338',acc='#8a7a55',hatc='#4a3826',hatk=.7,arms=0,gaz=0,beard=0,hair=1,skirt=.62)),(5,dict(coatc='#2f2a28',burka=1,hatk=1.25,hatc='#5b5247',hair=3)),(3,dict(coatc='#77695a',hat='turban',hatc='#8f7f60',arms=0,gaz=0,hair=5)))):
    a,w=stander(0,f,'belt',**k);group(a,i*7.2-18,0,.35)
sun((.8,.6,-.6),5,(1,.74,.5));area((20,-60,30),(0,0,14),9000,30,(.6,.7,1));sky((.2,.19,.2),1)
import sys
shoot(HERE+'lica.png',int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),(0,-62,16.5),(0,0,12.2),50,.45)
