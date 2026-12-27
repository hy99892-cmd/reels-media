import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
K=json.load(open('kt.json')); T=K['T']; rs=np.random.RandomState(59)
Mu=Mix(T); M=Mix(T)
print(score(Mu,5901,'dark',.9,0,K['LAND']+.2))
print(score(Mu,5907,'tender',.9,K['LAND']+.6,T-K['LAND']-.6))
N=M.N
def noise(d,lo,hi):
    n=int(d*SR); b,a=ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return ss.lfilter(b,a,rs.randn(n))
# creak: slow modulated low noise + squeal
d=K['SNAP']-K['CREAK']; n=int(d*SR); t2=np.arange(n)/SR
cr=noise(d,150,900)*(.5+.5*np.sign(np.sin(2*np.pi*18*t2)))*np.linspace(.3,1,n)
cr+= .3*np.sin(2*np.pi*(190+40*np.sin(t2*3))*t2)*np.linspace(0,1,n)
M.add(cr,K['CREAK'],.12)
# snap crack
sn=noise(.25,800,7000)*np.exp(-np.arange(int(.25*SR))/SR*25); M.add(sn,K['SNAP'],.35)
M.add(whoosh(1.0),K['SNAP']+.05,.12)
# CRASH
M.add(boom(48),K['LAND'],.55); M.add(shatter(),K['LAND']+.02,.12)
cr2=noise(1.2,200,5000)*np.exp(-np.arange(int(1.2*SR))/SR*3.5); M.add(cr2,K['LAND'],.3)
# crowd gasp + murmur, camera shutters
gs=noise(.6,600,3000)*np.sin(np.linspace(0,np.pi,int(.6*SR))); M.add(gs,K['LAND']+.15,.12)
mm=noise(4.5,250,1400)*(0.6+0.4*np.sin(np.arange(int(4.5*SR))/SR*7)); mm*=np.minimum(1,np.linspace(4,0,len(mm))); M.add(mm,K['TURN'],.05)
def shutter():
    a=noise(.03,2000,9000)*np.exp(-np.arange(int(.03*SR))/SR*120); b=noise(.04,1500,8000)*np.exp(-np.arange(int(.04*SR))/SR*100)
    o=np.zeros(int(.12*SR)); o[:len(a)]+=a; o[int(.07*SR):int(.07*SR)+len(b)]+=b; return o
for i,tt in enumerate([4.0,4.35,4.9,5.6,6.1,6.9,7.7,8.4]): M.add(shutter(),tt,.10 if tt<7 else .05)
# water drips (soft, constant, the only sound of the growing)
x=.2
while x<T-.8: M.add(noise(.05,1800,5000)*np.exp(-np.arange(int(.05*SR))/SR*60),x,.025); x+=.45+rs.rand()*.2
def chime(fr):
    n=int(2.4*SR); t2=np.arange(n)/SR; return (np.sin(2*np.pi*fr*t2)+.4*np.sin(2*np.pi*fr*2.76*t2)*np.exp(-t2*3))*np.exp(-t2*1.8)*np.minimum(1,t2/.004)
for i,f in enumerate([523,659,784,1047]): M.add(chime(f),K['GROW1']-.4+i*.14,.05)
mu=Mu.m/np.max(np.abs(Mu.m))*.42; fx=M.m/np.percentile(np.abs(M.m),99.9)*.6
out=mu+fx; out=np.tanh(out/.9)*.9
f=np.ones(N); a0=int(.06*SR); f[:a0]=np.linspace(0,1,a0); fo=int((T-.7)*SR); f[fo:]=np.linspace(1,0,N-fo)**.5*.6+.4*np.linspace(1,0,N-fo); out*=f
out=ss.lfilter(*ss.butter(2,10000/(SR/2)),out); out=out/np.max(np.abs(out))*.95
sf.write('mix.wav',np.stack([out,out],1),SR); print('ok')
