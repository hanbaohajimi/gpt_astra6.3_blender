# Civil rescue flight. Individual windscreen panes, crew seats, instrument faces,
# service panels and rescue markings follow the keyed airframes and hubs.
def flight_refit():
    orange=enamel('SAR  /  International orange',blue,(.734,.111,.016),.36,.32,.061)
    rescue=enamel('SAR  /  Cool grey enamel',blue,(.125,.206,.236),.57,.297,.042)
    chalk=enamel('SAR  /  Reflective stripe',blue,(.707,.727,.641),.41,.313,.043)
    carbon=enamel('SAR  /  Carbon shell',blue,(.036,.066,.077),.533,.317,.034)
    pewter=mat_name('/   Alloy fairing')
    gloss=mat_name('Flight   /   night canopy')
    hbody=mat_name('Flight   /   Carbon')
    hpanel=mat_name('Flight   /   Rescue')
    for old,new in ((hbody,carbon),(hpanel,orange)):
        for ob in air.all_objects:
            if ob.type=='MESH':
                for i,m in enumerate(ob.data.materials):
                    if m==old:ob.data.materials[i]=new
    skyglow=epaint('SAR / Emergency aisle',(.174,.397,.449),.881)
    mint=epaint('SAR  /  instruments',(.124,.73,.874),3.146)
    pistonSteel=basic('SAR  /  bright metal',(.327,.392,.394),.824,.193,.42)
    canvas=basic('SAR  /  immersion suit',(.477,.096,.021),.046,.661)
    glass,g=material('SAR  /  rain-streaked aeroglass',(.02,.136,.198))
    a=g.math;v=g.vec
    geo=g.n('ShaderNodeTexCoord').outputs['Object']
    lam=g.noise(v('MULTIPLY',geo,(8,7.1,1.171)),2.91,3,.72,.28)
    rough=a('MULTIPLY_ADD',lam,.11,.036)
    fres=g.n('ShaderNodeFresnel',{'IOR':1.57}).outputs[0]
    c=g.bs((.022,.103,.16),.43,rough,.89,g.bump(lam,.157,.00283),em=(.001,.011,.013),power=.35)
    trans=g.n('ShaderNodeBsdfTransparent',{'Color':(.748,.861,.917)}).outputs[0]
    g.out(g.n('ShaderNodeMixShader',{0:a('MULTIPLY_ADD',fres,.801,.201),1:trans,2:c}).outputs[0])
    # A small change of slope at each mullion; -Y faces the sea.
    base=[(0.,-6.046,.379),(.72,-5.947,.328),(1.36,-5.552,.261),(1.651,-4.941,.157),(1.813,-4.018,.129),(1.848,-3.384,.17),(1.852,-2.271,.193)]
    roof=[(0.,-4.684,1.863),(.688,-4.651,1.821),(1.181,-4.463,1.697),(1.409,-4.096,1.629),(1.601,-3.582,1.534),(1.681,-3.151,1.471),(1.71,-2.271,1.37)]
    def cockpit(t,u,h=0):
        p=mix(V(interp(base,t)),V(interp(roof,t)),u)
        return p+V((sin(min(t*.392,1.571)),-cos(min(t*.392,1.571)),.271))*(.126*sin(pi*u)+h)
    def recover(o):
        mesh=o.data;bm=bmesh.new();bm.from_mesh(mesh)
        # The hull is one island, separate from the old glazing. Leave the lower chin intact.
        select=[f for f in bm.faces if mesh.materials[f.material_index]==gloss and f.calc_center_median().y < -2.255]
        seed=min((v for v in bm.verts if any(mesh.materials[f.material_index]==carbon for f in v.link_faces)),key=lambda v:v.co.y)
        component={seed};queue=[seed]
        while queue:
            curr=queue.pop()
            for e in curr.link_edges:
                pt=e.other_vert(curr)
                if pt not in component:component.add(pt);queue.append(pt)
        select.extend(f for f in bm.faces if f.verts[0] in component and f.calc_center_median().y< -2.39 and f.calc_center_median().z>.085)
        bmesh.ops.delete(bm,geom=list(set(select)),context='FACES')
        bm.to_mesh(mesh);bm.free();mesh.update()
    def clean(o):
        bm=bmesh.new();bm.from_mesh(o.data)
        faces=[]
        for f in bm.faces:
            x,y,z=f.calc_center_median()
            if y<-2.25 and z>.194 and abs(x)<1.835:faces.append(f)
        bmesh.ops.delete(bm,geom=faces,context='FACES');bm.to_mesh(o.data);bm.free();o.data.update()
    for idx in (1,2,3):
        code='SAR   %02d'%idx
        rig=next(o for o in air.all_objects if o.name.startswith(code) and o.name.endswith('hover'))
        col=rig.users_collection[0]
        def part(n):return next(o for o in col.objects if o.name.endswith(n))
        recover(part('/   cabin'))
        for name in ('/   details','/   Deck equipment & panels','/   Canopy trim & livery'):clean(part(name))
        with group(code+'   /   Bridge and flight crew',col,.013,2,parent=rig):
            box((0,-3.411,-.003),(2.618,2.908,.168),carbon)
            box((0,-2.08,.896),(3.424,.252,1.643),bilge)
            with space(T(O,rot(-90,'X'))):
                shell([(-4.718,0,-1.781,.48,.084),(-4.312,0,-1.781,1.13,.184),(-3.632,0,-1.727,1.471,.219),(-2.987,0,-1.63,1.631,.263),(-1.738,0,-1.543,1.542,.285)],rescue,22,.633)
            box((0,-4.725,.401),(1.939,.473,.63),dark,rot(20,'X'))
            box((0,-4.737,.789),(1.981,.468,.071),carbon)
            for j in sides():
                with space(mirror(j)):
                    # Two seated pilots in waterproof coveralls
                    with space(T((.657,-3.707,.052))):
                        box((0,.262,.599),(.664,.271,1.103),bilge,rot(6,'X'))
                        box((0,.379,1.087),(.438,.217,.377),ink)
                        shell([(.082,0,.072,.211,.189),(.53,0,-.051,.267,.187),(.811,0,-.099,.305,.169),(.916,0,-.129,.176,.163)],canvas,14,.719)
                        ball((0,-.171,1.11),(.24,.259,.256),chalk,20,10)
                        ball((0,-.319,1.139),(.218,.176,.131),gloss,20,10)
                        ball((0,-.346,.978),(.139,.104,.106),dark,12,7)
                        tube([(.194,-.176,1.026),(.173,-.409,.972),(.048,-.483,.963)],.013,carbon,6)
                        ball((.048,-.483,.963),(.039,.021,.025),ink,10,6)
                        tube([(.032,-.185,1.36),(.03,-.3,1.33),(.03,-.404,1.244)],.021,orange,6)
                        for k in sides():
                            cyl((.21*k,-.148,1.033),X,.116,.102,rubber,12)
                            rod((.149*k,-.211,.873),(.068*k,-.256,.382),.053,ballast,8)
                            rod((.253*k,-.07,.779),(.348*k,-.27,.444),.118,canvas,12)
                            rod((.348*k,-.27,.444),(.211*k,-.655,.643),.091,canvas,12)
                            ball((.211*k,-.655,.643),.087,dark,10,5)
                        box((.146,-.253,.761),(.093,.089,.14),warning)
                    for i in range(4):
                        x=.147+.223*i
                        box((x,-4.498,.652),(.19,.096,.14),mint if i%3 else dimlit,rot(-16,'X'))
                    box((.671,-3.812,1.703),(1.174,.066,.043),dimlit)
        with group(code+'   /   Bonded windscreen and wipers',col,parent=rig):
            for side in sides():
                with space(mirror(side)):
                    for a,b in ((.018,2.147),(2.173,4.22),(4.246,5.991)):
                        solid(lambda u,v,k:cockpit(mix(a,b,u),v),13,11,glass,True,True)
                    for h,r,ma in [(0,.064,carbon),(1,.077,orange)]:
                        tube([cockpit(i/9,h,.024)for i in range(55)],r,ma,9)
                    for t in [.0,2.16,4.233,6]:
                        tube([cockpit(t,i/16,.031) for i in range(17)],.058,carbon,9)
                        tube([cockpit(t,i/16,.082) for i in range(17)],.015,pistonSteel,7)
                    # Curved lower apron closes the gap down to the nose.
                    solid(lambda u,v,k:mix(cockpit(u*6,0,.013),V((cockpit(u*6,0).x*.914,cockpit(u*6,0).y+.183,-.447)),v)-k*V((.07,-.073,0)),33,4,orange)
                    tube([cockpit(i/9,0,.035)-Z*.147 for i in range(55)],.061,chalk,9)
                    for i in range(16):bolt(cockpit(i*.347,0,-.049)-Z*.227,(sin(.162*i),-cos(.162*i),0),.018,steel)
                    tube([cockpit(1.78,.028,.078),cockpit(1.329,.423,.062)],.016,steel,7)
                    tube([cockpit(.27+i*.164,.417,.052)for i in range(10)],.021,rubber,8)
                    for i in range(3):
                        y=-1.603+i*1.158
                        contour(lateral(1.919),cropped(y,.449,1.049,1.107,.118)+[cropped(y,.449,1.049,1.107,.118)[0]],0,.039,carbon)
                        inset(lateral(1.901),cropped(y,.843,.742,.054,.014),skyglow,0,.014,.04)
                        for k in range(3):
                            box((1.907,y-.148+k*.226,.326),(.029,.093,.061),skyglow if k==1 else rescue)
                    bar((1.918,-2.103,-.199),(1.918,1.231,-.199),.118,orange)
                    bar((1.929,-2.103,-.332),(1.929,1.231,-.332),.077,chalk)
                    for y in [-2.116,1.197]:
                        box((1.944,y,.151),(.067,.073,2.004),orange)
                    for k in [0,1,2]:
                        contour(lateral(1.765),[(1.36+.196*k,-.756),(1.524+.196*k,-.44)],.135,.049,chalk)
                    # Door runner, rescue step, sponson and a wet coaming
                    with space(T((1.921,.86,1.169))):
                        box((0,0,0),(.631,.497,.313),orange)
                        cyl((.244,0,-.182),Z,.153,.258,gun,16)
                        rod((.344,0,-.278),(.344,0,-.619),.026,steel,8)
                        ring((.344,0,-.704),X,.105,.072,.04,warning,14)
                    for i in range(8):
                        box((2.003,-1.862+.382*i,-1.279),(.369,.241,.076),iron)
                    box((1.997,-.546,-1.217),(.118,3.411,.082),warning)
                    for y in (-1.648,-.389,.758):
                        box((1.965,y,-.419),(.042,.288,.061),pewter)
                    for x,y,z in [(2.436,2.216,-1.747),(.251,-3.478,-2.051)]:
                        ring((x,y,z),X,.261 if x>1 else .174,.132,.057,pewter,20)
                        cyl((x+.061,y,z),X,.118,.091,bronze,14)
                        for i in range(6):
                            a=i*pi/3
                            bolt((x+.097,y+.106*cos(a),z+.106*sin(a)),X,.019,steel)
                    link((1.927,1.558,-.622),(2.176,2.126,-1.608),.095,orange)
                    ring((1.018,2.449,1.621),Y,.508,.389,.096,iron,28)
                    for k in range(8):rod((.778+.077*k,2.566,1.361),(.778+.077*k,2.567,1.926),.028,gun,6)
                    for i in [0,1,2]:ring((1.024,-.483+.441*i,1.64),Y,.611,.571,.127,orange if i!=1 else chalk,24)
                    for i in range(4):
                        bar((1.391-i*.123,2.81+i*.663,.042+.106*i),(1.398-i*.123,2.942+i*.663,.493+.106*i),.121,chalk)
            for i in range(5):
                bar((-.434,-1.513+.153*i,1.815),(.434,-1.513+.153*i,1.815),.078,gun)
        with group(code+'   /   Pitch links and hub caps',col,parent=part('/   main rotor')) as top:
            for j in range(5):
                with space(T(O,rot(72*j))):
                    link((.361,.127,-.145),(1.437,.04,.107),.079,gun)
                    cyl((.946,0,.088),Z,.157,.221,pewter,12)
                    bolt((.946,0,.219),Z,.057)
                    box((1.841,0,.116),(.496,.352,.105),carbon)
                    box((2.337,-.025,.118),(.134,.327,.107),chalk)
            ring((0,0,-.024),Z,.779,.641,.249,orange,32)
        top.o.cycles.use_motion_blur=True
        bulb(code+'   /  crew backlight',(0,-2.767,1.411),23,(.119,.611,1),.427,rig)
        bulb(code+'   /  panel lighting',(0,-4.311,.908),13.8,(.542,.825,1),.316,rig)
flight_refit()
