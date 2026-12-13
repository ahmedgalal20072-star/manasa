# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
S=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>"+t+"</div>"
P=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
F=lambda t:"<div style='font-size:90%;line-height:1.9;margin-top:10px;color:#555'>"+t+"</div>"
END="<div style='text-align:center;margin-top:14px;color:#1565c0;font-weight:bold'>✻✻✻</div>"

k=(P('(وشهادة غرماء مفلس بفسق شهود دَين آخر ظهر عليه؛ لأنهم يدفعون بها ضرر المزاحمة.)')
 +S('ثالثًا: شهادة الحسبة:')
 +P('وكيفية شهادة الحسبة<sup>(١)</sup>: أن الشهود يجيئون إلى القاضي ويقولون: نحن نشهد على فلان بكذا فأحضِره لنشهد عليه، فإن ابتدأوا وقالوا: فلان زنى فهم قذفة.')
 +P('وما تقبل فيه شهادة الحسبة هل تسمع فيه دعواها؟ وجهان: أوجههما كما جرى عليه ابن المقري تبعًا للإسنوي ونسبه الإمام للعراقيين لا تسمع؛ لأنه لا حق للمدعي في المشهود به، ومن له الحق لم يأذن في الطلب والإثبات، بل أمر فيه الإعراض والدفع ما أمكن، والوجه الثاني ـ ورجحه البلقيني أنها تسمع، ويجب حمله على غير حدود الله تعالى.')
 +END
 +F('هوامش ص٢٠٦: (١) الحسبة: هي احتساب الأجر على الفعل عند الله تعالى، وكانت منصبًا يتولاه في الدول الإسلامية رئيس يشرف على الشئون العامة من مراقبة الأسعار ومراعاة الآداب العامة في البيع والشراء والتجارات والصنائع والحرف ونحو ذلك.'))

l={"id":"l154","title":"شهادة الحسبة وكيفيتها والخلاف في سماع الدعوى فيها","pages":"٢٠٦",
 "summary":"شهادة غرماء المفلس، وكيفية شهادة الحسبة، والخلاف في سماع الدعوى فيها مع ترجيح أنها لا تسمع.",
 "sections":[{"h":"فصل في أنواع الحقوق — ص٢٠٦","raw":True,"p":k}],
 "questions":[],
 "notes":"ص٢٠٦ من الكتاب، وتنتهي بـ ✻✻✻."}

have={x['id'] for x in d['lessons']}
if l['id'] not in have: d['lessons'].append(l)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
