# the khan's divan. python3 divan.py 1600 900 96 out.png [only=name,name]
import sys,os
A=sys.argv[:];sys.argv=['x']
HL=os.environ.get('HALL','hall.py');_t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../art',HL)).read()
if "PEOPLE = '" in _t:exec('from %s import *'%_t.split("PEOPLE = '")[1].split("'")[0])   # у зала свои люди
else:from court import *
W_,H_,SM=map(int,A[1:4]);OUT=os.path.abspath(A[4]);CROP=[float(x) for x in A[5].split(',')] if len(A)>5 else None
TEX=os.environ.get('TEX',HERE+'../../art/');h=open(HERE+'../../art/'+HL).read();h=h[:h.index('wd=D.worlds.new')];h=h[h.index('\n')+1:]
sys.argv=['hall','hall',str(W_),str(H_),str(SM)];N={'HERE':TEX};exec(compile(h,'hall','exec'),N);sc=bpy.context.scene;K=.1
if 'PLACES' not in N:
    for o in list(D.objects):
        if o.type=='MESH' and abs(o.location.x-1.05)<.01 and abs(o.location.y-3.0)<.01:o.location=(-1.22,5.2,.02)
        elif o.type=='MESH' and abs(o.location.x-.35)<.01 and abs(o.location.y-1.9)<.01:o.location.x+=.30;o.location.y+=.42;o.location.z-=.03;o.rotation_euler.z-=1.0
    N['box'](-1.0,5.05,0,1.0,6.9,.40,N['wood'],.03);N['box'](-1.03,5.02,.34,1.03,6.92,.42,N['woodl'],.02)
    cp=N['imat']('thr','carpet2.png');N['quad']([(-.97,5.04,.432),(.97,5.04,.432),(.97,6.6,.432),(-.97,6.6,.432)],cp,((0,0),(.8,0),(.8,.6),(0,.6)));N['quad']([(-.97,5.012,.12),(.97,5.012,.12),(.97,5.012,.432),(-.97,5.012,.432)],cp,((0,.6),(.8,.6),(.8,.72),(0,.72)))
    N['pillow'](0,5.72,.49,1.25,1.05,.16,N['velv']);N['pillow'](0,6.36,.98,1.2,.26,.95,N['velg'],(-.12,0,0));N['cyl'](-.72,6.05,.62,.15,.62,N['och'],'Y');N['cyl'](.72,6.05,.62,.15,.62,N['och'],'Y')
