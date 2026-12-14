from contextlib import contextmanager
from functools import lru_cache
X=V((1,0,0));Y=V((0,1,0));Z=V((0,0,1));O=V((0,0,0));D=pi/180
def mix(a,b,t):return a+(b-a)*t
def unit(v):return V(v).normalized()
def rot(a,axis='Z'):return M.Rotation(a*D,3,axis)
def basis(z,ref=None):
    z=unit(z)
    if ref is None:ref=X if abs(z.x)<.85 else Y
    x=unit(V(ref)-z.dot(V(ref))*z)
    return M((x,z.cross(x),z)).transposed()
def T(p=O,r=None):
    if r is None:return M.Translation(V(p))
    return M.Translation(V(p)) @ r.to_4x4()
def frame(o,x,y,z):return T(o,M((x,y,z)).transposed())
tr=M.Identity(4)
@contextmanager
def space(t):
    global tr
    before=tr
    tr=tr@t
    try:yield
    finally:tr=before
def mirror(side):return M.Diagonal((side,1,1,1))
def globalp(p):return tr@V(p)
def globald(d):return tr.to_3x3()@V(d)
def obj(name,data,c,parent=None):
    o=bpy.data.objects.new(name,data);c.objects.link(o)
    if parent:o.parent=parent
    return o
def empty(name,c,p=O,parent=None):
    o=obj(name,None,c,parent)
    o.location=p;o.empty_display_type='PLAIN_AXES';o.empty_display_size=.5
    return o
def key(o,k,f,v):
    setattr(o,k,v);o.keyframe_insert(data_path=k,frame=f)
def linear(o,interp='LINEAR'):
    if not o.animation_data:return
    act=o.animation_data.action
    for layer in act.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for fc in bag.fcurves:
                    for k in fc.keyframe_points:k.interpolation=interp
def pointat(o,tgt,axis='-Z',up='Y'):o.rotation_euler=(V(tgt)-o.location).to_track_quat(axis,up).to_euler()
def traits(o):
    for a in ['visible_shadow','visible_diffuse','visible_glossy','visible_transmission','visible_volume_scatter']:setattr(o,a,False)
    return o
def bevel(o,w,n=3,edge=None):
    b=o.modifiers.new('Cold formed   /   radii','BEVEL')
    b.width=w;b.segments=n;b.angle_limit=.52;b.use_clamp_overlap=False;b.harden_normals=True;b.loop_slide=True
    if edge:
        o.data.materials.append(edge);b.material=len(o.data.materials)-1
    a=o.modifiers.new('Machined normals','WEIGHTED_NORMAL')
    a.keep_sharp=True;a.weight=45
    return b
class Batch:
    def __init__(self,name,c,b=0,n=3,edge=None,parent=None,shadow=True):
        self.v=[];self.f=[];self.i=[];self.s=[];self.m={}
        self.name=name;self.c=c;self.b=b;self.n=n;self.edge=edge;self.parent=parent;self.shadow=shadow
    def add(self,v,f,m,smooth=False,flip=False):
        a=len(self.v)
        self.v.extend([tuple(tr @ V(q)) for q in v])
        if (tr.to_3x3().determinant()<0)^flip:self.f.extend([tuple(a+i for i in reversed(face)) for face in f])
        else:self.f.extend([tuple(a+i for i in face) for face in f])
        if not isinstance(m,list):self.i.extend([self.m.setdefault(m,len(self.m))]*len(f))
        else:self.i.extend([self.m.setdefault(k,len(self.m)) for k in m])
        if isinstance(smooth,list):self.s.extend(smooth)
        else:self.s.extend([smooth]*len(f))
    def close(self):
        if not self.f:return None
        mesh=bpy.data.meshes.new(self.name)
        mesh.from_pydata(self.v,[],self.f,shade_flat=False)
        for mat in self.m:mesh.materials.append(mat)
        mesh.polygons.foreach_set('material_index',np.asarray(self.i,dtype=np.int32))
        mesh.polygons.foreach_set('use_smooth',np.asarray(self.s,dtype=bool))
        mesh.update()
        o=obj(self.name,mesh,self.c,self.parent)
        if self.b:bevel(o,self.b,self.n,self.edge)
        if not self.shadow:o.visible_shadow=False
        return o
B=None
@contextmanager
def group(*a,**kw):
    global B
    old=B
    batch=B=Batch(*a,**kw)
    try:yield batch
    finally:
        B=old
        batch.o=batch.close()
