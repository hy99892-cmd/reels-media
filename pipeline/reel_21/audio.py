import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def wind(ln): n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[200/(SR/2),1200/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*(.5+.5*np.sin(tt*1.3))*np.sin(np.pi*tt/ln)
print(score(M, 2121, 'tender', 1.0, 0, ST[5])); print(score(M, 2133, 'epic', 1.0, ST[5], T-ST[5]))
for a in (ST[1]+.3,ST[1]+1.4,ST[1]+2.4): M.add(ding(1000),a,.15)
M.add(wind(6),ST[3],.25); M.add(whoosh(1.2),ST[5],.3); M.add(boom(60),ST[6]+2,.4); M.add(riser(2),ST[7],.2); M.add(wind(5),ST[7]+2,.35); M.add(boom(100),ST[8]+.3,.35)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
