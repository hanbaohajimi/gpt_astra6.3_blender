# Re-cast adhesion and runoff in world space on the newly articulated mesh.
s.frame_set(1)
drops=next(c for c in weather.children if c.name.startswith('03.2'))
sliding=next(c for c in weather.children if c.name.startswith('03.3'))
rivulet=next(m for m in bpy.data.materials if m.name.startswith('Condensate') and 'meniscus' not in m.name) if any(m.name.startswith('Condensate') and 'meniscus' not in m.name for m in bpy.data.materials) else next(o for o in drops.objects if o.name.startswith('D01')).data.materials[0]
drizzle=next(o for o in drops.objects if o.name.startswith('D06')).data.materials[0]
spraymat=next(o for o in drops.objects if o.name.startswith('D05')).data.materials[0]
rivulet.use_fake_user=drizzle.use_fake_user=spraymat.use_fake_user=True
for folder in (drops,sliding):
    for o in list(folder.objects):
        me=o.data
        bpy.data.objects.remove(o,do_unlink=True)
        if not me.users:bpy.data.meshes.remove(me)
def collection(name,parent):
    assert parent==weather
    return sliding
info=say
rng=np.random.default_rng(734211)
runoffpaths=[];drains=[]
def drain(p,i):drains.append((globalp(p),i))
for j in sides():
    sh,el,wr=arm_landmarks(j)
    axis=rot(-16 if j<0 else -22,'Y')@rot(-16 if j<0 else -23,'X')@rot(-39 if j<0 else -103)
    with space(handT[j]@turn@mirror(j)@T(wr,axis)):
        for i,sc in enumerate([.794,1.01,1.052,.967]):
            p=V(((i-1.5)*1.19,.02,-4.336+.106*abs(i-1.8)))
            p+=rot(-67-2*i,'X')@(-Z)*1.721*sc
            drain(p-Z*.446,.63)
    with space(bracerT[j]@turn@mirror(j)@along(wr,el,rot(9 if j>0 else -11)@X)):
        for k in (-1,0,1):drain((k*1.24,-1.83,1.05),.471)
    with space(elbowT[j]@turn@mirror(j)@T(el,rot(-9 if j<0 else 18))):drain((-.148,1.91,-1.31),.81)
with space(bracerT[1]@turn@T((24.203,-6.193,27.335),rot(-23,'Y')@rot(-12,'X')@rot(-19))):drain((0,0,-27.948),1.04)
def meshfast(name,verts,faces,mat,c,attrs={},vis=False):
    mesh=bpy.data.meshes.new(name)
    p=np.ascontiguousarray(verts,dtype=np.float32).reshape(-1,3)
    q=np.ascontiguousarray(faces,dtype=np.int32)
    mesh.vertices.add(len(p));mesh.vertices.foreach_set('co',p.ravel())
    mesh.loops.add(q.size);mesh.loops.foreach_set('vertex_index',q.ravel())
    mesh.polygons.add(len(q));mesh.polygons.foreach_set('loop_start',np.arange(0,q.size,q.shape[1],dtype=np.int32))
    mesh.materials.append(mat)
    for field,data in attrs.items():
        data=np.ascontiguousarray(data,dtype=np.float32)
        vec=data.size==p.size
        a=mesh.attributes.new(field,'FLOAT_VECTOR' if vec else 'FLOAT','POINT')
        a.data.foreach_set('vector' if vec else 'value',data.ravel())
    mesh.update(calc_edges=True)
    o=obj(name,mesh,c)
    if not vis:traits(o)
    return o
def attr(g,name,kind='FLOAT'):
    return g.n('GeometryNodeInputNamedAttribute',{'Name':name},data_type=kind).outputs[0]
def geotree(name):
    t=bpy.data.node_groups.new(name,'GeometryNodeTree')
    for io in ('INPUT','OUTPUT'):t.interface.new_socket(name='Geometry',in_out=io,socket_type='NodeSocketGeometry')
    g=Graph(t);src=g.n('NodeGroupInput').outputs[0]
    sec=g.n('GeometryNodeInputSceneTime').outputs['Seconds']
    clock=g.math('SUBTRACT',sec,1/24)
    coord=g.n('GeometryNodeInputPosition').outputs[0]
    return g,src,clock,coord
