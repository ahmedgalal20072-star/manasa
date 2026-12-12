# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
li=lambda t:"<div style='margin:7px 0'>■ %s</div>"%t
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
cenT=lambda t:"<div style='text-align:center;font-weight:bold;color:#c2185b;font-size:1.2em;margin:8px 0 14px'>%s</div>"%t

s=(cenT("الأهداف التعليمية لباب السَّلَم")
 +cenT("ثانيًا: باب السلم:")
 +para("يتوقع من الطالب بعد دراسة باب السلم أن:")
 +li("١- يتعرف السلم في اللغة والاصطلاح.")
 +li("٢- يستدل بالنصوص الشرعية على مشروعية السلم.")
 +li("٣- يشرح أركان السلم.")
 +li("٤- يبين شروط كل ركن من أركان السلم.")
 +li("٥- يوضح الأحكام المتعلقة بالسلم.")
 +li("٦- يستشعر عظمة التشريع الإسلامي في التيسير في المعاملات بين البشر."))
l={"id":"l75","title":"الأهداف التعليمية لباب السَّلَم","pages":"٩٩",
 "sections":[{"h":"الأهداف التعليمية لباب السَّلَم","raw":True,"p":s}],
 "summary":"الأهداف التعليمية لباب السَّلَم: تعريفه، ومشروعيته، وأركانه وشروطها، وأحكامه.",
 "notes":"",
 "questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
