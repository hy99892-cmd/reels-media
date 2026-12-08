import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def chirp(): n=int(.18*SR); tt=np.arange(n)/SR; f0=2600+1400*tt/.18; return np.sin(2*np.pi*np.cumsum(f0)/SR)*np.exp(-tt*18)*.6
def hissy(ln=1.5): n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[1500/(SR/2),8000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.sin(np.pi*tt/ln)*.6
def windamb(ln): n=int(ln*SR); b,a=ss.butter(2,[200/(SR/2),900/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n)); tt=np.arange(n)/SR; return x*(.5+.4*np.sin(tt*.7))*.35
print(score(M, 2707, 'tender', .85, 0, ST[6]))
print(score(M, 2717, 'dark', .8, ST[6], ST[8]-ST[6]))
print(score(M, 2727, 'epic', .9, ST[8], ST[10]-ST[8]))
print(score(M, 2737, 'tender', .9, ST[10], T-ST[10]))
M.add(windamb(T),0,.25); M.add(ding(1600),ST[0]+.4,.15)
M.add(whoosh(.5),ST[2]+.4,.25); M.add(punch(),ST[2]+1.0,.25)
M.add(hissy(2.2),ST[3]+.8,.3)
for j in range(9): M.add(chirp(),ST[4]-.3+j*.22,.25); M.add(chirp(),ST[4]+.6+j*.18,.15)
M.add(hissy(1.5),ST[5]+.9,.35); M.add(shatter(),ST[5]+1.6,.35); M.add(boom(90),ST[5]+1.6,.3)
M.add(riser(2.0),ST[6]+.2,.15); M.add(boom(60),ST[6]+2.3,.25)
for x in np.arange(ST[8],ST[9]-.2,.33): M.add(tick(),x,.08)
M.add(knock(),ST[9]-.5,.35); M.add(knock(),ST[9]-.25,.35); M.add(ding(1200),ST[9]+3.4,.15)
M.add(riser(2.5),ST[10]+.2,.12); M.add(ding(1500),ST[10]+3.0,.15); M.add(ding(1800),ST[11]+3.0,.15)
finalize(M,'.',T-1.2)
