import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def pluck(m,ln=.35):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=f(m); return (np.sin(2*np.pi*fr*tt)+.4*np.sin(4*np.pi*fr*tt)+.15*np.sin(6*np.pi*fr*tt))*np.exp(-tt*9)
def splash():
    n=int(1.2*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),6000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*4)
def pop():
    n=int(.25*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(900-2400*tt)*tt)*np.exp(-tt*22)
def sparkle():
    return sum(pluck(m,.6)*.5 for m in [84,88,91,96])
def beep(fr=880,ln=.12):
    n=int(ln*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*fr*tt))*.3*np.exp(-tt*6)
# 1) attic: curious pizzicato + clock ticks (0 -> ST[2])
bpm=126; b=60/bpm; pat=[57,60,64,60,62,65,64,60, 57,60,64,67,65,64,62,59]
x=0.3; j=0
while x<ST[2]: M.add(pluck(pat[j%16]),x,.22); M.add(pluck(pat[j%16]-12,.5),x,.12) if j%4==0 else None; x+=b/2; j+=1
for i in range(int(ST[2]/2.4)+1): M.add(pad([[45,52,57,60],[41,48,53,57],[43,50,55,59],[40,47,52,56]][i%4],2.6),i*2.4,.1)
for x in np.arange(.3,ST[2],b): M.add(tick(),x,.06)
M.add(riser(1.0),ST[1]+.6,.12); M.add(knock(),ST[1]+1.7,.5); M.add(ding(1600),ST[1]+1.72,.25)
# 2) POP + time tunnel
M.add(pop(),ST[2]+.05,.6); M.add(boom(140),ST[2]+.05,.5); M.add(whoosh(1.2),ST[2]+.5,.4); M.add(riser(1.9),ST[2]+.4,.3)
ostinato(M,ST[2]+.6,ST[3]-ST[2]-.6,[69,72,76,79,81,79,76,72],bpm=150,gain=.07,bright=.9); drums(M,ST[2]+2.3,ST[3]-ST[2]-2.3,bpm=150,level=.6,intensity=2)
for j in range(6): M.add(whoosh(.5),ST[2]+2.3+j*.45,.12)
# 3) the past: splash + music-box waltz (major) with sepia warmth
M.add(splash(),ST[3]+1.2,.7); M.add(boom(80),ST[3]+1.2,.4)
wal=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]; x=ST[3]+1.6; j=0
while x<ST[6]: ch=wal[(j//3)%4]; M.add(pluck(ch[0]-12,.6) if j%3==0 else pluck(ch[1]+12,.3),x,.2 if j%3==0 else .12); M.add(pluck(ch[2]+12,.3),x,.08) if j%3 else None; x+=0.42; j+=1
for i in range(int((ST[6]-ST[3])/2.5)+1): M.add(pad(wal[i%4],2.7,bright=.6),ST[3]+i*2.5,.12)
M.add(sparkle(),ST[5]+.4,.25)
# 4) mystery: the second toaster, the shout, the smile
for i in range(5): M.add(pad([[45,52,57,60],[44,51,56,59]][i%2],2.4),ST[6]+i*2.2,.2)
for x in np.arange(ST[6]+.4,ST[9],0.75): M.add(heart(),x,.22)
M.add(riser(1.0),ST[7]-.7,.25); M.add(taiko(),ST[7]+.15,.6); M.add(boom(60),ST[7]+.15,.4)
for j,m in enumerate([69,68,67,66]): M.add(pluck(m,.5),ST[8]+2.6+j*.28,.2)
# 5) pressed again -> tunnel
M.add(knock(),ST[9]+.2,.5); M.add(pop(),ST[9]+.3,.5); M.add(boom(140),ST[9]+.35,.6); M.add(riser(1.4),ST[9]+.2,.35); M.add(whoosh(1.4),ST[9]+1.1,.45)
ostinato(M,ST[9]+1.2,ST[10]-ST[9]-1.2,[69,72,76,79],bpm=160,gain=.07,bright=1)
# 6) THE FUTURE: full epic synth
M.add(boom(110),ST[10]+.05,.8); M.add(taiko(),ST[10]+.05,.6)
drums(M,ST[10]+.3,ST[11]-ST[10]-.3,bpm=128,level=1.0,intensity=3); ostinato(M,ST[10]+.3,ST[11]-ST[10],[57,64,69,64,60,67,72,67],bpm=128,gain=.1,bright=1); sub(M,ST[10],ST[11]-ST[10],33,.22)
for i in range(4): M.add(pad([[57,64,69,72],[53,60,65,69],[55,62,67,71],[52,59,64,67]][i],1.9,bright=1),ST[10]+.3+i*1.75,.18)
for j in range(5): M.add(whoosh(.7),ST[10]+1+j*1.2,.18)
# 7) the giant robot
for j in range(3): M.add(boom(45),ST[11]+j*.55,.55); M.add(taiko(),ST[11]+j*.55,.35)
for x in np.arange(ST[11]+1.6,ST[11]+3.6,.2): M.add(beep(1400+400*np.sin(x*9)),x,.08)
for i in range(3): M.add(pad([[38,45,50,53],[36,43,48,51],[38,45,50,53]][i],2.2),ST[11]+i*2,.22)
M.add(beep(520,.3),ST[11]+3.9,.15); M.add(beep(440,.3),ST[11]+4.3,.15)
# 8) chest opens: shimmer + the twin toaster
M.add(whoosh(1.0),ST[12]+.1,.35); M.add(sparkle(),ST[12]+.9,.35); M.add(riser(2.2),ST[12]+1.4,.2)
for i in range(3): M.add(pad([[60,64,67,71],[57,60,64,67],[62,65,69,72]][i],2.3,bright=.8),ST[12]+i*2.1,.18)
# 9) press together + countdown
ostinato(M,ST[13],ST[14]-ST[13]+.2,[57,57,60,57,62,57,64,57],bpm=140,gain=.09,bright=.7); drums(M,ST[13],ST[14]-ST[13],bpm=140,level=.7,intensity=2)
for j in range(3): M.add(taiko(),ST[14]+.1+j*.58,.7); M.add(boom(70+j*20),ST[14]+.1+j*.58,.35)
M.add(riser(1.6),ST[14]+.4,.35); M.add(boom(160),ST[14]+2.0,.9); M.add(whoosh(1.6),ST[14]+2.0,.5)
# 10) back home: warm piano + the wink
prog=[[48,55,60,64],[53,57,60,65],[45,52,57,60],[55,59,62,67],[48,55,60,64],[53,57,60,65],[55,59,62,67],[48,55,60,64]]
for i in range(8): M.add(pad(prog[i],2.4,bright=.7),ST[15]+.4+i*2.1,.2)
mel=[72,74,76,79,76,74,72,67, 69,72,74,76,79,81,79,84]
for j,m in enumerate(mel): M.add(piano(m),ST[15]+.6+j*.55,.12)
M.add(ding(2200),ST[16]+1.2,.3); M.add(sparkle(),ST[16]+1.25,.2)
M.add(taiko(),ST[17]-.1,.35)
finalize(M,'.',T-1.3)
