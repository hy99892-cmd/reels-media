import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
K=json.load(open('kt.json')); T=K['T']; rs=np.random.RandomState(50)
Mu=Mix(T); M=Mix(T)
print(score(Mu,5003,'tender',.9,0,4.9))
print(score(Mu,5011,'tender',.9,K['CANDLE']-.1,T-K['CANDLE']+.1))
def spd(t):
    if t<K['STOP0']: return 1.
    if t<K['STOP1']: u=(t-K['STOP0'])/(K['STOP1']-K['STOP0']); return 1-u*u*(3-2*u)
    if t<K['GO']: return 0.
    u=min(1,(t-K['GO'])/.45); return 1.25*u*u*(3-2*u)
N=M.N; tt=np.arange(N)/SR; sp=np.array([spd(x) for x in tt[::100]]); sp=np.interp(np.arange(N),np.arange(0,N,100),sp)
ph=np.cumsum(sp)/SR*1.15  # crank revolutions
b,a=ss.butter(2,[250/(SR/2),1200/(SR/2)],'band'); whir=ss.lfilter(b,a,rs.randn(N))*sp*(.6+.4*np.abs(np.sin(np.pi*ph*2)))
M.add(whir,0,.5)
hum=np.sin(2*np.pi*100*tt)*.5+np.sin(2*np.pi*200*tt)*.2
lit=np.ones(N); lit[(tt>K['DIE'][2])&(tt<K['BACK'][0])]=0; lit=np.convolve(lit,np.ones(2000)/2000,'same')
M.add(hum*lit*.08,0,1)
# chain ticks
last=0
for i in range(1,N,50):
    if int(ph[i]*4)>int(ph[last]*4): M.add(tick(),tt[i],.08)
    last=i
def click():
    n=int(.12*SR); t2=np.arange(n)/SR; return rs.randn(n)*np.exp(-t2*140)+np.sin(2*np.pi*1500*t2)*np.exp(-t2*60)*.5
def powerdown(L=1.0):
    n=int(L*SR); t2=np.arange(n)/SR; fr=220*np.exp(-t2*2.5)+40; return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t2*3)
def powerup(L=1.0):
    n=int(L*SR); t2=np.arange(n)/SR; fr=60+260*(1-np.exp(-t2*5)); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t2*2.2)*np.minimum(1,t2/.03)
def breath(L=1.1,inh=True):
    n=int(L*SR); t2=np.arange(n)/SR; b,a=ss.butter(2,[400/(SR/2),2500/(SR/2)],'band'); e=np.sin(np.pi*t2/L)**2; return ss.lfilter(b,a,rs.randn(n))*e*(1.3 if inh else 1)
def chime(fr):
    n=int(2.0*SR); t2=np.arange(n)/SR; return (np.sin(2*np.pi*fr*t2)+.4*np.sin(2*np.pi*fr*2.76*t2)*np.exp(-t2*3))*np.exp(-t2*2.2)*np.minimum(1,t2/.004)
def fstep():
    n=int(.12*SR); t2=np.arange(n)/SR; b,a=ss.butter(2,500/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-t2*40)*2
def creak(L=.6):
    n=int(L*SR); t2=np.arange(n)/SR; fr=200+90*np.sin(t2*6); s=ss.sawtooth(2*np.pi*np.cumsum(fr)/SR); b,a=ss.butter(2,[500/(SR/2),2400/(SR/2)],'band'); return ss.lfilter(b,a,s)*env(.05,.3,L)
for d in K['DIE']:
    for q in range(5): M.add(click(),d-.35+q*.07+rs.rand()*.03,.25)
    M.add(click(),d,.5); M.add(powerdown(1.0),d,.35); M.add(boom(45),d,.25)
# breathing in the dark
for i,b0 in enumerate([4.35,5.6,6.9,8.1]): M.add(breath(.9,True),b0,.55); M.add(breath(1.0,False),b0+.95,.4)
M.add(heart(),7.25,.35); M.add(heart(),8.0,.3)
# child: up, steps, candle
for q in range(4): M.add(fstep(),K['STAND']+.35+q*.17,.25)
M.add(whoosh(.35),K['CANDLE']-.15,.25); M.add(chime(1568),K['CANDLE'],.08); M.add(ding(1320),K['CANDLE']+.05,.05)
for q in range(9): M.add(knock(),K['STAIR0']+.12+q*.105,.28)
for q in range(3): M.add(fstep(),K['STAIR1']+.05+q*.16,.25)
M.add(creak(.6),K['SIT']-.25,.3); M.add(riser(1.0),K['GO']-.6,.2)
for i,b0 in enumerate(K['BACK']): M.add(powerup(1.0),b0,.35); M.add(click(),b0,.4); M.add(chime([784,988,1175][i]),b0+.05,.12)
M.add(chime(1568),K['BACK'][2]+.5,.08)
# mix: music under, sfx on top; loop-friendly edges
mu=Mu.m/np.max(np.abs(Mu.m))*.42; fx=M.m/np.percentile(np.abs(M.m),99.9)*.6
out=mu+fx; out=np.tanh(out/.9)*.9
f=np.ones(N); a0=int(.06*SR); f[:a0]=np.linspace(0,1,a0); fo=int((T-.7)*SR); f[fo:]=np.linspace(1,0,N-fo); out*=f
out=ss.lfilter(*ss.butter(2,10000/(SR/2)),out); out=out/np.max(np.abs(out))*.95
sf.write('mix.wav',np.stack([out,out],1),SR); print('ok')
