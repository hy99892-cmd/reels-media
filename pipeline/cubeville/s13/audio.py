import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, re, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; CAP=tl['cap']; M=Mix(T)
def D(i): return (ST[i+1] if i+1<len(ST) else T)-ST[i]
cln=lambda s: re.sub(r"[^A-Za-z0-9']","",s).lower()
def wt(i,w,nth=0):  # same word timing as captions1 / main.part wt()
    c=[q for q in CAP if q[0]==ST[i]][0]; words=c[2].split(' '); lens=[len(cln(x))+1.5 for x in words]; tot=sum(lens); vd=VO[i]*.94; ws=[cln(x) for x in w.split(' ')]; acc=0
    for j in range(len(words)):
        if all(j+n<len(words) and cln(words[j+n])==x for n,x in enumerate(ws)):
            if nth<=0: return ST[i]+0.1+acc/tot*vd
            nth-=1
        acc+=lens[j]
    return ST[i]
def sparkle(): n=int(.9*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*(4+j)) for j,f in enumerate([1760,2217,2637,3520]))*.18
def swoosh(ln=.9): n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[500/(SR/2),3500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.sin(np.pi*tt/ln)**2*.5
def darkpop(): n=int(.7*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*(90-50*tt)*tt)*np.exp(-tt*5)*.8 + np.sin(2*np.pi*(240-160*tt)*tt)*np.exp(-tt*9)*.4)
def click(): n=int(.06*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*2600*tt)*np.exp(-tt*90)*.6
def engine(ln): n=int(ln*SR); tt=np.arange(n)/SR; x=np.sin(2*np.pi*55*tt+np.sin(2*np.pi*7*tt)*2)*.5+np.sign(np.sin(2*np.pi*27.5*tt))*.15; b,a=ss.butter(2,400/(SR/2)); return ss.lfilter(b,a,x)*np.minimum(1,tt*2)*np.minimum(1,(ln-tt)*2)
def chime(): n=int(1.2*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*3) for f in [784,988,1175])*.15
def wind(ln): n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[200/(SR/2),900/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*(.6+.4*np.sin(2*np.pi*.3*tt))*np.minimum(1,tt)*np.minimum(1,(ln-tt))*.35
def flutter(ln=1.2): n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),2000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*(np.sin(2*np.pi*14*tt)>0)*np.exp(-tt*1.5)*.4
def tape(): n=int(.35*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[1500/(SR/2),6000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*8)*.6
def giggle(): n=int(.8*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(700+120*np.sin(2*np.pi*9*tt))*tt)*(np.sin(2*np.pi*9*tt)>0)*np.exp(-tt*2)*.12
def hammer(): n=int(.2*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*900*tt)+np.sin(2*np.pi*1450*tt)*.6)*np.exp(-tt*35)*.5
print(score(M, 5301, 'tender', .85, 0, ST[7]))
print(score(M, 5317, 'dark', .8, ST[7], ST[10]-ST[7]))
print(score(M, 5333, 'epic', .85, ST[10], ST[14]-ST[10]))
print(score(M, 5349, 'tender', .95, ST[14], T-ST[14]))
# the tomorrow pops
for (i,n) in [(0,0),(1,0),(1,1),(2,0),(2,1)]: tp=wt(i,'tomorrow',n); M.add(darkpop(),tp,.55); M.add(whoosh(.5),tp-.05,.18)
M.add(sparkle(),ST[0]+.4,.12)
M.add(np.concatenate([np.sin(2*np.pi*1400*np.arange(int(.12*SR))/SR)*.3, np.zeros(int(.1*SR))]*5), wt(2,'Call')-.1, .25)
# lamps at noon
for j in range(5): M.add(click(),wt(3,'the street')+.25+j*.22,.5)
M.add(ding(1500),wt(3,'noon'),.15)
# sunflowers wilt
M.add(swoosh(1.2),wt(4,'wilted'),.3); M.add(boom(60),wt(4,'wilted')+.3,.12)
# truck
M.add(engine(D(5)),ST[5],.35); M.add(click(),wt(5,'and turned'),.7); M.add(chime(),ST[5]+.2,.25)
# sleepover
M.add(giggle(),ST[6]+.4,.6); M.add(giggle(),ST[6]+1.3,.5)
# the shadow blocks the sun
M.add(riser(1.4),wt(7,'blocked')-1.0,.2); M.add(boom(40),wt(7,'blocked')+.3,.45); M.add(wind(D(7)+D(8)+D(9)),wt(7,'blocked'),.7)
M.add(boom(50),wt(8,'died'),.2)
M.add(heart(),wt(9,'MONTHS'),.3)
# TODAY
M.add(riser(1.6),wt(10,'today')-1.6,.18); M.add(boom(70),wt(10,'today'),.4); M.add(sparkle(),wt(10,'today')+.05,.4)
# tape string glue done
M.add(tape(),wt(11,'tape'),.6); M.add(swoosh(.4),wt(11,'string'),.4); M.add(tape(),wt(11,'glue'),.4); M.add(ding(1800),wt(11,'done'),.3); M.add(sparkle(),wt(11,'done'),.4)
# kite + birds
M.add(whoosh(1.0),ST[12]+.2,.3); M.add(flutter(1.6),wt(12,'peeled'),.6); M.add(sparkle(),wt(12,'peeled')+.2,.25)
for w in ['fence','homework','call']: M.add(flutter(1.0),wt(13,w)+.1,.5); M.add(ding(1300),wt(13,w),.12)
for j in range(6): M.add(hammer(),ST[13]+.15+j*.39,.35)
M.add(riser(1.4),wt(13,'With')-.6,.2); M.add(sparkle(),wt(13,'sun came'),.5); M.add(chime(),wt(13,'sun came'),.4)
# wave
M.add(sparkle(),wt(14,'WAVED'),.45); M.add(chime(),wt(14,'WAVED')+.3,.3)
M.add(ding(1600),ST[15]+3.2,.1)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
