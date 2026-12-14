"""Breaker Delta | 30 s coast, machinery and electrical storm. No sampled sources."""
import numpy as np
import json,wave,sys
from pathlib import Path
from scipy import signal as sig
from scipy.ndimage import gaussian_filter1d
from scipy.spatial.transform import Rotation
from scipy.interpolate import CubicSpline
source=Path(__file__).resolve().parent
work=source.parent.parent/'scratch'/'rebuild' if source.name=='source' else source
work.mkdir(parents=True,exist_ok=True)
rate=48000;L=rate*30
rng=np.random.default_rng(700147)
pi=np.pi;tau=2*pi
t=np.arange(L)/rate
raw=json.loads((work/'listener.json').read_text())
nframes=len(raw)
cam=np.array([r[2]['location'] for r in raw])
rot=Rotation.from_quat(np.roll([r[2]['rotation_quaternion'] for r in raw],-1,axis=1))
right=rot.apply([1.,0.,0.]);forward=rot.apply([0.,0.,-1.])
rotors=np.array([r[3] for r in raw])
ft=np.arange(nframes)/24
bus=np.zeros((L,2),np.float64)
effects=np.zeros_like(bus)
def level(v):return np.sqrt(np.mean(v*v))
def normal(v):return v/(level(v)+1e-16)
def filt(x,lo,hi,n=3):
    if lo>0 and hi>0:bands=[lo,hi];kind='bandpass'
    elif lo>0:bands=lo;kind='highpass'
    else:bands=hi;kind='lowpass'
    return sig.sosfilt(sig.butter(n,bands,btype=kind,fs=rate,output='sos'),x)
def band(lo,hi,n=3,length=L):return normal(filt(rng.normal(0,1,length),lo,hi,n))
def wander(hz):
    z=np.linspace(0,30,round(30*hz)+3)
    return CubicSpline(z,rng.normal(size=z.size))(t)
def env(x,attack,tail):
    z=np.maximum(0,x)
    return -np.expm1(-z/attack)*np.exp(-z/tail)
def bell(at,width):return np.exp(-((t-at)/width)**2)
def gate(a,b,r):return .5*(np.tanh((t-a)/r)-np.tanh((t-b)/r))
def phase(freq):
    return tau*np.cumsum(freq)/rate if np.ndim(freq) else tau*t*freq
def follow(a,sec=.16):
    return np.interp(t,ft,gaussian_filter1d(a,sec*24,mode='nearest'))
def spatial(p,radius=34,roll=1.35,width=.88,fade=.184):
    delta=np.array(p)-cam
    dist=np.linalg.norm(delta,axis=1)
    pan=np.einsum('ij,ij->i',delta,right)/(dist+.01)
    aim=np.einsum('ij,ij->i',delta,forward)/(dist+.01)
    return follow((.81+.19*aim)/(1+(dist/radius)**roll),fade),follow(np.clip(pan*width,-.98,.98),fade),follow(dist,fade)
def place(x,gain,pan,reverb=.22,delay=True):
    # Equal-power stereo image and a fractional interaural delay
    global effects,bus
    for ch,sign in enumerate([-1,1]):
        if delay:
            d=np.maximum(0,-sign*pan)*.000548
            y=np.interp(t-d,t,x)
        else:y=x
        y=y*gain*np.sqrt(.5*(1+pan*sign))
        bus[:,ch]+=y
        effects[:,ch]+=y*reverb
