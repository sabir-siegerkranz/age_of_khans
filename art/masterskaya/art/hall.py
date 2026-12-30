import os;HERE=os.path.dirname(os.path.abspath(__file__))+'/'
# python3 tex.py; python3 hall.py hall 1600 900 96 .25; python3 hall.py pilaf 1600 900 96 .2 (needs: pip install bpy)
import bpy,math,random,sys
from mathutils import Vector
mode=sys.argv[1];W,H,SM=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;D=bpy.data
def lin(c):return tuple((x/255/12.92 if x/255<=.04045 else ((x/255+.055)/1.055)**2.4) for x in c)+(1,)
def mat(n,c,r=.7,m=0,bump=0,scale=30,var=.25,emit=None,sss=0):
    a=D.materials.new(n);a.use_nodes=True;t=a.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=lin(c);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if sss:b.inputs['Subsurface Weight'].default_value=sss
    if emit:b.inputs['Emission Color'].default_value=lin(emit[0]);b.inputs['Emission Strength'].default_value=emit[1]
    if var or bump:
        ns=t.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=scale;ns.inputs['Detail'].default_value=8;co=t.nodes.new('ShaderNodeTexCoord');t.links.new(co.outputs['Object'],ns.inputs['Vector'])
        if var:
            mx=t.nodes.new('ShaderNodeHueSaturation');mx.inputs['Color'].default_value=lin(c);mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=1-var;mr.inputs['To Max'].default_value=1+var;mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7
            t.links.new(ns.outputs[0],mr.inputs['Value']);t.links.new(mr.outputs[0],mx.inputs['Value']);t.links.new(mx.outputs[0],b.inputs['Base Color'])
        if bump:
            bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.01;t.links.new(ns.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
    return a
def imat(n,f,r=.9,bump=.3,mul=1):
    a=D.materials.new(n);a.use_nodes=True;t=a.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=D.images.load(HERE+f);hs=t.nodes.new('ShaderNodeHueSaturation');hs.inputs['Value'].default_value=mul
    t.links.new(i.outputs[0],hs.inputs['Color']);t.links.new(hs.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r
    if bump:bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.006;t.links.new(i.outputs[0],bp.inputs['Height']);t.links.new(bp.outputs[0],b.inputs['Normal'])
    return a
def glass():
    a=D.materials.new('g');a.use_nodes=True;t=a.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');g=t.nodes.new('ShaderNodeTexImage');g.image=D.images.load(HERE+'sheb_g.png');l=t.nodes.new('ShaderNodeTexImage');l.image=D.images.load(HERE+'sheb_l.png');l.image.colorspace_settings.name='Non-Color'
    tr=t.nodes.new('ShaderNodeBsdfTransparent');tl=t.nodes.new('ShaderNodeBsdfTranslucent');w=t.nodes.new('ShaderNodeBsdfDiffuse');w.inputs[0].default_value=lin((58,32,16));m0=t.nodes.new('ShaderNodeMixShader');m0.inputs[0].default_value=.35;m=t.nodes.new('ShaderNodeMixShader')
    L=t.links.new;gm=t.nodes.new('ShaderNodeGamma');gm.inputs[1].default_value=2.5;mu=t.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;mu.inputs[7].default_value=(1,.86,.68,1);L(g.outputs[0],gm.inputs[0]);L(gm.outputs[0],mu.inputs[6]);L(mu.outputs[2],tr.inputs[0]);L(mu.outputs[2],tl.inputs[0]);L(tr.outputs[0],m0.inputs[1]);L(tl.outputs[0],m0.inputs[2]);L(l.outputs[0],m.inputs[0]);L(m0.outputs[0],m.inputs[1]);L(w.outputs[0],m.inputs[2]);L(m.outputs[0],o.inputs[0]);return a
def ob(n,v,f,m,uv=None,smooth=False):
    me=D.meshes.new(n);me.from_pydata(v,[],f);me.update();o=D.objects.new(n,me);sc.collection.objects.link(o);me.materials.append(m)
    if uv:
        u=me.uv_layers.new()
        for i,l in enumerate(me.loops):u.data[i].uv=uv[l.vertex_index]
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return o
def box(x0,y0,z0,x1,y1,z1,m,bev=0):
    v=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))];o=ob('b',v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
def quad(p,m,uv=((0,0),(1,0),(1,1),(0,1))):return ob('q',p,[(0,1,2,3)],m,uv)
def lathe(pr,x,y,z,m,s=1,n=40,rot=0):
    v=[];f=[]
    for r,h in pr:
        for k in range(n):a=k/n*2*math.pi;v.append((r*s*math.cos(a),r*s*math.sin(a),h*s))
    for i in range(len(pr)-1):
        for k in range(n):f.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    o=ob('l',v,f,m,None,True);o.location=(x,y,z);q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=1;return o
def sph(x,y,z,r,m,sq=1):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=r,location=(x,y,z));o=bpy.context.object;o.scale=(1,1,sq);o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def pillow(x,y,z,sx,sy,sz,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx,sy,sz);o.rotation_euler=rot;s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=4;me=o.data
    for e in me.edges:pass
    cr=me.attributes.new('crease_edge','FLOAT','EDGE');[setattr(cr.data[i],'value',.45) for i in range(len(me.edges))]
    tx=D.textures.new('t','CLOUDS');tx.noise_scale=.5;d=o.modifiers.new('d','DISPLACE');d.texture=tx;d.strength=.07;me.materials.append(m);bpy.ops.object.shade_smooth();return o
