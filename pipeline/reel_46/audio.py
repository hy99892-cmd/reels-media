import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
EV=json.load(open('events.json'))   # python3 r46.py events
rs=np.random.RandomState(46)
def clang(fr=420, g=1.0, dec=3.0):  # anvil / metal link: inharmonic partials + click
    n=int(2.0*SR); tt=np.arange(n)/SR
    s=sum(a*np.sin(2*np.pi*fr*r*tt)*np.exp(-tt*dec*d) for r,a,d in [(1,1,1),(2.76,.6,1.6),(5.40,.4,2.4),(8.93,.25,3.5)])
    nz=ss.lfilter(*ss.butter(2,[2500/(SR/2),12000/(SR/2)],'band'),rs.randn(n))*np.exp(-tt*80)*.7
    return (s*.5+nz)*np.minimum(1,tt/.001)*g
def clink(fr=1800,g=1.0): return clang(fr,g,9.0)
def crack():
    n=int(.25*SR); tt=np.arange(n)/SR; nz=ss.lfilter(*ss.butter(2,[1500/(SR/2),9000/(SR/2)],'band'),rs.randn(n)); return nz*np.exp(-tt*40)
def powerdown(L=1.6):
    n=int(L*SR); tt=np.arange(n)/SR; f=420*np.exp(-tt*2.2)+40; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,tt/.05)*(1-tt/L)
F31=EV['F31']; LOCK=EV['LOCK']
print(score(M, 4611, 'tender', .8, 0, F31+.2))
print(score(M, 4617, 'epic', .85, F31-.6, T-F31+.6))
# hook: crack, crack, SNAP
M.add(crack(),.12,.25); M.add(crack(),.3,.35); M.add(clang(700,1,4),EV['TI'],.35); M.add(shatter(),EV['TI'],.25); M.add(boom(55),EV['TI'],.45); M.add(punch(),EV['TI'],.2)
for k in range(6): M.add(clink(1500+300*rs.rand(),.5),EV['TI']+.3+k*.12,.12)
M.add(whoosh(.4),ST[2]-.4,.1)
# forging
for i,f in enumerate(EV['FT']):
    if i==0: M.add(clang(380,1,2.2),f,.45); M.add(boom(70),f,.25)
    else: M.add(clang(380*2**((i%12)/24)+i*8,1,6),f,.13 if i<28 else .3)
M.add(riser(EV['D29']-EV['FT'][1]+.2),EV['FT'][1]-.2,.06); M.add(boom(48),EV['D29']+.05,.3)
# day 30, the skip
M.add(heart(),EV['THIRTYW'],.3); M.add(heart(),EV['THIRTYW']+.9,.25)
M.add(powerdown(EV['TD']-EV['DRAIN0']+.2),EV['DRAIN0'],.25); M.add(crack(),EV['TD']-.05,.4)
# the drop
M.add(whoosh(1.3),EV['TD'],.18)
for p in EV['pileLand']: M.add(clink(900+700*rs.rand(),.8),p,.12)
M.add(boom(40),EV['LAND'],.7); M.add(punch(),EV['LAND'],.35); M.add(shatter(),EV['LAND'],.12)
# fact
M.add(heart(),EV['RUINW']-.1,.25)
# link 31
M.add(riser(1.0),F31-1.0,.08); M.add(clang(330,1,1.6),F31,.5); M.add(boom(60),F31,.4)
# re-lock zip
for k in range(29): M.add(clink(1200+k*35,.9), LOCK+(EV['RISE']-LOCK)*((k+1)/29)**.7, .1)
M.add(riser(EV['SUMMIT']-LOCK),LOCK,.1); M.add(boom(50),LOCK,.3)
for k in range(10): M.add(clink(1500+k*90,.8),EV['RISE']+(EV['SUMMIT']-EV['RISE'])*(k+1)/10,.08)
M.add(boom(42),EV['SUMMIT'],.6); M.add(clang(260,1,1.2),EV['SUMMIT'],.3)
M.add(boom(55),EV['CHOICEW'],.3); M.add(punch(),EV['CHOICEW'],.2)
M.add(boom(50),EV['TWICE2'],.4); M.add(punch(),EV['TWICE2'],.3)
M.add(whoosh(.4),ST[13]-.3,.1); M.add(clang(700,1,4),ST[13]+.1,.12); M.add(ding(1320),EV['END']-.6,.05)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
