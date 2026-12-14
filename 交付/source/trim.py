# Secondary structure follows the analytic surfaces used to loft the large panels.
# Use narrow lacquers and intermittent brackets so the main masses retain clean negative space.
scratchsteel=paint('Fe   /   Lock washers',(.148,.188,.209),.77,.257,.34)
pale=paint('W3   /   Weathered stencil',(.447,.535,.539),.37,.309,.18)
oxide=paint('N05   /   Inspection plates',(.043,.102,.174),.62,.281,.05)
def stitch(points,r=.016,mat=dark):
    tube(points,r,mat,7)
def fastener(o,n,r=.064):
    p=V(o);a=unit(n)
    cyl(p,a,1.28*r,.243*r,dark,12)
    cyl(p+a*.146*r,a,r,.353*r,scratchsteel,12)
    cyl(p+a*.376*r,a,r*.57,r*.111,dark,6)
def pathtrace(fn,coords,depth=.041,width=.017,mat=dark):
    arr=[]
    for a,b in zip(coords,coords[1:]):
        for k in range(6):
            x,y=mix(V(a),V(b),k/6)
            arr.append(fn(x,y,depth))
    arr.append(fn(*coords[-1],depth))
    stitch(arr,width,mat)
def trimHelm():
    with space(turn):
        with group('H11  /  Cheek seams & gasket',helm):
            with space(T((0,-1.78,55.73),rot(-4.8))):
                for side in sides():
                    with space(mirror(side)):
                        def mandible(u,v,d=0):
                            n=V((sin(u*82*D),-cos(u*82*D),0))
                            return jaw(u,v,0)+d*n
                        pathtrace(mandible,[(.332,.063),(.34,.639),(.449,.858),(.467,.977)],.017,.013,ink)
                        pathtrace(mandible,[(.096,.773),(.291,.826),(.359,.964)],.017,.013,steel)
                        for u,v in [(.389,.469),(.171,.88),(.69,.186),(.47,.209)]:
                            fastener(mandible(u,v,.023),(sin(u*82*D),-cos(u*82*D),-.12),.042)
                        for j in [16,25,35,47,57,69]:
                            p=visorpos(j,0,.201)
                            fastener(p,(sin(j*D),-cos(j*D),.06),.031)
                        # Set the lip of each recessed cheek grille in dull steel
                        for j in range(4):
                            stitch([mandible(.128+.15*k/7,.285+j*.094+.052*k/7,.052) for k in range(8)],.012,scratchsteel)
                        for i in range(4):
                            tube([(2.673,-.116+i*.22,-.661),(2.709,.042+i*.22,-.911),(2.372,-.098+i*.22,-1.357)],.04,rubber,7)
            for side in sides():
                with space(mirror(side)):
                    for k in range(5):
                        a=(16.239+18.08*k)*D
                        bar((4.066*sin(a),-.89-4.041*cos(a),53.21),(3.78*sin(a),-.85-3.789*cos(a),53.54),.057,steel)
                        fastener((3.904*sin(a),-.912-3.862*cos(a),53.471),(sin(a),-cos(a),.8),.071)
                    for k in range(3):
                        fastener((1.099-k*.065,-5.788,52.456-k*.188),-Y,.042)
                    fastener((.34,-5.782,51.934),-Y,.057)
        with group('H12  /  Brow servos & headlight seal',helm):
            with space(T((0,-1.78,55.73),rot(-4.8))):
                q=V((0,-2.914,1.49));ax=unit((-.081,-1,.372))
                for k in range(4):ring(q+ax*(.019+.064*k),ax,.277,.244,.028,scratchsteel,28)
                for side in sides():
                    with space(mirror(side)):
                        def browpoint(u,v,d):
                            return brow(u,v,0)+V((sin(u*83*D),-cos(u*83*D),.414))*d
                        pathtrace(browpoint,[(.044,.333),(.212,.366),(.46,.364),(.624,.55),(.769,.62)],.019,.011,ink)
                        pathtrace(browpoint,[(.307,.125),(.328,.531),(.348,.95)],.023,.014,navy)
                        for a in (17,22,27):fastener(browpoint(a/83,.797,.029),(sin(a*D),-cos(a*D),.31),.031)
                        for a in range(18,70,12):
                            t=a*D
                            fastener((2.239*sin(t),-2.324*cos(t),1.818),(sin(t),-cos(t),.5),.047)
