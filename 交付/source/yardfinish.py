"""Quayside rain, paint and fittings. All cargo skins stay in their original local frames."""
def finish_yard():
    import random
    r=random.Random(340061)
    def finish_freight(m):
        # Variation rides with each box when the freighter rolls.
        g=Graph(m.node_tree)
        a=g.math;v=g.vec
        tc=g.n('ShaderNodeTexCoord').outputs
        p=tc['Object'];u,vv,w=g.sep(tc['Generated'])
        seed=g.n('ShaderNodeObjectInfo').outputs['Random']
        q=v('ADD',p,g.comb(a('MULTIPLY',seed,83),a('MULTIPLY',seed,29),a('MULTIPLY',seed,59)))
        rain=g.noise(v('MULTIPLY',q,(3.7,3.7,.25)),1,3,.62,.061)
        chalk=g.noise(q,.63,4,.67)
        pits=g.noise(q,10.8,2,.618)
        top=g.ramp(w,[(.877,0),(.993,1)])
        def rim(x):
            return a('MINIMUM',x,a('SUBTRACT',1,x))
        dist=a('MINIMUM',a('MULTIPLY',rim(u),4.66),rim(w))
        edge0=g.ramp(dist,[(0,1),(.026,.66),(.058,0)])
        dull=a('MULTIPLY_ADD',seed,.45,.539)
        mottled=a('MULTIPLY',dull,a('MULTIPLY_ADD',chalk,1.08,.448))
        pigment=g.mix(1,tuple(m.diffuse_color)[:3],mottled,'MULTIPLY')
        faded=g.ramp(chalk,[(.44,0),(.69,.186)],'EASE')
        sun=g.mix(faded,pigment,(.232,.257,.269))
        dirt=g.ramp(rain,[(.376,.008),(.551,.072),(.678,.45),(.751,.87)])
        corrosion=a('MULTIPLY_ADD',edge0,g.ramp(pits,[(.36,.058),(.603,.588),(.734,.863)]),dirt)
        skin=g.mix(corrosion,sun,(.105,.037,.009))
        bottom=g.ramp(w,[(.004,.658),(.076,.266),(.322,0)])
        skin=g.mix(bottom,skin,(.014,.021,.024))
        skin=g.mix(a('MULTIPLY',edge0,g.ramp(pits,[(.568,0),(.717,.66)])),skin,(.32,.38,.397))
        # Folded roof panels, oxidised channels and broad patches of pooled water.
        x,y,z=g.sep(p)
        ribs=a('ABSOLUTE',a('SINE',a('MULTIPLY_ADD',x,pi/.83,5.418*pi/.83)))
        ridge=a('MULTIPLY',top,g.ramp(ribs,[(.071,1),(.266,.19),(.492,0)]))
        film=a('MULTIPLY',top,g.ramp(chalk,[(.367,1),(.541,.821),(.589,.07)]))
        skin=g.mix(a('MULTIPLY',ridge,.398),skin,(.034,.041,.039))
        rough=a('MULTIPLY_ADD',film,-.181,a('MULTIPLY_ADD',rain,.205,.249))
        n=g.bump(a('MULTIPLY_ADD',pits,.089,a('MULTIPLY_ADD',rain,.168,ridge)),.593,.0187)
        bs=g.bs(skin,.396,rough,a('MULTIPLY_ADD',film,.514,.205),n)
        put(bs.node.inputs['Coat Roughness'],a('MULTIPLY_ADD',film,-.103,.212))
        g.out(bs)
    for i in range(8):
        finish_freight(bpy.data.materials['ISO 40   /   '+str(i+1)])

    # Rain on the quay. A film covers the hollows; resurfacing strips stay rough.
    def hardstanding():
        g=Graph(tarmac.node_tree)
        m=g.math;v=g.vec
        geo=g.n('ShaderNodeNewGeometry').outputs
        p=geo['Position'];x,y,z=g.sep(p)
        up=g.ramp(g.sep(geo['Normal'])[2],[(.428,0),(.85,1)])
        def frac(t):
            k=m('FRACT',t)
            return m('MINIMUM',k,m('SUBTRACT',1,k))
        district=g.noise(v('MULTIPLY',p,(.114,.193,.267)),1,4,.626,.192)
        roughness=g.noise(p,2.7,2,.583,.019)
        grain=g.noise(v('MULTIPLY',p,(4.08,6.78,1.86)),1,3,.58)
        drift=g.noise(v('MULTIPLY',p,(.076,1.32,.089)),1,3,.616,.065)
        patches=m('MULTIPLY_ADD',drift,.235,m('MULTIPLY',district,.765))
        wet=m('MULTIPLY',up,g.ramp(patches,[(.391,1),(.481,.931),(.51,.068),(.584,.002)],'EASE'))
        vertical=g.noise(v('MULTIPLY',p,(2.035,.917,.136)),1,3,.589,.255)
        weep=m('MULTIPLY',m('SUBTRACT',1,up),g.ramp(vertical,[(.392,.016),(.611,.476),(.718,.792)]))
        row=m('MULTIPLY',y,1/5.66)
        along=m('MULTIPLY_ADD',x,1/8.157,m('MULTIPLY',m('FLOOR',row),.5))
        seam=m('MULTIPLY',up,g.ramp(m('MINIMUM',frac(row),frac(along)),[(0,.94),(.004,.751),(.009,0)]))
        surface=g.mix(roughness,(.042,.059,.063),(.162,.173,.176))
        surface=g.mix(m('MULTIPLY',wet,.693),surface,(.011,.027,.038))
        surface=g.mix(weep,surface,(.055,.023,.014))
        surface=g.mix(seam,surface,(.012,.015,.017))
        # Rain rings rise and fade on the pooled part of the roadway.
        clock=g.n('ShaderNodeValue',name='Seconds / storm').outputs[0]
        for f in [1,721]:key(clock,'default_value',f,(f-1)/24)
        linear(g.t)
        cells=g.n('ShaderNodeTexVoronoi',{'Vector':p,'Scale':2.48},feature='F1',voronoi_dimensions='2D').outputs
        age=m('FRACT',m('MULTIPLY_ADD',clock,2.186,g.sep(cells['Color'])[1]))
        distance=m('ABSOLUTE',m('MULTIPLY_ADD',age,-.396,cells['Distance']))
        ridge=m('MULTIPLY',g.ramp(distance,[(0,1),(.033,.661),(.087,0)]),m('SUBTRACT',1,age))
        ht=m('MULTIPLY_ADD',grain,.48,roughness)
        ht=m('MULTIPLY',ht,m('MULTIPLY_ADD',wet,-.847,1))
        ht=m('MULTIPLY_ADD',m('MULTIPLY',wet,ridge),.135,m('SUBTRACT',ht,seam))
        normal=g.bump(ht,.58,.027)
        satin=m('MULTIPLY_ADD',wet,-.289,m('MULTIPLY_ADD',drift,.153,.35))
        bs=g.bs(surface,.119,satin,m('MULTIPLY_ADD',wet,.686,.245),normal)
        put(bs.node.inputs['Coat Roughness'],m('MULTIPLY_ADD',wet,-.192,.273))
        put(bs.node.inputs['Coat IOR'],1.337)
        g.out(bs)
    hardstanding()


    # Detail only exposed boxes on the near side, preserving the original shared cargo meshes.
    cold=basic('Freight / Refrigeration unit',(.278,.345,.346),.562,.323,.17)
    zincplate=basic('Freight / Zinc trim',(.249,.296,.302),.801,.29,.302)
    chalk=basic('Freight / Load register',(.522,.551,.487),.22,.409,.12)
    loader=basic('Freight / Corner casting',(.081,.079,.071),.656,.266,.346)
    def fittings(owner,parent):
        cargo=[o for o in owner.all_objects if o.type=='MESH' and o.name.startswith('Container   /')]
        if not cargo:return
        tops={}
        for ob in cargo:
            x,y,z=ob.location
            tops[(round(x,2),round(y,2))]=max(z,tops.get((round(x,2),round(y,2)),-100))
        count=0
        with group(('808' if parent else 'Q15')+'  /  Stack castings and reefer fronts',owner,parent=parent):
            for ob in sorted(cargo,key=lambda o:o.name):
                x,y,z=ob.location
                top=z>=tops[(round(x,2),round(y,2))]-.02
                if parent:
                    if x<-21 or (y>1.45 and not top):continue
                elif abs(x)>117 or y>146 or (y>111 and not top):continue
                count+=1
                with space(T(ob.location)):
                    # Roof end rails glint on the uppermost box at each position.
                    for sig in sides():
                        if top:
                            box((5.955*sig,0,2.566),(.114,2.413,.054),loader)
                            box((5.778*sig,0,2.587),(.045,2.352,.034),zincplate)
                            box((0,1.188*sig,2.561),(11.67,.103,.073),loader)
                        if (parent and y<=0) or (not parent and y<112):
                            box((sig*5.917,-1.261,2.444),(.246,.094,.221),loader)
                            box((sig*5.917,-1.313,2.486),(.117,.017,.06),chalk)
                            box((sig*5.901,-1.258,.147),(.278,.076,.213),loader)
                    if not top and not (parent and y<-8):continue
                    # Raised door frames, corner placards and inset cooling fans.
                    d=-1 if parent or x>6 else 1
                    with space(mirror(d)):
                        box((6.101,0,1.302),(.072,.069,2.489),bilge)
                        for h in (.157,2.431):
                            box((6.096,0,h),(.064,2.405,.073),loader)
                        if r.random()<.185:
                            box((6.166,0,1.304),(.154,2.177,2.181),cold)
                            box((6.259,0,.706),(.077,1.939,.802),bilge)
                            for k in range(5):box((6.305,0,.361+.165*k),(.06,1.914,.05),zincplate)
                            for k in sides():
                                cyl((6.269,k*.493,1.75),X,.435,.066,bilge,12)
                                cyl((6.338,k*.493,1.75),X,.105,.119,zincplate,8)
                                for a in [0,60,120]:
                                    box((6.324,k*.493,1.75),(.048,.793,.049),zincplate,rot(a,'X'))
                            box((6.325,.762,1.201),(.105,.226,.056),warning)
                        else:
                            for k in sides():
                                box((6.11,k*.262,1.299),(.063,.056,2.227),zincplate)
                                for h in (.542,1.958):
                                    box((6.134,k*1.038,h),(.095,.217,.128),loader)
                            box((6.107,.921,.943),(.038,.326,.273),warning,rot(45,'X'))
                            box((6.114,-.897,2.111),(.047,.33,.174),chalk)
        say('Freight',owner.name,count,'exposed loads')
    fittings(ship,vessel)
    fittings(yard,None)

    # Lashing bridges anchored on either side of the exposed hold covers.
    with group('808   /   Lashing bridges and hatch seals',ship,parent=vessel):
        for bay in (26.202,65.505):
            for sign in sides():
                x=bay+sign*6.501
                for j in range(-5,6):
                    y=j*2.696
                    box((x,y,13.694),(.195,.142,2.964),zincplate)
                    bar((x,y-1.268,12.256),(x,y,14.712),.102,loader)
                    if j%2==0:box((x,y,15.272),(.278,.276,.206),warning)
                for z in (13.388,14.829):
                    box((x,0,z),(.176,29.219,.139),loader if z<14 else zincplate)
                for i in (-1,1):
                    x1=bay+sign*5.354
                    box((x1,11.894*i,13.148),(.687,4.73,.082),redoxide)
                    for k in range(6):
                        box((x1,i*(10.08+k*.683),13.203),(.647,.239,.039),warning,rot(sign*i*24))
            for y in [-12.4,-5.85,3.07,11.95]:
                box((bay,y,13.196),(9.674,.161,.144),bilge)
                for k in (-3.638,0,3.638):
                    box((bay+k,y,13.279),(.408,.27,.104),zincplate)

    # Fender reinforcements and dry-break conduit housings below the pier coping.
    with group('Q16   /   Berth bumpers and shore power',yard):
        for i in range(-23,24):
            x=i*8.12
            box((x+4.06,59.817,3.939),(8.091,.641,.117),loader)
            for h in (.654,1.469,2.386,3.063):
                box((x,58.763,h),(1.226,.217,.102),bilge)
            for j in sides():
                box((x+.644*j,58.83,1.79),(.154,.241,3.459),rubber)
                for h in (.879,2.895):
                    cyl((x+j*.45,58.727,h),Y,.09,.157,zincplate,8)
            if i%3!=0:
                box((x+4.029,59.375,1.757),(3.996,.336,1.409),bilge)
                for k in range(9):
                    xx=x+2.3+.422*k
                    box((xx,59.116,1.756),(.122,.202,1.389),loader)
                bar((x+1.982,59.063,2.486),(x+6.017,59.063,2.486),.153,zincplate)
            else:
                for j in sides():
                    xx=x+3.88+j*.356
                    tube([(xx,59.087,3.352),(xx,59.087,4.303),(xx,59.439,4.668),(xx,60.186,4.668),(xx,60.371,4.412),(xx,60.371,4.015)],.062,warning,7)
            if i%4==1:
                box((x+5.821,61.171,4.711),(1.938,1.233,1.382),cold)
                box((x+5.821,61.171,5.442),(2.047,1.411,.126),loader)
                for j in range(5):
                    box((x+5.752,60.552,4.425+j*.125),(1.324,.117,.057),bilge)
                box((x+6.628,60.5,5.237),(.167,.094,.12),dimlit)
                rope((x+5.821,60.524,4.336),(x+3.82,59.251,3.657),.059,.664)
        # Drainage pans sit beside the railway, clear of the truck lanes.
        for i in range(-12,13):
            x=i*12.19
            for y in [65.793,93.796]:
                box((x,y,4.032),(3.022,.694,.043),bilge)
                for k in range(11):
                    box((x-1.355+k*.271,y,4.068),(.079,.633,.061),zincplate)
            for y in [67.25,94.71]:
                box((x,y,4.151),(12.18,.139,.056),zincplate)
                for j in sides():
                    for k in range(6):
                        box((x-5.052+2.032*k,y+j*.173,4.158),(.298,.173,.051),loader)
    # Reels and weather shields on the shore side of each crane's travel bogies.
    for j,xc in enumerate((-116,-52,103)):
        own=next(c for c in gantry.children if c.name.endswith(str(j+6)))
        with group('G05   /   Cable drums and guide rollers',own):
            for side in sides():
                with space(T((xc,0,0))@mirror(side)):
                    for y in (67.25,94.71):
                        box((13,y-1.87,6.732),(7.915,.239,.723),loader)
                        for k in range(9):
                            box((9.81+k*.801,y-2.019,6.743),(.376,.098,.638),warning,rot(-31,'Y'))
                        for k in range(6):
                            cyl((9.58+1.283*k,y-1.651,5.004),Y,.329,.187,zincplate,10)
                        box((16.011,y,8.133),(2.962,3.854,.585),ballast)
                        cyl((16.176,y,9.713),Y,1.229,2.188,wiremat,20)
                        for k in sides():
                            cyl((16.176,y+k*1.151,9.713),Y,1.399,.156,ironred if j!=1 else craneBlue,20)
                            cyl((16.176,y+k*1.303,9.713),Y,.476,.281,zincplate,14)
                            cyl((16.176,y+k*1.511,9.713),Y,.234,.204,loader,12)
                        for k in range(6):
                            cyl((16.176,y-.831+.33*k,9.713),Y,1.25,.13,bilge,16)
                        tube([(17.339,y,9.713),(17.695,y,8.536),(17.696,y,5.276),(17.387,y,4.487),(16.639,y,4.208)],.097,wiremat,8)
finish_yard()
