# voice durations + script.json -> timeline.json + tl.js
import json, soundfile as sf
S=json.load(open('script.json')); t=0.12; st=[]; vo=[]; cap=[]
for i,(txt,sp,gap,ch) in enumerate(S):
    a,sr=sf.read(f'voice/l{i:02d}.wav'); d=round(len(a)/sr,2); vo.append(d); st.append(round(t,2))
    for c in ch:
        a0=c[3] if len(c)>3 else 0; a1=c[4] if len(c)>4 else d
        cap.append([round(t+a0,2),round(t+a1+.35,2),c[0],c[1],c[2],round((a1-a0)*.92,2)])
    t+=d+.12+gap
total=round(st[-1]+vo[-1]+2.75,2)
T=dict(cap=cap,vo=vo,starts=st,total=total); json.dump(T,open('timeline.json','w'),ensure_ascii=False); open('tl.js','w').write('const TL='+json.dumps(T,ensure_ascii=False)+';'); print(list(zip(st,vo)),total)
