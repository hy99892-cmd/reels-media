import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def D(i): return (ST[i+1] if i+1<len(ST) else T)-ST[i]
def rumble(ln): n=int(ln*SR); b,a=ss.butter(2,[30/(SR/2),160/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n)); tt=np.arange(n)/SR; return x*np.minimum(1,tt/.15)*np.minimum(1,(ln-tt)/.3)*1.2
def rattle(ln): n=int(ln*SR); tt=np.arange(n)/SR; x=np.random.randn(n)*(np.sin(2*np.pi*14*tt)>.3); b,a=ss.butter(2,[1200/(SR/2),6000/(SR/2)],'band'); return ss.lfilter(b,a,x)*.35*np.minimum(1,(ln-tt)/.3)
def tink(): n=int(1.2*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*(3+j*2)) for j,f in enumerate([2093,3136,4186]))*.3
def clickoff(): n=int(.06*SR); return np.random.randn(n)*np.exp(-np.arange(n)/SR*90)*.6
def slide(ln=1.3): n=int(ln*SR); b,a=ss.butter(2,[800/(SR/2),4000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.sin(np.pi*np.arange(n)/n)*.4
print(score(M, 3111, 'tender', .8, 0, ST[3]))
print(score(M, 3121, 'dark', .8, ST[3], ST[8]-ST[3]))
print(score(M, 3131, 'epic', .9, ST[8], ST[10]-ST[8]))
print(score(M, 3141, 'tender', .95, ST[10], T-ST[10]))
SH=ST[0]+1.4; M.add(ding(1200),SH-.1,.15); M.add(rumble(ST[2]-SH),SH,.35); M.add(rattle(ST[2]-SH),SH,.25)
M.add(punch(),ST[1]+D(1)*.65,.25); M.add(whoosh(.6),ST[1]+D(1)*.6,.2)
M.add(tick(),ST[2]+.8,.2); M.add(rumble(ST[3]-ST[2]-2.6),ST[2]+2.6,.3); M.add(rattle(ST[3]-ST[2]-2.6),ST[2]+2.6,.2)
for x in np.arange(ST[3]+.5,ST[4]-.6,.42): M.add(tick(),x,.06)
M.add(tink(),ST[4]+1.65,.45); M.add(riser(1.5),ST[4]+.2,.08); M.add(boom(60),ST[5]+.1,.25); M.add(whoosh(1.2),ST[5]+.1,.2)
M.add(boom(45),ST[6]+.5,.2)
M.add(clickoff(),ST[7]+1.2,.5); M.add(rumble(D(7)-3),ST[7]+3,.45); M.add(rattle(D(7)-3),ST[7]+3,.3)
M.add(slide(1.4),ST[8]+.1,.3); M.add(rumble(D(8)),ST[8],.25)
for j in range(8): M.add(ding(900+j*120),ST[9]+.2+j*.4,.08)
M.add(tink(),ST[10]+2.6,.3); M.add(ding(1600),ST[11]+3,.1)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
