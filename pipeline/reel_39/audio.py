import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word,nth=0):
    s=L[i].lower(); p=-1
    for _ in range(nth+1): p=s.find(word.lower(),p+1)
    return ST[i]+.1+VO[i]*.92*max(0,p)/len(s)
rs=np.random.RandomState(39)
def thud(g=1.0,fr=55):
    n=int(1.2*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return (np.sin(2*np.pi*fr*tt*(1+.6*np.exp(-tt*18)))*np.exp(-tt*5)*1.2+nz*np.exp(-tt*14)*.5)*g
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def crack(fr=3200):
    n=int(.6*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,1800/(SR/2),'high'); s=ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*38)
    for k in range(6):
        fq=fr*(1+rs.rand()*1.6); s+=np.sin(2*np.pi*fq*tt)*np.exp(-tt*(10+rs.rand()*12))*.3
    return s
# key times (mirror anim.html)
HOOKF=w(0,'fine')-.05; SMILED=w(1,'smiled')
QA=[(ST[i]+.12, w(i,"i'm")-.05, w(i,"i'm")+.5) for i in (2,3,4,5)]
M0=ST[6]+.35; M1=ST[7]-.25; DR=[q[2] for q in QA]+[M0+(M1-M0)*((k-4)/33)**(1/1.7) for k in range(5,38)]
CRACK7=w(7,'crack'); SMILE7=w(7,'smile')-.35; KNELT=w(8,'knelt'); ASK=ST[9]+.05; NO=ST[10]+.08; NOTOK=w(10,'not')
RM0=w(11,'everywhere')-.2; RM1=ST[12]+.2; REMT=[RM0+(36-j)/36*(RM1-RM0) for j in range(37)]
LIGHT=w(12,'light'); STANDUP=w(12,'stood')-.7; SENT=w(13,"i'm"); SAYIT=ST[14]+.08
print(score(M, 9313, 'tender', .9, 0, ST[12]))
print(score(M, 9317, 'epic', .8, ST[12]-.3, T-ST[12]+.3))
# hook
M.add(riser(.6),HOOKF-.6,.06); M.add(whoosh(.5),HOOKF-.45,.12); M.add(thud(1.3,48),HOOKF,.75); M.add(boom(50),HOOKF,.35)
M.add(whoosh(.4),ST[1]-.2,.08); M.add(ding(1100),SMILED,.04)
# Q&A stones
for i,(q,a,land) in enumerate(QA):
    M.add(ding(880+i*110),q,.03); M.add(whoosh(.45),land-.42,.08); M.add(thud(1.0,58-i*3),land,.6); M.add(knock(),land+.02,.25)
# montage: accelerating stones + rain
for k,t0 in enumerate(DR[4:]): M.add(thud(.5+.3*k/33,62-k*.3),t0,.35); M.add(tick(),t0,.12)
M.add(rain(ST[9]-ST[6]),ST[6],.35); M.add(heart(),ST[7]+.2,.3); M.add(heart(),ST[7]+1.0,.3)
M.add(crack(2600),CRACK7,.35); M.add(crack(3000),SMILE7+.3,.2)
# friend + the question + the pause
M.add(chime(784),KNELT,.04); M.add(heart(),ASK+1.4,.25); M.add(heart(),ASK+2.3,.28)
M.add(crack(3400),NO,.45); M.add(shatter(),NO+.05,.2); M.add(boom(45),NOTOK,.2)
# hands + stones lifted
M.add(whoosh(.8),ST[11]-.1,.1)
for j,t0 in enumerate(REMT):
    if j%2==0: M.add(whoosh(.25),t0-.2,.025)
    if j%3==0: M.add(chime(523*2**((j%12)/12)),t0,.018)
# light + stand up
M.add(riser(1.2),LIGHT-1.2,.06); M.add(boom(70),LIGHT,.15)
for j in range(8): M.add(chime(1046*2**((j*2%12)/12)),LIGHT+.1+j*.22,.025)
M.add(boom(55),STANDUP+1.5,.2)
M.add(thud(.8,50),SENT,.35); M.add(riser(.8),SAYIT-.8,.05); M.add(boom(60),SAYIT,.18); M.add(chime(1318),SAYIT+.05,.05)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
