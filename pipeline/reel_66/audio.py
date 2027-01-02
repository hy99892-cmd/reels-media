import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); T=tl['total']; M=Mix(T)
EV=json.load(open('events.json'))   # python3 r66.py events
rs=np.random.RandomState(66)
def lp_(x,hi): return ss.lfilter(*ss.butter(2,hi/(SR/2)),x)
def bp(x,lo,hi): return ss.lfilter(*ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'),x)
def rumble(L, a=.02, d=.6, crackle=1.0):   # rocket roar: low noise + crackle, attack a, release d
    n=int(L*SR); tt=np.arange(n)/SR; nz=rs.randn(n)
    x=lp_(nz,180)*3+bp(rs.randn(n),200,1400)*.6*crackle+np.sin(2*np.pi*38*tt)*.4
    cr=(rs.rand(n)>.995)*rs.randn(n); x+=bp(cr,800,5000)*2*crackle
    e=np.minimum(1,tt/a)*np.minimum(1,(L-tt)/d); return x*e
def sputter(L=.7):
    n=int(L*SR); tt=np.arange(n)/SR; x=lp_(rs.randn(n),400)*2; gate=(np.sin(2*np.pi*14*tt)>0)*1.0; return x*gate*np.exp(-tt*3)
print(score(M, 6601, 'epic', .8, 0, EV['T3']+.3))
print(score(M, 6607, 'tender', .7, EV['T3']-.2, EV['T5']-EV['T3']+.2))
print(score(M, 6613, 'epic', .85, EV['T5']-.3, T-EV['T5']+.3))
# hook ignition
M.add(whoosh(.4),0,.1); M.add(boom(40),EV['TI'],.7); M.add(punch(),EV['TI'],.3); M.add(rumble(EV['T2']-EV['TI'],.05,.8),EV['TI'],.35)
for i in range(8): M.add(ding(1500+i*60),EV['COMM1']+.15+i*.12,.03)
M.add(whoosh(.4),EV['T2']-.3,.12)
# real rocket: liftoff roar, separation
M.add(rumble(1.0,.6,.3,.3),EV['LIFT']-1.0,.15)
M.add(rumble(EV['SEP']-EV['LIFT']+.9,.2,.5),EV['LIFT']-.9,.4); M.add(boom(36),EV['LIFT'],.5)
M.add(boom(70),EV['EIGHTY'],.15); M.add(boom(60),EV['S168'],.2)
M.add(ding(990),EV['SEP'],.05); M.add(punch(),EV['SEP'],.15); M.add(rumble(EV['T3']-EV['SEP'],.3,.8,.3),EV['SEP']+.3,.12)
# hero: day one hops, ignition, shakes
for d in EV['DAY']: M.add(whoosh(.35),d+.25,.08); M.add(boom(80),d+.35,.12)
M.add(riser(.9),EV['IGN']-.5,.06); M.add(boom(38),EV['IGN']+.4,.5); M.add(rumble(EV['T4']-EV['IGN'],.3,.4),EV['IGN']+.3,.45)
M.add(punch(),EV['SHK'],.2); M.add(punch(),EV['LOUD'],.25)
M.add(sputter(),EV['STOPW']-.35,.25); M.add(sputter(),EV['STOPW']-.1,.2); M.add(boom(90),EV['STOPW']+.2,.12)
# break through
M.add(rumble(EV['CHG']-EV['T4']+.2,.05,.3),EV['T4'],.45); M.add(whoosh(1.2),EV['T4']+.2,.12)
M.add(riser(1.2),EV['CHG']-1.2,.08); M.add(boom(34),EV['CHG'],.6); M.add(ding(1320),EV['CHG'],.07); M.add(ding(1980),EV['CHG']+.1,.06)
# orbit: silence + soft chimes
M.add(whoosh(.5),EV['T5'],.08)
for i in range(5): M.add(ding(1320*2**(i/5)),EV['BAREW']+i*.18,.025)
M.add(heart(),EV['FUELW']-.1,.2); M.add(boom(55),EV['NEVERW'],.2)
M.add(whoosh(.4),EV['T13'],.1); M.add(ding(1320),EV['END']-.6,.05)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
