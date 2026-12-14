# Coastal rescue aircraft, local nose along -Y. Additional assemblies sit under the animated body.
def flightKeel(idx):
    with space(T(O,rot(-90,'X'))):
        shell([(-4.703,0,.791,.627,.28),(-3.95,0,.927,1.123,.431),(-2.578,0,1.157,1.439,.425),(-1.83,0,1.196,1.642,.601),(.684,0,1.217,1.602,.596),(1.953,0,1.064,1.549,.57),(2.927,0,.696,1.363,.394),(3.632,0,.41,.911,.203)],hpanel,24,.674)
    sideplate([(-2.03,-1.526),(-1.071,-1.844),(1.224,-1.837),(2.268,-1.454)],-.714,1.428,hbody)
def searchBezel(code,col,pan):
    # The actual spot and the visible lens share the tracking pivot.
    with group(code+'   /   Fresnel & collar',col,.007,2,parent=pan,shadow=False) as bezel:
        cyl((0,0,.222),Z,.372,.545,hbody,24,.284)
        ring((0,0,-.06),Z,.397,.285,.119,steel,24)
        cyl((0,0,-.092),Z,.281,.06,flood,24)
        for x,y in circle(10):
            cyl((x*.343,y*.343,-.129),Z,.025,.035,salt,6)
    bezel.o.visible_shadow=False

def avionics():
    glass,g=material('Flight   /   night canopy',(.017,.062,.078))
    co=g.n('ShaderNodeTexCoord').outputs['Object']
    fine=g.noise(g.vec('MULTIPLY',co,(8.5,6.1,1.24)),4.6,3,.59)
    m=g.math
    up=g.sep(co)[2]
    tint=g.ramp(m('MULTIPLY_ADD',up,.567,.069),[(0,(.0031,.033,.053)),(.48,(.0016,.0091,.016)),(1,(.006,.051,.078))])
    spray=g.ramp(fine,[(.19,.29),(.46,.124),(.633,.128),(.797,.31)])
    g.out(g.bs(tint,.43,spray,.71,g.bump(fine,.23,.003),em=(.009,.047,.068),power=.17))
    return glass
