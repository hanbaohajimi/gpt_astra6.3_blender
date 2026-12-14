from pathlib import Path
import sys, os, time, math, random
import bpy, bmesh
from mathutils import Vector as V, Matrix as M, Euler, Quaternion
from math import *
import numpy as np
source=Path(__file__).resolve().parent
root=source.parent.parent
work=root/'scratch'/'rebuild'
work.mkdir(parents=True,exist_ok=True)
out=work
for sub in ['checks','stills','frames']:(work/sub).mkdir(exist_ok=True)
start=time.time()
def info(*s):print('DELTA',round(time.time()-start,2),*s,flush=True)
def run(name):
    path=source/(name+'.py')
    info(name)
    exec(compile(path.read_text(encoding='utf-8-sig'),str(path),'exec'),globals())
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.edit.use_global_undo=False
bpy.context.preferences.filepaths.save_version=0
s=bpy.context.scene
s.name='FILM'
s.unit_settings.system='METRIC'
s.frame_start=1;s.frame_end=720;s.frame_step=1
s.render.fps=24;s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
s.render.engine='CYCLES';s.render.use_persistent_data=True
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.filepath='//renders/BD_'
s.render.film_transparent=False
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
def gpu():
    pref=bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type='OPTIX'
    pref.refresh_devices()
    for d in pref.devices:d.use=(d.type=='OPTIX')
    s.cycles.device='GPU'
gpu()
cy=s.cycles
cy.samples=192;cy.preview_samples=20;cy.max_bounces=5;cy.diffuse_bounces=2;cy.glossy_bounces=3;cy.transparent_max_bounces=36
cy.caustics_reflective=False;cy.caustics_refractive=False;cy.sample_clamp_indirect=4;cy.sample_clamp_direct=45;cy.blur_glossy=.6
cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_use_gpu=True;cy.adaptive_threshold=.0096;cy.adaptive_min_samples=32
cy.use_preview_denoising=True
random.seed(407)
def collection(name,parent=None):
    c=bpy.data.collections.new(name)
    (parent or s.collection).children.link(c)
    return c
robot=collection('01   BREAKER DELTA    //    07')
helm,torso,reactor,arms,lower,back,prop=[collection(n,robot) for n in ['01.1   CROWN    •    头盔、护领与肩甲','01.2   CUIRASS    •    胸腰','01.3   VORTEX    •    旋炉','01.4   GAUNTLETS    •    上肢与双手','01.5   KEEL    •    髋腿与足','01.6   MANTLE    •    翼板与背甲','01.7   FIN    •    左腕长形道具']]
sea=collection('02   SWELL    //    涌浪与浪沫')
weather=collection('03   DOWNPOUR    //    雨雾与水线')
port=collection('04   TERMINAL    //    港区')
air=collection('05   AIR PATROL    //    直升机')
lights=collection('06   PHOTOMETRY    //    灯光')
cams=collection('07   CINEMATOGRAPHY    //    分镜')
for fn in ['base','shaders','chest','head','dorsal','legs','arms','trim','inspection'] :run(fn)
for fn in ['port','terminal','sky','photo','air','ocean','weather','squall','post']:run(fn)
run('finish')
