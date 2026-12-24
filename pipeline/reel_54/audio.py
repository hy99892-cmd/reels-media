import sys; sys.path.insert(0,'/home/claude/tools54')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); T=tl['total']; M=Mix(T); K=json.load(open('kt.json')); CUT=K['CUT']
rs=np.random.RandomState(54)
def bp_(lo,hi,x):
    b,a=ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return ss.lfilter(b,a,x)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def tap():
    n=int(.06*SR); tt=np.arange(n)/SR; return bp_(2000,6000,rs.randn(n))*np.exp(-tt*120)*.8
def knock():
    n=int(.3*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,250/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*35)*3+np.sin(2*np.pi*110*tt)*np.exp(-tt*25)*.8
def step():
    n=int(.25*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,380/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*40)*2+np.sin(2*np.pi*90*tt)*np.exp(-tt*30)*.6
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def buzz(L=.35):
    n=int(L*SR); tt=np.arange(n)/SR; return ss.sawtooth(2*np.pi*150*tt)*(np.sin(2*np.pi*22*tt)>0)*env(.01,.05,L)*.35
def pop(fr=900):
    n=int(.15*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*fr*tt*(1+tt*4))*np.exp(-tt*30)
def tick():
    n=int(.04*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*3000*tt)*np.exp(-tt*150)
print(score(M,5401,'tender',.8,0,K['KNOCK']+.4))
print(score(M,5409,'tender',.85,K['KNOCK']+.2,T-K['KNOCK']-.2))
# hook: message notifications
M.add(pop(880),0.0,.25); M.add(pop(880),0.05,.2); M.add(slam(),0,.35); M.add(boom(50),0,.3)
M.add(slam(),K['TWOW']-.05,.3); M.add(ding(1320),K['COMM1']-.1,.06); M.add(ding(1568),K['LEFT1']-.1,.06)
# 2:14 clock ticks
for q in range(int((CUT[1]-CUT[0])/.5)): M.add(tick(),CUT[0]+.1+q*.5,.12)
M.add(slam(),K['TIME']-.05,.35); M.add(boom(46),K['TIME']-.05,.3)
# typing
for q in range(9): M.add(tap(),K['IMF2']-.35+q*.06,.3)
M.add(whoosh(.3),K['IMF2']+.55,.2); M.add(pop(1200),K['IMF2']+.6,.3); M.add(slam(),K['IMF2']+.55,.3)
# left thumbs up
M.add(buzz(.3),CUT[2]+.2,.25); M.add(pop(1000),K['THUMB'],.35); M.add(slam(),K['THUMB']-.05,.25)
# right stops
M.add(buzz(.3),CUT[3]+.2,.25); M.add(heart(),K['STOPS']+.1,.4); M.add(heart(),K['STOPS']+.9,.4); M.add(slam(),K['STOPS']-.05,.35)
# history scroll
M.add(whoosh(.8),K['NEVER']+.1,.2); M.add(slam(),K['NOTW']-.1,.35); M.add(boom(44),K['NOTW']-.1,.3)
# shoes and run
M.add(whoosh(.35),CUT[5]-.15,.25); M.add(slam(),K['SHOES']-.1,.4); M.add(punch(),K['SHOES'],.4)
for q in range(8): M.add(step(),CUT[6]+.05+q*.13,.25)
M.add(whoosh(.5),CUT[6],.25)
# knock
M.add(whoosh(.35),CUT[7]-.15,.2); M.add(knock(),K['KNOCK'],.8); M.add(knock(),K['KNOCK']+.3,.8); M.add(slam(),K['KNOCK']-.1,.25)
for q,fr in enumerate([523,659,784]): M.add(chime(fr),K['KNOCK']+.55+q*.12,.06)
# tea, sunrise
for q,fr in enumerate([523,659,784,1046]): M.add(chime(fr),K['SUN']-.2+q*.14,.06)
M.add(riser(1.5),K['SUN']-1.5,.12)
# morning
M.add(whoosh(.35),CUT[9]-.15,.2); M.add(pop(1000),K['THUMB9'],.25)
M.add(whoosh(.4),CUT[10]-.1,.2); M.add(chime(784),K['WARMW']-.2,.07); M.add(chime(1046),K['WARMW']-.1,.06)
M.add(slam(),K['WORDS']-.3,.25); M.add(slam(),K['YOU']-.3,.4); M.add(boom(42),K['YOU']-.3,.35)
M.add(ding(1320),K['WHICH2']-.2,.06); M.add(slam(),K['LEFT2']-.1,.3); M.add(ding(1320),K['END']+.05,.05)
pk=np.max(np.abs(M.m)); C=.62*pk; M.m=np.tanh(M.m/C)*C
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
