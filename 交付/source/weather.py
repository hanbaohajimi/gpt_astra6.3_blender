# Weather is entirely local: true 3D geometry, deterministic clock, no caches.
rng=np.random.default_rng(7007)
rainfolder=collection('03.1   Wind fields',weather)
drops=collection('03.2   Runoff',weather)
splash=collection('02.1   Breakers',sea)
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
def distance(g):return g.n('ShaderNodeCameraData').outputs['View Distance']
def wires():
    rain,g=material('Monsoon  /  fine drops',(.276,.491,.719))
    m=g.math
    d=distance(g)
    near=m('MULTIPLY_ADD',d,.146,-.614,clamp=True)
    far=m('DIVIDE',1,m('MULTIPLY_ADD',d,.028,.959))
    alpha=m('MULTIPLY',m('MULTIPLY',near,far),g.n('ShaderNodeAttribute',attribute_name='brilliance').outputs['Fac'])
    # The diffuse lobe responds to actual spotlights as they rake the rain
    shine=g.n('ShaderNodeBsdfDiffuse',{'Color':g.mix(1,(.37,.519,.703),alpha,'MULTIPLY'),'Roughness':.67}).outputs[0]
    emission=g.glassglow((.312,.568,.813),m('MULTIPLY',alpha,.347))
    g.out(g.addsh(emission,shine))
    return rain
rainshader=wires()
def rainblock(name,p,ext,count,width,length,glow):
    vel=np.array([8.6,4.98,-25.7]);A=vel/np.linalg.norm(vel)
    B1=np.cross(A,[0,1,0]);B1/=np.linalg.norm(B1);C=np.cross(A,B1)
    pt=np.array(p)+np.array(ext)*rng.uniform(-.5,.5,(count,3))
    angle=rng.uniform(-pi,pi,(count,1));lens=length*rng.uniform(.47,1.49,(count,1));w=width*rng.uniform(.45,1.56,(count,1))
    delta=A*lens
    across=w*(np.cos(angle)*B1+np.sin(angle)*C)
    along=w*(-np.sin(angle)*B1+np.cos(angle)*C)
    verts=np.stack([pt-delta*.5,pt+across,pt+delta*.5,pt-across,pt+along,pt-along],axis=1)
    ids=6*np.arange(count)[:,None,None];faces=(ids+np.array([[0,1,2,3],[0,4,2,5]])).reshape(-1,4)
    br=glow*rng.lognormal(-.24,.523,count).clip(.16,2.4)
    speed=rng.uniform(.813,1.224,count)
    o=meshfast(name,verts,faces,rainshader,rainfolder,{'origin':np.repeat(pt,6,axis=0),'brilliance':np.repeat(br,6),'drift':np.repeat(speed,6)})
    o.display_type='BOUNDS'
    g,mesh,t,co=geotree(name+'  •  gust')
    m=g.math;v=g.vec
    seed=attr(g,'origin','FLOAT_VECTOR')
    dt=m('MULTIPLY',t,attr(g,'drift'))
    a=v('SCALE',tuple(vel),scale=dt)
    # A rolling squall bends the traces at the same time that it advects their centres.
    ph=m('MULTIPLY_ADD',t,1.41,v('DOT_PRODUCT',seed,(.069,.027,.006)))
    gust1=m('TANH',m('MULTIPLY_ADD',t,1.524,-22.451))
    gust2=m('TANH',m('MULTIPLY_ADD',t,1.905,-38.92))
    shift=m('ADD',m('MULTIPLY_ADD',gust1,.96,.96),m('MULTIPLY_ADD',gust2,1.051,1.051))
    variation=m('MULTIPLY_ADD',m('SINE',ph),.778,shift)
    lateral=m('MULTIPLY',m('COSINE',m('MULTIPLY',ph,.519)),.476)
    a=v('ADD',a,g.comb(variation,lateral,0))
    start=tuple(np.array(p)-np.array(ext)*.5)
    local=v('SUBTRACT',co,seed)
    relative=g.sep(local)[2]
    push=m('ADD',m('MULTIPLY_ADD',m('MULTIPLY',gust1,gust1),-.058,.058),m('MULTIPLY_ADD',m('MULTIPLY',gust2,gust2),-.082,.082))
    slope=m('MULTIPLY_ADD',m('COSINE',ph),.042, push)
    local=v('ADD',local,g.comb(m('MULTIPLY',relative,m('MULTIPLY',slope,-1)),m('MULTIPLY',relative,m('MULTIPLY',lateral,.045)),0))
    new=v('ADD',v('WRAP',v('ADD',seed,a),tuple(np.array(start)+np.array(ext)),start),local)
    mesh=g.n('GeometryNodeSetPosition',{'Geometry':mesh,'Position':new}).outputs[0]
    geomod(o,g,mesh)
