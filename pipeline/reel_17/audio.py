import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def blip(fr=1200): n=int(.12*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*fr*tt)*np.exp(-tt*25)*.6
def countup(t0,ln,f0=600,f1=1600):
    for j,x in enumerate(np.arange(t0,t0+ln,.06)): M.add(blip(f0+(f1-f0)*j*.06/ln),x,.06)
# mysterious synth bed
ostinato(M,.3,ST[6]-.3,[57,64,67,64,60,64,67,72],bpm=96,gain=.06,bright=.5)
for i in range(int(ST[6]/2.5)+1): M.add(pad([[45,52,57,60],[48,55,60,64],[43,50,55,59],[41,48,53,57]][i%4],2.7,bright=.6),i*2.5,.14)
for j in range(5): countup(ST[0]+2.4+j*.3,.5)
for i,n in zip(range(1,6),[97,8,34,60,99]): M.add(whoosh(.5),ST[i],.18); countup(ST[i]+.3,.8,500,500+n*12); M.add(ding(900+n*14),ST[i]+1.1,.22)
M.add(boom(50),ST[2]+1.1,.3)
for x in np.arange(ST[5]+2.2,ST[6],.3): M.add(blip(1800),x,.05)
# mirror: drop to a heartbeat
for x in np.arange(ST[6]+.3,ST[8],.85): M.add(heart(),x,.3)
M.add(pad([38,45,50,53],ST[8]-ST[6]),ST[6],.2); M.add(boom(45),ST[7]+1.3,.5)
# raise it: rising count + epic finish
countup(ST[8]+.6,2.6,400,2000); M.add(riser(2.6),ST[8]+.4,.35); M.add(taiko(),ST[8]+3.2,.8); M.add(boom(110),ST[8]+3.2,.7)
drums(M,ST[8]+3.2,T-ST[8]-4.4,bpm=128,level=.9,intensity=3); ostinato(M,ST[8]+3.2,T-ST[8]-4.4,[57,64,69,64,60,67,72,67],bpm=128,gain=.09,bright=.9)
for i in range(3): M.add(pad([[57,64,69,72],[53,60,65,69],[55,62,67,71]][i],2.2,bright=.9),ST[8]+3.2+i*2,.2)
finalize(M,'.',T-1.2)
