import json
S=[
("I'm fine. Two words. Two friends.",.95,[("I'm fine.","أنا بخير.",[1]),("Two words. Two friends.","كلمتان… وصديقان.",[3])]),
("Which friend are you? Comment left, or right.",.97,[("Which friend are you?","أيُّ صديقٍ أنت؟",[1]),("Comment left, or right.","اكتبْ: يسار… أو يمين.",[1,3])]),
("Two fourteen in the morning. He can't sleep. He types: I'm fine.",.9,[("Two fourteen in the morning.","الثانيةُ وأربعَ عشرةَ دقيقةً فجرًا.",[0,1]),("He can't sleep.","لا يستطيعُ النوم.",[1]),("He types: I'm fine.","يكتب: أنا بخير.",[3])]),
("On the left, his friend reads it… and sends a thumbs up.",.92,[("On the left, his friend reads it…","في اليسار، يقرأُها صديقُه…",[2]),("and sends a thumbs up.","ويُرسلُ إعجابًا.",[3,4])]),
("On the right, his friend reads it… and stops.",.9,[("On the right, his friend reads it…","وفي اليمين، يقرأُها صديقُه…",[2]),("and stops.","ويتوقّف.",[1])]),
("He never says I'm fine. Not at two in the morning.",.9,[("He never says I'm fine.","هو لا يقولُ أبدًا: أنا بخير.",[1]),("Not at two in the morning.","ليس في الثانيةِ فجرًا.",[2])]),
("So he puts his shoes on.",.88,[("So he puts his shoes on.","فيلبسُ حذاءَه.",[4])]),
("Twenty minutes later… a knock.",.88,[("Twenty minutes later…","بعدَ عشرينَ دقيقة…",[0]),("a knock.","طَرْقٌ على الباب.",[1])]),
("Two cups of tea. They don't talk much. They just sit, until the sun comes up.",.9,[("Two cups of tea.","كوبانِ من الشاي.",[3]),("They don't talk much.","لا يتكلّمانِ كثيرًا.",[3]),("They just sit, until the sun comes up.","يجلسانِ فقط… حتّى تُشرقَ الشمس.",[5])]),
("The next morning, one friend remembers a thumbs up.",.9,[("The next morning, one friend remembers a thumbs up.","في الصباح، يتذكّرُ صديقٌ… إعجابًا.",[7,8])]),
("The other one left a chair that is still warm.",.88,[("The other one left a chair that is still warm.","والآخرُ تركَ كرسيًّا… ما زالَ دافئًا.",[9])]),
("Some people read your words.",.86,[("Some people read your words.","بعضُ الناسِ يقرأُ كلماتِك.",[4])]),
("Some people read you.",.8,[("Some people read you.","وبعضُهم يقرؤُك أنت.",[3])]),
("So, which friend are you? Left, or right?",.95,[("So, which friend are you?","فأيُّ صديقٍ أنت؟",[2]),("Left, or right?","يسار… أم يمين؟",[0,2])]),
]
json.dump(S,open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[a,b] for a,b,_ in S],open('lines.json','w'),ensure_ascii=False,indent=0)