rainblock('R01    /   Outer harbour',(0,5,44),(295,259,109),74236,.022,1.612,.481)
rainblock('R02    /   Squall',(0,-25,34),(116,158,83),67856,.015,.982,.448)
rainblock('R03    /   Close veil',(0,-3,42),(63,70,54),40266,.009,.672,.315)

# Spray particles. All transforms are functions of shot time in native geometry nodes.
def mistmat(name,color,amp,noiseScale):
    mat,g=material(name,color)
    a=g.math;v=g.vec
    geo=g.n('ShaderNodeNewGeometry').outputs
    normal=a('ABSOLUTE',v('DOT_PRODUCT',geo['Normal'],geo['Incoming']))
    co=geo['Position']
    t=timevalue(g)
    smoke=g.noise(v('ADD',co,g.comb(a('MULTIPLY',t,-2.71),a('MULTIPLY',t,-.515),a('MULTIPLY',t,-.839))),noiseScale,5,.652,.261)
    wisps=g.ramp(smoke,[(.242,0),(.421,.106),(.523,.537),(.72,1)])
    phase=a('MULTIPLY',a('POWER',normal,1.181),wisps)
    g.out(g.glassglow(color,a('MULTIPLY',phase,amp)))
    return mat
plume=mistmat('Spume   /   edge light',(.453,.797,1),.236,.738)
drizzle=mistmat('Spume   /   fine ejecta',(.553,.79,1),.134,3.2)
spraymat,g=material('Spume   /   fragments',(.643,.792,.865))
col=g.mix(g.n('ShaderNodeObjectInfo').outputs['Random'],(.531,.671,.734),(.898,.94,.966))
g.out(g.bs(col,.089,.291,.33,em=(.218,.351,.44),power=.439))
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
def blast():
    for j in [-1,1,0,2]:
        N=4932 if j in (-1,1) else 22363 if j==0 else 8731
        r=lambda a,b:rng.uniform(a,b,N)
        polar=r(-pi,pi)
        d=r(2.41,4.43)
        x=j*13.03+d*np.cos(polar);y=-.38+d*np.sin(polar)
        z=r(-.757,.85)
        vx=np.cos(polar)*r(.886,4.283)+r(.264,1.93);vy=np.sin(polar)*r(1.614,4.285)+.827
        h=rng.gamma(1.26,.826,N).clip(.198,3.25)
        t=r(0,3.2);span=np.sqrt(8*h/9.81)*r(.869,1.176)
        shr=rng.lognormal(-3.59,.541,N).clip(.006,.091)
        fall=r(-1.821,-.697)
        if j==0:
            polar=r(-pi*.966,.223)
            polar=np.round(polar*4.14)/4.14+r(-.131,.131)
            x=-13.036+d*np.cos(polar)+r(-1.833,.394)
            y=-.88+d*np.sin(polar)+r(-2.76,-.164);z=r(-.331,1.739)
            h=rng.gamma(2.15,1.36,N).clip(.343,7.598)*r(.713,1.193)*(.71+.429*np.sin(polar*5)**2)
            span=np.sqrt(8*h/9.81)*r(.856,1.08)
            vx=np.cos(polar)*r(2.732,7.39)+r(.267,3.122)
            vy=np.sin(polar)*r(1.316,7.124)+r(-2.07,2.611)
            shr*=r(.394,.832)*np.clip(1.11-.047*h,.48,1.11)
            t=knot(breaking)-span*.477+rng.normal(0,.155,N)
            fall=r(-3.246,-.741)
        elif j==2:
            x=r(-48,126)
            y=r(56.8,59.235)
            z=r(-.228,1.712)
            vx=r(-.31,3.642);vy=r(-2.311,2.039)
            h=rng.gamma(1.531,1.278,N).clip(.414,5.65)
            span=np.sqrt(8*h/9.81)*r(.757,1.217)
            shr*=1.22
        center=np.column_stack([x,y,z])
        travel=np.column_stack([vx,vy,fall])
        o=dots(['W04   /   F383','W03   /   Port leg','W05   /   Quay','W03   /   Starboard leg'][j],splash,center,travel,shr,span,t,mode='once' if j==0 else 'cycle',amplitude=h,src=center,streak=2.149 if j==0 else 1.551)
        if j==0:
            for f,state in [(1,True),(336,False),(432,True)]:key(o,'hide_render',f,state)
