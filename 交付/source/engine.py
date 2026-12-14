# Axial heat exchanger with a recessed firebox, paired back plates, twisted blades and floating bearing.
strip_objects(reactor,{'V01','V02','V03','V05','V07'})
rotor=next(o for o in reactor.objects if o.name.startswith('V04'))
cinder=emission('ARC / Back heat',(1,.042,.004),1.92,True)
ember=emission('ARC / Plenum',(1,.047,.001),2.42,True)
sun=emission('ARC / Hot wall',(1,.178,.007),6.26,True)
fire=emission('ARC / Tungsten',(1,.442,.03),18,True)
milk=emission('ARC / White core',(1,.79,.35),109,True)
alloy=enamel('Inconel / Blackened baffles',steel,(.041,.023,.015),.76,.35,.1)
with space(turn@T((0,-7,47))):
    def rim(r,ri,h,th,m,n=112,a=0,b=360):ring((0,-h,0),-Y,r,ri,th,m,n,a,b)
    with group('V01  /  Thrust case',reactor,.034,3,edge):
        rim(3.93,2.82,-.68,2.273,navy)
        rim(3.916,3.81,.402,.21,blue)
        rim(3.818,2.747,.44,.238,iron)
        rim(3.81,3.726,.56,.112,steel)
        rim(3.747,3.688,.63,.103,zinc)
        for i in range(12):
            a=i*30
            rim(3.983,3.782,.223,.731,blue if i%3 else slate,10,a+.66,a+29.34)
    with group('V02  /  Clutch dogs and axial latches',reactor,.014,2):
        for i in range(12):
            a=i*30
            rim(3.666,3.044,.599,.156,iron,10,a+.36,a+29.64)
            for j in range(3):
                t=a+10*j
                rim(3.632,3.112,.68,.109,steel if j!=1 else slate,5,t+.372,t+9.628)
                rim(3.305,3.148,.746,.051,gun,5,t+.992,t+9.008)
                with space(T(O,rot(-t-5,'Y'))):
                    bolt((3.472,-.736,0),-Y,.083,zinc,True)
                    if j==1:
                        box((3.183,-.783,0),(.039,.04,.193),bronze)
            if i%3==1:
                rim(3.937,3.067,.847,.291,slate,9,a+7,a+23)
                rim(3.864,3.333,1.004,.073,blue,9,a+8,a+22)
                with space(T(O,rot(-a-15,'Y'))):
                    inset(front(-.956),[(3.76,-.396),(3.981,-.223),(3.981,.223),(3.76,.396),(3.143,.318),(3.109,-.31)],navy,0,.193,.111,tin)
                    for k in sides():bolt((3.72,-1.148,k*.153),-Y,.059)
                    box((3.359,-1.155,0),(.195,.037,.041),sand)
            else:
                for j in [2,5,8]:rim(3.915,3.827,.602,.035,pale,3,a+j,a+j+.44)
        rim(3.112,2.904,.657,.247,brass)
        rim(2.963,2.924,.782,.05,zinc)
        rim(2.905,2.756,.539,.359,bronze)
        rim(2.794,2.731,.609,.094,brass)
        rim(2.771,2.743,.493,.047,ember)
        rim(2.788,2.756,.265,.274,alloy)
        for i in range(36):
            rim(2.797,2.686,.444,.18,bronze if i%3 else steel,4,i*10+.95,i*10+9.05)
            rim(2.697,2.669,.422,.049,ember,3,i*10+1.8,i*10+6.34)
    with group('V03  /  Refractory throat and superheated stator',reactor):
        cyl((0,.237,0),-Y,2.809,.12,cinder,96)
        plasma,g=material('ARC   /   Radial thermal gradient',(1,.193,.005))
        coord=g.n('ShaderNodeTexCoord').outputs['Object']
        x,y,z=g.sep(coord)
        sep=g.math('MULTIPLY',g.vec('DISTANCE',coord,turn@V((0,-6.944,47))),.37)
        nr=g.noise(coord,4.1,6,.67,.21)
        gradient=g.ramp(sep,[(.161,(1,.815,.258)),(.33,(1,.59,.068)),(.54,(.956,.207,.012)),(.761,(.341,.034,.001)),(.906,(.114,.006,.001)),(1,(.043,.001,.0001))],'EASE')
        energy=g.math('MULTIPLY_ADD',nr,25,3)
        gain=g.n('ShaderNodeValue',name='Breath').outputs[0]
        for f in range(1,727,6):key(gain,'default_value',f,1+.16*sin(f*.112)+.08*sin(f*.29)+.046*cos(f*.02))
        g.out(g.emit(gradient,g.math('MULTIPLY',energy,gain)))
        cyl((0,.014,0),-Y,2.788,.05,plasma,128)
        for i in range(28):
            a=i*360/28
            rim(2.71,1.24,-.149,.049,ember if i%3 else cinder,6,a+.18,a+12.727)
            rim(2.16,.71,-.112,.038,sun,5,a+.2,a+12.65)
            rim(1.31,.44,-.076,.03,fire,5,a+.114,a+12.7)
        for k in range(11):
            r=.684+.19*k
            rim(r+.014,r,.016,.013,[fire,sun,ember][min(k//4,2)])
        for i in range(36):
            a=i*10
            rim(2.644,2.466,.076,.063,bronze if i%2 else alloy,5,a+.54,a+8.37)
            rim(2.511,2.459,.117,.045,gun,6,a+1,a+7.24)
            rim(1.095,.778,.061,.086,alloy,5,a+.721,a+4.947)
            rim(1.004,.783,.119,.042,fire,5,a+6.1,a+8.482)
        for i in range(54):
            with space(T(O,rot(-i*360/54,'Y'))):
                bar((2.457,-.061,.11),(2.687,-.057,-.023),.06,bronze if i%2 else alloy,.044)
        for k in range(12):
            with space(T(O,rot(-k*30,'Y'))):
                box((.513,-.69,0),(.397,.115,.082),bronze)
                bolt((.664,-.759,0),-Y,.034,zinc)
        for r,l,h,m in [(.819,.46,.279,alloy),(.72,.14,.56,bronze),(.605,.07,.631,fire),(.371,.11,.721,milk)]:
            cyl((0,-h,0),-Y,r,l,m,64)
        for r,r2,h,m in [(.785,.729,.548,steel),(.694,.65,.694,brass),(.646,.587,.7,gun),(.393,.339,.789,bronze)]:
            rim(r,r2,h,.079,m,64)
        ball((0,-.793,0),(.34,.087,.34),milk,48,18)
        for i in range(48):
            a=i*7.5
            rim(.828,.779,.56,.053,sun if i%4 else alloy,3,a+.4,a+6)
# Curved, twisted, hollow-ground surfaces with a machined leading edge. All blades are parented to the original animated shaft.
with group('V05  /  Swept impeller • 15 blades',reactor,.011,2,parent=rotor):
    for j in range(15):
        def foil(u,v,k,off=0):
            r=.682+2.052*v
            wid=3.9+9.51*sin(pi*(v**1.51))**.82+5.5*(1-v)
            a=(24*j+49*v**1.48-6.15*sin(pi*v)+wid*(u-.27))*D
            h=.16+.324*(1-u)+.157*(1-v)**2+.076*sin(pi*u)-.091*k+off
            return V((r*cos(a),-h,r*sin(a)))
        solid(foil,6,25,alloy)
        solid(lambda u,v,k:foil(.044+.105*u,.058+.884*v,k*.35,.015),2,24,brass)
        solid(lambda u,v,k:foil(.19+.588*u,.175+.709*v,k*.37,.014),4,18,iron)
        tube([foil(.852,k/18,0,.017) for k in range(2,18)],.012,bronze,6)
        tube([foil(.011,k/20,0,.015) for k in range(1,20)],.012,zinc,6)
        for v in (.18,.86):bolt(foil(.404,v,0,.027),-Y,.029,brass)
rotor_ob=next(o for o in reactor.objects if o.name.startswith('V05'));rotor_ob.cycles.use_motion_blur=True
furnace=next(o for o in s.objects if o.name.startswith('V06'))
furnace.data.color=(1,.186,.018)
furnace.location=turn@V((0,-8.92,47))
