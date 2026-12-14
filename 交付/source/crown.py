# An independent face cassette: swept brows, wraparound sight, cheek screens, side hinges.
strip_objects(helm,{'H04','H05','H06','H07','H08','H09','H10','H11','H12'})
aurum,g=material('AURUM  /   wet optical ceramic',(.986,.442,.049))
pos=g.n('ShaderNodeTexCoord').outputs['Generated'];u,v,w=g.sep(pos)
width=g.math('ABSOLUTE',g.math('SUBTRACT',u,.5))
c=g.ramp(width,[(0,(.377,.129,.005)),(.061,(.81,.275,.008)),(.173,(1,.797,.286)),(.228,(1,.529,.038)),(.314,(.826,.31,.009)),(.404,(.527,.127,.007)),(.473,(.954,.367,.013)),(.5,(.24,.038,.001))],'EASE')
edgeamp=g.ramp(w,[(0,.035),(.118,.27),(.388,1),(.58,.83),(.79,.31),(.988,.038)],'EASE')
a=g.noise(g.n('ShaderNodeNewGeometry').outputs['Position'],6,4,.677,.12)
power=g.math('MULTIPLY',g.math('MULTIPLY_ADD',a,3.4,1.47),edgeamp)
g.out(g.bs((.089,.026,.006),.72,.136,.917,em=c,power=power))
meshfoil=mat_name('diffusion foil')
def opt(t,v,h=0):
    a=abs(t);t*=D
    lo=float(np.interp(a,[0,4,17,29,34,37,46,55,68,82],[-.491,-.512,-.724,-1.05,-1.01,-.844,-.555,-.139,.129,.261]))
    hi=float(np.interp(a,[0,3,8,13,30,46,56,68,82],[.046,.065,.244,.38,.715,1.02,1.056,.929,.707]))
    return V(((2.491+h)*sin(t),-(2.862+h+.037*sin(pi*v))*cos(t)-.104,mix(lo,hi,v)))
def mask_surf(t,z,h=0):
    return opt(t,(z-opt(t,0).z)/(opt(t,1).z-opt(t,0).z),h)
def ridge(t,v,h=0):
    a=t*D
    p=opt(t,1,.3)
    b=V((2.33*sin(a),-2.575*cos(a)-.037,1.714-.213*t/82))
    return mix(p,b,v)+V((sin(a),-cos(a),.25))*(h+.117*sin(v*pi))
def jowl(t,v,h=0):
    a=t*D
    p=opt(t,0,.184)
    q=V((1.827*sin(a),-2.211*cos(a)-.334,-2.471+.882*(t/82)**1.36))
    return mix(p,q,v)+V((sin(a),-cos(a),-.2))*(h+.194*sin(pi*v))
def carapace(fn,rows):
    for a,b,c,d,proj,th,mat in rows:
        solid(lambda u,v,k:fn(mix(a,b,u),mix(c,d,v),proj-th*k),max(6,round((b-a)*.611)),5,mat)