def box(p,size,m,r=None):
    a,b,c=[i*.5 for i in size];p=V(p)
    v=[(-a,-b,-c),(a,-b,-c),(a,b,-c),(-a,b,-c),(-a,-b,c),(a,-b,c),(a,b,c),(-a,b,c)]
    v=[p+(r@V(k) if r else V(k)) for k in v]
    B.add(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
def bar(a,b,w,m,h=None,ref=None):
    a,b=V(a),V(b)
    box((a+b)*.5,(w,h or w,(b-a).length),m,basis(b-a,ref))
@lru_cache(None)
def circle(n):
    return [(cos(i*tau/n),sin(i*tau/n)) for i in range(n)]
@lru_cache(None)
def strip(n):
    return [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
def cyl(p,axis,r,l,m,n=24,r2=None):
    p=V(p);a=basis(axis);u,v,j=a.col
    d=j*(l*.5)
    rings=[u*x+v*y for x,y in circle(n)]
    v=[p-d+k*r for k in rings]+[p+d+k*(r if r2 is None else r2) for k in rings]
    B.add(v,strip(n)+[tuple(reversed(range(n))),tuple(range(n,n*2))],m,[n>=10]*n+[False]*2)
def rod(a,b,r,m,n=16,r2=None):
    a=V(a);b=V(b)
    cyl((a+b)*.5,b-a,r,(a-b).length,m,n,r2)
def ball(p,r,m,n=20,k=10,rs=None):
    p=V(p);x,y,z=(r,r,r) if isinstance(r,(float,int)) else r
    rr=rs or M.Identity(3)
    v=[p+rr@V((x*cos(t)*a,y*cos(t)*b,z*sin(t))) for t in [pi*(j/k-.5) for j in range(1,k)] for a,b in circle(n)]+[p-rr.col[2]*z,p+rr.col[2]*z]
    f=[tuple(a+j*n for a in face) for j in range(k-2) for face in strip(n)]
    f+=[((i+1)%n,i,len(v)-2) for i in range(n)]+[(i+(k-2)*n,(i+1)%n+(k-2)*n,len(v)-1) for i in range(n)]
    B.add(v,f,m,True)
def tube(path,r,m,n=8):
    path=[V(p) for p in path];v=[];a=None
    for i,p in enumerate(path):
        e=path[min(i+1,len(path)-1)]-path[max(i-1,0)]
        a,b,_=basis(e,a).col;rad=r[i] if isinstance(r,list) else r
        v.extend([p+rad*(x*a+y*b) for x,y in circle(n)])
    f=[tuple(a+j*n for a in face) for j in range(len(path)-1) for face in strip(n)]
    f+=[tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))]
    B.add(v,f,m,True)
def bez(p,k=10):
    pts=[V(x) for x in p]
    def evalp(t):
        q=pts
        while len(q)>1:q=[mix(a,b,t) for a,b in zip(q,q[1:])]
        return q[0]
    return [evalp(i/k) for i in range(k+1)]
def curved(path,r,m,n=10,k=12):tube(bez(path,k),r,m,n)
def ring(p,axis,outer,inner,l,m,n=48,a=0,b=360,ref=None):
    # angles around local axis, start on reference vector
    p=V(p);x,y,z=basis(axis,ref).col
    loop=(b-a>=359.999)
    count=n if loop else n+1
    v=[];f=[];sm=[]
    for i in range(count):
        ang=D*mix(a,b,i/n)
        d=x*cos(ang)+y*sin(ang)
        for w,h in [(inner,-l/2),(outer,-l/2),(outer,l/2),(inner,l/2)]:v.append(p+d*w+z*h)
    for i in range(n):
        j=(i+1)%count
        for h in range(4):
            g=(h+1)%4
            f.append((4*i+h,4*j+h,4*j+g,4*i+g));sm.append(h%2==1)
    if not loop:f.extend([(0,1,2,3),(n*4+3,n*4+2,n*4+1,n*4)]);sm.extend([False]*2)
    B.add(v,f,m,sm)
def torus(p,axis,r,minor,m,n=40,k=8,a=0,b=360):
    x,y,_=basis(axis).col
    tube([V(p)+r*(x*cos(t)+y*sin(t)) for t in [D*mix(a,b,j/n) for j in range(n+1)]],minor,m,k)
