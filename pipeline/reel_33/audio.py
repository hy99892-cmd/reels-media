import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word): s=L[i].lower(); return ST[i]+.1+VO[i]*.92*max(0,s.find(word.lower()))/len(s)
def laugh(): n=int(1.1*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(260+40*np.sin(tt*30))*tt)*(np.sin(2*np.pi*6*tt)>0)*np.exp(-tt*2.5)*.25
def pop(fr=900): n=int(.12*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(fr+2000*tt)*tt)*np.exp(-tt*35)*.4
def swish(): return whoosh(.25)
ONLINE=w(3,'online'); ROOM=w(5,'dark')-.2; TOFF=w(6,'took')+.15; NOF=w(6,'there'); DROP=ST[7]+.35
E1=w(8,'two')+.05; E2=E1+.45; SM=w(8,'real')-.1
print(score(M, 3331, 'dark', .8, 0, ST[5]))
print(score(M, 3341, 'dark', .75, ST[5], ST[8]-ST[5]))
print(score(M, 3351, 'tender', .95, ST[8], T-ST[8]))
for x in np.arange(.3,ST[1]-.2,.38): M.add(swish(),x,.06)
M.add(laugh(),ST[1]+.8,.12); M.add(laugh(),ST[1]+2.4,.1)
M.add(whoosh(.5),ST[1],.15); M.add(whoosh(.5),ST[2],.15); M.add(whoosh(.5),ST[3],.15); M.add(whoosh(.5),ONLINE,.15)
for j in range(10): M.add(pop(800+j*90),ONLINE+.2+j*.14,.08)
x=ST[4]; iv=.32
while x<ST[5]-.3: M.add(swish(),x,.07); M.add(tick(),x,.05); x+=iv; iv=max(.09,iv*.9)
M.add(riser(1.5),ROOM-1.5,.1); M.add(boom(50),ROOM,.25)
M.add(whoosh(.6),TOFF,.15); M.add(boom(40),NOF,.3); M.add(heart(),NOF+.6,.3); M.add(heart(),NOF+1.4,.3)
for j in range(6): M.add(shatter(),DROP+.45+j*.12,.12)
M.add(ding(1500),E1,.12); M.add(ding(1700),E2,.12); M.add(ding(2000),SM+.6,.15); M.add(riser(1.2),SM-.6,.06)
M.add(whoosh(.8),ST[9],.15); M.add(boom(55),ST[10]+.4,.2); M.add(ding(1400),ST[10]+.4,.1)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
