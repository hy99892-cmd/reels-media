import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
print(score(M, 2020, 'epic', 1.0))
M.add(whoosh(.6),ST[1]+.9,.3); M.add(boom(60),ST[1]+.4+2.6*.88,.45)
for x in [ST[3]+i*.45 for i in range(9)]: M.add(tick(),x,.12)
M.add(boom(40),ST[4]+.2,.35); M.add(riser(3.5),ST[4]+.5,.15); M.add(boom(80),ST[5]+.1,.4)
M.add(boom(70),ST[6]+.05,.35); M.add(boom(90),ST[6]+1.6,.35)
M.add(riser(2.2),ST[7]+.2,.25); M.add(whoosh(.8),ST[7]+2.5,.4); M.add(boom(45),ST[7]+2.4+2.0*.88,.8); M.add(boom(110),ST[7]+4.4,.4)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
