from lib import *
from lib import camel as mk
import os
os.makedirs('vyuki',exist_ok=True)
for i,n in enumerate(('sumki','kovry','sunduki','meshki')):
    reset();import lib;lib._cm.clear();O,h,b=mk(3,0,i,i+1);cam_=O[0];D.objects.remove(cam_,do_unlink=True);O=O[1:]
    for m in D.materials:
        t=m.node_tree;p=t.nodes['Principled BSDF'];l=p.inputs['Base Color'].links;src=l[0].from_node if l else None
        if src and src.type=='VALTORGB':c=(np.array(src.color_ramp.elements[0].color)+np.array(src.color_ramp.elements[-1].color))/2;t.links.remove(l[0]);p.inputs['Base Color'].default_value=tuple(c)
        for q in list(p.inputs['Normal'].links):t.links.remove(q)
    for im in D.images:
        if im.size[0]>600:im.scale(512,int(512*im.size[1]/im.size[0]))
    # halter, tassels and bell move with the head: a file of their own
    bpy.ops.object.select_all(action='DESELECT');A=[]
    dg=bpy.context.evaluated_depsgraph_get()
    def ev(o):
        me=D.meshes.new_from_object(o.evaluated_get(dg));q=D.objects.new('q',me);bpy.context.scene.collection.objects.link(q);q.matrix_world=o.matrix_world.copy();return q
    Q=[ev(o) for o in O]
    for o in O:D.objects.remove(o,do_unlink=True)
    def join(L,name,tri):
        bpy.ops.object.select_all(action='DESELECT')
        for o in L:o.select_set(True)
        bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.view_layer.objects.active;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);o.name=name;o.data.calc_loop_triangles();k=len(o.data.loop_triangles)
        if k>tri:m=o.modifiers.new('d','DECIMATE');m.ratio=tri/k;bpy.ops.object.modifier_apply(modifier='d')
        o.data.calc_loop_triangles();return o,len(o.data.loop_triangles)
    hd=[o for o in Q if (o.matrix_world@Vector(np.array([v.co[:] for v in o.data.vertices]).mean(0))).y<-9];bd=[o for o in Q if o not in hd]
    a,k1=join(bd,'load',6000);c,k2=join(hd,'halter',1500);bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.gltf(filepath=HERE+f'vyuki/{n}.glb',export_format='GLB',use_selection=True,export_image_format='JPEG',export_image_quality=80);print(n,k1,k2,os.path.getsize(f'vyuki/{n}.glb')//1024,'KB')
