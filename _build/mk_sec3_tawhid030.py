# -*- coding: utf-8 -*-
import json
P='subjects/sec3-tawhid.json'
d=json.load(open(P,encoding='utf-8'))
H=lambda t:"<div style='font-weight:bold;margin-top:12px'>"+t+"</div>"
o=lambda t:"<div style='line-height:2;margin-top:2px;padding-right:18px'>- "+t+"</div>"
cenT=lambda t:"<div style='text-align:center;color:#c2185b;font-weight:bold;font-size:1.15em;margin:6px 0'>"+t+"</div>"
b57=(cenT("خريطة: من عاد إلى الذنب بعد التوبة منه")
 +H("رأي المعتزلة:")
 +o("فعل الذنب بعد التوبة ينقض التوبة.")
 +H("الصوفية:")
 +o("معاودة الذنب بعد التوبة أقبح من سبعين ذنبًا بعدها.")
 +H("أهل السنة:")
 +o("العود إلى الذنب لا ينقض التوبة.")
 +cenT("خريطة: آراء العلماء في قبول التوبة")
 +H("أهل السنة:")
 +o("الله يتفضل بقبول التوبة.")
 +H("إمام الحرمين والقاضي الباقلاني:")
 +o("توقفا ولم يقطعا بالقبول وقالوا هي معلقة بالمشيئة.")
 +H("المعتزلة:")
 +o("يجب على الله قبول التوبة."))
l57={"id":"l57","title":"خريطة ذهنية: العود إلى الذنب وآراء العلماء في قبول التوبة","pages":"٨٠",
 "sections":[{"h":"الخريطتان","raw":True,"p":b57}],
 "summary":"خريطتا الدرس كما وردتا في الكتاب: حكم من عاد إلى الذنب بعد التوبة عند المعتزلة والصوفية وأهل السنة، وآراء العلماء في قبول التوبة.",
 "notes":"صفحة خرائط مطبوعة في الكتاب، رُسمت هنا نصًّا بقوائم كما هي.","questions":[]}
d['lessons'].append(l57)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
