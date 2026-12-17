import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word,nth=0):
    s=L[i].lower(); p=-1
    for _ in range(nth+1): p=s.find(word.lower(),p+1)
    return ST[i]+.1+VO[i]*.92*max(0,p)/len(s)
rs=np.random.RandomState(41)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def creak(length=1.0):
    n=int(length*SR); tt=np.arange(n)/SR; fr=170+90*np.sin(tt*3.3)+50*tt
    return ss.sawtooth(2*np.pi*np.cumsum(fr)/SR)*.25*(.5+.5*np.abs(np.sin(tt*38)))*env(.1,.3,length)
def chain(length=.5):
    n=int(length*SR); out=np.zeros(n)
    for q in range(int(length*22)):
        st=int(rs.rand()*n*.9); m=int(.08*SR); tt=np.arange(m)/SR; f0=2200+rs.rand()*2500
        c=(np.sin(2*np.pi*f0*tt)+.6*np.sin(2*np.pi*f0*1.47*tt))*np.exp(-tt*55)*(.4+rs.rand()*.6)
        out[st:st+m]+=c[:n-st]
    return out*.5
def wind(length):
    n=int(length*SR); b,a=ss.butter(2,[200/(SR/2),1200/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n)); tt=np.arange(n)/SR
    return nz*(.5+.5*np.sin(tt*1.3+1)*np.sin(tt*.7))*env(.6,.8,length)*1.4
def rumble(length):
    n=int(length*SR); b,a=ss.butter(2,140/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*env(.05,1.0,length)*3
def thunder(): return rumble(2.2)*.8+np.concatenate([boom(50)[:int(2.2*SR)],np.zeros(max(0,int(2.2*SR)-len(boom(50))))])[:int(2.2*SR)]
def roar(length=1.2):
    n=int(length*SR); tt=np.arange(n)/SR; fr=70+20*np.sin(tt*9); g1=ss.sawtooth(2*np.pi*np.cumsum(fr)/SR)
    b,a=ss.butter(2,600/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n)); return (g1*.6+nz*.8)*env(.08,.5,length)*(1+.3*np.sin(tt*30))
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def hum(length):
    n=int(length*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*60*tt)*.5+np.sin(2*np.pi*120*tt)*.3)*env(.3,.3,length)