def trimShoulder(side):
    with group('S08  /  Weather seal'+tag(side),helm):
        for j in (-1,1):
            with space(M.Diagonal((1,j,1,1))):
                # Dog-legged door lines under the rolled cap
                pathtrace(spa,[(5.424,.309),(5.82,.309),(6.063,.384),(6.064,.771),(5.779,.828),(5.407,.828)],.018,.021,dark)
                pathtrace(spa,[(5.497,.323),(5.813,.323),(6.019,.399),(6.014,.768)],.018,.011,scratchsteel)
                pathtrace(spa,[(.56,.243),(.98,.214),(1.683,.154),(1.813,.105),(2.415,.086)],.028,.016,ink)
                pathtrace(spa,[(.454,.855),(1.261,.894),(1.47,.943)],.018,.019,dark)
                for u in (.348,.81):
                    for t in [5.535,5.851]:
                        fastener(spa(t,u,.049),((u-.517)*.71,-1,.421),.052)
                for u in [.09,.131,.831,.879,.919]:
                    for t in [1.22,6.732]:fastener(spa(t,u,.047),((u-.537)*.94,-1,.293 if t>4 else -.319),.056)
                for t in [3.057,3.396,4.482,4.76,5.111]:
                    fastener(spa(t,.9,.046),(.449,-1,0),.053)
                for u in [.418,.448,.478,.508,.538,.568]:
                    solid(lambda x,y,k:spa(5.714+x*.181,u+y*.014,.037-.047*k),2,1,dark)
                for i in range(3):roofband(13.01+i*.366,13.134+i*.366,59,75,.093,.104,scratchsteel,3)
        label('HOIST   /   12T',O,1.031,.132,pale,font=2,fn=lambda a,b:spa(5.762+b,.704+(a*side)/5.942,.063))
        for j in range(12):
            x=13.65+j*.222
            tube([roof(x,t,.108) for t in (-27,-30,-34)],.023,steel,7)
        for j in range(4):cyl((11.729+j*.509,-3.955,53.728),Y,.044,.117,steel,8)
def trimTorso(side):
    with group('T15  /  Pressure hatches'+tag(side),torso):
        for a in [(-.319,46.71),(.358,46.71)]:
            x,z=a
            pathtrace(shellpos,[(7.47+x,z+.09),(7.47+x,z-.136)],.063,.022,scratchsteel)
        pathtrace(shellpos,[(6.161,49.882),(6.282,49.628),(7.548,49.686),(7.72,49.891)],.031,.013,ink)
        for j in range(6):
            x=6.331+j*.206
            p=shellpos(x,49.818,.046)
            fastener(p,(.251,-1,.26),.044)
        for j in [0,1]:
            for i in range(5):
                x=6.772+i*.166
                z=45.54+j*.152
                pathtrace(shellpos,[(x,z),(x+.083,z+.078)],.058,.021,ink if j else scratchsteel)
        # Small sight marks near the annulus, limited to maintenance areas
        for k in [-7,-3,2,6,9]:
            a=k*3.3*D
            fastener(shellpos(4.741*cos(a),47+4.741*sin(a),.067),(.12,-1,.08),.056)
        label('FLOW',O,.584,.123,pale,font=2,fn=lambda x,z:shellpos(5.664+side*x,46.223+z,.074))
    with group('T14  /  Lamellar catches'+tag(side),torso):
        for j in range(3):
            z=35.6+2.43*j
            def ribline(u,v,off):
                def row(r):
                    p,x0,y0,x1,y1,bow,dz=r
                    return V((mix(x0,x1,u),mix(y0,y1,u)-4*u*(1-u)*bow-off,z+p+dz*u))
                return mix(row((.49,.98,-4.54-.23*j,3.89+.48*j,-3.4,.34,.77)),row((2.13,.99,-4.86-.23*j,4.21+.6*j,-3.27,.39,.48)),v)
            pathtrace(ribline,[(.063,.12),(.513,.147),(.655,.284),(.89,.327)],.034,.018,ink)
            pathtrace(ribline,[(.666,.307),(.872,.357)],.038,.01,scratchsteel)
            for u in [.058,.916]:
                for v in [.248,.789]:
                    fastener(ribline(u,v,.048),(u*.65,-1,.17),.057)
            for k in range(5):
                a=(54+15*k)*D
                fastener(((5.83+.51*j)*sgnpow(sin(a),.72),-(4.64+.146*j)*sgnpow(cos(a),.72),z+1.674),(sin(a),-cos(a),.1),.079)
