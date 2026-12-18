import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
EV=json.load(open('events.json'))   # dumped from anim.html (python3 r42.py events)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word,nth=0):
    s=L[i].lower(); p=-1
    for _ in range(nth+1): p=s.find(word.lower(),p+1)
    return ST[i]+.1+VO[i]*.92*max(0,p)/len(s)
rs=np.random.RandomState(42)
def clack(size=1.0):   # domino hit: bright click + woody body, lower for bigger dominoes
    n=int(.25*SR); tt=np.arange(n)/SR; fr=2600/size**.45
    b,a=ss.butter(2,[min(fr*.5,8000)/(SR/2),min(fr*1.6,16000)/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*90)
    body=np.sin(2*np.pi*fr*.32*tt)*np.exp(-tt*35)*.6
    return (nz*1.2+body)*np.minimum(1,tt/.0008)
def thud(g=1.0,fr=55):
    n=int(1.4*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return (np.sin(2*np.pi*fr*tt*(1+.6*np.exp(-tt*18)))*np.exp(-tt*4)*1.2+nz*np.exp(-tt*10)*.5)*g
def chime(fr):
    n=int(1.6*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.6)*np.minimum(1,tt/.004)
def blip(fr,ln=.12):
    n=int(ln*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*fr*tt*(1-.3*tt/ln))*np.exp(-tt*30)
CRASH=EV['crash']; G0=EV['G0']; GEND=EV['GEND']; DOMS=EV['DOMS']; END=EV['END']
print(score(M, 4211, 'tender', .85, 0, CRASH))
print(score(M, 4219, 'epic', .8, CRASH-.3, T-CRASH+.3))
# hook: domino clacks growing, slam
for i,t0 in enumerate(EV['hook']):
    if t0>0: M.add(clack(1.5**i/3),t0,.5+.05*i)
M.add(boom(50),.32,.45); M.add(thud(1.0,48),.32,.5); M.add(thud(.8,40),2.35,.45); M.add(whoosh(.4),2.5,.1)
# stage: +1% pops (bright), -1% pops (dull)
for t0 in EV['popsA']: M.add(chime(1568),t0,.035)
for t0 in EV['popsB']: M.add(blip(220,.16),t0,.12)
M.add(boom(55),w(1,'thirty'),.3); M.add(punch(),w(1,'thirty'),.25)
M.add(whoosh(.4),ST[2]-.35,.08); M.add(boom(70),w(2,'almost'),.15)
M.add(heart(),ST[3]+.2,.35); M.add(heart(),ST[4]+.2,.35); M.add(heart(),ST[5]+.2,.38)
M.add(boom(60),w(3,'difference'),.12); M.add(boom(60),w(4,'nobody'),.15); M.add(boom(60),w(5,'laugh'),.15)
for k in range(14): M.add(tick(),ST[6]+.1+(w(6,'sixty')+.45-ST[6]-.1)*(k/14)**(1/1.6),.12)
# domino world: flick, accelerating clacks, giant crash
M.add(whoosh(.35),DOMS-.1,.12); M.add(riser(CRASH-DOMS),DOMS,.1)
for i,t0 in enumerate(EV['dom'][:-1]): M.add(clack(1.5**i/4),t0,.45); M.add(thud(.15+.05*i,90-4*i),t0,.04*i) if i>6 else None
M.add(boom(40),CRASH,.8); M.add(thud(1.6,36),CRASH,.8); M.add(shatter(),CRASH,.15)
# giant: curve explodes
M.add(riser(GEND-G0),G0,.1); M.add(boom(45),GEND,.45); M.add(punch(),GEND,.3)
for j in range(6): M.add(chime(1046*2**((j*2%12)/12)),GEND+.1+j*.2,.03)
M.add(boom(55),w(8,'compound'),.3); M.add(punch(),w(8,'compound'),.25)
# ask
M.add(whoosh(.5),ST[9]-.4,.1); M.add(chime(1318),w(9,'plus'),.06); M.add(blip(200,.2),w(9,'minus'),.2)
M.add(ding(1320),w(10,'comment'),.05); M.add(chime(1568),END+.1,.05)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