blast()
# Wind-driven spume, its density breaks up with time even when point shapes overlap.
for side in sides():
    for i in range(4):
        a=i*pi*.5+.311
        p=V((side*13.04+3.31*cos(a),-.367+3.37*sin(a),.977))
        with group('W06   /   Wake %s %02d'%(tag(side),i),splash,shadow=False) as wake:
            for j in range(3):
                ball((rng.uniform(-1.38,1.38),rng.uniform(-1.24,1.24),rng.uniform(.0,.62)),(rng.uniform(2.19,3.88),rng.uniform(1.42,3.62),rng.uniform(1.19,2.06)),plume,12,8)
        o=traits(wake.o);o.display_type='WIRE'
        for f in range(-8,740,6):
            t=knot(f)
            u=.499+.481*sin(t*2.034+i+side*1.42)*cos(t*.563+.912*i)
            key(o,'scale',f,(.764+.52*u,.83+.25*u,.525+u))
            key(o,'location',f,p+V((1.31*sin(t*1.497+i),.76*cos(t*1.34+side),u*1.73-.68)))
for i in range(12):
    with group('W07   /   Shoal   %02d'%i,splash,shadow=False) as chunk:
        ball(O,(rng.uniform(1.544,3.441),rng.uniform(1.83,3.26),rng.uniform(1.763,3.714)),plume,16,10)
    o=traits(chunk.o);o.display_type='WIRE'
    angle=rng.uniform(-pi,-.351)
    p=V((-13.14+3.611*cos(angle),-1.971+3.633*sin(angle),1.14))
    f0=round(383+rng.uniform(-3,4))
    for df,sz,h in [(-26,.004,-1),(-15,.344,.4),(-5,.85,1.681),(0,1,3.118),(7,.801,2.433),(19,.47,.316),(29,.003,-2)]:
        key(o,'scale',f0+df,(sz,sz,sz))
        key(o,'location',f0+df,p+V(((df+11)*.189,(df+13)*.067,h)))
with group('W08   /   Shore haze',splash,shadow=False) as shore:
    for j in range(23):ball((-43+j*8,58.154,rng.uniform(1.14,3.422)),(7.744,2.462,rng.uniform(1.946,3.077)),plume,12,7)
traits(shore.o).display_type='WIRE'

def sheetmat():
    mat,g=material('Spume   /   broken crests',(.49,.68,.818))
    a=g.math;v=g.vec
    t=timevalue(g)
    geom=g.n('ShaderNodeNewGeometry').outputs
    x,y,z=g.sep(g.n('ShaderNodeTexCoord').outputs['Generated'])
    co=v('ADD',geom['Position'],g.comb(a('MULTIPLY',t,-2.83),a('MULTIPLY',t,-.474),a('MULTIPLY',t,-3.633)))
    holes=g.noise(v('MULTIPLY',co,(1.264,1.143,.771)),1.718,4,.621,.378)
    fine=g.noise(co,6.36,2,.517)
    shaped=a('ADD',a('MULTIPLY_ADD',z,-.63,.399),a('MULTIPLY_ADD',fine,.387,-.189))
    opacity=g.ramp(a('ADD',shaped,holes),[(.34,0),(.469,.42),(.568,.855),(.737,1)])
    surf=g.bs(g.mix(fine,(.168,.323,.412),(.839,.947,1)),.19,.37,.22,g.bump(holes,.89,.26),em=(.084,.176,.241),power=.543)
    trans=g.n('ShaderNodeBsdfTransparent').outputs[0]
    g.out(g.n('ShaderNodeMixShader',{0:opacity,1:trans,2:surf}).outputs[0])
    return mat