def atmosphere():
    print('Rain, sustained squall and hull resonance',flush=True)
    shore=follow(np.exp(-cam[:,2]/20))
    gust=np.clip(.77+.23*wander(.286)+.175*bell(14.19,1.39)+.33*bell(20,1.373)+.21*bell(27.9,1.561),.32,1.68)
    hard=follow(np.exp(-np.abs(cam[:,2]-46)/23.5)*(np.linalg.norm(cam[:,:2],axis=1)<46))
    wide=normal(.43*band(53,249)+.57*band(260,1200)+.3*band(1556,6700))
    for k in range(2):
        body=band(367,2289)*(.0142+.0047*gust)
        hiss=band(3011,9236,2)*.0071+band(6822,14642)*.0027
        rain=body+hiss+.0101*wide
        rain*=np.clip(.863+.117*gust+.06*wander(3.81),.588,1.631)
        # stochastic impulses on plating and water, synthesized separate resonance bands
        for lo,hi,n,amp in [(700,1867,3197,.0041),(1922,3811,4108,.0072),(3790,7802,12813,.0038),(6077,11931,53518,.0036)]:
            sparks=np.zeros(L);start=rng.integers(0,L,n)
            sparks[start]=rng.choice([-1,1],n)*rng.lognormal(-.23,.569,n).clip(.13,2.2)
            rain+=amp*(.48+hard*.66+shore*.58)*normal(filt(sparks,lo,hi,2))
        for j in range(1293):
            n=rng.integers(0,L-2640);freq=rng.uniform(2391,7419)
            scale=rng.uniform(.003,.014)*(.38+hard[n]*1.39+shore[n]*.728)
            u=t[:2640]
            rain[n:n+2640]+=scale*env(u,.000113,rng.uniform(.0011,.0057))*np.sin(tau*(freq*u+freq*2.51*u*u))
        gustside=(.857+.126*wander(1.423))*gust
        bass=band(35,98)*.013+band(103,391)*.0156+band(424,876)*.0081
        wind=bass*gustside+band(907,1195)*.00391*gustside**1.53
        pressure=band(21,54)*.0055*gustside*gustside
        # gusts pull a faint harmonic through vents
        whistle=band(671+k*12,691+k*12,2)*.00213*gust*gust
        surf=(.019*band(74,243)+.0162*band(264,765)+.0138*band(823,3184))
        swell=.71+.179*np.sin(tau*.26*t+k*.37)+.153*wander(.874)+.124*bell(15.716,.721)
        surf*=swell*(.252+.936*shore)
        bus[:,k]+=rain+wind+pressure+surf+whistle
    for tm,amp,pan in [(.44,.063,-.51),(1.74,.049,.37),(5.856,.019,-.16),(12.38,.035,.43),(14.71,.072,-.21),(18.407,.037,-.615),(20.07,.076,-.471),(23.07,.039,.39),(27.43,.056,.711),(28.18,.072,-.62),(29.57,.049,.314)]:
        crash=(.717*band(65,276)+.361*band(321,2191)+.19*band(3451,6931))*env(t-tm,.092,.649)
        place(crash,amp,pan,.129,False)
def flight():
    for j in range(3):
        print('Flight',j+1,flush=True)
        gain,pan,dist=spatial(rotors[:,j,:],48,1.878,.982,.226)
        # The Doppler term is computed inside each shot, so a camera cut cannot become a pitch transient.
        ranges=np.linalg.norm(rotors[:,j,:]-cam,axis=1)
        speed=np.zeros(nframes)
        cuts=[0]+[k for k in range(1,nframes) if raw[k][1]!=raw[k-1][1]]+[nframes]
        for a,b in zip(cuts,cuts[1:]):
            speed[a:b]=np.gradient(ranges[a:b])*24
        shift=343.0/(343.0+follow(np.clip(speed,-19.5,19.5),.192))
        # rotor 0.926 radians per frame and five main blades
        rpm=.926*24/tau
        phaseR=phase(rpm*shift*(1+.0035*wander(2.4)+.002*j+.001*wander(.357)))+rng.uniform(0,tau)
        blades=5*phaseR
        chops=(.81+.15*np.sin(phaseR)+.13*np.sin(2*phaseR-.6))*np.exp(3.46*(np.cos(blades)-1))
        low=np.sin(2*blades+.283*np.sin(phaseR))*.53+np.sin(3*blades-.144)*.418+np.sin(4*blades)*.321+np.sin(5*blades)*.177
        chop=normal(filt(chops+low*.167,26,191,2))*.686+(.32+.67*chops)*band(49,137)
        whack=normal(filt(np.exp(6.83*(np.cos(phaseR*2)-1))+.53*np.exp(7.6*(np.cos(phaseR*4-.74)-1)),38,149,2))
        wash=band(153,342)*(.053+.94*chops)+band(389,1321)*(.037+.489*chops)
        disturbance=np.exp(4.832*(np.cos(phaseR*2-.19)-1))
        chop=.793*chop+.693*whack+(.687*band(85,176)+.76*band(211,339)+.427*band(472,726))*disturbance
        whine=np.sin(phase((461+j*4.6+1.7*wander(1.823))*shift))*.112+np.sin(phase((936.3+j*3.41+4.16*wander(.866))*shift))*.062
        tail=normal(filt(np.exp(5*(np.cos(phase((29.34+j*.136+.161*wander(1.81))*shift))-1)),47,425))*.109
        w=chop+wash+tail+(whine+.145*band(1719,4183)*chops)*np.exp(-dist/64)
        gain*=.761+.107*np.sin(.794*t+.737*j)+.099*wander(1.61)
        gates=[gate(.16,2.37,.347)+gate(12.38,13.936,.446)+gate(25.22,28.006,.567),gate(6.11,7.98,.453)+gate(17.39,19.771,.433)+gate(28.019,29.528,.346),gate(2.5,4.485,.41)+gate(23.457,25.611,.383)]
        proximity=(.57+.981*gates[j]+(.727*gate(.03,2.09,.272) if j==0 else 0))*(1-.543*gate(8.054,10.526,.336))
        if j==0:proximity*=1+.199*gate(26.042,27.476,.24)
        place(w,.101*gain*proximity,pan,.385)
