from pathlib import Path
import bpy,sys,time,json
import numpy as np
from mathutils import Vector as V
source=Path(__file__).resolve().parent
work=source if source.name!='source' else source.parent.parent/'scratch'/'rebuild'
work.mkdir(parents=True,exist_ok=True)
argv=sys.argv[sys.argv.index('--')+1:]
out=Path(bpy.data.filepath).resolve().parent if 'official' in argv else work
for sub in ['checks','stills']:(out/sub).mkdir(exist_ok=True)
s=bpy.context.scene
pref=bpy.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.refresh_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
start=time.time()
def log(*msg):print('BD',round(time.time()-start,2),*msg,flush=True)
log(s.name,s.render.engine,s.cycles.device,s.frame_current,s.camera.name,s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage,s.render.fps,s.frame_end,s.cycles.samples)
log('Shots',[(m.frame,m.name) for m in s.timeline_markers])
log('Images',[(a.name,a.filepath,a.packed_file is not None) for a in bpy.data.images])
log('Resources',bpy.utils.blend_paths(absolute=False,packed=False),len(bpy.data.fonts),len(bpy.data.libraries),len(bpy.data.texts))
if 'checks' in argv:
    for i in range(4):
        sc=next(x for x in bpy.data.scenes if x.name.startswith('WIRE' if i==3 else 'INSPECT'))
        bpy.context.window.scene=sc
        sc.frame_set(i+1 if i<3 else 1)
        sc.render.filepath=str(out/'checks'/(sc.camera.name+'.png'))
        log('Check',i+1,sc.camera.name)
        bpy.ops.render.render(write_still=True)
    bpy.context.window.scene=s
if 'coords' in argv:
    data=[]
    hs=[bpy.data.objects.get('SAR   %02d   /   hover'%i) for i in (1,2,3)]
    # Sample the transforms without evaluating the geometry modifiers
    def transform(ob,t):
        act=ob.animation_data.action
        vals={k:list(getattr(ob,k)) for k in ['location','rotation_quaternion']}
        for layer in act.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    for fc in bag.fcurves:
                        if fc.data_path in vals:vals[fc.data_path][fc.array_index]=fc.evaluate(t)
        if ob.parent:
            parent=ob.parent.matrix_world
            vals['location']=list(parent@V(vals['location']))
            from mathutils import Quaternion
            vals['rotation_quaternion']=list(parent.to_quaternion()@Quaternion(vals['rotation_quaternion']))
        return vals
    for f in range(1,721):
        cam=max((m for m in s.timeline_markers if m.frame<=f),key=lambda k:k.frame).camera
        data.append([f,cam.name,transform(cam,f),[transform(ob,f)['location'] for ob in hs]])
    (work/'listener.json').write_text(json.dumps(data),encoding='utf-8')
    log('Export listeners',len(data))
def render(f,path):
    prev=time.time()
    s.frame_set(f)
    assert s.camera==max((m for m in s.timeline_markers if m.frame<=f),key=lambda k:k.frame).camera
    s.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
    log('OK',f,s.camera.name,round(time.time()-prev,3),path.stat().st_size)
if 'rush' in argv:
    s.render.resolution_x=896;s.render.resolution_y=504;s.cycles.samples=9
    s.cycles.adaptive_min_samples=4;s.cycles.adaptive_threshold=.07
    s.cycles.max_bounces=3;s.cycles.glossy_bounces=2
    s.render.image_settings.compression=16
    for f in argv[argv.index('rush')+1:]:
        render(int(f),work/('T%03d.png'%int(f)))
if 'test' in argv:
    for f in argv[argv.index('test')+1:]: render(int(f),work/('TEST%03d.png'%int(f)))
if 'stills' in argv:
    for f,name in zip(argv[argv.index('stills')+1:],['01_hero','02_detail','03_reverse']):
        render(int(f),out/'stills'/(name+'.png'))
if 'detail_alt' in argv:
    render(198,work/'Detail198.png')
if 'frames' in argv:
    a,b,step,w,samples=map(int,argv[argv.index('frames')+1:][:5])
    s.render.resolution_x=w;s.render.resolution_y=w*9//16;s.cycles.samples=samples
    s.render.image_settings.compression=18
    folder=work/('frames' if w==1920 else 'dailies')
    folder.mkdir(exist_ok=True)
    if w<1000:
        s.cycles.adaptive_min_samples=3
        s.cycles.adaptive_threshold=.086
        s.cycles.max_bounces=3;s.cycles.diffuse_bounces=1;s.cycles.glossy_bounces=2
    for f in (map(int,argv[argv.index('select')+1:]) if 'select' in argv else range(a,b+1,step)):
        path=folder/('B%04d.png'%f)
        if path.exists() and path.stat().st_size>20000:
            with path.open('rb') as check:
                check.seek(-8,2)
                if check.read()==b'IEND\xaeB\x60\x82':continue
        if (work/'pause_render').exists():break
        render(f,path)
log('DONE')
