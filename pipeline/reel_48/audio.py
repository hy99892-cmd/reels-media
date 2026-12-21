import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
# every time comes from p2.js (window.KT -> kt.json), so picture and sound share one source
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T); K=json.load(open('kt.json'))
rs=np.random.RandomState(48); np.random.seed(48)
def bp_(lo,hi,x):
    b,a=ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return ss.lfilter(b,a,x)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def foot(gold=0,rev=0):  # shoe on a stone stair: heel thud + scrape, optional stairwell echo, optional golden tone
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,420/(SR/2)); x=ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*38)*2.4+np.sin(2*np.pi*88*tt)*np.exp(-tt*28)*.9+bp_(1500,4500,rs.randn(n))*np.exp(-tt*60)*.35
    if rev:
        y=x.copy()
        for d,g in [(.09,.5),(.19,.36),(.31,.24),(.46,.14)]: k=int(d*SR); y[k:]+=x[:-k]*g*rev
        x=y
    if gold: x=x+(np.sin(2*np.pi*gold*tt)+.4*np.sin(2*np.pi*gold*2.01*tt))*np.exp(-tt*5)*.22
    return x
def eding():  # two-tone elevator bell
    n=int(2.4*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for d,fr in [(0,1318.5),(.24,1046.5)]:
        k=int(d*SR); u=tt[:n-k]; s[k:]+=(np.sin(2*np.pi*fr*u)+.45*np.sin(2*np.pi*fr*2.76*u)*np.exp(-u*5)+.25*np.sin(2*np.pi*fr*5.4*u)*np.exp(-u*9))*np.exp(-u*2.6)*np.minimum(1,u/.002)
    return s
def door(length=.45):  # sliding metal doors
    n=int(length*SR); tt=np.arange(n)/SR; return bp_(300,2600,rs.randn(n))*np.sin(np.pi*tt/length)**.7*1.1+np.sin(2*np.pi*(160+120*tt/length)*tt)*.18
def motor(length):  # rising elevator hum
    n=int(length*SR); tt=np.arange(n)/SR; fr=70+55*tt/length; ph=2*np.pi*np.cumsum(fr)/SR; return (np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph)+bp_(200,1200,rs.randn(n))*.5)*env(.25,.35,length)*.6
def cheer(length=1.6):
    n=int(length*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for i in range(26):
        f0=230+rs.rand()*330; ph=2*np.pi*np.cumsum(f0*(1+.12*np.sin(2*np.pi*(.6+rs.rand())*tt+rs.rand()*6)))/SR; v=sum(np.sin(ph*k)/k for k in (1,2,3,4)); s+=v*(.6+.4*np.sin(tt*(4+rs.rand()*5)+rs.rand()*6))
    return (bp_(400,2600,s/26)*1.6+bp_(700,3500,rs.randn(n))*.5)*env(.18,.6,length)
def laugh():  # little crowd "ha ha ha"
    n=int(1.3*SR); s=np.zeros(n)
    for v in range(5):
        f0=[180,240,310,205,270][v]; t0=rs.rand()*.1; p=.16+rs.rand()*.03
        for q in range(6):
            k=int((t0+q*p)*SR); m=int(.11*SR); u=np.arange(m)/SR
            if k+m<n: s[k:k+m]+=ss.sawtooth(2*np.pi*f0*(1-.02*q)*u)*np.sin(np.pi*u/.11)**1.5*(1-.09*q)
    return bp_(450,2800,s)*.8
def buzz(length=.5):
    n=int(length*SR); tt=np.arange(n)/SR; return ss.sawtooth(2*np.pi*98*tt)*env(.01,.1,length)*.5
def click():
    n=int(.06*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*1900*tt)*.6+rs.randn(n)*.5)*np.exp(-tt*110)
