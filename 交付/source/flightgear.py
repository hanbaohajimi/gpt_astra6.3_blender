"""Maritime rescue fleet. Reuse all keyed aircraft, rotor carriers and optical mounts."""
def civil_gear():
    paint=mat_name('SAR  /  International orange')
    pale_skin=mat_name('SAR  /  Reflective stripe')
    grey=mat_name('SAR  /  Cool grey enamel')
    bare=mat_name('SAR  /  bright metal')
    casting=mat_name('Flight   /   Alloy fairing')
    tread=basic('Air service  /  grooved rubber',(.016,.021,.023),.038,.458,.198)
    composite=basic('Air service  /  graphite weave',(.024,.041,.051),.461,.294,.296)
    titanium=basic('Air service  /  erosion strip',(.166,.213,.241),.844,.252,.261)
    tape=basic('Air service  /  tip paint',(.844,.432,.046),.245,.336,.112)
    # Independent mesh islands in the old drawings. Match centres of the
    # individual cylinders and links, never cut a window in the hull.
    old={'cabin':[(2.208,2.216,-1.747),(1.7345,2.02,-1.153)],
         'details':[(0,-3.478,-1.52),(0,-3.478,-2.051)],
         'Deck equipment & panels':[(1.696,2.492,-1.023),(1.7525,1.6585,-1.179),
             (2.465,2.216,-1.747),(2.501,2.216,-1.747),(.247,-3.501,-1.563),
             (.234,-3.485,-2.054),(.279,-3.485,-2.054),(.363,-3.099,-1.6645)],
         'Bonded windscreen and wipers':[]}
    def clear_wheels(ob,kind):
        bm=bmesh.new();bm.from_mesh(ob.data)
        pool=set(bm.verts); discard=[]
        while pool:
            root=pool.pop(); stack=[root]; island=[root]
            while stack:
                pt=stack.pop()
                for e in pt.link_edges:
                    other=e.other_vert(pt)
                    if other in pool:
                        pool.remove(other);island.append(other);stack.append(other)
            if len(island)>240:continue
            ctr=sum((p.co for p in island),V((0,0,0)))/len(island)
            ctr.x=abs(ctr.x)
            if kind=='Bonded windscreen and wipers':
                x,y,z=ctr
                is_wheel=(2.395<x<2.62 and abs(y-2.216)<.145 and abs(z+1.747)<.145) or (.211<x<.411 and abs(y+3.478)<.145 and abs(z+2.051)<.145)
                t=(-.622-z)/.986
                strut= -.02<t<1.025 and (ctr-V((1.927+.249*t,1.558+.568*t,z))).length<.004
                if is_wheel or strut:discard.extend(island)
            elif any((ctr-V(p)).length<.005 for p in old[kind]):discard.extend(island)
        if discard:
            bmesh.ops.delete(bm,geom=discard,context='VERTS')
            bm.to_mesh(ob.data);ob.data.update()
        bm.free()
    def wheel(r,h):
        # Sweep a closed grooved section around the axle with a curved sidewall.
        section=[(-.66,.489),(-.93,.538),(-1,.675),(-.962,.826),(-.803,.937),(-.67,.986),
                 (-.414,1),(-.368,.962),(-.281,.962),(-.225,1),(.225,1),(.281,.962),
                 (.368,.962),(.414,1),(.67,.986),(.803,.937),(.962,.826),(1,.675),(.93,.538),(.66,.489)]
        N=32
        pts=[(x*h,y*rr*r,z*rr*r) for x,rr in section for y,z in circle(N)]
        faces=[];mats=[]
        for k in range(len(section)):
            for j in range(N):
                i=k*N+j;f=k*N+(j+1)%N
                faces.append((i,f,(f+N)%len(pts),(i+N)%len(pts)))
                mats.append(rubber if k in (7,11,19) else tread)
        B.add(pts,faces,mats,True)
        cyl(O,X,r*.527,h*1.783,casting,28)
        for side in sides():
            with space(mirror(side)):
                ring((h*.866,0,0),X,r*.546,r*.444,h*.187,bare,32)
                cyl((h*.934,0,0),X,r*.413,h*.103,dark,24)
                ring((h,0,0),X,r*.348,r*.263,h*.091,grey,24)
                for y,z in circle(8):
                    cyl((h*1.019,y*r*.369,z*r*.369),X,r*.046,r*.059,titanium,8)
                cyl((h*1.07,0,0),X,r*.237,h*.324,casting,18)
                cyl((h*1.236,0,0),X,r*.126,h*.097,bare,12)
                torus((h*.99,0,0),X,r*.71,r*.013,rubber,28,5)
        # A rolled spray shield is open below the axle.
        def mud(u,v,k):
            a=D*mix(24,151,v);d=r*(1.06+.086*sin(pi*u)-.046*k)
            return V((h*2.13*(u-.5),d*cos(a),d*sin(a)))
        solid(mud,5,16,grey)
        for u in [0,1]:tube([mud(u,j/16,0) for j in range(17)],r*.023,titanium,6)
        for j in (0,1):bar(mud(0,j,0),mud(1,j,0),r*.048,paint)
    def leg(p,q,r):
        a,b=V(p),V(q);d=unit(b-a)
        rod(a,b,.637*r,bare,14)
        rod(a,mix(a,b,.516),r,casting,16)
        for t,rr,l,m in [(0,1.11,1,grey),(.091,1.24,.43,paint),(.427,1.09,.39,titanium),(.493,1.1,.36,rubber),(.809,.888,.48,casting),(.953,1.04,.951,grey)]:
            cyl(mix(a,b,t),d,r*rr,r*l,m,14)
        ball(b,r*1.04,casting,12,8)
    def gear():
        for side in sides():
            with space(mirror(side)):
                p=V((1.997,2.216,-1.934))
                with space(T((2.264,2.216,-1.934))):
                    wheel(.479,.179)
                    cyl((-.182,0,0),X,.097,.365,casting,16)
                leg((1.514,1.798,-.442),p,.124)
                rod((1.316,2.871,-.497),p,.067,casting,12)
                rod((1.48,1.19,-.813),p,.059,titanium,12)
                cyl((1.976,2.216,-1.934),X,.15,.223,grey,16)
                for y in (2.056,2.424):
                    rod(p,(2.106,y,-1.454),.024,casting,8)
                curved([(1.479,1.655,-.551),(2.116,1.369,-1.074),(1.883,1.972,-1.632),p],.024,rubber,7,13)
                bar((1.596,1.812,-.706),(1.819,1.623,-1.159),.067,paint)
                bar((1.819,1.623,-1.159),(1.904,2.123,-1.65),.064,casting)
                cyl((1.819,1.623,-1.159),X,.061,.155,bare,10)
                # Fork of the smaller steerable nose wheel.
                bar((.204,-3.396,-1.477),(.204,-3.478,-2.065),.09,grey,.132)
                rod((.24,-3.478,-2.065),(.427,-2.824,-1.289),.041,casting,9)
                cyl((.237,-3.478,-2.065),X,.1,.089,titanium,14)
                cyl((.287,-3.478,-2.065),X,.049,.031,bare,10)
        with space(T((0,-3.478,-2.065))):wheel(.348,.149)
        leg((0,-3.26,-1.176),(0,-3.43,-1.584),.123)
        cyl((0,-3.411,-1.536),X,.087,.48,casting,16)
        cyl((0,-3.478,-2.065),X,.075,.512,bare,16)


    def blade(aft):
        # The same radial strip carries the metallic edge and alternating tip panels.
        profile=[(.5,0),(.475,.51),(.353,.884),(.122,1),(-.148,.751),(-.49,.125),
                 (-.5,-.062),(-.13,-.437),(.29,-.616),(.462,-.46)]
        radii=([.189,.297,.458,.769,.939,1.08,1.207,1.34,1.466,1.59,1.617]
              if aft else [1.17,1.53,2.24,2.421,4.5,6.82,7.47,7.864,8.036,8.318,8.641,8.688])
        pts=[];faces=[];mats=[]
        for r in radii:
            t=(r-radii[0])/(radii[-1]-radii[0]);s=max(0,(t-.832)/.168)
            d=min(t*7,1)
            chord=(.119+.076*d-.043*s if aft else .245+.226*d-.162*s)
            y0=(-.018*t-.074*s*s if aft else -.063*t-.363*s*s)
            z0=(.208 if aft else .104+.185*t-.057*t*t-.041*s*s)
            twist=(16-8*t if aft else 11-7*t)*D
            # Keep the tail disc inside the 1.177 m clearance to the fixed stabilizer.
            span=(.189+.646*(r-.189)) if aft else r
            for y,z in profile:
                pts.append((span,y0+chord*y,z0+chord*(z*.099+y*sin(twist))))
        n=len(profile)
        for k,r in enumerate(radii[:-1]):
            if aft:band=(paint if k in (5,7,9) else pale_skin if k>=4 else None)
            else:band=(tape if k in (8,10) else pale_skin if k in (2,7) else None)
            for j in range(n):
                i=k*n+j;f=k*n+(j+1)%n
                faces.append((i,f,f+n,i+n))
                mats.append(band or (titanium if j in (0,9) else composite))
        faces.extend([tuple(reversed(range(n))),tuple(range(len(pts)-n,len(pts)))])
        B.add(pts,faces,mats+[casting,paint if aft else tape],[True]*len(mats)+[False,False])
    def refit_rotor(aft):
        hub=next(o for o in col.objects if o.name.startswith(code) and o.name.endswith('tail rotor' if aft else 'main rotor'))
        rotor=next(o for o in col.objects if o.type=='MESH' and o.parent==hub and '• rotor' in o.name)
        with group(code+'   /   '+('Tail' if aft else 'Main')+' airfoils',col,parent=hub) as bp:
            with space(frame(O,Y,Z,X) if aft else T()):
                if aft:
                    cyl((0,0,.127),Z,.165,.271,casting,18)
                    cyl((0,0,.225),Z,.211,.071,titanium,16)
                    cyl((0,0,.281),Z,.122,.051,paint,16,.091)
                    cyl((0,0,.313),Z,.051,.027,bare,8)
                else:
                    cyl((0,0,.122),Z,.522,.141,casting,32,.379)
                    ring((0,0,.203),Z,.372,.267,.034,bare,32)
                    for x,y in circle(10):cyl((.321*x,.321*y,.228),Z,.035,.048,grey,6)
                count=4 if aft else 5
                for k in range(count):
                    with space(T(O,rot(k*360/count))):
                        blade(aft)
                        if aft:
                            cyl((.217,0,.206),X,.076,.221,grey,12)
                            cyl((.29,0,.206),Z,.051,.166,bare,10)
                            rod((.05,.077,.073),(.333,.07,.189),.021,bare,8)
                        else:
                            rod((.264,0,.088),(1.436,0,.108),.114,casting,16)
                            for r,l,rad,m in [(.561,.299,.168,grey),(.791,.077,.143,bare),(1.181,.122,.148,titanium),(1.406,.211,.146,grey)]:
                                cyl((r,0,.099),X,rad,l,m,16)
                            for y in (-.088,.088):
                                cyl((1.744,y,.117),Z,.036,.164,bare,8)
                            rod((.46,-.283,-.304),(1.164,-.186,.092),.031,bare,9)
                            ball((1.164,-.186,.092),.059,casting,10,6)
                            rod((1.164,-.186,.092),(1.164,0,.092),.05,grey,9)
        old_data=rotor.data;rotor.data=bp.o.data
        bpy.data.objects.remove(bp.o,do_unlink=True)
        if not old_data.users:bpy.data.meshes.remove(old_data)
        rotor.cycles.use_motion_blur=True
    def empennage():
        with space(T((0,.167,0))):
            for h,r,w,m in [(2.222,.338,.193,grey),(2.362,.222,.118,bare),(2.429,.281,.051,rubber),(2.546,.218,.061,casting),(2.661,.45,.081,titanium),(2.735,.411,.039,paint)]:
                cyl((0,0,h),Z,r,w,m,24)
            for x,y in circle(5):
                rod((x*.529,y*.529,2.089),(x*.387,y*.387,2.677),.046,bare,9)
                ball((x*.387,y*.387,2.677),.063,casting,9,5)
        a=V((0,2.797,.382));b=V((0,13.019,1.52))
        for t in (.412,.544,.71,.912):
            p=mix(a,b,t);r=.961-.677*t
            ring(p,b-a,r+.022,r-.012,.036,titanium,32)
        for side in sides():
            with space(mirror(side)):
                hplate([(.554,11.841),(3.296,11.841),(3.199,12.049),(.614,12.071)],1.207,.069,grey)
                for x in (.756,1.94,2.942):cyl((x,11.865,1.246),X,.052,.154,casting,9)
                bar((.683,11.786,1.341),(3.198,11.786,1.341),.031,dark)
                bar((2.923,11.221,1.331),(2.923,11.816,1.331),.119,paint,.021,X)
                for y,z in ((12.744,3.224),(13.392,3.224),(13.224,1.37),(13.441,.194)):
                    cyl((.185,y,z),X,.034,.038,bare,8)
                for h in (1.571,2.279,3.095):
                    y=13.198+.116*(h-1.57)
                    cyl((.186,y,h),(.0,.116,1),.029,.148,casting,8)
                bar((.182,13.198,1.57),(.182,13.403,3.32),.016,dark)
        rod((0,13.327,-.35),(0,13.887,-.675),.05,grey,10)
        rod((0,13.593,.039),(0,13.887,-.675),.039,titanium,10)
        ball((0,13.887,-.675),(.068,.142,.056),rubber,12,6)
    for idx in (1,2,3):
        code='SAR   %02d'%idx
        rig=next(o for o in air.all_objects if o.name.startswith(code) and o.name.endswith('hover'))
        col=rig.users_collection[0]
        for kind in old:
            ob=next((o for o in col.objects if o.name.startswith(code) and o.name.endswith('/   '+kind)),None)
            if ob:clear_wheels(ob,kind)
        with group(code+'   /   Landing gear and empennage',col,parent=rig):
            gear()
            empennage()
        for aft in (False,True):refit_rotor(aft)
civil_gear()
