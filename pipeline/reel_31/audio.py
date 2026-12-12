import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word): s=L[i]; return ST[i]+VO[i]*max(0,s.lower().find(word.lower()))/len(s)
def clap(): n=int(.08*SR); return np.random.randn(n)*np.exp(-np.arange(n)/SR*60)*.5
def drip(): n=int(.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(900+1400*tt)*tt)*np.exp(-tt*22)*.4
def creak(): n=int(.5*SR); tt=np.arange(n)/SR; f=120+40*np.sin(tt*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*4)*.25
def windn(ln): n=int(ln*SR); b,a=ss.butter(2,[250/(SR/2),1400/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n)); tt=np.arange(n)/SR; return x*(.5+.4*np.sin(tt*1.3))*np.minimum(1,tt/.5)*.5
GRAB=w(2,'grabbed')+.1; PUSH=w(4,'pushed'); LET=w(5,'let')+.2; THROW=w(7,'threw')+.2
print(score(M, 3161, 'dark', .8, 0, ST[4]))
print(score(M, 3171, 'epic', .9, ST[4], ST[6]-ST[4]))
print(score(M, 3181, 'tender', .95, ST[6], T-ST[6]))
for x in [1.2,2.9,4.4]: M.add(drip(),ST[0]+x,.2)
M.add(whoosh(.9),ST[1]+.1,.2); M.add(boom(60),ST[1]+.9,.3)
M.add(punch(),GRAB,.15)
for j in range(14): M.add(clap(),w(2,'clapped')+j*.13,.15)
for x in np.arange(ST[3]+.2,ST[3]+2.4,.35): M.add(creak(),x,.15)
M.add(boom(45),w(3,'hands'),.2)
M.add(riser(1.2),PUSH-1.2,.1); M.add(boom(55),PUSH,.35); M.add(punch(),PUSH,.25)
M.add(heart(),ST[5]+.6,.3); M.add(heart(),ST[5]+1.5,.3); M.add(whoosh(.7),LET,.25); M.add(boom(40),LET+.7,.25)
M.add(riser(1.8),LET+.3,.12); M.add(windn(T-ST[6]),ST[6],.25); M.add(ding(1400),ST[6],.15)
M.add(whoosh(1.0),THROW,.25); M.add(ding(1600),ST[8]+1.6,.15); M.add(boom(50),w(8,'Remember'),.25)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
