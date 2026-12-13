# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
T=lambda t:"<div style='text-align:center;font-weight:bold;font-size:1.25em;margin:10px 0'>"+t+"</div>"
P=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
IT=lambda t:"<div style='margin:7px 0 7px 10px'>"+t+"</div>"
STAR="<div style='text-align:center;margin-top:14px'>✻ ✻ ✻</div>"

k=(T('الأهداف التعليمية لكتاب الأيمان والنذور')
 +P('يتوقع من الطالب بعد دراسة الموضوعات الفقهية المضمنة في كتاب الأيمان والنذور أن:')
 +IT('١- يعرف الأيمان والنذور في اللغة والاصطلاح.')
 +IT('٢- يفصل القول في أنواع اليمين وحكم كل نوع.')
 +IT('٣- يحدد ما يجوز القَسَم به وما لا يجوز.')
 +IT('٤- يعرف كفارة اليمين وكيفية أدائها والشروط الواجبة فيها.')
 +IT('٥- يجري الأحكام الخمسة على اليمين.')
 +IT('٦- يبين حكم النذر وأنواعه وكفارته.')
 +IT('٧- يشعر بأهمية الوفاء باليمين والنذر.')
 +IT('٨- يقدر دور الشريعة الإسلامية في التخفيف عن المكلفين.')
 +IT('٩- يجتنب الحلف بغير الله والنذر في معصية.')
 +IT('١٠- يقدر دور الكفارات في التكافل الاجتماعي.')
 +IT('١١- يستشعر دور الكفارات في غرس قيمة تحمل المسئولية.')
 +STAR)

l={"id":"l110","title":"الأهداف التعليمية لكتاب الأيمان والنذور","pages":"١٦٢",
 "summary":"أهداف دراسة كتاب الأيمان والنذور كما وردت في الكتاب.",
 "sections":[{"h":"الأهداف التعليمية — ص١٦٢","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٦٢ من الكتاب: صفحة أهداف تعليمية تنتهي بـ ✻✻✻، جُعلت درسًا مستقلًا."}

have={x['id'] for x in d['lessons']}
if l['id'] not in have: d['lessons'].append(l)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
