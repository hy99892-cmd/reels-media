import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word,nth=0):
    s=L[i].lower(); p=-1
    for _ in range(nth+1): p=s.find(word.lower(),p+1)
    return ST[i]+.1+VO[i]*.92*max(0,p)/len(s)
rs=np.random.RandomState(37)
def crack(fr=3200,n_=1.0):
    n=int(.7*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,1800/(SR/2),'high'); nz=ss.lfilter(b,a,rs.randn(n))
    s=nz*np.exp(-tt*38)*1.2
    for k in range(7):
        st=int(rs.rand()*.05*SR); fq=fr*(1+rs.rand()*1.8); m=n-st; t2=np.arange(m)/SR
        s[st:]+=np.sin(2*np.pi*fq*t2)*np.exp(-t2*(9+rs.rand()*14))*.35
    s+=np.sin(2*np.pi*90*tt)*np.exp(-tt*25)*.6
    return s*n_
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3)+.25*np.sin(2*np.pi*fr*5.4*tt)*np.exp(-tt*6))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def horn():
    n=int(1.3*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for fq in (311,392): s+=ss.sawtooth(2*np.pi*fq*tt)*.3
    b,a=ss.butter(2,1500/(SR/2)); return ss.lfilter(b,a,s)*env(.05,.3,1.3)
def rumble(length):
    n=int(length*SR); b,a=ss.butter(2,160/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*env(.3,1.0,length)*3
def drone(length,fr=55):
    n=int(length*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.5*np.sin(2*np.pi*fr*1.5*tt))*env(.8,1.2,length)*.5
# key times (mirror anim.html)
C0=w(0,'hit')-.02; C1=w(0,'cracked')+.05; DOORT=w(1,'slammed')+.05; C2=w(1,'crack')-.03; JOBT=w(1,'lost'); C3=w(1,'crack',1)-.03
C4=w(2,'crack')-.03; SHOUTT=w(3,'shouted')-.1; NOTH=w(3,'nothing'); C5=w(3,'crack')-.03
COAT0=w(4,'under')-.25; KEPT=w(4,'kept'); SMOOTH=w(5,'smooth'); SHINY=w(5,'shiny'); PERF=w(5,'perfect'); WORTH=w(5,'worthless')
OFF=w(6,'night'); TOOM=w(6,'too'); FELL=w(6,'fell'); TSH=w(6,'shattered')-.05
KNEEL=w(7,'knelt'); GATH=w(7,'gathered'); BREAK=w(8,'breaks'); FILL=w(8,'fill'); KINT=w(8,'kintsugi'); SHINE=w(9,'shine')
ASM0=ST[10]+.15; DONE=ST[10]+4.2; STAND=max(DONE+.35,w(11,'stood')-.35); SWITCH=w(11,'smooth')-.55; PLAIN=w(11,'plain'); REP=w(12,'repaired'); RARE=w(13,'rare')
ORD=[7,9,6,8,1,0,2,4,3,5,10]; ARR=[ASM0+.45+j*.31 for j in range(11)]
print(score(M, 6271, 'tender', .9, 0, ST[10]))
print(score(M, 6279, 'epic', 1.0, ST[10]-.3, T-ST[10]+.3))
# hook
M.add(drone(3.0,49),0,.12)
M.add(crack(3400),C0,.5); M.add(boom(70),C0,.2); M.add(crack(2600),C1,.4)
# street + rain
M.add(rain(ST[8]-ST[1]),ST[1],.55)
M.add(punch(),DOORT,.4); M.add(knock(),DOORT+.02,.5); M.add(crack(3000),C2,.42)
M.add(knock(),JOBT+.45,.35); M.add(whoosh(.3),JOBT+.4,.06); M.add(crack(2800),C3,.42)
M.add(whoosh(.5),ST[2]-.2,.12); M.add(horn(),ST[2]+.05,.08); M.add(rumble(3.0),ST[2],.25); M.add(crack(3600),C4,.42)
M.add(whoosh(.4),ST[3]-.2,.12); M.add(boom(55),SHOUTT+.1,.18); M.add(boom(45),NOTH,.2)
M.add(crack(2400,1.2),C5,.5); M.add(shatter(),C5+.05,.12)
M.add(whoosh(.6),COAT0,.1); M.add(heart(),KEPT,.25)
M.add(whoosh(.5),ST[5]-.2,.1)
for k,tt in enumerate([SMOOTH,SHINY,PERF]): M.add(ding(2000+k*300),tt,.05)
M.add(heart(),WORTH,.3); M.add(boom(40),WORTH,.12)
# fall + shatter
M.add(knock(),OFF,.25); M.add(heart(),TOOM,.3); M.add(heart(),TOOM+.8,.3); M.add(knock(),FELL+.2,.35)
M.add(riser(.9),TSH-.9,.08); M.add(crack(3000,1.3),TSH,.55); M.add(shatter(),TSH,.45); M.add(boom(50),TSH,.32)
for j in range(16): M.add(chime(1800+rs.rand()*2400),TSH+.25+j*.13,.03)
M.add(drone(2.6,41),TSH+.2,.12)
for j in range(12): M.add(tick(),TSH+2.1+.42+rs.rand()*.25,.12)
# woman + gathering
M.add(ding(660),KNEEL,.05)
for j in range(11): M.add(chime(880*2**(j/12)),GATH-.15+j*.16+.5,.025)
# bowl
M.add(whoosh(.5),ST[8]-.2,.08); M.add(crack(3800),BREAK,.4); M.add(knock(),BREAK+.05,.2)
M.add(riser(1.4),FILL-.3,.05)
for j in range(6): M.add(chime(1046*2**(j*2/12)),FILL+j*.27,.035)
M.add(ding(1320),KINT,.06); M.add(riser(1.2),SHINE-1.2,.06); M.add(boom(80),SHINE,.14); M.add(chime(1568),SHINE,.06)
# repair
M.add(whoosh(.8),ST[10]-.1,.1)
for j,t0 in enumerate(ARR): M.add(chime(523*2**(j*2/12)),t0,.05); M.add(whoosh(.25),t0-.3,.03)
M.add(riser(2.0),DONE-2,.08); M.add(boom(45),DONE,.32); M.add(chime(1046),DONE,.07)
M.add(punch(),STAND+.7,.2); M.add(boom(60),STAND+.7,.2)
M.add(whoosh(.5),SWITCH-.1,.12); M.add(ding(900),PLAIN,.05)
M.add(whoosh(.5),ST[12]-.2,.1); M.add(chime(1318),REP,.05)
M.add(riser(1.0),RARE-1,.06); M.add(boom(50),RARE,.22); M.add(chime(1760),RARE+.05,.07)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
