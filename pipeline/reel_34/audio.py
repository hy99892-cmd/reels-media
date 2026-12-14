import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word): s=L[i].lower(); return ST[i]+.1+VO[i]*.92*max(0,s.find(word.lower()))/len(s)
def clink(fr=2600): n=int(.18*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.5*np.sin(2*np.pi*fr*2.71*tt))*np.exp(-tt*28)*.3
def thud(): n=int(.2*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(90+60*np.exp(-tt*30))*tt)*np.exp(-tt*18)*.5+np.random.RandomState(3).randn(n)*np.exp(-tt*40)*.15
def laugh(): n=int(1.1*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(260+40*np.sin(tt*30))*tt)*(np.sin(2*np.pi*6*tt)>0)*np.exp(-tt*2.5)*.25
def hit(t0,v=.1,fr=2600): M.add(thud(),t0,v); M.add(clink(fr),t0,v*.6)
ONLY=w(0,'only'); GOLDHIT=w(1,'gold'); T_PER=.7; T_IMP1=GOLDHIT-T_PER
LAUGHT=w(2,'laughed')-.1; WALK=w(2,'then')-.1
P_START=ST[3]+.55; FIREOUT=w(4,'fire'); COLL=w(4,'out')+.35; REVEAL=w(4,'never')-.1
REFUSE=w(5,'refused'); NOFOLLOW=w(5,"i don't")-.15; NOWHERE=w(6,'nowhere')-.1; DH=(ST[7]-.25-ST[6])/7
STRIKE=w(9,'strike')+.05; BREAK=w(9,'rock'); RIVER=w(9,'river')-.2
N=int(np.floor(STRIKE-.8-(ST[7]+.2))); D_T0=STRIKE-.8-N
HSTART=w(10,'starts'); HLIGHT=w(10,'lights'); HSTOP=w(11,'stops'); HFIN=w(11,'finishes'); TODAY=w(12,'today'); TOMOR=w(12,'tomorrow')
print(score(M, 3407, 'epic'))
# hook
M.add(boom(60),.2,.22); M.add(whoosh(.4),.05,.12); M.add(boom(48),ONLY-.1,.25); M.add(ding(1500),ONLY,.08)
for n in range(4): M.add(tick(),.35+n*.3,.05)
# talent
M.add(whoosh(.35),ST[1],.12); hit(T_IMP1,.1); hit(GOLDHIT,.12,3000); M.add(ding(1800),GOLDHIT+.02,.14); M.add(ding(2400),GOLDHIT+.15,.1); M.add(shatter(),GOLDHIT,.06)
M.add(laugh(),LAUGHT,.12); M.add(whoosh(.5),WALK,.06)
# passion: superhuman digging, accelerating then slowing (same period as anim)
M.add(whoosh(.35),ST[3],.12); M.add(riser(.6),ST[3],.06)
t=P_START; per=lambda x:.19 if x<ST[4]+.6 else .19+(.62-.19)*min(1,max(0,(x-ST[4]-.6)/(FIREOUT-ST[4]-.6)))
t+=.8*per(t)
while t<FIREOUT+.2: hit(t,.06,2200+np.random.RandomState(int(t*100)).randint(0,900)); t+=per(t)
M.add(boom(40),COLL+.1,.2); M.add(whoosh(1.0),FIREOUT,.05)
M.add(riser(1.0),REVEAL-.6,.05); M.add(ding(1200),REVEAL+.3,.1)
# pride
M.add(whoosh(.35),ST[5],.12); M.add(punch(),REFUSE+.1,.06)
for j in range(7): imp=ST[6]+j*DH+.2-.15+.8*.3-.1; hit(imp,.07,2000)
for j in range(7): M.add(tick(),NOWHERE+j*.08,.06)
# discipline: same small swing every second
M.add(whoosh(.35),ST[7],.1)
t=D_T0+.8
while t<=STRIKE+.01: hit(t,.07 if t<STRIKE-.1 else .12,2600); t+=1.0
M.add(rain(ST[9]+2-ST[8]),ST[8],.05); M.add(laugh(),ST[8]+.3,.08); M.add(laugh(),ST[8]+1.0,.07)
M.add(riser(1.2),BREAK-1.2,.1); M.add(boom(35),BREAK,.35); M.add(shatter(),BREAK,.1); M.add(whoosh(1.5),RIVER,.16); M.add(riser(2.0),RIVER,.08)
# lineup
M.add(whoosh(.35),ST[10],.1)
for x,fr in ((HSTART,1400),(HLIGHT,1500),(HSTOP,1100)): M.add(boom(55),x,.15); M.add(ding(fr),x,.07)
M.add(boom(40),HFIN,.3); M.add(ding(2000),HFIN,.12)
M.add(whoosh(.35),ST[12],.08); hit(ST[12]+.2+.8,.07); hit(ST[12]+2.0,.07); hit(ST[12]+3.0,.07); M.add(ding(1600),TOMOR,.08)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
