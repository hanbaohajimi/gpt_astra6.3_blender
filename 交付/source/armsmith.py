# Rigid bracers, radial elbow journals and articulated hands. All coordinates in metres.
# The same geometry is used for the film and the shared topology scene.
def arm_workshop():
    # Keep the original structural arm bones and wrist. Refit the outer shell and fingers.
    replace={'A07','A08','A12','A13'}
    wire_scene=next(c for c in bpy.data.scenes if c.name.startswith('WIRE'))
    obsolete={o.data for o in arms.objects if o.name.split()[0] in replace}
    for ob in list(wire_scene.objects):
        if ob.type=='MESH' and ob.data in obsolete:
            bpy.data.objects.remove(ob,do_unlink=True)
    strip_objects(arms,replace)

    def collar(p,n,r,mat=steel):
        p=V(p)
        cyl(p,n,r,.135*r,iron,24)
        ring(p+n*(r*.085),n,r*.976,r*.698,r*.113,mat,24)
        ring(p+n*(r*.087),n,r*.665,r*.52,r*.094,bronze,20)
        cyl(p+n*(r*.095),n,r*.485,r*.171,gun,10)
        cyl(p+n*(r*.181),n,r*.237,.031*r,dark,6)

    def upper_arm(st):
        # An overhanging side shield above a visible pair of draw rods.
        upper=curve_profile([(4.54,0,.01,2.94,2.89,.72),
                            (5.42,0,.03,3.31,3.20,.67),
                            (6.67,0,.036,3.58,3.392,.65),
                            (7.79,0,.01,3.336,3.21,.65),
                            (8.81,0,0,3.04,3.132,.69)],True)
        with group('A02b  /  Brachial saddle'+st,arms):
            # The rear rise leaves room for the pauldron in the sloping shoulder.
            xy=[(22,5.41),(38,4.941),(76,4.689),(89,4.745),(97,5.033),(125,5.28),
                (141,5.991),(145,7.499),(135,7.944),(96,8.49),(57,8.423),(39,8.016)]
            inset(upper,xy,blue,-.036,.216,.052,tin,5)
            contour(upper,[(32,5.373),(68,5.49),(84,5.89),(124,6.145),(140,6.523)],.181,.032,dark,7)
            contour(upper,[(65,5.47),(59,6.792),(64,7.581),(63,8.297)],.188,.028,gun,5)
            contour(upper,[(94,6.019),(95,7.497),(102,8.252)],.181,.027,gun,6)
            contour(upper,[(32,5.622),(43,7.753),(57,8.098),(97,8.181),(121,7.981)],.19,.032,zinc,4)
            inset(upper,[(43,5.894),(54,5.881),(55,6.553),(46,6.624),(43,6.449)],slate,.188,.103,.11,tin,3)
            for x,z in [(45,5.179),(62,5.23),(73,5.92),(86,5.319),(105,6.692),(117,7.646),(45,7.31)]:
                a=upper(x,z,.185);bolt(a,a-upper(x,z,0),.069,steel)
            for i in range(5):
                z=6.388+.244*i
                contour(upper,[(72,z),(88,z+.107)],.205,.073,iron,4)
                contour(upper,[(72,z+.048),(88,z+.155)],.236,.029,tin,4)
            aftplate=curve_profile([(4.27,0,0,2.709,2.749,.72),(6.071,0,.083,3.017,3.104,.67),
                                    (8.29,0,.012,2.88,2.977,.686)],True)
            inset(aftplate,[(148,4.992),(174,4.474),(196,4.465),(211,5.811),(202,7.138),(181,7.552),(149,6.958)],
                  navy,-.051,.191,.11,tin,6)
            for z in [5.266,5.48,5.693]:
                contour(aftplate,[(160,z),(185,z-.069)],.154,.036,gun,5)
            # Counterweighted lamp housing and the conduit behind its brow.
            inset(front(-3.105),[(-1.174,6.923),(-1.026,7.27),(.839,7.27),(1.194,6.983),(.964,6.827),(-.894,6.827)],slate,-.082,.313,.114,tin)
            for k in (-1,0,1):ring((.436*k,-3.453,6.423),-Y,.204,.14,.111,gun,18)
            for k in sides():
                x=k*.972
                bar((x,-2.701,6.28),(x,-3.249,6.807),.176,iron)
                bolt((x,-3.338,6.794),-Y,.071)
            for a in (-154,-115,-53,89):
                d=V((cos(a*D),sin(a*D),0))
                link(2.21*d+5.049*Z,1.992*d+1.639*Z,.209,bronze if a==89 else steel)
            for sign in sides():
                umbilical([(2.765*sign,-.501,5.562),(2.9*sign,-.819,4.716),(2.907*sign,-1.462,2.951),(1.86*sign,-1.552,.71)],.133,rubber)
                umbilical([(1.776*sign,1.863,5.981),(2.44*sign,2.01,3.268),(1.982*sign,2.097,1.867),(1.077*sign,1.267,.828)],.113,gun,(.13,.26,.55,.71,.81))
            # Isolated clamp lugs on the yoke, not a continuous opaque sleeve.
            for a in [-1,31,61,148]:
                with space(T(O,rot(a))):
                    box((2.283,0,4.252),(.537,.638,.512),iron)
                    cyl((2.311,0,4.469),Z,.421,.172,gun,14)
                    bolt((2.566,0,4.217),X,.113,steel)

    def elbow_unit(st,side):
        with group('A04b  /  Journal lips and capture shoes'+st,arms):
            for j in sides():
                with space(mirror(j)):
                    # Twin half-ring shells reach around the journal without covering the shaft ends.
                    ring((2.495,0,0),X,2.205,1.964,.242,iron,52)
                    for a in (13,137,262):
                        ring((2.665,0,0),X,2.239,2.031,.321,slate,14,a,a+81)
                        ring((2.846,0,0),X,2.211,2.112,.052,tin,14,a+2,a+78)
                    ring((2.865,0,0),X,1.896,1.743,.185,zinc,52)
                    ring((2.937,0,0),X,1.756,1.371,.136,dark,52)
                    for i in range(10):
                        a=36*i
                        ring((3.03,0,0),X,1.718,1.401,.143,iron if i%3 else steel,6,a+1,a+34)
                        t=(a+17.5)*D
                        bolt((3.117,1.562*cos(t),1.562*sin(t)),X,.071,steel)
                    ring((3.001,0,0),X,1.346,1.205,.251,bronze,44)
                    cyl((3.061,0,0),X,1.205,.247,navy,48,1.071)
                    ring((3.18,0,0),X,1.08,.997,.062,tin,44)
                    ring((3.189,0,0),X,.81,.77,.026,steel,36)
                    collar((3.19,0,0),X,.657)
                    for a in (16,32,48):
                        ring((3.211,0,0),X,.982,.834,.029,sand,3,a,a+8)
                    for i in (-1,1):
                        x=1.73
                        cyl((x,i*1.79,.073),X,.618,.556,gun,24)
                        collar((x+.256,i*1.79,.073),X,.538,zinc)
            if side<0:
                with space(T((0,2.512,-.786),rot(-32,'X'))):
                    ring((0,1.832,0),Y,1.596,1.437,.143,gun,48)
                    for j in range(14):
                        a=j*360/14
                        ring((0,1.943,0),Y,1.875,1.611,.123,slate,4,a+1,a+23.1)
                        with space(T(O,rot(a+12,'Y'))):
                            bar((.924,1.922,-.116),(1.469,1.969,.124),.076,steel,.17)
                    collar((0,2.168,0),Y,.431,zinc)
                    for j in sides():
                        umbilical([(j*1.132,-1.84,.713),(j*2.76,-.87,.441),(j*1.887,.186,-1.841),(j*1.097,-.632,-2.097)],.114)


    def bracer(st,side,distance):
        with paintgroup('A07  /  Vambrace frames'+st,arms,.055,3):
            wrap([(1.16,0,0,2.311,2.299,-112,195),(2.193,0,0,2.514,2.433,-122,213),(5.31,0,0,2.911,2.932,-104,212),(8.632,0,0,3.206,3.211,-64,214),(10.36,0,0,3.073,3.094,-16,181)],navy,.544,23,.723)
            wrap([(1.962,0,0,2.61,2.612,-113,23),(3.604,0,0,2.881,2.875,-119,27),(5.664,0,0,3.14,3.094,-101,27),(7.887,0,0,3.36,3.363,-66,21),(9.765,0,0,3.463,3.275,-17,19)],blue,.507,15,.702)
            wrap([(1.458,0,0,2.417,2.548,24,153),(3.12,.093,0,2.759,2.781,16,164),(7.926,.057,0,3.44,3.427,12,159),(9.865,.126,0,3.466,3.549,16,167),(10.164,.126,0,3.463,3.519,19,162)],slate,.597,19,.646)
            wrap([(.716,0,0,2.131,2.228,-121,197),(1.151,0,0,2.431,2.394,-133,215),(1.77,0,0,2.44,2.479,-135,213)],ink,.47,22,.732)
            # Flared twin returns. The forward edge climbs beyond the elbow and drops away around the axle.
            wrap([(8.64,.078,0,3.457,3.495,23,83),(10.19,.096,0,3.441,3.585,22,81),
                  (11.36,.14,.008,3.384,3.427,30,65),(12.71,.185,.118,3.269,3.357,39,57),
                  (14.219,.14,.13,3.237,3.228,43,58),(14.766,.113,.111,3.211,3.116,48,55)],blue,.468,10,.676)
            wrap([(8.961,0,.138,3.416,3.393,104,163),(10.451,0,.189,3.342,3.421,98,164),
                  (11.559,.06,.118,3.21,3.243,122,158),(12.724,.071,.07,3.065,3.224,130,148),
                  (13.09,0,.058,3.021,3.236,133,143)],navy,.516,11,.664)
        with group('A08  /  Rescue stripes'+st,arms):
            for a,b,m in [(-2,6,red),(6.54,13.5,white)]:
                wrap([(1.977,0,0,2.697,2.687,a-39,b-39),(3.602,0,0,2.99,2.963,a-44,b-44),(5.663,0,0,3.26,3.18,a-59,b-59),(7.856,0,0,3.488,3.453,a-57,b-57),(9.7,0,0,3.534,3.37,a-14,b-14)],m,.155,6,.702)
            # Cuff guard and radial keyways.
            ring((0,0,.784),Z,2.163,1.899,.228,zinc,44)
            ring((0,0,.605),Z,2.124,1.849,.103,iron,44)
            for i in range(9):
                a=40*i
                ring((0,0,.235),Z,1.994,1.886,.372,gun,6,a+1.15,a+38.85)
                ring((0,0,.313),Z,2.016,1.989,.077,bronze,5,a+4,a+34)
                with space(T(O,rot(a+20))):
                    bolt((1.987,0,.128),X,.057)
            for j in [-1,1]:
                umbilical([(-1.77,j*1.611,5.481),(-2.635,j*1.223,8.253),(-2.867,j*.984,11.411),(-1.733,j*.957,distance-.316)],.172)
            for k in [-1,0,1]:
                link((k*.886,-2.366,9.02),(k*.933,-1.289,distance-.776),.245,iron)

        fn=curve_profile([(1.357,.087,0,2.494,2.651,.672),(3.277,.107,0,2.903,2.934,.672),
                          (5.524,.123,.036,3.219,3.326,.668),(8.038,.138,.014,3.583,3.567,.65),
                          (9.963,.147,0,3.64,3.641,.65),(11.525,.142,0,3.531,3.559,.669),
                          (14.74,.123,.121,3.235,3.204,.679)],True)
        # Curved structural recesses follow the loft, including the upper taper.
        with group('A07b  /  Split longitudinal coaming'+st,arms):
            inset(fn,[(31,3.157),(52,2.248),(79,1.929),(84,2.83),(83,9.833),(61,11.304),
                      (53,13.117),(44,12.257),(26,10.076),(18,7.198),(21,4.964)],blue,-.019,.205,.064,tin,5)
            inset(fn,[(97,1.993),(112,2.319),(144,5.103),(153,8.374),(147,11.18),
                      (135,11.873),(112,10.872),(96,9.977)],navy,-.014,.188,.073,tin,6)
            inset(fn,[(50,2.418),(73,2.049),(75,9.572),(63,10.573),(48,11.217),(37,9.99),
                      (39,5.264)],navy,.157,.156,.086,tin,5)
            # A narrow black expansion joint between two continuous, proud folds.
            inset(fn,[(81,1.963),(96,1.941),(99,9.916),(96,10.32),(86,10.274),(80,9.83)],
                  rubber,-.034,.101,.04,iron,5)
            for ang in (80,100):
                pinch=1 if ang==80 else -1
                coords=[(ang-4*pinch,2.063),(ang+4*pinch,2.269),(ang+5*pinch,9.53),
                        (ang+2*pinch,10.199),(ang-5*pinch,9.751),(ang-5*pinch,4.444)]
                inset(fn,coords,slip,.124,.287,.084,tin,5)
                contour(fn,[(ang+pinch,2.522),(ang+pinch,5.531),(ang+pinch,8.028),(ang+pinch,9.39)],.423,.043,pale if ang==100 else zinc,7)
                for z in [3.177,5.06,7.288,9.492]:
                    contour(fn,[(ang-4*pinch,z),(ang+3*pinch,z)],.41,.027,dark,4)
            # Each flush wear plate bolts to its own spring below the folded edge.
            # A narrow central recess remains open, showing the dark transverse dogs.
            stations=[2.152,3.279,5.344,7.238,9.172,10.125]
            for sign in sides():
                for k,(low,high) in enumerate(zip(stations,stations[1:])):
                    low+=.027;high-=.027
                    outer=90+sign*7.137
                    inner=90+sign*(1.066 if k in (0,4) else .727)
                    angled=90+sign*1.436
                    xy=[(outer,low),(angled,low),(inner,low+.115),(inner,high-.146),
                        (angled,high),(outer,high)]
                    inset(fn,xy,blue if sign<0 else slate,.047,.25,.115,tin,3)
                    if sign>0:
                        solid(lambda u,v,_:fn(92.197+2.164*u,mix(low+.063,high-.058,v),.306),3,6,pale,True,True)
                    for h in (low+.153,high-.139):
                        angle=90+sign*4.759
                        pt=fn(angle,h,.302)
                        bolt(pt,pt-fn(angle,h,.061),.042,gun if sign>0 else zinc)
            for z in (2.797,4.87,6.839,8.764):
                contour(fn,[(88,z),(92,z+.069)],.084,.031,steel,5)
                for h in (z-.103,z+.198):
                    contour(fn,[(89,h),(91,h+.008)],.103,.029,bronze,4)
            for z in [4.742,7.172,9.862]:
                contour(fn,[(41,z+.328),(58,z+.259),(74,z)],.32,.026,gun,5)
                contour(fn,[(107,z),(125,z-.197),(139,z+.138)],.181,.024,dark,6)
                for ang,h in [(56,.316),(72,.314),(113,.182),(133,.192)]:
                    p=fn(ang,z+.367,h);bolt(p,p-fn(ang,z+.367,0),.052)
            # Raised lightning trim on the forward facet, and louvres around the navigation lamp.
            contour(fn,[(33,3.688),(30,6.432),(27,7.161),(33,9.344),(40,10.33)],.207,.032,iron,7)
            inset(fn,[(45,12.31),(54,12.987),(56,14.009),(52,14.691),(47,14.158)],slip,-.019,.19,.132,tin,5)
            contour(fn,[(47,12.738),(48,13.63),(49,14.153)],.187,.061,pale,6)
            for j in range(4):
                z=7.981+j*.309
                contour(fn,[(52,z+.137),(64,z)],.346,.067,iron,5)
                contour(fn,[(52,z+.18),(64,z+.044)],.408,.022,zinc,5)
            if side<0:
                p=fn(58,10.242,.264);d=unit(p-fn(58,10.242,.0))
                for r,h,l,m in [(.377,.074,.208,gun),(.328,.182,.112,zinc),(.252,.242,.094,iron),(.192,.299,.053,green)]:cyl(p+d*h,d,r,l,m,24)
            for a in (151,182,-127,-71,-29,7,37,67):
                with space(T(O,rot(a))):
                    inset(front(-2.451),cropped(0,1.456,.887,.57,.104),navy,.007,.083,.123,tin)
                    bolt((0,-2.524,1.45),-Y,.061)
            face=inspect_plane('A07',side,-Y)
            inset(face,[(-.481,4.888),(.439,4.81),(.421,5.891),(.267,6.159),(-.494,6.027)],slate,.018,.142,.154,tin,4)
            for j in range(3):
                contour(face,[(-.268,5.144+j*.27),(.226,5.219+j*.27)],.157,.032,steel,4)
            contour(face,[(-.402,7.342),(-.156,7.563),(.269,7.345)],.069,.049,pale,5)
            for sign in sides():
                for z in (3.188,5.239,7.593):
                    contour(face,[(sign*1.011,z),(sign*1.441,z+.237)],.025,.024,gun,4)


    def hand(st,side):
        # Four overlapping knuckle covers and a separate thumb saddle. Palm faces local -Y.
        with group('A10b  /  Knuckle yokes and wrist seals'+st,arms):
            for j in sides():
                with space(mirror(j)):
                    collar((2.071,0,-.965),X,.637,zinc)
                    inset(lateral(2.211),[(-.827,-2.028),(-.612,-3.823),(.044,-4.098),(.858,-3.874),
                          (1.216,-2.989),(.657,-1.91),(-.019,-1.614)],blue,.004,.238,.133,tin)
                    for i in range(4):
                        z=-3.488+.255*i
                        bar((2.462,-.43,z),(2.462,.421,z+.21),.113,slate,.079)
                    bolt((2.46,.115,-2.203),X,.082)
                for z in (-.619,-.265):
                    ring((0,0,z),Z,1.936,1.827,.12,bronze,10,90*j-37,90*j+37)
                # Tapered pads around the central coupling follow the fold of the closed hand.
                ff=front(-1.544)
                inset(ff,[(j*.477,-1.636),(j*1.537,-1.514),(j*2.018,-1.933),(j*1.913,-2.866),
                          (j*1.092,-2.926),(j*.748,-2.317)],slate,.0,.116,.131,tin)
                inset(ff,[(j*.892,-3.256),(j*1.946,-3.223),(j*1.961,-3.919),(j*1.512,-4.022),
                          (j*.446,-3.865)],blue,-.058,.14,.162,tin)
                for k in range(4):
                    z=-2.587+k*.196
                    bar((j*1.083,-1.674,z),(j*1.731,-1.674,z+.181),.072,steel,.091)
                for k in range(3):
                    x=1.066+k*.293
                    bar((j*x,-1.637,-3.787),(j*(x+.163),-1.637,-3.441),.063,iron,.081)
                umbilical([(j*1.57,.645,-.737),(j*2.269,.89,-.972),(j*2.496,.803,-1.702),(j*2.11,.661,-2.478)],.124,gun,(.194,.34,.72,.839))
            inset(front(-1.7),[(-.693,-1.545),(-.328,-1.257),(.328,-1.257),(.693,-1.545),(.361,-2.004),(-.361,-2.004)],navy,-.183,.18,.16,tin)
            collar((0,-1.73,-2.977),-Y,.453,zinc)
            for i in range(6):
                a=60*i+4
                ring((0,-1.732,-2.977),-Y,.766,.623,.065,iron if i%2==0 else bronze,6,a,a+51)
            for i in range(4):
                x=(i-1.5)*1.181
                with space(T((x,0,-3.048),rot(-4*(i-1.5),'Y'))):
                    inset(aft(1.646),[(-.478,-1.167),(.476,-1.167),(.491,.583),(.325,.874),
                          (-.122,.874),(-.461,.421)],navy if i%2 else blue,.0,.171,.107,tin)
                    for k in [-1,1]:
                        bar((k*.339,1.824,-.94),(k*.339,1.824,.404),.047,iron,.063)
                    for k in range(5):
                        inset(aft(1.819),cropped(0,-.93+k*.203,.476,.109,.024),iron,.007,.042,.124,zinc)
                    bolt((0,1.831,.426),Y,.084)
                    inset(aft(1.47),cropped(0,.99,.81,.476,.091),slate,.0,.164,.169,steel)
            for j in sides():
                with space(mirror(j)):
                    inset(aft(1.367),[(.173, -1.749),(1.677,-1.964),(1.511,-1.227),(.798,-.816),(.138,-.774)],slate,-.081,.273,.079,tin)
            # Suspended web between the thumb and the index carrier.
            cyl((1.84,-.892,-2.071),X,.718,1.023,gun,20)
            collar((2.282,-.892,-2.071),X,.573,zinc)
            link((1.822,-1.031,-2.263),(2.782,-1.954,-2.142),.152,gun)
            umbilical([(1.617,-.742,-1.097),(2.319,-1.247,-1.396),(2.556,-1.577,-1.834),(2.806,-1.999,-2.058)],.092,gun)
        paths=[]
        for i,sc in enumerate([.794,1.01,1.052,.967]):
            p=V(((i-1.5)*1.19,.02,-4.336+.106*abs(i-1.8)))
            path=[p]
            for j,length in enumerate([1.721,1.45,1.038]):
                # Curl the distal joints to contact the grip, maintaining the original rain release points.
                angle=[67+i*2,125+3*i,[191,207,208,201][i]][j]
                p=p+rot(-angle,'X')@(-Z)*length*sc
                path.append(p)
            paths.append(path)
        paths.append([V(q) for q in [(1.857,-.423,-1.955),(2.888,-2.08,-1.986),(2.16,-3.45,-2.93),(.142,-3.942,-3.813)]])
        def part(i,j,a,b):
            up=a-b;h=up.length
            w=(1.102 if i==4 else .956)*(1-.071*j)
            return T(a,basis(up,Z if i==4 else X)),h,w
        with group('A12  /  Fifteen articulations and end pads'+st,arms):
            for i,path in enumerate(paths):
                for j,(a,b) in enumerate(zip(path,path[1:])):
                    place,l,w=part(i,j,a,b)
                    with space(place):
                        radius=.439*w
                        cyl(O,X,radius,1.055*w,iron,18)
                        for sig in sides():
                            cyl((.374*w*sig,0,0),X,.467*w,.06*w,bronze,18)
                            cyl((.511*w*sig,0,0),X,.412*w,.098*w,zinc,18)
                            cyl((.564*w*sig,0,0),X,.312*w,.035,gun,14)
                            cyl((.588*w*sig,0,0),X,.199*w,.042,brass if not j else steel,12)
                            cyl((.612*w*sig,0,0),X,.112*w,.019,dark,6)
                        shell([(-l*.959,0,0,.328*w,.313*w),(-l*.692,0,0,.426*w,.396*w),
                               (-l*.247,0,0,.411*w,.403*w),(-l*.051,0,0,.316*w,.283*w)],iron,12,.57)
                        # Narrow rubber gaps separate the transverse high-friction ribs.
                        pad=front(-.389*w)
                        inset(pad,cropped(0,-.548*l,.777*w,.462*l,.106),rubber,.003,.064,.162,steel)
                        for k in range(3 if j else 4):
                            z=-(.417+.103*k)*l
                            inset(pad,cropped(0,z,.71*w,.079*l,.032),steel if k!=1 else gun,.052,.055,.16,zinc)
                        for k in sides():
                            with space(mirror(k)):
                                inset(lateral(.411*w),[(-.226*w,-.678*l),(.267*w,-.723*l),(.311*w,-.254*l),(-.204*w,-.273*l)],
                                      navy,.0,.057,.174,tin)
                        if j==2:
                            shell([(-l-.177,0,.031,.279*w,.274*w),(-l-.066,0,.012,.426*w,.422*w),
                                   (-l*.794,0,.031,.531*w,.523*w),(-l*.636,0,.018,.456*w,.448*w)],zinc,16,.514)
                            inset(front(-.443*w),cropped(0,-l*.88,.721*w,.313*l,.088),gun,0,.057,.173,steel)
                            for k in [-1,0,1]:
                                box((k*.169*w,-.451*w-.056,-l*.883),(.058,.037,.189*l),tin)
        with paintgroup('A13  /  Wrapped dorsal finger armour'+st,arms,.029,2):
            for i,path in enumerate(paths):
                for j,(a,b) in enumerate(zip(path,path[1:])):
                    place,l,w=part(i,j,a,b)
                    with space(place):
                        f=l if j==2 else l-.092
                        sideplate([(.017,-.182),(.263,.085),(.463,.037),(.552,-.236*l),(.586,-.637*l),
                                   (.41,-f),(.073,-f),(-.031,-.541*l)],-.488*w,.976*w,blue if j!=1 else navy)
        with group('A13b  /  Wear faces and registration'+st,arms):
            for i,path in enumerate(paths):
                for j,(a,b) in enumerate(zip(path,path[1:])):
                    place,l,w=part(i,j,a,b)
                    with space(place):
                        fn=aft(.551)
                        inset(fn,[(-.421*w,-.233*l),(-.331*w,-.086*l),(.318*w,-.086*l),(.431*w,-.272*l),
                                  (.327*w,-.766*l),(-.327*w,-.766*l)],navy if j!=1 else blue,-.032,.097,.147,tin)
                        if j==0:
                            contour(fn,[(-.116*w,-.376*l),(.123*w,-.376*l),(0,-.553*l),(-.116*w,-.376*l)],.073,.021,sand,1)
                            for n in [-1,1]:
                                contour(fn,[(n*.255*w,-.323*l),(n*.23*w,-.653*l)],.07,.023,steel,2)
                        if j==1:
                            bolt((0,.625,-.321*l),Y,.065,steel)
                            for n in range(2):
                                box((0,.624,-(.525+.106*n)*l),(.561*w,.044,.048),gun)
                        if j==2:
                            contour(fn,[(0,-.14*l),(0,-.657*l)],.073,.032,gun,2)

    for side in sides():
        st=tag(side)
        shoulder=V((12.79,.31,49.02))
        elbow=V((15.416,.418,37.39)) if side<0 else V((17.718,.398,38.49))
        wrist=V((16.418,-4.427,25.72)) if side<0 else V((21.91,-5.473,27.628))
        handaxis=rot(-16 if side<0 else -22,'Y')@rot(-16 if side<0 else -23,'X')@rot(-39 if side<0 else -103)
        with space(turn@mirror(side)):
            with space(along(elbow,shoulder,rot(7 if side>0 else -11)@X)):upper_arm(st)
            with space(T(elbow,rot(-9 if side<0 else 18))):elbow_unit(st,side)
            with space(along(wrist,elbow,rot(9 if side>0 else -11)@X)):bracer(st,side,(wrist-elbow).length)
            with space(T(wrist,handaxis)):hand(st,side)
arm_workshop()
