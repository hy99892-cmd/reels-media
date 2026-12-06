import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def proj(ln):  # film projector clatter
    n=int(ln*SR); tt=np.arange(n)/SR; return (np.random.RandomState(2).randn(n)*.25)*(np.sin(2*np.pi*24*tt)>.6)
def music_box(m): n=int(1.4*SR); tt=np.arange(n)/SR; fr=f(m); return (np.sin(2*np.pi*fr*tt)+.3*np.sin(2*np.pi*fr*3*tt))*np.exp(-tt*4)*.5
def honk(): n=int(.35*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*420*tt))*.2*np.exp(-tt*3)
def jetsnd(ln): n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[200/(SR/2),2500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.RandomState(4).randn(n))*np.sin(np.pi*tt/ln)**2*1.5
# 1926: projector + old music box waltz
M.add(proj(5.6),0,.35)
for j,m in enumerate([67,71,74,71,72,76,74,71,67,69,71,67]): M.add(music_box(m),.3+j*.42,.25)
# time-lapse: clock ticks accelerate into a riser
x=ST[0]+3.0; d=.3
while x<ST[1]-.2: M.add(tick(),x,.25); x+=d; d=max(.05,d*.86)
M.add(riser(2.6),ST[1]-2.6,.4); M.add(boom(100),ST[1],.9); M.add(shatter(),ST[1],.2)
# modern city: wide pad + pulse
for i in range(5): M.add(pad([[57,64,69,72],[53,60,65,69],[55,62,67,71],[52,59,64,67],[57,64,69,76]][i],3.2,bright=.8),ST[1]+i*3,.16)
ostinato(M,ST[1],ST[4]-ST[1],[57,64,69,64,60,67,72,67],bpm=112,gain=.06,bright=.6)
for j in range(4): M.add(whoosh(.8),ST[2]+j*1.4,.2)
M.add(honk(),ST[2]+.9,.2); M.add(jetsnd(3),ST[2]+2.3,.25)
M.add(ding(1500),ST[3]+3.0,.3); M.add(ding(1900),ST[3]+3.2,.25)
# glass box + galaxy: shimmering
for x in np.arange(ST[4],ST[6],.18): M.add(ding(1800+(int(x*7)%5)*220),x,.04)
M.add(riser(2),ST[5]-1,.25); M.add(boom(70),ST[5],.5)
# cried: piano, then the dark turn
for j,m in enumerate([69,67,64,62]): M.add(piano(m),ST[6]+j*.6,.18)
drums(M,ST[7],ST[8]-ST[7],bpm=100,level=.5,intensity=1)
for x in np.arange(ST[7],ST[8],.5): M.add(tick(),x,.12)
M.add(pad([38,45,50,53],ST[10]-ST[8]),ST[8],.22); M.add(boom(50),ST[8]+2.1,.6)
for x in np.arange(ST[9],ST[10],.85): M.add(heart(),x,.4)
# crown: big lift
M.add(riser(1.6),ST[10]-.4,.4); M.add(boom(110),ST[10]+1.9,.9); M.add(taiko(),ST[10]+1.9,.9)
drums(M,ST[10]+1.9,T-ST[10]-3,bpm=128,level=1,intensity=3); ostinato(M,ST[10]+1.9,T-ST[10]-3,[57,64,69,64,60,67,72,67],bpm=128,gain=.1,bright=.9); sub(M,ST[10]+1.9,T-ST[10]-3,33,.2)
for i in range(3): M.add(pad([[57,64,69,72],[53,60,65,69],[57,64,69,76]][i],2.2,bright=.9),ST[10]+1.9+i*2,.2)
for j,m in enumerate([69,72,76,81]): M.add(piano(m),T-3.4+j*.4,.15)
finalize(M,'.',T-1.2)
