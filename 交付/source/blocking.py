# Rigid camera carriers preserve the original nine-key arcs; all actors remain independent.
def carrier(name,ob,m):
    e=empty(name,ob.users_collection[0])
    e.matrix_world=m;ob.parent=e;return e
for mark in s.timeline_markers:
    cam=mark.camera
    n=int(mark.name[-2:])
    offset={3:headT,4:chestT,5:chestT,6:pel,7:handT[-1],8:T(footwater[-1]),9:T(bracerT[1]@C0-C0),11:pel,12:chestT}.get(n)
    if n==7:
        cam.name='S07   /   Starboard fist';cam.data.name=cam.name
        offset=T((-1.494,-7.79,3.72))
        for layer in cam.data.animation_data.action.layers:
            for animStrip in layer.strips:
                for bag in animStrip.channelbags:
                    for fc in bag.fcurves:
                        if fc.data_path=='lens':
                            for point in fc.keyframe_points:point.co[1]*=1.187
                            fc.update()
    if n==9:
        cam.name='S09   /   Port fist';cam.data.name=cam.name
        offset=T((.94,2.11,-1.16))
    if n==5:offset=T((0,-.91,.09))@offset
    if n==6:offset=T((0,0,-1.12))@offset
    if offset:carrier('Framing  /  '+mark.name,cam,offset)
# Water: translate the collision coordinates for both ankles, including the advancing breaker.
for ob in s.objects:
    code=ob.name.split()[0]
    if code in ('W03','W04','W06','W07') or (code=='W09' and int(ob.name.split()[-1])<12):
        j=1 if 'Port leg' in ob.name or '•  L ' in ob.name else -1
        ob.delta_location=footwater[j]
ocean=next(k for k in bpy.data.node_groups if k.name.startswith('Gerstner sea'))
for n in ocean.nodes:
    if n.type=='VECT_MATH' and n.operation=='DISTANCE':
        v=n.inputs[1].default_value
        if abs(abs(v[0])-13.03)<.01:n.inputs[1].default_value=V(v)+footwater[1 if v[0]>0 else -1]
    if n.type=='COMBXYZ' and abs(n.inputs[0].default_value+13.55)<.01:
        n.inputs[0].default_value+=footwater[-1].x
        n.inputs[1].links[0].from_node.inputs[2].default_value+=footwater[-1].y
for o in s.objects:
    if o.name.startswith('D0'):o.hide_render=True
s.frame_set(1)

def patrol():
    cam=next(m.camera for m in s.timeline_markers if m.name=='S13')
    ca=cam.data
    cam.animation_data_clear();ca.animation_data_clear()
    ca.dof.aperture_fstop=.426
    rig=next(o for o in air.all_objects if o.name.startswith('SAR   01') and o.name.endswith('hover'))
    curves=rig.animation_data.action.layers[0].strips[0].channelbags[0].fcurves
    for j in range(17):
        f=round(627+44*j/16);t=(f-627)/44
        pivot=V(tuple(curves.find('location',index=i).evaluate(f) for i in range(3)))
        p=V((-22.734+6.427*t,-31.782-2.277*t,36.388+5.996*t+17.606*t**1.7))
        a=max(0,(t-.216)/.784);k=a*a*(3-2*a)
        q=mix(pivot+V((-1.411+3.97*t,0,.164)),V((-1.49,-2.113,51.893)),k)
        orient=(q-p).to_track_quat('-Z','Y')@Quaternion(Z,D*(2.512-3*t+.93*sin(pi*t)))
        if j:orient.make_compatible(previous)
        previous=orient
        key(cam,'location',f,p);key(cam,'rotation_quaternion',f,orient)
        key(ca,'lens',f,39.42-5.07*sin(pi*t)-.04*t)
        key(ca.dof,'focus_distance',f,(q-p).length-1.58-.553*k)
    for o in (cam,ca):linear(o)
    s.render.motion_blur_shutter=.363
    s.frame_set(1)
patrol()
