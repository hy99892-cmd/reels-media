import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
K=json.load(open('kt.json')); T=K['T']; rs=np.random.RandomState(51)
Mu=Mix(T); M=Mix(T)
print(score(Mu,5107,'dark',.9,0,K['C_OPEN0']+.2))
print(score(Mu,5113,'epic',.9,K['C_OPEN0'],T-K['C_OPEN0']))
N=M.N; tt=np.arange(N)/SR
# sand hiss: continuous, three rooms + room 4 until the door opens
b,a=ss.butter(2,[1800/(SR/2),7000/(SR/2)],'band'); hiss=ss.lfilter(b,a,rs.randn(N))*(.7+.3*np.sin(2*np.pi*.7*tt))
lvl=np.ones(N)*.75; lvl[tt>K['C_OPEN0']]=.6
M.add(hiss*lvl,0,.16)
def thump():
    n=int(.25*SR); t2=np.arange(n)/SR; return np.sin(2*np.pi*(70+60*np.exp(-t2*30))*t2)*np.exp(-t2*16)+rs.randn(n)*np.exp(-t2*60)*.4
def creak(L=.9):
    n=int(L*SR); t2=np.arange(n)/SR; fr=180+120*np.sin(t2*5)+40*np.sin(t2*17); s=ss.sawtooth(2*np.pi*np.cumsum(fr)/SR); b,a=ss.butter(2,[400/(SR/2),2600/(SR/2)],'band'); return ss.lfilter(b,a,s)*env(.08,.35,L)
def chime(fr):
    n=int(2.0*SR); t2=np.arange(n)/SR; return (np.sin(2*np.pi*fr*t2)+.4*np.sin(2*np.pi*fr*2.76*t2)*np.exp(-t2*3))*np.exp(-t2*2.2)*np.minimum(1,t2/.004)
def coin():
    n=int(.5*SR); t2=np.arange(n)/SR; return (np.sin(2*np.pi*3200*t2)+.6*np.sin(2*np.pi*4700*t2))*np.exp(-t2*9)
def blip(fr=520):
    n=int(.18*SR); t2=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*fr*t2))*np.exp(-t2*18)*.5
def fstep():
    n=int(.12*SR); t2=np.arange(n)/SR; b,a=ss.butter(2,500/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-t2*40)*2
for p in K['PUN']: M.add(thump(),p,.32); M.add(punch(),p,.12)
for c in K['COIN']: M.add(coin(),c+.25,.05); M.add(coin(),c+1.12,.04)
for e in K['EGOB']: M.add(blip(420),e,.12); M.add(blip(320),e+.12,.1)
# calm: push strain, steps back, the sign, steps forward, the pull
for q in range(3): M.add(fstep(),K['C_BACK0']+.15+q*.28,.22)
M.add(ding(1760),K['C_SIGN'],.12); M.add(whoosh(.4),K['C_SIGN']-.15,.12)
for q in range(3): M.add(fstep(),K['C_FWD0']+.1+q*.24,.22)
M.add(knock(),K['C_GRAB'],.15)
M.add(creak(1.0),K['C_OPEN0'],.4)
M.add(riser(1.0),K['C_OPEN0']-.6,.18); M.add(boom(55),K['C_OPEN0']+.35,.3)
for i,f in enumerate([784,988,1175,1568]): M.add(chime(f),K['C_OPEN0']+.4+i*.12,.08)
# sand pours out the door
b,a=ss.butter(2,[600/(SR/2),3000/(SR/2)],'band'); pour=ss.lfilter(b,a,rs.randn(int(2.2*SR)))*env(.2,.9,2.2); M.add(pour,K['C_OPEN0']+.4,.2)
for q in range(4): M.add(fstep(),K['C_LEAVE0']+.2+q*.4,.16)
mu=Mu.m/np.max(np.abs(Mu.m))*.45; fx=M.m/np.percentile(np.abs(M.m),99.9)*.6
out=mu+fx; out=np.tanh(out/.9)*.9
f=np.ones(N); a0=int(.06*SR); f[:a0]=np.linspace(0,1,a0); fo=int((T-.7)*SR); f[fo:]=np.linspace(1,0,N-fo); out*=f
out=ss.lfilter(*ss.butter(2,10000/(SR/2)),out); out=out/np.max(np.abs(out))*.95
sf.write('mix.wav',np.stack([out,out],1),SR); print('ok')
