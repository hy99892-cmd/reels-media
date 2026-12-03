import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def growl(length=1.6):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[60/(SR/2),400/(SR/2)],'band')
    return ss.lfilter(b,a,np.random.randn(n))*(1+.5*np.sin(2*np.pi*7*tt))*env(.3,.6,length)*2
def flame(length):
    n=int(length*SR); b,a=ss.butter(2,[200/(SR/2),1500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*.15*env(.5,.5,length)
# dark opening: low drone + heartbeat
for i in range(5): M.add(pad([[38,45,50],[36,43,48],[38,45,50],[34,41,46],[38,45,50]][i],3.0),i*2.6,.25)
sub(M,0,ST[6],26,.25)
for x in np.arange(.3,ST[6],0.85): M.add(heart(),x,.32)
M.add(boom(60),.3,.5)
for j in (1,2): M.add(growl(),ST[j]+.4,.35); M.add(taiko(),ST[j]+.5,.6)
M.add(riser(1.2),ST[3]-.6,.25); M.add(boom(45),ST[3]+.6,.9); M.add(taiko(),ST[3]+.6,.8); M.add(growl(2.2),ST[3]+.6,.5)
for x in np.arange(ST[4],ST[4]+2.4,.6): M.add(taiko(),x,.4)
M.add(growl(2),ST[4]+.6,.4)
for x in np.arange(ST[5],ST[6],1.0): M.add(tick(),x,.15)
# raise hand: tension, single piano notes
for j,m in enumerate([62,65,69]): M.add(piano(m,3),ST[6]+.4+j*1.2,.2)
M.add(whoosh(.8),ST[7]+.1,.4)
M.add(flame(ST[10]-ST[8]),ST[8],.6); M.add(ding(1760),ST[8]+1.5,.15)
M.add(riser(2.0),ST[9]-2.0,.35); M.add(boom(80),ST[9]+.15,1.0); M.add(shatter(),ST[9]+.2,.35)
# the light: epic build to the end
for i in range(6): M.add(pad([[50,57,62,66],[47,54,59,62],[43,50,55,59],[45,52,57,61],[50,57,62,66],[43,50,55,62]][i],2.8,bright=.4),ST[10]+i*2.4,.25)
ostinato(M,ST[10],T-ST[10]-1.2,[50,57,62,57,54,57],bpm=126,gain=.09,bright=.6)
drums(M,ST[10]+1.4,ST[12]-ST[10]-1.4,bpm=126,level=.7,intensity=2)
M.add(taiko(),ST[11]+.2,.8)
for j in range(3): M.add(boom(70),ST[11]+.3+j*.55,.3)
drums(M,ST[12],ST[14]-ST[12],bpm=126,level=.9,intensity=3); sub(M,ST[12],ST[14]-ST[12],38,.25)
M.add(riser(1.4),ST[13]-1.4,.3); M.add(boom(100),ST[13],.7)
M.add(taiko(),ST[14],.8)
for j,m in enumerate([74,78,81,86,81]): M.add(piano(m),ST[14]+.2+j*.45,.15)
finalize(M,'.',T-1.2)
