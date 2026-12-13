# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))

T=lambda t:"<div style='text-align:center;font-weight:bold;font-size:1.25em;margin:10px 0'>"+t+"</div>"
S=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>"+t+"</div>"
P=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
IT=lambda t:"<div style='margin:7px 0'>■ "+t+"</div>"
AY=lambda t:"<span class='ayah'>"+t+"</span>"
MATN=lambda t:"<div style='text-align:center;color:#1565c0;font-weight:bold;line-height:2;margin:10px 0'>"+t+"</div>"

k=(T('فصل في قطاع الطريق')
 +MATN('وقطَّاعُ الطَّريقِ على أربعةِ أقسامٍ: إنْ قَتَلُوا ولم يأخذوا المالَ قُتلوا، ......')
 +S('أولًا: تعريف قطع الطريق:')
 +P('وقطع الطريق هو البروز لأخذ مال، أو لقتل، أو لإرعاب مكابرة واعتمادًا على القوة مع البعد عن الغوث.')
 +S('ثانيًا: دليل عقوبة قطع الطريق:')
 +P('الأصل فيه قوله تعالى: '+AY('﴿إِنَّمَا جَزَاءُ الَّذِينَ يُحَارِبُونَ اللَّهَ وَرَسُولَهُ﴾')+'<sup>(١)</sup>')
 +S('ثالثًا: العدد الذي يثبت به قطع الطريق ونوعه:')
 +P('ويثبت برجلين، لا برجل وامرأتين.')
 +S('رابعًا: شروط قاطع الطريق:')
 +P('وقاطع الطريق: ملتزمٌ للأحكام، ولو سكرانًا، مختارٌ، مخيفٌ للطريق، يقاوم من يبرز هو له، بأن يساويه أو يغلبه، بحيث يبعد معه غوث لِبعد العمارة أو ضعف في أهلها، وإن كان البارز واحدًا أو أنثى أو بلا سلاح.')
 +S('خامسًا: أقسام قطّاع الطريق:')
 +P('(وقطاع الطريق على أربعة أقسام) فقط؛ لأن الموجود منهم:')
 +P('١- إما الاقتصار على القتل.')
 +P('٢- أو الجمع بينه وبين أخذ المال.')
 +P('٣- أو الاقتصار على أخذ المال.')
 +P('٤- أو على الإخافة.')
 +S('هامش ص١٢٢:')
 +IT('(١) سورة المائدة. الآية: ٣٣.'))

l71={"id":"l71","title":"فصل في قطاع الطريق: تعريفه ودليله وشروطه وأقسامه","pages":"١٢٢",
 "summary":"متن الفصل في قطاع الطريق، وتعريف قطع الطريق، ودليل عقوبته، والعدد الذي يثبت به، وشروط قاطع الطريق، وأقسام القطاع الأربعة.",
 "sections":[{"h":"فصل في قطاع الطريق — ص١٢٢","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٢٢ من الكتاب."}

have={l['id'] for l in d['lessons']}
if l71['id'] not in have: d['lessons'].append(l71)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
