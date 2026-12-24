import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
K=json.load(open('kt.json')); T=K['T']; rs=np.random.RandomState(53)
Mu=Mix(T); M=Mix(T)
print(score(Mu,5301,'dark',.9,0,K['CLEAR0']+.4))
print(score(Mu,5307,'tender',.9,K['CLEAR0'],T-K['CLEAR0']))
N=M.N; tt=np.arange(N)/SR
# rain bed: fades out as the sky clears
b,a=ss.butter(2,[700/(SR/2),6500/(SR/2)],'band'); rn=ss.lfilter(b,a,rs.randn(N))
cl_=np.clip((tt-K['CLEAR0'])/2.6,0,1); lvl=1-cl_*cl_*(3-2*cl_); lvl=np.maximum(lvl,np.clip((tt-K['CROSS'])/(T-K['CROSS']),0,1))
M.add(rn*lvl,0,.14)
def engine(L,f0=48,f1=90):
    n=int(L*SR); t2=np.arange(n)/SR; fr=f0+(f1-f0)*np.clip(t2/L,0,1); s=np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR))*.5+np.sin(2*np.pi*np.cumsum(fr*2)/SR)*.3
    b,a=ss.butter(2,600/(SR/2)); return ss.lfilter(b,a,s)
def hiss(L=.5):
    n=int(L*SR); t2=np.arange(n)/SR; b,a=ss.butter(2,3000/(SR/2),'high'); return ss.lfilter(b,a,rs.randn(n))*env(.02,.3,L)
def splash():
    n=int(.16*SR); t2=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),3000/(SR/2)],'band'); return ss.lfilter(b,a,rs.randn(n))*np.exp(-t2*30)*2
def thud():
    n=int(.3*SR); t2=np.arange(n)/SR; return np.sin(2*np.pi*(60+40*np.exp(-t2*30))*t2)*np.exp(-t2*14)
def squeal(L=.9):
    n=int(L*SR); t2=np.arange(n)/SR; fr=2400+300*np.sin(t2*40); return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(.05,.4,L)*.4
def crack():
    n=int(.5*SR); t2=np.arange(n)/SR; b,a=ss.butter(2,1500/(SR/2),'high'); return ss.lfilter(b,a,rs.randn(n))*np.exp(-t2*12)*(rs.rand(n)>.6)
def chime(fr):
    n=int(2.0*SR); t2=np.arange(n)/SR; return (np.sin(2*np.pi*fr*t2)+.4*np.sin(2*np.pi*fr*2.76*t2)*np.exp(-t2*3))*np.exp(-t2*2.2)*np.minimum(1,t2/.004)
def tickh():
    n=int(.05*SR); t2=np.arange(n)/SR; return np.sin(2*np.pi*1800*t2)*np.exp(-t2*90)
# bus 1: door hiss, engine pulls away
M.add(hiss(.45),0,.12); M.add(engine(2.8)*np.linspace(1,.15,int(2.8*SR)),K['BUS1_GO'],.18)
# running splashes
x=.05
while x<K['DEC_END']: M.add(splash(),x,.18); x+= .19 if x<K['RUN_END'] else .3
M.add(thud(),K['KNEEL1']-.1,.35)
# bridge: cracks, collapse boom, debris, brake squeal, hazard ticks
for q in range(3): M.add(crack(),K['CRACK']+q*.15,.16)
M.add(boom(50),K['FALL']+.05,.38); M.add(whoosh(1.0),K['FALL'],.12)
M.add(squeal(1.0),K['BRAKE'],.10)
h=K['STOPB']-.2
while h<K['CLEAR0']+1.5: M.add(tickh(),h,.05); h+=1/1.6
# walking steps
for i in range(6): M.add(splash(),K['WALK0']+.2+i*.28,.08)
# bus 2: soft engine, door opens with a warm chime
M.add(engine(1.6,70,45)*np.linspace(.2,1,int(1.6*SR))*np.linspace(1,0,int(1.6*SR))**.3,K['B2_IN0'],.13)
M.add(hiss(.5),K['B2_DOOR'],.1)
for i,f in enumerate([784,988,1175,1568]): M.add(chime(f),K['B2_DOOR']+.1+i*.12,.07)
for i in range(5): M.add(splash(),K['GO0']+.15+i*.3,.06)
M.add(hiss(.4),K['B2_SHUT'],.08)
mu=Mu.m/np.max(np.abs(Mu.m))*.42; fx=M.m/np.percentile(np.abs(M.m),99.9)*.6
out=mu+fx; out=np.tanh(out/.9)*.9
f=np.ones(N); a0=int(.06*SR); f[:a0]=np.linspace(0,1,a0); fo=int((T-.7)*SR); f[fo:]=np.linspace(1,0,N-fo)**.5*.6+.4*np.linspace(1,0,N-fo); out*=f
out=ss.lfilter(*ss.butter(2,10000/(SR/2)),out); out=out/np.max(np.abs(out))*.95
sf.write('mix.wav',np.stack([out,out],1),SR); print('ok')
