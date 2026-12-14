# Harbour sodium lamps and sky reflections: restrain specular peaks in the rain.
def nightprint():
    water=mat_name('wind, chalk, rain')
    for n in water.node_tree.nodes:
        if n.type=='VALTORGB' and len(n.color_ramp.elements)==5:
            for e,p in reversed(list(zip(n.color_ramp.elements,[.357,.491,.624,.762,.945]))):e.position=p
        if n.type=='BUMP':
            n.inputs['Strength'].default_value=.619;n.inputs['Distance'].default_value=.094
    # Take some of the flat, milky fill out of the front; graze the extremities with warm strips.
    for o in s.objects:
        if o.type!='LIGHT':continue
        for nm,ga in [('I   •   Cold',.897),('II  •   Marine',.777),('III •   Eastern',.716),('IV  •   Shipboard',.831),('VII •   Dorsal',.843),('Mast  /',.735),('STS • deck',.716),('Dock   /',.77),('Berth  /',.812)]:
            if o.name.startswith(nm):o.data.energy*=ga
    lights=next(c for c in s.collection.children if c.name.startswith('06 '))
    for label,p,aim,col,energy,w,h in [
        ('Lower bounce',(-4.31,-28.11,19.72),(-18,-11,24),(.639,.819,1),1640,7,11),
        ('Breakwater spill',(-27.1,18.52,33.01),(-16,-11,30),(1,.362,.146),7231,7,3),
        ('Gantry edge',(31,-12,5),(22,-4,22),(.614,.791,.916),3123,12,2.7),
        ('Roadstead',(-.17,-43.1,34.79),(0,0,43),(.321,.543,.621),11867,25,36),
        ('Port quarter',(26.11,13.14,70.32),(0,0,47),(1,.598,.297),16380,12,17)]:
        l=bpy.data.lights.new('Bounce  /  '+label,'AREA')
        l.energy=energy;l.color=col;l.shape='RECTANGLE';l.size=w;l.size_y=h
        o=obj(l.name,l,lights);o.location=p;pointat(o,V(aim))
    # Keep the orange off the upper sky and let the cool reflected light lift the horizon.
    for n in s.world.node_tree.nodes:
        if n.type=='VALTORGB' and len(n.color_ramp.elements)==4 and n.color_ramp.elements[-1].color[0]>.21:
            for el in n.color_ramp.elements:
                r,g,b,_=el.color;el.color=(r*.694,g*.763,b*.802,1)
    s.world.mist_settings.start=12;s.world.mist_settings.depth=678
    s.view_settings.exposure=-.66
    t=s.compositing_node_group
    for n in t.nodes:
        if n.type=='GLARE' or n.bl_idname=='CompositorNodeGlare':
            n.inputs['Strength'].default_value*=.823 if 'Bloom' in n.label else .708
    output=next(n for n in t.nodes if n.type=='GROUP_OUTPUT')
    before=output.inputs[0].links[0].from_socket
    g=object.__new__(Graph);g.t=t
    # Mild silver retention, a small curve in the low mids. Linear space throughout.
    y=g.n('CompositorNodeRGBToBW',{0:before}).outputs[0]
    flat=g.mix(.134,before,y)
    neutral=g.mix(1,flat,(.996,1.047,1.025),'MULTIPLY')
    put(output.inputs[0],neutral)
    g.arrange()
    for m in s.timeline_markers:
        if m.name in ('S07','S09'):m.camera.data.dof.aperture_fstop=.198 if m.name=='S07' else .249
    s.frame_set(1)
nightprint()
