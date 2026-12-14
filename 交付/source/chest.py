# All upper assemblies turn slightly toward the outside of the port arm.
turn=T(O,rot(3.8))
fusion,g=material('ARC   /  caustic plasma',(1,.27,.035))
p=g.n('ShaderNodeNewGeometry').outputs['Position']
r=g.vec('DISTANCE',p,turn@V((0,-6.39,47)))
h=g.math('MULTIPLY',r,.362)
col=g.ramp(h,[(0,(1,1,.87)),(.24,(1,.78,.22)),(.45,(.97,.31,.018)),(.78,(.68,.046,.002)),(.99,(.28,.006,.0003))])
pulse=lambda f:1+.13*sin(f*.112)+.05*sin(f*.29)+.022*cos(f*.02)
def fire(sock,k):
    for f in range(1,727,6):key(sock,'default_value',f,k*pulse(f))
e=g.emit(col,10);fire(e.node.inputs[1],10.38);g.out(e)
hot=glow('ARC   /   centre',(1,.81,.31),32)
with space(turn):
    with group('T01  /  Pressure hull',torso,.084):
        shell([(35.6,0,0,4.35,3.6),(39,0,0,5.13,4.15),(43.1,0,.16,6.18,4.24),(46,0,.3,8.95,5.08),(49,0,.27,9.71,5.04),(51,0,.48,8.78,4.55),(52.8,0,.53,4.48,3.7)],ink,40,.81)
        cyl((0,0,35.6),Z,4.63,1.32,steel,40)
        cyl((0,0,34.72),Z,4.48,.46,dark,40)
    for side in sides():
        with space(mirror(side)):
            with paintgroup('T02  /  Raked pectoral'+tag(side),torso,.09):
                pecrows=[(44.28,2.4,-5,7.05,-2.25,.58,.45),(45.2,2.14,-5.9,9.1,-2.78,1.16,.35),(46.64,1.53,-6.36,10.03,-2.98,1.14,.25),(48.3,1.24,-6.26,9.96,-3.08,1.16,.4),(49.92,1.07,-5.78,9.27,-3.04,.96,.08),(51.26,.74,-4.79,7.81,-2.58,.68,-.16),(52.15,.65,-4.04,5.55,-2.55,.44,-.12)]
                skinpanel(pecrows,blue,2.4,22)
                skinpanel([(43.86,2.3,-4.89,6.8,-2.23,.56,.43),(44.21,2.38,-5.04,7.14,-2.36,.64,.48),(45.16,2.25,-5.99,9.17,-2.86,1.21,.4)],navy,1,18)
            with paintgroup('T03  /  Coaming'+tag(side),torso,.068):
                skinpanel([(49.42,1,-5.98,5.2,-5.8,.22,.82),(50.7,.73,-5.24,8.95,-3.85,.89,.66),(51.87,.72,-4.82,8.48,-2.56,.7,.23),(52.53,1.12,-4.6,7.26,-1.95,.69,-.06),(52.96,1.45,-4.17,5.27,-1.12,.58,-.16)],navy,2.1,14)
            with group('T04  /  Shoulder gantry'+tag(side),torso):
                cyl((9.69,0,49.55),X,2.55,5.66,steel,48)
                for i in range(8):cyl((8.33+i*.48,0,49.55),X,2.76,.28,dark,32)
    with paintgroup('V01  /  Reactor cowl',reactor,.068):
        ring((0,-5.88,47),-Y,3.91,2.84,2.45,navy,80)
        ring((0,-7.12,47),-Y,3.95,3.55,.44,blue,80)
    with group('V02  /  Radial lock',reactor,.023,2):
        for k in range(30):
            ring((0,-7.27,47),-Y,3.59,2.89,.45,steel if k%3 else ink,5,k*12+.52,k*12+11.48)
        ring((0,-7.3,47),-Y,2.91,2.76,.32,brass,80)
        ring((0,-7.01,47),-Y,2.81,2.67,.6,dark,80)
    with group('V03  /  Pilot',reactor):
        cyl((0,-6.2,47),-Y,2.74,.38,fusion,80)
        cyl((0,-7.13,47),-Y,.63,.64,brass,48)
        cyl((0,-7.49,47),-Y,.43,.22,hot,40)
    rotor=empty('V04  /  Helix    •    continuous rotor',reactor,(turn@V((0,-7,47))))
    rotor.rotation_euler.z=D*3.8
    for f in (1,721):key(rotor,'rotation_euler',f,(0,-(f-1)*.031,D*3.8))
    linear(rotor)