def prism(pts,d,m):
    v=[V(p) for p in pts];n=len(v);d=V(d)
    flip=sum((v[i].cross(v[(i+1)%n]) for i in range(n)),O.copy()).dot(d)<0
    B.add(v+[p+d for p in v],strip(n)+[tuple(reversed(range(n))),tuple(range(n,n*2))],m,False,flip)
def plate(pts,y,th,m):prism([(x,y,z) for x,z in pts],Y*th,m)
def sideplate(pts,x,th,m):prism([(x,y,z) for y,z in pts],X*th,m)
def hplate(pts,z,th,m):prism([(x,y,z) for x,y in pts],Z*th,m)
def solid(fn,nu,nv,m,smooth=True,skin=False):
    v=[V(fn(i/nu,j/nv,k)) for k in ([0] if skin else [0,1]) for j in range(nv+1) for i in range(nu+1)]
    w=nu+1;l=w*(nv+1);f=[];sm=[]
    for j in range(nv):
        for i in range(nu):
            a=j*w+i;f.append((a,a+1,a+w+1,a+w));sm.append(smooth)
    if skin:
        B.add(v,f,m,sm)
        return
    flip=(v[1]-v[0]).cross(v[w]-v[0]).dot(v[0]-v[l])<0
    f.extend([tuple(i+l for i in reversed(k)) for k in f]);sm+=sm
    bd=list(range(nu))+[j*w+nu for j in range(nv)]+list(range(nv*w+nu,nv*w,-1))+[j*w for j in reversed(range(1,nv+1))]
    for a,b in zip(bd,bd[1:]+bd[:1]):f.append((a,a+l,b+l,b));sm.append(False)
    B.add(v,f,m,sm,flip)
def interp(rows,t):
    t=max(0,min(len(rows)-1,t));i=min(len(rows)-2,int(t))
    v=t-i
    return tuple(mix(a,b,v) for a,b in zip(rows[i],rows[i+1]))
def sgnpow(x,e):return copysign(abs(x)**e,x)
def shell(rows,m,n=28,ex=1,smooth=True,axis=None):
    # z, x, y, radius x, radius y, [exponent]
    v=[]
    for z,x,y,a,b,*rest in rows:
        e=rest[0] if rest else ex
        v.extend([(x+a*sgnpow(c,e),y+b*sgnpow(s,e),z) for c,s in circle(n)])
    f=[tuple(a+j*n for a in face) for j in range(len(rows)-1) for face in strip(n)]
    f+=[tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))]
    B.add(v,f,m,[smooth]*(len(f)-2)+[False]*2,rows[0][0]>rows[-1][0])
def wrap(rows,m,th=.23,n=18,ex=1,off=0,smooth=True,skin=False):
    # vertical panel between angle limits in degrees
    def fn(u,v,k):
        z,x,y,a,b,t0,t1,*more=interp(rows,v*(len(rows)-1))
        e=more[0] if more else ex
        t=D*mix(t0,t1,u);h=off-k*th
        return (x+(a+h)*sgnpow(sin(t),e),y-(b+h)*sgnpow(cos(t),e),z)
    solid(fn,n,len(rows)-1,m,smooth,skin)
def skinpanel(rows,m,depth=.3,n=12,off=0,skin=False):
    # z, start x and y, end x and y, outward bow (+ toward camera), optional dz end
    def fn(u,v,k):
        z,x0,y0,x1,y1,bow,*more=interp(rows,v*(len(rows)-1))
        return (mix(x0,x1,u),mix(y0,y1,u)-4*u*(1-u)*bow+depth*k-off,z+(more[0]*u if more else 0))
    solid(fn,n,len(rows)-1,m,True,skin)
def screw(p,normal,r=.09):
    p=V(p);d=unit(normal)
    cyl(p+d*r*.12,d,r*1.35,r*.36,dark,12)
    cyl(p+d*r*.30,d,r,r*.5,steel,6)
    cyl(p+d*r*.59,d,r*.47,r*.12,dark,6)
def piston(a,b,r=.3,body=None):
    a,b=V(a),V(b);d=unit(b-a)
    rod(a,b,r*.64,silver,16)
    rod(a,mix(a,b,.58),r,body or steel)
    for t,rad in [(0,1.3),(.1,1.08),(.48,1.12),(.58,1.04),(.94,.86),(1,1.1)]:
        cyl(mix(a,b,t),d,rad*r,r*.42,dark if t in (.1,.58,.94) else steel,16)
    cyl(mix(a,b,.54),d,r*1.02,r*.22,brass,16)
