import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def bell():
    n=int(3.5*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*fr*tt)*np.exp(-tt*dk)/(j+1) for j,(fr,dk) in enumerate([(220,0.8),(440,1.2),(554,1.6),(880,2.2),(1320,3)]))
def dig():
    n=int(.2*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[200/(SR/2),2000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*25)
def gearclk():
    n=int(.08*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*1800*tt)+np.random.randn(n)*.3)*np.exp(-tt*60)*.5
# adventure-mystery theme: plucked ostinato + pads, building
ostinato(M,0.2,ST[4]-0.2,[57,64,60,64,57,65,60,65],bpm=110,gain=.07,bright=.6)
prog=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[40,47,52,55]]
for i in range(int(ST[6]/2.2)+1): M.add(pad(prog[i%4],2.6),i*2.2,.17)
M.add(boom(80),0.3,.4); M.add(ding(1320)*.4,ST[1]+.2,.15)
for x in np.arange(ST[1],ST[2],0.5): M.add(tick(),x,.12)
for j in range(12): M.add(whoosh(.25),ST[2]+j*.33,.06)
M.add(riser(1.2),ST[4]-.8,.2); M.add(taiko(),ST[4]+1.2,.5)
# night: climb with drums
ostinato(M,ST[6],ST[9]-ST[6],[45,48,52,48],bpm=120,gain=.08,bright=.4); drums(M,ST[6],ST[7]-ST[6],bpm=120,level=.6,intensity=2)
for i in range(3): M.add(pad([45,48,52],2.6),ST[7]+i*2.2,.2)
M.add(boom(60),ST[8],.5)
for x in np.arange(ST[7],ST[9],0.8): M.add(heart(),x,.2)
for j in range(8): M.add(dig(),ST[9]+.2+j*.22,.35)
M.add(riser(1.2),ST[9]+.6,.25); M.add(ding(1980)*.6,ST[9]+1.8,.25); M.add(boom(100),ST[9]+1.8,.5)
# put back: gears start, epic build to midnight bell
for x in np.arange(ST[10]+2,ST[11],0.12): M.add(gearclk(),x,.2)
drums(M,ST[10],ST[11]-ST[10],bpm=130,level=.8,intensity=3); ostinato(M,ST[10],ST[11]-ST[10],[57,60,64,69],bpm=130,gain=.1,bright=.8)
M.add(riser(1.6),ST[11]-1.6,.3)
for j in range(3): M.add(bell(),ST[11]+.6+j*1.1,.5)
M.add(boom(110),ST[11]+.6,.8); M.add(taiko(),ST[11]+.6,.7)
prog3=[[48,55,60,64,67],[53,57,60,65],[55,59,62,67]]
for i in range(3): M.add(pad(prog3[i],2.4,bright=1),ST[12]+i*1.6,.25)
M.add(whisper_s(1.6),ST[12]+2.4,.45)
M.add(taiko(),ST[13],.6); M.add(pad([45,52,57,60],2.4),ST[13],.2)
finalize(M,'.',T-1.2)
