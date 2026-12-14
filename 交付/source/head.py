visor,g=material('AURUM  /  amber ceramic',(1,.525,.052))
coords=g.n('ShaderNodeTexCoord').outputs['Generated']
u,v,w=g.sep(coords)
h=g.math('ABSOLUTE',g.math('SUBTRACT',u,.5))
grad=g.ramp(h,[(0,(1,.68,.139)),(.27,(.81,.358,.014)),(.46,(.59,.209,.004)),(.51,(.4,.08,.002))])
facing=g.n('ShaderNodeLayerWeight',{'Blend':.316}).outputs['Facing']
shade=g.ramp(w,[(0,.128),(.137,.36),(.282,.82),(.537,1),(.806,.781),(.946,.24),(1,.058)],'EASE')
micro=g.noise(g.n('ShaderNodeNewGeometry').outputs['Position'],11.7,3)
mask=g.math('MULTIPLY',g.math('MULTIPLY_ADD',micro,1.29,.328),g.math('MULTIPLY_ADD',facing,-.964,1.05))
tone=g.mix(1,grad,shade,'MULTIPLY')
g.out(g.bs((.143,.051,.009),.721,.172,.893,em=tone,power=g.math('MULTIPLY',mask,3.371)))
net=basic('AURUM  /  diffusion foil',(.7,.244,.025),.69,.36)
beamdefs=[]
def beam(name,p,d,r,l,angle,energy):
    p=globalp(p);d=unit(globald(d))
    beamdefs.append((name,p,d,r,l,angle,energy))
