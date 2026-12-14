# Wet hardstanding, lashing stations, service trucks on marked routes, shore power runs.
rr=random.Random(34308)
charcoal=basic('Quay / Window mullions',(.018,.029,.037),.71,.279)
craneBlue=mat_name('Gantry   /   Petrol')
flashlight=mat_name('Terminal   /   Obstruction')
def truck(p,heading,col,bed=True):
    with space(T(p,rot(heading))):
        box((-.16,0,.914),(6.422,2.082,.441),bilge)
        box((1.819,0,1.551),(2.964,2.365,1.066),col)
        box((1.734,0,2.511),(2.203,2.313,.991),glass)
        box((1.734,0,3.087),(2.344,2.416,.207),col)
        for i in sides():
            for k in [-2.422,-1.216,2.119]:
                cyl((k,i*1.113,.579),Y,.582,.392,rubber,14)
                cyl((k,i*1.318,.579),Y,.276,.067,steel,10)
            box((3.364,i*.878,1.41),(.123,.522,.299),lampwhite)
            for k in [1.2,2.162,2.922]:box((k,i*1.118,2.573),(.146,.179,1),col)
            box((-3.419,i*.934,.934),(.118,.439,.199),brake)
            box((.897,i*.746,3.325),(.362,.287,.274),lantern)
        if bed:
            box((-1.436,0,1.933),(3.402,2.459,1.619),col)
            for k in range(5):box((-2.757+k*.574,0,2.067),(.122,2.486,1.382),ballast)
        else:
            box((-1.391,0,1.153),(3.851,2.531,.313),redoxide)
            cyl((-1.84,0,1.474),Z,.7,.228,steel,12)
with group('Q11   /   Service lanes, terminals and rolling stock',yard):
    for j in range(-15,16):
        x=j*11.74
        for i,y in enumerate([70.339,78.91,87.33,100.334]):
            box((x,y,4.061),(4.04,.126,.017),salt)
            if i%2==1:box((x,y+.356,4.068),(11.73,.079,.027),warning)
        for i in (-1,1):
            p=V((x+i*1.31,62.684,4.169))
            box(p,(1.901,.237,.352),warning)
            box(p+Z*.146,(1.321,.261,.103),steel)
        if j%2:
            for i in range(7):
                box((x+.566*i,73.38,4.078),(.293,4.11,.023),salt,rot(12))
            box((x-2.611,72.91,4.713),(1.64,.973,1.349),ballast)
            box((x-2.611,72.89,5.445),(1.797,1.149,.183),warning)
        if j%3:
            for i in range(2):
                x1=x+i*1.371
                box((x1,59.12,1.149),(.439,.483,3.4),bilge)
                box((x1,59.04,2.703),(.519,.552,.162),salt)
                cyl((x1,58.866,1.1),Z,.237,3.484,steel,8)
            rope((x,58.79,2.904),(x+3.11,58.833,3.031),.086,1.678)
    for i,x in enumerate([-157,-141,-108,-101,-93,-63,-41,-32,-3,11,18,48,73,81,124,151]):
        y=rr.choice([75.8,82.54,101.84])
        heading=0 if i%3 else 180
        truck((x,y,4.065),heading,rr.choice([ironred,warning,salt,craneBlue]),i%2==0)
        if i%2==0:bulb('Pier   /   road wash',(x+ (4.7 if not heading else -4.7),y,5.243),142,(.713,.861,1),.61)
    for x in [-82,5,62,134]:
        for i in range(4):
            y=123+i*24
            box((x,y,4.904),(4.18,1.041,1.73),ballast)
            for j in sides():
                box((x+j*1.901,y,5.243),(.162,1.173,2.46),warning)
                box((x+j*1.901,y,6.567),(.241,.226,.162),lantern)
    for x in [-131,-23,42,147]:
        # glass-fronted dispatcher stop, roof overhang and safety bollards
        with space(T((x,89.778,4.04))):
            box((0,0,1.14),(6.512,3.813,2.286),craneBlue)
            box((0,0,2.899),(6.512,3.846,1.231),glass)
            box((0,0,3.663),(7.491,4.735,.387),salt)
            for i in [-3,-2,-1,0,1,2,3]:
                box((i,-1.95,2.844),(.114,.093,1.35),ballast)
                if i<3 and i%3:box((i+.511,-1.944,2.939),(.801,.081,.839),dimlit)
            for i in sides():
                rail((-2.91,2.133*i,3.881),(2.91,2.133*i,3.881),salt)
                box((i*2.484,-2.084,2.117),(.872,.661,.143),lampwhite)
                for j in range(-2,3):cyl((i*3.811,j*1.18,.583),Z,.136,1.173,warning,8)
            bulb('Pier   /   office',(x,86.992,7.811),823,(1,.47,.153),1.21)
