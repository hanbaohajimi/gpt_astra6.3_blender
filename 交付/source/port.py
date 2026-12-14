random.seed(1613)
yard=collection('04.1   Berths 6 – 8   •   堆场',port)
ship=collection('04.2   M/V 808   •   货轮',port)
gantry=collection('04.3   Dockside gantries   •   岸桥',port)
city=collection('04.4   Across the bay   •   远城',port)
highway=basic('Quay   /   Work lights casing',(.064,.084,.094),.64,.29)
craneRed=basic('Gantry   /   Vermilion',(.56,.065,.035),.49,.299,.32)
craneIvory=basic('Gantry   /   Bone',(.503,.48,.386),.53,.296)
craneBlue=basic('Gantry   /   Petrol',(.039,.179,.196),.631,.305)
warning=basic('Terminal   /   Safety yellow',(.696,.271,.008),.36,.3)
liner=basic('Waterline   /   Oxide',(.234,.017,.011),.43,.32)
hull=basic('Hull   /   Slate',(.026,.05,.059),.56,.29,.36)
fogged=basic('Glass   /   Comms',(.008,.027,.051),.73,.124,.46)
wiremat=basic('Wire rope   /   Black',(.038,.044,.049),.63,.29)
salt=basic('Salt   /   Enamel',(.59,.614,.596),.43,.237)
sodium=glow('Terminal   /   Sodium',(1,.387,.073),20)
flood=glow('Terminal   /   Arc',(.714,.903,1),24)
command=glow('Terminal   /   Windows',(1,.711,.337),2.8)
glimmer=glow('Terminal   /   Windows II',(.486,.698,1),2.4)
flashlight=glow('Terminal   /   Obstruction',(1,.009,.003),6,[(i+k,v) for i in range(-8,750,37) for k,v in [(0,.26),(3,22),(6,16),(10,.81),(14,.22),(35,.26)]])
concrete,g=material('Terminal   /   Rain on tarmac',(.11,.128,.144))
ws=g.n('ShaderNodeNewGeometry').outputs['Position']
st=g.noise(ws,.47,4)
r=g.ramp(st,[(.31,.117),(.498,.214),(.55,.452),(.689,.336)])
g.out(g.bs(g.mix(st,(.071,.078,.087),(.139,.166,.183)),.25,r,.33,g.bump(g.noise(ws,2.78,3),.48,.095)))
with group('Q01   /   Quay wall, fenders and bollards',yard):
    box((0,218,-4.25),(881,316,16.5),concrete)
    for i in range(-53,54):
        x=i*8.12
        box((x,59.8,2.21),(7.981,.57,3.46),concrete)
        box((x,59.36,1.79),(1.64,.81,4.55),rubber)
        box((x,59.1,1.71),(1.127,.671,4.365),highway)
        box((x,59.122,3.45),(1.94,.61,.37),warning)
        if i%2==0:
            for z,r in [(4.172,.481),(4.46,.352),(4.815,.473)]:cyl((x,61.34,z),Z,r,.35,warning,12)
            cyl((x,61.34,4.787),X,.268,1.53,dark,12)
        for j in range(3):box((x+1.36+j*2.313,59.466,3.642),(1.284,.238,.257),warning,rot(-12,'Y'))
        if i%3==0:
            for j in sides():box((x+3.88+.36*j,59.131,1.671),(.092,.152,5.132),warning)
            for j in range(11):box((x+3.88,59.026,-.94+j*.508),(.763,.138,.086),warning)
        box((x+2,59.222,3.094),(.794,.284,.215),sodium if i%4 else flood)
    for y in [61.961,64.8,96.218,104.661,126.6,150.62,174.62,198.62,222.62]:
        box((0,y,4.022),(879,.258,.038),warning)
        for k in range(-29,30):box((14.6*k,y+2.118,4.023),(6.108,.169,.045),salt)
    for y in [67.25,94.71]:box((0,y,4.074),(801,.64,.131),highway)