def generator():
    print('Core and coolant loop',flush=True)
    g,p,d=spatial([2.749,-7.977,45.33],25.932,1.916,.679,.144)
    pulse=1+.13*np.sin((24*t+1)*.112)+.05*np.sin((24*t+1)*.29)+.022*np.cos((24*t+1)*.02)
    angle=.031*24*t
    vane=angle*15
    rotation=(.827+.271*np.cos(vane)+.083*np.cos(2*vane-.16))
    order=15*.031*24/tau
    turbine=phase(order*(1+.00183*wander(.68)))
    body=np.sin(turbine*20+.281*np.sin(vane))*1.112+np.sin(turbine*31)*.86+np.sin(turbine*47+.312)*.572
    body+=.411*np.sin(turbine*61+.176*np.cos(angle))+.202*np.sin(turbine*92)+.087*np.sin(turbine*173+.234)
    cooling=band(43,115)*.467+band(161,387)*.276+band(831,1339)*.114
    sound=(body+.78*cooling+.371*np.sin(turbine*95+.434*np.sin(vane))+.228*np.sin(turbine*141+.337*np.sin(vane)))*rotation*pulse
    hiss=band(711,2230)*(.171+.053*np.sin(vane))+.137*band(376,461)
    accent=.556+1.134*gate(8.13,10.736,.347)
    place(sound+hiss,.074*g*accent+.0032,p,.441)
    # Small valves and relay taps on case left/right
    for tm,pos in [(5.46,(-4,-5,53)),(7.61,(13,-4,51)),(10.48,(-4,-5,48)),(12.713,(-16,-5,25)),(17.8,(22,-5,27)),(23.54,(0,5,39)),(25.21,(4,6,49))]:
        amp,pan,_=spatial(pos,27)
        z=t-tm
        voice=.44*band(1465,5460)*env(z,.006,.161)+.65*band(461,1170)*env(z-.06,.025,.287)
        for i,hz in enumerate([196,374,581,925]):
            voice+=np.sin(phase(hz+rng.uniform(-14,15)))*env(z-.07,.0011,.208/(1+i*.343))/(1+i*.62)
        place(voice,.044*amp,pan,.417)

def harbour():
    print('Dockyard, ship, bollards',flush=True)
    g,p,d=spatial([-72,28,12],97,1.58,.702)
    vox=np.sin(phase(39.71+.324*wander(.479)))+.39*band(67,143)+.428*np.sin(phase(81.5+.28*wander(.681)))
    horn=np.zeros(L)
    for hz,a in [(92.21,1),(92.97,.34),(184.42,.725),(278.19,.624),(373,.161),(463.52,.112)]:
        horn+=a*np.sin(phase(hz+.143*wander(2.463)+.863*np.sin(1.62*t))+.2)
    far=gate(.996,3.831,.237)+.61*gate(27.214,29.076,.327)
    place(vox,.024*g,p,.331)
    place(horn*far,.102*g,p,.87)
    strain=band(116,144)+band(267,285)*.53+band(322,562)*.163
    place(strain*(.64*gate(2.46,4.66,.281)+.437*gate(18.995,20.155,.308)),.077*g,p,.53)
    g,p,d=spatial([-49,67,22],74,1.368)
    cmd=np.zeros_like(t)
    for pulse in [2.858,3.533,4.208,11.18,11.946,19.911,20.622,27.604,28.32]:
        cmd+=gate(pulse,pulse+.168,.018)
    place(.869*np.sin(phase(869))+.167*np.sin(phase(1738)),cmd*g*.053,p,.538)
    for tm in [2.56,3.928,7.086,14.353,19.894,27.773,28.934]:
        u=t-tm
        strike=.721*band(261,712)*env(u,.003,.101)
        for f in [123.78,184.5,347.1,807.36,1641.35]:
            strike= strike+ (.317+97/f)*np.sin(phase(f*rng.uniform(.938,1.11)))*env(u,.0012,rng.uniform(.128,.449))
        place(strike,g*.041,p,.571)