def cyl(x,y,z,r,L,m,axis='X'):
    pr=[(0,-L/2),(r*.6,-L/2),(r*.95,-L/2+.03),(r,-L/2+.1),(r*1.03,0),(r,L/2-.1),(r*.95,L/2-.03),(r*.6,L/2),(0,L/2)];o=lathe(pr,x,y,z,m);o.rotation_euler=(0,math.pi/2,0) if axis=='X' else (math.pi/2,0,0);return o
wood=mat('wood',(74,40,20),.5,0,.3,14,.3);woodl=mat('woodl',(132,78,38),.5,0,.3,10,.3);pl=mat('pl',(214,192,150),.95,0,.35,6,.1);cop=mat('cop',(196,104,58),.28,1,.25,40,.18);bra=mat('bra',(212,164,82),.25,1,.2,50,.15)
velv=mat('velv',(128,22,26),.9,0,.4,60,.25);velg=mat('velg',(30,78,66),.9,0,.4,60,.25);velb=mat('velb',(28,46,92),.9,0,.4,60,.25);och=mat('och',(190,122,40),.9,0,.4,60,.25);cer=mat('cer',(40,92,120),.25,0,.1,12,.3)
JUG=[(0,0),(.09,0),(.1,.02),(.07,.05),(.12,.13),(.155,.22),(.14,.31),(.075,.39),(.05,.46),(.05,.56),(.075,.62),(.085,.63),(.065,.62),(.04,.55)]
BOWL=[(0,0),(.07,0),(.075,.015),(.05,.03),(.12,.06),(.17,.12),(.185,.17),(.18,.172),(.16,.12),(.1,.07),(0,.055)]
POT=[(0,0),(.07,0),(.13,.08),(.16,.18),(.12,.29),(.07,.33),(.09,.37),(.08,.37),(.05,.33)]
if mode=='hall':
    R,B,Z=4.3,7.6,4.1
    quad([(-R,-3,0),(R,-3,0),(R,B,0),(-R,B,0)],mat('fl',(150,112,74),.7,0,.2,5,.2))
    c1=imat('c1','carpet1.png');c2=imat('c2','carpet2.png')
    box(-1.75,.7,0,1.75,6.3,.018,wood);quad([(-1.75,.7,.022),(1.75,.7,.022),(1.75,6.3,.022),(-1.75,6.3,.022)],c1)
    for s in(-1,1):quad([(s*2.95-.95,.2,.014),(s*2.95+.95,.2,.014),(s*2.95+.95,6.9,.014),(s*2.95-.95,6.9,.014)],c2)
    # ceiling beams
    quad([(-R,B,Z),(R,B,Z),(R,-3,Z),(-R,-3,Z)],woodl)
    for i in range(16):box(-R,-2.6+i*.65,Z-.17,R,-2.6+i*.65+.16,Z,wood,.015)
    # window wall: great wooden frame, five sashes with pointed heads
    x0=-3.1;w=1.24;G=glass();z0,z1=.42,3.35
    box(-R,B,0,x0,B+.35,Z,pl);box(-x0,B,0,R,B+.35,Z,pl);box(x0,B,0,-x0,B+.35,z0,pl);box(x0,B,z1+.1,-x0,B+.35,Z,pl)
    for i in range(6):box(x0+i*w-.055,B-.07,z0-.05,x0+i*w+.055,B+.12,z1+.16,wood,.012)
    for z in(z0-.03,1.25,2.38,z1+.08):box(x0,B-.06,z-.05,-x0,B+.12,z+.05,wood,.012)
    for i in range(5):
        a=x0+i*w;q=.5
        for k,(za,zb,u0,u1) in enumerate(((z0,1.25,0,.5),(1.25,2.38,.3,.98),(2.38,z1+.08,.1,.68))):
            uu=(i%2)*.0;quad([(a,B,za),(a+w,B,za),(a+w,B,zb),(a,B,zb)],G,((uu,u0*.9),(uu+.667,u0*.9),(uu+.667,u0*.9+(zb-za)/w*.4444),(uu,u0*.9+(zb-za)/w*.4444)))
    # pointed heads over the sashes
    for i in range(5):
        a=x0+i*w+.05;b=a+w-.1;mm=(a+b)/2;hw=(b-a)/2-.03;zs=2.62;zt=z1+.05
        pts=[(mm-hw*math.cos(t),zs+.66*math.sin(t)**.72) for t in [j*math.pi/2/12 for j in range(13)]];pts+=[(2*mm-p,q) for p,q in pts[::-1][1:]]
        n=len(pts);v=[(p,B-.03,q) for p,q in pts]+[(a if p<mm-.001 else b if p>mm+.001 else mm,B-.03,zt if abs(p-mm)<hw*.98 else zs) for p,q in pts]
        v+=[(p,B+.05,q) for p,q in pts];f=[(j,j+1,n+j+1,n+j) for j in range(n-1)]+[(j,j+1,2*n+j+1,2*n+j) for j in range(n-1)];ob('sp',v,f,woodl)
        for j in range(0,n):sph(pts[j][0],B-.045,pts[j][1],.017,bra)
    pe=imat('pe','panel.png',.95,.15,.9)
    for s in(-1,1):
        c0=s*(R+3.1)/2;quad([(c0-.46,B-.006,.62),(c0+.46,B-.006,.62),(c0+.46,B-.006,2.9),(c0-.46,B-.006,2.9)],pe)
    box(-R,B-.05,3.6,R,B,3.7,wood,.01)
    # side walls: niches with painted panels
    pm=imat('pm','panel.png',.95,.15,.95)
    for s in(-1,1):
        xx=s*R;box(min(xx,xx+s*.3),-3,0,max(xx,xx+s*.3),B,.0+.5,pl)
        quad([(xx+s*.32,-3,0),(xx+s*.32,B,0),(xx+s*.32,B,Z),(xx+s*.32,-3,Z)],mat('nb',(150,64,44),.95,0,.3,5,.2))
        N=5;pw=(B+3)/N
        for i in range(N):
            y0=-3+i*pw;yl=y0+.42;yr=y0+pw-.42;ym=(yl+yr)/2;hw=(yr-yl)/2
            # wall slab with pointed arch opening
            pts=[(yl,.85),(yl,2.0)]+[(ym-hw*math.cos(t)*(1),2.0+ .85*math.sin(t)**.75) for t in [j*math.pi/2/12 for j in range(1,13)]]
            pts=pts+[(2*ym-a,b) for a,b in pts[::-1][1:]]
            v=[];f=[]
            out=[]
            for (a,b) in pts:
                out.append((y0 if a<ym-.001 else y0+pw if a>ym+.001 else ym,b))
            n=len(pts)
            for (a,b) in pts:v.append((xx,a,b))
            for (a,b) in out:v.append((xx,a,b))
            for j in range(n-1):f.append((j,j+1,n+j+1,n+j))
            v+=[(xx,y0,Z),(xx,y0+pw,Z),(xx,y0,.5),(xx,y0+pw,.5),(xx,y0,2.85),(xx,y0+pw,2.85)];k=2*n;top=n+n//2
            f+=[(k+4,top,k+5,k+1,k),(n,k+2,k+3,n+n-1,n-1,0)]
            f+=[tuple([n+j for j in range(1,n//2+1)]+[k+4])]+[tuple([n+j for j in range(n//2,n-1)]+[k+5])]
            for (a,b) in pts:v.append((xx+s*.32,a,b))
            e=k+6
            for j in range(n-1):f.append((j,j+1,e+j+1,e+j))
            f.append((0,n-1,e+n-1,e));ob('w',v,f,pl)
            quad([(xx-s*.004,y0+.04,.86) ,(xx-s*.004,y0+.38,.86),(xx-s*.004,y0+.38,2.9),(xx-s*.004,y0+.04,2.9)],pm)
            quad([(xx+s*.31,yl,.85),(xx+s*.31,yr,.85),(xx+s*.31,yr,2.9),(xx+s*.31,yl,2.9)],pm)
            # frame of the arch
            pr=D.curves.new('c','CURVE');pr.dimensions='3D';pr.bevel_depth=.028;sp=pr.splines.new('POLY');sp.points.add(n-1)
            for j,(a,b) in enumerate(pts):sp.points[j].co=(xx-s*.01,a,b,1)
            co=D.objects.new('c',pr);sc.collection.objects.link(co);pr.materials.append(bra if 0 else woodl)
            m=[cop,cer,bra][(i+(s>0))%3];lathe(JUG if i%2 else POT,xx+s*.14,ym-.16,.85,m,1.05);lathe(BOWL,xx+s*.12,ym+.24,.85,[cer,cop,bra][i%3],.9)
        box(min(xx,xx-s*.05),-3,3.02,max(xx,xx-s*.05),B,3.14,wood,.01);box(min(xx,xx-s*.07),-3,.76,max(xx,xx-s*.07),B,.85,wood,.01)
        # long mattress and bolsters
        for i,(y,m) in enumerate(((1.4,velv),(3.3,velb),(5.2,velg))):
            pillow(s*3.55,y,.13,1.15,1.95,.3,m)
            c=cyl(s*4.02,y,.44,.19,1.3,[och,velv,velb][i],'Y')
    pillow(0,6.95,.16,3.3,1.15,.36,velv);cyl(-1.15,7.2,.5,.2,1.0,och);cyl(1.15,7.2,.5,.2,1.0,och);pillow(0,7.28,.62,.95,.3,.8,velg,(-.2,0,0))
    # tray, jug, bowls, qalyan
    lathe([(0,0),(.4,0),(.46,.03),(.47,.045),(.44,.035),(.38,.02),(0,.02)],-.85,2.7,.05,cop);lathe(JUG,-1.0,2.85,.07,cop,.9);lathe(BOWL,-.68,2.6,.07,cer,.8)
    fr=mat('fr',(196,44,26),.35,0,0,20,.3)
    for i in range(9):sph(-.68+random.uniform(-.09,.09),2.6+random.uniform(-.09,.09),.17+.05*(i>5),.05,fr,.93)
    q=1.05;lathe([(0,0),(.13,0),(.15,.05),(.13,.17),(.05,.27),(.04,.31),(.055,.33),(.03,.36),(.025,.6),(.045,.63),(.025,.66),(.022,.86),(.05,.9),(.075,.97),(.07,1.0),(0,.98)],q,3.0,.02,bra,1)
    # book on a stand
    for r in(.5,-.5):o=box(-.24,-.012,-.02,.24,.012,.42,woodl,.004);o.location=(.35,1.9,.16);o.rotation_euler=(r,0,.25)
    pg=mat('pg',(232,214,170),.9,0,.1,20,.08)
    for r in(1,-1):o=box(-.23,0,0,.23,.27,.03,pg,.008);o.location=(.35,1.9,.36);o.rotation_euler=(.62*r if r>0 else math.pi-.62,0,.25)
    # sun
    su=D.lights.new('s','SUN');su.energy=75;su.angle=.012;su.color=(1,.82,.55);o=D.objects.new('s',su);sc.collection.objects.link(o);o.rotation_euler=Vector((.42,-1,-.62)).to_track_quat('-Z','Y').to_euler()
    sky=(.62,.78,1.0);ws=1.9
    ar=D.lights.new('f','AREA');ar.energy=30;ar.size=5;ar.color=(1,.72,.45);o=D.objects.new('f',ar);sc.collection.objects.link(o);o.location=(0,-2.5,3.6);o.rotation_euler=(.7,0,0)
    cam=(0,-2.35,1.45);tgt=(0,5,1.42);ln=25;fog=.03
else:
    ta=imat('c1','carpet1.png',.95,.18);tb=imat('c2','carpet2.png',.95,.18);quad([(1.53,-1.9,-.002),(3.7,-1.9,-.002),(3.7,4.4,-.002),(1.53,4.4,-.002)],tb);quad([(-4,-3,-.01),(6,-3,-.01),(6,7,-.01),(-4,7,-.01)],mat('fl',(96,62,40),.7,0,.2,5,.2));quad([(-2.1,-1.6,0),(1.5,-1.6,0),(1.5,4.2,0),(-2.1,4.2,0)],ta)
    lathe([(0,0),(.62,0),(.72,.03),(.75,.075),(.76,.08),(.73,.05),(.6,.022),(0,.022)],0,.3,.004,cop,1,72)
    dish=[(0,0),(.16,0),(.17,.02),(.13,.035),(.3,.075),(.41,.115),(.415,.122),(.3,.09),(0,.06)];lathe(dish,-.05,.4,.03,cer,1,72)
    rice=[mat('r%d'%i,c,.45,0,0,20,.1,None,.2) for i,c in enumerate(((240,216,150),(236,180,40),(224,140,20),(246,232,190)))]
    sph(-.05,.4,.075,.3,rice[0],.62)
    gr=[]
    for m in rice:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=6,radius=1);o=bpy.context.object;o.scale=(.0045,.0045,.0145);bpy.ops.object.transform_apply(scale=True);o.data.materials.append(m);bpy.ops.object.shade_smooth();o.location=(0,0,-5);gr.append(o.data)
    for i in range(15000):
        a=random.uniform(0,6.283);t=math.acos(random.uniform(.02,1));r=.3+random.gauss(0,.003);x=math.sin(t)*math.cos(a);y=math.sin(t)*math.sin(a);z=math.cos(t)
        top=z>.72+.12*math.sin(a*5);me=gr[(1 if random.random()<.6 else 2) if top or random.random()<.12 else (0 if random.random()<.6 else 3)]
        o=D.objects.new('g',me);sc.collection.objects.link(o);o.location=(-.05+x*r,.4+y*r,.075+z*r*.62);n=Vector((x,y,z/.62)).normalized();tan=n.orthogonal();tan.rotate(__import__('mathutils').Quaternion(n,random.uniform(0,6.3)));o.rotation_euler=(tan+n*random.uniform(-.3,.45)).to_track_quat('Z','Y').to_euler()
    for i in range(500):
        a=random.uniform(0,6.283);r=random.uniform(.29,.37);o=D.objects.new('g',random.choice(gr));sc.collection.objects.link(o);o.location=(-.05+r*math.cos(a),.4+r*math.sin(a),.125+(r-.29)*.3);o.rotation_euler=(1.57,0,random.uniform(0,6))
    # dried plums and apricots round the dish
    ap=mat('ap',(206,106,24),.5,0,.4,30,.2,None,.2);pm=mat('pm',(52,18,24),.4,0,.5,25,.3)
    for k in range(13):
        a=k/13*6.283;sph(-.05+.31*math.cos(a),.4+.31*math.sin(a),.155,.036,ap if k%2 else pm,.7)
    # purse of saffron, open, threads spilling
    pr=[(0,0),(.1,.005),(.145,.05),(.15,.1),(.11,.16),(.062,.19),(.07,.215),(.1,.245),(.094,.246),(.06,.215),(.05,.19)];o=lathe(pr,.62,-.42,.002,velv,1.05,48)
    tx=D.textures.new('tt','CLOUDS');tx.noise_scale=.06;d=o.modifiers.new('d','DISPLACE');d.texture=tx;d.strength=.035
    o=lathe([(.066,-.008),(.074,0),(.066,.008),(.058,0),(.066,-.008)],.62,-.42,.2,bra,1.05)
    th=[mat('th%d'%i,c,.6,0,0,20,.2) for i,c in enumerate(((150,16,10),(196,40,12),(220,96,14)))]
    for i in range(950):
        cu=D.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=random.uniform(.0011,.002);cu.bevel_resolution=1;s=cu.splines.new('BEZIER');s.bezier_points.add(2)
        a=random.gauss(3.75,.6);r=abs(random.gauss(0,.12));bx=.42+r*math.cos(a)*1.25;by=-.52+r*math.sin(a)*.9;h=max(0,.04*(1-r/.16))*random.random()+.003;an=random.uniform(0,6.28);L=random.uniform(.018,.034)
        for j,p in enumerate(s.bezier_points):
            u=(j-1)*L;p.co=(bx+u*math.cos(an)+random.gauss(0,.004),by+u*math.sin(an)+random.gauss(0,.004),h+random.uniform(0,.007));p.handle_left_type=p.handle_right_type='AUTO'
        cu.materials.append(random.choice(th));o=D.objects.new('t',cu);sc.collection.objects.link(o)
    coin=mat('coin',(214,170,84),.35,1,.5,120,.25)
    for i in range(16):
        o=lathe([(0,0),(.034,0),(.036,.002),(.036,.005),(.034,.0065),(.03,.0055),(0,.0055)],.98+random.gauss(0,.09),-.22+random.gauss(0,.1),.004+.007*(i%3),coin,1,28);o.rotation_euler=(random.gauss(0,.12),random.gauss(0,.12),0)
    lathe(JUG,-.98,.95,.004,cop,1.35,56);lathe(BOWL,.92,.62,.004,cer,.9,56)
    fr=mat('fr',(150,24,26),.35,0,.15,16,.35)
    for (x,y,z) in((.92,.62,.15),(.84,.55,.14),(1.0,.57,.14),(.93,.7,.14),(.92,.6,.24)):
        sph(x,y,z,.066,fr,.94);lathe([(.012,0),(.014,.016),(.024,.03),(.02,.03),(.009,.012)],x,y,z+.058,fr,1,12)
    # oil lamp
    lathe([(0,0),(.12,0),(.13,.02),(.05,.05),(.03,.1),(.045,.13),(.028,.16),(.025,.3),(.05,.33),(.12,.36),(.13,.385),(.11,.375),(0,.35)],.5,.72,.03,bra,1.0,56)
    fl=mat('flm',(255,190,90),.5,0,0,1,0,((255,170,70),60));sph(.5,.72,.46,.02,fl,2.4)
    li=D.lights.new('p','POINT');li.energy=62;li.color=(1,.6,.28);li.shadow_soft_size=.035;o=D.objects.new('p',li);sc.collection.objects.link(o);o.location=(.5,.70,.56);l2=D.lights.new('p2','AREA');l2.energy=16;l2.size=.8;l2.color=(1,.66,.36);o2=D.objects.new('p2',l2);sc.collection.objects.link(o2);o2.location=(-1.5,-1.2,1.3);o2.rotation_euler=Vector((1.6,1.5,-1.2)).to_track_quat('-Z','Y').to_euler()
    ar=D.lights.new('w','AREA');ar.energy=60;ar.size=1.3;ar.color=(.5,.65,1);o=D.objects.new('w',ar);sc.collection.objects.link(o);o.location=(2.4,2.6,1.9);o.rotation_euler=Vector((-2.2,-2.4,-1.8)).to_track_quat('-Z','Y').to_euler()
    pillow(-1.0,2.4,.2,1.5,.7,.5,velv);cyl(.7,2.6,.2,.2,1.4,och)
    sky=(.05,.07,.12);ws=.25;cam=(.72,-2.25,1.2);tgt=(.62,.25,.1);ln=33;fog=0
wd=D.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=sky+(1,);wd.node_tree.nodes['Background'].inputs[1].default_value=ws
if fog:
    m=D.materials.new('fog');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=fog;v.inputs['Anisotropy'].default_value=.55;t.links.new(v.outputs[0],o.inputs['Volume']);box(-4.29,-2.9,.05,4.29,7.55,4.0,m)
c=D.cameras.new('c');c.lens=ln;o=D.objects.new('c',c);sc.collection.objects.link(o);o.location=cam;o.rotation_euler=(Vector(tgt)-Vector(cam)).to_track_quat('-Z','Y').to_euler();sc.camera=o
if mode!='hall':c.dof.use_dof=True;c.dof.focus_distance=2.65;c.dof.aperture_fstop=3.2
sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.cycles.max_bounces=7;sc.cycles.transparent_max_bounces=8;sc.cycles.sample_clamp_indirect=6;sc.render.resolution_x=W;sc.render.resolution_y=H
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast' ;sc.view_settings.exposure=float(sys.argv[5]) if len(sys.argv)>5 else 0
sc.render.filepath=HERE+mode+'.png';bpy.ops.render.render(write_still=True)
