import json
# (tts text, speed, [(caption en, fusha ar, red word idx)])
S=[
("Round one. Me versus laziness.",.92,[("Round one.","الجولةُ الأولى.",[0,1]),("Me versus laziness.","أنا ضدَّ الكسل.",[2])]),
("What time did you win round one today? Comment the hour.",.98,[("What time did you win round one today?","في أيِّ ساعةٍ فزتَ بالجولةِ الأولى اليوم؟",[1]),("Comment the hour.","اكتبِ الساعةَ في التعليقات.",[2])]),
("Six A M. The bell rings.",.9,[("6:00 AM. The bell rings.","السادسةُ صباحًا. يرنُّ الجرس.",[4])]),
("And there he is. Laziness. Soft. Warm. Undefeated.",.9,[("And there he is.","وها هو ذا.",[3]),("Laziness.","الكسل.",[0]),("Soft. Warm. Undefeated.","ناعم. دافئ. لم يُهزَمْ قطّ.",[2])]),
("He doesn't punch. He hugs. Just five more minutes.",.9,[("He doesn't punch. He hugs.","لا يلكُم… بل يعانق.",[4]),("Just five more minutes.","خمسُ دقائقَ أخرى فقط.",[1,2,3])]),
("Snooze. Knockdown.",.88,[("Snooze. Knockdown.","غفوة… وسقوط.",[0,1])]),
("Six ten. The bell again. I swing. He swallows the punch like a pillow.",.93,[("6:10. The bell again.","السادسةُ وعشرُ دقائق. الجرسُ مجدّدًا.",[3]),("I swing.","أُسدِّدُ لكمة.",[1]),("He swallows the punch like a pillow.","فيبتلعُها كأنّها وسادة.",[2,6])]),
("Snooze. Down again.",.88,[("Snooze. Down again.","غفوة… وسقوطٌ مجدّدًا.",[0,2])]),
("Six twenty. The blanket wraps my arms. The bed pulls me under.",.92,[("6:20.","السادسةُ وعشرون دقيقة.",[0]),("The blanket wraps my arms.","تلتفُّ البطّانيّةُ حول ذراعيّ.",[1]),("The bed pulls me under.","والسريرُ يسحبُني إلى الأسفل.",[2,4])]),
("Here's the secret. You can't out punch laziness.",.9,[("Here's the secret.","إليكَ السرّ.",[2]),("You can't out-punch laziness.","لا تهزمُ الكسلَ باللكمات.",[1,2])]),
("You beat him with one move.",.88,[("You beat him with one move.","بل تهزمُه بحركةٍ واحدة.",[4,5])]),
("Feet on the floor.",.86,[("Feet on the floor.","قدماكَ على الأرض.",[0,3])]),
("Five. Four. Three. Two. One.",.95,[("5. 4. 3. 2. 1.","خمسة. أربعة. ثلاثة. اثنان. واحد.",[4])]),
("Up.",.85,[("UP.","انهض.",[0])]),
("He'll be back tomorrow. He always is.",.9,[("He'll be back tomorrow.","سيعودُ غدًا.",[3]),("He always is.","كعادتِه دائمًا.",[2])]),
("Every morning. Round one.",.84,[("Every morning. Round one.","كلَّ صباح… الجولةُ الأولى.",[2,3])]),
("So, what time did you win today? Comment the hour.",.95,[("So, what time did you win today?","إذن… في أيِّ ساعةٍ فزتَ اليوم؟",[3]),("Comment the hour.","اكتبِ الساعةَ في التعليقات.",[2])]),
]
json.dump(S,open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[a,b] for a,b,_ in S],open('lines.json','w'),ensure_ascii=False,indent=0)