hglas=avionics()
maritime=basic('Flight   /   Alloy fairing',(.126,.169,.191),.735,.282,.437)
flightWhite=basic('Flight   /   off white',(.516,.57,.582),.51,.307,.277)
rotorTape=basic('Flight   /   Rotor band',(.203,.236,.229),.54,.471)
def airframe(code,idx,rig,col):
    with group(code+'   /   Deck equipment & panels',col,.012,2,parent=rig):
        # Interlocking belly panels, drain and light housings
        box((0,-.198,-1.842),(1.049,2.492,.097),maritime)
        for y in (-1.291,-.49,.358,.896):
            box((0,y,-1.901),(.831,.062,.044),rubber)
        cyl((0,1.13,-1.788),Z,.261,.136,rubber,16)
        cyl((0,1.13,-1.878),Z,.171,.097,blink,16)
        ball((0,-5.753,-.219),(.45,.347,.319),maritime,16,8)
        ball((0,-6.033,-.201),(.247,.096,.163),hglas,16,8)
        cyl((0,-5.92,.245),Y,.108,.135,steel,16)
        # Tail markings and spine that follows the tapered extension
        u=V((0,2.797,.382));v=V((0,13.019,1.52))
        def skin(t):return .961-.677*t+.008
        for t0,t1,mat in [(.121,.317,hpanel),(.326,.357,flightWhite),(.37,.396,flightWhite),(.606,.627,maritime),(.752,.789,flightWhite),(.799,.893,hpanel),(.909,.937,flightWhite)]:
            rod(mix(u,v,t0),mix(u,v,t1),skin(t0),mat,20,skin(t1))
        rod((0,3.321,1.405),(0,12.21,1.841),.071,maritime,9)
        sideplate([(9.44,1.139),(10.38,1.156),(10.904,.02),(10.652,-.138)],-.126,.252,hpanel)
        sideplate([(12.512,3.271),(12.694,3.756),(13.577,3.923),(13.527,3.456)],-.197,.394,flightWhite)
        cyl((.152,12.752,2.086),X,.263,.615,maritime,16)
        cyl((.415,12.752,2.086),X,.165,.19,hpanel,12)
        # Swashplate mast, struts, brake disk and blade root fairings
        for z,r,mat in [(1.723,.584,hbody),(1.867,.446,steel),(1.981,.347,dark),(2.211,.516,maritime),(2.342,.45,dark),(2.537,.318,steel),(2.883,.489,dark)]:
            cyl((0,.167,z),Z,r,.14,mat,20)
        for x,y in circle(5):
            rod((x*.516,.167+y*.516,1.93),(x*.37,.167+y*.37,2.81),.036,steel,8)
            cyl((x*.556,.167+y*.556,3.024),Z,.079,.21,maritime,10)
        for side in sides():
            with space(mirror(side)):
                # Three quarter cockpit, window gaskets and sliding shutters
                sideplate([(-3.831,.233),(-3.518,1.219),(-3.232,1.407),(-2.242,1.269),(-2.224,.173)],1.59,.167,hbody)
                sideplate([(-3.743,.364),(-3.446,1.181),(-3.156,1.277),(-2.36,1.166),(-2.36,.366)],1.765,.027,hglas)
                sideplate([(-3.533,.153),(-3.198,-.551),(-2.374,-.63),(-2.358,.123)],1.674,.094,hglas)
                for y in [-2.185,-1.083,.095,1.256]:
                    box((1.907,y,.489),(.064,.049,1.243),rubber)
                for z in [-.148,1.043]:box((1.894,-.467,z),(.08,3.511,.078),maritime)
                box((1.839,-.424,-.293),(.127,3.712,.091),maritime)
                for y in [-1.8,1.14,-2.573]:
                    box((1.913 if y>-2 else 1.781,y,-.304),(.079,.307,.067),flightWhite)
                box((1.737,1.803,.165),(.153,.776,1.398),maritime)
                box((1.832,1.766,.369),(.057,.55,.807),rubber)
                for j in range(8):box((1.87,1.761,.04+j*.09),(.044,.512,.028),steel,rot(-9,'Y'))
                box((1.801,1.929,-.549),(.052,.637,.31),hpanel)
                for y in [-1.913,-1.231,.62,1.218]:
                    box((1.781,y,-1.284),(.428,.112,.099),maritime)
                tube([(1.18,-2.373,-.811),(1.911,-2.161,-1.328),(1.968,1.811,-1.303),(1.372,2.311,-.87)],.036,flightWhite,8)
                # Intake cuffs and a dark vent stack
                for y,r,mat in [(-.712,.598,hpanel),(-.883,.601,maritime),(-.98,.543,flightWhite),(-1.076,.503,rubber)]:
                    cyl((1.013,y,1.641),Y,r,.191,mat,24)
                ring((1.013,-1.169,1.641),Y,.473,.412,.05,maritime,22)
                for v in range(-3,4):
                    h=.111*v
                    box((1.013+h,-1.191,1.641),(.034,.033,2*math.sqrt(.174-h*h)),steel)
                for yy in (-.369,.674,1.71):
                    ring((1.015,yy,1.621-(yy+.39)*.02),Y,.597-.043*(yy+.37),.55-.043*(yy+.37),.064,maritime,24)
                # Wheel hubs, suspension triangles, small navigation fittings
                rod((1.182,2.771,-.405),(2.21,2.213,-1.641),.076,silver,10)
                rod((1.365,1.145,-.837),(2.14,2.172,-1.521),.103,maritime,10)
                cyl((2.465,2.216,-1.747),X,.181,.055,dark,14)
                cyl((2.501,2.216,-1.747),X,.102,.065,maritime,10)
                box((.247,-3.501,-1.563),(.081,.217,1.018),steel)
                cyl((.234,-3.485,-2.054),X,.188,.086,maritime,16)
                cyl((.279,-3.485,-2.054),X,.092,.049,dark,12)
                rod((.246,-3.496,-1.994),(.48,-2.702,-1.335),.045,steel,9)
                box((1.113,-5.02,-.525),(.489,.34,.292),hbody)
                rod((.895,-4.117,1.643),(.551,-4.518,2.283),.022,flightWhite,7)
                rod((.51,3.361,.923),(.56,4.192,2.538),.04,maritime,8)
                rod((.544,4.208,2.512),(.507,12.731,3.533),.0135,dark,6)
    with group(code+'   /   Canopy trim & livery',col,parent=rig):
        for side in sides():
            with space(mirror(side)):
                for j in range(13):
                    for z in (-.526,-.881):
                        cyl((1.913,-1.865+.232*j,z),X,.018,.03,maritime,6)
                for j in range(7):
                    cyl((1.926,-1.958+.462*j,1.05),X,.021,.031,salt,8)
                for z in [-.582,-.833]:box((1.908,.912,z),(.019,.819,.024),salt)
                curved([(1.514,-2.229,1.028),(1.808,-2.163,1.651),(.781,-1.794,1.729)],.045,steel,7)
                # A gasket along the real canopy surface
                pts=[]
                for j in range(21):
                    a=1.433*j/20;t=.211+.304*sin(a)
                    pts.append((1.663*sin(a)*cos(t),-4.312-1.632*cos(a)*cos(t),.692+1.142*sin(t)))
                tube(pts,.039,maritime,7)
                rod((.164,-5.946,.77),(.692,-5.652,1.124),.027,rubber,6)
                rod((.41,-5.828,1.01),(.923,-5.493,1.232),.028,dark,6)
                for t in (.13,.72):
                    x=1.939
                    sideplate([(-1.751+t,-.542),(-1.622+t,-.542),(-1.479+t,-.894),(-1.605+t,-.894)],x,.025,flightWhite)
                for k in range(2):
                    p=V((.07,10.9,.956))
                    rod((.096,9.587+k*.378,1.355),(1.813,11.398,1.214),.031,maritime,6)
            label('SAR',(.196*side,13.079,2.809),.652,.286,flightWhite,Y*side,Z,font=1)
            label('R  0'+str(idx),(.919*side,4.812,.488),1.218,.297,flightWhite,Y*side,Z,font=2)