for k in range(-14,15):
    lamp('Berth  /  marker',(k*22.4,58.81,4.04),365,(1,.389,.082),.66,shadow=False)
# The sides and roof of a container have a folded profile, with independent locking bars
colors=[(.37,.042,.016),(.623,.154,.019),(.012,.083,.172),(.034,.159,.275),(.028,.153,.099),(.477,.493,.447),(.133,.152,.164),(.345,.087,.066)]
bins=[basic('ISO 40   /   '+str(i+1),c,.29,.422,.237) for i,c in enumerate(colors)]
templates=[]
for i,m in enumerate(bins):
    with group('ISO   /   Series %02d'%i,yard) as load:
        box((0,0,1.3),(12,2.371,2.55),m)
        for j in sides():
            with space(M.Diagonal((j,j,1,1))):
                for z in [.093,2.525]:box((0,1.198,z),(12.074,.102,.135),m)
                # folded skin with sloping webs
                solid(lambda u,v,k:(11.91*(u-.5),1.173+(.068 if round(116*u)%4 in (1,2) else 0),.135+v*2.336),116,1,m,False,True)
                for sx in [-1,1]:box((5.969*sx,1.191,1.298),(.161,.167,2.602),m)
                for yy in [-.681,.681]:
                    box((6.028,yy*.871,1.28),(.081,1.16,2.377),m)
                    box((6.09,yy,1.271),(.05,.051,2.395),steel)
                    box((6.13,yy*.8,1.027),(.04,.418,.061),salt)
                box((3.749,1.251,1.738),(1.172,.038,.271),salt)
                box((4.679,1.251,1.743),(.397,.046,.252),warning)
                for h in [1.25,1.4]:box((4.53,1.251,h),(.683,.038,.053),salt)
                label('K%02d  %03d'%(i+1,321+i*37),(-3.921,1.256,1.71),1.742,.382,salt,-X)
        for j in range(14):box((-5.418+j*.83,0,2.566),(.086,2.255,.057),m)
    templates.append(load.o.data)
    bpy.data.objects.remove(load.o,do_unlink=True)
def crate(c,p,parent=None,angle=0,index=None):
    i=random.randrange(8) if index==None else index
    o=obj('Container   /   %02d'%i,templates[i],c,parent)
    o.location=p;o.rotation_euler.z=angle*D;return o
for row in range(6):
    blk=collection('Stack   /   %02d'%(row+1),yard)
    for col in range(-10,11):
        if col in (-6,-1,4,9):continue
        x=col*13.11
        for i in range(4):
            for level in range(random.choice([2,3,4,4,4,5,5,5])):
                crate(blk,(x,110.1+row*24.012+i*2.875,4.033+2.61*level))
with group('Q02   /   Overflow',yard):
    for row in range(8):
        for col in list(range(-23,-10))+list(range(11,24)):
            if col%5==0:continue
            for i in range(4):
                for j in range(random.randint(2,5)):
                    box((col*13.1,110+row*24+i*2.88,5.36+j*2.63),(12,2.44,2.6),random.choice(bins))
for j,(x,y) in enumerate([(-12,114),(-79,146),(52,135),(118,112),(32,93),(-97,104),(134,169)]):
    with group('Q03  /  Carrier %02d'%j,yard):
        with space(T((x,y,4),rot(90 if j<4 else 0))):
            for side in sides():
                box((0,2.28*side,1.58),(10.34,1.21,1.272),warning)
                for a in [-4,-1.55,1.55,4]:
                    cyl((a,2.29*side,.956),Y,.957,1.285,rubber,12)
                    cyl((a,2.29*side,.956),Y,.46,1.322,highway,12)
                for a in [-4.473,4.473]:
                    box((a,2.28*side,6.88),(.714,.747,10.224),warning)
                    box((a,2.28*side,12.059),(.29,.36,.246),sodium)
                    bar((a,2.28*side,8.534),(a*.36,2.28*side,11.31),.29,highway)
                box((0,2.28*side,11.431),(10.76,1.168,1.343),warning)
            for k in [-3.912,0,3.912]:box((k,0,11.877),(1.886,6.02,.834),warning)
            box((4.15,2.78,10.399),(2.45,2.08,2.78),salt)
            box((4.18,2.81,10.64),(2.48,2.136,1.072),fogged)
