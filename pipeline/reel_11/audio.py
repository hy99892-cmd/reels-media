import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def bell():
    n=int(1.8*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*fr*tt)*np.exp(-tt*dk)/(j+1) for j,(fr,dk) in enumerate([(1568,2.5),(2350,3.5),(3136,5)]))
def coin_s():
    n=int(.25*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*4200*tt)+np.sin(2*np.pi*5600*tt))*np.exp(-tt*25)*.4
def sand(length):
    n=int(length*SR); b,a=ss.butter(2,[3000/(SR/2),9000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*.25*env(.3,.3,length)
# mysterious waltz-like intro: music box + low pad
mb=[(0,76),(.5,79),(1,83),(1.5,81),(2,79),(2.5,76),(3,74),(3.5,76)]
for rep in range(2):
    for o,m in mb: M.add(ding(f(m))*.5,0.3+rep*4+o,.10)
for i in range(4): M.add(pad([[57,60,64],[53,57,60],[52,55,59],[57,60,64]][i],2.6),i*2.2,.2)
for x in np.arange(0.3,ST[2],1.0): M.add(tick(),x,.12)
M.add(bell(),ST[1]+2.6,.25)
# deal: sand + coins + happy shimmer
M.add(sand(3),ST[2]+.3,.4)
for j in range(18): M.add(coin_s(),ST[3]+1.0+j*.07,.25)
ostinato(M,ST[3],ST[5]-ST[3],[57,64,60,64],bpm=120,gain=.07,bright=.5)
M.add(riser(1.6),ST[4]+.5,.2); M.add(boom(70),ST[4]+2.2,.5)
# years later: rain + sad strings + heartbeat
M.add(rain(ST[7]-ST[5]),ST[5],.25); M.add(bell(),ST[5]+.2,.2)
for i in range(4): M.add(pad([[45,48,52],[41,45,48],[43,47,50],[45,48,52]][i],2.6),ST[5]+i*2.4,.22)
for j in range(30): M.add(coin_s(),ST[6]+.3+j*.05,.22)
for x in np.arange(ST[7],ST[10],0.8): M.add(heart(),x,.25)
M.add(boom(50),ST[9]+.6,.8); M.add(taiko(),ST[9]+.6,.6)
# you: phone - epic build
ostinato(M,ST[10],T-ST[10]-1.2,[45,48,52,57],bpm=130,gain=.1,bright=.6); drums(M,ST[10],ST[12]-ST[10],bpm=130,level=.8,intensity=2)
M.add(sand(ST[12]-ST[10]),ST[10],.3)
for x in np.arange(ST[10],ST[12],0.46): M.add(tick(),x,.15)
M.add(boom(110),ST[11],.6); M.add(riser(1.4),ST[12]-1.4,.3); M.add(taiko(),ST[12],.8)
for j,m in enumerate([69,72,76,81,76]): M.add(piano(m),ST[12]+.2+j*.45,.15)
finalize(M,'.',T-1.2)
