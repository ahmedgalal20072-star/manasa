# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
T=lambda t:"<div style='text-align:center;font-weight:bold;font-size:1.25em;margin:10px 0'>"+t+"</div>"
S=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>"+t+"</div>"
L=lambda t:"<div style='margin:6px 0 6px 18px'>• "+t+"</div>"
AY=lambda t:"<span class='ayah'>"+t+"</span>"

k=(T('خريطة درس: دليل الأضحية')
 +S('دليل الأضحية:')
 +L('من الكتاب: قوله تعالى: '+AY('﴿فَصَلِّ لِرَبِّكَ وَانْحَرْ﴾')+'.')
 +L('من السنة: قوله ﷺ: «ما عمل ابن آدم يوم النحر من عمل أحب إلى الله تعالى من إراقة الدم، إنها لتأتي يوم القيامة بقرونها وأظلافها، وإن الدم ليقع من الله بمكان قبل أن يقع على الأرض، فطيبوا بها نفسًا».')
 +L('الإجماع: حيث انعقد الإجماع على مشروعية الأضحية.'))

l={"id":"l102","title":"خريطة درس: دليل الأضحية","pages":"١٥٤",
 "summary":"خريطة درس دليل الأضحية: دليله من الكتاب والسنة والإجماع.",
 "sections":[{"h":"خريطة دليل الأضحية — ص١٥٤","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٥٤ من الكتاب: صفحة خريطة (ذهن) نُقلت في صورة قوائم نصية."}

have={x['id'] for x in d['lessons']}
if l['id'] not in have: d['lessons'].append(l)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
