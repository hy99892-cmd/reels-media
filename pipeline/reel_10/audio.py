import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def step(g2=1):
    n=int(.18*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[150/(SR/2),1200/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*28)*g2
def wind(length):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[200/(SR/2),900/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*(0.5+0.5*np.sin(2*np.pi*.15*tt))*env(1,1,length)
def drone(length,notes):
    n=int(length*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f(m)*tt*(1+.0015*j)) for j,m in enumerate(notes))*env(1.5,1.5,length)/len(notes)
def sting():
    n=int(2.5*SR); tt=np.arange(n)/SR; s=sum(np.sin(2*np.pi*f(m)*tt) for m in (60,61,66,67))*np.exp(-tt*1.2)/4; b,a=ss.butter(2,4000/(SR/2)); return ss.lfilter(b,a,s+np.random.randn(n)*.2*np.exp(-tt*3))
M.add(wind(T),0,.22); M.add(drone(ST[5],(33,40,44)),0,.22)
# his steps (walking until 5 + .6)
x=0.4
while x<ST[5]+.6: M.add(step(),x,.22); x+=0.62
# follower steps (night, slightly offset, quieter -> louder)
x=ST[3]+.3
while x<ST[5]+.6: M.add(step(.8),x+.31,.08+.12*(x-ST[3])/(ST[5]-ST[3])); x+=0.62
ostinato(M,ST[3],ST[5]-ST[3],[45,46,45,48],bpm=90,gain=.06,bright=.2)
for x in np.arange(ST[3],ST[5]+.6,0.85): M.add(heart(),x,.25)
# steps stop -> silence
M.add(riser(1.6),ST[5]-1.0,.12)
for x in np.arange(ST[6],ST[7],1.0): M.add(heart(),x,.3)
# turn: whoosh, mask reveal: sting + boom + taiko
M.add(whoosh(.5),ST[7],.4)
M.add(sting(),ST[8]+.1,.5); M.add(boom(50),ST[8]+.1,.8); M.add(taiko(),ST[8]+.1,.6)
M.add(drone(T-ST[8],(33,39,45)),ST[8],.3); M.add(whisper_s(1.5),ST[9]+.3,.35)
for x in np.arange(ST[9],T-1,1.0): M.add(taiko()*.5,x,.25)
finalize(M,'.',T-1.2)
