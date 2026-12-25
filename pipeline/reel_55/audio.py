import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
K=json.load(open('kt.json')); T=K['T']; rs=np.random.RandomState(55)
Mu=Mix(T); M=Mix(T)
print(score(Mu,5501,'dark',.9,0,K['GAIN0']+.3))
print(score(Mu,5519,'epic',.9,K['GAIN0']-.2,T-K['GAIN0']+.2))
N=M.N; tt=np.arange(N)/SR
# escalator motor hum + belt hiss, fading a little when he reaches the light
hum=(np.sin(2*np.pi*50*tt)+.5*np.sin(2*np.pi*100*tt)+.25*np.sin(2*np.pi*150*tt))*(1+.15*np.sin(2*np.pi*.6*tt))
b,a=ss.butter(2,[300/(SR/2),2500/(SR/2)],'band'); belt=ss.lfilter(b,a,rs.randn(N))
lv=1-.5*np.clip((tt-K['TOP'])/1.5,0,1)
M.add(hum*lv,0,.05); M.add(belt*lv,0,.035)
def clack():
    n=int(.08*SR); t2=np.arange(n)/SR; b,a=ss.butter(2,[800/(SR/2),5000/(SR/2)],'band'); return ss.lfilter(b,a,rs.randn(n))*np.exp(-t2*70)
x=.1
while x<T: M.add(clack(),x,.05*(1-.5*min(1,max(0,(x-K['TOP'])/1.5)))); x+=.55
# crowd phone pings / scroll ticks
for i in range(9):
    at=.3+rs.rand()*(K['LOOKUP']-.3); M.add(ding(1500+rs.randint(0,4)*180),at,.025)
def tickp():
    n=int(.03*SR); t2=np.arange(n)/SR; return np.sin(2*np.pi*2600*t2)*np.exp(-t2*160)
for i in range(30): M.add(tickp(),rs.rand()*T,.02)
# phone drop: clatter bouncing down
def clat(fr=1800):
    n=int(.12*SR); t2=np.arange(n)/SR; b,a=ss.butter(2,[fr*.5/(SR/2),min(fr*3,20000)/(SR/2)],'band'); return ss.lfilter(b,a,rs.randn(n))*np.exp(-t2*45)
for j,d in enumerate([0,.33,.55,.72,.86,.98,1.08]): M.add(clat(2200-j*120),K['DROP']+d,.22*(.85**j))
# look up: soft riser of breath
M.add(whoosh(.6),K['LOOKUP']-.1,.08)
# footsteps on metal steps
def step():
    n=int(.14*SR); t2=np.arange(n)/SR; return (np.sin(2*np.pi*(90+60*np.exp(-t2*40))*t2)*np.exp(-t2*30)+.4*np.pad(clat(1400),(0,n))[:n])
x=K['WALK0']+.1
while x<K['LAND']:
    M.add(step(),x,.16)
    rate=3.4 if x<K['GAIN0'] else 3.4+ (x-K['GAIN0'])/(K['TOP']-K['GAIN0'])*4.5
    x+=1/rate
# heartbeat during the struggle
x=K['WALK0']+.3
while x<K['GAIN0']+.4: M.add(heart(),x,.18); x+=.62
M.add(riser(K['TOP']-K['GAIN0']+.2),K['GAIN0']-.2,.10)
M.add(whoosh(1.0),K['TOP']-.3,.14); M.add(boom(70),K['TOP']+.02,.2)
def chime(fr):
    n=int(2.4*SR); t2=np.arange(n)/SR; return (np.sin(2*np.pi*fr*t2)+.4*np.sin(2*np.pi*fr*2.76*t2)*np.exp(-t2*3))*np.exp(-t2*1.8)*np.minimum(1,t2/.004)
for i,f in enumerate([523,659,784,1047]): M.add(chime(f),K['TOP']+.05+i*.11,.07)
for i,f in enumerate([784,988]): M.add(chime(f),K['WAKE']+.1+i*.15,.05)
x=K['WAKE']+.8
while x<K['CROSS']: M.add(step(),x,.08); x+=.36
mu=Mu.m/np.max(np.abs(Mu.m))*.42; fx=M.m/np.percentile(np.abs(M.m),99.9)*.6
out=mu+fx; out=np.tanh(out/.9)*.9
f=np.ones(N); a0=int(.06*SR); f[:a0]=np.linspace(0,1,a0); fo=int((T-.7)*SR); f[fo:]=np.linspace(1,0,N-fo)**.5*.6+.4*np.linspace(1,0,N-fo); out*=f
out=ss.lfilter(*ss.butter(2,10000/(SR/2)),out); out=out/np.max(np.abs(out))*.95
sf.write('mix.wav',np.stack([out,out],1),SR); print('ok')