def events():
    print('First wave and storm flash',flush=True)
    # F383 / foreground wave; preceding wash, pressure impact, hiss and return current
    at=(383-1)/24;u=t-at-1/24  # buildup begins first, high-energy transient crests on F383
    _,p,_=spatial([-13.671,1.527,3],29)
    w=(.68*band(59,191)+.631*band(295,1208)+.284*band(1583,3798))*(.318*bell(at-.248,.523)+.956*env(u+.112,.032,.594))
    w+=1.221*band(37,94)*env(u+.072,.023,.285)
    w+=.35*np.sin(phase(40+72*bell(at,.098)))*env(u+.096,.029,.278)
    w+=.429*band(221,713)*env(u+.284,.069,.187)
    place(w,.231,p,.296)
    for k in range(2):
        bus[:,k]+=.076*band(214,2534)*env(u+.193-.049*k,.135,.73)
        bus[:,k]+=.058*band(1684,7761)*env(u+.075,.095,.55)
        bus[:,k]+=.057*band(172,601)*env(u-.364,.176,.813)
        for i in range(191):
            f=rng.integers(0,1599)+730
            start=int(rate*(at+rng.exponential(.312)-.098))
            a=t[:3800];v=rng.uniform(.003,.047)
            bus[start:start+3800,k]+=v*np.sin(tau*(a*f+5*f*a*a))*env(a,.00049,.008)
    # F503 + 23 frames for approximately 330 m of propagation
    at=(526-1)/24;u=t-at
    pan=.497
    crack=.92*band(83,412)*env(u,.003,.187)+.69*band(197,1724)*env(u+.002,.006,.102)+.35*band(2495,6623)*env(u,.004,.086)
    punch=1.061*band(29,103)*env(u,.012,.332)+.67*band(64,208)*env(u-.074,.012,.275)
    place(crack+punch,.188,pan,.521)
    place((.72*band(133,397)+.339*band(347,894))*env(u-.132,.013,.41),.116,-.385,.816)
    flash=normal(band(26,77)+.431*band(65,133)+.235*band(165,327))
    place(flash*env(u,.071,1.158),.197,.332,.57)
    for k in range(2):
        rolling=np.zeros(L)
        for i in range(12):
            off=rng.exponential(.562)
            rolling+=rng.uniform(.021,.061)*np.exp(-.91*off)*(band(27,79)+.46*band(65,259))*env(u-off,.038,.47+off*.832)
        bus[:,k]+=rolling
        bus[:,k]+=.0237*band(36,91)*env(u,.486,2.36)
