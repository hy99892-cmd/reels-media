# LOKI theme3 (phone-audible melody) + rain/thunder in M (effects only)
import sys; sys.path.insert(0,'/home/claude/tools'); sys.path.insert(0,'..')
from theme import *
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T); DROP=36.4
MU=theme3(T,DROP,ST[8]+.4); M.add(riser(2.2),DROP-2.2,.45); M.add(boom(),DROP,.9)
def rainbed(ln):
    n=int(ln*SR); b,a=ss.butter(2,[700/(SR/2),6500/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))
r=rainbed(T); t=np.arange(len(r))/SR; e=np.interp(t,[0,4.6,4.9,9.3,9.6,33,34,40.6,40.8,T-1,T],[1,1,.4,.4,.9,.9,.0,.0,1.5,.8,0]); M.add(r*e*.22,0,.55)
def thunder(ln=2.6):
    n=int(ln*SR); t=np.arange(n)/SR; b,a=ss.butter(2,260/(SR/2)); x=ss.lfilter(b,a,rng.standard_normal(n))*4; return x*np.exp(-t*1.7)*(1-np.exp(-t*30))+np.exp(-t*30)*rng.standard_normal(n)*.4
M.add(thunder(),1.0,.5); M.add(thunder(3),DROP+.1,.7); M.add(thunder(2),39.25,.4); M.add(boom(),40.72,.8); M.add(whoosh(.9),40.4,.5)
def zapS(ln=.5):
    n=int(ln*SR); t=np.arange(n)/SR; b,a=ss.butter(2,2500/(SR/2),'high'); return ss.lfilter(b,a,rng.standard_normal(n))*(rng.random(n)>.5)*np.exp(-t*7)*(np.sin(2*np.pi*23*t)>0)
for q in (36.9,37.7,38.3,39.4,40.1): M.add(zapS(),q,.22)
WT=lambda x: np.interp(x,[0,4.6,9.3,25.8,33.6,40.8,T],[0,4.6,7.3,23.7,28.9,31.1,37.5])
tt=np.linspace(0,T,4000); ww=WT(tt); w=.51
while w<ww[-1]:
    x=float(np.interp(w,ww,tt))
    if x>3.3: M.add(step(),x,.55 if 8<x<9.6 or 25.6<x<28.5 else .3)
    w+=1.02
M.add(whoosh(1.2),4.7,.35)
finalize3(MU[:M.N],M,'.',T-1.4,DROP)
