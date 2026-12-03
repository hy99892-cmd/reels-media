import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def pluck(m,ln=.35):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=f(m); return (np.sin(2*np.pi*fr*tt)+.4*np.sin(4*np.pi*fr*tt))*np.exp(-tt*9)
def chirp():
    n=int(.35*SR); tt=np.arange(n)/SR; fr=2600+1400*np.sin(tt*60); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*8)*(np.sin(tt*90)>0)
def glitchn(ln=.25):
    n=int(ln*SR); x=np.random.randn(n); x=np.round(x*3)/3; x=np.repeat(x[::20],20)[:n]; return x*.6*np.exp(-np.arange(n)/SR*6)
def zap():
    n=int(.4*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*(1800-3800*tt)*tt))*.4*np.exp(-tt*7)
def hum(ln):
    n=int(ln*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*55*tt)+.5*np.sin(2*np.pi*110*tt)+.2*np.sin(2*np.pi*165.5*tt))*np.minimum(1,tt/1)*np.minimum(1,(ln-tt)/1)
# 0) a normal day
x=0.3; j=0; pat=[64,67,71,67,69,72,71,67]
while x<ST[1]: M.add(pluck(pat[j%8]),x,.18); x+=.24; j+=1
for i in range(3): M.add(pad([[52,59,64,67],[48,55,60,64],[50,57,62,66]][i],2.4,bright=.7),.3+i*2.2,.12)
for k0 in (1.6,3.3): M.add(chirp(),ST[0]+k0+.4,.35)
M.add(ding(1500),ST[0]+5.0,.15)
# 1) glitch
for j in range(10): M.add(glitchn(.12+np.random.rand()*.2),ST[1]+.5+j*.22,.5)
M.add(boom(50),ST[1]+.5,.4); M.add(hum(ST[5]-ST[1]),ST[1],.12)
# 2-4) mystery: Nova
ostinato(M,ST[2],ST[5]-ST[2],[45,45,52,45,48,45,52,50],bpm=100,gain=.07,bright=.35)
for i in range(6): M.add(pad([[45,52,57,60],[41,48,53,57],[43,50,55,58]][i%3],2.4),ST[2]+i*2.1,.18)
for x in np.arange(ST[3],ST[5],.8): M.add(heart(),x,.2)
M.add(whisper_s(1.2),ST[2]+.4,.3); M.add(riser(1.6),ST[5]-1.0,.3)
# 5) touch -> dissolve
M.add(boom(140),ST[5]+.85,.8); M.add(whoosh(1.6),ST[5]+.9,.5); M.add(shatter(),ST[5]+.95,.3)
for j in range(12): M.add(pluck(84+(j%5)*3,.2),ST[5]+1+j*.12,.08)
# 6) the real world: drone + reveal
M.add(hum(ST[7]+2.3-ST[6]),ST[6],.3); sub(M,ST[6],ST[7]+2.3-ST[6],28,.25)
M.add(boom(40),ST[6]+2.4,.7); M.add(taiko(),ST[6]+2.4,.5)
for i in range(4): M.add(pad([[38,45,50,53],[36,43,48,52],[38,45,50,53],[41,48,53,57]][i],2.6),ST[6]+.4+i*2.3,.22)
M.add(riser(2.0),ST[7]+.4,.25); M.add(whoosh(1.0),ST[7]+2.1,.35)
# 7-8) training: epic build
drums(M,ST[7]+2.3,ST[9]-ST[7]-2.3,bpm=128,level=.9,intensity=3); ostinato(M,ST[7]+2.3,ST[9]-ST[7]-2.3,[57,64,69,64,60,64,67,64],bpm=128,gain=.09,bright=.8)
sub(M,ST[7]+2.3,ST[9]-ST[7]-2.3,33,.2)
for j in range(4): M.add(whoosh(.5),ST[8]+.4+j*.75,.15)
M.add(boom(90),ST[8]+3.5,.5); M.add(riser(.6),ST[8]+3.0,.2)
for j,m in enumerate([88,91,96]): M.add(pluck(m,.8),ST[8]+3.55+j*.1,.12)
# 9) the Cleaner
M.add(riser(.8),ST[9],.3); M.add(boom(35),ST[9]+.8,1.0); M.add(taiko(),ST[9]+.8,.8); M.add(shatter(),ST[9]+.85,.25)
for x in np.arange(ST[9]+1.4,ST[10],1.0): M.add(boom(45),x,.35)
M.add(zap(),ST[9]+2.5,.6); M.add(glitchn(.5),ST[9]+2.65,.6)
for i in range(3): M.add(pad([[40,47,52,55],[39,46,51,54],[40,47,52,55]][i],2.2),ST[9]+.8+i*1.8,.22)
ostinato(M,ST[9]+1.2,ST[10]-ST[9]-1.2,[40,40,43,40,46,40,43,47],bpm=140,gain=.08,bright=.6)
# 10) fire -> freeze (bullet time)
for j in range(9): M.add(zap(),ST[10]+.3+j*.12,.25)
M.add(whoosh(1.4),ST[10]+1.4,.5); M.add(boom(60),ST[10]+1.45,.6)
for x in np.arange(ST[10]+1.9,ST[11],1.2): M.add(heart(),x,.3)
M.add(hum(ST[11]-ST[10]-1.4),ST[10]+1.4,.15)
for i in range(2): M.add(pad([[45,52,57,64],[44,51,56,63]][i],2.4),ST[10]+1.5+i*2,.2)
# 11) code vision -> rewrite
for j in range(40): M.add(pluck([69,72,76,81,84,81,76,72][j%8],.25),ST[11]+.2+j*.105,.07)
for i in range(4): M.add(pad([[57,64,69,72],[53,60,65,69],[55,62,67,71],[57,64,69,73]][i],2,bright=1),ST[11]+i*1.6,.16)
M.add(riser(1.0),ST[11]+4.0,.4); M.add(boom(150),ST[11]+5.0,1.0); M.add(taiko(),ST[11]+5.0,.8); M.add(shatter(),ST[11]+5.05,.6)
drums(M,ST[11]+5.0,ST[12]-ST[11]-5.0,bpm=128,level=.8,intensity=3)
# 12) the next morning
x=ST[12]+.2; j=0
while x<T-1.5: M.add(pluck(pat[j%8]),x,.16); x+=.24; j+=1
for i in range(4): M.add(pad([[52,59,64,67],[48,55,60,64],[50,57,62,66],[52,59,64,68]][i],2.2,bright=.8),ST[12]+i*2,.14)
for k0 in (2.2,3.5): M.add(chirp(),ST[12]+k0+.4,.35)
M.add(ding(2000),ST[12]+5.3,.3); M.add(taiko(),ST[12]+6.9,.4)
finalize(M,'.',T-1.3)