with space(turn):
    with group('H01  /  Gimbal',helm,.04):
        for j in range(5):cyl((0,-.94,52+j*.354),Z,3.26-.09*j,.297,steel if j%2 else dark,48)
        ring((0,-.8,53.08),Z,4.14,2.91,.4,ink,64)
        torus((0,-.85,53.61),Z,3.185,.13,silver,64)
    with paintgroup('H02  /  Storm collar',helm,.047):
        for i in range(8):
            a=i*45
            wrap([(51.55,0,-.69,5.19,4.84,a-22.1,a+22.1),(51.89,0,-.69,5.24,4.9,a-22.1,a+22.1),(53.14,0,-.83,4.11,4.07,a-22.1,a+22.1),(53.72,0,-.85,3.64,3.59,a-22.1,a+22.1)],navy if i%2 else blue,.59,12)
        plate([(-1.29,52.65),(0,53.37),(1.29,52.65),(1.12,51.84),(0,51.42),(-1.12,51.84)],-5.77,1.29,azure)
        plate([(-.29,52.1),(0,53.27),(.29,52.1),(0,51.68)],-5.89,.2,navy)
    with group('H03  /  Collar lighting',helm,.013,2):
        for side in sides():
            with space(mirror(side)):
                for j in range(6):
                    box((.39+j*.107,-5.82,52.43),(.064,.105,.58-j*.038),dark,rot(8,'Y'))
                with space(T((2.75,-4.61,52.34),rot(31)@rot(-34,'X')@rot(-11,'Y'))):
                    box(O,(1.92,.38,.81),ink)
                    box((0,-.2,0),(1.69,.095,.643),steel)
                    box((0,-.256,0),(1.59,.036,.508),dark)
                    for j in range(6):
                        for row in [-.117,.117]:cyl((-.615+j*.247,-.292,row),-Y,.077,.068,led,10)
                for k in range(7):
                    t=D*(83+13*k)
                    cyl((4.27*sin(t),-.8-4.25*cos(t),53.04),(sin(t),-cos(t),.84),.11,.139,steel,8)
    with space(T((0,-1.78,55.73),rot(-4.8))):
        with group('H04  /  Pressure hood',helm,.04):
            shell([(-2.51,0,-.25,1.32,1.76),(-2.08,0,-.24,1.84,2.22),(-1.17,0,-.06,2.26,2.45),(.16,0,.06,2.39,2.56),(1.16,0,.05,2.35,2.54),(1.98,0,0,1.91,1.98),(2.42,0,.07,1.15,1.33)],ink,48,.87)
        def visorpos(t,v,h=0):
            a=abs(t)
            bot=float(np.interp(a,[0,5,32,43,54,70,83],[-.357,-.383,-.874,-.72,-.57,-.323,.041]))
            top=float(np.interp(a,[0,4,36,57,74,83],[.4,.47,1.2,1.28,1.074,.875]))
            z=mix(bot,top,v)
            return V(((2.574+h)*sin(D*t),-(2.92+h+.055*sin(pi*v))*cos(D*t)-.092,z))
        with group('H05  /  Continuous amber visor',helm):
            solid(lambda u,v,k:visorpos(mix(-81,81,u),v,-.125*k),84,6,visor)
            for v in (0,1):
                tube([visorpos(j,v,.021) for j in range(-82,83,2)],.131,dark,12)
                tube([visorpos(j,v,.128) for j in range(-82,83,2)],.044,brass,8)
            for side in sides():
                tube([visorpos(side*(54-13*i/7),i/7,.056) for i in range(8)],.102,steel,10)
                tube([visorpos(side*80,i/7,.045) for i in range(8)],.11,steel,10)
            # etched micro honeycomb on the compound wraparound window
            for j in range(-29,30):
                for k in range(-5,7):
                    t=j*2.54;z=k*.134+(j%2)*.067
                    def vp(t,z):
                        v=(z-visorpos(t,0).z)/(visorpos(t,1).z-visorpos(t,0).z)
                        return visorpos(t,v,.012),v
                    if not .04<vp(t,z)[1]<.96:continue
                    vv=[]
                    for ix in range(4):
                        a=D*(60*ix)
                        for rad in (.079,.069):
                            p,v=vp(t+rad*21.73*cos(a),z+rad*sin(a))
                            vv.append(p)
                    B.add(vv,[(a,a+1,a+3,a+2) for a in range(0,6,2)],net)
        with paintgroup('H06  /  Crown & brow',helm,.042):
            for side in sides():
                with space(mirror(side)):
                    def brow(u,v,k):
                        t=mix(.47,83,u);base=visorpos(t,1,.227)
                        upper=V((2.25*sin(t*D),-2.48*cos(t*D),1.692-.126*u))
                        return mix(base,upper,v)+V((-sin(t*D),cos(t*D),-.22))*(.44*k)
                    solid(brow,25,4,navy)
                    wrap([(1.48,0,.01,2.34,2.59,3.8,82),(1.86,0,.014,2.19,2.26,5.4,85),(2.27,0,.08,1.55,1.76,6.4,86),(2.53,0,.17,.68,1.12,12,86)],blue,.41,20)
                    wrap([(-1.86,0,.24,2.08,2.18,82,179),(-.81,0,.19,2.37,2.41,78,179),(.99,0,.17,2.56,2.66,80,179),(1.83,0,.04,2.17,2.28,85,179),(2.29,0,.06,1.58,1.74,89,179),(2.53,0,.17,.67,1.11,90,179)],navy,.41,25)
            shell([(2.21,0,.04,1.29,1.47),(2.46,0,.11,1,1.38),(2.555,0,.15,.56,.97)],navy)
        with paintgroup('H07  /  Red dorsal splint',helm,.021):
            sideplate([(-3.17,.73),(-3.13,1.18),(-2.53,1.87),(-1.6,2.41),(-.64,2.63),(.84,2.64),(1.81,2.25),(2.42,1.69),(2.53,1.16),(1.51,1.93),(.7,2.29),(-.68,2.27),(-1.46,2.06),(-2.24,1.67)],-.166,.332,red)
        with group('H08  /  Forward search lamp',helm,.015,2):
            q=V((0,-2.914,1.49));ax=unit((-.081,-1,.372))
            cyl(q,ax,.258,.58,ink,28)
            cyl(q+ax*.305,ax,.201,.11,silver)
            cyl(q+ax*.376,ax,.154,.081,led)
            beam('H • Beacon',q+ax*.43,ax,.158,49,5.7,69000)
        with paintgroup('H09  /  Cheekbone & jaw',helm,.035):
            for side in sides():
                with space(mirror(side)):
                    def jaw(u,v,k):
                        t=u*82
                        a=visorpos(t,0,.16)
                        b=V((2.08*sin(t*D),-2.42*cos(t*D)-.345,-2.38+.87*u*u))
                        return mix(a,b,v)+V((sin(t*D),-cos(t*D),0))*(.116*sin(v*pi)-k*.48)
                    solid(jaw,28,5,blue)
                    wrap([(-2.22,0,-.14,1.93,2.5,25,117),(-1.87,0,-.18,2.23,2.63,28,116),(-1.43,0,-.16,2.42,2.68,42,107),(-.64,0,-.09,2.62,2.77,66,101),(.12,0,-.02,2.6,2.71,80,99)],navy,.4,15)
            skinpanel([(-2.33,-.28,-2.86,.28,-2.86,.12),(-1.86,-.435,-2.98,.435,-2.98,.19),(-.94,-.264,-3.1,.264,-3.1,.166),(-.51,-.106,-3.158,.106,-3.158,.111)],ink,.52,5)
        with group('H10  /  Side transducers',helm):
            for side in sides():
                with space(mirror(side)):
                    disk((2.38,.34,.06),X,.978,blue,10)
                    cyl((2.741,.34,.06),X,.176,.05,green if side<0 else redl,16)
                    for j in range(4):
                        slit=[]
                        for pt in range(8):
                            u=.126+.157*pt/7
                            p=jaw(u,.25+j*.094+.052*pt/7,0)
                            slit.append(p)
                        tube(slit,.052,dark,7)
                    tube([(1.01,-2.749,-2.04),(1.45,-2.383,-1.81),(2.06,-1.867,-1.28),(2.42,-1.192,-1.026),(2.61,-.54,-.65)],.052,red,8)
                    for a in [14,32,54,68]:
                        p=brow(a/83,.46,0)
                        screw(p,(sin(a*D),-cos(a*D),.3),.053)
                    for t in (116,125,134,143):
                        cyl((2.54*sin(t*D),.16-2.69*cos(t*D),-.24),(sin(t*D),-cos(t*D),0),.12,.13,dark,10)
        lamp('H • reflected gold',globalp((0,-3.41,.03)),36,(1,.433,.066),.64)

