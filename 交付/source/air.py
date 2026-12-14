# Search beams and conical scattering tied to the same optical axis
def makebeam():
    m,g=material('AIR    /   rain scatter',(.36,.592,.792))
    a=g.math;v=g.vec
    geom=g.n('ShaderNodeNewGeometry').outputs
    x,y,z=g.sep(g.n('ShaderNodeTexCoord').outputs['Generated'])
    d=a('ABSOLUTE',v('DOT_PRODUCT',geom['Normal'],geom['Incoming']))
    fall=g.ramp(z,[(0,0),(.21,.038),(.64,.197),(.899,.412),(.965,.683),(1,.883)])
    # optical depth increases through cone centre
    phase=a('POWER',d,2.573)
    t=timevalue(g,.79)
    scatter=g.noise(v('ADD',geom['Position'],g.comb(t,0,a('MULTIPLY',t,3.842))),.39,3,.54)
    strength=a('MULTIPLY',a('MULTIPLY',fall,phase),a('MULTIPLY_ADD',scatter,1.367,.162))
    g.out(g.glassglow((.417,.749,1),strength));return m
mistlight=makebeam()
def throwbeam(name,c,p,r,length,angle,power,par=None,d=None,target=None):
    pan=empty(name+'   /   gimbal',c,p,par)
    if target:
        track=pan.constraints.new(type='DAMPED_TRACK');track.target=target;track.track_axis='TRACK_NEGATIVE_Z'
    else:pan.rotation_euler=unit(d).to_track_quat('-Z','Y').to_euler()
    light=lamp(name+'   /   optical',O,power,(.55,.811,1),r*.92,'SPOT',(0,0,-1),angle,pan,True,c)
    with group(name+'   /   shaft',c,parent=pan,shadow=False) as glowbatch:
        for sc in [1,.67]:
            def fn(u,v,k):
                a=tau*u;w=sc*(r+length*v*tan(angle*D*.5))
                return (w*cos(a),w*sin(a),-length*v)
            solid(fn,27,1,mistlight,True,True)
    flareobj=traits(glowbatch.o);flareobj.display_type='WIRE'
    return pan
