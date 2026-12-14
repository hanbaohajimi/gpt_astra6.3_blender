pauldron=[(9.5,.25,50.76,2.47,2.28,-70,70),(10.28,.1,50.56,3.16,3.13,-92,99),(11.63,.04,50.42,3.846,3.5,-107,121),(13.82,0,50.21,4.17,3.72,-126,132),(15.15,0,49.89,4.22,3.7,-133,139),(16.2,.1,49.42,4.02,3.32,-142,143),(16.87,.21,48.82,3.52,2.77,-132,132)]
def roof(x,a,h=0):
    xx,y,z,ry,rz,t0,t1=interp(pauldron,float(np.interp(x,[r[0] for r in pauldron],range(len(pauldron)))))
    return V((x,y+(ry+h)*sin(a*D),z+(rz+h)*cos(a*D)))
def roofband(x1,x2,a1,a2,off,th,m,num=9):
    solid(lambda u,v,k:roof(mix(x1,x2,u),mix(a1,a2,v),off-th*k),num,max(2,int(abs(a2-a1)/6)),m)
# Clavicular overhangs, shoulder pin surround, collar keyways and upper chest.
# Work on a net of analytic coordinates with open breaks and lightly rolled perimeter rails.
with space(turn):
    with group('H02b  /  Dive collar',helm):
        co=curve_profile([(51.55,0,-.69,5.19,4.84,1),(51.89,0,-.69,5.24,4.9,1),(53.14,0,-.83,4.11,4.07,1),(53.72,0,-.85,3.64,3.59,1)],True)
        for j in range(20):
            a=j*18
            wrap([(53.517,0,-.85,3.941,3.894,a+.815,a+17.365),(53.695,0,-.85,3.71,3.68,a+.815,a+17.365)],gun,.139,7)
            wrap([(53.611,0,-.85,3.874,3.821,a+1.217,a+16.927),(53.666,0,-.85,3.8,3.766,a+1.217,a+16.927)],zinc,.159,7)
        for side in sides():
            with space(mirror(side)):
                for i in [0,1,2]:
                    a=47+i*23
                    inset(co,[(a,51.884),(a+18,51.887),(a+21,52.294),(a+19,53.397),(a+2.16,53.432),(a,53.285)],slate if i!=1 else blue,.028,.151,.077,tin,5)
                    for u in [a+4,a+15]:bolt(co(u,53.219,.184),co(u,53.219,.281)-co(u,53.219,0),.057,zinc)
                    contour(co,[(a+1.5,52.127),(a+18.7,52.127)],.175,.017,steel,7)
                for a in [18.1,26.44,34.78,42.63]:
                    bolt(co(a,53.28,.045),co(a,53.28,.093)-co(a,53.28,0)+Z*.052,.063,zinc)
                for i in range(3):
                    bar((.349+.117*i,-5.965,52.097),(.571+.117*i,-5.968,52.673),.047,gun)
                contour(front(-5.792),[(.052,53.27),(1.132,52.62),(.983,51.936),(.177,51.611)],.031,.042,steel)
                bolt((1.018,-5.802,52.393),-Y,.075,iron)
                with space(T((2.75,-4.61,52.34),rot(31)@rot(-34,'X')@rot(-11,'Y'))):
                    for j in sides():
                        box((j*.877,-.261,0),(.172,.302,.848),navy,rot(8*j,'Y'))
                        bolt((j*.895,-.411,.128),-Y,.046,zinc)
                        box((0,-.313,j*.331),(1.693,.237,.116),slate)
                    for k in range(5):box((-.587+.293*k,-.315,0),(.025,.063,.473),iron)
    for side in sides():
        with space(mirror(side)):
            # Distinctive domed side plate and heavy gasket from front to rear shield.
            with group('S09  /  Rounded crown coupling'+tag(side),helm):
                ring((17.151,0,51.05),X,2.036,1.62,.483,iron,64)
                ring((17.391,0,51.05),X,1.973,1.76,.148,brass,64)
                for j in range(32):
                    a=11.25*j
                    ring((17.498,0,51.05),X,1.916,1.666,.141,gun if j%4 else steel,4,a+.677,a+10.52)
                    if j%4==1:
                        bolt((17.605,1.811*cos((a+5.6)*D),51.05+1.811*sin((a+5.6)*D)),X,.075,rust)
                ring((17.525,0,51.05),X,1.648,1.506,.26,zinc,60)
                ring((17.614,0,51.05),X,1.519,1.385,.212,dark,60)
                ball((17.572,0,51.05),(.62,1.419,1.419),slate,40,20)
                for j in range(4):
                    with space(T((17.58,0,51.05),rot(45+j*90,'X'))):
                        tube([(.619*cos(k*D),1.409*sin(k*D),0)for k in range(0,91,5)],.03,gun)
                cyl((18.194,0,51.05),X,.153,.049,iron,16)
                for a in [-2,9,20,31]:
                    roofband(11.151,16.375,a,a+2.1,.294,.191,iron)
                for x in [11.25,15.698,16.209]:
                    roofband(x,x+.117,-25,46,.335,.36,steel,3)
                for j in sides():
                    link((16.913,j*.873,49.241),(16.33,j*1.033,46.267),.344,steel)
                    link((16.877,j*1.441,49.771),(16.681,j*1.596,46.536),.197,bronze)
                    umbilical([(16.33,j*1.618,50.77),(17.664,j*2.472,48.08),(17.37,j*.627,45.478),(15.67,j*.951,45.54)],.137)
                    box((16.54,j*.84,47.274),(.967,1.251,.529),brass,rot(-9,'Y'))
            with group('S10  /  Folded pauldron rims'+tag(side),helm):
                for j in sides():
                    with space(M.Diagonal((1,j,1,1))):
                        for a,b in [(1.15,2.456),(2.48,5.346),(5.43,6.663)]:
                            inset(spa,[(a,.915),(a,.988),(b,.997),(b,.924)],slate,.001,.16,.123,tin,6)
                            contour(spa,[(a,.989),(b,.997)],.147,.034,red,9)
                        contour(spa,[(1.336,.198),(2.18,.101),(4.33,.025),(5.889,.025),(6.811,.053)],.037,.069,slate,6)
                        contour(spa,[(1.417,.198),(2.24,.111),(4.33,.032),(5.889,.032),(6.811,.058)],.097,.017,zinc,6)
                        inset(spa,[(.189,.274),(.342,.909),(1.072,.934),(2.17,.913),(2.081,.817),(1.351,.746),(.961,.284)],navy,0,.174,.067,tin,5)
                        for a,b in [(1.282,.873),(.657,.311),(5.617,.934),(4.39,.934),(2.645,.943)]:bolt(spa(a,b,.172),-Y,.086,iron,True)
                        if j<0:
                            inset(spa,[(2.651,.392),(2.783,.834),(4.59,.85),(5.135,.706),(5.122,.344),(3.036,.302)],blue,0,.185,.047,tin,6)
                            grate(lambda x,y,d:spa(3.913+y,.589+x/6.42,d),0,0,1.791,1.03,5,.191,iron)
                        for i in [0,1,2]:
                            contour(spa,[(5.763,.282+.041*i),(6.091,.315+.041*i)],.063,.043,sand)
            with group('T16  /  Chest return lips'+tag(side),torso):
                inset(shellpos,[(3.25,44.64),(4.042,44.428),(6.943,44.793),(8.317,45.474),(8.596,45.784),(6.651,45.285),(4.133,45.186)],slate,-.036,.197,.082,tin,7)
                inset(shellpos,[(4.408,49.218),(7.423,49.433),(8.849,49.715),(9.066,50.118),(8.809,50.663),(5.55,50.237)],navy,.025,.184,.093,tin,6)
                contour(shellpos,[(4.647,49.377),(7.364,49.616),(8.823,49.881)],.211,.026,steel,9)
                contour(shellpos,[(4.669,44.883),(6.576,45.014),(7.49,45.286)],.197,.033,gun,6)
                for x,z in [(4.916,45.02),(6.408,44.977),(7.423,45.244),(7.294,49.782),(8.537,50.033)]:
                    bolt(shellpos(x,z,.224),(.57,-1,0),.077,steel,True)
                grate(shellpos,7.047,45.931,1.152,.615,3,.087,zinc)
                for i in range(3):
                    with space(T((5.15+i*.818,-5.23+i*.323,51.47+.1*i),rot(22)@rot(-27,'X')@rot(-16,'Y'))):
                        for k in range(3):box((0,-.461,.056-.101*k),(.301,.056,.055),iron)
                with space(T((6.39,-1.42,52.87),rot(-12)@rot(11,'X')@rot(11,'Y'))):
                    inset(topface(.17),cropped(0,0,1.61,2.843,.419),iron,-.012,.117,.081,tin,4)
                    for k in sides():
                        ring((0,k*.625,.393),Z,.574,.456,.202,zinc,36)
                        cyl((0,k*.625,.391),Z,.452,.054,rubber,36)
                        ring((0,k*.625,.425),Z,.386,.342,.024,steel,36)
                        for h in [-.183,0,.183]:box((0,k*.625+h,.443),(.623,.041,.032),gun)
                for i in [0,1,2]:
                    umbilical([(9.41,-1.829,48.827),(11.362,-4.129,47.223),(7.531,-4.162-i*.172,43.812),(6.77-i*.481,-3.282,42.2-i*.69)],.159,rubber if i!=1 else iron)
