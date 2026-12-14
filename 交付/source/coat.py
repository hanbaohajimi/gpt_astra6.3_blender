# Breakwater: wet marine paint over primer, surveyed in metre-scale object space.
coattree=next(n for n in bpy.data.node_groups if n.name.startswith('BREAKWATER'))
pat=next(i for i in bpy.data.images if i.packed_file and 'scoring' in i.name)
def surfaces(t):
    g=Graph(t);pig,met,satin,push,*_=g.n('NodeGroupInput').outputs
    a=g.math;v=g.vec
    def mul(x,y):return a('MULTIPLY',x,y)
    def add(x,y):return a('ADD',x,y)
    def inv(x):return a('SUBTRACT',1,x)
    def remap(f,x,y):return g.ramp(f,[(x,0),(y,1)],'EASE')
    coords=g.n('ShaderNodeTexCoord').outputs
    geom=g.n('ShaderNodeNewGeometry').outputs
    p=coords['Object'];worldpos=geom['Position']
    q=v('SCALE',p,scale=.122)
    marks=g.n('ShaderNodeTexImage',{0:q},'Tile / scores, iron run-off, orange peel',image=pat,projection='BOX',projection_blend=.138)
    scar,leach,grain=g.sep(marks.outputs[0])
    damp=g.noise(worldpos,.585,4,.64,.185)
    edgefield=g.noise(p,4.7,5,.724,.085)
    freckle=g.noise(p,18,2,.632,.099)
    run=g.noise(v('MULTIPLY',worldpos,(3.97,3.97,.268)),1.35,3,.69,.047)
    powder=g.noise(v('MULTIPLY',worldpos,(21,21,1.12)),1,3,.59,.013)
    pocket=g.n('ShaderNodeAmbientOcclusion',{'Distance':.381},'Powder trapped under flanges',samples=2,only_local=False).outputs['AO']
    cav=inv(pocket)
    tilt=g.sep(geom['Normal'])[2]
    sunward=remap(tilt,.31,.89)
    convex=remap(geom['Pointiness'],.516,.582)
    mask=add(mul(.62,edgefield),mul(.38,freckle))
    score=mul(scar,add(.217,mul(.57,edgefield)))
    salt=remap(add(mul(.78,damp),mul(.22,run)),.544,.709)
    pits=remap(add(mask,mul(.069,salt)),.612,.687)
    chin=a('MAXIMUM',push,convex)
    rub=a('MAXIMUM',mul(chin,remap(mask,.411,.558)),mul(pits,.91))
    metalshow=a('MAXIMUM',mul(.933,rub),mul(.798,score))
    rustbase=add(mul(leach,1.637),add(mul(run,.693),mul(powder,.307)))
    wash=mul(remap(rustbase,.581,.763),add(.334,mul(.632,salt)))
    oxides=mul(a('MAXIMUM',wash,mul(remap(add(mul(cav,.305),mask),.647,.811),.918)),inv(sunward))
    shade=add(.407,add(mul(.43,run),mul(.622,damp)))
    shade=mul(shade,add(.443,mul(.557,pocket)))
    paint=g.mix(1,pig,shade,'MULTIPLY')
    paint=g.mix(mul(remap(powder,.526,.673),.119),paint,(.198,.193,.152))
    ironoxide=g.mix(run,(.038,.012,.005),(.224,.061,.012))
    paint=g.mix(oxides,paint,ironoxide)
    bare=g.mix(freckle,(.096,.127,.157),(.525,.55,.548))
    paint=g.mix(metalshow,paint,bare)
    steelness=a('MULTIPLY_ADD',metalshow,.53,mul(met,inv(mul(oxides,.8))),clamp=True)
    # Reflections break on oxidised areas and become sharp in the lower drainage paths.
    film=remap(add(mul(damp,.427),mul(run,.573)),.398,.591)
    r=add(satin,add(mul(.093,cav),mul(.165,oxides)))
    r=add(r,add(.064,mul(film,-.119)))
    rough=a('MAXIMUM',.127,add(r,mul(metalshow,-.109)))
    ht=a('SUBTRACT',add(mul(grain,.43),mul(.784,freckle)),add(scar,add(pits,mul(.884,oxides))))
    normal=g.bump(ht,.412,.0061)
    pit=g.n('ShaderNodeTexVoronoi',{'Vector':worldpos,'Scale':21.22},voronoi_dimensions='3D',feature='F1').outputs[0]
    beads=mul(g.ramp(pit,[(0,1),(.171,.654),(.244,.01),(.257,0)],'EASE'),film)
    norm=g.bump(beads,.738,.0194,normal)
    clear=mul(add(.113,mul(film,.432)),inv(mul(oxides,.806)))
    bs=g.bs(paint,steelness,rough,clear,norm)
    put(bs.node.inputs['Coat Roughness'],add(.108,mul(.165,inv(film))))
    g.n('NodeGroupOutput',{0:bs});g.arrange()
surfaces(coattree)
# The stencil uses this same surface. Pinholes reveal the substrate instead of looking like white vinyl.
flaked=enamel('W4  /  chalked stencil',white,(.642,.71,.69),.21,.413,.056)
def scuff(mat):
    g=object.__new__(Graph);g.t=mat.node_tree
    node=next(n for n in g.t.nodes if n.type=='GROUP')
    p=g.n('ShaderNodeTexCoord').outputs['Object']
    n=g.noise(p,29.6,3,.656,.16)
    m=g.noise(p,4.1,4,.707)
    roll=g.ramp(g.math('MULTIPLY_ADD',n,.53,g.math('MULTIPLY',m,.47)),[(.534,0),(.612,1)],'EASE')
    put(node.inputs[0],g.mix(roll,(.637,.718,.762),(.031,.061,.089)))
    g.arrange()
scuff(flaked)
for ob in robot.all_objects:
    if ob.type!='MESH':continue
    for i,m in enumerate(ob.data.materials):
        if m==white:ob.data.materials[i]=flaked
for mat,k in [(navy,(.023,.052,.092)),(blue,(.056,.109,.158)),(azure,(.084,.153,.203)),(edge,(.097,.138,.179))]:
    n=next(n for n in mat.node_tree.nodes if n.type=='GROUP')
    put(n.inputs[0],k);mat.diffuse_color=(*k,1)
dark.diffuse_color=(.012,.017,.025,1)
