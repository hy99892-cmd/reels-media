import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
# key times are exported from anim.html (window.KT -> kt.json) so picture and sound share one source
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
K=json.load(open('kt.json'))
rs=np.random.RandomState(43)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def rumble(length):
    n=int(length*SR); b,a=ss.butter(2,120/(SR/2)); tt=np.arange(n)/SR
    return ss.lfilter(b,a,rs.randn(n))*env(.15,.8,length)*3*(1+.4*np.sin(tt*23))
def thunder():
    L=2.4; n=int(L*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[40/(SR/2),900/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n))
    crack=np.zeros(n); m=int(.25*SR); b2,a2=ss.butter(2,2500/(SR/2),'high'); crack[:m]=ss.lfilter(b2,a2,rs.randn(m))*np.exp(-np.arange(m)/SR*18)
    return nz*np.exp(-tt*1.3)*(1+.5*np.sin(tt*17))*1.6+crack*.8
def clack(pitch=1.0):
    n=int(.18*SR); tt=np.arange(n)/SR; f0=900*pitch
    s=(np.sin(2*np.pi*f0*tt)+.6*np.sin(2*np.pi*f0*2.31*tt)+.4*np.sin(2*np.pi*f0*.53*tt))*np.exp(-tt*38)
    b,a=ss.butter(2,1800/(SR/2)); return s+ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*60)*.8
def scrape(length=.35):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[250/(SR/2),1400/(SR/2)],'band')
    return ss.lfilter(b,a,rs.randn(n))*(.6+.4*np.abs(np.sin(tt*70)))*env(.03,.08,length)*1.4
def step():
    n=int(.12*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,500/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*40)*2
def pop(f0=700):
    n=int(.12*SR); tt=np.arange(n)/SR; fr=f0*(1+2*np.exp(-tt*60)); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*30)
def laugh(f0=200, length=1.0, seed=0):
    n=int(length*SR); out=np.zeros(n); r=np.random.RandomState(seed); k=0; t0=0.02
    while t0<length-.15:
        m=int(.13*SR); tt=np.arange(m)/SR; fr=f0*(1.15-.25*tt/.13)*(1+.03*r.randn())
        src=ss.sawtooth(2*np.pi*np.cumsum(fr*np.ones(m))/SR)+.4*r.randn(m)
        v=np.zeros(m)
        for fc,bw,gn in ((750,200,1),(1200,250,.6),(2600,400,.25)):
            b,a=ss.butter(2,[(fc-bw)/(SR/2),(fc+bw)/(SR/2)],'band'); v+=ss.lfilter(b,a,src)*gn
        v*=np.sin(np.pi*np.arange(m)/m)**.6; i=int(t0*SR); out[i:i+m]+=v[:n-i]; t0+=.17+.03*r.rand(); k+=1
    return out*1.8
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def wind(length):
    n=int(length*SR); b,a=ss.butter(2,[200/(SR/2),1200/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n)); tt=np.arange(n)/SR
    return nz*(.5+.5*np.sin(tt*1.3+1)*np.sin(tt*.7))*env(.6,.8,length)*1.4
