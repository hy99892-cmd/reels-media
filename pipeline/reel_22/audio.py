import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
print(score(M, 2222, 'epic', 1.0))
M.add(boom(60),.25,.4); M.add(whoosh(.6),ST[1]-.1,.25)
for b in [0.02,.72,1.45,2.45]: M.add(whoosh(.5),ST[3]+b,.25); M.add(boom(90),ST[3]+b+.05,.18)
for x in [ST[4]+i*.3 for i in range(12)]: M.add(tick(),x,.1)
M.add(boom(40),ST[5]+1.6,.45); M.add(shatter(),ST[5]+1.6,.15)
M.add(riser(2.0),ST[6]+.1,.15); M.add(ding(),ST[6]+3.3,.15)
M.add(punch(),ST[7]+1.05,.5); M.add(boom(50),ST[7]+1.05,.5); M.add(shatter(),ST[7]+1.1,.2); M.add(whoosh(.8),ST[7]+1.5,.35)
M.add(riser(2.5),ST[8]+.2,.15); M.add(boom(70),ST[9]+1.15,.5)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
