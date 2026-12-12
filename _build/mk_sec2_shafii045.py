# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
A=lambda t:"<span class='ayah'>﴿%s﴾</span>"%t
H=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>%s</div>"%t
li=lambda t:"<div style='margin:7px 0'>■ %s</div>"%t
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
cenT=lambda t:"<div style='text-align:center;font-weight:bold;color:#c2185b;font-size:1.15em;margin:14px 0'>%s</div>"%t
hb=lambda t:"<div style='color:#c2185b;font-weight:bold;text-align:center;margin:6px 0 14px'>%s</div>"%t

s=(hb("والرِّبا حرامٌ.")
 +cenT("فصل")
 +cenT("فصل: في الرِّبا")
 +para("<b>أولًا:</b> تعريف الربا: هو بالقصر لغةً: الزِّيادة، قال الله تعالى: "+A("اهْتَزَّتْ وَرَبَتْ")+"<sup>(١)</sup> أي زادت ونمت.")
 +para("وشرعًا: عقدٌ على عوضٍ مخصوصٍ غير معلوم التّماثل في معيار الشّرع حالة العقد أو مع تأخيرٍ في البدلين أو أحدهما.")
 +para("<b>ثانيًا:</b> أنواع الرِّبا: وهو على ثلاثة أنواع:")
 +para("١- ربا الفضل: وهو البيع مع زيادة أحد العوضين على الآخر.")
 +para("٢- وربا اليد: وهو البيع مع تأخير قبضهما ـ أي العوضين ـ أو قبض أحدهما.")
 +para("٣- وربا النّساء: وهو البيع لأجلٍ.")
 +para("<b>ثالثًا:</b> حكمه ودليله:")
 +para("١- حكم الرِّبا: (حرامٌ).")
 +para("٢- دليله: قوله تعالى: "+A("وَأَحَلَّ اللَّهُ الْبَيْعَ وَحَرَّمَ الرِّبَا")+"<sup>(٢)</sup>.")
 +para("ولقوله ﷺ: «لعن الله آكل الرِّبا وموكله وشاهده وكاتبه»<sup>(٣)</sup>، وهو من الكبائر.")
 +para("قال الماوردي: لم يحلّ في شريعةٍ قطّ؛ لقوله تعالى: "+A("وَأَخْذِهِمُ الرِّبَا وَقَدْ نُهُوا عَنْهُ")+"<sup>(٤)</sup> يعني في الكتب السّابقة."))
f=(H("هوامش ص٨٢:")
 +li("(١) سورة الحج. الآية: ٥.")
 +li("(٢) سورة البقرة. الآية: ٢٧٥.")
 +li("(٣) رواه مسلم.")
 +li("(٤) سورة النساء. الآية: ١٦١."))
l={"id":"l58","title":"فصل في الرِّبا: تعريفه وأنواعه وحكمه","pages":"٨٢",
 "sections":[{"h":"فصل في الرِّبا","raw":True,"p":s},{"h":"الهوامش","raw":True,"p":f}],
 "summary":"تعريف الرِّبا لغةً وشرعًا، وأنواعه الثلاثة: ربا الفضل وربا اليد وربا النّساء، وحكمه ودليله من الكتاب والسنة، وقول الماوردي في تحريمه في الشرائع السابقة.",
 "notes":"ص٨٢: الموضوع يتصل بالصفحة التالية.",
 "questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
