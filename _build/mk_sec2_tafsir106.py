# -*- coding: utf-8 -*-
import json
P='subjects/sec2-tafsir.json'
d=json.load(open(P,encoding='utf-8'))
box=lambda t:"<div style='border:2px solid #0aa2c0;border-radius:10px;padding:12px;margin:10px 0'>%s</div>"%t
body=("<div style='text-align:center;font-weight:bold;margin:6px 0 14px'>سورة المزمل (١-٢٠)</div>"
 +"<div style='margin:7px 0'>■ وصايا للنبي ﷺ بدأ الدعوة. (١-١٠)</div>"
 +"<div style='margin:7px 0'>■ تهديد للمكذبين. (١١-١٤)</div>"
 +"<div style='margin:7px 0'>■ رسول شاهد. (١٥-١٩)</div>"
 +"<div style='margin:7px 0'>■ فضل قيام الليل. (٢٠)</div>")
l80={"id":"l80","title":"الخريطة الذهنية لسورة المزمل","pages":"١٣٧",
 "sections":[{"h":"الخريطة الذهنية","raw":True,"p":box(body)}],
 "summary":"خريطة ذهنية لسورة المزمل (٧٣، ١-٢٠) مركزها: سورة المزمل (١-٢٠)، وفروعها أربعة: وصايا للنبي ﷺ بدأ الدعوة (١-١٠)، وتهديد للمكذبين (١١-١٤)، ورسول شاهد (١٥-١٩)، وفضل قيام الليل (٢٠).",
 "notes":"ص١٣٧: صفحة «الخريطة الذهنية لسورة المزمل» بُنيت درسًا مستقلًّا بلا أسئلة، ونُقلت فروعها الأربعة بنصها وأرقام آياتها.",
 "questions":[]}
d['lessons'].append(l80)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('ok',len(d['lessons']))
