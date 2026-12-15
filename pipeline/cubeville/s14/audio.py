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
def lockclick(): n=int(.09*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*2300*tt)*.6+np.sin(2*np.pi*3700*tt)*.3+np.random.randn(n)*.4)*np.exp(-tt*70)
def clunk(): n=int(.25*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,1200/(SR/2)); return (np.sin(2*np.pi*(420-200*tt)*tt)*.8+ss.lfilter(b,a,np.random.randn(n))*.5)*np.exp(-tt*22)
def sparkle(): n=int(.9*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*(4+j)) for j,f in enumerate([1760,2217,2637,3520]))*.18
def plop(): n=int(.35*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(300+900*np.exp(-tt*18))/SR)*np.exp(-tt*12)*.8
def splash(): n=int(.6*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[700/(SR/2),6000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*7)*.6
def growl(ln=1.3): n=int(ln*SR); tt=np.arange(n)/SR; x=np.sin(2*np.pi*(70+25*np.sin(2*np.pi*3*tt))*tt)*(.6+.4*np.sin(2*np.pi*11*tt)); b,a=ss.butter(2,300/(SR/2)); return ss.lfilter(b,a,x+np.random.randn(n)*.3)*np.sin(np.pi*tt/ln)*1.4
def wind(ln): n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[200/(SR/2),900/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*(.6+.4*np.sin(2*np.pi*.3*tt))*np.minimum(1,tt)*np.minimum(1,(ln-tt))*.35
def fire(ln):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,500/(SR/2)); roar=ss.lfilter(b,a,np.random.randn(n))*.35
    s=roar.copy(); rng=np.random.default_rng(7)
    for k in range(int(ln*9)):
        st=int(rng.random()*(n-2000)); m=int(.02*SR); t2=np.arange(m)/SR; s[st:st+m]+=rng.standard_normal(m)*np.exp(-t2*300)*(.4+rng.random()*.6)
    return s*np.minimum(1,tt*2)*np.minimum(1,(ln-tt)*2)
def ignite(): n=int(1.0*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[200/(SR/2),2500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.minimum(1,tt*8)*np.exp(-tt*3)*.8
def chatter(ln):
    n=int(ln*SR); tt=np.arange(n)/SR; s=np.zeros(n); rng=np.random.default_rng(3)
    for v in range(10):
        f0=140+rng.random()*160; ph=rng.random()*6; am=(np.sin(2*np.pi*(2.5+rng.random()*2)*tt+ph)>0.2)*(.5+.5*np.sin(2*np.pi*.4*tt+v))
        s+=np.sin(2*np.pi*f0*tt+np.sin(2*np.pi*5*tt+v)*3)*am*.05
    b,a=ss.butter(2,[200/(SR/2),2200/(SR/2)],'band'); return ss.lfilter(b,a,s)*np.minimum(1,tt)*np.minimum(1,(ln-tt))
def fiddle(t0,ln,tr=0):  # a quick folk jig (sawtooth-ish, vibrato)
    notes=[76,74,72,74,76,76,76,0,74,74,74,0,76,79,79,0,76,74,72,74,76,76,76,76,74,74,76,74,72]; bt=.2; i=0; t=0
    while t<ln:
        m=notes[i%len(notes)]; i+=1
        if m:
            n=int(bt*SR); tt=np.arange(n)/SR; fr=f(m+tr)*(1+.006*np.sin(2*np.pi*6*tt)); ph=np.cumsum(fr)/SR
            x=sum(np.sin(2*np.pi*ph*k)/k for k in range(1,6))*np.minimum(1,tt/.02)*np.exp(-tt*2.5)
            M.add(x*.11,t0+t)
        t+=bt
print(score(M, 7401, 'dark', .75, 0, ST[5]))
print(score(M, 7419, 'tender', .8, ST[5], ST[9]-ST[5]))
print(score(M, 7433, 'epic', .85, ST[9], ST[14]-ST[9]))
print(score(M, 7451, 'tender', .95, ST[14], T-ST[14]))
M.add(wind(ST[5]+1),0,.9)
# hook: seven locks snap shut
a,b=wt(0,'SEVEN'),wt(0,'LOCKS')+.3
for j in range(7): M.add(lockclick(),a+(b-a)*j/6,.9)
M.add(boom(70),b+.05,.25)
# arrival
M.add(growl(),wt(1,'STOMACH'),.9)
# baker + safe
M.add(clunk(),wt(2,'in a')+.62,.8); [M.add(tick(),wt(2,'in a')+.7+j*.07,.6) for j in range(10)]
M.add(sparkle(),wt(3,'PADLOCK.'),.15); M.add(lockclick(),wt(3,'PADLOCK.')+.25,.6)
for j in range(5): M.add(clunk(),wt(3,'CHAIN.')-.2+j*.03,.15)
# knocking + clicks + nobody
for j in range(6): M.add(knock(),ST[4]+.2+j*.22,.9)
for n in range(3): M.add(lockclick(),wt(4,'CLICK',n)+.04,1.0); M.add(clunk(),wt(4,'CLICK',n)+.04,.5)
M.add(boom(50),wt(4,'NOBODY'),.2)
# pot, snow, fire, stone
M.add(clunk(),ST[5]+.6,.5); M.add(ignite(),wt(5,'SNOW,'),.7)
M.add(fire(T-wt(5,'SNOW,')-1),wt(5,'SNOW,')+.1,.35)
M.add(plop(),wt(5,'STONE.')+.05,1.0); M.add(splash(),wt(5,'STONE.')+.07,.6)
# stone soup!
M.add(sparkle(),ST[6]+.1,.35); M.add(whoosh(.6),ST[6],.3); M.add(ding(1600),wt(6,'WORLD!'),.15)
# curtains / noses
M.add(whoosh(.9),ST[7]+.2,.25); M.add(whisper_s(1.4),wt(7,'NOSES')+.2,.25)
# seven clicks open
a,b=wt(8,'SEVEN'),wt(8,'CLICKS.')+.2
for j in range(7): M.add(lockclick(),a+(b-a)*j/6,.9); M.add(ding(1700+j*120),a+(b-a)*j/6,.03)
M.add(clunk(),b+.3,.4); M.add(sparkle(),wt(8,'Grandma')+.6,.3)
# carrot click, ingredients
for j in range(7): M.add(lockclick(),wt(9,'CLICK.')+j*.02,.5)
M.add(clunk(),wt(9,'CLICK.')+.15,.7)
for w,d in [('CARROTS.',.4),('ONIONS.',.3),('POTATOES.',.2)]:
    for j in range(3): M.add(plop(),wt(9,w)+d+j*.14+.45,.5); M.add(splash(),wt(9,w)+d+j*.14+.46,.25)
# safe opens
[M.add(tick(),ST[10]+.2+j*.09,.5) for j in range(14)]
M.add(clunk(),wt(10,'SAFE.')-.3,.6); M.add(sparkle(),wt(10,'SAFE.')-.2,.5); M.add(ding(1320),wt(10,'SAFE.')-.2,.15)
# lights + music + feast
for j in range(12): M.add(ding(1200+j*90),wt(11,'LIGHTS,')-1.1+j*.08,.03)
M.add(sparkle(),wt(11,'LIGHTS,')-.4,.3)
fiddle(wt(11,'LIGHTS,')+.1, ST[14]-wt(11,'LIGHTS,')-.4, 2)
M.add(chatter(ST[14]-ST[11]),ST[11],.6)
# mayor tastes, recipe, the stone
M.add(heart(),wt(12,'MAYOR')+1.0,.4); M.add(whisper_s(1.2),wt(12,'and whispered')+.3,.3)
M.add(sparkle(),ST[13]+1.2,.5); M.add(ding(1500),ST[13]+1.25,.15)
# next winter
M.add(whoosh(1.0),ST[14]-.3,.3); M.add(chatter(wt(14,'And on')-ST[14]),ST[14],.4); M.add(sparkle(),wt(14,'STONE.'),.4); M.add(ding(1600),wt(14,'STONE.'),.12)
# final
M.add(chatter(T-ST[15]),ST[15],.5); fiddle(ST[15]+.2,T-ST[15]-1.5)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