info('Quay',len(yard.all_objects))

# Continuous quay gantries with catenary bracing and suspended spreader.
for idx,x in enumerate([-116,-52,103]):
    gan=collection('STS    %02d'%(idx+6),gantry)
    color=craneRed if idx!=1 else craneBlue
    period=36+2*idx
    keys=[(i+k,z) for i in range(-43+11*idx,750,period) for k,z in [(0,.61),(3,31.6),(6,17.33),(11,.963),(period-3,.427)]]
    signal=glow('STS   /   Obstruction %02d'%(idx+6),(1,.009,.002),6,keys)
    with space(T((x,0,0))):
        with group('G01   /   Portal',gan):
            for j in sides():
                with space(mirror(j)):
                    for y in [67.25,94.71]:
                        box((13,y,6.45),(8.466,3.491,2.693),color)
                        for i in range(6):cyl((9.58+i*1.283,y,5.065),Y,1.03,3.2,highway,16)
                        bar((13,y,7.2),(10.46,y,28.36),2.746,color,2.953)
                        bar((10.46,y,28.36),(4.412,79,48.027),2.24,color,2.859)
                        bar((13,y,8.66),(3.06,y,24.02),.867,color)
                        bar((10.266,y,29.193),(3.967,68.31,47.23),1.089,color)
                        box((13,y,7.843),(3.295,3.619,1.632),craneIvory)
                        box((11.37,y,19.115),(3,3.15,2.81),craneIvory)
                        box((11.38,y-1.628,18.996),(1.602,.2,.3),sodium)
                        box((10.41,y,27.062),(4.829,5,2.612),color)
                        box((10.41,y-2.502,26.672),(2.023,.31,.493),flood)
                    box((11.215,80.98,25.392),(2.746,33.086,2.238),color)
                    bar((13.331,68,7.32),(10.723,89.7,25.044),.869,color)
                    bar((13.331,94.11,7.32),(10.723,72,25.044),.865,color)
                    beat=3.725
                    bar((beat,68,48.5),(beat,72.343,72.514),1.798,color)
                    bar((beat,87.26,48.5),(beat,72.343,72.514),1.496,color)
                    bar((beat,70.47,62.7),(beat,79.45,62.7),.81,color)
                    for j2,y2 in enumerate([11,32.3,54,105.38,128.565]):
                        rod((beat,72.24,71.8),(beat,y2,50.064),.166 if j2%2 else .122,wiremat,8)
                        rod((beat,72.24,70.4),(beat,y2,49.85),.093,wiremat,6)
                    box((beat,71.88,72.31),(2.446,3.918,1.753),craneIvory)
                    cyl((beat,71.89,73.67),Z,.453,.884,signal,12)
                    for a,b in [(10,65),(65.2,131.36)]:
                        box((beat,(a+b)*.5,49),(1.612,b-a,2.355),color)
                        box((beat,(a+b)*.5,47.82),(2.021,b-a,.366),craneIvory)
                        box((beat+.66,(a+b)*.5,50.406),(.228,b-a,.261),craneIvory)
                        bar((beat+.94,a,51.47),(beat+.94,b,51.47),.089,craneIvory)
                        for y in range(round(a),round(b),3):box((beat+.94,y,50.91),(.09,.09,1.12),craneIvory)
                    for a in range(0,6):
                        box((beat,12+3.37*a,49.021),(1.671,1.419,2.434),craneIvory)
                    for a in range(11,131,11):
                        box((beat,a,47.26),(1.588,.988,.625),highway)
                        box((beat,a,46.928),(1.264,.953,.235),sodium if a%2 else flood)
                        box((beat,a-.48,47.04),(1.162,.23,.386),sodium if a%2 else flood)
                    box((beat,10.32,49.758),(.721,.568,.811),signal)
                    for y in [67.27,94.68]:
                        box((0,y,25.369),(22.571,2.784,2.844),color)
                        box((0,y,26.924),(23.746,3.468,.28),craneIvory)
            for a in range(10,133,5):box((0,a,49.879),(8.295,.562,.583),color)
            for a in [53,61,69]:box((0,72.466,a),(7.9,1.143,1.091),color)
            for j in sides():
                bar((-3.61*j,72.114,70.32),(3.651*j,71.988,54.11),.552,craneIvory)
            for y in [105.2,108.5,112,117.45]:
                box((0,y,52.71),(11.873,5.491,5.818),craneIvory)
                box((0,y,55.677),(12.016,5.614,.454),color)
                box((0,y-2.758,53.667),(10.762,.161,1.273),command)
            box((0,124.235,47.768),(9.866,12.334,5.164),color)
            for j in range(8):
                box((0,125.647,44.829+j*.541),(10.284,9.249,.227),highway)
            for j in range(5):
                z=28.538+j*3.942
                box((7,91.72,z),(5.39,5.537,.314),highway)
                bar((5.37,89.73,z),(8.942,93.61,z+3.964),1.37,craneIvory,.34)
                box((7,89.1,z+.298),(.487,.586,.41),sodium)
            box((3.685,68.017,44.635),(3.635,5.941,4.819),salt)
            box((3.685,67.895,44.719),(3.817,6.053,1.999),fogged)
            label('0'+str(idx+6),(0,65.821,25.664),3.006,1.992,salt,font=1)
        with group('G02   /   Hoist',gan):
            y=[36.514,30.261,49.79][idx]
            z=[31.74,34.19,19.81][idx]
            box((0,y,47.456),(11.181,6.064,2.882),color)
            box((0,y,45.813),(10.437,5.91,.831),warning)
            for j in sides():
                for k in sides():
                    rod((j*3.866,y+2.673*k,45.685),(j*5.588,y+k*1.062,z),.08,wiremat,6)
                    rod((j*4.566,y+2.673*k,45.685),(j*5.317,y+k*1.062,z),.06,steel,6)
                    box((4.623*j,y+2.994*k,46.585),(.876,.321,.491),flood)
            box((0,y,z),(12.276,2.498,.873),warning)
            for j in range(-6,7):box((j*.889,y-1.257,z),(.376,.037,.702),dark,rot(23,'Y'))
            if idx==2:crate(gan,(x,y,z-3.012),index=1)
        for yy in [14,43,63,89,124]:
            lamp('STS • deck',(x,yy,46),43228,(1,.448,.131) if yy in (14,63) else (.691,.862,1),2.117,'SPOT',(x,yy-6,0),65)
        for xx in [-10,10]:
            lamp('STS • relay',(x+xx,65.55,26.31),4201,(1,.422,.13),1.51,shadow=False)
        beacon=lamp('STS • beacon',(x,68.24,73.31),170,(1,.009,.003),.82,shadow=False)
        for f,v in keys:key(beacon.data,'energy',f,17.2*v)
