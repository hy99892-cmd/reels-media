import soundfile as sf,numpy as np,glob
for p in sorted(glob.glob('voice/*.wav')):
    a,sr=sf.read(p); h=int(.02*sr); e=np.array([np.sqrt(np.mean(a[i:i+h]**2)) for i in range(0,len(a),h)]); q=e<.012; out=[];s=None
    for i,v in enumerate(list(q)+[False]):
        if v and s is None: s=i
        if not v and s is not None:
            if i-s>=4: out.append((round(s*.02,2),round(i*.02,2)))
            s=None
    print(p[-7:-4],round(len(a)/sr,2),out)
