import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
print(score(M, 2525, 'tender', 1.0))
M.add(boom(60),.35,.3)
for j,b in enumerate([.15,.9,1.6,2.5]): M.add(punch(),ST[1]+b,.25); M.add(whoosh(.3),ST[1]+b-.1,.15)
M.add(riser(1.6),ST[2]+2.4,.1)
M.add(rain(ST[6]+1.2-ST[3]),ST[3],.12); M.add(boom(40),ST[3]+.5,.55); M.add(shatter(),ST[3]+.52,.12)
for x in [ST[4]+.25,ST[4]+1.75,ST[4]+2.9,ST[5]+.5]: M.add(whoosh(.7),x,.35)
M.add(boom(45),ST[4]+1.7,.4); M.add(boom(45),ST[5]+1.6,.45)
M.add(heart(),ST[7]+.2,.4); M.add(heart(),ST[7]+1.2,.35); M.add(ding(990),ST[7]+.6,.12)
M.add(riser(2.2),ST[9]-.5,.12); M.add(boom(70),ST[9]+2.1,.45)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