# key times (mirror anim.html)
ON=[.12,.32,.52]; LAB=[w(1,'comfort'),w(1,'fear'),w(1,'unknown')]
CNT=[ST[2]+1.05,ST[2]+1.8,ST[2]+2.55]
OPEN1=ST[3]+.02; IN1=ST[3]+.72; SAME=w(3,'same'); Y1=w(4,'one'); Y5=w(4,'five'); Y10=w(4,'ten'); EXACT=w(5,'exactly')
OPEN3=ST[6]+.02; IN3=ST[6]+.78; CHG=w(6,'changes'); LOOKT=w(6,'look'); DAYS=w(7,'days'); STARTED=w(7,'started'); MOV=w(8,'moving')
FEARW=w(9,'fear'); F9B=w(9,'the one')-.15; SHAKES=w(9,'shakes'); RUNT=w(10,'run'); OPENW=w(10,'he opened'); ANYW=w(10,'anyway')
ENDL=w(11,'endless'); TOPT=w(11,'at the top'); TERR=w(12,'terror'); STRONG=w(12,'stronger')
CL0=ST[12]-.05; LEAP0=ST[12]+VO[12]-.1; LAND=LEAP0+.95; CLASP=LAND+.4; MERGE=ST[13]+.7; HUB13=w(13,'is the only')-.25; YOU=w(13,'with you')+.12
WHICH=ST[14]+.05; COMM=w(14,'comment'); END=ST[14]+VO[14]+.45
BOLTS=[ST[10]+VO[10]+.1,ST[11]+.35,ST[11]+1.6,ENDL+.1,TOPT-.1,ST[12]+.3,TERR+.05,ST[12]+2.2,LEAP0+.1]
print(score(M, 6607, 'dark', .9, 0, ST[11]))
print(score(M, 6613, 'epic', 1.0, ST[11]-.3, T-ST[11]+.3))
# hook: doors ignite
for q,t0 in enumerate(ON): M.add(boom(70-q*8),t0,.28); M.add(chime([523,659,784][q]),t0,.05); M.add(whoosh(.3),t0-.15,.05)
M.add(slam(),.08,.35)
# labels
M.add(hum(1.5),LAB[0],.05); M.add(chime(440),LAB[0],.04)
M.add(roar(1.0),LAB[1],.3); M.add(chain(.8),LAB[1],.35); M.add(slam(),LAB[1],.3)
M.add(wind(2.0),LAB[2]-.1,.25); M.add(whisper_s(1.2),LAB[2]+.1,.08)
# choose
M.add(slam(),ST[2]+.05,.3)
for c in CNT: M.add(heart(),c,.4); M.add(boom(60),c,.15)
M.add(riser(1.0),ST[3]-1.0,.05)
# door 1
M.add(creak(.8),OPEN1,.12); M.add(whoosh(.6),IN1-.3,.1); M.add(hum(ST[6]-IN1),IN1,.03)
for q,m in enumerate([67,71,74,79]): M.add(piano(m,1.5),IN1+.2+q*.12,.04)
M.add(slam(),SAME,.25)
for q in range(int((ST[5]-Y1)/.18)): M.add(tick(),Y1+q*.18,.05)
for y in (Y1,Y5,Y10): M.add(slam(),y,.28); M.add(boom(55),y,.12)
M.add(whoosh(1.2),ST[4],.08)
for q in range(22): M.add(whoosh(.2),Y1+q*(Y10+.9-Y1)/22,.02)
M.add(rumble(1.5),Y5+.1,.2); M.add(slam(),Y10+.3,.2)
M.add(chain(.6),ST[5]+.2,.15); M.add(slam(),EXACT,.25)
# door 3
M.add(creak(.8),OPEN3,.12); M.add(wind(ST[9]-OPEN3),OPEN3,.3)
for t0 in (CHG,LOOKT+.1): M.add(whoosh(.5),t0-.1,.1); M.add(chime(330),t0,.04)
for q in range(int((STARTED-DAYS)/.22)): M.add(tick(),DAYS+q*.22,.03)
M.add(slam(),STARTED,.25); M.add(boom(50),STARTED,.15); M.add(whisper_s(1.5),ST[8],.08); M.add(slam(),MOV-.4,.25)
# door 2
M.add(roar(1.4),FEARW,.4); M.add(chain(1.4),FEARW,.4); M.add(slam(),FEARW,.25)
for q in range(int((ST[10]+.5-F9B)/.55)): M.add(heart(),F9B+q*.55*(1-q*.03),.35+q*.03)
for q in range(int((ANYW-F9B)/.45)): M.add(chain(.3),F9B+q*.45,.18)
M.add(slam(),SHAKES,.25); M.add(roar(1.4),RUNT-.05,.55); M.add(slam(),RUNT,.4); M.add(boom(45),RUNT,.3)
M.add(riser(ANYW-OPENW),OPENW,.08); M.add(shatter(),ANYW,.3); M.add(chain(.7),ANYW,.4); M.add(slam(),ANYW,.45); M.add(boom(40),ANYW,.35); M.add(creak(.6),ANYW+.05,.15)
M.add(wind(ST[13]-ANYW),ANYW,.35); M.add(rain(ST[13]-ANYW),ANYW,.3)
for b in BOLTS: M.add(thunder(),b,.3)
# climb
for q in range(26): M.add(tick(),CL0+.2+(LEAP0-CL0-.2)*(q/26)**.7,.05)
M.add(slam(),STRONG,.3); M.add(riser(1.0),LEAP0-.5,.08); M.add(whoosh(.8),LEAP0,.15)
M.add(slam(),LAND,.45); M.add(boom(40),LAND,.4); M.add(boom(55),CLASP,.35); M.add(chime(1046),CLASP,.08); M.add(chime(1318),CLASP+.15,.06)
M.add(chime(784),MERGE,.06); M.add(whoosh(.5),HUB13-.2,.1); M.add(slam(),YOU,.35); M.add(boom(48),YOU,.25)
# end
M.add(slam(),WHICH,.3)
for q,t0 in enumerate([WHICH+.1,WHICH+.3,WHICH+.5]): M.add(chime([523,659,784][q]),t0,.04)
M.add(ding(1320),COMM,.05)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
