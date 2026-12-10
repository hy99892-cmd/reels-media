import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=["Four people. Four bars. One test.", "Each bar carried what broke them. Failure. Debt. What will they say. Loneliness.", "The rule was simple. Lift it one hundred times.", "At rep twenty, the first one dropped it.", "At fifty, the second one walked away.", "At eighty, the third one sat down and cried. It's not fair.", "The last one was shaking. His bar was the heaviest of all.", "Ninety nine.", "One hundred.", "His pain never got lighter. He got stronger.", "You can't put your pain down. So lift it, until it becomes your strength."]
def w(i,word): s=L[i]; return ST[i]+VO[i]*max(0,s.lower().find(word.lower()))/len(s)
print(score(M, 2626, 'epic', 1.0))
M.add(boom(60),.5,.4)
for x in ['Failure','Debt','What will','Loneliness']: M.add(punch(),w(1,x),.22); M.add(whoosh(.3),w(1,x)-.1,.12)
T100=ST[8]+.35
for d in [w(3,'dropped'),w(4,'walked'),w(5,'sat down')]: M.add(boom(45),d+.32,.5); M.add(punch(),d+.32,.3)
for b in range(6): M.add(heart(),ST[6]+1.2+b*.9,.35)
M.add(riser(T100-ST[7]+.3),ST[7]-.3,.16)
M.add(boom(70),T100,.6); M.add(shatter(),T100+.02,.12); M.add(ding(990),T100+.1,.14)
M.add(whoosh(.5),w(10,'So lift')-.2,.2); M.add(boom(60),w(10,'So lift')+.1,.4)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
