# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
H=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>%s</div>"%t
li=lambda t:"<div style='margin:7px 0'>■ %s</div>"%t
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
hb=lambda t:"<div style='color:#c2185b;font-weight:bold;text-align:center;margin:6px 0 14px'>%s</div>"%t
cenT=lambda t:"<div style='color:#c2185b;font-weight:bold;text-align:center;font-size:1.15em;margin:10px 0 14px'>%s</div>"%t

s=(hb("ويصحُّ ضمانُ ........................................................")
 +cenT("فصل في الضَّمان")
 +H("أولًا: تعريفه - ودليله:")
 +li("١- الضَّمان: هو في اللّغة: الالتزام.")
 +li("وشرعًا: التزام حقٍّ ثابتٍ في ذمّة الغير، أو إحضار عينٍ مضمونةٍ، أو بدنٍ من يستحقّ حضوره، ويسمّى الملتزم لذلك ضامنًا وزعيمًا وكفيلًا.")
 +li("٢- دليله: والأصل فيه قبل الإجماع أخبارٌ، كخبر: «الزَّعيم غارمٌ»<sup>(١)</sup>، وخبر الحاكم بإسنادٍ صحيحٍ: «أنّه ﷺ تحمّل عن رجلٍ عشرة دنانير».")
 +H("ثانيًا: أركان الضمان:")
 +para("وأركان ضمان المال خمسةٌ: ١- ضامنٌ. ٢- ومضمونٌ له<sup>(٢)</sup>. ٣- ومضمونٌ عنه<sup>(٣)</sup>. ٤- ومضمونٌ به<sup>(٤)</sup>. ٥- وصيغةٌ.")
 +H("ثالثًا: شروط الضامن:")
 +para("شرع في بيان شروط الضامن فقال: (ويصحّ ضمان) أي من توفّرت فيه الشروط الآتية:")
 +li("١- أن يكون ممن يصحّ تبرّعه، فلا يصحّ من محجور عليه بسفه، ومريض مرض الموت عليه دَين مستغرق لماله.")
 +li("٢- أن يكون مختارًا، فلا يصحّ من مكره."))
f=(H("هوامش ص١١٤:")
 +li("(١) رواه الترمذي وحسنه.")
 +li("(٢) صاحب الدين.")
 +li("(٣) المدين.")
 +li("(٤) الدَّين."))
l={"id":"l90","title":"فصل في الضَّمان: تعريفه ودليله وأركانه وشروط الضامن","pages":"١١٤",
 "sections":[{"h":"فصل في الضَّمان","raw":True,"p":s},{"h":"الهوامش","raw":True,"p":f}],
 "summary":"تعريف الضَّمان لغةً وشرعًا، ودليله، وأركانه الخمسة، وأول شروط الضامن.",
 "notes":"تتمّة شروط الضامن تأتي في الدّرس التّالي (ص١١٥).",
 "questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
