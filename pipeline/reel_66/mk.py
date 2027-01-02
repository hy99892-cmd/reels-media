import json
S=[
("80%.","ثمانون بالمئة.",["80%."],"Eighty percent.",.85),
("What are you launching in 2027? Comment ONE word.","ما الذي ستُطلقه في 2027؟ اكتب كلمةً واحدةً في التعليقات.",["ONE"],"What are you launching in twenty twenty-seven? Comment one word.",.93),
("The rocket that flew to the Moon in 1969 burned about 80% of its fuel…","الصاروخ الذي طار إلى القمر عام 1969 أحرق نحو ثمانين بالمئة من وقوده…",["80%"],"The rocket that flew to the Moon in nineteen sixty-nine burned about eighty percent of its fuel,",.93),
("…in the first 168 seconds.","…في أول مئةٍ وثمانٍ وستين ثانية.",["168"],"in the first one hundred and sixty-eight seconds.",.88),
("Not to reach the Moon. Just to leave the ground.","لا ليصل إلى القمر… بل ليغادر الأرض فقط.",["leave"],None,.88),
("Your start is the same.","وبدايتك كذلك.",["start"],None,.86),
("Day one at the gym. Day one of the book. Day one of the business.","اليوم الأول في النادي. اليوم الأول مع الكتاب. اليوم الأول في مشروعك.",["business."],None,.95),
("It shakes. It's loud. It feels like you're burning everything.","كلُّ شيءٍ يهتزّ، والضجيج عالٍ، وتشعر أنك تحرق كلَّ ما لديك.",["burning"],None,.9),
("That's why most people stop right here.","ولهذا يتوقّف معظم الناس هنا بالضبط.",["stop"],None,.88),
("But keep burning… and something changes.","لكن استمرّ في الاحتراق… وسيتغيّر شيءٌ ما.",["burning…"],"But keep burning. And something changes.",.86),
("In orbit, you barely need any fuel at all.","في المدار، لا تكاد تحتاج إلى أيّ وقود.",["barely"],None,.88),
("Starting costs the most fuel.","البداية تكلّف أكثر الوقود.",["fuel."],None,.8),
("That's why most people never leave the ground.","ولهذا لا يغادر معظم الناس الأرض أبدًا.",["never"],None,.84),
("So what are you launching? Comment ONE word.","فما الذي ستُطلقه؟ اكتب كلمةً واحدة.",["ONE"],"So, what are you launching? Comment one word.",.9),
]
json.dump([[a,b,c] for a,b,c,_,_ in S],open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[d or a,e] for a,b,c,d,e in S],open('lines.json','w'),ensure_ascii=False,indent=0)
