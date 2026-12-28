import sys; sys.path[:0]=['/home/claude/toolsA','/home/claude/tools']
from sfx import *
import json, numpy as np
K=json.load(open('kt.json')); T=K['T']; rs=np.random.RandomState(61)
Mu=Mix(T); M=Mix(T)
print(score(Mu,6101,'dark',.9,0,K['SUMMIT']+.3))
print(score(Mu,6107,'epic',.9,K['SUMMIT']-.2,T-K['SUMMIT']+.2))
def noise(d,lo,hi):
    n=int(d*SR); b,a=ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return ss.lfilter(b,a,rs.randn(n))
def step(g=1):
    n=int(.12*SR); t2=np.arange(n)/SR; return (np.sin(2*np.pi*(90+40*np.exp(-t2*40))*t2)*np.exp(-t2*35)+.3*noise(.12,300,2000)*np.exp(-t2*40))*g
def grip():
    n=int(.16*SR); t2=np.arange(n)/SR; return noise(.16,1500,7000)*np.exp(-t2*30)+np.sin(2*np.pi*120*t2)*np.exp(-t2*40)*.6
def chime(fr,d=1.8):
    n=int(d*SR); t2=np.arange(n)/SR; return (np.sin(2*np.pi*fr*t2)+.4*np.sin(2*np.pi*fr*2.76*t2)*np.exp(-t2*3))*np.exp(-t2*2.2)*np.minimum(1,t2/.004)
# grey walkers: soft constant footsteps, the whole loop
x=.1
while x<T-.2: M.add(step(),x,.025); x+=.31
# climbs: crouch whoosh, grab, effort, gold chime that rises each ledge
notes=[523,587,659,784,880]
for i,c0 in enumerate(K['C0']):
    M.add(whoosh(.35),c0+.2,.06)
    if i!=2: M.add(grip(),c0+.45,.18)
    M.add(noise(.45,250,1500)*np.sin(np.linspace(0,np.pi,int(.45*SR))),c0+.62 if i!=2 else K['PULL3'],.05)
for i,gt in enumerate(K['GR']):
    M.add(chime(notes[i]),gt,.09); M.add(grip(),gt,.16)
# slip: first grip, crumble, scream-ish whoosh, heartbeat while hanging
M.add(grip(),K['SLIP_G'],.18)
cr=noise(.9,800,6000)*np.exp(-np.arange(int(.9*SR))/SR*4); M.add(cr,K['SLIP'],.16)
for j in range(10): M.add(step(),K['SLIP']+.05+j*.07+rs.rand()*.03,.06)
M.add(boom(70),K['SLIP'],.22); M.add(whoosh(.4),K['SLIP'],.08)
x=K['SLIP']+.25
while x<K['REGRAB']: M.add(heart(),x,.16); x+=.5
# summit
M.add(riser(K['SUMMIT']-K['C0'][4]),K['C0'][4],.08)
M.add(boom(60),K['GOLDT'],.3)
for i,f0 in enumerate([523,659,784,1047]): M.add(chime(f0,2.6),K['GOLDT']+i*.11,.09)
mu=Mu.m/np.max(np.abs(Mu.m))*.42; fx=M.m/np.percentile(np.abs(M.m),99.9)*.6
out=mu+fx; out=np.tanh(out/.9)*.9; N=M.N
f=np.ones(N); a0=int(.06*SR); f[:a0]=np.linspace(0,1,a0); fo=int((T-.7)*SR); f[fo:]=np.linspace(1,0,N-fo)**.5*.6+.4*np.linspace(1,0,N-fo); out*=f
out=ss.lfilter(*ss.butter(2,10000/(SR/2)),out); out=out/np.max(np.abs(out))*.95
sf.write('mix.wav',np.stack([out,out],1),SR); print('ok')
