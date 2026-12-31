import sys; sys.path.insert(0,'/home/claude/toolsA')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
EV=json.load(open('events.json'))   # python3 r63.py events
rs=np.random.RandomState(63)
def bp(x,lo,hi): return ss.lfilter(*ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'),x)
def tear(L=.35):  # paper rip: band noise with crackle grains
    n=int(L*SR); tt=np.arange(n)/SR; nz=bp(rs.randn(n),1200,7000); gr=(rs.rand(n)>.985)*rs.randn(n)*3
    return (nz*(.5+.5*np.abs(np.sin(tt*90)))+bp(gr,2000,9000))*np.minimum(1,tt/.01)*np.exp(-tt*5)
def flutter(L=.6):
    n=int(L*SR); tt=np.arange(n)/SR; return bp(rs.randn(n),400,3000)*(.5+.5*np.sin(tt*2*np.pi*18))*np.sin(np.pi*tt/L)*.6
def crackle(L=1.4):
    n=int(L*SR); tt=np.arange(n)/SR; x=(rs.rand(n)>.993)*rs.randn(n); return bp(x,1500,9000)*3*np.exp(-tt*1.6)
def bang():
    n=int(.6*SR); tt=np.arange(n)/SR; return (bp(rs.randn(n),60,2500)*np.exp(-tt*9)+np.sin(2*np.pi*55*tt)*np.exp(-tt*6))
MID=EV['MID']
print(score(M, 6301, 'tender', .8, 0, MID+.3))
print(score(M, 6307, 'epic', .85, MID-.4, T-MID+.4))
# hook: rip
M.add(tear(.5),.05,.35); M.add(tear(.3),EV['TI']-.05,.5); M.add(boom(55),EV['TI'],.45); M.add(punch(),EV['TI'],.25); M.add(whoosh(.5),EV['TI'],.15)
M.add(whoosh(.4),EV['T2']-.3,.1)
# torn pages (sampled) + arrivals
for j,tt in enumerate(EV['TEAR']):
    if tt<EV['T2']: continue
    g_= .25 if j<6 else .08
    M.add(tear(.25),tt,g_); 
    if j<6: M.add(flutter(.6),tt+.05,.12); M.add(ding(1760),tt+.85,.05); M.add(ding(1320),tt+.85,.05)
M.add(ding(1980),EV['PHONEW']+.2,.07); M.add(ding(1980),EV['PHONEW']+.5,.06)
M.add(ding(990),EV['SEEDW']+.2,.06)
for k in ['HUNW','D200W','D300W']: M.add(riser(.9),EV[k]-.9,.05); M.add(boom(60),EV[k],.3); M.add(punch(),EV[k],.15)
for k in range(8): M.add(ding(2200+k*40),EV['BRIGHTW']+k*.12,.03)
M.add(boom(45),EV['DIMW'],.25)
M.add(boom(40),EV['BROKEW'],.55); M.add(shatter(),EV['BROKEW'],.25); M.add(punch(),EV['BROKEW'],.25)
# countdown
for c in EV['CD']: M.add(tick(),c,.4); M.add(boom(70),c,.12)
M.add(riser(1.4),EV['CD'][0]-.3,.08)
M.add(boom(38),MID,.7); M.add(punch(),MID,.3); M.add(ding(1320),MID,.06)
for f in EV['FW']: M.add(whoosh(.5),f-.6,.06); M.add(bang(),f,.3); M.add(crackle(),f+.1,.18)
M.add(boom(55),EV['STORW'],.3)
M.add(whoosh(.4),EV['T11']-.3,.1); M.add(boom(60),EV['P365'],.3); M.add(punch(),EV['P365'],.15)
M.add(heart(),EV['YOURSW']-.1,.25)
M.add(whoosh(.4),EV['T13']-.2,.1); M.add(ding(1320),EV['END']-.6,.05)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
