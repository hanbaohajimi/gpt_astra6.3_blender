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
