# Chest returns and articulated abdominal shutters. Coordinates are unposed metres.
def fit_thoracic_plates():
    inv = turn.inverted()
    # Keep the existing waist bearing, hoses and side rams. The old three groups of
    # identical painted ticks and their mountings belong to the outgoing shutters.
    for ob in list(torso.objects):
        keycode = ob.name.split()[0]
        if keycode not in ('T11','T13'):
            continue
        mesh = ob.data
        bm = bmesh.new()
        bm.from_mesh(mesh)
        def obsolete(face):
            if keycode == 'T11':
                return face.calc_center_median().z > 41.
            p = inv @ face.calc_center_median()
            return mesh.materials[face.material_index] == amber or (abs(p.x)<1.78 and p.y < -4.7)
        old = [f for f in bm.faces if obsolete(f)]
        if old:
            bmesh.ops.delete(bm,geom=old,context='FACES')
        bm.to_mesh(mesh)
        bm.free()
        if keycode == 'T13':
            for vert in mesh.vertices:
                p = inv @ vert.co
                # A modest taper only at the front hose and outside of the ram bundle.
                # Do not move the three feet passing through the waist bearing.
                if p.z > 35.46 and p.z < 41.44 and p.y < -1.7:
                    fade = min(1.,(p.z-35.46)*.87,(41.44-p.z)*.41)
                    vert.co = turn @ V((p.x*(1-.084*fade),p.y,p.z))
        mesh.update()
    strip_objects(torso,{'T12','T14'})

    # Each bowed rib is a bent, box-section casting, rolled down over the outer
    # pivots. Its short end starts behind the furnace cowl. The front web, lip
    # and dark bed all follow the same arc, so the break remains legible in profile.
    def arch(t,v,d=0):
        x=3.086+4.452*t-1.279*t*t
        z=44.16-.466*t-1.582*t*t
        a=unit((.466+3.164*t,0,4.452-2.558*t))
        w=.603+.261*sin(t*pi*.93)+.091*t
        return V((x,-5.782+1.066*t+.937*t*t+.103*v*v-.175*sin(t*pi)-d,z))+a*(v*w)
    def cast(t0,t1,v0,v1,recess,th,mat,n=16,h=4):
        solid(lambda a,b,k:arch(mix(t0,t1,a),mix(v0,v1,b),recess-th*k),n,h,mat)
    def rib(side):
        with paintgroup('T17  /  Lower costal arch'+tag(side),torso,.044):
            cast(-.015,1.038,-1.035,1.01,-.156,1.153,iron,28,6)
            cast(.006,.79,-.95,.98,.101,.605,blue,24,7)
            cast(.81,1.012,-1.056,1.026,.142,.616,slate,8,6)
            # The outer prop curves away from the pectoral plate, revealing
            # a cooling slot between the two silhouettes.
            skinpanel([(42.102,6.217,-3.412,6.788,-2.389,.062,.345),
                       (42.661,6.458,-3.518,7.295,-2.684,.082,.448),
                       (44.116,6.739,-3.083,7.767,-2.34,.109,.38),
                       (44.764,6.627,-3.066,8.164,-2.337,.128,.429)],slate,.871,8)
        with group('T18  /  Arch couplings'+tag(side),torso):
            # Dark slotted heat shield behind the leading edge.
            skinpanel([(42.064,2.512,-4.398,5.574,-3.262,.473,.081),
                       (43.446,2.681,-4.428,6.816,-2.991,.383,.126),
                       (44.558,2.767,-4.743,7.136,-2.642,.462,.261)],dark,.728,13)
            for i in range(4):
                p=(5.545+i*.218,-3.429+i*.117,43.986+i*.127)
                bar(p,V(p)+V((-.173,.068,-.579)),.09,iron,.164)
            for t,m in ((.155,iron),(.772,gun),(.801,zinc),(.946,iron)):
                d=.114 if t<.78 else .164
                contour(arch,[(t,-.928),(t,.938)],d,.024,m,10)
            contour(arch,[(.024,.896),(.755,.896)],.106,.031,tin,22)
            contour(arch,[(.022,-.881),(.753,-.881)],.103,.033,iron,22)
            contour(arch,[(.816,.929),(.992,.929)],.148,.027,zinc,6)
            # A stepped return, a smooth field of paint, then a narrow edge strap.
            inset(arch,[(.042,-.774),(.334,-.787),(.401,-.412),(.368,.084),
                        (.259,.162),(.037,.169)],slate,.09,.162,.112,tin,6)
            for t,v in ((.489,-.668),(.693,.678),(.895,-.714),(.896,.721)):
                bolt(arch(t,v,.131 if t<.79 else .169),(.38,-1,-.22),.057,iron,True)
            cyl((6.53,-3.275,42.535),(.53,-1,0),.498,.564,iron,24)
            ring((6.667,-3.516,42.535),(.53,-1,0),.473,.358,.113,steel,32)
            cyl((6.697,-3.567,42.535),(.53,-1,0),.328,.128,slate,20)
            bolt((6.737,-3.634,42.535),(.53,-1,0),.131,gun,True)
            for i in range(3):
                # A graduated bank of radial trunnions forms a broken silhouette.
                x=7.239+.381*i
                z=42.521+.891*i
                p=V((x,-2.31,z))
                d=unit((.81,-.349,-.214))
                cyl(p-.38*d,d,.339,.989,iron,24)
                ring(p+.124*d,d,.323,.235,.117,zinc,20)
                cyl(p+.132*d,d,.218,.067,dark,16)
                cyl(p+.167*d,d,.143,.053,steel,8)


    # Nominal horizontal break lines: x0, x1, y0, y1, z, rise and bow.
    # The taller apron and the short middle shutter are staggered at the joint
    # nearest the spine. The side return grows into the floating upper ribs.
    breaks = ((1.07,3.192,-4.397,-3.188,35.508,1.17,.309),
              (1.17,4.057,-4.895,-3.382,38.463,.894,.364),
              (1.12,4.657,-5.114,-3.469,40.092,.838,.418),
              (1.82,5.691,-5.436,-3.39,43.492,-.892,.486))
    def shutter(j):
        def at(u,v,d=0):
            b=mix
            x0,x1,y0,y1,z,r,bow=(b(a,c,v) for a,c in zip(breaks[j],breaks[j+1]))
            # Break the outer corners down into the side wrap, then shoulder the
            # inner portion out to form the taller bearing boss.
            bend=(.29,.55,.657,.16)
            lift=b(bend[j],bend[j+1],v)
            step=min(1.,max(0.,(u-.248)/.247))
            step=step*step*(3.-2.*step)
            ch=.137*max(0.,1.-v*6.)+.061*max(0.,6*v-5.)
            x=b(x0,x1,u)+ch*(1.-2.*u)
            y=b(y0,y1,u)-4*u*(1.-u)*bow+.224*step-.184*sin(pi*v)-d
            z+=r*u+lift*(step-u)+.067*(1-2*v)+.078*max(0.,1.-u*9.)*(1-2*v)
            return V((x,y,z))
        return at
    def panels(side):
        with paintgroup('T12  /  Tapered waist shutters'+tag(side),torso,.034):
            for j in range(3):
                fn=shutter(j)
                solid(lambda u,v,k:fn(u,v,.038-k*.867),22,12,blue if j!=1 else slate)
                # Separate lower ledge projects forward and stops above the gasket.
                solid(lambda u,v,k:fn(.04+.926*u,.023+v*.115,.065-k*.189),21,2,slate)
                z0,z1,rx0,rx1,ry0,ry1=[
                    (35.639,38.79,5.012,5.384,4.168,4.414),
                    (38.887,40.67,5.428,5.899,4.447,4.633),
                    (40.76,42.926,5.935,6.676,4.648,4.794)][j]
                wrap([(z0,0,0,rx0,ry0,49,129),
                      (mix(z0,z1,.853),0,0,rx1,ry1,46,125),
                      (z1,0,0,rx1-.078,ry1-.029,45,127)],navy,.528,19,.75)
                # A recessed reveal behind each moving shutter.
                solid(lambda u,v,k:fn(-.159+1.213*u,v*1.04-.02,-.254-.537*k),19,9,ink)
        with group('T14  /  Interlocking shutter lips'+tag(side),torso):
            for j in range(3):
                fn=shutter(j)
                # The inside cap is wider toward the top. Its inset falls away
                # into a diagonal return on the outer side.
                shape=[[(.01,.121),(.162,.064),(.276,.162),(.347,.532),(.637,.891),
                        (.594,.979),(.056,.973),(.009,.871)],
                       [(.007,.168),(.126,.041),(.357,.071),(.594,.512),
                        (.587,.976),(.074,.964),(.011,.853)],
                       [(.014,.151),(.091,.044),(.239,.041),(.346,.169),
                        (.436,.439),(.598,.606),(.57,.968),(.083,.967),(.025,.851)]][j]
                inset(fn,shape,slate if j==0 else blue,.032,.232,.068,tin,6)
                # Cold metal vertical wear strips only at the sliding edges.
                q=.062 if j!=2 else .071
                end=.785 if j!=2 else .646
                inset(fn,[(q-.028,.19),(q+.022,.16),(q+.031,.231),(q+.031,end),
                          (q-.014,end+.047),(q-.027,end-.013)],steel,.257,.069,.13,zinc,4)
                contour(fn,[(.029,.179),(.031,end)],.278,.021,gun,7)
                for u,v in [(.193,.226),(.924,.735)]:
                    bolt(fn(u,v,.272 if u<.5 else .058),(.09+.59*u,-1,.07),.068,iron,True)
                contour(fn,[(.612,.21),(.728,.25),(.838,.386),(.962,.372)],.056,.017,gun,5)
                contour(fn,[(.736,.268),(.829,.382)],.061,.011,zinc,4)
                inset(fn,[(.562,.491),(.673,.371),(.922,.417),(.954,.883),
                          (.821,.92),(.581,.933)],navy,.037,.101,.072,iron,4)
                # A small worn ochre registration cross on just one service hatch.
                if j==1:
                    for dx,dy in ((.056,.024),(.012,.132)):
                        solid(lambda u,v,k:fn(.743+(2*u-1)*dx,.655+(2*v-1)*dy,.152-.022*k),3,3,sand)
                for a in (55.,72.,89.,106.):
                    z,rx,ry=((38.25,5.384,4.414),(40.421,5.899,4.633),(42.589,6.676,4.794))[j]
                    bolt((rx*sgnpow(sin(a*D),.75),-ry*sgnpow(cos(a*D),.75),z),
                         (sin(a*D),-cos(a*D),.1),.064,iron)
            # Piston heads in the interrupted belt between the front and flank.
            link((3.365,-3.259,36.128),(4.594,-3.532,38.721),.131,iron,zinc)
            link((4.662,-3.446,39.127),(5.581,-3.276,41.612),.164,slate,zinc)


    def keel():
        rows=[(35.349,-.417,-4.693,.417,-4.693,.156),
              (36.019,-.705,-4.834,.705,-4.834,.265),
              (37.147,-.761,-5.017,.761,-5.017,.303),
              (38.496,-.713,-5.198,.713,-5.198,.334),
              (39.792,-.551,-5.311,.551,-5.311,.285),
              (40.106,-.442,-5.416,.442,-5.416,.178),
              (42.483,-.527,-5.714,.527,-5.714,.177),
              (42.946,-.702,-5.812,.702,-5.812,.203)]
        fn=curve_profile(rows)
        with paintgroup('T19  /  Breastbone and centre fold',torso,.038):
            skinpanel(rows,slate,.552,14)
            for k in sides():
                with space(mirror(k)):
                    skinpanel([(40.336,.356,-5.043,.941,-4.515,.107,.771),
                               (42.627,.588,-5.315,2.058,-4.658,.216,.867),
                               (43.461,.681,-5.44,3.138,-4.41,.256,.699)],iron,.913,9)
        with group('T20  /  Vertical register and sliding key',torso):
            # Vertical red-white-red rescue register below the ring.
            inset(fn,cropped(0,41.438,.617,2.431,.077),gun,.009,.093,.112,tin,7)
            for z0,z1,m in ((40.328,41.137,red),(41.138,41.721,white),(41.722,42.586,red)):
                solid(lambda u,v,k:fn(mix(-.187,.187,u),mix(z0,z1,v),.125-k*.038),8,4,m)
            inset(fn,[(-.353,36.544),(.353,36.544),(.601,37.696),(.573,38.942),
                      (.314,39.913),(-.314,39.913),(-.573,38.942),(-.601,37.696)],blue,.009,.168,.078,tin,6)
            inset(fn,[(-.187,37.335),(.187,37.335),(.344,37.56),(.348,39.338),
                      (.202,39.836),(-.202,39.836),(-.348,39.338),(-.344,37.56)],iron,.156,.091,.105,steel,6)
            inset(fn,[(-.104,37.508),(.104,37.508),(.22,37.664),(.22,38.346),
                      (-.22,38.346),(-.22,37.664)],slate,.218,.061,.092,tin,4)
            contour(fn,[(0,38.511),(0,39.765)],.269,.029,zinc,6)
            contour(fn,[(-.504,38.436),(.504,38.436)],.248,.036,gun,14)
            inset(fn,cropped(0,36.046,.691,1.043,.119),ink,.011,.089,.127,iron,4)
    with space(turn):
        keel()
        for side in sides():
            with space(mirror(side)):
                rib(side)
                panels(side)

fit_thoracic_plates()
