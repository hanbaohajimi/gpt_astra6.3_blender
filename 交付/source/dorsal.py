with space(turn):
    # Flared neck guard. Positive Y setback, concave bowl faces pilot.
    cowl=[(48.83,1.12,4.65,1.04),(50.9,1.65,4.34,1.41),(53.31,2.67,3.77,1.77),(55.56,3.29,3.03,1.97),(57.89,3.7,2.52,2.22),(58.91,3.86,2.42,2.42)]
    def nape(u,v,h=0):
        z,w,y,d=interp(cowl,v)
        return V((u*w,y+d*(1-u*u)+h,z+.391*(1-u*u)*(v/5)**3))
    with paintgroup('B01  /  Breakwater',back,.056):
        solid(lambda u,v,k:nape(2*u-1,v*5,-.69*k),32,10,navy)
        for i in [-1,1]:
            for a,b in [(1.4,2.76),(2.8,4.13),(4.17,4.82)]:
                solid(lambda u,v,k:nape(i*mix(.077,.963,u),mix(a,b,v),.149-.23*k),12,5,blue)
                solid(lambda u,v,k:nape(i*mix(.106,.966,u),mix(a,b,v),-.77+.186*k),12,5,ink if a<2 else navy)
        solid(lambda u,v,k:nape(2*u-1,4.85+v*.168,.203-1.08*k),36,2,azure)
    with group('B02  /  Survey stripe',back):
        for x1,x2,m in [(-.047,.047,red),(-.094,-.052,white),(.052,.094,white)]:
            solid(lambda u,v,k:nape(mix(x1,x2,u),v*5,.246-.35*k),3,24,m)
        tube([nape(mix(-1,1,i/28),5,-.42)+Z*.03 for i in range(29)],.043,red)
        for side in sides():
            p=nape(side*.93,4.771,-.221)
            cyl(p,Z,.272,.657,dark)
            ball(p+.32*Z,.212,green if side==-1 else redl)
            cyl(p+.08*Z,Z,.274,.106,silver)
            for a in (2.97,3.97,4.36):
                for u in (.18,.9):screw(nape(side*u,a,.151),(side*u,1,0),.056)
    # Backswept stabilisers. Span 28.7 m, with a folded leading edge
    stations=[(1.26,3.48,6.38,48.42,1.21),(2.21,3.31,7.03,50.06,.86),(3.49,2.21,7.18,52.87,.37),(4.69,1.03,6.65,54.89,.21),(6.15,.08,5.96,56.41,-.08),(7.49,-.63,5.41,57.02,-.27),(9.04,-.93,5.08,57.09,-.42),(10.77,-1.04,4.81,56.88,-.56),(12.34,-1.21,4.37,56.43,-.69),(14.35,-1.21,3.36,55.84,-.81)]
    def foil(u,v,h=0):
        x,y0,y1,z,dz=interp(stations,u)
        return V((x-.47*v*sin(pi*u/9),mix(y0,y1,v),z+dz*v+.472*v*(1-v)+h))
    for side in sides():
        with space(mirror(side)):
            with paintgroup('B03  /  Tidal fin'+tag(side),back,.057):
                for a,b in [(.03,3.97),(4.01,6.975),(7.025,9)]:
                    solid(lambda u,v,k:foil(mix(a,b,u),.059+.924*v,-k*.45),12,8,blue)
                for a,b,h in [(0,.123,.96),(.93,1.01,.8)]:
                    solid(lambda u,v,k:foil(9*u,mix(a,b,v),.139-k*h),36,3,azure)
                for a in [2.54,4,7,8.83]:
                    solid(lambda u,v,k:foil(a-.092+.18*u,v,.061-.654*k),2,8,navy)
                for a,b in [(.21,2.37),(2.42,3.17)]:
                    solid(lambda u,v,k:foil(mix(a,b,u),mix(.39,1.08,v),.22-.923*k),9,4,navy)
            with group('B04  /  Fin tip'+tag(side),back):
                tube([foil(t*.25,.16,-.455) for t in range(8,37)],.057,silver)
                tube([foil(t*.25,.04,-.37) for t in range(0,37)],.05,dark)
                for j in range(8):
                    p=foil(1.6+j,.1,.074);screw(p,(-.61 if j<3 else 0,0,1),.078)
                p=foil(8.955,.096,-.32);ball(p,(.21,.32,.168),led,16,8)
                for i in range(8):
                    bar(foil(2.12+i*.39,.13,-.48),foil(2.12+i*.39,.91,-.48),.084,steel)
            with paintgroup('B05  /  Scapular shields'+tag(side),back,.077):
                wrap([(40.09,0,.2,6.71,5.32,97,153),(41.721,0,.12,7.32,5.41,102,158),(44.43,0,.12,8.64,5.74,99,155),(47.44,0,.12,9.27,5.76,88,162),(49.54,0,.32,8.86,5.36,95,164),(51.66,0,.32,6.8,4.84,94,150)],blue,.81,16,.84)
                # Three-sided outer collar around the heat sink, in relief
                plate([(3.63,48.72),(6.09,49.55),(8.45,48.27),(8.23,46.18),(7.36,44.86),(6.92,42.91),(6.48,41.06),(5.11,39.89),(3.69,40.12),(4.16,41.11),(5.17,41.82),(6.13,46.81),(5.22,47.72)],4.15,1.35,navy)
                plate([(5.49,47.94),(6.36,48.97),(7.99,48.19),(7.77,46.25),(6.851,44.49),(6.22,41.83),(5.31,41.52),(5.72,44.38),(6.42,46.94)],5.42,.296,blue)
                plate([(.99,49.06),(1.47,52.39),(2.51,54.21),(4.86,54.95),(4.17,52.21),(4.24,50.24),(3.73,49.02),(2.07,48.08)],4.76,1.86,blue)
            with group('B06  /  Field clamps'+tag(side),back,.039):
                for j in range(3):
                    box((1.89+.33*j,6.651,49.27+.903*j),(2.17,.46,.461),steel,rot(-4,'Y'))
                    screw((2.56+.39*j,6.93,49.36+.9*j),Y,.146)
                for k in range(3):screw((6.76+.37*k,5.722,45.74+.82*k),Y,.119)
                for k in range(3):
                    box((5.92+.13*k,5.78,42.27+.38*k),(.544,.092,.126),white if k!=1 else red,rot(9,'Y'))
            with space(T((3.54,5.54,44.02),rot(10,'Y'))):
                with group('B07  /  Cooler casing'+tag(side),back,.052):
                    for r,y,mat in [(1.64,.07,steel),(1.5,.19,dark),(1.39,.24,brass),(1.304,.285,rubber)]:
                        # stadium profile
                        pts=[(r*cos(a*D),r*sin(a*D)+2.19) for a in range(0,181,10)]+[(r*cos(a*D),r*sin(a*D)-2.19) for a in range(180,361,10)]
                        plate(pts,y-.87,.88,mat)
                with group('B08  /  Bronze louvres'+tag(side),back,.024,2):
                    for j in range(-8,9):
                        z=j*.383
                        w=2*sqrt(max(.15,1.255**2-max(0,abs(z)-2.19)**2))
                        box((0,.475,z),(w,.47,.127),brass,rot(22,'X'))
                        box((0,.704,z+.092),(w*.924,.058,.055),steel,rot(22,'X'))
                    for j in [-1,1]:
                        box((1.21*j,.531,0),(.115,.231,4.546),steel)
                        for z in [-1.9,0,1.9]:screw((1.386*j,.322,z),Y,.094)
            with group('B09  /  Nerve bundles'+tag(side),back):
                for j in range(3):
                    curved([(1.12+j*.306,3.47,34.7),(1.29+j*.35,5.44,38),(1.45+j*.482,4.58,44),(1.74+j*.541,4.83,48.4)],.173,brass if j==1 else rubber)
                piston((2.56,3.71,35.54),(4.64,4.13,42.57),.477)
                for j in range(3):
                    x=7.74-.31*j
                    disk((x,3.75,47.3-1.38*j),Y,.694,ink,6)
            with paintgroup('B10  /  Kidney plates'+tag(side),back,.066):
                for j in range(2):
                    wrap([(35.22+2.24*j,0,.14,5.41+.35*j,4.71+.36*j,100,160),(36.94+2.24*j,0,.14,5.66+.35*j,4.86+.36*j,98,163),(37.26+2.24*j,0,.14,5.46+.35*j,4.73+.36*j,96,162)],blue if j==0 else navy,.58,16,.77)
    with group('B11  /  Vertebral column',back,.066):
        for j in range(12):
            t=j/11
            z=34.68+j*1.33;y=4.58+t*1.14;w=.85+.59*t
            cyl((0,y,z),Z,w*.91,1.43,dark,16)
            plate([(-w,z+.52),(-w*.9,z-.03),(0,z-.78),(w*.9,z-.03),(w,z+.52),(.45*w,z+.76),(-.45*w,z+.76)],y-.73,1.71,steel if j%3 else ink)
            plate([(-.39,z+.58),(.39,z+.58),(.32,z-.11),(0,z-.43),(-.32,z-.11)],y+.89,.33,navy)
            cyl((0,y+.57,z+.12),X,.294,w*2.35,silver,16)
        box((0,6.48,50.18),(1.36,1.13,4.118),steel)
        box((0,7.03,50.18),(.77,.24,3.89),ink)
    with group('B12  /  Spine studs',back):
        for j in range(12):
            z=34.68+j*1.33;y=4.58+j/11*1.14
            screw((0,y+1.23,z+.19),Y,.132)
            for sign in sides():
                screw((sign*(.53+.37*j/11),y+.991,z+.27),Y,.104)
