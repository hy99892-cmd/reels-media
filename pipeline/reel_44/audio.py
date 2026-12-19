import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
EV=json.load(open('events.json'))   # python3 r44.py events
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word,nth=0):
    s=L[i].lower(); p=-1
    for _ in range(nth+1): p=s.find(word.lower(),p+1)
    return ST[i]+.1+VO[i]*.92*max(0,p)/len(s)
rs=np.random.RandomState(44)
def plink(g=1.0, fr=900):  # water drop: rising sine bloop + bright click
    n=int(.5*SR); tt=np.arange(n)/SR
    f=fr*(1+1.2*np.minimum(1,tt/.035)); ph=2*np.pi*np.cumsum(f)/SR
    b=np.sin(ph)*np.exp(-tt*22)*np.minimum(1,tt/.002)
    nz=ss.lfilter(*ss.butter(2,[2000/(SR/2),9000/(SR/2)],'band'),rs.randn(n))*np.exp(-tt*120)*.4
    return (b+nz)*g
def chime(fr):  # notification ping
    n=int(1.4*SR); tt=np.arange(n)/SR
    return (np.sin(2*np.pi*fr*tt)+.35*np.sin(2*np.pi*fr*2.01*tt)*np.exp(-tt*6))*np.exp(-tt*3.2)*np.minimum(1,tt/.003)
def ping(t0,g=1.0):
    M.add(plink(1,850),t0,.5*g); M.add(chime(1760),t0,.12*g); M.add(chime(2637),t0+.09,.07*g)
def splashS(g=1.0):
    n=int(.6*SR); tt=np.arange(n)/SR; nz=ss.lfilter(*ss.butter(2,[400/(SR/2),6000/(SR/2)],'band'),rs.randn(n))
    return nz*np.exp(-tt*9)*np.minimum(1,tt/.01)*g
def thud(g=1.0,fr=55):
    n=int(1.2*SR); tt=np.arange(n)/SR
    return np.sin(2*np.pi*fr*tt*(1+.6*np.exp(-tt*18)))*np.exp(-tt*5)*g
RS=EV['RS']; SUM=EV['SUMMIT']; FLIP=EV['FLIP']; END=EV['END']
print(score(M, 4441, 'tender', .8, 0, RS))
print(score(M, 4447, 'epic', .85, RS-.4, T-RS+.4))
# hook
M.add(whoosh(.3),.2,.06); ping(EV['TI'],1.6); M.add(boom(55),EV['TI'],.35)
for t0 in EV['hookDrops'][1:]: ping(t0,.6)
M.add(plink(.6,1100),EV['wdrop'],.3)
# pings + collapses
for i,p in enumerate(EV['pings']): ping(p, 1.2 if i==0 else .8)
M.add(heart(),EV['pings'][0]+.5,.3); M.add(riser(EV['C'][0]-EV['pings'][0]-.3),EV['pings'][0]+.3,.06)
for c in EV['C'][:3]: M.add(shatter(),c,.12); M.add(thud(.8,50),c,.35)
for s in EV['splashes']: M.add(splashS(),s,.25)
M.add(boom(50),EV['C'][0]+1.0,.3)
# fact
M.add(boom(60),w(8,'twenty'),.3); M.add(punch(),w(8,'twenty'),.2)
for k in range(12): M.add(tick(),ST[9]+.25+k*.15,.1)
M.add(boom(60),w(9,'ping'),.22)
# flip: decisive thud, then stillness
M.add(whoosh(.25),FLIP-.25,.12); M.add(thud(1.4,45),FLIP,.6); M.add(punch(),FLIP,.3)
# rise
M.add(riser(RS-.2-w(11,'and')+1.0),w(11,'and')-1.0,.1)
for k in range(14): M.add(chime(1046*2**((k*2%12)/12)),RS+(SUM-RS)*((k+1)/14)**(1/1.25),.02)
M.add(boom(42),SUM,.6); M.add(thud(1.5,38),SUM,.5)
M.add(boom(55),w(12,'interrupted'),.3); M.add(punch(),w(12,'interrupted'),.25)
# ask
M.add(whoosh(.4),ST[13]-.3,.1); ping(ST[13]+.1,.6); M.add(ding(1320),w(13,'comment'),.05); M.add(chime(1568),END+.1,.04)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