# Floating freighter with an empty forward bay
vessel=empty('M/V 808   /   Swell response',ship,(-174,38.42,0))
for f in range(-20,751,9):
    t=(f-1)/24
    key(vessel,'location',f,(-174+.266*sin(t*.537),38.42+.36*cos(.791*t),.313*sin(t*1.34-.7)+.159*cos(.824*t)))
    key(vessel,'rotation_euler',f,(.016*cos(t*1.12),.00207*sin(t*.896),.00138*cos(t*.583)))
# Cross-sections run aft to bow.
hullstations=[(-150,13,11.4),(-143,17.5,12.2),(-130,18.31,12.2),(82,18.31,12.2),(103,17.74,12.3),(122,15.79,12.87),(136,11.37,13.62),(144,6.81,14.86),(150,.55,15.48)]
def waterline(h0,h1,a,b,m):
    def keelsection(u,v,k):
        x,w,h=interp(hullstations,u*(len(hullstations)-1))
        return (x,w*(1-2*v)*(a*(1-k)+b*k),h0 if not k else (h if h1==None else h1))
    solid(keelsection,len(hullstations)-1,1,m,False)
with group('808   /   Ocean-going hull',ship,parent=vessel):
    waterline(-7.19,2.89,.805,.938,liner)
    waterline(2.883,None,.938,1,hull)
    for j in sides():
        for a,b in zip(hullstations,hullstations[1:]):
            p=V((a[0],j*a[1],a[2]));q=V((b[0],j*b[1],b[2]))
            bar(p,q,.319,salt)
            bar(p+Z*1.12,q+Z*1.12,.076,salt)
            for i in range(max(1,int((p-q).length/3))):
                r=mix(p,q,i/max(1,int((p-q).length/3)))
                bar(r,r+Z*1.12,.08,salt)
            bar(p-Z*.668,q-Z*.668,.213,liner)
        for xx in range(-135,105,10):
            box((xx,j*18.243,10.446),(1.387,.337,.787),rubber)
            box((xx,j*18.34,11.632),(.653,.414,.355),sodium)
    label('808',(77,-18.391,8.79),10.23,3.04,salt,font=1)
    for j in range(5):
        box((120+j*1.59,-15.83+j*.413,9.766),(1.039,.347,2.211),salt,rot(14)@rot(-23,'Y'))
    for xx in [-143,-128,-113,108,132]:
        for yy in [-7.7,7.7]:
            cyl((xx,yy,13.361),Z,1.277,1.721,highway,16)
            cyl((xx,yy,14.343),Z,1.478,.385,warning,16)
    for j in range(-3,4):
        box((120,j*2.99,13.831),(9.28,2.33,1.174),hull)
    cyl((135,0,20.532),Z,.51,15.624,craneIvory,12,.245)
    for z in [22.6,25.3,27.5]:
        bar((135,-3.127,z),(135,3.127,z),.237,salt)
        for j in sides():
            box((135,j*3.03,z),(.393,.394,.518),redl if z>26 else flood)
            rod((134,10*j,14.12),(135,0,25.091),.075,wiremat,6)
