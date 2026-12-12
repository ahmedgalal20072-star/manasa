# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
H=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>%s</div>"%t
li=lambda t:"<div style='margin:7px 0'>■ %s</div>"%t
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
cen=lambda t:"<div style='text-align:center;margin:14px 0;letter-spacing:6px'>%s</div>"%t

s=(para("ولا يصحّ بيع اللَّبَن في الضَّرع وإن حُلِبَ منه شيءٌ ورُئِيَ قبل البيع؛ للنّهي عنه، ولعدم رؤيته<sup>(١)</sup>.")
 +para("ولا يصحّ بيع الصُّوف قبل الجَزّ أو النَّذْكية؛ لاختلاطه بالحادث، فإن قَبَض قطعةً وقال: «بعْتُك هذه» صحّ.")
 +para("ولا يصحّ بيع مِسكٍ اختلط بغيره؛ لجهل المقصود، كنحو لبنٍ مخلوطٍ بنحو ماءٍ، نعم إن كان معجونًا بغيره كالغَالية<sup>(٢)</sup> والنَّدّ<sup>(٣)</sup> صحّ؛ لأنّ المقصود جميعها لا المسك وحده.")
 +cen("✻ ✻ ✻"))
f=(H("هوامش ص٨٨:")
 +li("(١) ص٧٨ الشرط الخامس من شروط المبيع.")
 +li("(٢) الغالية: هي أخلاط من الطيب مركبة من مسك وعنبر وعود وكافور.")
 +li("(٣) النَّدّ: بالفتح، عود يتبخر به."))
l={"id":"l64","title":"بيع اللبن في الضرع والصوف قبل الجز والمسك المختلط","pages":"٨٨",
 "sections":[{"h":"بيع اللبن والصوف والمسك","raw":True,"p":s},{"h":"الهوامش","raw":True,"p":f}],
 "summary":"ما لا يصحّ بيعه من الغرر: اللّبن في الضّرع، والصُّوف قبل الجَزّ، والمِسك المختلط بغيره، وما استثني من ذلك.",
 "notes":"ص٨٨: الصفحة تنتهي بعلامة ✻✻✻ أي نهاية فصل الرِّبا، والتالي ص٨٩ في أحكام الخيار.",
 "questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
