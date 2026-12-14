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
def gauss(g,x,w):
    m=g.math;return m('EXPONENT',m('MULTIPLY',m('MULTIPLY',x,x),-1/(w*w)))
def knot(time):
    return 1/24*(time-1)
breaking=383
def swell(o):
    g,src,t,p=geotree('Gerstner sea    /    9 directional bands and forward wash')
    m=g.math;v=g.vec
    x,y,z=g.sep(p)
    offset=(0,0,0)
    crest=0
    for a,w,A,ph,k in [(8,32,.817,1.132,.641),(-15,18,.592,.232,.647),(21,11,.335,3.67,.681),(-34,7.76,.213,.914,.572),(45,5.43,.178,1.12,.473),(-62,4.017,.144,2.914,.411),(1,2.33,.105,.275,.365),(74,1.72,.065,3.722,.314),(-43,1.27,.058,1.559,.214)]:
        direction=(sin(a*D),cos(a*D),0)
        q=tau/w
        theta=m('ADD',m('MULTIPLY_ADD',v('DOT_PRODUCT',p,direction),q,ph),m('MULTIPLY',t,-sqrt(9.81*q)))
        cosT=m('COSINE',theta)
        horz=v('SCALE',direction,scale=m('MULTIPLY',m('SINE',theta),-A*k))
        offset=v('ADD',offset,v('ADD',horz,g.comb(0,0,m('MULTIPLY',cosT,A))))
        crest=m('MULTIPLY_ADD',cosT,pow(A,.57),crest)
    # A single pressure front reaches the near leg at the timed breaker
    dxy=v('SUBTRACT',p,g.comb(-13.55,m('MULTIPLY_ADD',m('SUBTRACT',t,knot(breaking)),7.62,-4.31),0))
    envelope=gauss(g,m('SUBTRACT',t,knot(breaking)),1.71)
    breaker=m('MULTIPLY',envelope,gauss(g,v('LENGTH',v('MULTIPLY',dxy,(.29,1,0))),2.877))
    rip=g.noise(v('SUBTRACT',p,g.comb(m('MULTIPLY',t,.67),m('MULTIPLY',t,2.177),0)),.547,3,.593)
    local=0;rear=0
    for j in sides():
        ctr=(j*13.03,-.38,0)
        d=v('DISTANCE',p,ctr)
        r=m('SUBTRACT',d,3.27)
        face=gauss(g,r,2.61)
        local=m('ADD',local,face)
        pulse=m('ADD',m('MULTIPLY',r,2.266),m('MULTIPLY',t,-5.21))
        wake=m('MULTIPLY',gauss(g,r,9.524),m('MULTIPLY_ADD',m('COSINE',pulse),.496,.503))
        rear=m('ADD',rear,wake)
    wall=gauss(g,m('SUBTRACT',y,59.44),3.77)
    # A band of returning wash follows the curvature and lateral drift of the berthed hull.
    sx=m('SUBTRACT',x,m('MULTIPLY_ADD',m('SINE',m('MULTIPLY',t,.537)),.266,-174))
    sy=m('SUBTRACT',y,m('MULTIPLY_ADD',m('COSINE',m('MULTIPLY',t,.791)),.36,38.42))
    fx=m('MAXIMUM',0,m('MULTIPLY_ADD',sx,.2816,-25.73))
    ax=m('MAXIMUM',0,m('MULTIPLY_ADD',sx,-.52,-67.63))
    keel=m('SUBTRACT',v('LENGTH',g.comb(m('ADD',fx,ax),sy,0)),16.912)
    edge=m('MULTIPLY',gauss(g,keel,3.761),m('MULTIPLY_ADD',m('SINE',m('SUBTRACT',m('MULTIPLY',keel,1.83),m('MULTIPLY',t,3.97))),.34,.728))
    # The vessel is berthed. Local swell strikes the hull in patches rather than leaving a power wake.
    broken=g.noise(v('SUBTRACT',p,g.comb(m('MULTIPLY',t,1.367),m('MULTIPLY',t,3.29),0)),.116,3,.633,.27)
    edge=m('MULTIPLY',edge,g.ramp(broken,[(.226,.073),(.477,.581),(.729,.889)]))
    reach=m('MULTIPLY',gauss(g,m('SUBTRACT',keel,2.98),4.368),.194)
    stress=m('ADD',breaker,m('ADD',local,m('ADD',wall,m('ADD',edge,reach))))
    spray=m('ADD',m('MULTIPLY',stress,1.299),m('MULTIPLY',rear,.772))
    foam=m('ADD',m('ADD',m('MULTIPLY_ADD',crest,.138,.136),m('MULTIPLY',spray,.334)),m('MULTIPLY_ADD',rip,.832,-.394))
    foam=m('MULTIPLY_ADD',edge,.148,foam)
    # Short, low, wind-driven surface corrugation with its own motion.
    capillary=g.noise(v('ADD',v('MULTIPLY',p,(.86,1.37,1)),g.comb(m('MULTIPLY',t,-.476),m('MULTIPLY',t,-1.662),m('MULTIPLY',t,.428))),1.27,2,.62)
    ripple=m('MULTIPLY_ADD',capillary,.289,-.1445)
    h=m('ADD',m('MULTIPLY_ADD',rip,.548,-.274),m('MULTIPLY',spray,m('MULTIPLY_ADD',rip,2.169,-.302)))
    h=m('MULTIPLY_ADD',breaker,2.317,m('ADD',h,ripple))
    offset=v('ADD',offset,g.comb(0,0,h))
    src=g.n('GeometryNodeStoreNamedAttribute',{'Geometry':src,'Name':'comb','Value':foam},data_type='FLOAT',domain='POINT').outputs[0]
    mesh=g.n('GeometryNodeSetPosition',{'Geometry':src,'Offset':offset}).outputs[0]
    geomod(o,g,mesh)
