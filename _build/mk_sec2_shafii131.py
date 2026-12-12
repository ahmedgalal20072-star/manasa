# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
H=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>%s</div>"%t
li=lambda t:"<div style='line-height:2;margin-top:4px'>■ "+t+"</div>"
o=lambda t:"<div style='line-height:2;margin-top:4px'>- "+t+"</div>"
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
cenT=lambda t:"<div style='color:#c2185b;font-weight:bold;text-align:center;font-size:1.25em;margin:8px 0 6px'>%s</div>"%t
cen=lambda:"<div style='text-align:center;margin:18px 0;letter-spacing:12px'>✻ ✻ ✻</div>"
A=lambda t:"<span style='color:#c2185b;font-weight:bold'>﴿"+t+"﴾</span>"
Q=lambda t:"<span style='color:#c2185b;font-weight:bold'>«"+t+"»</span>"
s=(cenT("كتابُ النِّكاح وما يتعلّق به من الأحكام والقضايا")
 +para("<span style='color:#c2185b;font-weight:bold'>والنِّكاحُ مُستَحَبٌّ.</span>")
 +cenT("(كتابُ النِّكاح)")
 +H("أوّلًا: تعريفُ النِّكاح ـ ودليلُ مشروعيّته:")
 +o("١- تعريف النكاح هو لغةً: الضّمّ والجمع.")
 +para("وشرعًا: عقدٌ يتضمّن إباحة وطءٍ بلفظ إنكاحٍ أو تزويجٍ أو ترجمته.")
 +o("٢- دليله: والأصل في حلّه الكتاب والسنّة وإجماع الأمّة.")
 +para("فمن الكتاب: قوله تعالى: "+A("وَأَنكِحُوا الْأَيَامَى مِنكُمْ")+"<sup>(١)</sup>.")
 +para("ومن السنّة: قوله ﷺ: "+Q("من أحبّ فطرتي فليستنّ بسنّتي، ومن سنّتي النّكاح")+"<sup>(٢)</sup>.")
 +para("وزاد المصنّف في الترجمة: (وما يتعلّق به من) بعض (الأحكام) كصحّةٍ وفسادٍ (و) من (القضايا) الآتي ذكر بعضها في الفصول الآتية:")
 +H("ثانيًا: حكمُ النِّكاح:")
 +para("(والنكاح) بمعنى التزوّج (مستحبّ) لمن يتوق إليه إن وجد أهبته<sup>(٣)</sup>؛ من مهرٍ، وكسوةٍ، ونفقةٍ يومه؛ تحصينًا لدينه، سواءٌ أكان مشتغلًا بالعبادة أم لا، فإن فقد أهبته فتركه أولى، وكسر ـ إرشادًا ـ توقانه بصومٍ؛ لخبر: "+Q("يا معشر الشباب، من استطاع منكم الباءة فليتزوّج؛ فإنّه أغضّ للبصر وأحصن للفرج، ومن لم يستطع فعليه بالصّوم فإنّه له وجاءٌ")+"<sup>(٤)</sup>، أي قاطعٌ لتوقانه، والباءة بالمدّ: مؤن النّكاح، فإن لم ينكسر بالصّوم فلا يكسره بالكافور<sup>(٥)</sup> ونحوه بل يتزوّج.")
 +cen())
fn=(H("الهوامش:")+li("(١) سورة النور. الآية: ٣٢.")
 +li("(٢) أخرجه عبد الرزاق في مصنفه وأبو يعلى.")
 +li("(٣) مؤنته ومتطلباته.")
 +li("(٤) متفق عليه.")
 +li("(٥) يعني بالدواء."))
l={"id":"l163","title":"كتابُ النِّكاح: تعريفُه ودليلُ مشروعيّته وحكمُه","pages":"١٩١",
 "sections":[{"h":"تعريف النكاح ودليل مشروعيته","raw":True,"p":s},{"h":"الهوامش","raw":True,"p":fn}],
 "summary":"افتتاح كتاب النكاح: تعريفه لغةً وشرعًا، ودليله من الكتاب والسنّة، وبيان ما زاده المصنّف في الترجمة، وحكم النكاح والاستحباب والكراهة وما يندب لمن فقد الأهبة.",
 "notes":"","questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
