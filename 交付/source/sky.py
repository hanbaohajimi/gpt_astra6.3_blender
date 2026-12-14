# Photographic night, with procedural storm strata
world=s.world=bpy.data.worlds.new('GALE  /  South harbour')
world.use_nodes=True
world.color=(.024,.043,.069)
world.cycles.sampling_method='NONE'
def timevalue(g,speed=1,name='Seconds'):
    n=g.n('ShaderNodeValue',name=name)
    for f in [1,721]:key(n.outputs[0],'default_value',f,(f-1)/24*speed)
    linear(g.t)
    return n.outputs[0]
def storm():
    g=Graph(world.node_tree)
    v=g.n('ShaderNodeTexCoord').outputs['Generated']
    x,y,z=g.sep(v)
    zd=g.math('MAXIMUM',z,.002)
    samp=g.vec('SCALE',v,scale=g.math('DIVIDE',1,g.math('ADD',zd,.153)))
    samp=g.vec('ADD',samp,g.comb(timevalue(g,.023),0,.02))
    # A ragged shelf of scud has a shorter wavelength and a different drift from the cloud deck.
    cover=g.noise(samp,1.05,6,.637,.289)
    along=g.vec('ADD',g.vec('MULTIPLY',samp,(.572,1.36,1.833)),g.comb(timevalue(g,.039,'Low wind'),0,.031))
    scud=g.noise(along,2.61,5,.661,.371,w=timevalue(g,.067,'Billow'))
    field=g.math('MULTIPLY_ADD',g.math('SUBTRACT',scud,.49),.483,g.math('MULTIPLY_ADD',cover,1.294,-.139))
    c=g.ramp(field,[(.198,(.22,.367,.511)),(.354,(.105,.187,.289)),(.485,(.041,.084,.143)),(.598,(.017,.038,.079)),(.838,(.006,.013,.038))])
    horizon=g.ramp(zd,[(0,.914),(.071,.791),(.25,.352),(.72,.01)],'EASE')
    burn=g.ramp(g.math('MULTIPLY',g.math('MAXIMUM',y,0),g.math('ADD',g.math('MULTIPLY',x,.12),.838)),[(0,(.088,.15,.234)),(.52,(.107,.179,.281)),(.73,(.225,.162,.144)),(.928,(.252,.138,.079))])
    # Pools of sodium light break through the low cloud in the direction of the terminal.
    local=g.math('MULTIPLY_ADD',scud,.89,.584)
    burn=g.mix(1,burn,local,'MULTIPLY')
    fogedge=g.math('MULTIPLY',horizon,g.math('MULTIPLY_ADD',scud,.321,.791))
    col=g.mix(fogedge,c,burn)
    power=g.n('ShaderNodeValue',name='Thunderhead')
    for f,a in lightning:key(power.outputs[0],'default_value',f,.72+a*6.1)
    bg=g.n('ShaderNodeBackground',{0:col,1:power.outputs[0]}).outputs[0]
    g.n('ShaderNodeOutputWorld',{0:bg});g.arrange()
lightning=[(1,0),(478,0),(492,.063),(497,.096),(503,1),(505,.75),(510,.198),(521,.054),(536,0),(720,0)]
storm()
# fixtures and weather front. Rectangular sources trace bright strips over bevels.
cool=(.456,.728,1)
ice=(.654,.855,1)
lamp('I   •   Cold front',(-34,-37,74),36975,ice,(11.7,34),'AREA',(0,0,41))
lamp('II  •   Marine reflection',(33,-29,49),21461,(.39,.681,1),(6.54,27.6),'AREA',(0,0,41))
lamp('III •   Eastern rim',(-24,19.4,68),81142,(.234,.638,1),(9.7,26.83),'AREA',(0,0,40))
lamp('IV  •   Shipboard spill',(27.8,29.4,38.7),41637,(1,.427,.141),(13.6,11.7),'AREA',(0,0,36))
lamp('V   •   Foothold',(-26,-17.4,14.7),7622,(.256,.63,.762),(4.6,16.25),'AREA',(0,0,11.5))
lamp('VI  •   Undertow',(44.5,-17,16.992),9736,(.45,.705,.94),14.87,'AREA',(2,2,7.6))
lamp('VII •   Dorsal rim',(11.08,30.51,73),26500,ice,(13,28),'AREA',(0,0,44))
lamp('VIII • Moonbreak',(0,-48,109),.21,cool,11,'SUN',(34,15,0))
burst=lamp('FLASH    /    F503',(-53,1,87),0,(.69,.834,1),8.3,'SUN',(23,32,0))
for f,a in lightning:key(burst.data,'energy',f,5.74*a)
ky=lamp('FLASH    /    Backscatter',(5,17,105),0,(.695,.77,1),38,'AREA',(0,0,15))
for f,a in lightning:key(ky.data,'energy',f,652200*a)