def spindrift():
    water,g=material('NORTH ATLANTIC    /    wind, chalk, rain',(.017,.071,.097))
    v=g.vec;m=g.math;t=timevalue(g)
    p=g.n('ShaderNodeNewGeometry').outputs['Position']
    comb=g.n('ShaderNodeAttribute',attribute_name='comb').outputs['Fac']
    vel=g.comb(m('MULTIPLY',t,-.98),m('MULTIPLY',t,-2.572),0)
    coord=v('ADD',p,vel)
    sm=g.noise(v('MULTIPLY',coord,(1.44,2.11,1.38)),2.14,4,.626,.187)
    field=g.noise(v('MULTIPLY',coord,(.57,1.37,1)),.85,4,.62,.38)
    threads=g.n('ShaderNodeTexVoronoi',{'Vector':v('ADD',coord,v('SCALE',g.comb(field,sm,field),scale=.58)),'Scale':1.55},feature='DISTANCE_TO_EDGE',voronoi_dimensions='3D').outputs[0]
    pattern=m('ADD',m('MULTIPLY_ADD',field,.674,-.318),m('MULTIPLY_ADD',sm,.971,-.551))
    value=m('ADD',m('ADD',comb,pattern),m('MULTIPLY',g.ramp(threads,[(0,.93),(.113,0)]),.156))
    fact=g.ramp(value,[(.289,0),(.426,.024),(.545,.319),(.693,.931),(.887,1)],'EASE')
    foamcol=g.mix(sm,(.135,.246,.287),(.768,.874,.931))
    surf=g.mix(field,(.0018,.011,.019),(.019,.062,.069))
    c=g.mix(fact,surf,foamcol)
    grain=g.noise(v('ADD',v('MULTIPLY',p,(.914,1.741,.794)),g.comb(0,m('MULTIPLY',t,-1.695),m('MULTIPLY',t,.89))),9.6,2,.568)
    # Local capillary rings break up specular returns from the quay lights.
    cells=g.n('ShaderNodeTexVoronoi',{'Vector':p,'Scale':3.076},feature='F1',voronoi_dimensions='2D').outputs
    age=m('FRACT',m('MULTIPLY_ADD',t,2.468,g.sep(cells['Color'])[0]))
    ringDist=m('ABSOLUTE',m('MULTIPLY_ADD',age,-.438,cells['Distance']))
    ridge=m('MULTIPLY',g.ramp(ringDist,[(0,1),(.031,.574),(.066,0)]),m('SUBTRACT',1,age))
    h=m('ADD',m('MULTIPLY',grain,.092),m('MULTIPLY_ADD',field,2.78,sm))
    h=m('MULTIPLY_ADD',ridge,.051,h)
    normal=g.bump(h,.735,.111)
    rough=m('MULTIPLY_ADD',fact,.487,m('MULTIPLY_ADD',grain,.166,.089))
    bs=g.bs(c,m('MULTIPLY_ADD',fact,-.324,.364),rough,m('MULTIPLY_ADD',fact,-.65,.668),normal)
    put(bs.node.inputs['Coat IOR'],1.337)
    g.out(bs)
    return water
def makegrid():
    def seg(a,b,h,n):return np.linspace(a,b,n,endpoint=False)
    def extent(lo,hi,step):
        return np.r_[lo-(np.geomspace(1,986,84)[::-1]-1)*1.06,np.arange(lo+step,hi-.5*step,step),hi+(np.geomspace(1,986,84)-1)*1.06]
    xs=extent(-56,65,.199);ys=extent(-98,63,.192)
    xx,yy=np.meshgrid(xs,ys)
    verts=np.stack([xx,yy,np.zeros_like(xx)],axis=-1).reshape(-1,3).astype(np.float32)
    ids=np.arange(xx.size,dtype=np.int32).reshape(xx.shape)
    quads=np.stack([ids[:-1,:-1],ids[:-1,1:],ids[1:,1:],ids[1:,:-1]],axis=-1).reshape(-1,4)
    mesh=bpy.data.meshes.new('Nonuniform sea grid')
    mesh.vertices.add(len(verts));mesh.vertices.foreach_set('co',verts.ravel())
    mesh.loops.add(quads.size);mesh.loops.foreach_set('vertex_index',quads.ravel())
    mesh.polygons.add(len(quads));mesh.polygons.foreach_set('loop_start',np.arange(0,quads.size,4,dtype=np.int32))
    mesh.polygons.foreach_set('use_smooth',np.ones(len(quads),dtype=bool));mesh.update(calc_edges=True)
    mesh.materials.append(spindrift())
    o=obj('W01   /   Tidal field   •   mean 0 m',mesh,sea)
    info('Grid',xx.shape)
    swell(o)
makegrid()
with group('W02   /   Seabed    •    −12 m',sea):
    box((0,-23,-12.4),(970,653,.8),dark)
