# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
T=lambda t:"<div style='text-align:center;font-weight:bold;font-size:1.25em;margin:10px 0'>"+t+"</div>"
P=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
IT=lambda t:"<div style='margin:7px 0 7px 24px'>- "+t+"</div>"
STAR="<div style='text-align:center;margin-top:14px'>✻ ✻ ✻</div>"

k=(T('الأهداف التعليمية لكتاب الأقضية والشهادات')
 +P('يتوقع من الطالب بعد دراسة الموضوعات الفقهية المضمنة في كتاب الأقضية والدعوى والبيّنات، وأنواع الحقوق أن:')
 +IT('١- يشرح المقصود بالأقضية والشهادات والدعوى والبيّنات.')
 +IT('٢- يبين آداب القاضي وشروط تولّي القضاء.')
 +IT('٣- يشرح كيفية القضاء في الخصومات.')
 +IT('٤- يوضح منزلة القضاء في الإسلام وفضله.')
 +IT('٥- يوضح شروط الدعوى والآثار المترتبة عليها.')
 +IT('٦- يستنتج حكمة مشروعية القضاء والدعوى.')
 +IT('٧- يميز بين الأدلة المقبولة والمرفوضة في إقامة الدعوى.')
 +IT('٨- يستعرض واجبات كل من المدَّعي والمدَّعى عليه.')
 +IT('٩- يحدد المقصود بالشهادات ودرجات الشهادة وما يترتب عليها.')
 +IT('١٠- يفصل القول في أنواع الحقوق.')
 +IT('١١- يستدل بالنصوص الشرعية على مشروعية الأقضية والدعوى والبيّنات والشهادات.')
 +IT('١٢- يستشعر قيمة إقامة العدل.')
 +IT('١٣- يستشعر خطورة تولي القضاء لغير المؤهل.')
 +IT('١٤- يتجنب شهادة الزور.')
 +STAR)

l={"id":"l125","title":"الأهداف التعليمية لكتاب الأقضية والشهادات","pages":"١٧٧",
 "summary":"الأهداف التعليمية الأربعة عشر لكتاب الأقضية والشهادات كما وردت في الكتاب.",
 "sections":[{"h":"أهداف كتاب الأقضية والشهادات — ص١٧٧","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٧٧ من الكتاب، صفحة أهداف تنتهي بعلامة ✻ ✻ ✻."}

have={x['id'] for x in d['lessons']}
if l['id'] not in have: d['lessons'].append(l)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
