import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); T=tl['total']; M=Mix(T); K=json.load(open('kt.json')); CUT=K['CUT']
rs=np.random.RandomState(52)
def bp_(lo,hi,x):
    b,a=ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return ss.lfilter(b,a,x)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def rustle(L=.5):
    n=int(L*SR); return bp_(1500,7000,rs.randn(n))*(rs.rand(n//300+1).repeat(300)[:n]>.45)*env(.02,.15,L)*.7
def crumple(): return rustle(.6)*1.4
def step():
    n=int(.25*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,380/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*40)*2+np.sin(2*np.pi*90*tt)*np.exp(-tt*30)*.6
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def buzz(L=.35):
    n=int(L*SR); tt=np.arange(n)/SR; return ss.sawtooth(2*np.pi*150*tt)*(np.sin(2*np.pi*22*tt)>0)*env(.01,.05,L)*.35
def ringback():
    n=int(1.6*SR); tt=np.arange(n)/SR; s=(np.sin(2*np.pi*440*tt)+np.sin(2*np.pi*480*tt))*.3*((tt%1.6)<1.0)*env(.02,.1,1.6); return s
def thunder(L=2.5):
    n=int(L*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,160/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*1.6)*3
print(score(M,5203,'tender',.8,0,K['TENW']-.2))
print(score(M,5219,'tender',.85,K['TENW']-.3,T-K['TENW']+.3))
# hook
M.add(rustle(.5),0.02,.5); M.add(slam(),K['SAME']-.05,.4); M.add(boom(52),K['SAME']-.05,.35); M.add(slam(),K['TWO']-.05,.45); M.add(boom(48),K['TWO']-.05,.4)
M.add(slam(),K['COMM1']-.1,.22); M.add(ding(1320),K['LEFT1']-.1,.06); M.add(ding(1568),K['LEFT1']+.15,.06)
# walk home
M.add(whoosh(.35),CUT[0]-.15,.3)
for q in range(5): M.add(step(),CUT[0]+.2+q*.48,.25)
M.add(slam(),K['SIXTY'],.45); M.add(boom(45),K['SIXTY'],.45); M.add(rustle(.4),K['SIXTY']-.1,.4)
# left: explodes
M.add(whoosh(.3),CUT[2]-.15,.25); M.add(rustle(.5),K['SEES']-1.1,.35); M.add(heart(),K['SEES']+.1,.35); M.add(heart(),K['SEES']+.9,.4)
M.add(boom(38),K['EXPL'],.9); M.add(punch(),K['EXPL'],.7); M.add(slam(),K['EXPL'],.5); M.add(crumple(),K['EXPL']+.1,.5)
# right: puts it down, sits
M.add(rustle(.4),K['PUTS'],.35); M.add(step(),K['DOWNW']+.5,.2); M.add(step(),K['DOWNW']+.9,.2); M.add(whoosh(.4),K['SITS'],.15)
for q,fr in enumerate([523,659,784]): M.add(chime(fr),K['SITS']+.35+q*.12,.06)
M.add(slam(),K['SITS']+.25,.25)
# night, hide, bring
M.add(whoosh(.35),CUT[4]-.15,.25); M.add(rustle(.6),K['HIDEW'],.45); M.add(slam(),K['HIDEW']-.05,.35)
for q in range(6): M.add(step(),CUT[6]+.1+q*.22,.25)
M.add(slam(),K['BRINGW']-.05,.3); M.add(punch(),K['DADW'],.4); M.add(chime(784),K['DADW'],.08); M.add(chime(1046),K['DADW']+.1,.07)
# ten years later
M.add(riser(1.2),CUT[7]-.6,.18); M.add(whoosh(1.2),CUT[7],.4); M.add(slam(),K['TENW']-.05,.45); M.add(boom(40),K['TENW']-.05,.4)
M.add(rain(T-CUT[8]-3.5),CUT[7]+.8,.16); M.add(thunder(),CUT[8]+.1,.35)
M.add(rustle(.5),CUT[8]+.4,.35); M.add(slam(),K['REJW'],.5); M.add(punch(),K['REJW'],.45)
M.add(buzz(.35),K['PHONESW'],.4); M.add(buzz(.35),K['PHONESW']+.6,.3); M.add(slam(),K['DADSCR'],.4)
M.add(rustle(.3),K['PUTW']+.4,.25)
for q in range(4): M.add(step(),K['POCKW']+.2+q*.5,.16)
M.add(ding(1700),K['CALLW']-.1,.08); M.add(ringback(),K['CALLW']+.1,.12); M.add(slam(),K['CALLW']-.05,.3)
for q,fr in enumerate([523,659,784,1046]): M.add(chime(fr),K['LETSW']+q*.14,.07)
M.add(whoosh(.6),K['FORGW'],.25); M.add(slam(),K['VOICEW']-.2,.4); M.add(boom(42),K['VOICEW']-.2,.35)
M.add(ding(1320),K['WHICH2']-.2,.06); M.add(slam(),K['LEFT2']-.1,.3); M.add(ding(1320),K['END']+.05,.05)
pk=np.max(np.abs(M.m)); C=.62*pk; M.m=np.tanh(M.m/C)*C
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