curtain=sheetmat()
def plumeSheet(i):
    phi=rng.uniform(0,6.28)
    def f(u,v,k):
        a=phi+u*6.282
        height=(.72+.173*sin(a*1.77)+.099*sin(a*4.1)+.044*cos(a*11.78))
        return ((u-.5)*(2.407+1.874*v)+.373*v*v+.096*sin(6*v+a),v*v*(1.58+.62*sin(a*.674))+.221*sin(a+v*3.909)+.069*sin(a*5.738-v*8),v*height*(4.515+1.211*cos(phi))+.077*cos(a*3+v*18.71)-.431)
    with group('W09    /    Tearing front   %02d'%i,splash,shadow=False) as b:solid(f,37,12,curtain,True,True)
    o=traits(b.o)
    ang=-pi+rng.random()*pi*1.1
    if i<12:
        pos=V((-13.01+4.102*cos(ang),-1.938+4.183*sin(ang),.842))
        o.rotation_euler.z=ang-pi*.5
        for dt,sc,h in [(-23,.001,-.8),(-13,.344,-.47),(-7,.699,.16),(0,1,.857),(7,.826,.485),(14,.445,.14),(23,.001,-1.65)]:
            key(o,'location',383+dt,pos+V(((dt+9)*(.063+.108*cos(ang)),(dt+9)*.071*sin(ang),h)))
            key(o,'scale',383+dt,(sc,sc,.94*sc))
    else:
        if i<22:
            pos=V(((-1 if i%2 else 1)*13+3.172*cos(ang),-.369+3.422*sin(ang),.344))
            o.rotation_euler.z=ang-pi*.5
        else:
            pos=V((rng.uniform(-31,119),58.41,.877));o.rotation_euler.z=rng.uniform(-.272,.272)
        period=rng.uniform(1.412,3.816)
        for f in range(-7,738,6):
            t=knot(f);q=.55+.437*cos(t*tau/period+phi)+.126*sin(t*4.77-phi)
            key(o,'location',f,pos+V((sin(t*2.433+phi)*.724,.448*cos(q),q-.859)))
            key(o,'scale',f,(1.13,.932,max(.083,q)*(.647 if i<22 else 1.292)))
for ii in range(44):plumeSheet(ii)

# Surface contact on the actual armour rather than a camera-facing rain layer
from mathutils.bvhtree import BVHTree
def beads():
    drip,g=material('Condensate    /    flowing water',(.112,.296,.427))
    m=g.math;v=g.vec
    t=timevalue(g)
    geo=g.n('ShaderNodeNewGeometry').outputs
    coord=v('ADD',geo['Position'],g.comb(0,0,m('MULTIPLY',t,2.34)))
    field=g.noise(v('MULTIPLY',coord,(9.563,9.203,2.791)),1,2,.615)
    col=g.mix(field,(.009,.03,.049),(.394,.594,.718))
    bs=g.bs(col,.543,.088,.823,g.bump(field,.72,.063),em=(.085,.136,.172),power=field)
    transparency=g.ramp(field,[(.244,.002),(.413,.235),(.58,.932),(.718,1)])
    tr=g.n('ShaderNodeBsdfTransparent').outputs[0]
    g.out(g.n('ShaderNodeMixShader',{0:transparency,1:tr,2:bs}).outputs[0])
    return drip
rivulet=beads()
runoffpaths=[]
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
    for pt,r,h,k in [((0,0,63),(18,7),43,5153),((0,-3.3,61),(8,4),47,2274),((-15,-.8,43),(5,5),28,543),((17.5,-.9,44),(5,5),27,543),((0,0,37),(10,4),26,1021),((-10,-2,17),(4,4),8,528),((10,-2,17),(4,4),8,528)]:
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
                p,n,face,dist=tree.ray_cast((xs,-16,z),(0,1,0),16+limit)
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
                flow(j*x,11.44,6.21,-1,.001,.024)
            for x in [2.238,2.447,1.319,1.647,.828]:
                flow(j*x,58.22,56.29+rng.uniform(.12,.42),-1,.001,.0124)
            # Eaves and lower edges have their own fall lines
            for x,y in [(12.43,-3.666),(14.896,-3.817),(15.379,-3.892),(16.334,-3.728),(16.844,-3.33),(15.22,3.64),(9.1,-3.21),(7.06,-2.83),(4.47,-5.802),(3.177,-5.71),(11.756,-1.114)]:
                hit=tree.ray_cast((j*x,y,41.9),Z,15)
                if hit[0]:drains.append((hit[0],rng.uniform(.432,.898)))
    with space(turn):
        for side in sides():
            with space(mirror(side)):
                for u in [.11,.17,.36,.39,.74,.88]:
                    drain(spa(.18,u,.033),.612)
                for i in range(3):
                    drain(foil(6.72+i*1.002,.068,-.825),.587)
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
    with space(turn):
        for j in sides():
            with space(mirror(j)):
                for p,r in [((13.35,-1.51,53.963),(3.452,2.73,.628)),((6.14,-2.746,52.689),(2.21,1.73,.569)),((9.52,.2,56.948),(3.43,1.988,.677)),((11.194,-3.83,10.817),(2.331,1.486,.539)),((5.12,-.832,34.834),(2.81,1.524,.622))]:
                    ball(p,r,drizzle,16,8)
        ball((0,-1.414,58.308),(2.044,2.102,.41),drizzle,16,7)
