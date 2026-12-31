import json
vo=[1.64, 3.99, 4.54, 2.24, 1.81, 2.28, 2.6, 3.41, 2.9, 2.28, 3.26, 3.71, 1.3, 2.97]
gap=[.35,.5,.35,.4,.35,.6,.4,.5,1.3,.9,.7,.4,.5]
sc=json.load(open('script.json'))
st=[0.5]
for i in range(len(vo)-1): st.append(round(st[-1]+vo[i]+gap[i],2))
cap=[[st[i],round(st[i]+vo[i]+.25,2),*sc[i]] for i in range(len(vo))]
total=round(st[-1]+vo[-1]+.45+2.8,2)
tl={"cap":cap,"vo":vo,"starts":st,"total":total}
json.dump(tl,open('timeline.json','w'),ensure_ascii=False)
open('tl.js','w').write("const TL="+json.dumps(tl,ensure_ascii=False)+";")
print(st,total)
