import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
print(score(M, 5101, 'epic', 1.0))
for a in (ST[1]+.1,ST[1]+.93,ST[1]+1.83): M.add(boom(60),a,.35); M.add(punch(),a,.25)
M.add(shatter(),ST[2]+.55,.3); M.add(whoosh(.4),ST[3]-.1,.25)
M.add(whoosh(.6),ST[5]+.75,.35); M.add(boom(45),ST[5]+.6+1.3*.88,.7); M.add(shatter(),ST[5]+.6+1.3*.88,.2)
M.add(riser(1.2),ST[5]+2.0,.25); M.add(boom(110),ST[5]+3.2,.5); M.add(ding(1200),ST[5]+3.2,.2)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
