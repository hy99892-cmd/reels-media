import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def crowd(ln, roar=0):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[250/(SR/2),2500/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n))
    return x*(.5+.25*np.sin(tt*1.3)+.15*np.sin(tt*3.1))*(.35+roar)
def whistle(ln=.6):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=2900+120*np.sin(2*np.pi*30*tt); s=np.sin(2*np.pi*np.cumsum(fr)/SR); return s*np.minimum(1,tt/.02)*np.minimum(1,(ln-tt)/.05)*.5
def thump(): n=int(.25*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(120-60*tt)*tt)*np.exp(-tt*25)*.9
def bark(): n=int(.22*SR); tt=np.arange(n)/SR; f0=520-300*tt; return np.sign(np.sin(2*np.pi*np.cumsum(f0)/SR))*np.exp(-tt*14)*.25
print(score(M, 3808, 'tender', .8, 0, ST[4]))
print(score(M, 3818, 'dark', .75, ST[4], ST[8]-ST[4]))
print(score(M, 3828, 'epic', .95, ST[8], T-ST[8]))
M.add(crowd(ST[2]),0,.22); M.add(whistle(1.0),.2,.3); M.add(whistle(.5),1.5,.25)
M.add(crowd(ST[2]-ST[1]),ST[1],.08)
M.add(bark(),ST[2]+4.4,.4); M.add(bark(),ST[2]+4.7,.4)
for j in range(6): M.add(thump(),ST[4]+j*1.11+.55,.5)
M.add(thump(),ST[5]+.05,.4); M.add(whoosh(.5),ST[6]+1.0,.25); M.add(ding(1500),ST[6]+2.0,.15)
M.add(whoosh(.8),ST[7]+2.2,.2)
M.add(crowd(ST[10]-ST[8]),ST[8],.18); 
for x in np.arange(ST[8],ST[8]+1.5,.5): M.add(tick(),x,.15)
M.add(heart(),ST[8]+2.0,.4); M.add(heart(),ST[8]+2.9,.4)
M.add(riser(2.0),ST[9]+.3,.18); M.add(thump(),ST[9]+3.1,.9); M.add(boom(70),ST[9]+3.1,.5); M.add(whoosh(1.0),ST[9]+3.15,.35)
M.add(punch(),ST[10]+.45,.4); M.add(boom(50),ST[10]+.45,.55); M.add(crowd(T-ST[10]-.4,1.2),ST[10]+.45,.4); M.add(whistle(1.2),ST[10]+1.2,.25)
M.add(bark(),ST[11]+2.2,.45); M.add(bark(),ST[11]+2.5,.45)
M.add(ding(1600),ST[12]+3.0,.15)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
