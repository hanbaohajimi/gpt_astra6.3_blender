def strip_objects(c,prefixes):
    for ob in list(c.objects):
        if ob.name.split()[0] in prefixes:
            mesh=ob.data
            bpy.data.objects.remove(ob,do_unlink=True)
            if isinstance(mesh,bpy.types.Mesh) and not mesh.users:bpy.data.meshes.remove(mesh)
def emission(name,color,power,breath=False):
    mat=bpy.data.materials.new(name)
    mat.use_nodes=True;mat.diffuse_color=(*color,1);mat.cycles.emission_sampling='NONE'
    n=mat.node_tree.nodes;l=mat.node_tree.links
    n.clear();o=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission')
    e.inputs[0].default_value=(*color,1);e.inputs[1].default_value=power
    if breath:
        for f in range(1,727,6):key(e.inputs[1],'default_value',f,power*(1+.148*sin(f*.112)+.068*sin(f*.29)+.036*cos(f*.02)))
    e.location=(-350,0);l.new(e.outputs[0],o.inputs[0])
    return mat
def bolt(p,d,r=.059,mat=zinc,deep=False):
    p=V(p);d=unit(d)
    cyl(p,d,r*1.53,.43*r,dark,12)
    cyl(p+.32*r*d,d,r*1.04,.59*r,mat,8 if deep else 12)
    cyl(p+.64*r*d,d,.55*r,.084*r,black,6)
    if deep:ring(p+d*.22*r,d,1.58*r,1.23*r,.29*r,iron,14)
def cropped(x,y,w,h,c):
    c=min(c,.49*min(w,h));a=w*.5;b=h*.5
    return [(x+u,y+v)for u,v in [(-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c)]]
def front(y):return lambda x,z,d:V((x,y-d,z))
def topface(z):return lambda x,y,d:V((x,y,z+d))
def lateral(x):return lambda y,z,d:V((x+d,y,z))
def aft(y):return lambda x,z,d:V((x,y+d,z))
def contour(fn,xy,d,rad,mat,n=3):
    pts=[fn(*mix(V(a),V(b),k/n),d) for a,b in zip(xy,xy[1:]) for k in range(n)]
    if pts:tube(pts+[fn(*xy[-1],d)],rad,mat,7)
def inset(fn,xy,m,base=.0,depth=.12,lip=.055,trim=None,div=1,underside=dark):
    # Closed folded shells with a gasket at the mating surface and a polished edge.
    pts=[mix(V(a),V(b),k/div) for a,b in zip(xy,xy[1:]+xy[:1]) for k in range(div)]
    c=sum(pts,V((0,0)))/len(pts)
    a=fn(*c,base);normal=fn(*c,base+.1)-a
    if (fn(*pts[0],base)-a).cross(fn(*pts[1],base)-a).dot(normal)<0:pts.reverse()
    r=[(1,base-.063,underside),(1,base+.17*depth,underside),(1-lip*.49,base+.24*depth,iron),(1-lip*.49,base+.69*depth,trim or m),(1-lip,base+depth,m)]
    if div>1:r+=[(.65*(1-lip),base+depth,m),(.32*(1-lip),base+depth,m)]
    v=[fn(*mix(c,p,scale),d)for scale,d,_ in r for p in pts]
    f=[];ma=[];sm=[];n=len(pts)
    for j in range(len(r)-1):
        for i in range(n):
            e=(i+1)%n;q=j*n
            f.append((q+i,q+e,q+e+n,q+i+n));ma.append(r[j][2]);sm.append(j>=4 and div>1)
    f.append(tuple(reversed(range(n))));ma.append(underside);sm.append(False)
    for i in range(n):
        f.append(((len(r)-1)*n+i,(len(r)-1)*n+(i+1)%n,len(v)));ma.append(m);sm.append(div>1)
    v.append(fn(*c,base+depth))
    B.add(v,f,ma,sm)
def tagplate(fn,x,y,w,h,d=0,m=slate,fast=True):
    inset(fn,cropped(x,y,w,h,.157*min(w,h)),m,d,.053,.08,tin,2)
    if fast:
        for i in sides():
            p=fn(x+i*w*.348,y,.058+d);bolt(p,p-fn(x+i*w*.348,y,d),min(.04,w*.05,h*.133))
def grate(fn,x,y,w,h,n,d=.01,bars=steel,tilt=0):
    inset(fn,cropped(x,y,w,h,.12*min(w,h)),iron,d,.08,.036,zinc,2)
    inset(fn,cropped(x,y,w*.901,h*.904,.112*min(w,h)),rubber,d+.077,.031,.05,gun,2)
    for i in range(n):
        zz=y+h*.76*((i+.5)/n-.5)
        contour(fn,[(x-.376*w,zz-tilt),(x+.376*w,zz+tilt)],d+.136,min(.065,.24*h/n),bars,5)
