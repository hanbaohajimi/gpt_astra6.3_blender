# Same mesh datablocks as FILM, isolated in an unoccluded studio
clay=basic('INSPECT   /   porcelain',(.271,.271,.271),.044,.48,.035)
wpaint=basic('INSPECT   /   Prussian blue',(.047,.085,.134),.11,.56,.01)
wline=glow('INSPECT   /   trace',(.58,.939,1),1.63)
def setupCheck(name):
    c=bpy.data.scenes.new(name)
    c.render.engine='CYCLES'
    c.cycles.device='GPU';c.cycles.samples=24;c.cycles.max_bounces=2;c.cycles.use_denoising=True;c.cycles.denoising_use_gpu=True
    c.render.resolution_x=1728;c.render.resolution_y=1920;c.render.resolution_percentage=100
    c.render.fps=24;c.render.image_settings.file_format='PNG';c.render.image_settings.color_mode='RGB'
    c.world=bpy.data.worlds.new(name+' •  cyclorama')
    c.world.color=(.05,.053,.06)
    c.view_settings.look='AgX - Medium High Contrast'
    c.frame_end=3;c.render.filepath='//checks/'
    return c
def stand(c,frame,name,loc,target,scale):
    cam=obj(name,bpy.data.cameras.new(name),c.collection)
    cam.location=loc;cam.data.type='ORTHO';cam.data.ortho_scale=scale;cam.data.clip_end=400
    pointat(cam,target)
    m=c.timeline_markers.new(name,frame=frame);m.camera=cam
    if frame==1:c.camera=cam
    return cam
studio=setupCheck('INSPECT   •   1 FRONT   2 SIDE   3 REAR')
studio.collection.children.link(robot)
studio.view_layers[0].material_override=clay
for i,v in enumerate([(-44,-36,76),(39,31,86),(8,-51,12),(-36,29,12),(1,3,-24)]):
    lamp('Umbrella 0'+str(i+1),v,[119000,135000,33000,34000,7000][i],(1,1,1),[26,29,42,37,19][i],'AREA',(0,0,[34,30,17,15,11][i]),c=studio.collection)
for i,(t,p,nam) in enumerate([((6.8,0,23.65),(6.8,-120,23.65),'01_front'),((0,-1.08,23.65),(-120,-1.08,23.65),'02_side'),((6.8,0,23.65),(6.8,120,23.65),'03_back')]):
    stand(studio,1+i,nam,p,t,78)
wire=setupCheck('WIRE   •   Elbow    R')
wire.frame_end=1;wire.render.resolution_x=1920;wire.render.resolution_y=1440
wire.view_settings.look='AgX - Medium High Contrast'
focus=turn@V((-15.15,.1,37.241))
stand(wire,1,'04_wire',focus+V((58,-39,12)),focus,15.3)
lamp('Vault',(24,-31,59),51500,(.56,.77,1),24,'AREA',focus,c=wire.collection)
def wireGN():
    t=bpy.data.node_groups.new('Design cage    /    boundary lines','GeometryNodeTree')
    for io in ('INPUT','OUTPUT'):t.interface.new_socket(name='Geometry',in_out=io,socket_type='NodeSocketGeometry')
    g=Graph(t);inp=g.n('NodeGroupInput').outputs[0]
    cr=g.n('GeometryNodeMeshToCurve',{0:inp}).outputs[0]
    profile=g.n('GeometryNodeCurvePrimitiveCircle',{'Resolution':4,'Radius':.0072},mode='RADIUS').outputs[0]
    tubes=g.n('GeometryNodeCurveToMesh',{'Curve':cr,'Profile Curve':profile}).outputs[0]
    surf=g.n('GeometryNodeSetMaterial',{'Geometry':inp,'Material':wpaint}).outputs[0]
    mesh=g.n('GeometryNodeSetMaterial',{'Geometry':tubes,'Material':wline}).outputs[0]
    join=g.n('GeometryNodeJoinGeometry')
    for sock in (surf,mesh):put(join.inputs[0],sock)
    g.n('NodeGroupOutput',{0:join.outputs[0]});g.arrange();return t
trace=wireGN()
for ob in arms.objects:
    if ob.name.endswith('•  R'):
        clone=obj('TRACE   '+ob.name,ob.data,wire.collection);clone.matrix_world=ob.matrix_world
        clone.modifiers.new('Visible base topology','NODES').node_group=trace
