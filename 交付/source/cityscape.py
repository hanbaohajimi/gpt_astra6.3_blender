"""Quayside architecture. Doors, reveals, catwalks and lintels are world-scale mesh parts."""
def tidal_architecture():
    # All skyline choices use an independent seed so changes cannot re-time the weather.
    rg=random.Random(341208)
    rnd,un,pick=rg.random,rg.uniform,rg.choice
    strip_objects(city,{'Q05','Q12'})
    def wet(name,colour,rough,met):
        m,g=material('Basin  /  '+name,colour)
        p=g.n('ShaderNodeNewGeometry').outputs['Position']
        streak=g.noise(g.vec('MULTIPLY',p,(1.16,1.16,.053)),.811,3,.64,.089)
        age=g.noise(p,.107,3,.51,.213)
        albedo=g.mix(g.math('MULTIPLY',streak,age),colour,tuple(v*.332 for v in colour))
        satin=g.math('MULTIPLY_ADD',streak,.178,rough-.089)
        # Scattered light from distant sodium pools and low overcast arrives at different angles.
        normal=g.n('ShaderNodeNewGeometry').outputs['Normal']
        ratio=g.math('MULTIPLY_ADD',g.vec('DOT_PRODUCT',normal,(-.734,-.346,.542)),.486,.512)
        stain=g.noise(g.vec('MULTIPLY',p,(.057,.08,.024)),1.013,3,.51,.166)
        fill=g.math('MULTIPLY',g.math('MULTIPLY_ADD',ratio,.197,.034),g.math('MULTIPLY_ADD',stain,1.578,.074))
        fillcolor=g.mix(1,albedo,(.674,.858,1),'MULTIPLY')
        g.out(g.bs(albedo,met,satin,.346,g.bump(age,.126,.028),em=fillcolor,power=fill))
        return m
    mortar=wet('Cast concrete',(.147,.154,.159),.434,.116)
    steelblue=wet('Weatherboard',(.051,.11,.131),.316,.551)
    oxidewall=wet('Brickwork',(.153,.066,.047),.479,.131)
    fascia=wet('Zinc',(.139,.168,.19),.275,.67)
    smoke=wet('Reflective glazing',(.009,.035,.058),.146,.632)
    tar=wet('Roof membrane',(.033,.044,.057),.42,.181)
    ironwork=wet('Rainscreen',(.047,.078,.099),.346,.55)
    black=basic('Basin  /  Reveal',(.008,.014,.018),.221,.384)
    walls=[mortar,steelblue,oxidewall,fascia,ironwork]
    variation=random.Random(7329)
    def litroom(name,c,k):
        mat,g=material(name,c)
        p=g.n('ShaderNodeNewGeometry').outputs['Position']
        interiors=g.noise(g.vec('MULTIPLY',p,(.433,.463,.779)),1.421,3,.53,.042)
        occupied=g.noise(g.vec('MULTIPLY',p,(.182,.171,.471)),1,3,.667,.141)
        texture=g.ramp(interiors,[(.198,.152),(.354,.299),(.519,.727),(.724,1)],'EASE')
        bright=g.ramp(occupied,[(.248,.24),(.392,.511),(.521,1),(.722,1.69)],'EASE')
        energy=g.math('MULTIPLY',g.math('MULTIPLY',texture,bright),k*1.226)
        glasscolor=tuple(.105*v for v in c)
        g.out(g.bs(glasscolor,.31,.19,.541,em=c,power=energy));return mat
    pane_glass,film=material('Basin  /  Rain skin',(.053,.109,.136))
    incidence=film.n('ShaderNodeFresnel',{'IOR':1.461}).outputs[0]
    reflect=film.math('MULTIPLY_ADD',incidence,.634,.084)
    mist=film.bs((.123,.198,.233),.62,.121,.431)
    clear=film.n('ShaderNodeBsdfTransparent').outputs[0]
    film.out(film.n('ShaderNodeMixShader',{0:reflect,1:clear,2:mist}).outputs[0])
    windows=[litroom('Basin  /  Glazing '+str(i),c,k) for i,(c,k) in enumerate([
        ((1,.419,.139),3.84),((1,.576,.191),1.526),((1,.763,.451),1.231),
        ((.668,.84,1),1.741),((.298,.71,.924),.911),((.199,.481,.609),.315),
        ((.974,.452,.154),.422),((1,.35,.084),6.15),((.653,.913,1),3.96)])]
    # Lit reception rooms use a rear wall, local partitions, blinds and front glazing.
    def interior(x,y,z,w,h,m,sill,level):
        r=variation.random
        u=variation.uniform
        style=variation.randrange(8)
        b=z-.5*sill;t=z+.5*sill
        l=x-w*.5;rt=x+w*.5
        depth=(.587 if level==0 else .373)
        front=y-depth
        # The reveals, floor and head of each opening project forward of the lit back wall.
        B.add([(l,y,b),(rt,y,b),(rt,y,t),(l,y,t),(l,front,b),(rt,front,b),(rt,front,t),(l,front,t)],
              [(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],
              [ironwork,black,ironwork if style%2 else fascia,black])
        pane(x,y,b+h*.5,w,h,m)
        ry=front+.241*depth
        if level==0:
            # Full-height partitions interrupt the glow in oblique shots.
            if style in (0,1,4,6):
                q=x+u(-.247,.283)*w
                box((q,y-depth*.42,z),(.072,.733*depth,sill),ironwork)
            if r()<.64:
                height=u(.123,.327)*h
                length=u(.217,.688)*w
                p=x+u(-.425,.425)*(w-length)
                pane(p,ry,b+.5*height,length,height,black)
                if r()<.53:
                    pane(p-.047,ry,b+height+.104,length*.624,.212,smoke)
            if r()<.644:
                # Ceiling light, frame head and a shadowed blind roller.
                pane(x,y-.034,b+h*.914,w*u(.38,.864),.087,windows[7 if m in (windows[0],windows[1]) else 8])
            if style in (2,3,6):
                for a in range(variation.randint(2,6)):
                    pane(x,front+.123,t-.109-a*.154,w,.065,ironwork)
            if style in (3,4,7):
                pane(x,front-.038,t-h*.23,w,.057,black)
            pane(x,front-.028,z,w,sill,pane_glass)
        if level==1:
            pane(x+w*.046,front-.039,z,.111,sill,black)
            if style%2==1:pane(x,front-.036,b+.321*h,w,.081,ironwork)
            if style in (1,2,5):pane(x-.293*w,front+.067,z,.358*w,sill,smoke)
    # Wall face in elevation: local X points along the row, local -Y outwards.
    def pane(x,y,z,w,h,mat,lean=0):
        l,r=x-w*.5,x+w*.5
        b,t=z-h*.5,z+h*.5
        B.add([(l,y,b),(r,y,b),(r,y-lean,t),(l,y-lean,t)],[(0,1,2,3)],mat)
    def row(w,y,z,pitch,columns,lum,fullness,level,style=0):
        step=w/columns
        sill=pitch*[.397,.571,.442,.534][style]
        if level<2:
            box((0,y-.089,z),(w+.147,.248,sill+.296),smoke)
            box((0,y-.288,z-sill*.5-.161),(w+.633,.886,.254),fascia if style else ironwork)
        elif style==1:
            box((0,y-.105,z),(w,.269,sill+.147),smoke)
        lit=False
        for k in range(columns):
            x=(k+.5)*step-w*.5
            if rnd()<.647:lit=rnd()<fullness
            if not lit and level>=2:continue
            ww=step*(.884 if style in (1,3) else .749)
            yy=y-.222
            if level<2 and (level==0 or k%3==0):
                box((x-.5*step,y-.29,z),(.161,.633 if style==0 else .431,sill+.326),ironwork)
            if not lit:continue
            mat=lum if rnd()<.652 else pick(windows[1:7])
            h=sill*pick([1,1,.93,.731,.572])
            if level<2:
                interior(x,yy,z,ww,h,mat,sill,level)
                yy-=.587 if level==0 else .373
            else:
                pane(x,yy,z+(h-sill)*.5,ww,h,mat)
                if variation.random()<.39:pane(x,yy-.054,z,.096,sill,ironwork)
            if level==0:
                # Mullions divide the room, not a glowing grid laid over the whole block.
                if rnd()<.756:box((x+ww*pick([-.216,0,.158]),yy-.081,z),(.098,.196,sill+.021),black)
                if rnd()<.43:
                    pane(x+ww*.316,yy-.017,z,ww*.301,sill,smoke)
                if rnd()<.303:
                    for i in range(3):pane(x,yy-.027,z+sill*(.393-i*.086),ww,.059,ironwork)
    def aerial(x,y,z,h):
        cyl((x,y,z+h*.49),Z,.217,h,ironwork,8,.063)
        for j in range(3):
            box((x,y,z+h*(.547+.112*j)),(2.016-.442*j,.096,.159),fascia)
        cyl((x,y,z+h),Z,.207,.383,flashlight,8)
    def practical(p,q,col,power,angle=88,spread=1.14):
        # Aim short, diffuse pools of light onto the walls, never towards the lens.
        data=bpy.data.lights.new('Basin  /  facade light','SPOT')
        data.energy=power;data.color=col;data.spot_size=angle*D
        data.spot_blend=.872;data.shadow_soft_size=spread
        lamp=obj('Q20   /   Estuary practical',data,city)
        lamp.location=globalp(p);pointat(lamp,globalp(q))
    coolwash=(.431,.747,1)
    warmwash=(1,.389,.119)
    def roof(w,d,z,lod):
        box((0,0,z+.146),(w+.436,d+.447,.347),tar)
        for sign in (-1,1):
            box((0,sign*(d*.5-.083),z+.616),(w,.348,.79),ironwork)
            box((sign*(w*.5-.082),0,z+.616),(.338,d,.796),ironwork)
        hh=un(2.418,5.782)
        box((-.155*w,.133*d,z+hh*.5),(w*.41,d*.43,hh),ironwork)
        box((-.155*w,.133*d,z+hh),(w*.434,d*.46,.441),fascia)
        if rnd()<.34:aerial(-w*.173,d*.126,z+hh,un(4.8,13.391))
        if lod==2:return
        for j in [-1,0,1]:
            xx=(.13+.115*j)*w
            box((xx,-.24*d,z+1.459),(w*.101,d*.231,2.47),steelblue)
            cyl((xx,-.24*d,z+2.71),Z,min(.042*w,1.414),.274,black,12)
            if lod==0:
                for k in range(4):
                    box((xx,-.361*d,z+.878+.39*k),(w*.094,.144,.172),fascia)
        for i in range(2):
            x=w*(.297+.078*i)
            cyl((x,.212*d,z+2.07),Z,.481,4.087,fascia,12)
            cyl((x,.212*d,z+4.182),Z,.596,.349,ironwork,12)
        if lod==0:
            rail((-w*.39,-.498*d,z+.586),(.387*w,-.498*d,z+.586),fascia,.087,1.21,3.75)
            for k in range(3):
                x=(-.291+.142*k)*w
                cyl((x,.121*d,z+hh+.664),Z,1.03,1.35,tar,12)
                ring((x,.121*d,z+hh+1.311),Z,1.089,.793,.191,fascia,12)
    def tower(x,y,w,d,n,style,lod,angle=0):
        # Four architectural families: masonry, curtain wall, external service core and stepped offices.
        pitch=un(3.351,4.156)
        h=pitch*n
        m=pick(walls) if style!=1 else smoke
        mood=pick([0,1,2,3,4])
        with space(T((x,y,3.94),rot(angle))):
            width,depth=w,d
            # Set back the upper floor plates in stages. The smaller plant crown belongs
            # to the final terrace and therefore does not hang over the lower windows.
            ratio=variation.uniform
            stepped=n>9 and (style in (1,2,3) or n>16)
            first=max(5,round(n*ratio(.46,.714)))
            last=n-variation.choice([2,3,4])
            if last<=first:last=first+1
            stages=[(0,w,d)]
            if stepped:
                if style==1:
                    stages+=[(first,w*.807,d*.963),(last,w*.711,d*.756)]
                elif style==3:
                    stages+=[(first,w*.853,d*.811),(last,w*.714,d*.634)]
                elif style==2:
                    stages+=[(last,w*.683,d*.891)]
                else:stages+=[(first,w*.939,d*.877),(last,w*.804,d*.684)]
            def floorplate(i):
                return next((ww,dd) for base,ww,dd in reversed(stages) if i>=base)
            for ix,(a,ww,dd) in enumerate(stages):
                b=stages[ix+1][0] if ix+1<len(stages) else n
                top=b*pitch
                box((0,0,(a+b)*pitch*.5),(ww,dd,(b-a)*pitch),m)
                if b<n:
                    box((0,0,top-.087),(ww+.339,dd+.341,.511),tar)
                    for j in (-1,1):
                        box((j*(ww*.5-.05),0,top+.439),(.36,dd,.836),fascia)
                        box((0,j*(dd*.5-.06),top+.439),(ww,.367,.836),fascia)
                        if lod<2:
                            if style!=2:box((j*ww*.47,-dd*.312,top+1.023),(.961,dd*.18,1.863),steelblue)
                            if style==1 or style==3:
                                box((j*(ww*.5+.151),0,top-.283),(.136,dd*.619,.151),windows[5])
                            if lod==0:
                                for t in range(5):
                                    box(((t-2)*ww*.159,j*(dd*.5+.177),top+.442),(ww*.143,.078,.169),ironwork)
                        if style==2:
                            for k in range(3):
                                box((j*ww*.407,(k-1)*dd*.217,top+1.42),(ww*.093,dd*.172,2.524),ironwork)
                                box((j*ww*.456,(k-1)*dd*.217,top+1.664),(.316,dd*.141,.223),windows[6])
            box((0,0,3.441),(w+2.104,d+1.778,6.91),ironwork)
            w,d=floorplate(n)
            roof(w,d,h,lod)
            # Service penthouses and vents with separated silhouettes above the last terrace.
            marker=int(abs(x)*.73)
            if n>=12 or lod==0:
                crown=1.31+1.412*(marker%4)
                sx=.217*w if marker%2 else -.174*w
                sy=.119*d
                if lod>0 and marker%4!=0:
                    box((sx,sy,h+crown*.5),(.341*w,.403*d,crown+.146),ironwork)
                    box((sx,sy,h+crown+.331),(.359*w,.42*d,.516),fascia)
                    for k in range(3):
                        pane(sx,sy-.206*d,h+crown-.413-k*.241,.254*w,.095,windows[4 if marker%3==0 else 6])
                if marker%5 in (0,1):
                    aerial(sx,sy,h+5.38,10.719+1.196*(marker%5))
                    for j in (-1,1):
                        bar((sx,sy,h+10.23),(sx+3.292*j,sy,h+1.486),.111,ironwork)
                for j in (-1,1):
                    # Very dim slab-edge bounce, broken into short spans.
                    if marker%4:
                        box((.248*w*j,-d*.5-.272,h-.131),(.312*w,.163,.138),windows[5 if marker%3 else 6])
                    if lod<2:
                        box((w*.5*j+.179*j,-.212*d,h-.238),(.154,d*.312,.17),windows[5])
                if marker%3!=1:
                    for i in (-1,1):
                        box((w*.35*i,-d*.448,h+1.662),(.72,.663,2.51),ironwork)
                        box((w*.35*i,-d*.45,h+2.71),(.536,.673,.198),windows[6])
            for sign in (-1,1):
                if style in (0,2):
                    box((sign*.454*w,-.415*d,h*.51),(.119*w,.247*d,h*1.023),ironwork)
                if style==3:
                    box((sign*.359*w,.091*d,h*.54),(.212*w,.653*d,h*1.073),ironwork)
                if style==1 and n>17:
                    box((sign*.474*w,-.499*d,h*.578),(.614,.719,h*.848),ironwork)
                    pane(sign*.474*w,-.5*d-.413,h*.568,.187,h*.779,windows[5])
            if lod==0:
                # Small rooftop plant gantries interrupt long parapet lines.
                x1=w*.23; y1=d*.14; z1=h+.352
                u=.117*w
                for sign in (-1,1):
                    xx=x1+u*sign
                    box((xx,y1,z1+2.916),(.249,.491,5.782),ironwork)
                    bar((xx,y1,z1+4.866),(xx,y1+.166*d,z1),.147,ironwork)
                box((x1,y1,z1+5.926),(u*2.262,.817,.372),ironwork)
                box((x1,y1-.389,z1+5.776),(u*.824,.236,.151),windows[5 if style%2==0 else 6])
                for i in range(3):
                    x2=x1+(i-1)*u*.753
                    box((x2,y1,z1+6.493),(.141,.148,1.251),fascia)
                if n%3:
                    for k in [-1,1]:
                        polex=-w*.173+k*1.049
                        cyl((polex,d*.164,h+5.167),Z,.146,6.23,ironwork,8)
                    box((-w*.173,d*.164,h+7.58),(3.006,.231,.325),ironwork)
                if y<380:
                    xx=(.271 if x<0 else -.271)*w
                    colour=coolwash if style in (1,3) else warmwash
                    practical((xx,-.5*depth-8.241,8.34),(xx,-.5*depth,h*.382),colour,17341,92,1.661)
                    practical((x1,y1-.617,z1+5.712),(-.046*w,-.311*d,z1),coolwash,4251,124,1.249)
                    side=-1 if x>0 else 1
                    practical((-side*(width*.5+9.131),-.229*depth,h+3.416),
                              (-side*(width*.5-.63),-.18*depth,.612*h),
                              coolwash,12641,87,1.248)
                    practical((side*(width*.5+8.611),-.216*depth,h+3.816),
                              (side*(width*.5-.57),-.316*depth,.617*h),
                              warmwash if style in (1,3) else coolwash,15187,79,1.36)
                    practical((-.216*width,-.5*depth-6.12,h+3.411),
                              (-.216*width,-.5*depth,h*.73),coolwash,9469,86,1.103)
                    for i in [-1,1]:
                        box((xx+i,-.5*d-1.091,6.931),(1.272,.464,.297),windows[5 if style in (1,3) else 6])
                for sign in (-1,1):
                    for i in range(3,n,5):
                        box((sign*w*.473,-d*.509,i*pitch),(.181,.381,2.121),windows[5 if style in (0,2) else 6])
            if lod==0:
                # Stepped plant enclosures and a maintenance cage with a visible daylight gap.
                ybay=-.196*d
                for i in range(4):
                    k=(i-1.5)*.071*w-.236*w
                    box((k,ybay,h+2.051),(.058*w,.132*d,3.631),ironwork)
                    box((k,ybay,h+3.924),(.062*w,.144*d,.329),fascia)
                    for j in range(5):
                        box((k,ybay-d*.071,h+1.053+j*.536),(.046*w,.214,.191),fascia)
                for j in range(3):
                    px=-.301*w
                    py=-.307*d-j*.39
                    bar((px,py,h+.214),(px,py,h+1.486),.147,steelblue)
                    bar((px,py,h+1.486),(px+.302*w,py,h+1.486),.147,steelblue)
                    bar((px+.302*w,py,h+1.486),(px+.302*w,py,h+.287),.147,steelblue)
                for i in range(2):
                    px=.359*w;py=.049*d+i*.157*d
                    rail((px,py,h+.461),(px-.246*w,py,h+.461),fascia,.073,1.187,1.937)
                if int(abs(x))%3:
                    q=.223*w
                    for i in range(6):
                        box((q,-.417*d,h+.494+i*.254),(w*.339,.227,.134),fascia)
                    for j in (-1,1):
                        box((q+j*w*.158,-.414*d,h+1.772),(.211,.319,2.756),ironwork)
                    box((q,-.413*d,h+3.08),(w*.37,.334,.22),ironwork)
                    box((q,-.415*d-.073,h+3.053),(w*.198,.314,.092),windows[2])
                if int(abs(x))%5 in (1,3):
                    for j in (-1,1):
                        xx=w*.174*j
                        cyl((xx,d*.356,h+3.142),Z,.897,5.677,steelblue,12)
                        cyl((xx,d*.356,h+6.03),Z,1.014,.413,fascia,12)
                        cyl((xx,d*.356,h+6.26),Z,.813,.131,black,12)
                        box((xx,d*.356,h+4.637),(2.048,1.714,.136),windows[6])
            if style==1 and n>12:
                # Sloped equipment screen, ridge and a stepped vertical fin.
                a=.417*w;b=.341*d
                plate([(-a,h+.646),(a,h+.646),(a,h+3.451),(-a,h+9.488)],-b,.562,steelblue)
                bar((-a,-b-.03,h+9.488),(a,-b-.03,h+3.451),.264,windows[4])
                box((-.418*w,0,h+5.004),(.612,.711*d,9.283),fascia)
            if style==2:
                xx=w*.284
                box((xx,-d*.498,h*.531),(.155*w,3.613,h*1.061),ironwork)
                for i in range(2,n,2):
                    pane(xx,-d*.5-1.829,pitch*i,.077*w,.629,windows[6] if i%4 else windows[3])
            for partner in (0,-1 if x>0 else 1,1 if x>0 else -1,2):
                with space(T(O,rot(partner*90))):
                    u,v=(width,depth) if partner in (0,2) else (depth,width)
                    face=-.5*v
                    alt=lod if partner in (0,-1 if x>0 else 1) else (0 if lod==0 and y<380 and partner!=2 else 2)
                    framew=u*(.763 if style in (0,2) else .926)
                    cols=max(3,round(framew/(3.073 if style!=1 else 2.091)))
                    for i in range(2,n):
                        ww,dd=floorplate(i)
                        u,v=(ww,dd) if partner in (0,2) else (dd,ww)
                        face=-.5*v
                        framew=u*(.763 if style in (0,2) else .926)
                        z=pitch*(i+.451)
                        if i%7==0 and style!=0:
                            box((0,face-.293,z),(u+.38,1.157,.462),ironwork)
                            if alt==0:
                                for j in range(5):box((0,face-.377,z-.476-j*.293),(framew,.822,.123),fascia)
                            continue
                        chance=un(.182,.683)
                        if alt==2 and rnd()<.351:continue
                        colour=windows[mood if rnd()<.63 else rg.randrange(1,7)]
                        row(framew,face,z,pitch,cols,colour,chance,alt,style)
                    if alt<2:
                        for ix,(a,ww,dd) in enumerate(stages):
                            b=stages[ix+1][0] if ix+1<len(stages) else n
                            u,v=(ww,dd) if partner in (0,2) else (dd,ww)
                            face=-.5*v
                            length=(b-a)*pitch
                            center=(a+b)*pitch*.5
                            for i in range(-2,3):
                                box((i*u*.224,face-.343,center),(.211,.783,length-.157),ironwork)
                                if style in (0,2) and abs(i)==2:
                                    box((i*u*.229,face-.419,center),(.413,1.171,length+.182),mortar)
                            if style==2 and alt==0:
                                for i in range(max(a+1,2),b-1,3):
                                    z=pitch*i
                                    box((-.15*u,face-1.15,z),(u*.39,2.52,.434),steelblue)
                                    rail((-.34*u,face-2.367,z),(.036*u,face-2.367,z),fascia,.082,1.16,2.72)
                            if alt==0 and partner==0:
                                xpipe=-.421*u
                                for shift in (-.186,.186):
                                    cyl((xpipe+shift,face-.724,center),Z,.119,length,ironwork,7)
                                for k in range(a,b,2):
                                    box((xpipe,face-.792,k*pitch+.216),(.734,.511,.212),fascia)
                        # A street-level recessed loading bay and louvred plant room.
                        u,v=(width,depth) if partner in (0,2) else (depth,width)
                        face=-.5*v-.94
                        box((0,face-.691,6.814),(u+2.542,2.584,.37),fascia)
                        for k in [-1,0,1]:
                            xbay=k*u*.287
                            box((xbay,face-.083,3.171),(u*.269,.452,5.806),black)
                            if alt==0:
                                for stripe in range(8):
                                    box((xbay,face-.413,.573+.646*stripe),(u*.231,.317,.403),steelblue if k else smoke)
                                if k!=1:pane(xbay,face-.615,4.922,u*.181,.783,windows[1 if k==-1 else 3])
                            for j in (-1,1):
                                box((xbay+j*u*.128,face-.613,3.356),(.429,1.25,6.683),mortar)
                                bar((xbay+j*u*.122,face-.631,4.768),(xbay+j*u*.122,face-1.917,6.711),.136,ironwork)
                            box((xbay,face-1.317,6.533),(u*.173,.716,.169),windows[4 if k else 1])
    # Port operations wing, sawtooth-lit warehouses and loading dock canopies.
    def shed(x,y,w,d,h,variant):
        m=pick(walls[:3])
        with space(T((x,y,4))):
            box((0,0,h*.5),(w,d,h),m)
            n=max(3,round(w/9.15));pw=w/n;fy=-d*.5
            for k in range(n):
                cx=(k+.5)*pw-w*.5
                top=un(2.64,3.13)
                for j in range(6):
                    run=(j+.5)*d/6-d*.5
                    bar((cx-.5*pw,run,h+.09),(cx+.5*pw,run,h+top+.09),.154,fascia)
                    box((cx+.5*pw+.044,run,h+top*.677),(.097,d*.153,top*.431),smoke)
                    if variation.random()<.781:
                        box((cx+.5*pw+.084,run,h+top*.755),(.064,d*.137,top*.197),windows[variation.choice([2,5,6])])
                for v in (.17,.47,.82):
                    box((cx+pw*(v-.5),0,h+v*top+.061),(.134,d,.123),ironwork)
                for j in (-1,1):
                    box((cx+pw*.43,j*.436*d,h+top+.41),(.716,1.741,.774),ironwork)
                    cyl((cx+pw*.43,j*.436*d,h+top+1.083),Z,.326,.86,fascia,9)
                    cyl((cx+pw*.43,j*.436*d,h+top+1.561),Z,.491,.196,ironwork,10)
                plate([(cx-.5*pw,h-.029),(cx+.5*pw,h-.029),(cx+.5*pw,h+top)],fy,d,tar)
                bar((cx-.5*pw,fy-.101,h),(cx+.5*pw,fy-.101,h+top),.289,fascia)
                for j in range(3):
                    pane(cx+pw*.316,fy-.17,h+top*(.214+.177*j),pw*.243,.269,windows[5] if j!=1 else windows[6])
                box((cx,fy-.197,3.47),(pw*.767,.463,6.864),black)
                box((cx,fy-.485,3.41),(pw*.682,.199,6.566),steelblue)
                for j in range(10):box((cx,fy-.625,.603+j*.61),(pw*.674,.098,.115),ironwork)
                box((cx,fy-1.36,7.04),(pw*.822,3.323,.369),tar)
                if rnd()<.711:
                    box((cx,fy-2.961,6.844),(2.307,.214,.301),dimlit if k%4 else lampwhite)
                for sign in (-1,1):
                    bar((cx+pw*.362*sign,fy,5.16),(cx+pw*.362*sign,fy-2.59,6.851),.146,ballast)
                    box((cx+pw*.432*sign,fy-.232,h*.5),(.361,.754,h),fascia)
                for i in range(8,round(h),4):
                    with space(T((cx,0,0))):row(.797*pw,fy,min(h-1.331,i+1.407),3.436,4,pick(windows[1:6]),.646,0,0)
            for sign in (-1,1):
                with space(T(O,rot(90*sign))):
                    for z in range(5,round(h),5):
                        row(d*.897,-w*.5,z,4.053,round(d/2.23),pick(windows[:7]),.52,1,1)
            if y>250:
                practical((-.261*w,-.5*d-5.211,8.846),(-.154*w,-.5*d,h+2.316),warmwash if variant else coolwash,3901,116)
                practical((.39*w,-.5*d-6.11,h+4.07),(.213*w,-.5*d,7.261),coolwash if variant else warmwash,7342,96)
                practical((-.26*w,-.15*d,h+13.266),(.177*w,.075*d,h+2),coolwash if variant else warmwash,9384,102,1.89)
            if variant:
                hh=un(7.411,12.641)
                box((.291*w,.066*d,h+hh*.495),(.299*w,.721*d,hh),ironwork)
                box((.291*w,.066*d,h+hh),(.322*w,.761*d,.604),tar)
                for i in range(2):
                    with space(T((.291*w,-.295*d,0))):
                        row(w*.273,0,h+hh-2.306-i*3.082,3.014,6,windows[2],.65,0,1)
                aerial(.291*w,0,h+hh,6.16)
    with group('Q05  /  Bonded goods and serrated north lights',city):
        # Keep places for the viaduct, storage tanks, existing stacks and approach roads.
        for x,y,w,d,h,v in [(-409,295,46,36,15,1),(-312,298,34,29,19,0),(-213,298,43,36,17,1),(-112,307,39,31,21,0),(-48,304,59,34,18,1),(18,300,54,36,23,0),(88,306,47,34,17,1),(220,296,65,37,21,0),(394,291,44,37,15,1)]:
            shed(x,y,w,d,h,v)
        box((0,526,.554),(1532,301,6.616),tar)
    # Front blocks have all four elevations, integral brise-soleils and glazed rooftop machinery.
    with group('Q15  /  Basin offices',city):
        for args in [(-379,338,27,22,11,2,0,3),(-203,338,29,24,16,1,0,-7),(-124,350,27,26,12,0,0,8),
                     (-66,344,28,24,18,2,0,0),(-19,345,32,23,13,1,0,-11),(36,344,31,27,15,3,0,6),
                     (111,348,27,24,17,1,0,4),(196,339,32,23,10,0,0,-3),(246,342,25,23,13,2,0,10),
                     (321,351,27,28,12,0,0,-9)]:
            tower(*args)
    for order,(y0,amt,lod) in enumerate([(407,1.08,0),(486,1.33,1),(578,1.68,2)]):
        with group('Q16  /  Estuary district %d'%(order+1),city):
            x=-685.
            while x<666:
                w=un(19,36);d=un(18,32);x+=w*.5+un(12,26)
                n=int(un(7,15)*amt)
                if abs(x-126)<99 or abs(x+253)<97:n+=rg.randrange(4,10)
                if order>0 and (abs(x+105)<22 or abs(x-328)<31):n+=11
                tower(x,y0+un(-14,14),w,d,n,rg.randrange(4),lod,pick([-16,-8,0,0,3,12,24]))
                x+=w*.5

    # Vessel traffic centre. The ring of inclined windows overhangs a tapered support.
    def watchtower(x,y,h,az,a):
        with space(T((x,y,4),rot(az))):
            shell([(0,0,0,5.49,4.67),(3.5,0,0,5.37,4.65),(6.5,0,0,3.41,3.256),
                   (h-5.1,0,0,3.223,2.982),(h-3,0,0,4.36,3.67),(h-1.6,0,0,7.693,6.713),
                   (h,0,0,7.831,6.954)],mortar,12,.791,False)
            for c in (-1,1):
                box((c*2.077,-2.263,h*.5),(.799,.721,h*.872),ironwork)
                box((c*1.277,-2.861,h*.5),(.172,.362,h*.864),fascia)
            for j in range(5,int(h-5),3):
                pane(0,-3.291,j,1.91,.941,windows[pick([1,3,5,6])])
                box((0,-3.293,j-.547),(2.49,.33,.15),ironwork)
            for j in [h*.31,h*.62,h-.716]:
                r=7.989 if j>h-1 else 3.666
                cyl((0,0,j),Z,r,.499,steelblue,12)
                ring((0,0,j+.264),Z,r+.052,r-.326,.106,fascia,12)
            n=12
            for j in range(n):
                with space(T(O,rot(360*j/n))):
                    box((0,-7.806,h-.051),(4.409,1.731,.348),tar)
                    rail((-2.267,-8.597,h+.131),(2.267,-8.597,h+.131),fascia,.077,1.036,1.583)
                    # Inclined perimeter panels, individual shades, vertical spacing and stepped roof.
                    for i in [-1,0,1]:
                        pane(i*1.201,-6.901,h+2.587,1.143,2.437,
                             windows[a if rnd()<.5 else pick([2,4,5,6])] if rnd()<.714 else smoke,.947)
                        bar(((i-.5)*1.202,-6.985,h+1.302),((i-.5)*1.202,-7.932,h+3.936),.117,ironwork)
                    bar((-1.812,-6.941,h+1.235),(-2.11,-7.957,h+4.017),.242,fascia)
                    if j%3==1:
                        box((0,-8.068,h+.117),(1.796,.314,.197),windows[7])
                        box((0,-8.411,h+4.228),(.972,.151,.122),windows[3])
            cyl((0,0,h+.619),Z,7.075,1.231,steelblue,n)
            cyl((0,0,h+2.593),Z,6.878,2.771,smoke,n,7.91)
            cyl((0,0,h+4.281),Z,8.993,.752,tar,n)
            cyl((0,0,h+4.879),Z,8.71,.54,fascia,n,6.41)
            cyl((0,0,h+5.713),Z,4.132,1.342,ironwork,n)
            ball((1.41,-.641,h+7.711),2.093,mortar,14,8)
            aerial(-2.14,.83,h+6.381,6.284)
            for j in range(6):
                cyl((0,0,h+5.719+j*.136),Z,4.219,.072,fascia,n)
            for direction in (0,90,180):
                with space(T(O,rot(direction))):
                    practical((0,-6.757,h-2.046),(0,-3.02,h-9.419),warmwash if direction==90 else coolwash,1751,91,.611)
                    practical((1.47,-9.23,h+7.131),(0,-6.11,h+1.272),coolwash,1441,101,1.034)
                    box((0,-6.752,h-1.991),(.84,.52,.31),windows[5])
            # Wall-mounted fire stairs climb around the seaward side.
            count=max(2,round((h-4.63)/3.72));rise=(h-4.63)/count
            for i in range(count):
                z=1.48+i*rise
                sign=1 if i%2 else -1
                x0=4.661
                box((x0,-2.437*sign,z),(2.391,2.172,.243),ballast)
                for k in range(12):
                    y0=sign*(-1.893+3.786*(k+.5)/12)
                    box((x0,y0,z+rise*(k+.5)/12),(1.79,.331,.147),fascia)
                for xx in [x0-.916,x0+.916]:
                    rail((xx,-1.891*sign,z),(xx,1.891*sign,z+rise),ironwork,.067,1.08,1.915)
                    bar((xx,-1.891*sign,z-.135),(xx,1.891*sign,z+rise-.135),.162,ironwork)
                for yi in [-1,1]:
                    box((x0+1.031,yi*2.952,z+.526*rise),(.154,.154,rise*1.074),ironwork)
                if i%3==0:box((x0+1.036,-2.792,z-.151),(.228,.382,.197),windows[0])
    with group('Q17  /  Vessel traffic centre',city):
        watchtower(52.44,161.82,29.162,-7,3)
        watchtower(-196.5,127.51,38.144,9,1)
    # Staff galleries bridge the clear aisles. The vehicle lanes underneath stay open.
    def dispatch(x,y,w,d,n,m):
        with space(T((x,y,4))):
            for i in (-1,1):
                for sign in (-1,1):
                    box((i*w*.376,sign*d*.373,6.997),(1.129,1.172,14.049),mortar)
                    bar((i*w*.376,sign*d*.373,8.81),(i*w*.21,sign*d*.382,14.061),.583,ironwork)
            box((0,0,14.721),(w,d,1.722),tar)
            h=15.613+n*3.711
            box((0,0,(h+15.24)*.5),(w,d,h-15.24),m)
            roof(w,d,h,0)
            for j in range(4):
                with space(T(O,rot(90*j))):
                    u,v=(w,d) if j%2==0 else (d,w)
                    for i in range(n):
                        z=17.092+i*3.711
                        row(u-.791,-v*.5,z,3.611,round(u/2.522),pick(windows[1:6]),un(.36,.81),0,3)
                        box((0,-v*.5-.274,z+1.18),(u+.75,1.122,.216),ironwork)
                    box((0,-v*.5-.577,15.552),(u+2.906,1.709,.242),fascia)
                    rail((-.5*u-1.334,-v*.5-1.329,15.699),(.5*u+1.334,-v*.5-1.329,15.699),fascia,.066,1.165,2.093)
                    for k in range(round(u/3.297)):
                        xx=3.297*(k-(round(u/3.297)-1)*.5)
                        bar((xx,-v*.481,14.019),(xx,-.5*v-1.378,15.371),.117,ironwork)
                        if k%3==1:box((xx,-.5*v-.31,13.964),(1.406,.641,.152),windows[7])
                    for i in (-1,1):
                        box((i*(u*.5-.116),-.5*v-.047,14.381),(.39,.514,.391),windows[0])
            practical((.163*w,-d*.5-4.726,14.14),(.134*w,-d*.5,h),coolwash if x>0 else warmwash,1854,92,.637)
            box((-.291*w,0,8.311),(4.17,d*.573,16.613),ironwork)
            for k in range(5):
                pane(-.291*w,-d*.294,2.16+k*2.676,2.813,.826,windows[6] if k%2 else smoke)
            for k in range(3):
                xx=w*.5-.997-k*1.36
                cyl((xx,-.5*d-.512,(h+15.81)*.5),Z,.155,h-14.229,ironwork,8)
    with group('Q18  /  Terminal operations galleries',city):
        dispatch(-89,198.77,28.226,8.179,3,steelblue)
        dispatch(118,174.99,32.042,8.468,2,oxidewall)
        dispatch(16,223.168,21.361,8.511,3,mortar)
        dispatch(-17,175.24,26.17,8.057,2,ironwork)
        dispatch(206,125.98,31.17,7.843,4,ironwork)
    # Low ship-repair district on the open sides of the skyline.
    with group('Q19  /  Longshore flats',city):
        for sign in (-1,1):
            for j in range(5):
                with space(T((sign*(343.12+68*(j%2)),99+j*34,0),rot(-sign*86))):
                    shed(0,0,un(25,29),un(25,31),un(13,19),j%2)
            for j in range(5):
                tower(sign*(383.21-37*(j%2)),99+j*34,23,18,rg.randint(8,16),j%4,0,-sign*68)
    # Fit the machinery to the actual world rotation of each existing conveyor tower.
    plant=next(o for o in city.objects if o.name.startswith('Q14 '))
    roofverts=[plant.matrix_world@v.co for v in plant.data.vertices if abs(v.co.z-44.1855)<.002]
    with group('Q21  /  Conveyor galleries, control rooms and silo tops',city):
        for x0,y0 in [(-172,179.4),(-81,260),(69,261),(169,161),(216,217)]:
            deck=[v for v in roofverts if (v.x-x0)**2+(v.y-y0)**2<30**2]
            if len(deck)!=4:continue
            centre=sum(deck,O.copy())*.25
            yaw=(atan2(centre.y-y0,centre.x-x0)-atan2(-2,18))/D
            with space(T((centre.x,centre.y,0),rot(yaw))):
                # Beacon sits in a raised well, surrounded by an accessible roof.
                box((0,0,44.244),(8.071,7.924,.221),tar)
                for k in range(4):
                    with space(T(O,rot(90*k))):
                        rail((-3.873,-3.807,44.346),(3.823,-3.807,44.346),fascia,.068,1.047,1.579)
                        for j in range(5):
                            xj=(j-2)*1.419
                            box((xj,-3.811,42.887),(1.347,.351,1.946),steelblue)
                            pane(xj,-4.003,42.884,1.183,1.263,windows[variation.choice([1,2,4,5,6])] if variation.random()<.69 else smoke)
                            pane(xj,-4.094,42.884,1.181,1.262,pane_glass)
                            box((xj-.596,-4.063,42.886),(.118,.251,1.509),ironwork)
                            box((xj+.097,-4.118,43.073),(.089,.137,1.161),ironwork)
                            box((xj,-4.121,43.28),(1.17,.139,.081),ironwork)
                        box((0,-3.874,43.87),(7.827,1.154,.231),fascia)
                        box((0,-3.924,42.086),(7.811,.924,.236),ironwork)
                        box((0,-4.17,41.311),(8.991,1.794,.267),steelblue)
                        rail((-4.74,-4.901,41.44),(4.74,-4.901,41.44),fascia,.068,1.053,1.877)
                        for i in range(5):
                            xx=(i-2)*1.599
                            bar((xx,-3.079,39.96),(xx,-4.891,41.189),.119,ironwork)
                        box((0,-4.892,41.18),(1.163,.239,.197),windows[0] if k%2 else windows[3])
                        for i in range(1,6):
                            z=6+i*6.231
                            rail((-3.677,-3.473,z+.353),(3.677,-3.473,z+.353),fascia,.083,1.145,1.873)
                            for shift in (-3.189,3.189):
                                box((shift,-3.404,z+3.134),(.263,.262,6.248),ironwork)
                            bar((-3.29,-3.483,z+.386),(3.259,-3.483,z+5.839),.18,steelblue)
                            if i%2==0:box((0,-3.688,z-.354),(1.856,.386,.153),windows[5])
                        for side in (-1,1):
                            box((side*3.723,-3.971,42.889),(.274,.436,2.616),fascia)
                            cyl((side*3.176,-3.317,22.191),Z,.133,37.19,fascia,8)
                for i in range(2):
                    with space(T((2.417,1.86-i*3.714,44.361))):
                        box((0,0,.732),(1.791,2.736,1.432),steelblue)
                        for k in range(5):
                            box((0,-1.368,.181+k*.258),(1.63,.124,.078),ironwork)
                        cyl((0,0,1.538),Z,.669,.218,black,16)
                        ring((0,0,1.687),Z,.742,.626,.132,fascia,16)
                        for k in range(5):box((0,(k-2)*.221,1.739),(1.151,.097,.101),fascia)
                aerial(-2.417,1.243,44.421,4.688)
                for j in range(8):
                    cyl((0,0,44.937+j*.393),Z,.739,.148,fascia if j%3 else ironwork,16)
                ring((0,0,47.601),Z,.809,.613,.247,ironwork,18)
                for j in range(5):
                    a=j*tau/5
                    cyl((.637*cos(a),.637*sin(a),47.971),Z,.039,.738,ironwork,7)
                ring((0,0,48.3),Z,.549,.441,.079,ironwork,18)
                box((-1.746,-1.437,44.586),(2.046,1.019,.482),ironwork)
                for z in (44.89,45.098):
                    for yy in (-1.079,-1.401,-1.734):
                        bar((-1.901,yy,z),(.484,yy,z),.119,fascia)
                for j in range(5):
                    z=6.313+j*6.231
                    for sign in (-1,1):
                        a=-2.396*sign
                        for i in range(12):
                            yy=a*(1-2*(i+.5)/12)
                            box((sign*.927,yy,z+3.116*(i+.5)/12+(3.116 if sign<0 else 0)),(1.427,.423,.138),fascia)
                        rail((sign*1.642,a,z+(3.116 if sign<0 else 0)),(sign*1.642,-a,z+(6.231 if sign<0 else 3.116)),fascia,.065,1.041,1.312)
                    box((0,2.829,z+3.119),(3.641,1.247,.182),ironwork)
                practical((2.373,-7.126,45.639),(-.227,-2.831,41.229),warmwash,1777,97,.881)
                practical((-3.718,5.832,50.143),(0,0,44.241),coolwash,2124,108,.826)
                practical((4.829,-7.837,34.632),(0,0,18.304),coolwash,3411,76,1.237)
                # Independent height of each group of drums, discovered from the original shell.
                caps=[v.co.z for v in plant.data.vertices if abs(v.co.x-x0)<6 and abs(v.co.y-y0)<5 and 25<v.co.z<45]
                if caps:
                    z=max(caps)
                    for tx in (-27.415,-18,-8.585):
                        for i in range(12):
                            ang=tau*i/12
                            a=(tx+4.147*cos(ang),2+4.147*sin(ang),z-1.074)
                            b=(tx+4.147*cos(ang+tau/12),2+4.147*sin(ang+tau/12),z-1.074)
                            rail(a,b,fascia,.061,.984,2.758,False)
                            cyl((a[0],a[1],.5*z+1.739),Z,.101,z-5.641,ironwork,7)
                        cyl((tx,2,z+.143),Z,.832,.871,steelblue,14)
                        cyl((tx,2,z+.607),Z,.951,.116,fascia,14)
                    practical((-23.271,-11.814,z+1.62),(-16.118,1,z-12.746),warmwash,7150,104,1.711)
    # Tower floor plates, corners and roof thresholds remain visible in reflections.
    say('Basin architecture',sum(len(ob.data.polygons) for ob in city.objects if ob.type=='MESH' and ob.name.startswith(('Q05','Q15','Q16','Q17','Q18','Q19','Q21'))),'faces')
tidal_architecture()
