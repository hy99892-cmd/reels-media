import json
vo=[0.64, 2.65, 2.62, 2.77, 2.75, 2.58, 2.75, 2.07, 4.5, 2.88, 2.3, 3.58, 1.24, 2.82]
gap=[.3,.45,.3,.35,.5,.25,1.0,.4,.4,.3,.9,.4,.5]
sc=json.load(open('script.json'))
st=[0.5]
for i in range(len(vo)-1): st.append(round(st[-1]+vo[i]+gap[i],2))
cap=[[st[i],round(st[i]+vo[i]+.25,2),*sc[i]] for i in range(len(vo))]
total=round(st[-1]+vo[-1]+.45+2.8,2)
tl={"cap":cap,"vo":vo,"starts":st,"total":total}
json.dump(tl,open('timeline.json','w'),ensure_ascii=False)
open('tl.js','w').write("const TL="+json.dumps(tl,ensure_ascii=False)+";")
print(st,total)