def disk(p,d,r,cap=None,bolts=8,inner=None):
    # flange detail, base at p growing outward
    d=unit(d);p=V(p);u,v,_=basis(d).col
    for h,a,l,mat in [(0,1,.22,dark),(.11,.92,.12,steel),(.19,.8,.07,dark),(.232,.7,.06,inner or silver),(.271,.59,.08,cap or navy),(.317,.34,.035,steel),(.34,.23,.04,dark)]:
        cyl(p+d*(r*h),d,r*a,r*l,mat,32)
    torus(p+d*.215*r,d,r*.79,r*.028,inner or steel,32,6)
    if bolts:
        for x,y in circle(bolts):
            cyl(p+d*r*.19+(u*x+v*y)*r*.855,d,r*.051,r*.065,silver,6)
def mark(path,r,m):
    for a,b in zip(path,path[1:]):bar(a,b,r,m)
@lru_cache(None)
def glyph(word,font):
    data=bpy.data.curves.new('TYPE','FONT');data.body=word
    data.align_x='CENTER';data.align_y='CENTER';data.resolution_u=4
    data.font=typefaces[font];data.fill_mode='FRONT'
    ob=obj('press',data,s.collection)
    dg=bpy.context.evaluated_depsgraph_get()
    me=ob.evaluated_get(dg).to_mesh()
    v=[tuple(p.co) for p in me.vertices]
    f=[tuple(p.vertices) for p in me.polygons]
    ob.evaluated_get(dg).to_mesh_clear()
    bpy.data.objects.remove(ob,do_unlink=True);bpy.data.curves.remove(data)
    x0=min(j[0] for j in v);x1=max(j[0] for j in v);z0=min(j[1] for j in v);z1=max(j[1] for j in v)
    return [((x-x0)/(x1-x0)-.5,(y-z0)/(z1-z0)-.5) for x,y,_ in v],f
# Font outlines are converted to geometry while building, leaving no font links in the saved file.
font_dir=Path(os.environ.get('WINDIR',os.environ.get('SystemRoot','')))/'Fonts'
def installed_font(preferred):
    names=[preferred,'arialbd','arial','calibri']
    for key_name in names:
        location=font_dir/(key_name+'.ttf')
        if location.is_file():return bpy.data.fonts.load(str(location),check_existing=False)
    raise FileNotFoundError('No lettering font was found in '+str(font_dir))
typefaces=[installed_font(font) for font in ['DINNextLTPro-Bold','impact','consolab']]
def label(word,p,w,h,m=None,axis=X,up=Z,font=0,fn=None):
    v,f=glyph(word,font)
    if fn:
        v=list(v);f=list(f);finished=[]
        while f:
            tri=f.pop()
            if len(tri)!=3:finished.append(tri);continue
            def length(i):
                a,b=v[tri[i]],v[tri[(i+1)%3]]
                return ((a[0]-b[0])*w)**2+((a[1]-b[1])*h)**2
            j=max(range(3),key=length)
            if length(j)<.051:finished.append(tri);continue
            a,b,c=tri[j],tri[(j+1)%3],tri[(j+2)%3]
            d=len(v);v.append(((v[a][0]+v[b][0])/2,(v[a][1]+v[b][1])/2))
            f.extend([(a,d,c),(d,b,c)])
        f=finished
    pts=[fn(x*w,y*h) if fn else V(p)+V(axis)*x*w+V(up)*y*h for x,y in v]
    B.add(pts,f,m or white)
def removeFonts():
    for font in typefaces:bpy.data.fonts.remove(font,do_unlink=True)
def lamp(name,p,energy,color,size=1,kind='POINT',target=None,spot=45,parent=None,shadow=True,c=None):
    data=bpy.data.lights.new(name,kind)
    o=obj(name,data,c or lights,parent);o.location=p
    data.energy=energy;data.color=color;data.use_shadow=shadow
    if kind=='AREA':
        if isinstance(size,tuple):data.shape='RECTANGLE';data.size,data.size_y=size
        else:data.shape='DISK';data.size=size
    elif kind=='SUN':data.angle=D*size
    else:data.shadow_soft_size=size
    if kind=='SPOT':data.spot_size=spot*D;data.spot_blend=.62
    if target is not None:pointat(o,target)
    return o
