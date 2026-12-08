import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
print(score(M, 2323, 'tender', 1.0, 0, ST[3]))
print(score(M, 2331, 'epic', 1.0, ST[3], T-ST[3]))
M.add(ding(1300),1.0,.15); M.add(ding(1100),1.05,.15)
M.add(rain(ST[6]-ST[2]),ST[2],.18)
for x in np.arange(ST[3],ST[6]-.4,1/2.2): M.add(boom(45),x,.22)
M.add(riser(2),ST[4]+.2,.12); M.add(whoosh(.8),ST[6]-.1,.3); M.add(ding(1500),ST[6]+.9,.2); M.add(boom(60),ST[6]+.9,.3)
M.add(whoosh(1.2),ST[7]+.3,.35); M.add(boom(50),ST[7]+2.0,.5); M.add(punch(),ST[7]+2.0,.3)
M.add(riser(2.2),ST[8]+.4,.15); M.add(boom(80),ST[9]+2.0,.45)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
