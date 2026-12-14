import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word,nth=0):
    s=L[i].lower(); p=-1
    for _ in range(nth+1): p=s.find(word.lower(),p+1)
    return ST[i]+.1+VO[i]*.92*max(0,p)/len(s)
def twinkle(fr=2400): n=int(.35*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.5*np.sin(2*np.pi*fr*1.5*tt))*np.exp(-tt*12)*.3
def flick(): n=int(.08*SR); tt=np.arange(n)/SR; return np.random.RandomState(3).randn(n)*np.exp(-tt*60)*.25
# flick schedule (same as anim.html)
FL=[]; x=ST[2]+.7
while x<ST[5]+.2:
    FL.append(x); x+= .62 if x<ST[3] else (max(.13,.5-(x-ST[3])*.14) if x<ST[4]-.2 else .48)
STEP1=w(5,'step')-.25; TC=w(10,'caught')+.35; HSTEP=w(10,'built')+.15+.45; RUN0=ST[11]+.45; RUN1=ST[12]+.85
N212=w(3,'twelve')+.15
print(score(M, 8821, 'tender', .9, 0, ST[7]))
print(score(M, 8829, 'tender', 1.0, ST[7], T-ST[7]))
# hook: stars spilling
for j in range(14): M.add(twinkle(1800+j*90),.2+j*.25,.05)
M.add(boom(60),w(0,'two'),.18)
M.add(whoosh(.6),ST[1]-.2,.15)
for j in range(8): M.add(twinkle(1500+j*130),ST[1]+.5+j*.55,.04)
M.add(ding(1800),w(1,'hands')+.2,.1)
for f in FL:
    M.add(flick(),f,.06); M.add(twinkle(2000+(hash(round(f,2))%8)*120),f+.05,.035)
M.add(boom(50),N212,.15)
M.add(whoosh(.8),ST[4]+.2,.12)
M.add(riser(1.0),STEP1-1.0,.06); M.add(ding(1200),STEP1,.12)
M.add(whoosh(.5),ST[5],.1)
x=ST[6]+.2; iv=.4
while x<ST[7]-.3: M.add(tick(),x,.05); M.add(twinkle(1600+int(x*37)%900),x,.03); x+=iv; iv=max(.08,iv*.88)
M.add(whoosh(.5),ST[7],.12); M.add(heart(),w(7,'looked'),.25)
M.add(riser(2.0),ST[8]-.3,.08); M.add(boom(45),w(8,'built')-.1,.2)
M.add(whoosh(.5),ST[9],.12); M.add(ding(1500),w(9,'yours'),.1)
M.add(ding(2100),TC,.12); M.add(boom(70),HSTEP,.2); M.add(ding(900),HSTEP,.08)
M.add(riser(1.2),RUN0-1.0,.08); M.add(punch(),RUN0,.15); M.add(whoosh(1.2),RUN0,.15)
for j in range(16): M.add(boom(120+j*6),RUN0+.25+j*.2,.05)
M.add(boom(40),RUN1,.28); M.add(ding(1700),RUN1+.3,.1)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
