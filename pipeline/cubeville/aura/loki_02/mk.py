import json
L=[
("When it rains, this city runs.",.95,"حين تمطر، تركض هذه المدينة.",["runs."]),
("He doesn't.",.85,"أمّا هو… فلا.",["doesn't."]),
("The rain never touches him. Nobody knows why.",.92,"المطر لا يلمسه أبدًا، ولا أحد يعرف السبب.",["never"]),
("One night, a boy had no umbrella, and nowhere to hide.",.95,"وذات ليلة، كان صبيٌّ بلا مظلّة، ولا مكان يحتمي فيه.",["boy"]),
("Everyone ran past him.",.92,"والجميع مرّوا من أمامه مسرعين.",["Everyone"]),
("Loki didn't stop. He didn't say a word.",.92,"لم يتوقّف لوكي، ولم ينطق بكلمة.",["Loki"]),
("He just slowed down.",.85,"أبطأ خطوته فحسب.",["slowed"]),
("So the boy walked behind him, and stayed dry.",.9,"فمشى الصبيّ خلفه، ولم تمسّه قطرة.",["dry."]),
("Some men make you feel small.",.88,"بعض الرجال يُشعرونك بأنّك صغير.",["small."]),
("The real ones make you feel safe.",.85,"أمّا الرجال حقًّا، فيُشعرونك بالأمان.",["safe."]),
]
json.dump([[a,b] for a,b,_,_ in L],open('lines.json','w'))
json.dump([[i,b,a,ar,r] for i,(a,b,ar,r) in enumerate(L)],open('script.json','w'),ensure_ascii=False)
