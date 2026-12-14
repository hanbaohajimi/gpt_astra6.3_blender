# Moving bridges are fitted only after both articulated bodies have been placed.
for side in sides():
    t=pel@mirror(side);u=thighT[side]@mirror(side)@along(knee,hip,rot(9)@X)
    with group('P09  /  Pinned telescopes'+tag(side),lower):
        for i in [-1,0,1]:
            a=t@V((5.706+i*1.173,-2.439,31.28))
            b=u@V((i*1.154,-3.42 if not i else -3.06,13.436))
            d=unit(b-a);L=(b-a).length
            rod(a,b,.32,silver,32)
            rod(a,a+.29*L*d,.411,iron,32)
            for h in [.117,.16,.209,.265,.296]:cyl(a+L*h*d,d,.445,.091,bronze if h==.296 else gun,28)
            for h,wa,l,mat in [(.403,.42,.107,steel),(.448,.46,.284,iron),(.644,.45,.31*L,brass if i==0 else bronze),(.487,.466,.152,zinc),(.546,.467,.052,gun),(.748,.466,.059,steel),(.793,.489,.225,iron),(.884,.534,.71,slate),(.815,.548,.109,steel),(.952,.521,.214,iron)]:
                cyl(a+L*h*d,d,wa,l,mat,24)
            rod(a+L*.82*d,b,.45,gun)
            for j in sides():
                axis=(t.to_3x3()@X)*j
                rod(a+L*.542*d+axis*.417,a+L*.752*d+axis*.417,.049,zinc)
            if i!=0:
                p=t@V((5.706+i*1.815,-1.617,32.137))
                umbilical([p,p+V((.34*i*side,-1.877,-2)),b+V((.877*i*side,-.841,2)),b+V((.421*i*side,0,0))],.132)
        for i in sides():
            a=t@V((5.774+1.774*i,1.824,31.611))
            b=u@V((1.63*i,2.432,11.878))
            link(a,b,.343,iron)
            umbilical([a,a+V((-.85*side,1.76,-.364)),b+Z*4.16+Y*1.367,b],.161,rubber)
        with space(u):
            inset(front(-3.139),[(-1.231,13.51),(1.23,13.51),(1.47,14.16),(.947,14.652),(-.936,14.652),(-1.47,14.16)],slate,0,.214,.087,steel)
            for i in [-1,1]:bolt((.863*i,-3.361,14.214),-Y,.117,zinc)
