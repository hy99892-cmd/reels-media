import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def rumble(length):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,120/(SR/2)); return ss.lfilter(b,a,np.random.randn(n))*4*env(.8,.8,length)
def engine(length):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[80/(SR/2),2500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*.8*env(.05,.8,length)
# hook: silence + heartbeat, red hit on "you"
M.add(heart(),.2,.4); M.add(boom(50),ST[0]+1.35,.9); M.add(taiko(),ST[0]+1.35,.6)
# space: deep drone + rumble of the hole
M.add(rumble(ST[7]-ST[1]),ST[1],.35); sub(M,ST[1],ST[7]-ST[1],28,.22)
for i in range(6): M.add(pad([[40,47,52],[38,45,50],[36,43,48],[38,45,50],[40,47,52],[36,43,48]][i],3.2),ST[1]+i*2.7,.22)
M.add(whoosh(1.2),ST[1],.4)
for x in np.arange(ST[2],ST[3],.6): M.add(tick(),x,.12)
for j in range(3): M.add(taiko(),ST[3]+.3+j*1.2,.45)
ostinato(M,ST[4],ST[7]-ST[4],[40,43,47,43],bpm=118,gain=.07,bright=.4)
for j in range(3): M.add(ding(1200+j*300),ST[5]+.1+j*.7,.12)
drums(M,ST[6],ST[7]-ST[6],bpm=118,level=.6,intensity=2); M.add(riser(2.5),ST[7]-2.5,.3)
# edge: silence-ish, high glassy tones, mirror hit
M.add(boom(40),ST[7],.6)
for j,m in enumerate([76,79,83]): M.add(piano(m,3),ST[7]+.3+j*.8,.18)
M.add(shatter(),ST[8],.2); M.add(boom(70),ST[8],.7)
for x in np.arange(ST[9],ST[10],.75): M.add(heart(),x,.3)
# let go + ignite: big drop, epic to the end
M.add(whoosh(1.0),ST[10]+.2,.4); M.add(riser(1.5),ST[10]+.15,.35)
M.add(boom(110),ST[10]+1.65,1.0); M.add(taiko(),ST[10]+1.65,.9); M.add(engine(T-ST[10]-2.5),ST[10]+1.65,.25)
ostinato(M,ST[10]+1.65,T-ST[10]-2.8,[45,52,57,52,48,52],bpm=128,gain=.1,bright=.7)
drums(M,ST[10]+1.65,ST[13]-ST[10]-1.65,bpm=128,level=.9,intensity=3); sub(M,ST[10]+1.65,ST[13]-ST[10]-1.65,33,.25)
for i in range(4): M.add(pad([[57,61,64,69],[54,57,61,66],[50,54,57,62],[52,56,59,64]][i],2.6,bright=.5),ST[10]+1.65+i*2.2,.22)
M.add(taiko(),ST[11],.7); M.add(boom(90),ST[12],.6); M.add(taiko(),ST[13],.8)
for j,m in enumerate([69,73,76,81,76]): M.add(piano(m),ST[13]+.2+j*.45,.15)
finalize(M,'.',T-1.2)