def contact():
    # Short bursts of droplets ringing on nearby thin metal and the edges of the helmet.
    # Spatial positions are derived from the same listening path as the main sound stage.
    print('Close metal, drains and turbulent eddies',flush=True)
    taps=[((-2,-4,53),4.75,6.49,.064),((12.4,-4.66,50.3),6.55,8.33,.077),((6.541,-6.767,45.33),8.49,10.1,.041),
          ((-4.42,-3.79,38.813),10.57,12.36,.053),((-17.91,-12.12,24),12.677,14.53,.071),((22.179,-5.521,25.028),17.321,19.27,.055),
          ((0,5.4,40.714),22.99,25.34,.044)]
    for pos,start,stop,amp in taps:
        wet=np.zeros_like(t)
        for tm in rng.uniform(start,stop,47):
            n=int(rate*tm);j=round(rate*.113)
            u=t[:j]
            scale=np.clip(rng.lognormal(-.275,.566),.19,1.73)
            rim=rng.uniform(1115,1637)
            sound=.62*band(1240,5621,2,j)*env(u,.000211,.0095)
            sound+=.537*np.sin(tau*(rim*u+141*u*u))*env(u,.0004,rng.uniform(.009,.024))
            sound+=.296*np.sin(tau*(rim*1.61*u))*env(u,.00032,rng.uniform(.004,.017))
            wet[n:n+j]+=scale*sound
        ampfield,pan,_=spatial(pos,24.83,1.694,.932)
        place(wet*gate(start,stop,.093),amp*ampfield,pan,.292)
    # Compressions in the heat exchanger, with a short metallic response.
    for tm,pos,amt in [(5.896,(2.43,-6.18,52.51),.035),(8.581,(2.71,-8.717,45.33),.029),
                       (10.989,(-4.855,-3.981,38),.047),(13.969,(-17.736,-12.645,23.34),.043),
                       (18.63,(22.34,-5.55,29.941),.039),(23.763,(2.863,5.932,44.592),.04)]:
        u=t-tm
        ampfield,pan,_=spatial(pos,28,1.86,.863)
        pressure=(.391*band(368,970)+.284*band(1052,4928)+.428*band(111,283))*env(u+.073,.074,.253)
        catch=.844*band(63,213)*env(u-.068,.003,.061)+.283*band(728,3789)*env(u-.055,.001,.029)
        catch+=.574*band(473,1081)*env(u-.106,.002,.053)
        for f in [132.643,221.639,288.443,691.591,1038.574,2134.92]:
            catch+=(.079+82/f)*np.sin(tau*f*u)*env(u-.073,.003,.219)
        place(pressure+catch,ampfield*amt,pan,.59)
    # A loose pulse of wind under the rotor disc during the last overflight.
    a,p,_=spatial(rotors[:,0,:],37.5,1.756,.923)
    pressure=(band(58,188)+.576*band(389,1227)+.317*band(2654,4439))*bell(26.64,.461)
    place(pressure,a*.038,p,.327)

def mixdown():
    print('Mixdown',flush=True)
    for k in range(2):
        duration=round(2.82*rate)
        u=t[:duration]
        impulse=band(91,3582,3,duration)*env(u-.041,.086,.432)+.726*band(48,458,3,duration)*env(u-.053,.218,.644)
        impulse/=np.sqrt((impulse*impulse).sum())
        for n,d in enumerate([.074,.147,.227,.347,.475,.588]):
            impulse[round((d+rng.uniform(-.019,.021))*rate)]=.302*np.exp(-d/.369)*(-1)**n
        bus[:,k]+=.276*sig.oaconvolve(.77*effects[:,k]+.23*effects[:,1-k],impulse)[:L]
        bus[:,k]=filt(bus[:,k],26,16414,2)
    # Keep storms dynamic. Stereo-linked gain control preserves direction.
    peak=np.sqrt(gaussian_filter1d(np.mean((bus.reshape(-1,240,2))**2,axis=(1,2)),8))
    envelope=np.interp(t,np.arange(len(peak))*.005,peak)
    comp=np.maximum(1,envelope/.097)**(-.354)
    bus[:]*=comp[:,None]
    fader=np.minimum(np.clip(t/.153,0,1),np.clip((30-t)/.63,0,1))
    bus[:]*=np.sin(fader[:,None]*pi*.5)**2
    pre=level(bus)
    drive=float(sys.argv[1]) if len(sys.argv)>1 else .134
    bus[:]=.832*np.tanh(bus*(drive/.832/pre))
    print('RMS, peak, correlation',20*np.log10(level(bus)),20*np.log10(np.abs(bus).max()),np.corrcoef(bus.T)[0,1],flush=True)
    for i in range(30):
        v=bus[rate*i:rate*(i+1)]
        print(i,round(20*np.log10(level(v)),2),round(20*np.log10(np.abs(v).max()),2))
    samples=np.rint((bus*(2**23-2))+(rng.random(bus.shape)-rng.random(bus.shape))*.5).astype('<i4')
    with wave.open(str(work/'mix.wav'),'wb') as file:
        file.setnchannels(2);file.setsampwidth(3);file.setframerate(rate)
        file.writeframes(samples.view(np.uint8).reshape(-1,4)[:,:3].copy().tobytes())
atmosphere()
flight()
generator()
harbour()
events()
contact()
mixdown()
