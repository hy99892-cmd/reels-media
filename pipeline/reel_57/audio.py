import sys; sys.path.insert(0,'/home/claude/tools57')
from sfx import *
import json, numpy as np
K=json.load(open('kt.json')); T=K['T']; rs=np.random.RandomState(57)
Mu=Mix(T); M=Mix(T)
print(score(Mu,5701,'dark',.9,0,K['B_TOP']+.3))
print(score(Mu,5709,'epic',.9,K['B_TOP']-.2,T-K['B_TOP']+.2))
N=M.N; tt=np.arange(N)/SR
def noise(d,lo,hi):
    n=int(d*SR); b,a=ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return ss.lfilter(b,a,rs.randn(n))
# A: sand/snow slide hiss rising, then skid
d=K['A_SL1']-K['A_SL0']+.4; h=noise(d,800,6000); e=np.linspace(.2,1,len(h))**1.5; e[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR)); M.add(h*e,K['A_SL0'],.09)
M.add(whoosh(.8),K['A_SL0']+.2,.08)
sk=noise(.45,400,3000)*np.exp(-np.arange(int(.45*SR))/SR*6); M.add(sk,K['A_SL1'],.16)
# laugh-ish blips while sliding (tiny pitched pops)
def pop(fr):
    n=int(.06*SR); t2=np.arange(n)/SR; return np.sin(2*np.pi*fr*(1+3*t2)*t2)*np.exp(-t2*50)
for i in range(6): M.add(pop(700+90*(i%3)),K['A_SL0']+.4+i*.3,.05)
# looking up at the wall: low boom
M.add(boom(55),K['A_LOOK']-.05,.28)
# A jumps: thump on wall, scrape down, land
def scrape(d):
    x=noise(d,1200,7000); return x*np.linspace(1,.3,len(x))
for j in [K['A_J1'],K['A_J2']]:
    M.add(whoosh(.3),j+.3,.06); M.add(punch(),j+.6,.12); M.add(scrape(.35),j+1.0,.08); M.add(boom(80),j+1.35,.14)
# A sits: sad descending tones
def tone(fr,d=1.2):
    n=int(d*SR); t2=np.arange(n)/SR; return np.sin(2*np.pi*fr*t2)*np.exp(-t2*2.5)*np.minimum(1,t2/.01)
for i,f in enumerate([392,349,311]): M.add(tone(f),K['A_SIT']+.1+i*.25,.04)
# B: heavy footsteps up the hill + heartbeat + breath
def step():
    n=int(.14*SR); t2=np.arange(n)/SR; return np.sin(2*np.pi*(80+50*np.exp(-t2*40))*t2)*np.exp(-t2*30)+.3*np.pad(noise(.05,300,2000),(0,n))[:n]*np.exp(-t2*40)
x=K['B_C0']+.2
while x<K['B_TOP']:
    if not (K['B_SLIP']<x<K['B_SLIP']+.8): M.add(step(),x,.14)
    x+=.53
x=K['B_C0']+.4
while x<K['B_TOP']: M.add(heart(),x,.13); x+=.7
M.add(scrape(.4),K['B_SLIP'],.09)
br=noise(.7,300,1800)*np.sin(np.linspace(0,np.pi,int(.7*SR))); M.add(br,K['B_TOP']+.1,.07); M.add(br,K['B_TOP']+.85,.05)
# B glides down: light steps + whoosh, riser into gold
x=K['B_G0']
while x<K['B_GOLD']: M.add(step(),x,.06); x+=.33
M.add(riser(K['B_GOLD']-K['B_G0']),K['B_G0'],.07)
def chime(fr):
    n=int(2.4*SR); t2=np.arange(n)/SR; return (np.sin(2*np.pi*fr*t2)+.4*np.sin(2*np.pi*fr*2.76*t2)*np.exp(-t2*3))*np.exp(-t2*1.8)*np.minimum(1,t2/.004)
for i,f in enumerate([523,659,784,1047]): M.add(chime(f),K['B_GOLD']+i*.11,.07)
M.add(boom(70),K['B_GOLD'],.12)
mu=Mu.m/np.max(np.abs(Mu.m))*.42; fx=M.m/np.percentile(np.abs(M.m),99.9)*.6
out=mu+fx; out=np.tanh(out/.9)*.9
f=np.ones(N); a0=int(.06*SR); f[:a0]=np.linspace(0,1,a0); fo=int((T-.7)*SR); f[fo:]=np.linspace(1,0,N-fo)**.5*.6+.4*np.linspace(1,0,N-fo); out*=f
out=ss.lfilter(*ss.butter(2,10000/(SR/2)),out); out=out/np.max(np.abs(out))*.95
sf.write('mix.wav',np.stack([out,out],1),SR); print('ok')