def geomod(o,g,mesh):
    g.n('NodeGroupOutput',{0:mesh})
    g.arrange()
    o.modifiers.new(g.t.name,'NODES').node_group=g.t
def dots(name,c,center,path,rad,lifetime,delays,mat=spraymat,mode='cycle',fall=0,amplitude=None,src=None,streak=1.76):
    # Square bipyramids, each from a different local launch point
    N=len(center)
    pts=np.array([[1,0,0],[0,1,0],[-1,0,0],[0,-1,0],[0,0,streak],[0,0,-streak]],dtype=np.float32)
    tri=np.array([(j,(j+1)%4,4) for j in range(4)]+[((j+1)%4,j,5) for j in range(4)])
    vtx=center[:,None,:]+rad[:,None,None]*pts[None,:,:]
    f=(np.arange(N)[:,None,None]*6+tri).reshape(-1,3)
    attributes={'vector':path,'span':lifetime,'start':delays}
    if amplitude is not None:attributes['lift']=amplitude
    if src is not None:attributes['source']=src
    o=meshfast(name,vtx,f,mat,c,{k:np.repeat(val,6,axis=0) for k,val in attributes.items()})
    g,mesh,t,p=geotree(name+' • motion')
    m=g.math;v=g.vec
    age=m('DIVIDE',m('SUBTRACT',t,attr(g,'start')),attr(g,'span'))
    u=m('FRACT',age) if mode=='cycle' else m('ADD',age,0,clamp=True)
    if fall:
        move=v('SCALE',attr(g,'vector','FLOAT_VECTOR'),scale=m('MULTIPLY',u,u))
    else:move=v('SCALE',attr(g,'vector','FLOAT_VECTOR'),scale=u)
    h=m('MULTIPLY',m('MULTIPLY',u,m('SUBTRACT',1,u)),4)
    if amplitude is not None:move=v('ADD',move,g.comb(0,0,m('MULTIPLY',h,attr(g,'lift'))))
    if src is not None:
        seed=attr(g,'source','FLOAT_VECTOR')
        shape=v('SCALE',v('SUBTRACT',p,seed),scale=m('POWER',h,.446))
        move=v('ADD',move,v('SUBTRACT',shape,v('SUBTRACT',p,seed)))
    mesh=g.n('GeometryNodeSetPosition',{'Geometry':mesh,'Offset':move}).outputs[0]
    geomod(o,g,mesh)
    return o