mats0=set(D.materials)
T=[('khan',0,5.62,.555,0),('general',-1.95,4.85,.03,.72),('bazaar',-2.5,3.95,.03,1.0),('bek',-2.62,2.85,.03,1.3),('heir',2.05,4.95,.03,-.72),('ulema',2.5,3.95,.03,-1.0),('poet',2.62,2.85,.03,-1.3),('scribe',1.2,2.75,.03,-1.75),('petitioner',-1.10,3.8,.03,math.pi+.24),('guard1',-3.62,6.9,.0,.3),('guard2',3.62,6.9,.0,-.3)]
if 'PLACES' in N:T=[(n,*p) for n,p in N['PLACES'].items()]
PL={t[0]:t[3] for t in T};only=os.environ.get('ONLY');R={};BX={}
c=D.cameras.new('c');x=D.objects.new('c',c);sc.collection.objects.link(x);CP,CT,c.lens=N.get('CAM',((0,-1.35,1.66),(0,5,1.16),27));x.location=CP;x.rotation_euler=(Vector(CT)-x.location).to_track_quat('-Z','Y').to_euler();sc.camera=x;sc.render.resolution_x=W_;sc.render.resolution_y=H_
from bpy_extras.object_utils import world_to_camera_view as wcv
for n,x,y,z,yaw in T:
    if only and n not in only.split(','):continue
    if not os.path.exists(CACHE+n+'.npz') and not os.environ.get('DRAFT'):print('no',n);continue
    r,b,M,o=build(n);k=K*spec(n).get('scale',1);r.scale=(k,k,k);r.rotation_euler=(0,0,yaw);r.location=(x,y,z-r['floor']*k);bpy.context.view_layer.update();wm=np.array(r.matrix_world);R[n]=lambda p,wm=wm:(wm@np.r_[p,1])[:3]
    hand=lambda L,b=b,M=M,f=R[n]:f(b.pt(M,'finger3-2.'+L));print('PUT',n,flush=True)
    q=np.array([wcv(sc,x_,Vector(R[n](p)))[:2] for x_ in (sc.camera,) for p in np.r_[o['top'][::7],o['skirt'][::7]]]);hd=[wcv(sc,sc.camera,Vector(R[n](b.pt(M,'head',b.H('head')+np.array(p)))))[:2] for p in((0,-.6,1.6),(0,-.6,3.6))]
    BX[n]=dict(left=round((q[:,0].min()+q[:,0].max())*80,1),top=round((1-hd[1][1])*90,1),width=round((q[:,0].max()-q[:,0].min())*160,1),height=round((hd[1][1]-q[:,1].min())*90,1),head=[round(hd[0][0]*160,1),round((1-hd[0][1])*90,1)],feet=round((1-q[:,1].min())*90,1))
    if spec(n)['hands'] in('beads','chetki'):
        a=hand('R');bm=PS.mat('bead',lin('7a3d16'),.3)
        for q in range(30):
            u=q/30*2*math.pi;bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.0075,location=(a[0]+.038*math.sin(u),a[1]-.012+.012*math.sin(u),a[2]-.105+.105*math.cos(u)));bpy.context.object.data.materials.append(bm);bpy.ops.object.shade_smooth()
    if spec(n).get('prop')=='scroll' and spec(n).get('chisto'):   # свиток по оси кулака
        import chisto;g,ax=chisto.kulak(b,M,'R');a=R[n](g);ax=unit(R[n](g+ax)-a)
        for rr,dd,mm in((.0155,.25,PS.mat('scroll',lin('e2d3a6'),.8)),(.017,.03,PS.mat('ribbon',lin('8a1c1c'),.6))):bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=rr,depth=dd,location=tuple(a+ax*(.02 if dd>.1 else .085)),rotation=Vector(ax).to_track_quat('Z','Y').to_euler());bpy.context.object.data.materials.append(mm)
    elif spec(n).get('prop')=='scroll':   # свиток в кулаке
        a=hand('R');w=R[n](b.pt(M,'wrist.R'));f=unit(a-w);ax=unit(np.cross(f,[0,-1,.25])+np.array([0,0,.25]));pm=PS.mat('scroll',lin('e2d3a6'),.8);[(bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=rr,depth=dd,location=tuple(a+ax*.02+np.array([0,-.018,0])),rotation=Vector(ax).to_track_quat('Z','Y').to_euler()),bpy.context.object.data.materials.append(mm)) for rr,dd,mm in((.016,.24,pm),(.0175,.03,PS.mat('ribbon',lin('8a1c1c'),.6)))]
    if n=='scribe' and spec(n)['hands']=='write':
        a=hand('R');f=np.array([math.sin(yaw),-math.cos(yaw),0]);c=a+f*.03;bpy.ops.mesh.primitive_cube_add(size=1,location=(c[0],c[1],a[2]-.05));q=bpy.context.object;q.scale=(.30,.24,.014);q.rotation_euler=(.18,0,yaw);q.data.materials.append(N['woodl']);bpy.ops.mesh.primitive_cube_add(size=1,location=(c[0],c[1],a[2]-.04));q=bpy.context.object;q.scale=(.24,.19,.004);q.rotation_euler=(.18,0,yaw);q.data.materials.append(N['pg'])
        cu=D.curves.new('pen','CURVE');cu.dimensions='3D';cu.bevel_depth=.0032;s=cu.splines.new('POLY');s.points.add(1);s.points[0].co=(*(a+f*.02+[0,0,-.035]),1);s.points[1].co=(*(a-f*.05+[0,0,.12]),1);cu.materials.append(N['wood']);sc.collection.objects.link(D.objects.new('pen',cu))
    if spec(n).get('prop')=='kubok':   # чаша на ладони, рог в другой руке
        a=hand('R')+np.array([0,0,.02]);sm=PS.mat('ser',(.62,.60,.56),.22,Metallic=1.);N['lathe']([(0,0),(.03,0),(.035,.008),(.06,.016),(.088,.032),(.095,.042),(.086,.036),(.05,.02),(0,.016)],*a,sm);import chisto;g,ax=chisto.kulak(b,M,'L');a=R[n](g);ax=unit(R[n](g+ax)-a);ax=ax if ax[2]>0 else -ax;vb=unit(np.cross(ax,np.cross([0,-1.,0],ax)));cu=D.curves.new('rog','CURVE');cu.dimensions='3D';cu.bevel_depth=.026;cu.bevel_resolution=6;cu.use_fill_caps=True;s=cu.splines.new('NURBS');s.points.add(6)
        for i in range(7):t_=i/6;s.points[i].co=(*(a+ax*(.32*t_-.12)+vb*.34*(t_-.375)**2),1);s.points[i].radius=.12+.50*t_+.55*t_**3
        s.use_endpoint_u=True;cu.materials.append(PS.mat('rogm',lin('6b4526'),.32,Coat_Weight=.5));sc.collection.objects.link(D.objects.new('rog',cu))
        pt=lambda t_:a+ax*(.32*t_-.12)+vb*.34*(t_-.375)**2
        for t_,w_ in((.975,.032),(.16,.014)):   # серебряная оправа у устья и у острия
            d_=unit(pt(t_+.02)-pt(t_-.02));bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.026*(.12+.50*t_+.55*t_**3)+.0022,depth=w_,end_fill_type='NOTHING',location=tuple(pt(t_)),rotation=Vector(d_).to_track_quat('Z','Y').to_euler());bpy.context.object.data.materials.append(sm);bpy.ops.object.shade_smooth()
    elif n.startswith('guard'):
        a=hand('R')
        for z0,z1,r0,r1,m in((0,.42,.028,.024,N['wood']),(.42,1.05,.02,.016,N['woodl']),(.42,1.5,.011,.009,PS.mat('steel'+n,(.3,.3,.32),.35,Metallic=1.))):bpy.ops.mesh.primitive_cone_add(vertices=16,radius1=r0,radius2=r1,depth=z1-z0,location=(a[0],a[1]-.012*(z0>.4),(z0+z1)/2));bpy.context.object.data.materials.append(m)