with group('808   /   Wheelhouse',ship,parent=vessel):
    for j in range(7):
        z=13.636+j*3.22
        w=20.462-j*.821 if j<6 else 34
        box((-93,0,z),(18.468-j*1.086,w,3.265),salt)
        box((-93,0,z+1.497),(20.365-j*1.068,w+2.26,.292),craneIvory)
        for k in range(-int(w*.5)+1,int(w*.5)-1,2):
            box((-83.672-j*.537,k,z+.227),(.345,1.256,1.227 if j==6 else .718),command if j==6 or random.random()<.3 else fogged)
        for k in range(-5,5,2):
            box((-93+k,-w*.5,z+.227),(1.17,.42,1.259 if j==6 else .735),glimmer if random.random()<.5 else fogged)
    box((-107,0,22.7),(6.876,9.97,20.753),liner)
    for j in range(3):cyl((-107,2.87*(j-1),33.091),Z,1.526,4.899,dark,16)
    cyl((-92,0,39.3),Z,.489,14.2,salt)
    for k in range(5):
        box((-92,0,36.248+k*1.943),(.403,10.772-k*1.612,.351),salt)
    for j in sides():
        ball((-93,j*6.52,35.752),1.652,salt)
        box((-93,j*16.441,34.671),(1,.632,.64),sodium)
    ball((-92,0,46.63),.46,flashlight)
