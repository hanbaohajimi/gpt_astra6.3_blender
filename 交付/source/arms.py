# Each assembly uses its pin centres as the local axis of the rigid drives.
drains=[]
def drain(p,intensity=1):
    drains.append((globalp(p),intensity))
with space(turn):
    for side in sides():
        with space(mirror(side)):
            st=tag(side)
            shoulder=V((12.79,.31,49.02))
            elbow=V((15.416,.418,37.39)) if side<0 else V((17.718,.398,38.49))
            wrist=V((16.418,-4.427,25.72)) if side<0 else V((21.91,-5.473,27.628))
            with space(along(elbow,shoulder,rot(7 if side>0 else -11)@X)):
                with group('A01  /  Humerus'+st,arms):
                    cyl((0,0,6.2),Z,1.843,9.177,dark)
                    for i in range(6):cyl((0,0,1.97+.831*i),Z,1.935,.422,steel,32)
                    for a in [-141,-105,-64,-28,4,42,80,118,158]:
                        d=V((cos(a*D),sin(a*D),0))
                        piston(2.07*d+Z*6.79,1.926*d+Z*1.084,.294 if a>0 else .323,brass if a==4 else steel)
                    curved([(-1.76,-1.3,7.36),(-2.76,-1.72,3.76),(-2.91,-.72,1.01),(-1.87,-.08,-.51)],.194,rubber)
                with paintgroup('A02  /  Upper arm laminates'+st,arms,.077):
                    shell([(4.63,0,0,2.389,2.556),(5.08,0,.057,2.7,2.84),(6.897,0,.088,2.765,2.911),(8.07,0,.072,2.533,2.682),(9.41,0,0,2.713,2.73)],navy,24,.729)
                    wrap([(5.33,0,.012,2.93,2.995,-38,143),(6.48,0,.024,3.134,3.14,-46,155),(8.29,0,.012,2.664,2.907,-57,151),(9.2,0,0,2.663,2.888,-42,154)],blue,.448,16,.683)
                    wrap([(4.447,0,0,2.566,2.667,-153,160),(4.863,0,0,2.773,2.893,-153,160)],azure,.423,24,.795)
                    wrap([(6.631,0,.042,3.182,3.156,27,114),(8.587,0,.08,2.768,2.984,31,126)],navy,.348,11,.623)
                with group('A03  /  Deck light'+st,arms,.027,2):
                    box((0,-3.05,6.408),(1.7,.47,.961),ink)
                    box((0,-3.233,6.411),(1.527,.3,.633),steel)
                    for j in [-1,0,1]:cyl((.436*j,-3.405,6.423),-Y,.138,.146,led,14)
                    for j in range(3):box((3.08-.068*j,-.16,6.946+j*.365),(.13,1.432,.185),dark,rot(-12,'Y'))
            with space(T(elbow,rot(-9 if side<0 else 18))):
                with group('A04  /  Elbow pivot'+st,arms):
                    cyl(O,X,1.96,5.235,steel,40)
                    for j in range(-3,4):cyl((j*.533,0,0),X,2.113,.282,dark,32)
                    for j in sides():disk((2.297*j,0,0),X*j,2.14,blue,12,silver)
                    for j in [-1,0,1]:piston((.875*j,-1.55,2.776),(.878*j,-3.41,-3.928),.247)
                    drain((-.148,1.91,-1.31),.8)
                if side<0:
                    with space(T((0,2.512,-.786),rot(-32,'X'))):
                        with group('A05  /  Auxiliary cowling',arms,.036,2):
                            cyl(O,Y,1.62,3.41,ink,40,1.857)
                            for i in range(16):
                                with space(T(O,rot(22.5*i,'Y'))):
                                    bar((1.626,-1.016,0),(1.92,1.6,0),.127,steel,.172)
                            for r,y in [(1.79,.34),(1.948,1.429),(1.864,1.668)]:
                                ring((0,y,0),Y,r,r-.248,.248,steel,40)
                            cyl((0,1.729,0),Y,1.59,.211,dark)
                            ring((0,1.841,0),Y,1.195,1.06,.238,brass)
                            disk((0,1.848,0),Y,.862,steel,10)
                            for j in sides():
                                disk((1.48*j,-.98,.03),X*j,.688,steel,6,brass)
                            hplate([(-1.47,-1.79),(1.47,-1.79),(1.95,.936),(.977,2.17),(-.977,2.17),(-1.95,.936)],-2.334,.34,blue)
            with space(along(wrist,elbow,rot(9 if side>0 else -11)@X)):
                forelength=(elbow-wrist).length
                with group('A06  /  Radius & ulna'+st,arms):
                    cyl((0,0,6.585),Z,1.754,11.19,steel)
                    for k in [-1,1]:
                        piston((-1.52,1.241*k,4.37),(-1.226,k*1.24,forelength-.22),.344)
                        piston((1.372,k*1.302,8.01),(1.127,k*1.09,.49),.269)
                    for j in range(6):cyl((0,0,.21+j*.524),Z,1.923,.316,dark if j%2 else steel)
                    for k in range(4):cyl((0,0,7.773+k*.79),Z,2.224,.365,dark)
                    for a in [-1,1]:
                        curved([(-1.65,a,.32),(-2.92,1.627*a,5.33),(-2.58,1.31*a,8.94),(-1.648,.87*a,11.68)],.155,rubber)
                with paintgroup('A07  /  Vambrace'+st,arms,.064):
                    wrap([(1.16,0,0,2.311,2.299,-112,195),(2.193,0,0,2.514,2.433,-122,213),(5.31,0,0,2.911,2.932,-104,212),(8.632,0,0,3.206,3.211,-64,214),(10.36,0,0,3.073,3.094,-16,181)],navy,.544,23,.723)
                    wrap([(1.962,0,0,2.61,2.612,-113,23),(3.604,0,0,2.881,2.875,-119,27),(5.664,0,0,3.14,3.094,-101,27),(7.887,0,0,3.36,3.363,-66,21),(9.765,0,0,3.463,3.275,-17,19)],blue,.507,15,.702)
                    wrap([(1.458,0,0,2.417,2.548,24,153),(3.12,.093,0,2.759,2.781,16,164),(7.926,.057,0,3.44,3.427,12,159),(10.414,.126,0,3.463,3.519,16,167),(12.22,.096,0,3.294,3.146,36,157),(14.98,.073,.545,3.119,2.246,60,133),(15.692,.043,.742,2.992,1.621,77,104)],blue,.597,16,.646)
                    wrap([(1.87,.049,0,2.486,2.62,53,117),(4.782,.111,0,3.14,3.2,41,131),(9.777,.09,0,3.675,3.57,37,139),(12.176,.115,0,3.534,3.215,46,132),(14.802,.143,.53,3.199,2.34,72,108)],navy,.431,10,.693)
                    wrap([(.716,0,0,2.131,2.228,-121,197),(1.151,0,0,2.431,2.394,-133,215),(1.77,0,0,2.44,2.479,-135,213)],ink,.47,22,.732)
                with group('A08  /  Rescue stripes'+st,arms):
                    for a,b,m in [(-2,6,red),(6.54,13.5,white)]:
                        wrap([(1.977,0,0,2.697,2.687,a-39,b-39),(3.602,0,0,2.99,2.963,a-44,b-44),(5.663,0,0,3.26,3.18,a-59,b-59),(7.856,0,0,3.488,3.453,a-57,b-57),(9.7,0,0,3.534,3.37,a-14,b-14)],m,.155,6,.702)
                    for k in [-1,0,1]:
                        tube([(2.786,k*.52,3.177),(3.251,k*.569,5.023),(3.817,k*.686,9.592),(3.634,k*.664,12.363),(3.354,.39+k*.461,14.16)],.071 if k else .131,dark)
                    for k in range(5):
                        box((3.616,-1.148,7.566+.416*k),(.178,.71,.16),steel,rot(29,'X')@rot(6,'Y'))
                    if side<0:
                        cyl((3.72,-1.23,10.538),X,.284,.248,steel)
                        cyl((3.837,-1.23,10.538),X,.193,.167,green)
                    for j in range(3):drain((.8-j*1.56,-2.02,1.067),.41)

            # Hands, local -Y is palm, thumb lies on +X
            handaxis=rot(-16 if side<0 else -22,'Y')@rot(-16 if side<0 else -23,'X')@rot(-39 if side<0 else -103)
            with space(T(wrist,handaxis)):
                with group('A09  /  Carpus'+st,arms,.042):
                    cyl((0,0,-.21),Z,1.738,1.489,dark)
                    for j in range(3):cyl((0,0,.12-.38*j),Z,1.893,.17,steel,32)
                    cyl((0,0,-.965),X,1.01,3.64,steel,28)
                    for j in sides():disk((1.736*j,0,-.965),X*j,.973,navy,6)
                    shell([(-4.247,0,0,2.188,1.096),(-3.833,0,0,2.484,1.24),(-2.553,0,0,2.389,1.317),(-1.415,0,0,1.953,1.168)],ink,16,.493)
                with paintgroup('A10  /  Metacarpal guards'+st,arms,.058):
                    for j in range(4):
                        x=(j-1.5)*1.181
                        with space(T((x,0,-3.048),rot(-4*(j-1.5),'Y'))):
                            sideplate([(.65,1.184),(1.449,1.052),(1.603,.57),(1.586,-1.144),(1.289,-1.662),(.688,-1.869)],-.542,1.084,blue if j%2 else navy)
                            box((0,1.567,-.319),(.813,.199,1.544),blue)
                    for j in [-1,1]:
                        box((1.074*j,-1.243,-2.369),(1.866,.596,1.47),navy,rot(-13*j,'Y'))
                        box((1.116*j,-1.175,-3.756),(1.962,.593,.786),blue,rot(5*j,'Y'))
                with group('A11  /  Palm relief'+st,arms):
                    disk((0,-1.469,-2.977),-Y,.793,ink,8,brass)
                    for j in range(4):
                        x=(j-1.5)*1.166
                        for k in range(3):box((x,1.721,-3.84+k*.28),(.657,.099,.105),steel)
                        screw((x,1.693,-2.934),Y,.09)
                    for j in sides():
                        curved([(j*1.298,-1.166,-1.097),(j*2.631,-1.661,-2.27),(j*2.242,-1.089,-3.55),(j*1.829,-1.143,-4.38)],.119,rubber)
                def phalanx(a,b,w,clad=False):
                    # initial axes are local lateral hinge, longitudinal carrier, phalanx above
                    d=V(a)-V(b);l=d.length
                    with space(T(a,basis(d,X))):
                        if not clad:
                            cyl(O,X,w*.502,w*1.045,dark,16)
                            for j in sides():
                                cyl((j*w*.505,0,0),X,w*.37,w*.128,steel,12)
                                cyl((j*w*.583,0,0),X,w*.213,w*.047,brass,8)
                            box((0,0,-l*.476),(w*.803,w*.72,l*.922),steel)
                            for k in [-1,0,1]:
                                box((0,-w*.414,-l*.5+k*l*.156),(w*.821,.142,.127),dark)
                        else:
                            sideplate([(-.092,-.151),(.334,.132),(.595,.028),(.69,-l*.612),(.421,-l+.154),(-.106,-l+.152)],-w*.48,w*.96,blue)
                            box((0,.642,-l*.34),(w*.688,.193,l*.436),navy)
                paths=[]
                for j,(sc,spread) in enumerate(zip([.794,1.01,1.052,.967],[-12,-4,4,11])):
                    p=V(((j-1.5)*1.19,.02,-4.336+.106*abs(j-1.8)))
                    path=[p];total=0
                    for i,l in enumerate([1.721,1.45,1.038]):
                        total=([12-j*4,23-j*2,36-j*2][i] if side<0 else [67+2*j,151+2*j,227][i])
                        p=p+rot(-spread if side<0 else 0,'Y')@rot(-total,'X')@(-Z)*l*sc
                        path.append(p)
                    paths.append(path)
                    if side<0:drain(p,.58)
                    else:drain(path[1],.536)
                if side<0:
                    paths.append([V(p) for p in [(1.86,-.52,-2.04),(2.843,-.992,-2.32),(3.81,-1.778,-3.379),(4.22,-2.531,-4.428)]])
                else:
                    paths.append([V(p) for p in [(1.857,-.423,-1.955),(2.525,-1.793,-2.159),(1.6,-2.691,-3.158),(.174,-2.884,-3.557)]])
                with group('A12  /  Phalanges • 15 hinges'+st,arms):
                    for i,path in enumerate(paths):
                        for j,(a,b) in enumerate(zip(path,path[1:])):phalanx(a,b,(1.176 if i==4 else .959)*(1-.091*j))
                        ball(path[-1],.367,steel,14,7)
                with paintgroup('A13  /  Digit caps'+st,arms,.046,2):
                    for i,path in enumerate(paths):
                        for j,(a,b) in enumerate(zip(path,path[1:])):phalanx(a,b,(1.176 if i==4 else .959)*(1-.091*j),True)
            if side>0:
                # Static decorative silhouette for the left wrist
                with space(T(wrist+V((2.293,-.72,-.293)),rot(-23,'Y')@rot(-12,'X')@rot(-19))):
                    with paintgroup('F01  /  Painted cuff',prop,.077):
                        shell([(-1.368,0,0,1.251,1.046),(-.412,0,0,1.893,1.334),(3.164,0,.32,2.034,1.481),(5.254,0,.763,1.841,1.164),(6.72,-.427,.712,1.057,.82)],blue,16,.551)
                        plate([(-1.356,3.74),(-1.396,.335),(-.682,-1.601),(.542,-1.618),(1.263,.696),(1.467,4.578),(.42,5.974),(-.587,5.371)],-1.214,.836,navy)
                    with group('F02  /  Identification',prop):
                        label('07',(0,-1.26,1.442),1.357,1.181,white)
                        for i in range(3):box((0,-1.283,2.58+i*.316),(1.52,.125,.128),red if i==1 else white)
                    with group('F03  /  Silver fin',prop,.047,2):
                        plate([(-1.22,.52),(1.22,.52),(1.18,-24.169),(.752,-25.444),(0,-27.88),(-1.044,-25.671),(-1.204,-24.322)],-.428,.856,steel)
                        for sign in sides():
                            with space(mirror(sign)):
                                plate([(.895,-.705),(1.31,-.704),(1.231,-24.688),(0,-27.965),(.458,-24.501)],-.495,.99,steel)
                                for j in range(30):
                                    z=-1.346-j*.79
                                    plate([(1.196,z),(1.679,z-.043),(1.683,z-.56),(1.193,z-.698)],-.412,.824,edge if j%3 else steel)
                        for j in range(29):
                            z=-1.25-j*.836
                            plate([(-.757,z),(.756,z),(.704,z-.585),(0,z-.819),(-.736,z-.596)],-.514,1.024,ink if j%3 else dark)
                            cyl((0,0,z-.39),Y,.206,1.118,brass,12)
                    drain((0,0,-27.948),1.04)
                    info('Prop endpoint',globalp((0,0,-27.948)))
