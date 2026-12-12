# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
li=lambda t:"<div style='margin:7px 0'>■ %s</div>"%t
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
cenT=lambda t:"<div style='text-align:center;font-weight:bold;color:#c2185b;font-size:1.2em;margin:8px 0 14px'>%s</div>"%t

s=(cenT("ثالثًا: باب الرهن")
 +cenT("الأهداف التعليمية لباب الرَّهن")
 +para("يتوقع من الطالب بعد دراسة باب الرهن أن:")
 +li("١- يُعرِّف الرهن في اللغة والاصطلاح.")
 +li("٢- يستدل بالنصوص الشرعية على مشروعية الرهن.")
 +li("٣- يشرح أركان الرهن.")
 +li("٤- يبين شروط كل ركن من أركان الرهن.")
 +li("٥- يوضح الأحكام المتعلقة بالرهن.")
 +li("٦- يُبرز أحكام ضمان الرهن والانتفاع به.")
 +li("٧- يحدد أركان الضمان.")
 +li("٨- يستنتج شروط كل ركن من أركان الضمان.")
 +li("٩- يشرح الآثار المترتبة على الضمان الصحيح.")
 +li("١٠- يستشعر عظمة التشريع الإسلامي في التيسير في المعاملات بين البشر."))
l={"id":"l83","title":"الأهداف التعليمية لباب الرَّهن","pages":"١٠٧",
 "sections":[{"h":"الأهداف التعليمية لباب الرَّهن","raw":True,"p":s}],
 "summary":"الأهداف التعليمية لباب الرَّهن والضَّمان: تعريفه، ومشروعيته، وأركانه وشروطها، وأحكامه، وأحكام الضمان.",
 "notes":"",
 "questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
