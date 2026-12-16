import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word,nth=0):
    s=L[i].lower(); p=-1
    for _ in range(nth+1): p=s.find(word.lower(),p+1)
    return ST[i]+.1+VO[i]*.92*max(0,p)/len(s)
rs=np.random.RandomState(38)
def lerp(a,b,u): return a+(b-a)*u
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def stampS():
    n=int(.35*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,900/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*40)*1.2+np.sin(2*np.pi*95*tt)*np.exp(-tt*22)*.9
def rustle(length=.6):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[2500/(SR/2),9000/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n))
    am=np.abs(np.sin(tt*np.pi*14+rs.rand()*3))**3
    return nz*am*env(.05,.2,length)
def scratch(length):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[3000/(SR/2),8000/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*(.4+.6*np.abs(np.sin(tt*2*np.pi*3.3)))*env(.1,.2,length)
def creak(length=1.0):
    n=int(length*SR); tt=np.arange(n)/SR; fr=180+80*np.sin(tt*3)+40*tt
    return ss.sawtooth(2*np.pi*np.cumsum(fr)/SR)*.25*(.5+.5*np.abs(np.sin(tt*40)))*env(.1,.3,length)
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def rumble(length):
    n=int(length*SR); b,a=ss.butter(2,140/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*env(.05,1.0,length)*3
# ---- key times (mirror anim.html) ----
SLAM0=.3
NOT={1:w(4,'said no')+.14,2:w(5,'said no')+.12,3:w(5,'third'),5:w(5,'fifth'),9:w(5,'ninth')}
NOT[4]=(NOT[3]+NOT[5])/2
for j in (6,7,8): NOT[j]=lerp(NOT[5],NOT[9],(j-5)/4)
NOT[10]=w(6,'publishers'); NOT[11]=w(6,'doors'); NOT[12]=w(6,'said no')+.12
KD={};KN={}
for j in range(1,13):
    KD[j]=.9 if j==1 else min(.55,(NOT[j]-NOT[j-1])*.45); KN[j]=NOT[j]-KD[j]
DROP=ST[7]+.2; TH13=w(8,'thirteenth'); RISE=TH13+.35; WALK13=RISE+1.0; ARR13=ST[9]-.75; KNOCK13=ARR13+.05
OPEN13=ST[9]+.05; DAUT=w(9,'daughter'); MORET=w(10,'more'); FLOOD=MORET+.1
Y97=w(11,'nineteen'); PRINT=w(11,'printed'); C500=w(11,'five hundred'); SOLD=w(12,'sold'); MILL=w(12,'million')
ONE=w(13,'one'); TIMES=w(14,'times'); KNK0=ST[14]+.15
KNOCKS=[KNK0+(TIMES-.1-KNK0)*(i/12)**.85 for i in range(13)]
print(score(M, 7741, 'tender', .9, 0, ST[10]))
print(score(M, 7749, 'epic', 1.0, ST[10]-.3, T-ST[10]+.3))
# hook
M.add(rain(ST[1]),0,.35); M.add(slam(),SLAM0,.55); M.add(boom(60),SLAM0,.3); M.add(stampS(),SLAM0+.05,.4)
for q in range(11): M.add(stampS(),.75+q*.1,.12)
M.add(whoosh(.5),ST[1]-.3,.1)
# street
M.add(rain(ST[2]-ST[1]+.3),ST[1],.5)
for q in range(int((ST[2]-ST[1])/.55)): M.add(tick(),ST[1]+.2+q*.55,.03)
# cafe
M.add(rain(ST[4]-ST[2]),ST[2],.18); M.add(scratch(ST[3]-ST[2]-.3),ST[2]+.2,.05); M.add(scratch(ST[4]-ST[3]),ST[3],.08)
for q in range(14): M.add(rustle(.25),ST[3]+.1+q*.17,.05)
M.add(riser(ST[4]-ST[3]),ST[3],.05); M.add(whoosh(.5),ST[4]-.2,.1)
# corridor knocks + slams
M.add(rain(ST[8]-ST[4]+1.5),ST[4],.35)
for j in range(1,13):
    nk=3 if j==1 else 2
    for q in range(nk): M.add(knock(),KN[j]+KD[j]*.8*(q+.5)/nk,.35 if j==1 else .25)
    M.add(slam(),NOT[j],.45 if j in (1,12) else .32); M.add(stampS(),NOT[j]+.04,.3)
    if j>=2: M.add(whoosh(.25),NOT[j]-.05,.05)
M.add(creak(.5),KN[1]+.35,.06)
M.add(rumble(2.5),NOT[9],.25); M.add(rumble(3.5),NOT[12],.35); M.add(boom(45),NOT[12]+.05,.25)
# sitting, pages
M.add(rustle(1.4),DROP,.14); M.add(rustle(.8),DROP+.3,.1); M.add(heart(),ST[7]+.9,.2); M.add(heart(),ST[7]+1.7,.2)
M.add(ding(990),TH13,.05); M.add(riser(1.0),TH13-1.0,.05); M.add(rustle(1.0),RISE+.2,.1); M.add(whoosh(.6),RISE+.1,.06)
for q in range(int((ARR13-WALK13)/.36)): M.add(tick(),WALK13+.1+q*.36,.025)
M.add(knock(),KNOCK13+.12,.35); M.add(knock(),KNOCK13+.37,.35)
# door 13 opens
M.add(creak(1.0),OPEN13,.08); M.add(chime(660),OPEN13+.2,.04); M.add(rustle(.4),DAUT,.08)
M.add(riser(1.4),FLOOD-1.4,.07); M.add(boom(50),FLOOD,.32); M.add(chime(1046),FLOOD,.07); M.add(chime(1318),FLOOD+.15,.05)
for q in range(8): M.add(chime(784*2**(q*2/12)),FLOOD+.3+q*.12,.02)
# 1997
M.add(boom(70),Y97,.2); M.add(whoosh(.5),Y97-.2,.06)
for q in range(36): M.add(ding(1400+rs.rand()*900),PRINT+.1+q*.055,.012)
for q in range(14): M.add(tick(),C500+q*.06,.04)
M.add(ding(1600),C500+.9,.05)
# sky of books
M.add(riser(2.0),ST[12]-.3,.06)
for q in range(40): M.add(rustle(.3),SOLD-.6+q*(MILL-SOLD+1.8)/40,.03)
for q in range(24): M.add(tick(),SOLD+q*(MILL-SOLD+.6)/24,.035)
M.add(boom(48),MILL+.45,.28); M.add(chime(1568),MILL+.45,.06)
# wide + knocks
M.add(whoosh(.5),ST[13]-.2,.1); M.add(rain(ST[14]-ST[13]),ST[13],.25); M.add(boom(52),ONE,.22); M.add(chime(1318),ONE,.05)
for q,kt in enumerate(KNOCKS): M.add(knock(),kt,.22+.015*q)
M.add(creak(.6),TIMES+.05,.06); M.add(boom(45),TIMES,.32); M.add(chime(1760),TIMES+.05,.07); M.add(riser(.9),TIMES-.9,.05)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
