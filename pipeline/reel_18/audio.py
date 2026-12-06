import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def thud(): n=int(.5*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(70-30*tt)*tt)*np.exp(-tt*8)
def slamdoor(): n=int(.7*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*(55-20*tt)*tt)*np.exp(-tt*9)+np.random.RandomState(3).randn(n)*np.exp(-tt*30)*.5)
def flip(fr=900): n=int(.08*SR); tt=np.arange(n)/SR; return np.random.RandomState(int(fr)).randn(n)*np.exp(-tt*60)*.4+np.sin(2*np.pi*fr*tt)*np.exp(-tt*40)*.3
# hook: counter spinning 365 -> 26, then a red hit
for x in np.arange(ST[0]+.05,ST[0]+1.3,.05): M.add(flip(700+x*300),x,.25)
M.add(boom(50),ST[0]+1.3,.8); M.add(taiko(),ST[0]+1.3,.8); M.add(whoosh(.6),ST[0]+1.55,.2)
# hallway: heartbeat + dark pad + steps
for x in np.arange(ST[1],ST[3],.9): M.add(heart(),x,.3)
for i in range(4): M.add(pad([[45,52,57,60],[41,48,53,57],[43,50,55,59],[45,52,57,64]][i],2.4,bright=.5),ST[1]+i*2.3,.16)
for x in np.arange(ST[1]+.3,ST[3],.55): M.add(tick(),x,.12)
# three door scenes: slam card hit, door creak/whoosh, counter flips, build
ostinato(M,ST[3],ST[6]-ST[3],[45,48,52,48],bpm=110,gain=.06,bright=.5)
for n,i in enumerate((3,4,5)):
    M.add(boom(70+n*10),ST[i],.6); M.add(whoosh(.6),ST[i]+.5,.3); M.add(riser(.5),ST[i]-.5,.2)
    for x in np.arange(ST[i]+.6,ST[i]+3.2,.4): M.add(flip(1100-n*120),x,.18)
drums(M,ST[4],ST[6]-ST[4],bpm=110,level=.5,intensity=1)
# drain: clock ticks speeding, calendar pages
for j,x in enumerate(np.arange(ST[6],ST[7],.3)): M.add(tick(),x,.25); M.add(flip(800+j*30),x+.15,.12)
M.add(pad([38,45,50,53],ST[7]-ST[6]),ST[6],.22); M.add(riser(1.2),ST[7]-1.0,.3)
# slam slam slam
for d in range(3): M.add(slamdoor(),ST[7]+.5+d*.55,.9); M.add(taiko(),ST[7]+.5+d*.55,.6)
M.add(riser(1.4),ST[8]-1.4,.4)
# run: big drop
M.add(boom(110),ST[8],.9); M.add(taiko(),ST[8],.9)
drums(M,ST[8],T-ST[8]-2.5,bpm=132,level=1.0,intensity=3); ostinato(M,ST[8],T-ST[8]-2.5,[57,64,69,64,60,67,72,67],bpm=132,gain=.1,bright=.9); sub(M,ST[8],T-ST[8]-2.5,33,.2)
for i in range(5): M.add(pad([[57,64,69,72],[53,60,65,69],[55,62,67,71],[57,64,69,73],[57,64,69,76]][i],2.4,bright=.9),ST[8]+i*2.2,.2)
M.add(whoosh(1.4),ST[9]+1.2,.4); M.add(boom(90),ST[9]+1.3,.6)
M.add(boom(120),ST[10],.8); M.add(taiko(),ST[10],.9)
for j,m in enumerate([69,72,76,81]): M.add(piano(m),T-3.6+j*.4,.15)
finalize(M,'.',T-1.2)