import json;json.dump(BX,open(os.path.splitext(OUT)[0]+'.json','w'),indent=1)
for m in D.materials:   # the people are a tenth of their size here: so must be the depth of skin and weave
    if m in mats0 or not m.use_nodes:continue
    for q in m.node_tree.nodes:
        if q.type=='BUMP':q.inputs['Distance'].default_value*=K
        if q.type=='BSDF_PRINCIPLED':q.inputs['Subsurface Scale'].default_value*=K
wd=D.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.62,.78,1,1);wd.node_tree.nodes['Background'].inputs[1].default_value=N.get('SKY',1.9)
def ar(loc,t,e,s,c,sp=180):l=D.lights.new('a','AREA');l.spread=math.radians(sp);l.energy=e;l.size=s;l.color=c;x=D.objects.new('a',l);sc.collection.objects.link(x);x.location=loc;x.rotation_euler=(Vector(t)-x.location).to_track_quat('-Z','Y').to_euler()
for q in N.get('LIGHTS',[((-1.6,.2,2.9),(0,5.6,1.0),95,1.6,(1,.76,.50)),((2.6,.3,2.6),(-2.6,3.6,.7),30,1.4,(1,.76,.52)),((-2.6,.3,2.6),(2.6,3.6,.7),30,1.4,(1,.76,.52))]):ar(*q)
m=D.materials.new('fog');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o_=t.nodes.new('ShaderNodeOutputMaterial');v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=N.get('FOG',.02);v.inputs['Anisotropy'].default_value=.55;t.links.new(v.outputs[0],o_.inputs['Volume']);N['box'](-4.29,-2.9,.05,4.29,N.get('BACK',7.55),4.0,m)
if os.environ.get('OPORA'):   # опоры числом, без рендера: вещи в руках, подошвы на полу
    NAME='зал';exec(compile(open(HERE+'../../art/opora.py').read(),'opora','exec'));deti=lambda r:[y_ for x_ in r.children for y_ in [x_]+deti(x_)]
    for r in [o for o in sc.objects if o.parent is None and o.type=='EMPTY' and o.name.split('.')[0] in R]:
        for o in deti(r):
            if o.name.split('.')[0]!='boot' or o.hide_render:continue
            e=o.evaluated_get(dg);me=e.to_mesh();V=np.array([(e.matrix_world@v.co)[:] for v in me.vertices]);e.to_mesh_clear();lo=V[V[:,2]<V[:,2].min()+.012];print('ПОДОШВА',r.name,'низ %.3f'%V[:,2].min(),'пол',PL[r.name],'опора %d из %d мм'%(1000*np.ptp(lo[:,:2],axis=0).max(),1000*np.ptp(V[V[:,2]<V[:,2].min()+.08][:,:2],axis=0).max()))
    sys.exit()
sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.cycles.max_bounces=6;sc.cycles.transparent_max_bounces=12;sc.cycles.sample_clamp_indirect=6;sc.render.resolution_x=W_;sc.render.resolution_y=H_;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=N.get('EXP',.12)
if CROP:sc.render.use_border=True;sc.render.use_crop_to_border=True;sc.render.border_min_x,sc.render.border_min_y,sc.render.border_max_x,sc.render.border_max_y=CROP
if os.environ.get('MESTA'):   # несколько мест крупно за одну сборку: имя:x0,y0,x1,y1 в точках 1920x1080, y сверху
    for q in os.environ['MESTA'].split():
        nm,c_=q.split(':');x0,y0,x1,y1=map(float,c_.split(','));sc.render.use_border=sc.render.use_crop_to_border=True;sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=x0/1920,x1/1920,1-y1/1080,1-y0/1080;sc.render.filepath=OUT[:-4]+'-'+nm+'.png';bpy.ops.render.render(write_still=True);print('МЕСТО',nm,flush=True)
else:sc.render.filepath=OUT;bpy.ops.render.render(write_still=True);print('ГОТОВО',OUT)
