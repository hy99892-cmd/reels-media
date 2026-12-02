import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def bell():
    n=int(3.5*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*fr*tt)*np.exp(-tt*dk)/(j+1) for j,(fr,dk) in enumerate([(220,0.8),(440,1.2),(554,1.6),(880,2.2),(1320,3)]))
def step(g2=1):
    n=int(.12*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[150/(SR/2),1500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*35)*g2
def splash():
    n=int(1.2*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),6000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*4)
def page():
    n=int(.35*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[1500/(SR/2),7000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.sin(np.pi*tt/.35)*.5
# 1) mystery intro (0 - ST[5])
ostinato(M,0.2,ST[5]-0.2,[57,64,60,64,57,65,60,65],bpm=110,gain=.06,bright=.6)
prog=[[45,52,57,60],[41,48,53,57],[43,50,55,59],[40,47,52,55]]
for i in range(int(ST[8]/2.2)+1): M.add(pad(prog[i%4],2.6),i*2.2,.16)
M.add(boom(80),0.3,.4)
for x in np.arange(ST[1],ST[2],0.5): M.add(tick(),x,.12)
for j in range(14): M.add(whoosh(.25),ST[1]+j*.3,.05)
M.add(riser(1.2),ST[3]-.8,.2); M.add(taiko(),ST[3]+1.4,.45)
# 2) search (library)
for j in range(4): M.add(page(),ST[6]+.4+j*.9,.3)
M.add(ding(1980)*.5,ST[7]+2.2,.2); M.add(riser(1.4),ST[7]+2,.2)
# 3) climb + clock room tension
ostinato(M,ST[8],ST[10]-ST[8],[45,48,52,48],bpm=120,gain=.08,bright=.4); drums(M,ST[8],ST[9]-ST[8],bpm=120,level=.6,intensity=2)
for x in np.arange(ST[9],ST[13],0.8): M.add(heart(),x,.24)
M.add(whisper_s(1.4),ST[10]+.4,.5); M.add(boom(50),ST[11],.7); M.add(taiko(),ST[11],.6)
for i in range(4): M.add(pad([44,51,56],2.6),ST[11]+i*2.2,.2)
# 4) chase: full epic drums
M.add(riser(.8),ST[13]-.3,.3); M.add(boom(100),ST[13]+.1,.6)
drums(M,ST[13]+.3,ST[16]-ST[13],bpm=150,level=1.0,intensity=3); ostinato(M,ST[13]+.3,ST[17]-ST[13],[45,52,48,53,45,52,50,55],bpm=150,gain=.11,bright=.8)
sub(M,ST[13],ST[17]-ST[13],33,.22)
x=ST[14]
while x<ST[16]: M.add(step(.8),x,.18); x+=0.18
for j in range(6): M.add(whoosh(.5),ST[14]+.6+j*1.0,.15)
M.add(taiko(),ST[16],.7); M.add(whoosh(1.4),ST[16]+.7,.4); M.add(riser(2.4),ST[16]+.7,.35)
# 5) midnight
M.add(boom(120),ST[18]+1.2,.9); M.add(taiko(),ST[18]+1.2,.8)
for j in range(3): M.add(bell(),ST[18]+1.2+j*1.1,.55)
# 6) dawn: triumphant
prog3=[[48,55,60,64,67],[53,57,60,65],[55,59,62,67],[48,55,60,64,67],[53,57,60,65],[55,59,62,67]]
for i in range(6): M.add(pad(prog3[i],2.6,bright=1),ST[19]+i*2.0,.25)
ostinato(M,ST[19],ST[21]-ST[19],[60,64,67,72],bpm=120,gain=.08,bright=1); drums(M,ST[19],ST[20]-ST[19],bpm=120,level=.7,intensity=2)
for j,m in enumerate([72,76,79,84,79,84]): M.add(piano(m),ST[19]+.2+j*.5,.15)
# aging: magic whoosh + comic sad notes
M.add(riser(1.6),ST[20]+.2,.25); M.add(whoosh(1.2),ST[20]+.8,.3)
for j,m in enumerate([67,66,65,60]): M.add(piano(m),ST[20]+2.2+j*.35,.18)
M.add(boom(90),ST[21],.5)
for i in range(3): M.add(pad([[48,55,60,64],[45,52,57,60],[53,57,60,65]][i],2.4,bright=.7),ST[21]+i*2.0,.25)
M.add(taiko(),ST[22],.6)
finalize(M,'.',T-1.2)