def flick(length=.3):
    n=int(length*SR); tt=np.arange(n)/SR; return bp_(1800,7000,rs.randn(n))*(rs.rand(n//400+1).repeat(400)[:n]>.6)*env(.005,.1,length)*.8+np.sin(2*np.pi*120*tt)*.12*env(.01,.05,length)
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def coinsnd():
    n=int(.7*SR); s=np.zeros(n)
    for i in range(12):
        k=int(rs.rand()*.35*SR); m=int(.2*SR); u=np.arange(m)/SR; s[k:k+m]+=np.sin(2*np.pi*(2600+rs.rand()*2600)*u)*np.exp(-u*24)*.4
    return s
def wind(length):
    n=int(length*SR); tt=np.arange(n)/SR; return bp_(200,900,rs.randn(n))*(.6+.4*np.sin(tt*1.7))*env(.6,.8,length)*1.3

# music: neon swagger -> stops dead on the DING -> epic from the first stair above floor 50 -> tender end
print(score(M,6803,'epic',.75,0,K['DINGW']+.05))
print(score(M,6811,'epic',.85,K['CUT'][8]-.1,K['CUT'][11]-K['CUT'][8]+.9))
print(score(M,6823,'tender',.8,K['CUT'][11]+.1,T-K['CUT'][11]-.1))
# hook
M.add(door(.35),0.0,.55); M.add(slam(),.12,.5); M.add(boom(48),.12,.45); M.add(ding(1568),.16,.06)
M.add(whoosh(.45),K['HARDW']-.3,.45); M.add(slam(),K['HARDW']-.1,.45); M.add(foot(),K['HARDW'],.4)
M.add(door(.3),K['ROCKW']-.24,.4); M.add(boom(75),K['ROCKW']+.12,.5); M.add(whoosh(1.2),K['ROCKW'],.6); M.add(motor(1.6),K['ROCKW']+.1,.25)
t=K['ROCKW']+.55
while t<K['ROCKW']+1.9: M.add(tick(),t,.1); t+=.055
for h in K['HOOKF']: M.add(foot(440),h,.55)
M.add(slam(),K['COMM1']-.02,.25)
# ride
M.add(motor(K['CUT'][1]-K['CUT'][0]),K['CUT'][0],.3); M.add(whoosh(.4),K['CUT'][0]-.2,.3)
for q,k in enumerate(['F10','F20','F30']): M.add(ding(1046*(1.122**(2*q))),K[k],.09); M.add(slam(),K[k],.25); M.add(coinsnd(),K[k]+.05,.16)
M.add(cheer(1.9),K['CUT'][1]-.05,.42); M.add(whoosh(.9),K['CUT'][1],.35)
M.add(laugh(),K['F10']-1.0,.3); M.add(slam(),K['F10']-1.0,.16)
# hard work
M.add(whoosh(.35),K['CUT'][2]-.17,.3)
for h in K['F4']: M.add(foot(),h,.4)
M.add(whoosh(.35),K['CUT'][2]+.55,.15)
M.add(foot(392,.6),K['ONEST'],.8); M.add(whoosh(.35),K['FALLT']+.05,.35); M.add(punch(),K['LANDT'],.75); M.add(boom(45),K['LANDT'],.3); M.add(foot(523,.6),K['MOREST'],.95); M.add(chime(784),K['MOREST'],.06)
for h in K['F5']: 
    if h<K['CUT'][4]: M.add(foot(),h,.45)
M.add(whoosh(.5),K['CARBY'],.3); M.add(laugh(),K['LAUGHW']-.05,.3); M.add(laugh(),K['LAUGHW']+.75,.18); M.add(slam(),K['KEEPW']+.15,.18)
# ding, last floor
M.add(motor(K['DINGW']-K['CUT'][4]),K['CUT'][4],.25); M.add(eding(),K['DINGW'],.26); M.add(boom(40),K['DINGW'],.7); M.add(slam(),K['DINGW'],.45)
M.add(click(),K['FLIPW']-.05,.4); M.add(slam(),K['FLIPW'],.3); M.add(door(.45),K['DOORW'],.5); M.add(boom(30),K['DOORW']+.35,.35); M.add(flick(.3),K['DOORW']+.6,.12)
for d in (.15,.5,.8): M.add(click(),K['BTNW']+d,.5)
M.add(buzz(.5),K['B51W'],.16); M.add(slam(),K['B51W'],.3); M.add(flick(.3),K['CUT'][5]+.9,.1)
# silence + footsteps that never stop
M.add(flick(.35),K['DARKW'],.25); M.add(boom(28),K['DARKW']+.1,.3)
pent=[261.6,293.7,329.6,392,440,523.3,587.3,659.3,784,880,1046.5,1174.7]
for j,h in K['FOOT']:
    if h<K['DARKW']: continue
    if h<K['CUT'][7]: M.add(foot(0,1.0),h,1.5)
    elif h<K['CUT'][8]: M.add(foot(0,.7),h,1.4)
    elif j<=50: M.add(foot(0,.4),h,.9)
    else: M.add(foot(pent[min(11,j-51)],.3),h,.9); M.add(shatter()[::-1][-int(.35*SR):],h-.4,.05)
M.add(slam(),K['CUT'][8]-.05,.2); M.add(wind(K['CUT'][11]-K['CUT'][8]),K['CUT'][8],.22)
M.add(riser(1.8),K['L60']-1.8,.12)
# leaps
M.add(slam(),K['L60'],.25); M.add(whoosh(.8),K['JP1'],.6); M.add(boom(70),K['JP1'],.4); M.add(slam(),K['LD1'],.55); M.add(foot(880),K['LD1'],.6); M.add(whoosh(.8),K['JP2'],.65); M.add(boom(80),K['JP2'],.35)
M.add(boom(30),K['LD2'],.95); M.add(slam(),K['LD2'],.6); M.add(punch(),K['LD2'],.5)
for q,fr in enumerate([523,659,784,1046]): M.add(chime(fr),K['LD2']+.1+q*.1,.07)
# down again, stair one
M.add(whoosh(.45),K['CUT'][11]-.2,.3)
for q in range(1,6):
    h=ST[12]-.3+(5.2-q+.5)/2.75
    if h>K['CUT'][11] and h<ST[12]+1.7: M.add(foot(0,.5),h,.4)
M.add(foot(523,.5),K['STEP1W'],.95)
for q,fr in enumerate([523,587,659,784,880,1046]): M.add(chime(fr),K['STEP1W']+.12+q*.055,.05)
# tower
M.add(whoosh(.4),K['CUT'][12]-.2,.2); M.add(slam(),K['LASTW'],.35)
for q in range(4): M.add(knock(),K['CUT'][12]+.45*q+.1,.2)
M.add(whoosh(1.4),K['DONTW']-.3,.4); M.add(slam(),K['DONTW']-.05,.35); M.add(chime(784),K['DONTW'],.06); M.add(chime(1174),K['DONTW']+.2,.05)
M.add(whoosh(.4),K['CUT'][13]-.2,.25)
for q in range(11): M.add(foot(pent[q],0),K['WHICH2']-.05+q*.236,.16)
M.add(slam(),K['COMM2']-.1,.3); M.add(ding(1320),K['END']+.05,.05)
pk=np.max(np.abs(M.m)); C=.62*pk; M.m=np.tanh(M.m/C)*C; print('peak',round(pk,2),'->',round(np.max(np.abs(M.m)),2))  # soft-clip lone booms so quiet footsteps survive the normalisation
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