def wetting():
    bpy.context.view_layer.update()
    verts=[];faces=[]
    for ob in robot.all_objects:
        if ob.type!='MESH':continue
        a=len(verts)
        verts.extend([ob.matrix_world@v.co for v in ob.data.vertices])
        faces.extend([tuple(a+j for j in poly.vertices) for poly in ob.data.polygons])
    tree=BVHTree.FromPolygons(verts,faces)
    points=[];normals=[]
    for pt,r,h,k in [((1,-1.4,63),(18,7),43,5153),((1,-4.7,61),(8,4),47,2274),((-15,-3.89,43),(5,5),28,543),((18,2.75,44),(5,5),27,543),((0,0,37),(10,4),26,1021),((-11,.61,17),(4,4),8,528),((11,-7.5,17),(4,4),8,528)]:
        for j in range(k):
            start=V(pt)+V((rng.uniform(-r[0],r[0]),rng.uniform(-r[1],r[1]),0))
            loc,n,face,dist=tree.ray_cast(start,(.141,.083,-1),pt[2]-h)
            if loc is None or n.z<.175:continue
            points.append(tuple(loc));normals.append(tuple(n))
    points=np.array(points);normals=np.array(normals)
    N=len(points)
    info('Wet samples',N)
    with group('D01   /   Surface beads',drops,shadow=False) as beads:
        for p,n in zip(points[::2],normals[::2]):
            r=rng.uniform(.014,.038)
            ball(p,(r*1.18,r*.931,r*.831),rivulet,6,4,basis(n))
    center=points+.018*normals
    travel=rng.uniform(-1,1,(N,3))*[.36,.29,.079]+[.182,.113,-.269]
    height=rng.exponential(.095,N).clip(.093,.467)
    span=np.sqrt(8*height/9.81)
    rad=rng.uniform(.0074,.026,N)
    dots('D02   /   Impact',drops,center,travel,rad,span,rng.uniform(.04,1.01,N),amplitude=height,src=center,streak=1.562)
    # Fine runoff finds the frontmost point on the fabrication at each height.
    with group('D03   /   Collected rain',drops,shadow=False) as grooves:
        def flow(x,top,bottom,limit,delta,r):
            pts=[];xs=x
            def fin(ps):
                if len(ps)>3:
                    if len(ps)>=11:runoffpaths.append((ps.copy(),r))
                    tube(ps,[r*(.44+.54*sin(pi*i/(len(ps)-1))+.265*rng.random()) for i in range(len(ps))],rivulet,6)
            for j,z in enumerate(np.arange(top,bottom,-.083)):
                xs+=rng.uniform(-.019,.019)+delta
                p,n,face,dist=tree.ray_cast((xs,-25,z),(0,1,0),25+limit)
                if p is None or (pts and (p-pts[-1]).length>.271):
                    fin(pts);pts=[]
                if p and n.y<-.12:pts.append(p+n*(r*.51))
            fin(pts)
        for j in sides():
            for x in [10.68,11.435,11.87,12.13,12.216,13.38,14.988,15.06,15.4,16.46,16.757,17.01]:
                flow(j*x,53.82-rng.random()*.88,45.18+rng.uniform(0,3.66),-.16,.003,rng.uniform(.013,.031))
            for x in [1.97,2.299,3.312,4.82,5.602,5.735,6.23,6.76,7.34,7.519,8.06,9.11]:
                flow(j*x,52.95-rng.random()*1.71,44.28+rng.uniform(0,5),-2,.003,rng.uniform(.01,.025))
            for x in [8.36,8.96,9.114,10.2,11.846,12.029,12.533]:
                flow(j*x,11.44,6.21,6.87,.001,.024)
            for x in [2.238,2.447,1.319,1.647,.828]:
                flow(j*x,58.22,56.29+rng.uniform(.12,.42),-1,.001,.0124)
            # Eaves and lower edges have their own fall lines
            for x,y in [(12.43,-3.666),(14.896,-3.817),(15.379,-3.892),(16.334,-3.728),(16.844,-3.33),(15.22,3.64),(9.1,-3.21),(7.06,-2.83),(4.47,-5.802),(3.177,-5.71),(11.756,-1.114)]:
                hit=tree.ray_cast((j*x,y,41.9),Z,15)
                if hit[0]:drains.append((hit[0],rng.uniform(.432,.898)))
    with space(chestT@turn):
        for side in sides():
            with space(mirror(side)):
                for u in [.11,.17,.36,.39,.74,.88]:
                    drain(spa(.18,u,.033),.612)
                for i in range(3):
                    drain((6.72+i*1.002,3.26,55.33),.587)
                for i in range(3):
                    drain((3.741+.932*i,-5.268+.093*i,44.513),.525)
    with group('D04   /   Lip threads',drops,shadow=False):
        for p,intensity in drains:
            for j in range(2):
                h=rng.uniform(.368,2.58)*intensity
                q=p+V((.071*j,.011*j,.026))
                path=bez([q,q-Z*h*.51+X*.017,q+V((.116*h,.032*h,-h))],8)
                tube(path,[(.029+.029*intensity)*(1-.106*i)*rng.uniform(.712,1.12) for i in range(9)],rivulet,6)
    center=np.repeat(np.array([tuple(x[0]) for x in drains]),14,axis=0)
    N=len(center);center+=rng.normal(0,.055,(N,3))
    lengths=rng.uniform(1.516,7.73,N)
    travel=np.column_stack([lengths*rng.uniform(.127,.29,N),lengths*rng.uniform(.064,.214,N),-lengths])
    dots('D05   /   Shedding',drops,center,travel,rng.uniform(.009,.043,N),np.sqrt(lengths/4.903),rng.uniform(0,1.24,N),fall=1,src=center,streak=3.85)
