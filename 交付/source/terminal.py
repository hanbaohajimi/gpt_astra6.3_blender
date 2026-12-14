# Maritime details. Separate randomness keeps the master layout fixed.
def marinePlate(m,mid,bleach,rows):
    g=Graph(m.node_tree)
    a=g.math;v=g.vec
    co=g.n('ShaderNodeTexCoord').outputs['Object']
    x,y,z=g.sep(co)
    rain=g.noise(v('MULTIPLY',co,(2.473,1.874,.173)),1,4,.667,.12)
    mottling=g.noise(co,.321,4,.638)
    tooth=g.noise(v('MULTIPLY',co,(.81,.88,2.81)),3.31,3,.546,.38)
    stain=g.ramp(rain,[(.367,0),(.491,.079),(.643,.347),(.718,.97)])
    paint=g.mix(a('MULTIPLY_ADD',mottling,1.63,-.137),mid,bleach)
    paint=g.mix(a('MULTIPLY',stain,.441),paint,(.118,.041,.017))
    coaming=a('FRACT',a('MULTIPLY',z,1/rows))
    along=a('FRACT',a('MULTIPLY_ADD',x,.094,a('MULTIPLY',a('FLOOR',a('MULTIPLY',z,1/rows)),.437)))
    plate=a('MINIMUM',a('MINIMUM',coaming,a('SUBTRACT',1,coaming)),a('MULTIPLY',a('MINIMUM',along,a('SUBTRACT',1,along)),3.73))
    seam=g.ramp(plate,[(0,.91),(.004,.43),(.014,0)])
    paint=g.mix(a('MULTIPLY',seam,.47),paint,(.006,.013,.016))
    height=a('SUBTRACT',a('MULTIPLY_ADD',mottling,3.14,a('MULTIPLY',tooth,.453)),seam)
    rough=a('MULTIPLY_ADD',rain,.284,.159)
    normal=g.bump(height,.454,.043)
    g.out(g.bs(paint,.51,rough,.323,normal))
marinePlate(hull,(.011,.024,.036),(.05,.082,.098),2.31)
marinePlate(liner,(.081,.008,.003),(.284,.033,.008),2.22)
marinePlate(craneRed,(.224,.012,.009),(.591,.084,.036),3.1)
marinePlate(craneBlue,(.011,.062,.061),(.041,.211,.231),3.53)
# Freighter. Forecastle combings, vents, draft marks, decks and mooring lines.
def nearBow(x):
    for a,b in zip(hullstations,hullstations[1:]):
        if a[0]<=x<=b[0]:
            return V(mix(V(a),V(b),(x-a[0])/(b[0]-a[0])))
    return V(hullstations[-1])