with group('V05  /  Swirl    •    15 vanes',reactor,.021,2,parent=rotor):
    for j in range(15):
        def vane(u,v,k):
            a=(j*24+44*v**1.6+u*(11.6+5*sin(pi*v)))*D
            radius=.53+2.22*v
            return (radius*cos(a),-.26+.27*u+.17*v+.153*k,radius*sin(a))
        solid(vane,4,20,steel)

with space(turn):
    furnace=lamp('V06   /   amber spill',globalp((0,-8.72,47)),1320,(1,.117,.013),1.67,shadow=True)
    for f in range(1,727,6):key(furnace.data,'energy',f,1320*pulse(f))
    with group('V07  /  Latches & indexing',reactor,.012,2):
        for i in range(30):
            with space(T((0,-7.513,47),rot(12*i+6,'Y'))):
                screw((3.297,0,0),-Y,.09)
                box((3.09,0,0),(.075,.042,.22),brass)
                if i%5==2:
                    plate([(3.59,-.36),(3.96,-.42),(4.12,-.22),(4.12,.22),(3.96,.42),(3.59,.36)],.01,.27,azure)
                    box((3.84,-.005,0),(.076,.047,.32),dark)
        for i in range(12):
            with space(T((0,-7.48,47),rot(30*i,'Y'))):
                box((.37,-.13,0),(.51,.083,.042),steel)
        ring((0,-7.61,47),-Y,.315,.258,.086,brass,48)
        torus((0,-7.42,47),-Y,2.824,.034,silver,88)
    for side in sides():
        with space(mirror(side)):
            def shellpos(x,z,offset=.03):
                t=2.3
                for iterations in range(3):
                    row=interp(pecrows,t)
                    u=(x-row[1])/(row[3]-row[1])
                    zz=z-u*row[6]
                    t=float(np.interp(zz,[i[0] for i in pecrows],range(len(pecrows))))
                rz,x0,y0,x1,y1,bow,dz=interp(pecrows,t)
                u=(x-x0)/(x1-x0)
                return V((x,mix(y0,y1,u)-4*u*(1-u)*bow-offset,z))
            with group('T05  /  Radial gauges'+tag(side),torso):
                for j in range(-9,12):
                    a=j*3.3*D
                    u=V((cos(a),0,sin(a)));v=V((-sin(a),0,cos(a)))
                    p=Z*47+u*4.02;q=p+u*(.64 if j%4==0 else .36 if j%2==0 else .19)
                    b=.034 if j%4==0 else .019
                    v*=b
                    B.add([shellpos(t.x,t.z,.052) for t in (p-v,q-v,q+v,p+v)],[(0,1,2,3)],white)
                def seam(coords,r=.028):
                    path=[]
                    for a,b in zip(coords,coords[1:]):
                        for t in range(6):
                            pt=mix(V(a),V(b),t/6)
                            path.append(shellpos(pt.x,pt.y,0))
                    path.append(shellpos(*coords[-1],0))
                    tube(path,r,dark)
                    tube([p+.024*X+.021*Z for p in path],.009,edge,5)
                seam([(4.56,44.7),(5.45,46.5),(5.72,46.85),(6.18,48.27),(6.7,50.16)])
                seam([(3.75,45.24),(6.61,45.39),(8.83,45.9),(9.92,47.1)])
                seam([(3.81,48.92),(7.95,49.27),(9.58,49.45)])
                seam([(8.82,45.86),(8.53,47.33),(9.07,49.24)],.022)
                seam([(6.03,45.36),(6.06,46.19),(6.28,46.34),(7.43,46.43),(7.69,46.17),(7.76,45.66)],.021)
                for x,z in [(4.91,45.64),(5.97,46.83),(6.35,48.49),(8.2,48.91),(8.36,46.17),(8,45.89),(6.31,46.04)]:
                    screw(shellpos(x,z),(.47,-1,0),.06)
                label('BREAKER DELTA',O,2.54,.337,white,font=0,fn=lambda a,b:shellpos(7.43+a*side,48.13+b+.086*a*side,.062))
                label('BD   /   07    •    MR',O,1.54,.151,white,font=2,fn=lambda a,b:shellpos(7.49+a*side,47.61+b+.086*a*side,.061))
                for j in range(3):
                    p=shellpos(8.87+.377*j,48.67-.11*j,.06)
                    cyl(p,(.81,-1,.1),.136,.22,dark,16);cyl(p+V((.091,-.116,.014)),(.81,-1,.1),.087,.08,led,12)
            with paintgroup('T06  /  Clavicle'+tag(side),torso,.046):
                skinpanel([(49.41,3.6,-6.38,9.12,-4.35,.59,.4),(49.84,3.58,-6.48,9.13,-4.33,.6,.43),(50.9,5.09,-5.84,8.53,-4.08,.45,.145)],blue,.64,15)
            with group('T07  /  Intakes'+tag(side),torso,.024,2):
                for k in range(3):
                    x=5.15+k*.818
                    with space(T((x,-5.23+k*.323,51.47+.1*k),rot(22)@rot(-27,'X')@rot(-16,'Y'))):
                        ball(O,(.375,.35,.837),dark,20,9)
                        ball((0,-.113,.016),(.295,.35,.739),silver,20,9)
                        for h in (-.21,-.29):box((0,-.416,h),(.234,.09,.041),steel)
                with space(T((6.39,-1.42,52.87),rot(-12)@rot(11,'X')@rot(11,'Y'))):
                    box(O,(1.47,2.65,.35),blue)
                    for j in (-1,1):
                        cyl((0,.59*j,.205),Z,.556,.175,steel,28);cyl((0,.59*j,.29),Z,.47,.12,dark,28)
                        for h in range(-2,3):box((0,.59*j+.128*h,.353),(.771-abs(h)*.082,.057,.069),steel)
            with group('T08  /  Serratus'+tag(side),torso):
                for j in range(4):
                    with space(T((7.19-j*.57,.3,45.49-j*1.15),rot(-26,'Y'))):
                        cyl(O,X,2.24,1.9,dark)
                        disk((.84,0,0),X,1.13,steel)
                        piston((.56,-2,1.42),(.84,-1.55,-1.38),.326)
                        piston((.47,1.96,1.65),(.86,1.8,-1.23),.31)
            with paintgroup('T09  /  Floating ribs'+tag(side),torso,.055):
                for j in range(3):
                    wrap([(40.22+j*1.57,0,0,5.91+.68*j,4.74+.13*j,44,124),(41.23+j*1.57,0,0,6.48+.69*j,5.03+.12*j,40,113),(41.7+j*1.57,0,0,6.7+.67*j,5.06+.12*j,39,115)],blue if j!=1 else navy,.53,15,.81)
    with paintgroup('T10  /  Centre keel',torso,.061):
        for j in range(4):
            z=35.13+1.92*j
            skinpanel([(z,-.64,-4.29-.245*j,.64,-4.29-.245*j,.22),(z+1.58,-.86,-4.7-.245*j,.86,-4.7-.245*j,.25),(z+1.87,-.78,-4.75-.245*j,.78,-4.75-.245*j,.25)],navy,.95,6)
        skinpanel([(50.64,-.48,-7.22,.48,-7.22,.16),(51.22,-.61,-6.71,.61,-6.71,.29),(52.16,-.68,-5.73,.68,-5.73,.25),(52.68,-.75,-5.3,.75,-5.3,.22)],blue,2.52,6)
    with group('T11  /  Rescue register',torso):
        for j in range(3):
            box((0,-5.676+.066*j,42.32-.32*j),(1.28,.13,.25),white if j==1 else red,rot(-10,'X'))
        cyl((0,0,35.03),Z,4.81,.18,silver,52)
    for side in sides():
        with space(mirror(side)):
            with paintgroup('T12  /  Lamellar plates'+tag(side),torso,.068):
                for j in range(3):
                    z=35.6+2.43*j
                    skinpanel([(z,.94,-4.12-.23*j,3.47+.52*j,-3.44,.28,.74),(z+.49,.98,-4.54-.23*j,3.89+.48*j,-3.4,.34,.77),(z+2.13,.99,-4.86-.23*j,4.21+.6*j,-3.27,.39,.48),(z+2.32,1.34,-4.89-.23*j,4.13+.6*j,-3.47,.41,.4)],azure if j==1 else blue,.95,5)
                    wrap([(z+.14,0,0,5.57+j*.39,4.42+j*.15,55,127),(z+1.86,0,0,5.86+j*.55,4.61+j*.15,49,126),(z+2.27,0,0,5.78+j*.46,4.49+j*.15,46,131)],navy,.55,13,.72)
            with group('T13  /  Harness'+tag(side),torso):
                for j in range(3):
                    z=35.6+2.43*j
                    screw((1.43,-4.94-.23*j,z+1.91),-Y,.096)
                    for k in range(3):
                        box((2.83+.191*k,-4.656-.143*j+.046*k,z+1.76+.06*k),(.091,.094,.4),amber,rot(-18,'Y'))
                for j in range(3):
                    piston((4.65-.74*j,1.21*j,35.16),(6.39-.26*j,1.12*j,42.28),.45)
                curved([(3.62,-2.8,35),(6.42,-4.25,38),(5.39,-2.46,43),(8.03,-2,45)],.219,rubber)
