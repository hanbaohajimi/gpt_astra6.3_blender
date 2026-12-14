"""Second construction pass. Opens a saved base build, never needs a driver or Python on playback."""
from pathlib import Path
import time, math, sys, random, json
from math import *
import bpy,bmesh,numpy as np
from mathutils import Vector as V, Matrix as M, Quaternion, Euler
from mathutils.bvhtree import BVHTree
src=Path(__file__).resolve().parent
work=src.parent/'studio' if src.name=='code' else src.parent.parent/'scratch'/'rebuild'
params=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
rev=params[0] if params else 'refined'
passes=params[1:] or ["engine","crown","identity","armsmith","keel","shells","ribbing","mantle","running","soles","stance","couplers","blocking","rainfit","wharf","district","estuary","cityscape","yardfinish","airworks","flightdeck","flightgear","grade","coat"]
start=time.time()
def say(*a):print('YARD',round(time.time()-start,2),*a,flush=True)
def run(script):
    p=src/(script+'.py')
    exec(compile(p.read_text(encoding='utf-8-sig'),str(p),'exec'),globals())
s=bpy.data.scenes['FILM'];bpy.context.window.scene=s;s.frame_set(1)
bpy.context.preferences.edit.use_global_undo=False
bpy.context.preferences.filepaths.save_version=0
robot=next(c for c in s.collection.children if c.name.startswith('01 '))
helm,torso,reactor,arms,lower,back,prop=sorted(robot.children,key=lambda c:c.name)
air=next(c for c in s.collection.children if c.name.startswith('05 '))
weather=next(c for c in s.collection.children if c.name.startswith('03 '))
assert len(robot.all_objects)<198,'Start with the base build'
run('forms')
run('gfx')
def material_id(code):
    return next(m for m in bpy.data.materials if ' '.join(m.name.split()).startswith(code+' / '))
navy,blue,azure,ink,edge,dark,rubber,steel,silver,brass,red,white,amber,oxide,pale=[material_id(k) for k in ['N01','N02','N03','N04','Ni','Fe','NR','Cr','Ag','Cu','R3','W2','Y1','N01','W3']]
def mat_name(s):
    return next(m for m in bpy.data.materials if m.name.endswith(s))
dark=mat_name('Black oxide')
gun=mat_name('Lock washers')
led,redl,green,warm,dim=[mat_name(k) for k in ['Ice','Port','Starboard','Ice','Ice']]
def enamel(name,origin,col,met,rough,wear):
    mat=origin.copy();mat.name=name;mat.diffuse_color=(*col,1)
    node=next(n for n in mat.node_tree.nodes if n.type=='GROUP' and n.node_tree.name.startswith('BREAKWATER'))
    node.inputs[0].default_value=(*col,1)
    for i,val in enumerate((met,rough,wear),1):node.inputs[i].default_value=val
    return mat
slate=enamel('N06   /   Keel panels',navy,(.026,.061,.108),.598,.325,.15)
slip=enamel('N07   /   Lapped visor',blue,(.079,.154,.226),.57,.279,.12)
zinc=enamel('Zn   /   Passivated trim',steel,(.265,.308,.342),.855,.247,.23)
iron=enamel('Fe3   /   Tempered gunmetal',steel,(.061,.076,.095),.784,.326,.13)
tin=enamel('Sn   /   Pressed chamfer',edge,(.117,.194,.246),.806,.241,.48)
bronze=enamel('Cu2   /   Bell metal',brass,(.217,.102,.034),.81,.294,.2)
sand=enamel('Y2   /   Dry ochre',amber,(.648,.333,.068),.474,.326,.095)
rust=enamel('R4   /   Red sealant',red,(.263,.031,.014),.431,.329,.105)
black=dark
def sides():return (-1,1)
def tag(a):return '  •  L' if a>0 else '  •  R'
def paintgroup(name,c,b=.046,n=3,parent=None):return group(name,c,b,n,edge,parent)
def along(p,q,ref=X):return T(p,basis(V(q)-V(p),ref))
turn=T(O,rot(3.8))
ankle=V((14.33,.74,-6.4));knee=V((10.23,-2.17,13));hip=V((6.022,.19,31.88))
random.seed(1207)
def meshes():return [o for o in robot.all_objects if o.type=='MESH']
def stats():return len(meshes()),sum(len(o.data.polygons) for o in meshes())
say('base',stats())
run('atelier')
history={}
for phase in passes:
    before=stats()
    run(phase)
    after=stats()
    history[phase]=[a-b for a,b in zip(after,before)]
    say(phase,'added mesh/face',history[phase],'total',after)
# Keep the inspection scenes tied to the live geometry.
wire=next(sc for sc in bpy.data.scenes if sc.name.startswith('WIRE'))
trace=next(k for k in bpy.data.node_groups if k.name.startswith('Design cage'))
linked={o.data for o in wire.objects if o.type=='MESH'}
for ob in arms.objects:
    if ob.type=='MESH' and ob.name.endswith('•  R') and ob.data not in linked and not ob.name.startswith('M4'):
        clone=obj('TRACE   '+ob.name,ob.data,wire.collection)
        clone.matrix_world=ob.matrix_world
        clone.modifiers.new('Visible base topology','NODES').node_group=trace
s.frame_set(1)
# Wire inspection is a separate, inactive view layer on file load.
# Resolve the real pivot in FILM rather than reading a stale camera matrix from WIRE.
def fit_inspection():
    import bpy
    from mathutils import Vector
    layer=bpy.data.scenes['FILM']
    t=next(k for k in bpy.data.scenes if k.name.startswith('WIRE'))
    cam=t.camera
    bpy.context.view_layer.update()
    hub=next(o for o in layer.objects if o.name.startswith('A04 ') and o.name.endswith('•  R'))
    centre=hub.matrix_world@(sum((v.co for v in hub.data.vertices),Vector((0,0,0)))/len(hub.data.vertices))
    assert centre.z>30,centre
    centre+=Vector((-.819,-1.218,0))
    cam.location=centre+Vector((58,-39,12))
    cam.rotation_euler=(centre-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.ortho_scale=16.65
    t['Subject']='Right elbow pivot with linked arm meshes'
    print('Wire framing at',centre,flush=True)
fit_inspection()

s['Art direction']='Port service unit 34  /  Breaker Delta'
s['Hull specification']='70 m class   /   contact Z -12 m'
s['Second pass']=' + '.join(passes)
s.render.filepath='//renders/BD_'
bpy.context.view_layer.update()
assert not list(bpy.utils.blend_paths(absolute=False,packed=False))
assert len(bpy.data.texts)==0
work.mkdir(exist_ok=True,parents=True)
path=work/(rev+'.blend')
assert path.resolve()!=Path(bpy.data.filepath).resolve()
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
(work/(rev+'.json')).write_text(json.dumps(history,indent=1),encoding='utf-8')
say('DONE',path,stats())
