def put(i,x):
    if x is None:return
    if isinstance(x,bpy.types.NodeSocket):i.id_data.links.new(x,i)
    else:
        if i.type=='RGBA' and len(x)==3:x=(*x,1)
        i.default_value=x
class Graph:
    def __init__(self,t):
        self.t=t;t.nodes.clear()
    def n(self,typ,inputs=None,name='',**kw):
        n=self.t.nodes.new(typ)
        for k,x in kw.items():setattr(n,k,x)
        if name:n.label=name
        if inputs:
            for k,v in inputs.items():
                if v is not None:put(n.inputs[k],v)
        return n
    def math(self,op,*values,clamp=False):
        return self.n('ShaderNodeMath',dict(enumerate(values)),operation=op,use_clamp=clamp).outputs[0]
    def vec(self,op,a,b=None,c=None,scale=None):
        return self.n('ShaderNodeVectorMath',{0:a,1:b,2:c,3:scale},operation=op).outputs[1 if op in ('DOT_PRODUCT','LENGTH','DISTANCE') else 0]
    def sep(self,a):return self.n('ShaderNodeSeparateXYZ',{0:a}).outputs
    def comb(self,x,y,z):return self.n('ShaderNodeCombineXYZ',{0:x,1:y,2:z}).outputs[0]
    def noise(self,v,scale=1,detail=4,rough=.58,dist=0,w=None):
        return self.n('ShaderNodeTexNoise',{'Vector':v,'W':w,'Scale':scale,'Detail':detail,'Roughness':rough,'Distortion':dist},noise_dimensions='4D' if w is not None else '3D').outputs[0]
    def ramp(self,val,steps,interp='LINEAR'):
        n=self.n('ShaderNodeValToRGB',{0:val});r=n.color_ramp;r.interpolation=interp
        r.elements.remove(r.elements[1])
        for i,(p,c) in enumerate(steps):
            e=r.elements.new(p) if i else r.elements[0];e.position=p
            if isinstance(c,(int,float)):c=(c,c,c)
            e.color=(*c,1)
        return n.outputs[0]
    def mix(self,f,a,b,op='MIX',clamp=True):
        n=self.n('ShaderNodeMix',data_type='RGBA',blend_type=op,clamp_factor=clamp)
        for k,v in zip([0,6,7],[f,a,b]):put(n.inputs[k],v)
        return n.outputs[2]
    def bump(self,a,strength,distance,normal=None):
        return self.n('ShaderNodeBump',{'Height':a,'Strength':strength,'Distance':distance,'Normal':normal}).outputs[0]
    def bs(self,color,metal,rough,coat=0,norm=None,em=None,power=None):
        return self.n('ShaderNodeBsdfPrincipled',{'Base Color':color,'Metallic':metal,'Roughness':rough,'Coat Weight':coat,'Coat Roughness':.155,'Normal':norm,'Coat Normal':norm,'Emission Color':em,'Emission Strength':power}).outputs[0]
    def emit(self,c,p=1):return self.n('ShaderNodeEmission',{0:c,1:p}).outputs[0]
    def addsh(self,a,b):return self.n('ShaderNodeAddShader',{0:a,1:b}).outputs[0]
    def glassglow(self,c,p):
        return self.addsh(self.n('ShaderNodeBsdfTransparent').outputs[0],self.emit(c,p))
    def out(self,a):
        self.n('ShaderNodeOutputMaterial',{0:a});self.arrange()
    def arrange(self):
        layers={}
        def visit(n,l):
            if layers.get(n,-1)>=l:return
            layers[n]=l
            for i in n.inputs:
                for link in i.links:visit(link.from_node,l+1)
        for n in self.t.nodes:
            if not any(o.is_linked for o in n.outputs):visit(n,0)
        y={}
        for n,l in sorted(layers.items(),key=lambda i:-i[1]):
            n.location=(400-285*l,y.setdefault(l,400))
            y[l]-=max(260,155+28*sum(j.enabled for j in n.inputs)+32*len(n.outputs)+(140 if 'ValTo' in n.bl_idname else 0))
            n.select=False
def material(name,c=(.2,.25,.32),sample=False):
    m=bpy.data.materials.new(name)
    m.use_nodes=True;m.diffuse_color=(*c,1)
    if not sample:m.cycles.emission_sampling='NONE'
    return m,Graph(m.node_tree)
def basic(name,c,metal=.4,r=.33,coat=.1):
    m,g=material(name,c);g.out(g.bs(c,metal,r,coat));return m
def glow(name,color,p=4,keys=None):
    m,g=material(name,color);e=g.emit(color,p)
    if keys:
        o=e.node.inputs[1]
        for f,a in keys:key(o,'default_value',f,a)
    g.out(e);return m
def sg(name,ins,outs):
    t=bpy.data.node_groups.new(name,'ShaderNodeTree')
    for k,items in [('INPUT',ins),('OUTPUT',outs)]:
        for nam,typ in items:t.interface.new_socket(name=nam,in_out=k,socket_type='NodeSocket'+typ)
    g=Graph(t);i=g.n('NodeGroupInput').outputs
    return g,i
