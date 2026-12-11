import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=json.load(open('lines.json')); L=[x[0] for x in L]
def w(i,word): s=L[i]; return ST[i]+VO[i]*max(0,s.lower().find(word.lower()))/len(s)
HIT1=w(2,'first')+.1; HIT2=w(2,'hard')+.05; CYC=[ST[4]+.2+j*1.35 for j in range(3)]; STRIKE=w(7,'strike')+.05; STEP=w(7,'step')
print(score(M, 2828, 'dark', .9, 0, ST[6]))
print(score(M, 2838, 'epic', 1.0, ST[6], ST[8]-ST[6]))
print(score(M, 2848, 'tender', .9, ST[8], T-ST[8]))
M.add(boom(60),ST[0]+.45,.35); M.add(boom(70),ST[0]+1.35,.35)
M.add(whoosh(.8),ST[1]+.1,.25); M.add(riser(3.0),ST[1]+.3,.08)
for h in [HIT1,HIT2]: M.add(punch(),h,.5); M.add(boom(55),h,.35)
M.add(knock(),HIT2+.55,.3)
for c in CYC: M.add(punch(),c+.15,.45); M.add(knock(),c+.55,.25); M.add(whoosh(.3),c+.95,.1)
M.add(heart(),ST[6]-.3,.3); M.add(riser(2.0),ST[6]-.2,.15); M.add(boom(45),ST[6]+.6,.5); M.add(boom(40),ST[6]+1.4,.5)
M.add(heart(),w(7,'breath'),.3); M.add(whoosh(1.0),STEP,.3); M.add(punch(),STRIKE,.6); M.add(boom(35),STRIKE,.6); M.add(shatter(),STRIKE+.05,.4)
M.add(ding(990),w(8,'last'),.15); M.add(boom(60),w(9,'gets'),.3)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