with group('808   /   Forecastle services',ship,.022,2,parent=vessel):
    for sg1 in sides():
        for xx in [111.73,128.483,140.73]:
            x,w,h=nearBow(xx)
            yy=w-1.862
            cyl((x,sg1*yy,h+.336),Z,.615,1.362,highway,12)
            cyl((x,sg1*yy,h+1.02),Z,.722,.251,salt,12)
            cyl((x,sg1*yy,h+1.165),Z,.459,.109,warning,12)
            box((x,sg1*(w+.174),h-.434),(1.456,.746,.58),highway)
            box((x,sg1*(w+.512),h-.48),(1.073,.167,.266),sodium)
        for xx in [105.8,123.07,132.3,139.2]:
            x,w,h=nearBow(xx)
            for j in range(2):
                y=sg1*(w-4.8-j*.84)
                cyl((x+j*.8,y,h+.983),Z,.236,2.168,salt,12)
                cyl((x+j*.8,y,h+2.061),Z,.379,.297,warning,12)
                cyl((x+j*.8,y,h+1.953),Z,.416,.073,dark,12)
        # Non-slip access strip and crossing cleats
        for snap in range(8):
            x,w,h=nearBow(98+snap*4.848)
            x1,w1,h1=nearBow(x+4.864)
            bar((x,(w-2.327)*sg1,h+.084),(x1,(w1-2.327)*sg1,h1+.084),.173,warning,.064)
        # Paired fairleads outside the last rub rail
        for xx in [130.9,135.1]:
            x,w,h=nearBow(xx)
            d=V((.349,sg1,-.092)).normalized()
            p=V((x,sg1*w*.991,h-1.844))
            cyl(p,d,.914,.467,rubber,24)
            ring(p+d*.232,d,.994,.766,.232,highway,24)
            ring(p+d*.376,d,.791,.709,.108,steel,24)
        # Draft ladder and freeboard gauge
        x=139.7
        for j in range(16):
            z=1.213+j*.523
            _,w,h=nearBow(x)
            w*=.94+.06*(z-2.881)/(h-2.881)
            box((x,(w+.188)*sg1,z),(.67 if j%2==0 else .389,.134,.131),salt,rot(-sg1*32))
        for k in range(4):
            _,w,h=nearBow(105.351)
            r=1.129-.194*k
            box((105.351,sg1*(w-.32+.133*k),6.614+k*1.713),(1.846,.347,.412),rubber)
            box((105.351,sg1*(w-.173+.133*k),6.614+k*1.713),(1.434,.043,.227),steel)
        for y in [1.61,4.32]:
            a=V((112.47,sg1*y,13.232));b=V((133.363,sg1*y,13.982))
            rod(a,b,.187,steel,10)
            for x in (115,121,127,130):
                _,w,h=nearBow(x)
                box((x,sg1*y,h+.337),(.33,.728,.56),highway)
    for i in range(4):
        p=V((120+(i-1.5)*3.361,0,14.626))
        box(p,(2.855,2.64,.393),highway)
        box(p+Z*.271,(2.671,2.357,.167),craneIvory)
        for y in (-.637,.637):box(p+V((0,y,.389)),(2.371,.079,.079),dark)
    # Train of low coamings and open hold ribs
    for xx in (26.16,65.54,93.08):
        for y in (-15.635,15.635):box((xx,y,12.769),(12.877,.354,1.17),liner)
        for j in range(9):
            box((xx,(j-4)*3.349,12.506),(11.386,3.259,.474),hull)
            for k in (-1.36,1.36):box((xx,(j-4)*3.349+k,12.813),(11.45,.107,.17),highway)
    for xx in [89.421,119.836,126.876]:
        for j in [-1,1]:
            z=nearBow(xx).z
            cyl((xx,j*11.72,z+1.172),Z,.071,2.433,steel,8)
            box((xx,j*11.72,z+2.463),(.532,.533,.217),sodium if j<0 else flood)
with group('Q07  /  Mooring lines',yard):
    for y in (-31.42,-62.22,-252.54,-312.71):
        for k in [-1,1]:
            v0=V((y,53.672,12.87 if y<-50 else 14.273));v1=V((round((y+k*12.417)/16.24)*16.24,61.32,4.71))
            tube([mix(v0,v1,j/12)-Z*(1.33*sin(j*pi/12)) for j in range(13)],.107,wiremat,8)
# Parallel crane service galleries, hydraulic lines, zig-zag access stair railings, cable festoons
for idx,xx in enumerate([-116,-52,103]):
    gcol=next(a for a in gantry.children if a.name.endswith(str(idx+6)))
    with group('G03   /   Maintenance galleries',gcol):
        with space(T((xx,0,0))):
            for side in sides():
                with space(mirror(side)):
                    for yy in [67.25,94.71]:
                        for z,w in [(9.27,13.23),(19.81,11.802),(28.29,10.43)]:
                            box((w,yy,z),(5.184,4.91,.204),highway)
                            for y0 in (-2.35,2.35):
                                for h in [.486,1.07]:
                                    bar((w-2.49,yy+y0,z+h),(w+2.49,yy+y0,z+h),.071,craneIvory)
                                for x0 in (-2.49,0,2.49):
                                    bar((w+x0,yy+y0,z),(w+x0,yy+y0,z+1.07),.079,craneIvory)
                        for i in range(2):
                            bar((14.171+.42*i,yy-1.491,9.431),(11.819+.42*i,yy-1.49,27.837),.111,steel)
                        for i in range(23):
                            f=i/22
                            bar((14.16-2.356*f,yy-1.568,9.471+18.251*f),(14.631-2.356*f,yy-1.568,9.471+18.251*f),.062,highway)
                    for iy in range(13,128,6):
                        y0=iy+2.719
                        bar((4.489,iy,50.587),(4.521,iy+5.678,50.587),.066,steel)
                        box((4.642,y0,49.16),(.107,.413,1.95),craneIvory)
                        box((4.607,y0,48.246),(.191,.623,.189),highway)
                        span=(.945 if iy>59 else .659)
                        for delta in (0,.223):
                            tube([(4.793,iy+5.955*u/9,49.788-span*sin(pi*u/9)-delta) for u in range(10)],.049,wiremat,6)
                        if (iy+5)%12==0:box((4.721,y0,50.456),(.281,.411,.253),command)
                    for x0 in (3.13,4.367):
                        rod((x0,71.566,72.457),(x0,11.374,50.512),.054,steel,6)
                    for k in range(6):
                        box((3.676,70.856,69.064-.524*k),(1.612,.416,.252),craneIvory)
                    rod((3.762,72.758,72.86),(3.733,72.748,76.639),.062,highway,8)
                    box((3.708,72.633,75.893),(.267,1.029,.343),craneIvory)
                    # Cab frame, handrails and servicing lamps
                    box((3.82,66.17,42.299),(4.73,4.639,.223),highway)
                    for y0 in (63.963,68.37):
                        bar((1.54,y0,43.351),(6.131,y0,43.351),.081,warning)
                        for x0 in (1.58,3.786,6.103):bar((x0,y0,42.343),(x0,y0,43.355),.071,warning)
                    box((3.819,63.883,42.14),(1.52,.484,.209),command)
            for k in range(11,116,6):
                bar((-3.099,k,49.512),(3.099,k+5.427,49.496),.166,highway)
            for y0 in [65.686,92.967]:
                for z in (27.385,28.186):bar((-11.82,y0,z),(11.82,y0,z),.087,craneIvory)
                for k in range(-5,6):bar((k*2.32,y0,27.031),(k*2.32,y0,28.173),.089,craneIvory)
                for k in range(-4,5):box((k*2.579,y0,24.117),(1.181,.342,.361),sodium if (k+idx)%3 else flood)
            for k in range(11,125,14):
                box((0,k,49.73),(.896,.973,.548),highway)
                box((0,k,50.024),(.699,.539,.175),command)