pat=bpy.data.images.load(str(work/'patina.png'))
pat.name='07  •  scoring, oxidation & spray | packed RGB'
pat.colorspace_settings.name='Non-Color';pat.pack();pat.filepath='//patina.png'
def coating():
    g,i=sg('BREAKWATER   /   hard marine enamel',[('Pigment','Color'),('Metal','Float'),('Satin','Float'),('Scuffed edges','Float')],[('Wet surface','Shader')])
    v=g.n('ShaderNodeTexCoord').outputs['Object']
    tx=g.n('ShaderNodeTexImage',{0:g.vec('SCALE',v,scale=.187)},image=pat,projection='BOX',projection_blend=.18)
    scars,stain,grain=g.sep(tx.outputs[0])
    streak=g.noise(g.vec('MULTIPLY',v,(5.8,5.8,.42)),1,3,.61,.14)
    cloud=g.noise(v,1.35,5,.64,.06)
    speck=g.noise(v,13.5,2,.55)
    f=g.math('MULTIPLY_ADD',cloud,1.35,.275)
    f=g.math('MULTIPLY',f,g.math('MULTIPLY_ADD',streak,.71,.64))
    base=g.mix(1,i[0],f,'MULTIPLY')
    grime=g.math('MULTIPLY',stain,g.ramp(cloud,[(.38,.05),(.63,.56)]))
    base=g.mix(grime,base,(.148,.056,.021))
    chips=g.math('MULTIPLY',g.ramp(speck,[(.42,.0),(.61,.95)]),i[3])
    bare=g.math('MAXIMUM',g.math('MULTIPLY',scars,.295),chips)
    base=g.mix(bare,base,(.39,.43,.45))
    metal=g.math('MULTIPLY_ADD',bare,.43,i[1],clamp=True)
    rough=g.math('ADD',i[2],g.math('MULTIPLY_ADD',g.math('ADD',streak,cloud),.265,-.265))
    rough=g.math('MULTIPLY_ADD',stain,.145,rough)
    grainh=g.math('MULTIPLY_ADD',grain,.41,speck)
    ht=g.math('SUBTRACT',grainh,g.math('ADD',scars,g.math('MULTIPLY',bare,.4)))
    normal=g.bump(ht,.39,.007)
    # Condensed beads in world units; fine random surface tension
    wet=g.n('ShaderNodeTexVoronoi',{'Vector':v,'Scale':18.5},voronoi_dimensions='3D',feature='F1').outputs[0]
    drop=g.ramp(wet,[(.04,1),(.235,.32),(.28,0)],'EASE')
    drop=g.math('MULTIPLY',drop,g.ramp(streak,[(.38,0),(.6,1)]))
    norm=g.bump(drop,.8,.021,normal)
    bs=g.bs(base,metal,rough,.42,norm)
    g.n('NodeGroupOutput',{0:bs});g.arrange();return g.t
coatnode=coating()
def paint(name,c,met=.51,r=.29,edge=0):
    m,g=material(name,c)
    n=g.n('ShaderNodeGroup',node_tree=coatnode)
    for ix,val in enumerate([c,met,r,edge]):put(n.inputs[ix],val)
    g.out(n.outputs[0]);return m
navy=paint('N01   /   Soundings',(.036,.082,.141))
blue=paint('N02   /   Abyssal blue',(.06,.142,.235))
azure=paint('N03   /   Storm steel',(.107,.205,.303))
ink=paint('N04   /   Deep hull',(.021,.043,.069))
edge=paint('Ni   /   Rubbed chines',(.066,.127,.185),.71,.253,1)
dark=basic('Fe   /   Black oxide',(.016,.023,.031),.68,.31)
rubber=basic('NR   /   Flexible bellows',(.008,.012,.017),.06,.49)
steel=paint('Cr   /   Gunmetal',(.114,.147,.17),.825,.305)
silver=paint('Ag   /   Piston steel',(.41,.46,.48),.88,.187)
brass=paint('Cu   /   Aged brass',(.35,.192,.056),.77,.31)
red=paint('R3   /   Pilot red',(.52,.021,.018),.34,.3)
white=paint('W2   /   Porcelain paint',(.73,.77,.72),.26,.3)
amber=paint('Y1   /   Signal ochre',(.76,.338,.033),.42,.29)
led=glow('LED   /   Ice',(.56,.84,1),14)
redl=glow('LED   /   Port',(1,.014,.004),12)
green=glow('LED   /   Starboard',(.008,1,.42),9)
warm=glow('LED   /   Amber',(1,.34,.055),7)
dim=glow('LED   /   Smoked cyan',(.09,.52,.84),1.9)
def paintgroup(name,c,b=.058,n=3,parent=None):return group(name,c,b,n,edge,parent)
def tag(side):return '  •  L' if side>0 else '  •  R'
def sides():return (-1,1)
def louver(p,d,r,l,num,mat,ref=X):
    x,y,z=basis(d,ref).col
    p=V(p)
    for i in range(num):
        h=(i+.5)/num-.5
        box(p+y*(h*l),(2*r,.45*l/num,.3*l/num),mat,basis(d,ref)@rot(-25,'X'))
