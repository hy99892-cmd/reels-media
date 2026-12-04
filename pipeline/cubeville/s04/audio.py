import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def pluck(m,ln=.3):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=f(m); return (np.sin(2*np.pi*fr*tt)+.4*np.sin(4*np.pi*fr*tt))*np.exp(-tt*10)
def sneeze(big=1.0):
    n=int((.9+big*.6)*SR); tt=np.arange(n)/SR; inh=np.sin(2*np.pi*np.cumsum(300+500*tt)/SR)*.0
    b,a=ss.butter(2,[400/(SR/2),5000/(SR/2)],'band'); burst=ss.lfilter(b,a,np.random.randn(n))*np.exp(-np.maximum(0,tt-.05)*6*(1/big))*(tt>.05)
    vow=np.sin(2*np.pi*np.cumsum(520-200*tt)/SR)*np.exp(-tt*5)*.6
    return (burst*.8+vow)*1.0
def inhale(ln):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[800/(SR/2),3000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*(tt/ln)**2*.6
def fwoosh(): n=int(.8*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,600/(SR/2)); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*4)*3
def crash(): n=int(1.2*SR); tt=np.arange(n)/SR; return (np.random.randn(n)*np.exp(-tt*5)*.6+np.sin(2*np.pi*55*tt)*np.exp(-tt*4))
# happy birthday-town bouncy theme
b=60/120; pat=[67,72,76,72,74,77,76,72,69,72,77,74,72,71,72,79]; x=.3; j=0
while x<ST[7]:
    M.add(pluck(pat[j%16]),x,.16); 
    if j%2==0: M.add(pluck(pat[j%16]-24,.4),x,.1)
    x+=b/2; j+=1
for i in range(int(ST[7]/2)+1): M.add(pad([[60,64,67],[57,60,64],[53,57,60],[55,59,62]][i%4],2.2,bright=.7),i*2,.1)
drums(M,.3,ST[3]+.5,bpm=120,level=.4,intensity=1)
M.add(whoosh(1.2),ST[1]+.9,.4); M.add(ding(1800),ST[1]+1.0,.25)
M.add(fwoosh(),ST[2]+.9,.5); M.add(boom(90),ST[2]+1.7,.6); M.add(shatter(),ST[2]+1.72,.3)
M.add(inhale(1.6),ST[3]+.9,.5); M.add(sneeze(1),ST[3]+2.55,.9)
M.add(ding(600),ST[4]+.4,.2); M.add(ding(520),ST[4]+.9,.2)
for b0 in (.4,2.2,3.9): M.add(sneeze(.8),ST[5]+b0,.7); M.add(whoosh(.6),ST[5]+b0+.1,.25)
for j,m in enumerate([72,70,67,64]): M.add(pluck(m,.5),ST[6]+.4+j*.35,.2)
# storm
M.add(rain(ST[11]-ST[7]),ST[7],.3); M.add(pad([38,45,50,53],ST[10]-ST[7]+2.2),ST[7],.25); M.add(boom(40),ST[7]+.2,.6)
for x in np.arange(ST[7]+1,ST[11],2.94): M.add(boom(35),x,.45)
ostinato(M,ST[7]+.5,ST[10]-ST[7],[45,45,48,45,50,45,48,52],bpm=132,gain=.08,bright=.5); drums(M,ST[8],ST[10]-ST[8],bpm=132,level=.7,intensity=2)
M.add(fwoosh(),ST[8]+.4,.4); M.add(whoosh(1),ST[8]+2.6,.4); M.add(punch(),ST[8]+3.7,.5)
M.add(crash(),ST[9]+1.3,.8); M.add(shatter(),ST[9]+1.35,.4)
M.add(inhale(2.0),ST[10]+.15,.7); M.add(riser(2.0),ST[10]+.1,.4); M.add(sneeze(2.2),ST[10]+2.15,1.0); M.add(boom(120),ST[10]+2.15,1.0); M.add(taiko(),ST[10]+2.15,.8)
# sun returns: epic happy
drums(M,ST[11]+.2,T-ST[11]-1.6,bpm=128,level=1,intensity=3); ostinato(M,ST[11]+.2,T-ST[11]-1.6,[67,72,76,79,76,72,74,79],bpm=128,gain=.09,bright=.9)
for i in range(5): M.add(pad([[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67],[60,64,67,72]][i],2.2,bright=.9),ST[11]+.2+i*2,.2)
M.add(ding(2200),ST[12]+2.4,.3)
finalize(M,'.',T-1.2)
