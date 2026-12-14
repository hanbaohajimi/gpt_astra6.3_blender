# Stance in metres. Solve the two pin chains analytically from two planted sole centres.
ident=M.Identity(4)
def pivot(p,r):return T(p,r)@T(-V(p))
def unitspan(a,b,c,d,roll=0):
    u=unit(b-a);v=unit(d-c)
    assert abs((b-a).length-(d-c).length)<.001
    return T(c,rot(roll,v)@u.rotation_difference(v).to_matrix())@T(-a)
def solve(hi,lo,r1,r2,pole):
    axis=unit(lo-hi);d=(hi-lo).length
    p=(r1*r1-r2*r2+d*d)/(2*d)
    if p>r1:raise ValueError(('stance',hi,lo,d))
    return hi+axis*p+unit(pole-axis*pole.dot(axis))*sqrt(r1*r1-p*p)
def arm_landmarks(j):
    e=V((15.416,.418,37.39)) if j<0 else V((17.718,.398,38.49))
    w=V((16.418,-4.427,25.72)) if j<0 else V((21.91,-5.473,27.628))
    return V((12.79,.31,49.02)),e,w
# Weight shift in X, hip yaw, shoulder yaw, lean, roll, lead leg, stagger, drop, facing
testpose={'brake':(-.79,7,4,5.2,-2.1,-1,5.85,.98,-9),
          'surge':(.92,-5.8,7.4,5.4,1.94,1,5.78,1.075,-13.2),
          'watch':(-.63,3.8,10,4.2,-2.8,-1,4.71,.91,-7.6)}
sx,yaw,rake,pitch,bank,lead,lunge,drop,gaze=testpose.get(rev,testpose['surge'])
bodyShift=V((sx,.47,-drop))
pel=T(bodyShift,rot(yaw))
chestT=T(bodyShift)@pivot((0,0,34.71),rot(rake)@rot(bank,'Y')@rot(pitch,'X'))
helmetC=turn@V((0,-1.78,55.73))
headT=chestT@pivot(helmetC,rot(gaze)@rot(-.85*bank,'Y')@rot(-pitch-1.3,'X'))
kneeT={};ankleT={};thighT={};shinT={}
armT={};elbowT={};bracerT={};handT={};footwater={}
def shorept(a,b):return mix(a,b,-a.z/(b.z-a.z))
for j in sides():
    m=mirror(j);p0,k0,a0=[m@p for p in (hip,knee,ankle)]
    p=pel@p0;adv=j==lead
    a=V(((14.32 if adv else 14.72)*j,.28+(-lunge if adv else lunge),a0.z))
    k=solve(p,a,(k0-p0).length,(a0-k0).length,V((.23*j,-1,0)))
    thighT[j]=unitspan(p0,k0,p,k,(-3 if adv else -8)*j)
    shinT[j]=unitspan(k0,a0,k,a,(-1 if adv else -10)*j)
    kneeT[j]=T(k,rot((2 if adv else 8)*j)@rot(3 if adv else -6,'X'))@T(-k0)
    ankleT[j]=T(a,rot((-5 if adv else 13)*j))@T(-a0)
    footwater[j]=shorept(a,k)-shorept(a0,k0)
    A,B0,C0=[turn@m@q for q in arm_landmarks(j)]
    a=chestT@A
    settings={
       'brake':[((-.39,.13,-1),(-.16,-.72,-1),-12),((.432,.06,-1),(.36,-.611,-1),10)],
       'surge':[((-.407,-.026,-1),(-.236,-.878,-1),-14),((.37,.13,-1),(.386,-.657,-1),7)],
       'watch':[((-.27,.31,-1),(-.251,-.46,-1),-9),((.403,-.06,-1),(.27,-.735,-1),6)]}
    u,v,t= settings.get(rev,settings['surge'])[int(j>0)]
    b=a+(B0-A).length*unit(u);c=b+(C0-B0).length*unit(v)
    armT[j]=unitspan(A,B0,a,b,t*.35)
    elbowT[j]=T(b,rot(t*.45)@rot(-6,'X'))@T(-B0)
    bracerT[j]=unitspan(B0,C0,b,c,t*.47)
    handT[j]=T(c,rot(-14)@rot(8,'X')@rot(5,'Y'))@T(-C0) if j<0 else T(c,rot(21)@rot(-3,'Y')@rot(-13,'X'))@T(-C0)
    say('joints',j,'hips',p,'knee',k,'elbow',b,'wrist',c,'sea',footwater[j])
def matrix_for(o):
    n=o.name;code=n.split()[0];j=1 if n.endswith('•  L') else -1
    if code.startswith('H') and code[1:3].isdigit() and int(code[1:3])>=4:return headT
    if n.startswith('P'):return pel
    if n.startswith('L'):
        i=int(code[1:3])
        if i<=4 or i==14:return thighT[j]
        if i in (5,6) or 'Patella' in n:return kneeT[j]
        if i in (7,8,9,13):return shinT[j]
        if i in (10,11,12):return ankleT[j]
        raise ValueError(n)
    if n.startswith('A'):
        i=int(code[1:3])
        if i in (1,2,3):return armT[j]
        if i in (4,5):return elbowT[j]
        if i in (6,7,8,14):return bracerT[j]
        return handT[j]
    if n.startswith('F'):return bracerT[1]
    return chestT
s.frame_set(1)
mapping={ob:matrix_for(ob) for ob in robot.all_objects}
for ob,mat in mapping.items():
    if ob.parent:continue
    if ob.name.startswith('V04'):
        mover=empty('V00   /   Rotor carrier',reactor)
        ob.parent=mover;mover.matrix_world=mat
    else:ob.matrix_world=mat@ob.matrix_world
for ob in s.objects:
    if ob.parent:continue
    if ob.name.startswith(('H •','S •','V06 ')):
        ob.matrix_world=(headT if ob.name.startswith('H •') else chestT)@ob.matrix_world
right=next(sc for sc in bpy.data.scenes if sc.name.startswith('WIRE'))
for ob in right.objects:
    if ob.type=='MESH':
        old=next((a for a in arms.objects if a.data==ob.data),None)
        if old:ob.matrix_world=old.matrix_world
s['Stance']='Port and starboard fists closed. Hip and shoulder counter-rotation.'
s.frame_set(1)