for i in range(-6,8):
    if i in [-6,2,5]:continue
    for j in range(-5,6):
        for k in range(random.choice([1,2,2,3,4,5,5]) if i<5 else random.choice([0,1,2])):
            crate(ship,(i*13.101,j*2.696,12.247+2.615*k),vessel)
for p in [(-81,-13,35),(-81,12,35),(133,0,23),(9,-12,29)]:
    lamp('808 • deck',p,6962,(1,.477,.154),2.43,parent=vessel)
info('Vessel',len(ship.all_objects))

# Mast crowns, alternating vapour lamps and cool fixtures
pools=[]
with group('Q04   /   Mast yards',yard):
    for row,y in enumerate((101.27,149.03,196.64,244)):
        for j in range(-6,7):
            x=49.26*j-21+row%2*8
            if row==0 and min(abs(x-a) for a in [-116,-52,103])<12:continue
            old=(j+row)%3!=1
            z=39
            cyl((x,y,21.54),Z,.377,35,highway,12,.186)
            cyl((x,y,6.391),Z,.797,4.78,concrete,8,.595)
            cyl((x,y,z-.61),Z,2.428,.412,highway,16)
            for xx,yy in circle(8):
                box((x+xx*2.084,y+yy*2.084,z-.876),(1.11,.924,.74),sodium if old else flood)
            cyl((x,y,z+.071),Z,.243,.478,flashlight,10)
            lamp('Mast  /  %02d.%02d'%(row,j+7),(x,y,z-1.669),85320 if row<2 else 62290,(1,.43,.121) if old else (.486,.793,1),2.491,'SPOT',(x,y+4.22,0),104,shadow=row<2)
            pools.append(((x,y,z-1.038),old))
    for i in range(-21,22):
        x=i*14.814+1;y=64.32
        cyl((x,y,8.99),Z,.105,9.992,highway,8)
        bar((x,y,13.89),(x,61.76,14.15),.147,highway)
        box((x,61.77,14.031),(1.633,.658,.383),sodium if i%5 else flood)
        lamp('Dock   /   vapour',(x,61.4,13.491),1847,(1,.37,.072) if i%5 else (.71,.911,1),.662,'SPOT',(x,54.44,0),93,shadow=False)
# Distant layers of lit warehouses, towers and breakwater lamps
dusk=basic('City   /   stone',(.049,.073,.117),.266,.539)
harbor=basic('City   /   oxide',(.041,.05,.064),.31,.353)
winmats=[glow('City  •  0'+str(i),col,level) for i,(col,level) in enumerate([((1,.601,.21),1.36),((.628,.854,1),1.434),((1,.369,.067),2.159),((.428,.713,1),.884)])]
with group('Q05  /  Bonded warehouses',city):
    for j in range(-11,11):
        x=j*35.5;y=297+random.uniform(-9,9)
        h=random.uniform(11,24)
        box((x,y,h/2+4),(33.9,42,h),dusk)
        box((x,y,h+4),(34.5,43,.652),highway)
        for k in range(5):
            box((x-12+k*6.16,y-21,7.65),(4.772,.341,6.35),highway)
            box((x-12+k*6.16,y-21.45,11.4),(2.367,.66,.34),sodium)
            box((x-12+k*6.16,y-21.24,h+1.56),(4.486,.21,1.75),command if j%3 else glimmer)
with group('Q06  /  Harbour horizon',city):
    for j in range(2):
        for i in range(225):
            a=(i*1.64)*D;rad=598+j*123
            p=V((rad*cos(a),rad*sin(a),0))
            h=random.uniform(2,10) if i%16 else 17.424
            box(p,(19,19,2*h),harbor,rot(a/D))
            for k in range(6):
                box(p-rot(a/D)@V((9.68,-7.2+k*2.9,0))+Z*random.uniform(2,h+1),(.93,1.61,.683),random.choice(winmats),rot(a/D))
