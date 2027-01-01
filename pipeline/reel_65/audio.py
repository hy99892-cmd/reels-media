import sys; sys.path.insert(0,'/home/claude/toolsA')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); T=tl['total']; M=Mix(T)
EV=json.load(open('events.json'))   # python3 r65.py events
rs=np.random.RandomState(65)
def bp(x,lo,hi): return ss.lfilter(*ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'),x)
def lp_(x,hi): return ss.lfilter(*ss.butter(2,hi/(SR/2)),x)
def rattle(L=.5):  # stones knocking together
    n=int(L*SR); tt=np.arange(n)/SR; x=np.zeros(n)
    for k in range(14):
        i=int(rs.rand()*n*.8); m=int(.03*SR); tk=np.arange(m)/SR; x[i:i+m]+=np.sin(2*np.pi*(700+rs.rand()*900)*tk)*np.exp(-tk*90)*(1-i/n)
    return x
def splash_s():
    n=int(1.4*SR); tt=np.arange(n)/SR; nz=rs.randn(n)
    return lp_(nz,3500)*np.exp(-tt*3.2)*np.minimum(1,tt/.01)*.8+bp(rs.randn(n),2000,8000)*np.exp(-tt*6)*.4+np.sin(2*np.pi*48*tt)*np.exp(-tt*5)
def crackle(L=1.4):
    n=int(L*SR); tt=np.arange(n)/SR; x=(rs.rand(n)>.993)*rs.randn(n); return bp(x,1500,9000)*3*np.exp(-tt*1.6)
def bang():
    n=int(.6*SR); tt=np.arange(n)/SR; return (bp(rs.randn(n),60,2500)*np.exp(-tt*9)+np.sin(2*np.pi*55*tt)*np.exp(-tt*6))
MID=EV['MID']
print(score(M, 6501, 'tender', .8, 0, MID+.3))
print(score(M, 6507, 'epic', .85, MID-.4, T-MID+.4))
# hook: the sack slams down
M.add(whoosh(.45),0,.15); M.add(boom(45),EV['TI'],.6); M.add(punch(),EV['TI'],.3); M.add(rattle(.6),EV['TI']+.02,.35)
for i in range(8): M.add(ding(1500+i*60),EV['COMM1']+.2+i*.12,.03)
M.add(whoosh(.4),EV['T2']-.3,.12)
M.add(boom(60),EV['TWOW'],.2); M.add(boom(55),EV['EVW'],.25); M.add(rattle(.4),EV['EVW'],.2)
for w in EV['SW']: M.add(punch(),w,.12); M.add(rattle(.25),w,.15); M.add(boom(70),w,.1)
M.add(rattle(.6),EV['OFFER']+.1,.2); M.add(ding(990),EV['TAKEW']-.1,.04)
M.add(whoosh(.5),EV['OPENW'],.08); M.add(rattle(.35),EV['OPENW']+.2,.15)
M.add(ding(1760),EV['STONEW'],.08); M.add(ding(2200),EV['STONEW']+.12,.06)
M.add(riser(.9),EV['LESW']-.9,.06); M.add(boom(50),EV['LESW'],.35); M.add(ding(1320),EV['LESW'],.07); M.add(ding(1980),EV['LESW']+.1,.06)
M.add(whoosh(.4),EV['BACKW'],.08); M.add(rattle(.4),EV['BACKW']+.2,.15)
for c in EV['CD']: M.add(tick(),c,.45); M.add(boom(70),c,.15)
M.add(riser(1.3),EV['CD'][0]-.2,.08)
M.add(boom(38),MID,.6); M.add(punch(),MID,.25)
for f in EV['FW']: M.add(whoosh(.5),f-.6,.05); M.add(bang(),f,.26); M.add(crackle(),f+.1,.16)
M.add(whoosh(.7),EV['GOW'],.15); M.add(splash_s(),EV['SPLASH'],.55); M.add(boom(40),EV['SPLASH'],.3)
for i in range(7): M.add(ding(1320*2**(i/6)),EV['DISS']+.15+i*.16,.035)
M.add(heart(),EV['CARRYW']-.1,.2); M.add(boom(55),EV['LEAVEW'],.2)
M.add(whoosh(.4),EV['T12'],.1); M.add(ding(1320),EV['END']-.6,.05)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
