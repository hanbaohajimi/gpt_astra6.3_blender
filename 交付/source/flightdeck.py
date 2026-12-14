# Compound shell below the original rotor pivots. Rescue cabin sections run nose to tail in local metres.
def flightdeck():
    glass=mat_name('rain-streaked aeroglass')
    paint=mat_name('Cool grey enamel')
    redcoat=mat_name('International orange')
    cream=mat_name('Reflective stripe')
    carbon=mat_name('Carbon shell')
    smoked=mat_name('night canopy')
    alloy=mat_name('Alloy fairing')
    navwhite=epaint('Air / station power',(.195,.411,.479),.32)
    # Thickness and camber change over the door surround, shoulders and belly.
    sill=[(-6.34,.09,-.218,.228),(-6.199,.588,-.242,.545),(-5.892,1.017,-.288,.863),
          (-5.542,1.327,-.341,.989),(-4.734,1.666,-.424,1.177),(-3.798,1.794,-.411,1.322),
          (-2.449,1.863,-.38,1.483),(-1.63,1.867,-.26,1.599),(.521,1.886,-.21,1.673),
          (1.456,1.821,-.138,1.611),(2.46,1.756,.001,1.427),(3.352,1.567,.217,1.236),
          (4.316,1.232,.43,.951),(5.176,.939,.653,.762),(5.612,.784,.723,.693)]
    def at(y):
        i=float(np.interp(y,[r[0] for r in sill],range(len(sill))))
        return interp(sill,i)
    def wing(y,z,h=0):
        _,x,c,r=at(y)
        half=max(.001,1-abs((z-c)/r)**3.11)**.3215
        return V((x*half+h,y,z))
    def panel(t,v,h=0):
        a=[(0,-6.142,.174),(.776,-6.016,.139),(1.199,-5.702,.093),(1.565,-5.014,.047),(1.798,-4.156,.027),(1.862,-3.23,.081),(1.893,-2.238,.134)]
        b=[(0,-4.284,1.861),(.553,-4.21,1.784),(1.069,-4.091,1.659),(1.37,-3.83,1.511),(1.593,-3.354,1.423),(1.719,-2.738,1.353),(1.776,-2.138,1.288)]
        return mix(V(interp(a,t)),V(interp(b,t)),v)+V((sin(min(t*.355,1.571)),-cos(min(t*.355,1.571)),.202))*(.133*sin(pi*v)+h)
    # Retain the drive, navigation, hoist and wheel islands, remove the former solid side windows.
    def strip(o,label):
        bm=bmesh.new();bm.from_mesh(o.data)
        queue=set(bm.verts);remove=set()
        while queue:
            seed=queue.pop();part=[seed]
            for v in part:
                for e in v.link_edges:
                    k=e.other_vert(v)
                    if k in queue:part.append(k);queue.remove(k)
            pts=[q.co for q in part]
            low,hi=[V(fn(np.array(pts),axis=0)) for fn in (np.min,np.max)]
            x,y,z=(low+hi)/2;w=hi-low
            if label=='cabin':
                kill=(y<2.41 and z<1.1 and hi.z>-1.1 and low.z>-.98) or (low.y< -5.38 and w.y>8)
                if (low.z<-1.43 and y>1.39) or z>1.1:kill=False
            elif label=='Bonded windscreen and wipers':
                kill=(y<-2.24 and z>1.31 and hi.y< -2.1) or (y<1.48 and z>-.831 and z<1.31 and not (x>1.94 and y>.442))
            elif label=='Deck equipment & panels':
                kill=(y<1.24 and z>-.719 and z<1.36) or (-2.22<y<1.28 and abs(x)>1.71 and z>-.966)
            else:
                kill=(-3.19<y<1.4 and z>-.921 and z<1.31 and abs(x)>1.535)
            if kill:remove.update(part)
        bmesh.ops.delete(bm,geom=list(remove),context='VERTS');bm.to_mesh(o.data);bm.free();o.data.update()
    for idx in (1,2,3):
        code='SAR   %02d'%idx
        rig=next(o for o in air.all_objects if o.name.startswith(code) and o.name.endswith('hover'))
        col=rig.users_collection[0]
        for o in list(col.objects):
            if o.type=='MESH' and o.name.endswith('/   Canopy trim & livery'):
                for pt in o.data.vertices:
                    x,y,z=pt.co
                    if abs(abs(x)-.919)<.006 and 4.11<y<5.48 and .258<z<.723:pt.co.x=copysign(wing(y,z,.028).x,x)
                o.data.update()
            for key0 in ['cabin','details','Bonded windscreen and wipers','Deck equipment & panels']:
                if o.type=='MESH' and o.name.endswith('/   '+key0):strip(o,key0)
        with group(code+'  /  Lower airframe and cowling',col,parent=rig):
            for side in sides():
                with space(mirror(side)):
                    def sidewall(u,v,k):
                        y,x,c,r=interp(sill,u*14)
                        zhigh=min(.118,c+.34*r) if y<1.45 else mix(.118,c+r-.015,min(1,(y-1.45)/2.14))
                        a=asin(max(-1,min(1,sgnpow((zhigh-c)/r,1.555))))
                        th=mix(-pi/2,a,v)
                        return V(((x-.086*k)*sgnpow(cos(th),.643),y,c+(r-.08*k)*sgnpow(sin(th),.643)))
                    solid(sidewall,56,17,carbon)
                    # Continuous wet fascia with sections at access breaks. The cabin has genuine openings.
                    for i,(y0,y1) in enumerate([(-5.794,-4.038),(-4.017,-2.248),(-2.22,1.252),(1.279,2.48),(2.513,3.823)]):
                        def fascia(u,v,k):
                            y=mix(y0,y1,u)
                            z=-.64+max(0,y-1)*.291+max(0,-y-4.12)*.147
                            return wing(y,z+.513*v,.019-.097*k)
                        solid(fascia,19,5,redcoat if i==2 or i==3 else paint)
                        tube([fascia(i/19,.951,0)+X*.023 for i in range(20)],.038,cream,7)
                        for k in range(6):bolt(fascia((k+.43)/6,.193,0),X,.02,gun)
                    for i in [0,1,2]:
                        y=-1.612+1.135*i
                        fn=lambda yy,z,h:V((1.903+h-.117*z*z,yy,z))
                        ring1=cropped(y,.605,.968,.941,.158)
                        contour(fn,ring1+[ring1[0]],0,.051,rubber,4)
                        contour(fn,ring1+[ring1[0]],.041,.017,alloy,4)
                        center=(y,.605)
                        for a,b in zip(ring1,ring1[1:]+ring1[:1]):
                            B.add([fn(*center,0),fn(*a,0),fn(*b,0)],[(0,1,2)],glass)
                        for k in sides():
                            yy=y+k*.51
                            box((1.81,yy,.657),(.119,.144,1.369),carbon,rot(6,'Y'))
                        # Recessed headrests and ceiling lamps seen through the door
                        box((1.267,y+.293,.347),(.389,.277,.902),ink,rot(-9,'Y'))
                        box((1.309,y+.231,.776),(.333,.228,.337),bilge)
                        if i!=1:box((1.344,y,1.084),(.216,.42,.041),navwhite)
                    for z,h,c,r in [(.048,.241,redcoat,1.867),(1.14,.183,paint,1.762),(1.299,.13,redcoat,1.685)]:
                        box((r,-.47,z),(.174,3.57,h),c)
                        tube([(r+.1,-2.28,z-.455*h),(r+.11,1.337,z-.454*h)],.026,ballast)
                    for yy in (-2.291,1.266):
                        tube([(1.844,yy,-.71),(1.947,yy,.21),(1.862,yy,.897),(1.737,yy,1.438)],.051,carbon,8)
                    for yy in (-1.99,1.13):box((1.941,yy,-.274),(.119,.193,.061),iron)
                    # Fore and side panes meet on a substantial pillar, with laminated interior seals.
                    for a,b in [(.0,2.139),(2.165,4.211),(4.244,6.)]:
                        solid(lambda u,v,k:panel(mix(a,b,u),v),17,13,glass,True,True)
                        tube([panel(mix(a,b,i/14),.019,.041)for i in range(15)],.048,carbon,8)
                    for t in [0,2.154,4.231,6]:
                        tube([panel(t,j/11,.022) for j in range(12)],.057,carbon,10)
                        tube([panel(t,j/11,.072) for j in range(12)],.016,alloy,6)
                    tube([panel(t/8,1,.028)for t in range(49)],.092,redcoat,10)
                    tube([panel(t/8,0,.052)-Z*.112 for t in range(49)],.032,cream,7)
                    solid(lambda u,v,k:mix(panel(6*u,0),panel(6*u,0)-V((.037,-.087,.359)),v)-k*V((.076,-.071,0)),32,3,paint)
                    solid(lambda u,v,k:mix(panel(6*u,1),V((panel(6*u,1).x*.091,-2.061,1.808)),v)-Z*(k*.133),32,7,carbon)
                    tube([panel(1.711,.029,.093),panel(1.147,.296,.08)],.015,ink,7)
                    tube([panel(.362+t*.165,.318,.066)for t in range(10)],.022,gun,7)
                    # Tapered sponson over the undercarriage, with two quick release latches.
                    with space(T(O,rot(-90,'X'))):
                        shell([(-1.616,1.432,.881,.189,.18),(-.834,1.636,1.02,.391,.375),(.523,1.694,.971,.528,.521),(1.788,1.776,.886,.513,.561),(2.674,1.689,.697,.489,.429),(3.671,1.382,.466,.235,.241),(4.081,1.077,.366,.117,.13)],paint,24,.792)
                        shell([(1.14,1.288,-.439,.193,.486),(1.48,1.519,-.427,.392,.76),(2.671,1.349,-.511,.41,.712),(3.667,1.107,-.628,.341,.521),(4.218,.816,-.692,.235,.474)],carbon,20,.721)
                    for y in (.671,1.591):
                        ring((1.749,y,-.94),Y,.581,.521,.103,redcoat,28)
                        bolt((2.267,y,-.926),X,.053)
                    box((2.254,1.147,-.859),(.039,.682,.204),cream)
                    for j in range(3):box((2.287,.911+.222*j,-.858),(.043,.085,.208),redcoat,rot(21,'X'))
                    for y in (1.316,1.539):ball((1.878,y,.974),(.095,.115,.092),redl if side>0 else green,12,6)
                    for j in range(7):box((1.922-.006*j,1.616+.081*j,.411),(.113,.041,.556),bilge,rot(22,'X'))
                    for k in range(3):
                        x=1.887-.089*k;y=1.463+.153*k
                        rod((x,y,1.009),(1.086,2.463,1.311),.026,alloy,8)
                    for i in range(13):
                        x=1.042+.315*cos(i*2*pi/13);z=1.634+.315*sin(i*2*pi/13)
                        rod((x,2.293,z),(x,2.577,z),.021,steel,8)
                    # A rounded side door over the tail-root taper.
                    tube([(1.56,2.26,.813),(1.481,3.03,.824),(1.364,3.517,.517),(1.197,4.014,.248)],.056,cream,7)
                    for k in range(5):box((1.528-.047*k,2.734+.19*k,.664),(.166,.086,.166),bilge)
                    with space(T((.977,-5.82,-.517),rot(34))):
                        cyl(O,-Y,.193,.189,carbon,20)
                        cyl((0,-.099,0),-Y,.106,.022,led,18)
                    rod((1.262,-4.893,-.693),(1.516,-5.93,-.577),.024,steel,8)
                    ball((1.527,-5.932,-.572),.042,salt,8,5)
                    for i in range(9):
                        y=-1.887+.375*i
                        bolt((1.945,y,-.532),X,.018,alloy)
            # Wet arched over-cabin fairing running into the twin inlet lips
            with space(T(O,rot(-90,'X'))):
                shell([(-4.228,0,-1.787,.399,.081),(-3.86,0,-1.729,1.019,.19),(-3.181,0,-1.63,1.48,.288),(-2.261,0,-1.499,1.73,.337),(-1.575,0,-1.427,1.776,.282),(-.728,0,-1.412,1.723,.225),(.826,0,-1.343,1.748,.229),(1.533,0,-1.306,1.707,.208),(2.426,0,-1.201,1.384,.182)],paint,40,.692)
            for side in sides():
                with space(mirror(side)):
                    tube([(.452,-4.21,1.826),(1.123,-3.801,1.78),(1.548,-2.917,1.635),(1.714,-2.155,1.483),(1.758,-1.352,1.316)],.038,alloy,8)
                    rod((.606,-3.119,1.89),(.691,-2.731,2.289),.028,ink,8)
                    tube([(.144,-2.072,1.834),(.602,-2.048,1.793),(1.127,-2.012,1.726),(1.571,-2.013,1.648)],.017,gun,6)
                    # Door stencils follow the skin with each side legible
                    for j,loop in enumerate([[(0,1),(.76,1),(.76,.69),(0,.69),(0,.41),(.76,.41),(.76,0),(0,0)],[(0,0),(.071,.69),(.31,1),(.512,1),(.691,.69),(.76,0)],[(0,.405),(.741,.405)],[(0,0),(0,1),(.524,1),(.757,.78),(.757,.61),(.536,.433),(0,.433)],[(.397,.433),(.79,0)]]):
                        pos=[0,1,1,2,2][j]
                        tube([wing(-1.136+side*((pos-1)*.252+(i-.378)*.231),-.531+v*.249,.063) for i,v in loop],.021,cream,6)
                    for j in range(5):
                        box((1.946,.187+.085*j,-.33),(.038,.046,.109),alloy if j%3 else cream)
            box((0,1.341,.462),(3.388,.198,1.858),bilge)
            cyl((0,-6.312,-.252),Y,.211,.179,dark,22)
            ring((0,-6.416,-.249),Y,.198,.166,.114,alloy,22)
            ball((0,-6.472,-.254),(.163,.072,.163),smoked,20,10)
        bulb(code+'   /   bay trim',(0,-.07,.431),5.31,(1,.47,.169),.611,rig)
flightdeck()
