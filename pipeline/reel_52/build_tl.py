# timeline: measured voice durations + gaps; word times from voiced intervals (char-weighted)
import json, re, numpy as np, soundfile as sf
S=json.load(open('script.json')); N=len(S)
gap=[.25,.45,.35,.3,.4,.2,.15,.9,.35,.3,.35,.3,.7,.55]
def voiced(p):
    a,sr=sf.read(p); h=int(.01*sr); e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a)-h,h)]); v=e>.01
    iv=[];s=None
    for i,x in enumerate(list(v)+[False]):
        if x and s is None: s=i
        if not x and s is not None: iv.append([s*.01,i*.01]); s=None
    m=[]
    for a0,b0 in iv:
        if m and a0-m[-1][1]<.13: m[-1][1]=b0
        else: m.append([a0,b0])
    return m,len(a)/sr
vo=[];IV=[]
for i in range(N): m,d=voiced(f'voice/l{i:02d}.wav'); vo.append(round(d,2)); IV.append(m)
st=[.15]
for i in range(N-1): st.append(round(st[-1]+vo[i]+gap[i],2))
total=round(st[-1]+vo[-1]+.4+2.6,2)
cap=[];wt=[];LW=[]
for li,(sp,speed,chunks) in enumerate(S):
    words=[w for en,_,_ in chunks for w in en.split(' ')]
    L=[len(re.sub(r"[^A-Za-z0-9']",'',w))+1.2 for w in words]
    m=IV[li]; tv=sum(b-a for a,b in m)
    # extra weight for pause after punctuation is already in silences -> assign words to intervals by cumulative weight
    def at(frac):
        x=frac*tv
        for a,b in m:
            if x<=b-a+1e-9: return a+x
            x-=b-a
        return m[-1][1]
    cum=np.concatenate([[0],np.cumsum(L)])/sum(L)
    # snap: a word starts at the start of an interval if the previous word ends with punctuation and interval boundary is near
    times=[at(c) for c in cum[:-1]]; ends=[at(c) for c in cum[1:]]
    # snap starts to interval starts after punctuation
    starts_iv=[a for a,b in m]
    for k in range(1,len(words)):
        if re.search(r"[.,?…:!]$",words[k-1]):
            nxt=[a for a in starts_iv if a>=times[k]-.35 and a>times[k-1]+.15]
            if nxt and abs(nxt[0]-times[k])<.5: times[k]=nxt[0]
        times[k]=max(times[k],times[k-1]+.08)
    b=st[li]+.1; LW.append([round(b+x,3) for x in times]+[round(b+m[-1][1],3)])
    k=0
    for en,ar,red in chunks:
        n=len(en.split(' ')); tt=[round(b+x,3) for x in times[k:k+n]]; e=round(b+(ends[k+n-1]),3)
        cap.append([round(tt[0]-.08,3),round(e+.3,2),en,ar,red]); wt.append(tt+[e]); k+=n
tl=dict(cap=cap,vo=vo,starts=st,total=total,wt=wt,lw=LW)
json.dump(tl,open('timeline.json','w'),ensure_ascii=False); open('tl.js','w').write('const TL='+json.dumps(tl,ensure_ascii=False)+';'); print(st,total)
for i,m in enumerate(IV): print(i,vo[i],m)
