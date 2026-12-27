import json
S=[
("Pick your job. Who makes it across?",.95,[("Pick your job.","اخترْ وظيفتَك.",[2]),("Who makes it across?","مَن سيعبرُ إلى الجهةِ الأخرى؟",[3])]),
("Comment your job before the end.",.98,[("Comment your job before the end.","اكتبْ وظيفتَك قبلَ النهاية.",[0,2])]),
("Twelve jobs. One glass bridge. No way back.",.92,[("Twelve jobs.","اثنتا عشرةَ وظيفة.",[0]),("One glass bridge.","جسرٌ واحدٌ من زجاج.",[1,2]),("No way back.","ولا طريقَ للعودة.",[0,2])]),
("First sign: too tired. The chef sits down. The driver lies down for a nap.",.93,[("First sign: too tired.","اللافتةُ الأولى: متعبٌ جدًّا.",[2,3]),("The chef sits down.","الطاهي يجلس.",[1]),("The driver lies down for a nap.","والسائقُ يستلقي ليغفو.",[6])]),
("Second sign: what if I fail? The glass cracks. The artist freezes. The soldier turns back.",.93,[("Second sign: what if I fail?","اللافتةُ الثانية: ماذا لو فشلت؟",[5]),("The glass cracks.","الزجاجُ يتشقّق.",[2]),("The artist freezes.","الرسّامُ يتجمّد.",[2]),("The soldier turns back.","والجنديُّ يعود.",[2,3])]),
("Third sign: everyone quit. The engineer blames the others. The doctor sits and waits.",.93,[("Third sign: everyone quit.","اللافتةُ الثالثة: الجميعُ استسلموا.",[2,3]),("The engineer blames the others.","المهندسُ يلومُ الآخرين.",[2]),("The doctor sits and waits.","والطبيبُ يجلسُ وينتظر.",[4])]),
("One more scroll. The programmer stops. The teacher stops with him.",.93,[("One more scroll.","تصفّحٌ أخيرٌ فقط.",[2]),("The programmer stops.","المبرمجُ يتوقّف.",[2]),("The teacher stops with him.","والمعلّمُ يتوقّفُ معه.",[2])]),
("Nobody sees me. The builder sits in the dark. The farmer sits beside him.",.93,[("Nobody sees me.","لا أحدَ يراني.",[0]),("The builder sits in the dark.","البنّاءُ يجلسُ في الظلام.",[5]),("The farmer sits beside him.","والمزارعُ يجلسُ بجانبه.",[2])]),
("Two left. Then the storm. The glass breaks… and the student slips.",.92,[("Two left.","بقيَ اثنان.",[0]),("Then the storm.","ثمّ العاصفة.",[2]),("The glass breaks…","الزجاجُ ينكسر…",[2]),("and the student slips.","والطالبُ ينزلق.",[3])]),
("The nurse was almost across. She turned around… and walked back.",.9,[("The nurse was almost across.","الممرّضةُ كادت تصل.",[1,4]),("She turned around…","لكنّها استدارت…",[1]),("and walked back.","وعادت إليه.",[1,2])]),
("She pulled him up. And they walked the last steps together.",.9,[("She pulled him up.","سحبته إلى الأعلى.",[1]),("And they walked the last steps together.","وأكملا الخطواتِ الأخيرةَ معًا.",[6])]),
("It was never the job.",.84,[("It was never the job.","لم تكنِ الوظيفة.",[2,4])]),
("It was who reached back.",.82,[("It was who reached back.","بل مَن مدَّ يدَه للخلف.",[3,4])]),
("So, what's your job? Comment it below.",.95,[("So, what's your job?","إذن… ما وظيفتُك؟",[3]),("Comment it below.","اكتبْها في التعليقات.",[0])]),
]
json.dump(S,open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[a,b] for a,b,_ in S],open('lines.json','w'),ensure_ascii=False,indent=0)