def scallop():
    # anchor flanked by a twin wave
    d=-.006*Y
    ring((0,0,.472),-Y,.206,.116,.046,white,24)
    bar((0,0,.356),(0,0,-.57),.108,white,.04)
    box((0,0,.183),(.721,.042,.104),white)
    for k in (-1,1):
        with space(mirror(k)):
            tube(bez([(0,0,-.57),(.34,0,-.51),(.51,0,-.39),(.654,0,-.16)]),.066,white,6)
            plate([(.47,-.224),(.71,-.046),(.769,-.368)],-.035,.053,white)
            tube(bez([(.097,0,-.122),(.31,0,.057),(.33,0,-.23),(.595,0,-.042),(.89,0,.198)]),.039,white,6)
            tube(bez([(.116,0,-.282),(.31,0,-.13),(.4,0,-.36),(.49,0,-.245)]),.026,white,6)
with space(turn):
    for side in sides():
        with space(mirror(side)):
            with group('S01  /  Rotary coupling'+tag(side),helm):
                ball((12.2,0,48.84),(3.38,3.16,3.46),dark,32,16)
                disk((12.14,-2.38,49.06),-Y,2.2,navy,12)
                disk((12.24,2.24,49.02),Y,2.25,navy,12)
                for k in range(4):
                    p=(10.45+1.48*k,.33,50.42)
                    ring(p,X,3.16,2.77,.73,steel,42,-100,162,Y)
                cyl((15.24,0,51.05),X,1.98,2.99,steel,56)
                disk((16.79,0,51.05),X,1.93,navy,12,brass)
                for j in range(3):
                    piston((15.52,-1.06+j*1.06,46.28),(16.12,-.63+.63*j,50.1),.28)
            # Shoulder roof rolls down over the arm at either end.
            pauldron=[(9.5,.25,50.76,2.47,2.28,-70,70),(10.28,.1,50.56,3.16,3.13,-92,99),(11.63,.04,50.42,3.846,3.5,-107,121),(13.82,0,50.21,4.17,3.72,-126,132),(15.15,0,49.89,4.22,3.7,-133,139),(16.2,.1,49.42,4.02,3.32,-142,143),(16.87,.21,48.82,3.52,2.77,-132,132)]
            def roof(x,a,h=0):
                xx,y,z,ry,rz,t0,t1=interp(pauldron,float(np.interp(x,[r[0] for r in pauldron],range(len(pauldron)))))
                return V((x,y+(ry+h)*sin(a*D),z+(rz+h)*cos(a*D)))
            def roofband(x1,x2,a1,a2,off,th,m,num=9):
                solid(lambda u,v,k:roof(mix(x1,x2,u),mix(a1,a2,v),off-th*k),num,max(2,int(abs(a2-a1)/6)),m)
            with paintgroup('S02  /  Rolled pauldron'+tag(side),helm,.067):
                for j,(a,b) in enumerate([(-122,-8),(-6.9,19.1),(20.45,120)]):
                    roofband(9.81,16.78,a,b,0,.545,blue if j!=1 else ink,18)
                roofband(10.7,16.38,-26,48,.085,.222,navy,13)
            with group('S03  /  Heat exchanger'+tag(side),helm,.03,2):
                for a in [-14,-4,6,16,26,36]:
                    tube([roof(mix(10.74,16.34,i/16),a,.147) for i in range(17)],.106,steel,10)
                for a in (-26,48):tube([roof(mix(10.57,16.51,i/16),a,.034) for i in range(17)],.084,red,8)
                for x1,x2 in [(10.65,11.17),(11.32,11.411)]:
                    roofband(x1,x2,-51,-26,.037,.061,white,3)
                    roofband(x1,x2,49,104,.037,.062,white,3)
            # Compound outer shields, proud of the rotary coupling
            faceplate=[(46.1,13.96,-3.43,16.86,-2.98,.412,-.18),(46.65,13.13,-3.59,17.16,-3.17,.51,-.08),(48.31,11.36,-3.49,17.35,-3.45,.834,-.39),(49.55,10.19,-3.16,17.09,-3.66,1.014,-.54),(50.56,9.92,-3.18,16.57,-3.84,.984,-.64),(51.63,10.02,-3.06,16.16,-3.72,.773,-.62),(52.55,10.61,-2.57,15.94,-3.33,.512,-.7),(53.23,10.84,-1.88,15.48,-2.91,.432,-.52)]
            def spa(t,u,h=0):
                z,x0,y0,x1,y1,bow,dz=interp(faceplate,t)
                return V((mix(x0,x1,u),mix(y0,y1,u)-4*u*(1-u)*bow-h,z+dz*u))
            for j in [-1,1]:
                with space(M.Diagonal((1,j,1,1))):
                    with paintgroup('S04  /  Face shield'+tag(side),helm,.062):
                        skinpanel(faceplate,blue,.67,19)
                        skinpanel([(45.34,14.58,-3.19,16.13,-2.664,.21),(45.92,13.34,-3.37,16.82,-2.81,.337),(47.66,12.67,-3.37,16.99,-3.18,.42)],navy,1.2,12)
                    with group('S05  /  Coachlines'+tag(side),helm):
                        for u0,u1 in [(.147,.235),(.259,.273)]:
                            solid(lambda u,v,k:spa(2.49+v*4.51,mix(u0,u1,u),.036),3,24,white,True,True)
                        for u,m in [(.05,steel),(.654,ink),(.946,steel)]:
                            tube([spa(i*.25,u,.007) for i in range(1,28)],.022,m,6)
                        for t,m in [(.38,steel),(2.52,ink),(5.4,dark),(6.58,red)]:
                            tube([spa(t,mix(.045,.97,i/21),.013) for i in range(22)],.046 if m==red else .022,m,6)
                        for u in (.079,.89):
                            for t in [.644,2.19,5.68]:screw(spa(t,u,.029),-Y,.068)
                        for k in range(6):
                            p=spa(1.71,.51+.057*k,.05)
                            bar(p,p+V((.164,0,.31)),.108,amber)
                    if j==1:
                        with group('S06  /  Unit identity'+tag(side),helm):
                            if side==1:
                                label('07',O,2.108,1.623,white,font=0,fn=lambda a,b:spa(3.981+b,.704+(a+.317*b)/6.57,.054))
                                label('DELTA    //    07',O,1.69,.154,white,font=2,fn=lambda a,b:spa(2.86+b,.681+a/6.51,.05))
                                with space(T(spa(4.06,.407,.084),rot(-11)@rot(-6,'Y'))@M.Diagonal((.753,1,.753,1))):scallop()
                            else:
                                with space(T(spa(4.11,.58,.113),rot(-6,'Y'))@M.Diagonal((1.66,1,1.59,1))):scallop()
                                label('RESCUE  •  UNIT',O,2.39,.218,white,font=2,fn=lambda a,b:spa(2.82+b,.55-a/6.51,.061))
            with group('S07  /  Arc-light'+tag(side),helm,.031):
                p=roof(12.54,-31,.075)
                with space(T(p,rot(20)@rot(-19,'X'))):
                    box(O,(1.98,1.56,.79),ink)
                    box((0,-.77,0),(1.82,.25,.65),steel)
                    box((0,-.91,0),(1.64,.17,.51),dark)
                    for i in range(4):
                        cyl((-.559+.371*i,-1.01,0),-Y,.141,.117,led,20)
                    beam('S • Flood'+tag(side),(0,-1.13,0),-Y,.45,67,8.53,152000)
