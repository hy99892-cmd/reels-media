import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=["They threw him into a pit. Then they threw stones.", "Every stone had a word on it. Loser. Weak. Never.", "He could have thrown them back. He didn't.", "He picked up the first stone, and stood on it.", "Every insult became a step. The harder they threw, the faster he climbed.", "Then they ran out of stones.", "At the top, the last man slipped. Now he was the one falling.", "He didn't push him. He reached down, and pulled him up.", "They threw stones. He built stairs.", "Let every word they throw at you become a step."]
def w(i,word): s=L[i]; return ST[i]+VO[i]*max(0,s.lower().find(word.lower()))/len(s)
print(score(M, 2727, 'dark', .9, 0, ST[3]))
print(score(M, 2737, 'epic', .95, ST[3], ST[7]-ST[3]))
print(score(M, 2747, 'tender', .95, ST[7], T-ST[7]))
M.add(whoosh(.6),ST[0]+.3,.25); M.add(boom(50),ST[0]+1.1,.45)
for dt in [1.9,2.2,2.5,2.8,3.1,3.3]: M.add(knock(),ST[0]+dt,.2)
for x in ['Loser','Weak','Never']: M.add(boom(70),w(1,x)+.25,.35); M.add(knock(),w(1,x)+.25,.3)
M.add(knock(),ST[3]+2.7,.35); M.add(punch(),ST[3]+3.15,.2)
TS=[ST[4]+.35+(j-1)*(VO[4]+.2)/8.4 for j in range(1,9)]
for x in TS: M.add(knock(),x,.32); M.add(whoosh(.3),x-.3,.12); M.add(ding(880+80*TS.index(x)),x+.02,.06)
M.add(whoosh(.5),ST[6]+.2,.2); M.add(boom(60),ST[6]+1.15,.3); M.add(alarm() if False else whoosh(.4),w(6,'slipped')-.2,.25)
M.add(punch(),ST[7]+.55,.35); M.add(heart(),ST[7]+1.2,.3)
M.add(boom(70),ST[8],.4); M.add(ding(990),w(8,'stairs'),.15)
M.add(riser(2.0),ST[9]-.3,.1); M.add(boom(60),w(9,'become'),.35)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
