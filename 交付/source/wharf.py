# Harbour outfitting. Separate deterministic layout for the vessel, pier and far shore.
port=next(c for c in s.collection.children if c.name.startswith('04 '))
yard,ship,gantry,city=sorted(port.children,key=lambda k:k.name)[:4]
vessel=next(o for o in ship.objects if o.name.startswith('M/V 808'))
def basic(name,c,metal=.4,r=.33,coat=.1):
    m,g=material(name,c);g.out(g.bs(c,metal,r,coat));return m
def epaint(name,c,e):
    m,g=material(name,c)
    g.out(g.bs(c,.12,.213,.19,em=c,power=e));return m
def bulb(name,p,watts,col,sz,parent=None):
    d=bpy.data.lights.new(name,'POINT')
    d.color=col;d.energy=watts;d.shadow_soft_size=sz;d.use_shadow=False
    o=obj(name,d,parent.users_collection[0] if parent else yard,parent);o.location=p
    return o
hull,salt,wiremat,tarmac,warning,redoxide,ballast,glass,ironred=[mat_name(n) for n in ('/   Slate','/   Enamel','Wire rope   /   Black','Rain on tarmac','Safety yellow','Waterline   /   Oxide','Work lights casing','/   Comms','/   Vermilion')]
dimlit=epaint('Quay  /  Tungsten',(1,.319,.096),4.55)
lampwhite=epaint('Quay  /  Blue hour',(.649,.835,1),5.42)
lantern=epaint('Quay  /  Pilot',(1,.152,.012),9.65)
brake=epaint('Quay  /  Stop',(1,.015,.003),3.54)
resin=basic('Pier  /  Rope',(.155,.112,.056),.087,.486)
wetdeck=basic('Pier  /  Coaming',(.026,.048,.062),.47,.194,.523)
bilge=basic('Pier  /  Understructure',(.014,.023,.028),.667,.283)
def rail(a,b,m=salt,w=.053,h=1.064,step=2.736,mid=True):
    a=V(a);b=V(b)
    n=max(1,ceil((b-a).length/step))
    for i in range(n+1):
        u=mix(a,b,i/n)
        bar(u,u+h*Z,w*1.24,m)
    bar(a+h*Z,b+h*Z,w,m)
    if mid:bar(a+h*.49*Z,b+h*.49*Z,w,m)
def rope(a,b,r,sag,m=wiremat,n=9):
    tube([mix(V(a),V(b),i/n)-Z*(sin(i*pi/n)*sag) for i in range(n+1)],r,m,6)
def winch(p):
    with space(T(p)):
        box((0,0,.127),(2.993,3.631,.243),redoxide)
        cyl((0,0,1.246),Y,.726,3.126,steel,18)
        for i in [-1,1]:
            box((0,1.364*i,.847),(1.991,.272,1.452),ballast)
            cyl((0,1.366*i,1.246),Y,.873,.332,ballast,16)
            cyl((0,1.554*i,1.246),Y,.355,.177,warning,16)
        for i in range(-5,6):cyl((0,i*.212,1.228),Y,.806,.168,resin,16)
        for i in (-1.16,1.16,0):cyl((0,i,1.228),Y,1.001,.107,redoxide,20)