traits(mist.o).display_type='WIRE'

# Local aerial perspective from flood-lit mist and high gantries
def aureole(color,weight,name):
    m,g=material('Aerosol   /   '+name,color)
    geo=g.n('ShaderNodeNewGeometry').outputs
    f=g.math('POWER',g.math('ABSOLUTE',g.vec('DOT_PRODUCT',geo['Normal'],geo['Incoming'])),5.6)
    g.out(g.glassglow(color,g.math('MULTIPLY',f,weight)))
    return m
vapour=aureole((1,.322,.072),.179,'Sodium')
icefog=aureole((.443,.726,1),.127,'Iodide')
harbourfog=mistmat('Mist   /   heavy air',(.329,.542,.817),.084,.043)
with group('R04   /   Pool diffusion',weather,shadow=False) as halo:
    for p,old in pools:
        mat=vapour if old else icefog
        ball(p,9.36,mat,14,10)
        ball(V(p)-12.14*Z,(15.073,15.073,19.847),mat,14,9)
    for xx in [-116,-52,103]:
        for yy in [13,43,62,95,116]:ball((xx,yy,45.576),(8.2,9.5,8.21),icefog if yy in (43,95) else vapour,14,10)
    for i in range(-13,14):ball((i*14.814+1,61.88,12.74),(5.6,5.3,6.71),vapour if i%5 else icefog,14,10)
traits(halo.o).display_type='WIRE'
with group('R05   /   Sea fret',weather,shadow=False) as airglow:
    for i in range(-6,7):
        ball((i*27.1,48+rng.uniform(-6,7),8.2),(35.1,21,9.82),harbourfog,15,8)
        ball((i*46.3,172+rng.uniform(-21,21),44.5),(79,37.21,56.88),harbourfog,16,8)
    for j in range(3):
        ball((j*50-50,-54,4.542),(33.3,24.1,5.26),harbourfog,20,10)
traits(airglow.o).display_type='WIRE'
for xx in [-118,-62,-162,-213,-257]:
    lamp('808  /  quay wash',(xx,18,37.41),23258,(1,.429,.135),3.441,'AREA',(xx,39.1,10.41))
# Single cloud-to-ground discharge beyond the outer harbour
plasma=glow('Thunder   /   ion channel',(.667,.804,1),0,[(1,0),(498,0),(500,4),(503,42),(504,31),(507,9),(510,1.87),(512,0),(720,0)])
def fracture(a,b,steps,offset):
    if steps<1:return [a,b]
    z=(a+b)*.5+V(rng.normal(0,offset,3))*V((1,1,.33))
    return fracture(a,z,steps-1,offset*.518)[:-1]+fracture(z,b,steps-1,offset*.518)
with group('R06   /   F503 • Return stroke',weather,shadow=False) as channel:
    path=fracture(V((-36,261,259)),V((-27,254,6)),7,23.7)
    tube(path,[.428*(1-i*.0032) for i in range(len(path))],plasma,6)
    for i in [29,39,56,69,76,81,92,101]:
        branch=fracture(path[i],path[i]+V((rng.uniform(-45,52),rng.uniform(-28,11),rng.uniform(-54,-22))),5,6.51)
        tube(branch,[.195*(1-i*.028) for i in range(len(branch))],plasma,5)
        for j in (9,15,19):
            twig=fracture(branch[j],branch[j]+V((rng.uniform(-12,12),4,rng.uniform(-17,-7))),3,2.83)
            tube(twig,.055,plasma,4)
bolt=channel.o
for f,val in [(1,True),(500,False),(511,True)]:key(bolt,'hide_render',f,val);key(bolt,'hide_viewport',f,val)
