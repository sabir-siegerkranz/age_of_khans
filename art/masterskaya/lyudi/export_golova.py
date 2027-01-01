# the turban and the locks of the beard for the game: rest pose, same units and axes as `man` in host.json, tied to the bone `head`
from lib import *
os.makedirs(HERE+'golova',exist_ok=True)
def out(n,V,F,mats,sl=None):
    reset();o=bare(n,V,F,[pm(n+str(i),c,.9) for i,c in enumerate(mats)],sl);o.select_set(True);bpy.context.view_layer.objects.active=o
    bpy.ops.export_scene.gltf(filepath=HERE+f'golova/{n}.glb',use_selection=True,export_yup=True);me=o.data;me.calc_loop_triangles();print(n,len(me.loop_triangles))
for tag,a in(('',(26,5,7)),('-srednij',(14,4,4))):
    V,F,nc=turban_mesh(2,1.,*a);out('chalma'+tag,V,F,['#ffffff','#a3202c'],[0]*nc+[1]*(len(F)-nc))
nm=MAN['names'];b=np.where(MAN['part']==nm.index('beard'))[0];I=MAN['I'][np.isin(MAN['I'][:,0],b)]
for tag,n,w in(('',170,.10),('-srednij',50,.17)):
    V,F=beard_mesh(MAN['P'],I,1,n,.34,w);out('boroda'+tag,V,F,['#ffffff'])
