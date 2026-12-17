import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word,nth=0):
    s=L[i].lower(); p=-1
    for _ in range(nth+1): p=s.find(word.lower(),p+1)
    return ST[i]+.1+VO[i]*.92*max(0,p)/len(s)
rs=np.random.RandomState(40)
def bloop(fr=380,ln=.18):
    n=int(ln*SR); tt=np.arange(n)/SR; f0=fr*(1+2.2*tt/ln); return np.sin(2*np.pi*np.cumsum(f0)/SR)*np.exp(-tt*22)*np.minimum(1,tt/.003)
def boiln(length,amt=1.0):
    n=int(length*SR); b,a=ss.butter(2,[150/(SR/2),1400/(SR/2)],'band'); s=ss.lfilter(b,a,rs.randn(n))*.5*amt
    for k in range(int(length*28*amt)):
        st=int(rs.rand()*(n-int(.2*SR))); bl=bloop(250+rs.rand()*700,.08+rs.rand()*.1); s[st:st+len(bl)]+=bl*.35
    return s*env(.3,.6,length)
def hiss(length):
    n=int(length*SR); b,a=ss.butter(2,3500/(SR/2),'high'); return ss.lfilter(b,a,rs.randn(n))*env(.15,length*.6,length)*.5
def fwoosh(ln=.5,g=1.0):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,900/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.sin(np.pi*np.minimum(1,tt/ln))**.5*np.exp(-tt*4)*g*1.4
def thud(g=1.0,fr=55):
    n=int(1.2*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return (np.sin(2*np.pi*fr*tt*(1+.6*np.exp(-tt*18)))*np.exp(-tt*5)*1.2+nz*np.exp(-tt*14)*.5)*g
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
# key times (mirror anim.html)
SLAM0=.32; JUST=w(1,'just'); HUND=w(2,'hundred'); ONE3=w(3,'one'); DIFF=w(3,'difference'); NOTH=w(4,'nothing')
WALKED=w(5,'walked'); ALMOST=w(6,'almost'); QUITT=w(6,'quit'); GAVE=w(7,'gave'); ONEW=w(7,'one'); MOREW=w(7,'more')
BIGHIT=MOREW+.12; BOOM=BIGHIT+.3; N99=w(9,'ninety'); Q99=w(10,'ninety'); COMM=w(11,'comment'); END=ST[11]+VO[11]+.5
a,b,n=ST[4]+.35,NOTH-.3,16; STK=[a+(b-a)*(k/(n-1))**.7 for k in range(n)]+[ST[5]+.35,ST[5]+1.2,ST[5]+2.05]
print(score(M, 4013, 'tender', .85, 0, BOOM))
print(score(M, 4017, 'epic', .8, BOOM-.3, T-BOOM+.3))
# hook: heartbeat, the bubble breaks free, slam
M.add(heart(),.05,.5); M.add(heart(),1.15,.45); M.add(boiln(2.3,.25),0,.25)
M.add(boom(48),SLAM0,.4); M.add(thud(1.2,46),SLAM0,.6); M.add(bloop(300,.25),.55,.5); M.add(bloop(520,.14),.95,.25)
# pot at 99: gentle simmer, then the boil at 100
M.add(whoosh(.5),ST[1]-.35,.1); M.add(boiln(HUND-ST[1],.3),ST[1],.3)
M.add(boom(60),HUND,.35); M.add(punch(),HUND,.35); M.add(boiln(ST[3]-HUND+.3,1.0),HUND,.45); M.add(hiss(ST[3]-HUND),HUND+.1,.18)
M.add(whoosh(.4),ST[3]-.3,.08); M.add(ding(990),ONE3,.05); M.add(chime(1318),DIFF,.04); M.add(boiln(2.8,.3),ST[3],.18)
# montage: each strike = whoosh + fireball fwoosh on the pot
for k,t0 in enumerate(STK):
    M.add(whoosh(.22),t0-.12,.05); M.add(fwoosh(.5),t0+.28,.4*(.6 if k>=16 else 1)); M.add(thud(.35,70),t0+.28,.12)
M.add(boiln(ST[7]-ST[4],.2),ST[4],.2); M.add(boom(45),NOTH,.2)
M.add(heart(),ALMOST,.4); M.add(heart(),ALMOST+.9,.42); M.add(heart(),QUITT+1.0,.45); M.add(rain(ST[7]-ST[6]+.6),ST[6]+.2,.25)
# one more: charge, strike, BOOM, roaring boil + steam, gold
M.add(riser(BIGHIT-GAVE),GAVE,.12); M.add(heart(),GAVE+.1,.5); M.add(whoosh(.4),BIGHIT-.3,.12); M.add(punch(),BIGHIT,.4)
M.add(fwoosh(.9,1.4),BIGHIT+.05,.5); M.add(boom(40),BOOM,.7); M.add(thud(1.5,40),BOOM,.7); M.add(shatter(),BOOM,.12)
M.add(boiln(ST[9]-BOOM,1.4),BOOM,.5); M.add(hiss(ST[9]-BOOM),BOOM,.4)
for j in range(8): M.add(chime(1046*2**((j*2%12)/12)),BOOM+.3+j*.25,.03)
# back to 99, to you
M.add(whoosh(.5),ST[9]-.4,.1); M.add(heart(),N99,.45); M.add(boom(55),N99,.15); M.add(boiln(ST[11]-ST[9],.25),ST[9],.2)
M.add(bloop(320,.25),ST[10]+.15,.35); M.add(thud(.9,50),ST[10]+.1,.35); M.add(boom(50),Q99,.2)
M.add(riser(.7),ST[11]-.7,.06); M.add(boom(60),ST[11],.18); M.add(ding(1320),COMM,.05); M.add(chime(1568),END+.1,.05)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