with group('808   /   Deck gear, leads and galleries',ship,parent=vessel):
    for side in sides():
        with space(T(O,M.Diagonal((1,side,1)))):
            for x,y,z in [(101.61,-10.83,12.47),(125.011,-7.114,13.411),(138.7,-3.849,14.41)]:
                winch((x,y,z))
                for i in (-1,1):rod((x+1.23,y+.644*i,z+.564),(x+4.7,y-1.441+.469*i,z+.34),.099,resin,8)
            for x in [-135,-120,-76,-49,-22,3,27,51,66,93]:
                with space(T((x,-16.522,12.241))):
                    box((0,0,.158),(2.73,1.927,.344),hull)
                    for i in sides():
                        cyl((.711*i,0,.644),Z,.305,1.102,steel,12)
                        cyl((.711*i,0,1.161),Z,.408,.125,warning,12)
                for yy in [-17.663,-17.32]:
                    rod((x-10,yy,12.819),(x+10,yy,12.819),.109,redoxide,8)
                bar((x,-17.993,12.239),(x,-17.006,12.239),.156,ironred)
            for x in range(-68,91,13):
                y=-16.103
                for k in range(-2,3):
                    box((x+k*1.109,y,12.35),(.557,1.291,.033),salt)
                box((x,y,13.742),(.096,.109,2.991),steel)
                box((x,y,15.161),(.579,.407,.348),dimlit)
            # Horizontal welded plate divisions, rust strips around deck scuppers and recessed portholes
            for z in [3.435,5.235,7.402,10.84]:
                bar((-130,-17.23-(z-2.883)*.114,z),(83,-17.23-(z-2.883)*.114,z),.067,ballast)
            for x in range(-122,82,5):
                box((x,-18.235,11.046),(1.063,.177,.331),bilge)
                box((x,-18.236,10.889),(1.241,.22,.08),ballast)
            for i in range(4):
                x=104+i*7.441
                y=-17.64+.109*(x-104)
                box((x,y,11.92+.041*(x-104)),(2.308,.248,.416),bilge,rot(8))
            # Two forward service decks set below the mast.
            for i in [0,1]:
                y=-3.518-i*3.42
                box((132.136,y,14.441),(4.889,2.774,.481),redoxide)
                rail((129.99,y-1.356,14.63),(134.311,y-1.356,14.782),salt)
                for k in range(7):
                    box((130.027+.64*k,y,14.743),(.233,2.571,.099),ballast)
            for i in range(8):
                box((135,-.614,15.505+i*1.5),(.441,.411,.843),redoxide)
            rail((97,-13.41,12.53),(114,-13.19,13.112),warning)
            rail((104,-6.514,13.13),(115,-6.303,13.178),salt)
            for i in range(5):
                x=77+i*6.34
                box((x,-8.204,12.827),(1.59,1.542,1.038),wetdeck)
                for k in range(4):box((x,-9.018,12.556+.191*k),(1.376,.169,.1),steel)
            for i in [-1,1]:
                box((90+i*9.341,-12.047,13.318),(1.172,2.754,1.464),salt)
                box((90+i*9.341,-12.051,14.098),(1.364,2.816,.162),redoxide)
            for j in range(3):
                cyl((86.217,-2.113-1.38*j,13.416),Z,.454,2.334,redoxide,12)
                cyl((86.217,-2.113-1.38*j,14.566),Z,.588,.303,salt,12)
            for i in [26.1,65.48]:
                box((i,-7.31,12.953),(11.561,14.255,.122),wetdeck)
                for k in range(7):box((i,-1.012-k*2.067,13.028),(11.667,.125,.136),ballast)
    # Forward deckhouse, service outriggers, maintenance platform, ladder and mast stays
    with space(T((106.047,.261,12.775))):
        box((0,0,1.559),(7.261,9.556,3.212),redoxide)
        for k in range(-4,5):
            box((.026,k*1.098,3.202),(7.26,.075,.313),ballast)
            if abs(k)<4:box((3.653,k*1.128,2.153),(.119,.86,.637),glass if k%3 else dimlit)
        box((0,0,3.391),(7.94,10.226,.188),salt)
        for j in sides():
            rail((-3.797,4.967*j,3.498),(3.816,4.967*j,3.498))
            box((0,4.86*j,2.031),(5.949,.214,.981),glass)
            for k in range(5):
                box((k*1.231-2.439,j*4.993,2.031),(.09,.172,1.2),salt)
        for k in range(3):box((-1.33,k*2.481-2.492,4.002),(2.742,2.05,1.003),ballast)
        cyl((1.33,-2.796,4.55),Z,.721,2.411,steel,16)
        cyl((1.33,-2.796,5.69),Z,.91,.241,warning,16)
    for z in [19.116,24.927]:
        box((135,0,z),(2.513,3.028,.124),salt)
        rail((136.17,-1.382,z),(136.17,1.382,z),warning)
    for j in sides():
        rod((134.24,.35*j,14.011),(134.24,.35*j,27.388),.045,ballast,6)
        rope((135,0,26.42),(94,11*j,12.56),.046,1.656)
        rope((135,0,27.441),(146,2.04*j,15.46),.046,.459)
    for i in range(34):bar((134.22,-.36,14.66+.377*i),(134.22,.36,14.66+.377*i),.048,warning)
for k,x in enumerate((89,107,126,139)):
    for j in sides():
        p=x,j*(9.76 if k<3 else 3.591),17.411
        bulb('808   /   deck access',p,677,(1,.331,.068) if j<0 else (.334,.762,1),1.06,vessel)