def trimBack(side):
    with group('B13  /  Spine clamps and wing ribs'+tag(side),back):
        # Rivets on both sides of the aft flange, and ribbed lower spars
        for i in range(21):
            u=2.92+i*.291
            p=foil(u,1.012,-.18)
            fastener(p,(0,1,.074),.047)
        for a in [3.182,4.14,5.12,6.155,7.247,8.28]:
            for j in [.219,.733,.862]:fastener(foil(a,j,-.467),(.035,0,-1),.068)
            stitch([foil(a,t,-.473) for t in [.18,.33,.727,.886]],.052,steel)
            stitch([foil(a+.063,t,-.48) for t in [.17,.34,.727,.925]],.017,scratchsteel)
        for u in [.13,.756,.934]:
            stitch([nape(u,t,.168) for t in np.arange(2.886,4.707,.05)],.018,ink)
        for k in [.215,.51,.832]:
            for t in [3.803,4.12,4.277]:fastener(nape(k,t,.188),(k*.74,1,0),.059)
        for k in range(4):
            stitch([nape(t,4.45+k*.058,.203) for t in np.arange(.316,.687,.037)],.03,steel)
        for n in [3.292,3.372,3.45]:
            solid(lambda u,v,k:nape(.215+u*.225,n+.051*v,.195-.072*k),7,2,ink)
        # Paired collars and access lugs behind the shoulder opening
        for j in range(2):
            p=V((7.12+.524*j,4.38,49.471))
            q=V((10.11+.53*j,2.23,52.662))
            rod(p,q,.237,rubber,12)
            for i in range(7):
                cyl(mix(p,q,.159+.107*i),q-p,.278,.104,scratchsteel if i in (0,5) else steel,12)
        for x in [1.509,1.816,2.138]:
            curved([(x,5.64,39.817),(x+.48,6.11,38.26),(x-.24,4.386,36.517),(x+.055,4.239,34.517)],.119,rubber,9)
trimHelm()
with space(turn):
    for side in sides():
        with space(mirror(side)):
            trimShoulder(side);trimTorso(side);trimBack(side)


# Fit service lines to the lofted greaves. Points are intersected with the actual
# local mesh, including the straight facets at the knee and changes in ankle pitch.
from mathutils.bvhtree import BVHTree
def surfaceMap(keycode,side,fromBack=False):
    ob=next(x for x in robot.all_objects if x.type=='MESH' and x.name.startswith(keycode+' ') and x.name.endswith(tag(side)))
    me=ob.data
    inv=tr.inverted()
    b=BVHTree.FromPolygons([inv@v.co for v in me.vertices],[tuple(f.vertices) for f in me.polygons])
    def at(x,z,d=.017):
        start=V((x,9 if fromBack else -9,z));vec=-Y if fromBack else Y
        pt,n,fi,dist=b.ray_cast(start,vec,17)
        if pt is None:raise ValueError((keycode,side,x,z))
        return pt-vec*d
    return at
