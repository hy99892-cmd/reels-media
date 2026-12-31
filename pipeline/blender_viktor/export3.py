import bpy, json, base64, numpy as np
bpy.ops.wm.open_mainfile(filepath='/home/claude/vk3d/viktor.blend')
for o in bpy.data.objects:
    if o.type=='CURVE': o.data.resolution_u=2
    for m in o.modifiers:
        if o.name=='hairshell' and m.type=='SUBSURF': m.levels=0; m.render_levels=0
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get(); O=bpy.data.objects
RIG=['ROOT','HIP','CHEST','NECK','HEADP','SHL','SHR','EL-1','EL1','LGL','LGR','KNL','KNR']
nodes=[]
for n in RIG:
    o=O[n]; nodes.append(dict(name=n,parent=o.parent.name if o.parent else None,loc=list(o.location),rot=list(o.rotation_euler),scale=list(o.scale)))
G={}
for o in O:
    if o.type not in('MESH','CURVE') or o.hide_render or not o.parent or o.parent.name not in RIG: continue
    ev=o.evaluated_get(dg); me=ev.to_mesh()
    if not me or not len(me.polygons): continue
    m=o.data.materials[0].name if len(o.data.materials) else 'none'
    if m in('cig','filt','ember'): continue
    M=np.array(o.parent.matrix_world.inverted()@o.matrix_world); 
    me.calc_loop_triangles(); nt=len(me.loop_triangles)
    li=np.empty(nt*3,int); me.loop_triangles.foreach_get('loops',li)
    vi=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',vi)
    co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    no=np.empty(len(me.loops)*3); me.corner_normals.foreach_get('vector',no); no=no.reshape(-1,3)
    uv=np.zeros((len(me.loops),2))
    if me.uv_layers.active: u=np.empty(len(me.loops)*2); me.uv_layers.active.data.foreach_get('uv',u); uv=u.reshape(-1,2)
    P=co[vi[li]]@M[:3,:3].T+M[:3,3]; N=no[li]@np.linalg.inv(M[:3,:3]); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    if np.linalg.det(M[:3,:3])<0: print('flip',o.name)
    k=(o.parent.name,m); G.setdefault(k,[[],[],[]]); [G[k][i].append(a) for i,a in enumerate((P,N,uv[li]))]
b=lambda a:base64.b64encode(np.concatenate(a).astype('<f4').tobytes()).decode()
ms=[dict(parent=k[0],mat=k[1],p=b(v[0]),n=b(v[1]),uv=b(v[2])) for k,v in G.items()]
for k,v in G.items(): print(k,sum(map(len,v[0]))//3)
open('/home/claude/vk3d/loki_model.js','w').write('const LOKI_DATA='+json.dumps(dict(nodes=nodes,meshes=ms))+';')
