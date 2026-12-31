import json
L=[
("Every night, at the same hour, the lights on this street go out.",.95,"كلَّ ليلة، في الساعة نفسها، تنطفئ أضواء هذا الشارع.",["lights"]),
("One. By. One.",.8,"واحدًا… تلو الآخر.",["One."]),
("Nobody screams. Nobody runs.",.92,"لا أحد يصرخ. لا أحد يهرب.",[]),
("They just lower their heads.",.9,"يخفضون رؤوسهم فقط.",["lower"]),
("One night, three men blocked his way.",.95,"وذات ليلة، سدَّ ثلاثةُ رجالٍ طريقه.",["three"]),
("He didn't say a word. He didn't even take his hands out of his pockets.",.95,"لم ينطق بكلمة، ولم يُخرج حتى يديه من جيبيه.",["pockets."]),
("He just kept walking.",.85,"بل واصل السير فحسب.",["walking."]),
("And they moved.",.82,"فأفسحوا له الطريق.",["moved."]),
("They call him Loki.",.82,"يسمّونه لوكي.",["Loki."]),
("Real power never raises its voice.",.88,"القوّة الحقيقيّة لا ترفع صوتها.",["power"]),
]
json.dump([[a,b] for a,b,_,_ in L],open('lines.json','w'))
json.dump([[i,b,a,ar,r] for i,(a,b,ar,r) in enumerate(L)],open('script.json','w'),ensure_ascii=False)