def fitLeg(side):
    with space(along(ankle,knee,rot(10)@X)):
        front=surfaceMap('L08',side)
        with group('L13  /  Storm plates & access catches'+tag(side),lower):
            for sign in sides():
                def edge(a,b,material=ink,r=.022):
                    pts=[front(sign*mix(a[0],b[0],j/9),mix(a[1],b[1],j/9),.019) for j in range(10)]
                    stitch(pts,r,material)
                edge((1.913,12.058),(1.916,13.154))
                edge((1.916,13.154),(2.332,13.644))
                edge((2.332,13.644),(2.332,14.693))
                edge((2.332,15.222),(2.059,17.214))
                edge((.218,17.447),(1.611,17.443))
                edge((1.611,17.443),(2.058,17.219))
                edge((2.162,12.081),(2.184,12.828),scratchsteel,.016)
                for x,z in [(1.699,12.37),(1.711,12.664),(2.549,14.337),(2.458,15.41),(2.17,16.917),(1.514,17.175),(.571,17.192)]:
                    p=front(sign*x,z,.038)
                    fastener(p,(.161*sign,-1,.122),.075)
                edge((.981,6.973),(1.14,9.728),ink,.027)
                for j in (0,1):fastener(front(sign*.899,7.351+1.985*j,.043),(.265*sign,-1,0),.072)
            # Shielded gauge, recessed head and dust cap
            pathtrace(front,[(-1.661,15.311),(-1.587,16.198),(-1.415,16.452),(-.312,16.468),(-.117,16.193),(-.092,15.306)],.019,.023,ink)
            pathtrace(front,[(-1.328,15.544),(-.451,15.544)],.024,.021,steel)
            label('07',O,.58,.344,pale,font=2,fn=lambda a,b:front(-.902+a*side,15.976+b,.046))
            for j in range(4):
                x=.612+.178*j
                pathtrace(front,[(x,15.932),(x+.108,16.213)],.03,.036,steel if j!=3 else pale)
        with group('L13  /  Rear access locks'+tag(side),lower):
            for j in (-1,1):
                p=V((1.557*j,2.654,6.267))
                for k in range(3):
                    ring(p+Z*k*1.177,Z,.547,.389,.121,scratchsteel,16)
    with space(T(knee,rot(10))):
        kneecap=surfaceMap('L06',side)
        with group('L13  /  Patella mounting plate'+tag(side),lower):
            pathtrace(kneecap,[(-1.332,-1.691),(-1.437,-.921),(-1.319,-.336),(-.88,-.05),(.89,-.049),(1.324,-.335),(1.471,-.913),(1.336,-1.697)],.025,.025,ink)
            for j in sides():
                for z in [-1.516,-.527]:fastener(kneecap(1.159*j,z,.043),(.17*j,-1,0),.081)
            for k in range(3):pathtrace(kneecap,[(-.474+.079*k,-.716-.157*k),(.474-.079*k,-.716-.157*k)],.036,.027,steel)
    with space(along(knee,hip,rot(9)@X)):
        surface=surfaceMap('L03',side)
        rear=surfaceMap('L02',side,True)
        with group('L14  /  Inspection track'+tag(side),lower):
            for j in sides():
                pathtrace(surface,[(j*2.23,4.17),(j*2.405,5.21),(j*2.413,6.086)],.021,.022,ink)
                pathtrace(surface,[(j*2.567,7.138),(j*2.642,10.341),(j*2.43,11.612),(j*2.44,13.247)],.021,.023,ink)
                for k in range(4):
                    fastener(surface(j*2.241,7.172+k*1.731,.036),(.41*j,-1,0),.062)
                pathtrace(rear,[(j*1.361,4.36),(j*1.684,5.495),(j*1.816,8.34),(j*1.715,10.414),(j*1.408,12.76)],.026,.036,ink)
                for z in [5.726,6.086,10.831,11.273]:
                    fastener(rear(j*1.349,z,.042),(.36*j,1,0),.091)
            for k in range(5):
                p=surface(.717,8.541+k*.704,.054)
                bar(p,p+V((.163*side,0,0)),.023,pale)
def fitArm(side):
    elbow=V((15.416,.418,37.39)) if side<0 else V((17.718,.398,38.49))
    wrist=V((16.418,-4.427,25.72)) if side<0 else V((21.91,-5.473,27.628))
    with space(turn@mirror(side)@along(wrist,elbow,rot(9 if side>0 else -11)@X)):
        sleeve=surfaceMap('A07',side)
        with group('A14  /  Inspection well'+tag(side),arms):
            pathtrace(sleeve,[(-.962,2.384),(-.921,4.278),(-.743,4.535),(-.73,6.377),(-.964,7.243),(-1.016,8.597)],.022,.024,ink)
            pathtrace(sleeve,[(.788,2.345),(.842,3.448),(.574,3.679),(.579,6.269),(.844,6.513),(1.113,8.682)],.021,.024,ink)
            for z in (2.583,4.461,6.377,8.107):
                for j in sides():fastener(sleeve(j*.493,z,.044),(.145*j,-1,.05),.063)
            for k in range(4):pathtrace(sleeve,[(-.362,3.31+k*.155),(.381,3.413+k*.155)],.032,.032,steel)
for sm in sides():
    with space(mirror(sm)):fitLeg(sm)
    fitArm(sm)