with space(turn@T((0,-1.78,55.73),rot(-4.8))):
    with group('H04  /  Inner helmet',helm,.021,2):
        shell([(-2.495,0,-.22,1.351,1.51),(-2.007,0,-.13,1.78,2.096),(-1.17,0,.038,2.123,2.328),(.16,0,.12,2.234,2.47),(1.16,0,.05,2.28,2.461),(1.97,0,.032,1.93,2.012),(2.393,0,.078,1.216,1.41)],ink,56,.89)
        for z,r in [(-2.51,1.9),(-2.41,2),(-2.32,2.15)]:ring((0,0,z),Z,r,r-.25,.094,gun,52)
    with group('H05  /  Recessed amber sight',helm):
        solid(lambda u,v,k:opt(-80+160*u,v,-.097*k),122,9,aurum)
    with group('H05b  /  Etched diffuser lattice',helm):
        for j in range(-52,53):
            for k in range(-10,11):
                t=j*1.501;z=k*.0802+(j%2)*.0401
                if opt(t,0).z+.02<z<opt(t,1).z-.02:
                    vv=[]
                    for j0 in range(4):
                        q=D*j0*60
                        for r in (.0463,.0407):vv.append(mask_surf(t+21.6*r*cos(q),z+r*sin(q),.008))
                    B.add(vv,[(i,i+1,i+3,i+2) for i in (0,2,4)],meshfoil)
    with group('H06  /  Reinforced visor surround',helm):
        for v,sg in [(1,1),(0,-1)]:
            for h,r,shift,c0 in [(.076,.092,.003,rubber),(.127,.036,-.036,bronze),(.196,.055,.042,zinc),(.279 if v else .195,.051,.125,gun)]:
                tube([opt(j,v,h)+Z*shift*sg for j in range(-81,82)],r,c0,10)
        for side in sides():
            with space(mirror(side)):
                for t,q in [(52,43),(78,78)]:
                    ps=[opt(mix(t,q,k/9),k/9,.047) for k in range(10)]
                    tube(ps,.083,black,12)
                    tube([p+V((.06,-.041,0))for p in ps],.043,steel,8)
                for t in (9,19,28,35,44,52,61,69):
                    p=opt(t,1,.298)+Z*.127
                    bolt(p,(sin(D*t),-cos(D*t),-.12),.033,zinc)
                for t in (14,25,36,47,57):
                    bolt(opt(t,0,.208)-Z*.119,(sin(D*t),-cos(D*t),.26),.028,gun)
    for side in sides():
        with space(mirror(side)):
            with paintgroup('H06a  /  Stepped brow'+tag(side),helm,.021,2):
                carapace(ridge,[(0,82,.01,1.05,0,.487,navy),(.05,80,.021,.176,.077,.117,slate),(.23,28,.243,.929,.035,.18,blue),(28.73,59.2,.249,.936,.062,.18,blue),(59.86,81.6,.239,.965,.063,.214,navy)])
                wrap([(1.259,0,.07,2.484,2.599,.1,179.9),(1.771,0,.079,2.319,2.47,.1,179.9),(2.221,0,.122,1.79,2.018,.1,179.9),(2.473,0,.22,1.116,1.47,.1,179.9)],ink,.383,36,.861)
                wrap([(-1.931,0,.232,1.944,1.936,77,179.5),(-.694,0,.188,2.396,2.342,79,179.5),(.972,0,.146,2.518,2.567,77,179.5),(1.61,0,.071,2.34,2.394,83,179.5),(2.101,0,.14,1.88,2.016,83,179.5)],navy,.367,32,.87)
                for j,(a,b) in enumerate([(5.5,31),(31.75,59),(59.94,89.2),(90,132.5),(133.3,179.51)]):
                    wrap([(1.49,0,.031,2.428,2.611,a,b),(1.79,0,.076,2.347,2.512,a+.6,b+.5),(2.18,0,.11,1.917,2.16,a+4,b+4),(2.516,0,.114,1.19,1.541,a+7,b+7)],blue if j%2==0 else slate,.15,10,.864)
            with group('H07b  /  Intake leaves'+tag(side),helm):
                for t in (54,):
                    inset(ridge,[(38,.38),(43,.301),(66,.301),(71,.436),(71,.815),(68,.92),(42,.92),(38,.701)],rubber,.077,.04,.099,steel,4)
                    for k in range(6):
                        contour(ridge,[(43+k*.94,.374+k*.083),(68,.44+k*.083)],.126,.014,gun,10)
                for t in [11,19,31,37,72]:
                    bolt(ridge(t,.745,.065),(sin(t*D),-cos(t*D),.51),.044,steel)
                contour(ridge,[(3,.214),(24,.211),(56,.211),(78,.211)],.051,.018,edge,21)
                for r in range(4):
                    p=V((2.136,-1.128+r*.172,1.794))
                    box(p,(.433,.079,.135),gun,rot(34,'Y'))
            with paintgroup('H09  /  Inset jaw planes'+tag(side),helm,.026,2):
                carapace(jowl,[(0,83,-.011,1,.003,.41,ink),(2.92,33,.012,.97,.064,.28,blue),(33.81,72,.018,.876,.072,.314,navy)])
                wrap([(-2.171,0,-.114,1.825,2.253,22,121),(-1.848,0,-.127,2.218,2.373,32,120),(-1.44,0,-.151,2.374,2.548,50,108),(-.783,0,-.106,2.613,2.731,66,101),(.249,0,-.05,2.594,2.681,81,96)],blue,.32,15)
            with group('H09b  /  Cheek vents and coaming'+tag(side),helm):
                inset(jowl,[(7,.237),(24,.179),(29,.31),(27,.681),(23,.824),(9,.776),(6,.649)],slate,.071,.068,.098,gun,4)
                for i in range(4):
                    x=.32+i*.119
                    contour(jowl,[(10,x),(22.7,x+.058),(24,x+.049)],.153,.045,dark,6)
                    contour(jowl,[(10,x-.02),(22.6,x+.037)],.18,.012,zinc,8)
                for t,v0 in [(4,.324),(13,.86),(37,.238),(55,.182),(55,.627)]:
                    bolt(jowl(t,v0,.081),(sin(t*D),-cos(t*D),-.31),.039,zinc)
                inset(jowl,[(36.5,.194),(40,.168),(65,.135),(70,.242),(71,.573),(60,.745),(39,.719),(36,.618)],blue,.072,.091,.076,tin,5)
                for k0 in range(4):
                    contour(jowl,[(44+3.7*k0,.281),(47+3.7*k0,.484)],.184,.039,black,4)
                contour(jowl,[(22,.923),(33,.853),(37,.772),(59,.777),(72,.562),(78,.488)],.121,.058,black,9)
                contour(jowl,[(22,.923),(33,.853),(37,.772),(59,.777),(72,.562),(78,.488)],.166,.041,red,9)
                for q in range(4):
                    umbilical([(2.471,.014+.2*q,-.644),(2.739,.183+.23*q,-1.079),(2.15,.084+.223*q,-1.69),(1.94,.36+.18*q,-2.107)],.058,rubber,(.07,.21,.791,.91),11)
                cyl((2.362,.29,.051),X,.947,.412,black,48)
                dial((2.48,.29,.051),X,.862,10,navy,steel,1)
                cyl((2.676,.29,.051),X,.194,.17,steel,20)
                cyl((2.768,.29,.051),X,.106,.049,green if side<0 else redl,24)
                for j in range(4):
                    ring((2.602,.29,.051),X,.96,.845,.169,navy,7,j*90+6,j*90+82)
    with paintgroup('H07  /  Crown keel and cheeks',helm,.024,3):
        shell([(2.113,0,.06,1.413,1.836),(2.392,0,.092,1.38,1.66),(2.54,0,.124,1.14,1.497)],navy,40,.82)
        sideplate([(-3.356,.274),(-3.229,1.14),(-2.676,1.912),(-1.72,2.447),(-.82,2.62),(.83,2.627),(2.026,2.19),(2.489,1.617),(2.379,1.046),(1.421,1.72),(.67,2.138),(-.75,2.194),(-2.389,1.55)],-.205,.41,ink)
        sideplate([(-3.37,.431),(-3.262,1.152),(-2.68,1.966),(-1.72,2.475),(-.82,2.643),(.83,2.653),(1.978,2.28),(2.51,1.642),(2.49,1.51),(1.826,2.006),(.67,2.407),(-.751,2.367),(-2.349,1.655),(-3.152,.484)],-.127,.254,red)
        skinpanel([(-2.455,-.222,-2.498,.222,-2.498,.174),(-2.191,-.455,-2.743,.455,-2.743,.19),(-1.31,-.318,-3.127,.318,-3.127,.234),(-.701,-.159,-3.182,.159,-3.182,.093),(-.506,-.097,-3.097,.097,-3.097,.061)],navy,.48,7)
    with group('H08  /  Searchlight reflector and seals',helm):
        q=V((0,-2.914,1.49));ax=unit((-.081,-1,.372))
        cyl(q,ax,.306,.59,ink,48)
        for i in range(6):ring(q+ax*(.093+.053*i),ax,.302-.006*i,.215,.033,steel if i%2 else zinc,48)
        ring(q+ax*.395,ax,.263,.185,.073,dark,48)
        ring(q+ax*.423,ax,.213,.153,.058,brass,48)
        cyl(q+ax*.413,ax,.149,.035,led,40)
        for side in sides():
            with space(mirror(side)):
                for j in range(4):bar((.049,-3.295+.114*j,-1.391-.177*j),(.276,-3.201+.094*j,-1.538-.177*j),.053,gun)