def link(a,b,r,jacket=iron,polish=silver):
    a,b=V(a),V(b);d=unit(b-a)
    rod(a,b,.694*r,polish,24)
    rod(a,mix(a,b,.626),r,jacket,24)
    for t,rr,ll,c in [(0,1.24,.83,steel),(.09,1.07,.33,brass),(.16,1.1,.56,gun),(.49,1.1,.32,iron),(.534,1.126,.23,zinc),(.59,1.084,.54,dark),(.636,.937,.19,brass),(.907,.887,.38,steel),(.949,.84,.26,bronze),(1,1.18,.6,iron)]:
        cyl(mix(a,b,t),d,r*rr,r*ll,c,20)
def umbilical(path,r=.09,col=rubber,bands=(.09,.17,.83,.91),n=18):
    p=bez(path,n);tube(p,r,col,10)
    for f in bands:
        i=max(1,min(n-1,round(f*n)));d=unit(p[i+1]-p[i-1])
        cyl(p[i],d,r*1.22,r*1.27,gun,12)
        cyl(p[i]+d*r*.32,d,r*1.26,r*.23,brass if i%2 else zinc,12)
def dial(p,d,r,n=8,cap=navy,inner=bronze,variant=0):
    p=V(p);d=unit(d);u,v,_=basis(d).col
    def at(t,j=0,h=0):
        q=2*pi*t
        return p+(cos(q)*u+sin(q)*v)*(j*r)+d*r*h
    def rr(a,b,t,w,mat):ring(at(0,0,t),d,r*a,r*b,r*w,mat,max(40,4*n))
    cyl(p,d,r,.148*r,black,48)
    for a,b,t,w,c in [(1,.963,.076,.064,iron),(.961,.906,.091,.057,zinc),(.898,.648,.069,.056,gun),(.712,.688,.108,.067,inner),(.654,.584,.108,.083,steel),(.562,.484,.104,.041,dark),(.517,.436,.129,.061,inner)]:
        rr(a,b,t,w,c)
    cyl(at(0,0,.118),d,.449*r,.113*r,cap,36)
    rr(.381,.347,.173,.032,iron);rr(.335,.281,.174,.035,steel)
    cyl(at(0,0,.18),d,.201*r,.041*r,gun,8)
    cyl(at(0,0,.203),d,.122*r,.016*r,black,6)
    for j in range(n):
        a=j*360/n
        ring(at(0,0,.116),d,r*.884,r*.741,r*.069,cap if j%3 else iron,5,a+1.6,a+360/n-1.6)
        bolt(at((j+.5)/n,.809,.154),d,r*.043,brass if j%3==0 else zinc)
        if variant==0:
            ang=a+180/n
            ring(at(0,0,.131),d,r*.646,r*.531,r*.089,iron,4,ang-5,ang+5)
        elif variant==1:
            bar(at(j/n,.417,.142),at((j+.187)/n,.629,.142),r*.046,inner)
        else:
            for k in (0,.2,.4):
                bar(at((j+k)/n,.48,.12),at((j+k)/n,.66,.122),r*.026,inner)
def curve_profile(rows,angular=False):
    def pos(x,z,d):
        row=interp(rows,float(np.interp(z,[k[0]for k in rows],range(len(rows)))))
        if angular:
            _,cx,cy,rx,ry,e=row
            return V((cx+(rx+d)*sgnpow(sin(x*D),e),cy-(ry+d)*sgnpow(cos(x*D),e),z))
        _,cx,y0,ex,y1,bow,*more=row
        t=(x-cx)/(ex-cx)
        return V((x,mix(y0,y1,t)-4*t*(1-t)*bow-d,z+t*(more[0] if more else 0)))
    return pos
def inspect_plane(objprefix,side,direction,limit=100):
    obj0=next(o for o in robot.all_objects if o.name.startswith(objprefix+' ') and (side is None or o.name.endswith(tag(side))))
    inv=tr.inverted()@obj0.matrix_world
    bvh=BVHTree.FromPolygons([inv@v.co for v in obj0.data.vertices],[tuple(p.vertices)for p in obj0.data.polygons])
    d=unit(direction)
    def at(u,v,h):
        base=V((0,u,v)) if abs(d.x)>.5 else V((u,0,v)) if abs(d.y)>.5 else V((u,v,0))
        point,no,idx,l=bvh.ray_cast(base+d*limit,-d,2*limit)
        if point is None:raise ValueError((objprefix,u,v,'outside'))
        return point+h*d
    return at
