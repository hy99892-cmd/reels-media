import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word): s=L[i]; return ST[i]+VO[i]*max(0,s.lower().find(word.lower()))/len(s)
def creak(): n=int(.7*SR); tt=np.arange(n)/SR; f=90+30*np.sin(tt*40); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*3)*np.sin(np.pi*tt/.7)*.35
def snap(): n=int(.25*SR); tt=np.arange(n)/SR; return np.random.randn(n)*np.exp(-tt*35)*.8
SNAP=w(8,'Pull')+.15
print(score(M, 3031, 'dark', .8, 0, ST[4]))
print(score(M, 3041, 'tender', .75, ST[4], ST[7]-ST[4]))
print(score(M, 3051, 'epic', .95, ST[7], T-ST[7]))
M.add(boom(60),w(0,'Five')+.1,.25); M.add(boom(80),w(0,'thin'),.2)
for j in range(4): M.add(creak(),ST[1]+1.1+j*.9,.25)
M.add(boom(45),w(2,'stopped'),.25)
M.add(riser(1.2),w(3,'rip')-.6,.08); M.add(boom(55),w(3,'never'),.25)
M.add(ding(1500),w(4,'nineteen'),.15)
for x in ['nothing','do ','work']: M.add(punch(),w(5,x)+.3,.18)
M.add(boom(50),w(5,'learned'),.25)
M.add(heart(),ST[6]+.5,.3); M.add(heart(),ST[6]+1.5,.3)
M.add(riser(2.0),ST[7]-.3,.1); M.add(whoosh(.6),ST[7]+.6,.15)
M.add(snap(),SNAP,.6); M.add(shatter(),SNAP,.25); M.add(boom(40),SNAP,.4); M.add(whoosh(1.0),SNAP+.25,.25)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
