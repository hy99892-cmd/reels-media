import json
vo=[1.75, 3.24, 2.07, 3.54, 3.61, 3.11, 4.18, 0.85, 1.43, 1.88, 2.05, 2.43, 3.31]
gap=[.45,.6,.4,.3,.5,.5,.3,.5,.6,.5,1.5,.7]
sc=json.load(open('script.json'))
st=[0.45]
for i in range(len(vo)-1): st.append(round(st[-1]+vo[i]+gap[i],2))
cap=[[st[i],round(st[i]+vo[i]+.25,2),*sc[i]] for i in range(len(vo))]
total=round(st[-1]+vo[-1]+.45+2.8,2)
tl={"cap":cap,"vo":vo,"starts":st,"total":total}
json.dump(tl,open('timeline.json','w'),ensure_ascii=False)
open('tl.js','w').write("const TL="+json.dumps(tl,ensure_ascii=False)+";")
print(st,total)
