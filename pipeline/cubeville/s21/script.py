import json
Q=("How big would your mouth be? Comment a number from one to ten!",1.08,"HOW BIG would YOUR mouth be? COMMENT a NUMBER from 1 to 10!","كم سيكونُ حجمُ فمِك؟ اكتبْ رقمًا من ١ إلى ١٠ في التعليقات!",["HOW","BIG","YOUR","COMMENT","NUMBER","10!"])
S=[
("In this town, every word you say makes your mouth bigger.",1.1,"In this town, every WORD you say makes your MOUTH BIGGER.","في هذه المدينة، كلُّ كلمةٍ تقولُها تجعلُ فمَكَ أكبر.",["WORD","MOUTH","BIGGER."]),
Q,
("And here, everybody loves to talk.",1.05,"And here… EVERYBODY loves to TALK.","وهنا، الجميعُ يحبّون الكلام.",["EVERYBODY","TALK."]),
("The baker talks so much, his mouth blocks his own shop door.",1.1,"The BAKER talks so much, his MOUTH BLOCKS his own SHOP DOOR.","الخبّازُ يتكلّمُ كثيرًا حتّى صارَ فمُه يسدُّ بابَ مخبزِه.",["BAKER","MOUTH","BLOCKS","DOOR."]),
("The mayor gives so many speeches, birds nest in his mouth.",1.1,"The MAYOR gives so many SPEECHES, BIRDS NEST in his MOUTH.","والعمدةُ يُلقي خطاباتٍ كثيرةً، حتّى صارت الطيورُ تعشّشُ في فمِه.",["MAYOR","SPEECHES,","BIRDS","NEST"]),
("And my neighbours argued for so long, their mouths got stuck together.",1.1,"And my NEIGHBOURS ARGUED so long, their MOUTHS got STUCK together!","وجيراني تجادلوا طويلًا حتّى التصقَتْ أفواهُهم ببعضها!",["NEIGHBOURS","ARGUED","STUCK"]),
("So many mouths. And not a single ear.",1.0,"So many MOUTHS… and not a SINGLE EAR.","أفواهٌ كثيرة… ولا أذنٌ واحدة.",["MOUTHS…","SINGLE","EAR."]),
("Then there's me. I don't talk much. So my mouth is, this big.",1.05,"Then there's ME. I don't talk much. So my mouth is… THIS BIG.","ثمّ هناك أنا. لا أتكلّمُ كثيرًا، لذلك فمي… بهذا الحجم.",["ME.","THIS","BIG."]),
("Everyone laughed. They called me, Button.",1.02,"EVERYONE LAUGHED. They called me… BUTTON.","ضحكَ الجميع، وسمّوني: «الزرّ».",["EVERYONE","LAUGHED.","BUTTON."]),
("Then one day, the ground started to shake.",1.05,"Then one day, the GROUND started to SHAKE.","ثمّ في أحدِ الأيام، بدأت الأرضُ تهتزّ.",["GROUND","SHAKE."]),
("A giant made of lava stomped into the plaza!",1.08,"A GIANT made of LAVA STOMPED into the plaza!","عملاقٌ من الحممِ دخلَ الساحةَ بخطواتٍ ثقيلة!",["GIANT","LAVA","STOMPED"]),
("And everyone did what they do best. They shouted!",1.1,"And everyone did what they do BEST… they SHOUTED!","ففعلَ الجميعُ ما يُتقنونه… صرخوا!",["BEST…","SHOUTED!"]),
("But the louder they shouted, the hotter it got.",1.08,"But the LOUDER they shouted, the HOTTER it got!","لكن كلّما علا صراخُهم، ازدادَ العملاقُ حرارة!",["LOUDER","HOTTER"]),
("The flags caught fire. The ground cracked. And nobody could hear a thing over their own mouths.",1.12,"The FLAGS caught FIRE. The GROUND CRACKED. And NOBODY could HEAR a thing over their own MOUTHS.","احترقَت الرايات، وتشقّقَت الأرض، ولم يعُدْ أحدٌ يسمعُ شيئًا من ضجيجِ فمِه.",["FLAGS","FIRE.","CRACKED.","NOBODY","HEAR"]),
("So I walked up to it, and did the one thing nobody here ever does.",1.05,"So I WALKED UP to it… and did the ONE THING nobody here EVER does.","فمشيتُ نحوَه… وفعلتُ الشيءَ الوحيدَ الذي لا يفعلُه أحدٌ هنا.",["WALKED","UP","ONE","THING","EVER"]),
("I listened.",0.9,"I… LISTENED.","أصغيتُ إليه.",["LISTENED."]),
("Under all that roaring, it was whispering. Nobody ever listens to me.",1.0,"Under all that ROARING, it was WHISPERING: “NOBODY ever LISTENS to me.”","تحتَ كلِّ ذلك الزئير، كانَ يهمس: «لا أحدَ يُصغي إليّ أبدًا.»",["ROARING,","WHISPERING:","“NOBODY","LISTENS"]),
("So I sat down next to it, and let it talk.",1.0,"So I SAT DOWN next to it… and let IT talk.","فجلستُ بجانبِه… وتركتُه يتكلّم.",["SAT","DOWN","IT"]),
("Slowly, the lava cooled into stone. And flowers grew on it.",1.0,"SLOWLY, the LAVA COOLED into STONE… and FLOWERS GREW on it.","وببطء، بردَت الحممُ وصارت حجرًا… ونبتَت عليه الأزهار.",["SLOWLY,","COOLED","STONE…","FLOWERS","GREW"]),
("That night, the whole town tried something new. Listening.",1.02,"That NIGHT, the WHOLE TOWN tried something NEW… LISTENING.","وفي تلك الليلة، جرّبَت المدينةُ كلُّها شيئًا جديدًا… الإصغاء.",["NIGHT,","WHOLE","TOWN","NEW…","LISTENING."]),
("It never wanted to fight. It wanted someone to listen.",0.95,"It NEVER wanted to FIGHT. It wanted someone to LISTEN.","لم يكنْ يريدُ القتالَ أبدًا… كانَ يريدُ من يُصغي إليه.",["NEVER","FIGHT.","LISTEN."]),
Q,
]
json.dump([list(s) for s in S],open('script.json','w'),ensure_ascii=False,indent=0); json.dump([[s[0],s[1]] for s in S],open('lines.json','w'))