# Break up the skyline with separate industrial, residential and deep skyline layers.
def cityline():
    rand=random.Random(80412)
    uniform=rand.uniform
    lamps=winmats+[glow('City  •  warm interior',(1,.738,.452),4.53),glow('City  •  overcast',(.217,.553,.749),1.91),glow('City  •  turbine hall',(1,.507,.134),6.23)]
    roof=basic('Horizon    /   Roofing',(.021,.037,.051),.321,.461)
    # Unlit gaps alternate with small groups of brighter office bands.
    with group('Q08  /  Three banks of lights',city):
        for j,y0 in enumerate((363,453,571)):
            x=-541+uniform(-12,25)
            while x<541:
                w=uniform(12.72,32.6)
                depth=uniform(13.37,29.7)
                x+=w*.5+uniform(1.33,9.95)
                y=y0+uniform(-18,18)
                step=uniform(3.17,4.28)
                count=int(uniform(5.2,15.4)*(1+.427*j))
                if j==2 and rand.random()<.13:count+=rand.randint(4,9)
                h=3.87+count*step
                kind=rand.randint(0,4)
                bmat=[harbor,roof,dusk,highway,dusk][kind]
                box((x,y,h*.5-3),(w,depth,h+6),bmat)
                if kind==1 or kind==3:
                    for side in sides():
                        box((x+(w*.5-.887)*side,y-depth*.46,h*.5),(1.917,depth*.187,h+1.268),roof)
                box((x,y,h+.421),(w+.365,depth+.374,.883),roof)
                roofH=h+.876
                for _ in range(rand.randint(1,3)):
                    dx=uniform(-.185,.185)*w
                    r=uniform(1.14,3.641)*(2.6 if kind==3 else 1)
                    box((x+dx,y,roofH+.5*r),(w*uniform(.274,.527),depth*uniform(.516,.789),r),harbor)
                    roofH+=r*.483
                if h>52 and rand.random()<.693:
                    pole=uniform(4.743,15.911)
                    rod((x,y,h),(x,y,roofH+pole),.189,highway,8,.098)
                    cyl((x,y,roofH+pole),Z,.362,.716,flashlight,8)
                if kind==3 and rand.random()<.4:
                    for dx in [-1,1]:
                        box((x+dx*w*.496,y-depth*.417,h*.591),(.316,.419,h*.799),winmats[3])
                cols=rand.randint(4,8)
                pitch=(w-3.17)/cols
                groupWidth=rand.choice([1,1,1,2])
                for k in range(1,count):
                    if rand.random()<.24:continue
                    z=3.67+step*(k+.073)
                    front=y-depth*.5-.087
                    lamp=rand.choice(lamps)
                    if k%7==0 or k==count-1:
                        box((x,front+.083,z+step*.431),(w+.341,.36,.483),highway)
                    if kind in (0,3) and rand.random()<.44:
                        wid=uniform(.25,.8)
                        box((x+uniform(-.1,.1)*w,front,z),(w*wid,.252,.386 if kind==0 else .729),lamp)
                    else:
                        for col in range(0,cols-groupWidth+1,groupWidth):
                            if rand.random()<.485:continue
                            height=uniform(.85,1.527)
                            width=pitch*(groupWidth-.347)
                            centre=x+(col+.5*groupWidth-cols*.5)*pitch
                            box((centre,front,z),(width,.223,height),lamp if rand.random()<.758 else rand.choice(lamps))
                            if width>3.37:box((centre,front-.142,z),(.281,.234,height+.187),roof)
                    if kind in (2,4) and rand.random()<.813:
                        sign=-1 if x>0 else 1
                        box((x+sign*(w*.5+.061),y-depth*.193,z),(.281,uniform(.117,.456)*depth,.885),lamp)
                x+=.5*w
    # Power house, unlit tanks, service stacks and gantries
    with group('Q09  /  Service district',city):
        for x0 in [-352,-264,-162,144,291,345]:
            y=uniform(259,298)
            for i in range(3):
                x=x0-16+i*15.23
                h=uniform(12,21)
                cyl((x,y,4+h*.5),Z,6.91,h,craneIvory if i==0 else dusk,23)
                cyl((x,y,4+h),Z,7.116,1.731,roof,23,3.01)
                cyl((x,y,4+h+1.488),Z,1.341,1.69,steel,12)
                for z in (5.03,3.617+h):cyl((x,y,z),Z,7.031,.275,highway,23)
                for j in range(11):
                    box((x,y-6.955,h*j/11+4.73),(.801,.38,.186),steel)
                box((x+3.308,y-6.691,h+2.786),(.811,.677,.823),sodium)
            h=uniform(38.1,68.2)
            for i in range(2):
                x=x0+(i-.5)*8.812
                ht=h-i*4.013
                cyl((x,y+31,2+ht*.5),Z,2.694,ht,dusk,18,1.027)
                for k in range(4):
                    cyl((x,y+31,ht-2.95*k),Z,1.189+k*.097,2.713,craneIvory if k%2 else liner,18)
                cyl((x,y+31,ht+.761),Z,1.807,.397,highway,18)
                ball((x,y+30,ht+1.316),.369,flashlight,8,6)
            bar((x0-23,y-10,11.67),(x0+23,y-10,11.67),.993,highway)
            for k in range(-4,5):
                box((x0+k*5.692,y-10,7.837),(.469,.469,7.85),highway)
                box((x0+k*5.692,y-10.76,10.88),(1.348,.682,.548),lamps[6])
    # Light constellations offshore, including a small breakwater beacon
    with group('Q10  /  Outer roads',city):
        for x0,y,w,h in [(194,-432,125,11),(-186,-361,86,8),(-325,-404,144,11),(41,-571,196,12),(-459,-232,82,7.4)]:
            hplate([(x0-w/2,y-7),(x0+w*.425,y-7),(x0+w*.5,y),(x0+w*.364,y+7),(x0-w/2,y+7)],-3,h+3,harbor)
            for i in range(14):
                box((x0-w*.468+i*w*.064,y+6.13,h+.62),(1.45,1.563,.974),lamps[(i%3)+3])
            box((x0-w*.281,y,h+4),(w*.15,12,8),roof)
            for j in range(2):box((x0-w*.281,y+6.126,h+3.55+j*3.589),(w*.123,.452,.813),glimmer)
            rod((x0-w*.317,y,h),(x0-w*.317,y,h+19),.43,highway)
            ball((x0-w*.317,y,h+19),.691,flashlight,8,5)
        for x,y in [(-139,-335),(247,-241)]:
            cyl((x,y,3),Z,8.9,11.7,harbor,12,5.71)
            cyl((x,y,17),Z,3.56,18.67,craneIvory,16,1.987)
            cyl((x,y,19.2),Z,2.889,5.32,liner,16,2.483)
            cyl((x,y,26.7),Z,3.249,.839,highway,16)
            cyl((x,y,28.34),Z,1.67,2.9,command,12)
            cyl((x,y,30.16),Z,2.424,1.1,liner,12,.566)
            ball((x,y,31.01),.42,redl,9,6)
cityline()
