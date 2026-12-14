# Droplets sliding on the sampled plate surface and then clearing the lip.
def moving_rivulets(paths):
    rr=random.Random(271811)
    pool=collection('03.3   Sliding beads    •    甲面汇流',weather)
    bead,g=material('Condensate   /   meniscus',(.47,.711,.841))
    geom=g.n('ShaderNodeNewGeometry').outputs
    dot=g.math('ABSOLUTE',g.vec('DOT_PRODUCT',geom['Normal'],geom['Incoming']))
    fade=g.ramp(dot,[(0,.98),(.3,.75),(.8,.28),(1,.171)])
    t=g.n('ShaderNodeBsdfTransparent').outputs[0]
    wet=g.bs((.173,.312,.375),.611,.082,.971,em=(.053,.101,.144),power=.389)
    g.out(g.n('ShaderNodeMixShader',{0:fade,1:t,2:wet}).outputs[0])
    with group('D07   /   Meniscus',pool,shadow=False) as proto:
        shell([(-1.922,0,0,.61,.594),(-1.46,0,-.017,.99,.914),(-.781,0,0,1,.924),(.618,0,0,.687,.534),(2.349,0,.016,.421,.381),(3.963,0,.066,.114,.141)],bead,9,.91)
    data=proto.o.data
    bpy.data.objects.remove(proto.o,do_unlink=True)
    cnt=0
    for j,(path,r) in enumerate(paths):
        n=len(path)
        if n<13:continue
        for q in range(2 if n>41 else 1):
            o=obj('D07   /   Catchment %03d.%02d'%(j+1,q+1),data,pool)
            o.visible_shadow=False;cnt+=1
            wind=rr.uniform(.011,.038)
            radius=r*rr.uniform(1.064,1.739)
            rate=rr.uniform(.923,2.768)
            total=max(15,round(n*.083*24/rate))
            gap=rr.randint(12,62)
            start=rr.randint(-total-gap,0)
            o.rotation_mode='QUATERNION'
            count=max(6,min(18,round(total/3.227)))
            for k in range(count+1):
                a=k/count
                u=.438*a+.562*a*a
                t=u*(n-1)
                i=min(n-2,int(t));point=mix(path[i],path[i+1],t-i)
                point=point+V((wind*a*.087,-.011,0))
                axis=path[max(0,i-1)]-path[min(n-1,i+2)]
                s=radius*min(1,a*7.2,(1-a)*9.8)*(1+.131*sin(6.283*a+.742*j))
                orient=axis.normalized().to_track_quat('Z','Y')
                if k:orient.make_compatible(prev)
                prev=orient.copy()
                f=start+total*a
                key(o,'location',f,point)
                key(o,'scale',f,(s,s*.842,s*(.56+.61*a)))
                key(o,'rotation_quaternion',f,orient)
                if k==0:begin=(point,orient)
            for prop,val in [('location',begin[0]),('scale',V((0,0,0))),('rotation_quaternion',begin[1])]:
                key(o,prop,start+total+gap,val)
            linear(o)
            for layer in o.animation_data.action.layers:
                for strip in layer.strips:
                    for bag in strip.channelbags:
                        for fc in bag.fcurves:fc.modifiers.new('CYCLES')
    info('Sliding beads',cnt)
moving_rivulets(runoffpaths)
# Foam breaking along the freighter's bow, in the same space as the moving waterline.
def bow_wash():
    gen=np.random.default_rng(480)
    n=4531
    theta=gen.uniform(-1.49,.89,n)
    spraypos=gen.uniform(-1.622,1.916,n)
    x=-82.5+(57.8+spraypos)*np.cos(theta)
    y=38.42+(16.64+spraypos)*np.sin(theta)
    z=gen.uniform(-.773,.795,n)
    origin=np.stack([x,y,z],axis=1)
    lift=gen.gamma(1.6,.707,n).clip(.17,3.784)
    span=np.sqrt(8*lift/9.81)*gen.uniform(.873,1.191,n)
    move=np.stack([gen.uniform(1,3,n)*np.cos(theta)+.935,gen.uniform(1.1,3.872,n)*np.sin(theta)+.25,gen.uniform(-1.754,-.573,n)],axis=1)
    radii=gen.lognormal(-3.36,.547,n).clip(.012,.083)
    dots('W10    /    Whitewater at bow',splash,origin,move,radii,span,gen.uniform(-2.351,0,n),amplitude=lift,src=origin,streak=1.49)
    brume=mistmat('Spume   /   Bow wash',(.399,.674,.821),.192,.61)
    with group('W11    /    Leeward spindrift',splash,shadow=False) as obj1:
        for a in np.linspace(-1.479,.92,11):
            p=V((-82.5+58.4*cos(a),38.42+17.71*sin(a),1.12+gen.uniform(-.237,.516)))
            ball(p,(gen.uniform(3.474,7.014),gen.uniform(2.163,3.395),gen.uniform(1.736,2.55)),brume,14,9)
    traits(obj1.o).display_type='WIRE'
bow_wash()
def banks():
    # Gradual falloff in the near sea fret, with faster moving turbulent edges.
    rr=random.Random(14737)
    fog1=mistmat('Cradle   /   Outer harbour mist',(.261,.476,.716),.081,.057)
    fog2=mistmat('Cradle   /   Sodium vapour',(.892,.321,.064),.112,.037)
    fog3=mistmat('Cradle   /   Tidal gust',(.332,.573,.763),.068,.117)
    with group('R07   /   Outer cloud banks',weather,shadow=False) as banks:
        for j in range(-7,8):
            x=j*56.88+rr.uniform(-15,15)
            y=rr.uniform(-333,-197)
            p=V((x,y,rr.uniform(4,29)))
            ball(p,(rr.uniform(49,92),rr.uniform(35,53),rr.uniform(19,64)),fog1,24,13)
            ball((x+7,rr.uniform(258,331),rr.uniform(49,87)),(rr.uniform(61,107),rr.uniform(31,57),rr.uniform(25,53)),fog2 if j%4 in (0,1) else fog1,20,12)
        for i in range(8):
            p=V((rr.uniform(-111,122),rr.uniform(12,57),rr.uniform(2.6,3.117)))
            ball(p,(rr.uniform(7,21),rr.uniform(7,15),rr.uniform(3.3,5.947)),fog3,19,11)
    traits(banks.o).display_type='WIRE'
    # Mist catches the working lights in the cranes, and the helicopter wakes hang low.
    with group('R08   /   Shoreline halation',weather,shadow=False) as lumes:
        for xx in (-116,-52,103):
            for j in (-1,1):
                ball((xx+j*3.725,71.91,73.81),3.92,aureole((1,.006,.002),.105,'Crane beacon '+str(xx)+' '+str(j)),12,8)
            for k in range(3):
                ball((xx,34.9+18.91*k,31.6+rr.uniform(-4,6.25)),(11.51,13.17,21.777),fog3 if k%2 else fog2,15,10)
    traits(lumes.o).display_type='WIRE'
banks()
