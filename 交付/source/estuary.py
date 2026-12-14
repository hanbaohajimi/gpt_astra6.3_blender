# Vary the density and character of the horizon along the bay. No backplates.
rand=random.Random(31443)
rw=rand.uniform
window=[epaint('Littoral / office %s'%j,c,p) for j,(c,p) in enumerate([((1,.526,.175),2.47),((1,.729,.479),1.71),((.491,.774,1),1.334),((.522,.703,.788),.418),((.086,.249,.32),.171),((1,.316,.046),2.79)])]
rock=basic('Warehouses / Soot',(.015,.026,.039),.24,.486)
slabs=[rock,bilge,wetdeck,craneBlue,ballast]
# The former rectangular window walls have been replaced by individually set-back bays.
strip_objects(city,{'Q08'})
with group('Q12   /   Tidal basin, pilot tower and grouped high-rise blocks',city):
    for jj,ycenter in enumerate([356,462,584]):
        x=-594
        while x<590:
            height=rw(19,57)+jj*rw(9,24)
            w=rw(15,34);d=rw(14,32);x+=w*.5+rw(2,16)
            if (abs(x-116)<60 or abs(x+173)<90) and jj==2:height*=1.58
            y=ycenter+rw(-24,24)
            if rand.random()<.16:x+=21;continue
            k=rand.randrange(6);wall=rand.choice(slabs[:3]);pitch=rw(3.25,4.3)
            with space(T((x,y,0),rot(rand.choice([0,-11,17,7,31])))):
                box((0,0,height*.5),(w,d,height),wall)
                box((0,0,height+.45),(w+.56,d+.694,.961),ballast)
                for i in range(rand.randint(1,5)):
                    r=rw(.94,4.307);hh=rw(2,7)
                    box((rw(-.311,.311)*w,rw(-.29,.29)*d,height+.77+.5*hh),(r*1.76,r*1.31,hh),rock)
                if k==2 or height>109:
                    h=rw(7,16)
                    box((w*.11,d*.06,height+.5*h),(w*.678,d*.756,h),rock)
                    box((w*.11,d*.06,height+h),(w*.699,d*.77,.394),rand.choice(window[:4]))
                    cyl((0,0,height+h+5),Z,.391,12,ballast,8,.125)
                    ball((0,0,height+h+11),.429,flashlight,8,5)
                if k in (0,2,3):
                    for i in sides():
                        box((i*w*.479,-d*.493,height*.5),(w*.083,2.393,height+.683),rock)
                        if k==0:box((i*w*.397,-d*.515,height*.574),(.319,.514,height*.763),window[3])
                for sg in (0,1 if x<0 else -1):
                    with space(T(O,rot(sg*90))):
                        u,v=(w,d) if sg==0 else (d,w)
                        n=rand.randint(5,11);dx=(u-2.41)/n
                        for i in range(2,int(height/pitch)):
                            z=(i+.144)*pitch
                            if rand.random()<.311:continue
                            lum=rand.choice(window[:5]);irregular=rw(.27,.81)
                            if k==2 and i%3==0:
                                box((0,-v*.5-.132,z),(u*.892,.339,.496),lum);continue
                            if i%5==3:box((0,-v*.5,z+1.382),(u,.617,.413),rock)
                            if sg!=0 and rand.random()<.52:continue
                            for col in range(n):
                                if rand.random()<irregular:continue
                                box(((col+.5-n*.5)*dx,-.5*v-.126,z),(dx*rw(.408,.882),.271,pitch*rw(.19,.526)),lum if rand.random()<.741 else rand.choice(window))
            x+=.5*w
# Viaduct follows a shallow curve behind the stacks
with group('Q13   /   Causeway',city):
    def road(i):
        return V((i*13.2,249.28+12.7*sin(.123*i+.21),22.61+3.471*cos(.131*i-.712)))
    for i in range(-26,27):
        p=road(i);q=road(i+1);u=unit(q-p);v=unit(Z.cross(u))
        bar(p,q,12.86,ballast,2.242,v)
        for j in sides():
            bar(p+v*j*6.26+Z*1.524,q+v*j*6.26+Z*1.524,.463,rock,1.05,v)
        if i%3==0:
            box((p.x,p.y,p.z*.5),(2.873,9.643,p.z),ballast)
            rod(p,p+Z*9,.101,salt,6)
            for j in sides():
                bar(p+Z*9,p+Z*9.577+j*v*3.44,.182,ballast)
                box(p+Z*9.48+j*v*3.422,(.917,1.382,.314),dimlit)
        if rand.random()<.613:
            x=mix(p,q,rw(.113,.781));j=rand.choice([-1,1])
            x+=v*j*3.22+Z*2.04
            bar(x-2*u,x+2*u,2.088,wetdeck,1.867,v)
            for sig in sides():box(x+2.13*j*u+.641*sig*v,(.311,.47,.328),lampwhite if j>0 else brake)
# Bulk transfer silos, pipe racks and service towers just beyond the loading lanes
with group('Q14  /  South works',city):
    for x0,y0 in [(-172,179.4),(-81,260),(69,261),(169,161),(216,217)]:
        with space(T((x0,y0,0),rot(rand.choice([-14,8,0])))):
            h=rw(26,39)
            for i in range(-1,2):
                x=9.415*i
                cyl((x,0,h*.5+1),Z,4.44,h,steel,20)
                cyl((x,0,h+1.66),Z,4.43,1.432,rock,20,1.383)
                for j in range(4):cyl((x,0,7.43+.213*j*h),Z,4.53,.337,ballast,20)
                for j in sides():rod((x+j*.434,-4.469,4),(x+j*.434,-4.469,h),.098,warning,6)
            box((0,0,h+2.61),(32.191,3.811,.631),ballast)
            rail((-15,-1.843,h+2.964),(15,-1.843,h+2.964),salt,.104)
            for j in range(6):
                z=6+j*6.231
                box((18,-2,z),(7.611,7.322,.69),craneBlue)
                box((18,-5.927,z-.413),(2.486,.533,.52),lampwhite if j%3==2 else dimlit)
                for i in sides():
                    bar((18+3.416*i,-5.297,z),(18-3.416*i,-5.297,z+6.111),.244,ballast)
                    box((18+3.416*i,-5.451,z+3.106),(.618,.629,6.239),ironred)
            box((18,-2,42.82),(7.611,7.322,2.731),rock)
            cyl((18,-2,45.78),Z,.62,4,ballast,8);ball((18,-2,47.762),.634,brake)
            for j in range(4):
                bar((-13.43,-6,9.312+j*.775),(16,-6,9.312+j*.775),.456,steel)
            for j in range(6):box((j*5.118-12,-6.375,8.816),(1.057,.326,.43),dimlit)
# Dim the uniformly bright port signage. Local pools of light do the work.
for nm,gain in [('Terminal   /   Sodium',.612),('Terminal   /   Arc',.679),('Terminal   /   Windows',.481),('Terminal   /   Windows II',.525)]:
    for node in bpy.data.materials[nm].node_tree.nodes:
        if node.type=='EMISSION':node.inputs[1].default_value*=gain
