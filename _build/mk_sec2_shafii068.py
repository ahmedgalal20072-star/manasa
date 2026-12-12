# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
H=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>%s</div>"%t
li=lambda t:"<div style='margin:7px 0'>■ %s</div>"%t
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
hb=lambda t:"<div style='color:#c2185b;font-weight:bold;text-align:center;margin:6px 0 14px'>%s</div>"%t
cen=lambda t:"<div style='text-align:center;margin:18px 0'>%s</div>"%t
cenT=lambda t:"<div style='text-align:center;font-weight:bold;color:#c2185b;font-size:1.2em;margin:8px 0 14px'>%s</div>"%t

s=(hb("وأنْ يكونَ العقدُ ناجزًا لا يدخُلُهُ خِيارُ الشَّرْطِ.")
 +li("(و) الثّامن: (أن يكون العقد ناجزًا لا يدخله خيار الشّرط) لهما ولا لأحدهما؛ لأنّه لا يحتمل التّأجيل، والخيار أعظم غررًا منه؛ لأنّه مانعٌ من الملك أو من لزومه، احترز بقيد «الشّرط» عن خيار المجلس، فإنّه يثبت فيه؛ لعموم قوله ﷺ: «البيّعان بالخيار ما لم يتفرّقا»<sup>(١)</sup>، والسَّلَم بيع موصوف في الذِّمّة كما مرّ<sup>(٢)</sup>.")
 +cenT("تتمة:")
 +para("لو أحضر المُسْلَمُ إليه المُسْلَمَ فيه المؤجَّل قبل وقت حلوله فامتنع المُسْلِمُ من قبوله لغرضٍ صحيحٍ، بأن كان حيوانًا يحتاج لمؤنةٍ لها وقعٌ، لم يُجبر على قبوله، فإن لم يكن للمُسلم غرضٌ صحيحٌ في الامتناع أُجبر على قبوله، سواءٌ أكان للمؤدّي غرضٌ صحيحٌ في التّعجيل كفكّ رهنٍ أو ضمانٍ أو مجرّد براءة ذِمّته أم لا؛ لأنّ عدم قبوله له تعنُّتٌ.")
 +cen("✻ ✻ ✻"))
f=(H("هوامش ص١٠٥:")
 +li("(١) سبق تخريجه ص ٩٠.")
 +li("(٢) ص ١٠٠."))
l={"id":"l81","title":"الشرط الثامن وتتمة باب السلم","pages":"١٠٥",
 "sections":[{"h":"الشرط الثامن وتتمة","raw":True,"p":s},{"h":"الهوامش","raw":True,"p":f}],
 "summary":"الشرط الثامن: أن يكون العقد ناجزًا لا يدخله خيار الشّرط، وتتمة: حكم إحضار المُسلَم فيه قبل حلوله وامتناع المُسلِم من قبوله.",
 "notes":"",
 "questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