for name,p,d,r,length,a,e in beamdefs:throwbeam(name,lights,p,r,length,a,e,d=d)
hbody=basic('Flight   /   Carbon',(.054,.085,.104),.722,.266,.337)
hpanel=basic('Flight   /   Rescue',(.61,.105,.012),.467,.284,.457)
hglas=basic('Flight   /   Polarized',(.009,.036,.06),.677,.147,.48)
blink=glow('Flight   /   Beacon',(1,.019,.002),20,[(f+k,b) for f in range(-3,735,29) for k,b in [(0,.62),(2,21),(5,9),(8,1),(26,.31)]])
run('rescue')
def chopper(idx,loc,heading,length,angle,power):
    code='SAR   %02d'%idx
    col=collection(code,air)
    rig=empty(code+'   /   hover',col)
    seek=empty(code+'   /   target',col)
    for f in range(-6,735,9):
        t=(f-1)/24
        p=V(loc)+V((3.083*sin(.418*t+idx)+1.26*sin(.844*t),3.714*cos(.412*t+.64*idx),1.31*sin(.923*t+.518*idx)+.52*sin(.377*t)))
        ang=heading+10.62*sin(t*.517-idx)
        key(rig,'location',f,p)
        key(rig,'rotation_euler',f,((4.76+3.188*cos(t*1.187+idx))*D,(6.826*sin(t*.783+idx))*D,ang*D))
        if idx==1:point=(-10.41-5.32*cos(t*.711),-3.27,25.7+18.341*cos(.819*t-1))
        elif idx==2:point=(5.621+10.364*cos(.531*t+.813),-3.28,36.601+15.49*sin(t*.891+1.21))
        else:point=(4+15.844*sin(.469*t),4.2,24+21.665*sin(t*.638+.12))
        if idx==2:
            ease=max(0,min(1,(f-153)/23,(222-f)/21))
            point=mix(V(point),V((8.314,-6,22.455)),ease)
        key(seek,'location',f,point)
    with group(code+'   /   cabin',col,.039,2,parent=rig):
        # Local nose is -Y
        with space(T(O,rot(-90,'X'))):
            shell([(-5.93,0,.163,.316,.45),(-5.46,0,.051,1.092,.976),(-4.722,0,0,1.567,1.254),(-3.396,0,-.054,1.794,1.504),(-1.811,0,0,1.822,1.586),(.882,0,.021,1.737,1.534),(2.487,0,-.047,1.62,1.331),(3.816,0,-.342,1.377,.967),(5.19,0,-.617,.759,.663)],hbody,24,.83)
        ball((0,-4.312,.692),(1.643,1.613,1.124),hglas,24,12)
        box((0,-.366,1.294),(2.788,4.262,.831),hbody)
        flightKeel(idx)
        rod((0,2.797,.382),(0,13.019,1.52),.961,hbody,16,.284)
        sideplate([(11.823,1.263),(12.662,3.59),(13.601,4.073),(13.279,1.279),(13.719,-.268),(13.112,-.5)],-.177,.354,hpanel)
        hplate([(-3.267,11.171),(0,10.416),(3.267,11.171),(3.359,11.853),(-3.359,11.853)],1.173,.153,hbody)
        for side in sides():
            with space(mirror(side)):
                box((1.751,-.47,.135),(.156,3.56,2.186),hbody)
                for y in [-1.613,-.45,.71]:box((1.842,y,.46),(.107,1.049,1.121),hglas)
                for y in [-2.291,1.322]:bar((1.714,y,-1.311),(1.67,y,1.229),.141,salt)
                box((1.835,-.464,-.718),(.13,3.09,.322),hpanel)
                rod((1.013,-.844,1.641),(1.012,2.174,1.564),.581,hbody,16,.462)
                cyl((1.045,2.153,1.622),Y,.483,.525,steel)
                cyl((1.029,2.41,1.622),Y,.407,.115,dark)
                rod((1.26,1.806,-.595),(2.209,2.234,-1.711),.139,steel)
                cyl((2.208,2.216,-1.747),X,.442,.455,rubber,14)
                cyl((2.208,2.216,-1.747),X,.226,.471,steel,10)
    with group(code+'   /   details',col,parent=rig):
        tube([(0,-5.967,.444),(0,-5.691,1.383),(0,-4.709,1.834),(0,-3.24,1.656)],.084,hbody)
        for side in sides():
            with space(mirror(side)):
                tube([(0,-5.962,.466),(1.163,-5.496,.443),(1.665,-4.397,.36),(1.77,-2.367,.307)],.094,hbody)
                curved([(1.676,-3.733,.184),(1.75,-3.986,1.721),(0,-4.214,1.937)],.084,hbody)
                ball((1.88,.962,.663),.144,redl if side>0 else green,10,6)
                ball((3.296,11.654,1.31),.105,redl if side>0 else green,10,6)
                ball((1.168,-5.12,-.571),.164,led,14,6)
                tube([(1.473,-1.88,-.632),(2.171,-1.88,-.613),(2.174,1.38,-.66),(1.604,1.38,-.723)],.082,steel)
            label('0'+str(idx),(1.919*side,.01,-.681),.677,.239,salt,Y*side,Z)
        cyl((0,-3.478,-1.52),Z,.127,1.153,steel,10)
        cyl((0,-3.478,-2.051),X,.337,.402,rubber,14)
        ball((0,13.417,4.125),.189,blink)
        ball((0,-4.72,-1.137),.524,hbody)
        ball((0,-4.95,-1.458),.324,steel)
        for h,r,l in [(2.44,.157,1.523),(2.79,.37,.437),(2.99,.698,.156),(3.23,.237,.286)]:
            cyl((0,.167,h),Z,r,l,steel,16)
        ball((0,.167,3.425),.147,blink,10,6)
    airframe(code,idx,rig,col)
    for aft in [False,True]:
        hub=empty(code+('   /   tail rotor' if aft else '   /   main rotor'),col,(.331,12.752,2.086) if aft else (0,.167,3.026),rig)
        with group(code+' • rotor',col,parent=hub):
            for k in range(4 if aft else 5):
                with space(T(O,rot(k*(90 if aft else 72),'X' if aft else 'Z'))):
                    if aft:
                        box((0,.754,0),(.076,1.621,.185),dark)
                        for v in (1.11,1.43):box((0,v,0),(.083,.155,.191),salt)
                        box((0,1.286,0),(.088,.141,.194),hpanel)
                    else:
                        rod((0,0,0),(1.716,0,.088),.096,steel,8)
                        hplate([(1.12,-.19),(1.12,.147),(7.183,.117),(8.646,-.082),(8.626,-.379)],.07,.063,dark)
                        box((8.069,-.121,.111),(.354,.307,.071),warning)
        for f in (1,721):key(hub,'rotation_euler',f,(0,0,0) if aft==False and f==1 else ((1.92*(f-1),0,0) if aft else (0,0,(f-1)*.926)))
        linear(hub)
    pan=throwbeam(code,col,(0,-5.089,-1.742),.27,length,angle,power,rig,target=seek)
    searchBezel(code,col,pan)
    lamp(code+'    •   cabin glow',(0,-5.966,-1.146),111,(.399,.776,1),.419,parent=rig,c=col)
    return rig
ships=[chopper(1,(-33.6,-9.24,42.82),83,39,13.64,145300),
       chopper(2,(35.11,-15.37,53.93),-65,48,12.39,203100),
       chopper(3,(-31.4,24,33.7),34,57,13.11,197600)]
