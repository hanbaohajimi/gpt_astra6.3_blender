def scallop():
    # anchor flanked by a twin wave
    d=-.006*Y
    ring((0,0,.472),-Y,.206,.116,.046,white,24)
    bar((0,0,.356),(0,0,-.57),.108,white,.04)
    box((0,0,.183),(.721,.042,.104),white)
    for k in (-1,1):
        with space(mirror(k)):
            tube(bez([(0,0,-.57),(.34,0,-.51),(.51,0,-.39),(.654,0,-.16)]),.066,white,6)
            plate([(.47,-.224),(.71,-.046),(.769,-.368)],-.035,.053,white)
            tube(bez([(.097,0,-.122),(.31,0,.057),(.33,0,-.23),(.595,0,-.042),(.89,0,.198)]),.039,white,6)
            tube(bez([(.116,0,-.282),(.31,0,-.13),(.4,0,-.36),(.49,0,-.245)]),.026,white,6)
faceplate=[(46.1,13.96,-3.43,16.86,-2.98,.412,-.18),(46.65,13.13,-3.59,17.16,-3.17,.51,-.08),(48.31,11.36,-3.49,17.35,-3.45,.834,-.39),(49.55,10.19,-3.16,17.09,-3.66,1.014,-.54),(50.56,9.92,-3.18,16.57,-3.84,.984,-.64),(51.63,10.02,-3.06,16.16,-3.72,.773,-.62),(52.55,10.61,-2.57,15.94,-3.33,.512,-.7),(53.23,10.84,-1.88,15.48,-2.91,.432,-.52)]
def spa(t,u,h=0):
    z,x0,y0,x1,y1,bow,dz=interp(faceplate,t)
    return V((mix(x0,x1,u),mix(y0,y1,u)-4*u*(1-u)*bow-h,z+dz*u))

pecrows=[(44.28,2.4,-5,7.05,-2.25,.58,.45),(45.2,2.14,-5.9,9.1,-2.78,1.16,.35),(46.64,1.53,-6.36,10.03,-2.98,1.14,.25),(48.3,1.24,-6.26,9.96,-3.08,1.16,.4),(49.92,1.07,-5.78,9.27,-3.04,.96,.08),(51.26,.74,-4.79,7.81,-2.58,.68,-.16),(52.15,.65,-4.04,5.55,-2.55,.44,-.12)]
def shellpos(x,z,offset=.03):
    t=2.3
    for iterations in range(3):
        row=interp(pecrows,t)
        u=(x-row[1])/(row[3]-row[1])
        zz=z-u*row[6]
        t=float(np.interp(zz,[i[0] for i in pecrows],range(len(pecrows))))
    rz,x0,y0,x1,y1,bow,dz=interp(pecrows,t)
    u=(x-x0)/(x1-x0)
    return V((x,mix(y0,y1,u)-4*u*(1-u)*bow-offset,z))
# Original split stencils. Segments subdivide over the curved shell in the same space as paint.
def type34(fn,width,height,m=white):
    def point(x,y):
        return fn((x-.686)*width/1.372,(y-.5)*height)
    def quad(a,b,c,d,n=3,k=4):
        def patch(u,v,_):
            return point(*mix(mix(V(a),V(b),u),mix(V(d),V(c),u),v))
        solid(patch,n,k,m,False,True)
    def rect(x,y,X1,Y1):quad((x,y),(X1,y),(X1,Y1),(x,Y1))
    for y,angs in [(.733,[(-66,81),(98,172)]),(.27,[(190,262),(280,425)])]:
        for a,b in angs:
            def arc(u,v,_,a=a,b=b):
                t=mix(a,b,v)*D
                return point(.301+mix(.123,.298,u)*cos(t),y+mix(.109,.269,u)*sin(t))
            solid(arc,2,ceil((b-a)/6),m,True,True)
    rect(.257,.423,.473,.583)
    rect(1.074,0,1.257,1.0);rect(.654,.206,1.028,.361)
    rect(1.242,.206,1.371,.361)
    quad((.654,.355),(.839,.355),(1.026,.805),(1.025,1.),3,10)
    quad((.654,.355),(1.025,1),(.943,1),(.654,.411))
def strip_text(key,test):
    for ob in list(robot.all_objects):
        if not ob.name.startswith(key+' '):continue
        bm=bmesh.new();bm.from_mesh(ob.data)
        mats=ob.data.materials
        faces=[f for f in bm.faces if len(f.verts)==3 and mats[f.material_index] in (white,pale) and test(f.calc_center_median())]
        if faces:
            say('Stencil',ob.name,len(faces))
            bmesh.ops.delete(bm,geom=faces,context='FACES')
            bm.to_mesh(ob.data);ob.data.update()
        bm.free()
strip_objects(helm,{'S06'})
strip_text('F02',lambda p:True)
strip_text('T05',lambda p:47.34<p.z<47.801 and abs(p.x)>5.73)
strip_text('P03',lambda p:p.z>30.84)
strip_text('L13',lambda p:True)
with group('P03b  /  Stern register',lower):
    type34(lambda x,z:V((-x,4.918,31.521+z)),1.132,.672,pale)
with space(turn@T((21.91+2.293,-5.473-.72,27.628-.293),rot(-23,'Y')@rot(-12,'X')@rot(-19))):
    with group('F02a  /  Hull register',prop):
        type34(lambda x,z:V((x,-1.256,1.441+z)),1.427,1.22)
for j in sides():
    with space(mirror(j)@along(ankle,knee,rot(10)@X)):
        plane=inspect_plane('L08',j,-Y)
        with group('L13b  /  Hull number'+tag(j),lower):
            type34(lambda x,z:plane(-.902+j*x,15.976+z,.055),.594,.348,pale)
    with space(turn@mirror(j)):
        with group('T05b  /  Service register'+tag(j),torso):
            type34(lambda x,z:shellpos(7.34+x*j,47.625+z+.086*x*j,.074),.346,.204,pale)
            for i in range(6):
                x=7.34+(.282+.056*i)*j
                contour(shellpos,[(x,47.568+.086*(x-7.34)),(x,47.686+.086*(x-7.34))],.068,.012+i%2*.007,pale)
        with group('S06  /  Split stencil | BD 34'+tag(j),helm):
            type34(lambda a,b:spa(3.73+b,.657+(j*a+.174*b)/6.74,.065),3.31,2.126)
            with space(T(spa(4.12,.334,.116),rot(-11)@rot(-6,'Y'))@M.Diagonal((.521,1,.536,1))):scallop()
            for v in [2.54,5.384]:
                contour(spa,[(v,.327),(v,.949)],.025,.031,dark,20)
            contour(spa,[(2.18,.655),(4.8,.655),(5.34,.642)],.063,.072,slate,14)
            contour(spa,[(2.19,.654),(4.81,.654),(5.34,.642)],.129,.021,tin,14)
            for u in [.328,.621,.89]:
                for t in (2.74,5.19):bolt(spa(t,u,.065),-Y,.045,iron)
robot.name='01   BREAKER DELTA    //    34'
for tex in bpy.data.images:
    if tex.name.startswith('07 '):tex.name='34'+tex.name[2:]
