# Staging: frame, camera path and aim, focal length, visual roll, DOF f-stop, move exponent
story=[
(1,'Roadstead',(-30,-86,4.31),(-14,-74,3.08),(2.1,0,26.45),(2.63,0,27.34),25,23.6,-1.65,.13,.47,1),
(61,'Transfer',(-133,-68,93),(-93,-61,84),(-65,37,21),(-33,34,22.43),24,26,-3.4,.7,.812,1),
(113,'Visor',(-6.2,-19.91,56.4),(1.84,-17.26,54.131),(-.77,-2,55.02),(.314,-2,55.382),40,41.5,1.3,-1,.346,1),
(157,'Sign of the tide',(20.236,-23.375,54.622),(16.41,-27.71,56.94),(12.76,-2.9,50.024),(8.027,-2.13,52.47),48,42,-5,-.261,.32,1.16),
(201,'Ignition',(8.408,-23.377,46.49),(-4.012,-20.577,44.233),(.267,-6.708,46.97),(0,-6.743,46.762),41,36,-4.14,3.11,.237,1),
(251,'Keel',(-8.812,-30.064,40.61),(-12.64,-29.831,33.64),(-.837,-2.423,41.073),(-1.652,-1.472,34.426),37,34,.17,4.96,.34,1),
(301,'Open hand',(-12.11,-24.68,26.274),(-9.819,-19.228,20.95),(-16.47,-4.31,22.81),(-16.39,-4.532,20.32),30,28,1.6,-3.7,.269,.92),
(351,'Breakwater',(-30.137,-35.53,4.748),(-21.864,-31.728,3.526),(-11.22,-1.032,5.912),(-9.472,.736,5.038),30.3,27.31,-1.813,1.88,.51,1),
(411,'Closed hand',(38.29,-26.442,32.339),(40.518,-25.166,23.13),(22.359,-3.741,29.684),(23.771,-4.71,23.53),40,37,-6,-1.2,.343,1),
(463,'Afterimage',(62.4,-58.33,6.382),(48.788,-74.331,4.12),(6.925,0,26.366),(5,0,27.24),25.71,26.77,-3,-.36,.426,1),
(533,'Spine',(21.58,27.24,27.677),(9.721,29.22,36.892),(1.354,2.125,34.24),(0,3.68,42.683),37.82,41.58,4.63,-.23,.364,1),
(583,'Mantle',(6.76,46.384,34.12),(-15.321,49.67,39.18),(0,.4,49.201),(0,1.395,49.165),35.6,37.21,.004,-3.77,.47,1),
(627,'Patrol',(-57.614,-22.271,49.56),(-28.64,-31.963,64.811),(-34.9,-4.883,42.627),(-2.36,-1.064,51.239),35.93,37.46,-2.85,-1.312,.316,1),
(672,'On station',(-23.6,-76.25,3.33),(-18.622,-86.214,4.757),(1.206,0,27.857),(2.678,1.342,26.516),24.65,25.681,-1.908,0,.396,1.88)]
for idx,(f,title,pos1,pos2,aim1,aim2,l1,l2,r1,r2,stop,ease) in enumerate(story):
    end=story[idx+1][0]-1 if idx+1<len(story) else 720
    code='S%02d'%(idx+1)
    name=code+'   /   '+title
    ca=bpy.data.cameras.new(name);cam=obj(name,ca,cams)
    ca.clip_start=.15;ca.clip_end=2800;ca.lens=l1;ca.display_size=1.35
    ca.dof.use_dof=True;ca.dof.aperture_fstop=stop;ca.dof.aperture_blades=7;ca.dof.aperture_ratio=1.23
    cam.rotation_mode='QUATERNION'
    for i in range(9):
        frame=round(mix(f,end,i/8))
        t=(frame-f)/(end-f);u=1-(1-t)**ease
        p=mix(V(pos1),V(pos2),u);q=mix(V(aim1),V(aim2),u)
        p.z+=sin(pi*u)*(.46 if idx in [0,7,9,12,13] else .121)
        if idx==7:p.z+=.207*cos(4*pi*u)*sin(pi*u)
        if idx in (2,3,4,6,8,10):p.y-=.432*sin(pi*u)
        if idx in (9,11,12):p.y+=1.014*sin(pi*u)
        orient=(q-p).to_track_quat('-Z','Y')@Quaternion(Z,-mix(r1,r2,u)*D)
        if i:orient.make_compatible(prev)
        prev=orient
        key(cam,'location',frame,p);key(cam,'rotation_quaternion',frame,orient)
        key(ca,'lens',frame,mix(l1,l2,u))
        key(ca.dof,'focus_distance',frame,max(3.8,(q-p).length-([2.1,4,2.42,.8,.35,2.98,1.213,1.68,1.373,2,2,3.4,2.3,2][idx])))
    for block in [cam,ca]:linear(block)
    mark=s.timeline_markers.new(code,frame=f);mark.camera=cam
    if idx==0:s.camera=cam
s.frame_set(1)