# A shadowed underside and hoses turn the perforated booms into deep trusses.
for idx,xc in enumerate((-116,-52,103)):
    gcol=next(a for a in gantry.children if a.name.endswith(str(idx+6)))
    mk=ironred if idx!=1 else craneBlue
    with space(T((xc,0,0))):
        with group('G04   /   Reeving, drive bogies and aerial catwalks',gcol):
            for j in sides():
                with space(mirror(j)):
                    for h in [47.632,50.19]:
                        bar((4.762,10,h),(4.762,131,h),.168,ballast)
                    for k in range(23):
                        y=10+5.278*k
                        box((4.666,y,49.022),(.274,.277,2.91),mk)
                        bar((4.671,y,47.781),(4.671,y+5.191,50.169),.113,salt if k%4==0 else mk)
                        if k%2==0:
                            cyl((4.754,y,48.859),X,.443,.33,ballast,12)
                            cyl((4.948,y,48.859),X,.179,.103,warning,8)
                    for k in [0,1]:
                        y=10.094+1.719*k
                        cyl((3.73,y,49.13),X,1.07,2.431,bilge,18)
                        cyl((5.026,y,49.13),X,.698,.316,mk,16)
                    rail((5.851,11,50.257),(5.851,98.841,50.257),warning,.068,1.182,2.269)
                    for k in range(22):box((5.243,12.67+3.947*k,50.159),(1.473,3.917,.193),ballast)
                    for k in range(10):
                        y=13.41+k*10.4
                        rope((3.291,y,47.73),(3.291,y+10.371,47.73),.115,1.11)
                    for yy in [67.25,94.71]:
                        for i in range(4):
                            z=9.6+i*4.51;x=12.962-.576*i
                            box((x,yy-1.546,z),(3.623,.32,.224),ballast)
                            for j2 in [-1,1]:bar((x+j2*1.044,yy-1.527,z),(x-.53+j2*1.044,yy-1.527,z+4.29),.157,salt)
                    for y in [69.181,92.783]:
                        box((12.674,y,12.723),(1.351,2.331,8.14),ballast)
                        for i in range(10):box((13.202,y,9.317+i*.749),(.683,2.411,.173),salt)
                    for z in [53.5,62.61,71.145]:
                        box((3.727,72.443,z),(3.187,6.174,.305),mk)
                        rail((5.118,69.763,z),(5.118,75.129,z),salt)
                    for k in range(3):rope((3.741,72.143,72.774),(3.771+1.154*k,12.371,50.89),.053,.453+.781*k)
                    for i in (-1,1):
                        x=4.833;y=[36.514,30.261,49.79][idx]+i*1.661
                        cyl((x,y,48.931),X,.891,1.731,steel,16)
                        cyl((5.741,y,48.931),X,.544,.239,warning,16)
                        box((x,y,49.913),(2.061,2.373,.484),mk)
            for k in range(18):bar((-3.11,10.328+5.371*k,47.89),(3.111,10.328+5.371*k,47.89),.249,steel)
            yc=[36.514,30.261,49.79][idx]
            for k in [-1,1]:
                rail((-5.33,yc+k*2.887,49.32),(5.337,yc+k*2.887,49.32),warning)
            box((0,yc,49.338),(11.181,6.064,.293),ballast)
            for j in range(5):box((-4.24+2.014*j,yc,49.731),(1.816,4.726,.766),mk)
