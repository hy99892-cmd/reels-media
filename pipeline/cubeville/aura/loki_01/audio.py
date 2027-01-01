# LOKI theme3 (phone-audible melody) + lamps, footsteps in M (effects only)
import sys; sys.path.insert(0,'/home/claude/tools'); sys.path.insert(0,'..')
from theme import *
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T); DROP=ST[6]-.05
MU=theme4(T,DROP,ST[9]+1.6)
def zap(g):  # lamp dying: buzz + thunk
    n=int(.4*SR); t=np.arange(n)/SR; x=np.sign(np.sin(2*np.pi*100*t))*(rng.random(n)>.4)*(t<.16)*.2; b,a=ss.butter(2,3000/(SR/2)); return (ss.lfilter(b,a,x)+np.sin(2*np.pi*70*t)*np.exp(-t*18)*.7)*g
for j in range(10): M.add(zap(.35+.06*j),1.5+j*.36+.3,.55); M.add(zap(.3),ST[9]+.9+j*.22,.35)
def step():
    n=int(.3*SR); t=np.arange(n)/SR; b,a=ss.butter(2,[60/(SR/2),900/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*np.exp(-t*24)*.9+np.sin(2*np.pi*62*t)*np.exp(-t*22)*.7
k=.51
while k<T-1.2:
    if k>5: M.add(step(),k,.5 if ST[2]-.2<k<ST[3] or ST[5]<k<ST[6] else .3)
    k+=1.02
M.add(riser(2.2),DROP-2.2,.45); M.add(boom(),DROP,.9); M.add(boom(),ST[8]+.75,.9); M.add(whoosh(.8),ST[7]-.2,.4); M.add(boom(),ST[4],.5)
finalize3(MU[:M.N],M,'.',T-1.4,DROP)
