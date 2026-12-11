import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word): s=L[i]; return ST[i]+VO[i]*max(0,s.lower().find(word.lower()))/len(s)
def blip(f=880): n=int(.09*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*f*tt))*np.exp(-tt*25)*.25
def powerdown(): n=int(1.0*SR); tt=np.arange(n)/SR; f=200*np.exp(-tt*3)+30; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*2.5)*.5
def lvup(): return np.concatenate([blip(660),blip(880),blip(1320)])
POWER=w(4,'out')+.1; PRESS=w(5,'start')+.3
print(score(M, 2929, 'tender', .8, 0, ST[4]))
print(score(M, 2939, 'dark', .7, ST[5], ST[6]-ST[5]))
print(score(M, 2949, 'epic', .95, ST[6], T-ST[6]))
for j in range(10): M.add(blip(500+j*60),ST[0]+.2+j*.3,.12)
M.add(ding(1320),w(1,'level')+.15,.2); M.add(boom(70),w(1,'thousand'),.25)
M.add(boom(50),ST[2]+.4,.3)
M.add(powerdown(),POWER-.1,.5); M.add(boom(40),POWER,.3)
M.add(riser(1.5),ST[5]+.1,.1); M.add(lvup(),ST[5]+.5,.25); M.add(boom(60),PRESS,.3); M.add(ding(1500),PRESS,.2)
M.add(lvup(),w(6,'Plus'),.3); M.add(lvup(),w(7,'Plus'),.3); M.add(whoosh(.8),ST[7]+.1,.2)
for L2 in range(2,13): M.add(lvup(),ST[8]+.3+(L2-1)/11.99*3.2,.12)
M.add(boom(60),w(9,'Play'),.3)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