wetting()
with group('D06   /   Local impact mist',drops,shadow=False) as mist:
    with space(chestT@turn):
        for j in sides():
            with space(mirror(j)):
                for p,r in [((13.35,-1.51,53.963),(3.452,2.73,.628)),((6.14,-2.746,52.689),(2.21,1.73,.569)),((9.52,.2,56.948),(3.43,1.988,.677)),((11.194,-3.83,10.817),(2.331,1.486,.539)),((5.12,-.832,34.834),(2.81,1.524,.622))]:
                    ball(p,r,drizzle,16,8) if p[2]>12 else None
        ball((0,-1.414,58.308),(2.044,2.102,.41),drizzle,16,7)
traits(mist.o).display_type='WIRE'

def moving_rivulets(paths):
    rr=random.Random(271811)
    pool=collection('03.3   Sliding beads    •    甲面汇流',weather)
    bead,g=material('Condensate   /   meniscus',(.47,.711,.841))
    geom=g.n('ShaderNodeNewGeometry').outputs
    dot=g.math('ABSOLUTE',g.vec('DOT_PRODUCT',geom['Normal'],geom['Incoming']))
    fade=g.ramp(dot,[(0,.98),(.3,.75),(.8,.28),(1,.171)])
    t=g.n('ShaderNodeBsdfTransparent').outputs[0]
    wet=g.bs((.173,.312,.375),.611,.082,.971,em=(.053,.101,.144),power=.389)
    g.out(g.n('ShaderNodeMixShader',{0:fade,1:t,2:wet}).outputs[0])
    with group('D07   /   Meniscus',pool,shadow=False) as proto:
        shell([(-1.922,0,0,.61,.594),(-1.46,0,-.017,.99,.914),(-.781,0,0,1,.924),(.618,0,0,.687,.534),(2.349,0,.016,.421,.381),(3.963,0,.066,.114,.141)],bead,9,.91)
    data=proto.o.data
    bpy.data.objects.remove(proto.o,do_unlink=True)
    cnt=0
    for j,(path,r) in enumerate(paths):
        n=len(path)
        if n<13:continue
        for q in range(2 if n>41 else 1):
            o=obj('D07   /   Catchment %03d.%02d'%(j+1,q+1),data,pool)
            o.visible_shadow=False;cnt+=1
            wind=rr.uniform(.011,.038)
            radius=r*rr.uniform(1.064,1.739)
            rate=rr.uniform(.923,2.768)
            total=max(15,round(n*.083*24/rate))
            gap=rr.randint(12,62)
            start=rr.randint(-total-gap,0)
            o.rotation_mode='QUATERNION'
            count=max(6,min(18,round(total/3.227)))
            for k in range(count+1):
                a=k/count
                u=.438*a+.562*a*a
                t=u*(n-1)
                i=min(n-2,int(t));point=mix(path[i],path[i+1],t-i)
                point=point+V((wind*a*.087,-.011,0))
                axis=path[max(0,i-1)]-path[min(n-1,i+2)]
                s=radius*min(1,a*7.2,(1-a)*9.8)*(1+.131*sin(6.283*a+.742*j))
                orient=axis.normalized().to_track_quat('Z','Y')
                if k:orient.make_compatible(prev)
                prev=orient.copy()
                f=start+total*a
                key(o,'location',f,point)
                key(o,'scale',f,(s,s*.842,s*(.56+.61*a)))
                key(o,'rotation_quaternion',f,orient)
                if k==0:begin=(point,orient)
            for prop,val in [('location',begin[0]),('scale',V((0,0,0))),('rotation_quaternion',begin[1])]:
                key(o,prop,start+total+gap,val)
            linear(o)
            for layer in o.animation_data.action.layers:
                for strip in layer.strips:
                    for bag in strip.channelbags:
                        for fc in bag.fcurves:fc.modifiers.new('CYCLES')
    info('Sliding beads',cnt)
moving_rivulets(runoffpaths)

s.frame_set(1)