def choir(notes,length):
    n=int(length*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for m in notes:
        for det in (-.1,0,.1):
            fr=f(m)*2**(det/12); s+=ss.sawtooth(2*np.pi*fr*tt+rs.rand()*6)*.3
    b,a=ss.butter(2,[400/(SR/2),2400/(SR/2)],'band'); return ss.lfilter(b,a,s)*env(.25,1.2,length)/len(notes)

print(score(M, 5303, 'dark', .9, 0, ST[8]))
print(score(M, 5311, 'epic', 1.0, ST[8]-.3, T-ST[8]+.3))
# ---- hook: sprint, the wall erupts ----
for i,st in enumerate(K['STOP']):
    for q in range(int(st/.13)): M.add(step(),q*.13+i*.03,.18)
    M.add(scrape(.4),st-.3,.18)
M.add(rumble(2.4),K['RISE0'],.55); M.add(boom(45),K['RISE0'],.5); M.add(slam(),.12,.3); M.add(riser(1.2),.3,.05)
M.add(boom(38),K['RISE1']-.1,.4); M.add(shatter(),K['RISE1']-.15,.08)
for b in K['BOLTS']: M.add(thunder(),b,.32)
# ---- intro ----
for q in range(4): M.add(chime([392,494,587,784][q]),K['FOURW']+q*.12,.05)
M.add(slam(),K['FOURW']-.05,.22); M.add(slam(),K['ONEW'],.3); M.add(boom(50),K['ONEW'],.25)
M.add(riser(K['TALLW']-K['ONEW']),K['ONEW'],.05); M.add(whoosh(1.0),K['TALLW']-.2,.12); M.add(slam(),K['TALLW'],.25)
M.add(wind(ST[2]-K['TALLW']),K['TALLW'],.25)
# ---- A quits ----
M.add(whoosh(.5),K['LOOKW']-.1,.06); M.add(heart(),K['LOOKW'],.3)
q=K['TURN0']
while q<K['ARRA']: M.add(step(),q,.12); q+=.36
M.add(boom(80),K['ARRA']+.3,.12); M.add(ding(1760),K['ARRA']+.45,.03)
for i,m in enumerate([67,71,74,79]): M.add(piano(m,1.8),K['ARRA']+.2+i*.1,.035)
M.add(slam(),K['QUITW']-.1,.3); M.add(boom(55),K['QUITW']-.1,.2)
# ---- B complains: words fly, bounce off the wall, pile up ----
for i,tb in enumerate(K['BUBT']):
    heavy=tb>K['HEAVW']-.5
    M.add(pop(600+i*40),tb,.12); M.add(whoosh(.35),tb,.05)
    M.add(punch(),tb+K['BFLY'],.18); M.add(clack(.6),tb+K['BFLY'],.08)
    M.add(boom(70 if heavy else 110),tb+K['BFLY']+K['BBACK'],.3 if heavy else .16); M.add(clack(.45),tb+K['BFLY']+K['BBACK'],.12)
M.add(slam(),K['HEAVW']-.05,.25); M.add(slam(),K['CMPLW']-.08,.3)
# ---- C waits ----
q=K['WAITW']
while q<K['NEVERW']:
    M.add(tick(),q,.10)
    rate=.5 if q<K['DAYSW'] else max(.045,.5*np.exp(-(q-K['DAYSW'])*1.4)); q+=rate
M.add(whoosh(1.2),K['DAYSW'],.08); M.add(wind(1.6),K['SEASW'],.2); M.add(whisper_s(1.6),K['YEARSW'],.07)
M.add(slam(),K['NEVERW']-.05,.28); M.add(boom(50),K['NEVERW'],.2); M.add(slam(),K['CWAITW']-.08,.3)
# ---- D climbs ----
brk=K['BRK']; done=set()
for e in K['EV']:
    j=e['j']
    if e['tp'] is not None and j not in done:
        done.add(j); fast=e['tp']>K['RECL1']
        if not fast or j%2==0: M.add(scrape(.25 if fast else .4),brk[str(j)]-.05,.10 if fast else .22)
        M.add(clack(1.0+.02*(j%5)),brk[str(j)]+(.05 if fast else .25),.12 if fast else .3)
    M.add(step(),e['ts']+e['d']*.9,.08 if e['ts']>K['RECL1'] else .2)
M.add(slam(),K['ONEBW']-.05,.22); M.add(slam(),K['P1']-.05,.18)
M.add(rain(K['TOPL']-K['RAINW']),K['RAINW']-.2,.5); M.add(wind(K['TOPL']-K['RAINW']),K['RAINW'],.25)
M.add(whoosh(.6),K['FALLT']+.1,.2); M.add(punch(),K['LANDF'],.6); M.add(boom(40),K['LANDF'],.5); M.add(slam(),K['FALLT']+.05,.22)
M.add(riser(.8),K['UPT'],.06); M.add(slam(),K['UPT'],.25); M.add(whoosh(1.0),K['RECL0'],.12)
# laugh -> silence
for i,(f0,sd) in enumerate([(210,1),(150,2),(270,3)]): M.add(laugh(f0,K['THENT']-K['LAUGHT']+.1,sd),K['LAUGHT']+i*.06,.22)
M.add(heart(),K['THENT']+.4,.35); M.add(heart(),K['THENT']+1.1,.35); M.add(slam(),K['SILW']-.1,.3)
# superhuman finish
M.add(riser(K['JUMPT']-ST[11]),ST[11],.08); M.add(whoosh(1.0),K['JUMPT'],.25)
M.add(slam(),K['TOPL'],.5); M.add(boom(35),K['TOPL'],.6); M.add(shatter(),K['TOPL'],.12)
M.add(choir([60,64,67,72],3.5),K['TOPL']+.05,.10)
for q,fr in enumerate([523,659,784,1046]): M.add(chime(fr),K['TOPL']+.2+q*.12,.05)
M.add(slam(),K['ABOVEW']-.05,.2)
# staircase cascade
for j in range(K['NT']):
    t0=K['STAIRW']-.55+(K['NT']-1-j)*.05+.15
    if j%2==0: M.add(clack(.8+.6*(1-j/K['NT'])),t0,.10)
M.add(riser(1.5),K['STAIRW']-1.5,.06); M.add(slam(),K['STAIRW']-.08,.3); M.add(boom(45),K['STAIRW'],.3)
M.add(chime(784),K['EVERYW'],.05); M.add(chime(1046),K['EVERYW']+.15,.05)
# ---- point + end card ----
M.add(whoosh(.5),ST[13]-.2,.12); M.add(boom(60),ST[13],.2)
for q in range(4): M.add(chime([392,494,587,784][q]),K['SAMEW']+q*.18,.04)
M.add(slam(),K['CHOICEW']-.45,.32); M.add(boom(48),K['CHOICEW']-.45,.25)
M.add(slam(),K['WHICH'],.28)
for q,t0 in enumerate(K['LETW']): M.add(chime([523,659,784,1046][q]),t0,.05)
M.add(ding(1320),K['COMM'],.05); M.add(chime(1046),K['END']+.05,.04)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
