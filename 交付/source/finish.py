def setview(loc=(0,0,44),eye=(-.34,-1,.33),dist=42,mode='MATERIAL',matcap=False,cam=False):
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                sp=a.spaces.active
                sp.overlay.show_overlays=False
                sp.clip_end=3000;sp.clip_start=.075
                rv=sp.region_3d
                rv.view_rotation=(-V(eye)).to_track_quat('-Z','Y')
                rv.view_location=loc;rv.view_distance=dist
                rv.view_perspective='CAMERA' if cam else 'PERSP'
                sh=sp.shading;sh.type='SOLID';sh.color_type=mode
                sh.light='STUDIO'
                sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=1.6;sh.curvature_valley_factor=1.5
                sh.show_specular_highlight=True;sh.studio_light='paint.sl'
                sh.studiolight_rotate_z=.64;sh.show_object_outline=False
                sh.background_type='WORLD'
removeFonts()
s.frame_set(1)
info('Assembled',len(s.objects),'objects',sum(len(me.polygons) for me in bpy.data.meshes),'faces')
setview(cam=True)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            sp=area.spaces.active
            sp.region_3d.view_camera_zoom=10
s.frame_set(1)
for area in bpy.context.screen.areas:
    if area.type=='OUTLINER':
        sp=area.spaces.active
        sp.show_restrict_column_render=True
        sp.show_restrict_column_viewport=True
path=work/'Breaker_Delta.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
