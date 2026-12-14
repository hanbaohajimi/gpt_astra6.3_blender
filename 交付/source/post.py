# Depth scattering is applied after path tracing; the environment retains its sky pattern.
def composite():
    s.render.compositor_device='GPU'
    s.render.compositor_precision='FULL'
    s.view_settings.exposure=-.55
    vl=s.view_layers[0];vl.use_pass_mist=True;vl.use_pass_z=True;vl.update_render_passes()
    world.mist_settings.start=7;world.mist_settings.depth=615;world.mist_settings.falloff='LINEAR'
    t=bpy.data.node_groups.new('FINISH    /    Silver halide','CompositorNodeTree')
    t.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    s.compositing_node_group=t
    g=Graph(t)
    src=g.n('CompositorNodeRLayers',scene=s).outputs
    fog=g.ramp(src['Mist'],[(0,0),(.068,.087),(.126,.212),(.201,.364),(.35,.587),(.53,.721),(.68,.821),(.936,.86),(1,.864)])
    mask=g.math('LESS_THAN',src['Depth'],2100)
    mask=g.n('CompositorNodeBlur',{'Image':mask,'Size':(5,5),'Type':'Fast Gaussian'}).outputs[0]
    fog=g.math('MULTIPLY',fog,g.math('MULTIPLY_ADD',mask,.63,.37))
    air=g.mix(fog,src['Image'],(.043,.085,.128))
    for f,a in lightning:key(air.node.inputs[7],'default_value',f,(.043+.264*a,.085+.346*a,.128+.563*a,1))
    haze=g.n('CompositorNodeGlare',{'Image':air,'Type':'Fog Glow','Quality':'High','Threshold':1.12,'Smoothness':.51,'Size':.704,'Strength':.868,'Saturation':1.066},'Bloom   •   wet lens').outputs[0]
    halation=g.n('CompositorNodeGlare',{'Image':haze,'Type':'Fog Glow','Quality':'Medium','Threshold':.582,'Smoothness':.311,'Size':.298,'Strength':.271},'Mist diffusion').outputs[0]
    flare=g.n('CompositorNodeGlare',{'Image':halation,'Type':'Streaks','Quality':'High','Threshold':3.94,'Smoothness':.89,'Strength':.081,'Streaks':2,'Streaks Angle':-.019,'Iterations':4,'Fade':.923,'Color Modulation':.153},'Anamorphic glints').outputs[0]
    disc=g.n('CompositorNodeEllipseMask',{'Size':(.966,.57)}).outputs[0]
    grad=g.n('CompositorNodeBlur',{'Image':disc,'Size':(295,295),'Type':'Fast Gaussian'}).outputs[0]
    pic=g.mix(g.math('SUBTRACT',1,grad),flare,(.602,.655,.709),'MULTIPLY')
    g.n('NodeGroupOutput',{0:pic});g.arrange()
composite()
# Short shutter: rigid rotors blur while simulated streaks retain their own exposure.
s.render.use_motion_blur=True
s.render.motion_blur_shutter=.256
for o in s.objects:
    if o.type=='MESH':
        o.cycles.use_motion_blur=o.name.startswith(('SAR','V05','808'))
        o.cycles.use_deform_motion=False
